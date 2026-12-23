#!/usr/bin/env python3
"""Draws every frame of every picture in a course onto check sheets, and reports text problems.

   python3 tools/frames/shoot.py course-src/<course> <out-folder> [lessons/01-x.json ...]

For each lesson it writes <out-folder>/<lesson>-<n>.png: every frame of every scene, every question's picture,
each wrong answer played out ("Your answer") and the right one ("What really happens"), drawn by the app's own
scene code at about phone size. It also renders every piece of text once and lists:
  katex     maths that fails to render          raw       a stray $ or backslash that would show as typed
  overlaps  words in a picture on top of each other     oob   words that run off the edge of a picture
Exits 1 when it finds any. Looking at the sheets is still the real check (guide, section 2.6).
Needs Python Playwright and Chrome (set CHROME to its path if Playwright has no browser of its own)."""
import os, subprocess, sys, time
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
PORT = int(os.environ.get('PORT', 8791))


def browser(p):
    path = os.environ.get('CHROME') or next((c for c in ('/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser') if os.path.exists(c)), None)
    return p.chromium.launch(executable_path=path, args=['--no-sandbox']) if path else p.chromium.launch()


def main():
    course, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    files = sys.argv[3:] or sorted('lessons/' + f for f in os.listdir(course + '/lessons') if f.endswith('.json'))
    os.makedirs(out, exist_ok=True)
    srv = subprocess.Popen([sys.executable, HERE + '/serve.py', ROOT + '/assets', course, str(PORT)])
    time.sleep(.8)
    bad = 0
    try:
        with sync_playwright() as p:
            b = browser(p); pg = b.new_page(viewport={'width': 1090, 'height': 1300}); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            for f in files:
                name = os.path.basename(f)[:-5]
                pg.goto('http://127.0.0.1:%d/sheet.html?lesson=%s&page=0' % (PORT, f)); pg.wait_for_function('window.__report')
                r = pg.evaluate('window.__report')
                if r.get('error'): print(name, 'ERROR', r['error']); bad += 1; continue
                for k in range(r['pages']):
                    if k: pg.goto('http://127.0.0.1:%d/sheet.html?lesson=%s&page=%d' % (PORT, f, k)); pg.wait_for_function('window.__report')
                    if r['cells']: pg.locator('#grid').screenshot(path='%s/%s-%d.png' % (out, name, k + 1))
                probs = sum(len(r[k]) for k in ('katex', 'raw', 'overlaps', 'oob')); bad += probs
                print('%-28s %2d pictures, %d sheet(s)%s' % (name, r['cells'], r['pages'], '' if not probs else '  ← %d problem(s)' % probs))
                for k in ('katex', 'raw', 'overlaps', 'oob'):
                    for m in r[k]: print('    %s: %s' % (k, m))
            for e in errs: print('page error:', e); bad += 1
            b.close()
    finally:
        srv.terminate()
    print('problems:', bad)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
