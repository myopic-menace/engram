#!/usr/bin/env python3
"""Plays every lesson of a course in the real Engram app (the desktop preview), answering from the answer key.

   python3 test/play_course.py course-src/<course> [lesson-id ...]

Every question must come back as correct, closing ("pool") questions included: the copy it plays asks all of them.
The page must raise no errors and every lesson must reach its end. Exits 1 otherwise.
SHOTS=<folder> also saves a phone-sized picture of every screen (use it with one or two lesson ids).
It knows scene, text, choice, truefalse, input, match, order, build, cloze, graph and page steps. A page (a small game of
its own) is only opened and told it's finished: play the game itself by hand or in a script of its own (test/play_big_picture_pages.py). A graph's goal is met the way
a finger would: it works out where the sliders have to be, then moves them (snapping included) and presses Check.
Needs Python Playwright and Chrome (set CHROME to its path if Playwright has no browser of its own)."""
import json, os, shutil, subprocess, sys, tempfile, time, urllib.request
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.abspath(sys.argv[1]); only = sys.argv[2:]
SHOTS = os.environ.get('SHOTS')
# a copy in which every closing question is asked
work = tempfile.mkdtemp(prefix='play-'); course = work + '/course'; shutil.copytree(src, course)
man = json.load(open(course + '/course.json')); cid = man['id']
lessons = []
for u in man['units']:
    for l in u['lessons']:
        body = json.load(open(course + '/' + l['src'])); n = len([s for s in body['steps'] if s.get('pool')])
        if n: body['finish'] = {'inARow': n, 'max': n + 3}
        json.dump(body, open(course + '/' + l['src'], 'w'), ensure_ascii=False)
        if not only or l['id'] in only: lessons.append((l['id'], len(body['steps'])))
PORT = int(os.environ.get('PORT', 8795)); URL = 'http://localhost:%d/' % PORT
srv = subprocess.Popen([sys.executable, ROOT + '/tools/preview.py', course, '--no-open', '--port=%d' % PORT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
PRAISE = ('Nice!', 'Correct!', 'Exactly.', 'Nailed it.', 'Great work!', 'Spot on.')
STATE = '''() => { const c = Engram.Player._cur(); if (!c) return null; if (document.querySelector('#player .done-wrap:not(.cpwrap)')) return { done: true };
  const e = c.queue[c.index]; if (!e) return { done: true }; const s = e.step;
  return { id: s.id, type: s.type, answer: s.answer, frames: (s.frames || []).length, pairs: (s.pairs || []).length, items: (s.items || []).length,
           blanks: (String(s.text || '').match(/\\{\\{/g) || []).length, index: c.index, btn: (document.querySelector('#player .pfoot .btn') || {}).textContent, goal: s.goal || null, params: s.params || null }; }'''
# where do the sliders have to be for the goal? scan their ranges, then move them like a finger would
SOLVE = '''() => { const c = Engram.Player._cur(), s = c.queue[c.index].step, g = s.goal, defs = {};
  (s.plots || []).forEach(p => { if (p.name) defs[p.name] = p.expr; });
  const f = new EngramExpr.Scope(defs).compile(String(g.expr)), P = s.params || [], N = P.length > 1 ? 240 : 4800;
  const miss = v => { const y = f(v); if (typeof y !== 'number' || !isFinite(y)) return Infinity;
    if (g.equals != null) return Math.abs(y - g.equals);
    return g.below != null && g.above != null ? Math.abs(y - (g.below + g.above) / 2) : g.below != null ? y : -y; };
  let best = null, least = Infinity;
  (function scan(i, v) { if (i === P.length) { const m = miss(v); if (m < least) { least = m; best = Object.assign({}, v); } return; }
    for (let k = 0; k <= N; k++) { v[P[i].name] = +(P[i].min + (P[i].max - P[i].min) * k / N).toFixed(6); scan(i + 1, v); } })(0, {});
  if (!best) return { ready: false, why: 'no slider setting gets near the goal' };
  P.forEach((p, i) => { const sl = document.querySelector('#player [data-p="' + i + '"]'); sl.value = best[p.name]; sl.dispatchEvent(new Event('input', { bubbles: true })); });
  return { set: best, ready: !!(c.ctl && c.ctl.ready && c.ctl.ready()) }; }'''
bad = []
try:
    for _ in range(100):
        try: urllib.request.urlopen(URL + 'api/courses'); break
        except OSError: time.sleep(.1)
    with sync_playwright() as p:
        chrome = os.environ.get('CHROME') or next((c for c in ('/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser') if os.path.exists(c)), None)
        b = p.chromium.launch(executable_path=chrome, args=['--no-sandbox']) if chrome else p.chromium.launch()
        for lid, nsteps in lessons:
            pg = b.new_context(viewport={'width': 393, 'height': 852}, has_touch=True, device_scale_factor=(2 if SHOTS else 1)).new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(URL); pg.wait_for_function('window.Engram && Engram.state && Engram.state()'); pg.wait_for_timeout(300)
            pg.evaluate("() => { const S = Engram.state(); S.settings = S.settings || {}; S.settings.motion = 'off'; }")
            pg.evaluate('([c, l]) => Engram.Player.startLesson(c, l, { fresh: true })', [cid, lid]); pg.wait_for_timeout(700)
            asked, wrong, shot = 0, [], 0
            for guard in range(400):
                s = pg.evaluate(STATE)
                if os.environ.get('DBG'): print('   ', s and {k: s[k] for k in ('index', 'id', 'type', 'answer', 'btn') if k in s})
                if not s or s.get('done'): break
                def snap(tag):
                    if SHOTS:
                        os.makedirs(SHOTS, exist_ok=True); pg.wait_for_timeout(950)
                        pg.screenshot(path='%s/%s-%02d-%s-%s.png' % (SHOTS, lid, s['index'], s['id'], tag))
                t = s['type']; foot = '#player .pfoot .btn'
                if t in ('scene', 'text'):
                    snap('a'); pg.click(foot); pg.wait_for_timeout(120 if not SHOTS else 200)
                    continue
                if t == 'page':
                    snap('a'); pg.wait_for_selector('#player iframe', timeout=8000); fr = pg.query_selector('#player iframe').content_frame()
                    for _ in range(80):   # wait_for_function hangs in a sandboxed frame, so ask again and again
                        if fr.evaluate('() => !!(window.Engram && Engram.complete)'): break
                        pg.wait_for_timeout(100)
                    fr.evaluate('() => Engram.complete({ correct: true })')
                    pg.wait_for_function("() => { const b = document.querySelector('#player .pfoot .btn'); return b && !b.disabled; }", timeout=4000)
                    pg.wait_for_timeout(340); pg.click(foot); pg.wait_for_timeout(200); continue
                if t == 'graph' and not s.get('goal'):
                    snap('a'); pg.wait_for_timeout(200); pg.click(foot); pg.wait_for_timeout(200); continue
                asked += 1
                if t == 'graph':
                    snap('a')
                    got = pg.evaluate(SOLVE); pg.wait_for_timeout(150)
                    if os.environ.get('DBG'): print('      goal:', got)
                    if not got.get('ready'): wrong.append('%s (graph goal not met with the sliders at %s) %s' % (s['id'], got.get('set'), got.get('why', ''))); break
                elif t == 'choice':
                    for a in (s['answer'] if isinstance(s['answer'], list) else [s['answer']]): pg.click('#player .opt[data-o="%d"]' % a)
                elif t == 'truefalse': pg.click('#player .opt[data-v="%d"]' % (1 if s['answer'] else 0))
                elif t == 'input':
                    a = s['answer']; a = str(int(a)) if isinstance(a, (int, float)) and float(a) == int(a) else str(a)
                    pg.fill('#player .pbody input', a); pg.wait_for_timeout(80); pg.press('#player .pbody input', 'Enter'); pg.wait_for_timeout(80)
                elif t == 'match':
                    for i in range(s['pairs']): pg.click('#player [data-l="%d"]' % i); pg.click('#player [data-r="%d"]' % i); pg.wait_for_timeout(60)
                elif t in ('order', 'build'):
                    for i in range(s['items'] if t == 'order' else len(s['answer'])): pg.click('#player .bank [data-b="%d"]' % i)
                elif t == 'cloze':
                    for i in range(s['blanks']): pg.click('#player .bank [data-b="%d"]' % i)
                else: wrong.append(s['id'] + ' (no player for ' + t + ')'); break
                snap('q')
                pg.wait_for_timeout(60)
                if t != 'match' and pg.is_visible(foot) and not pg.query_selector('#player .fb.on .fbh'): pg.click(foot)
                try: pg.wait_for_selector('#player .fb.on .fbh', timeout=4000, state='attached')
                except Exception:
                    wrong.append(s['id'] + ' (no feedback) ' + pg.evaluate("() => document.querySelector('#player .fb').outerHTML.slice(0, 200) + ' || ' + document.querySelector('#player .pfoot').outerHTML + ' || ' + (document.querySelector('#player .pbody input') || {}).value")); break
                isbad = pg.evaluate("() => document.querySelector('#player .fb').classList.contains('bad')")
                if isbad: wrong.append('%s: %s' % (s['id'], pg.inner_text('#player .fb')[:200].replace('\n', ' ')))
                snap('f')
                pg.wait_for_timeout(340); pg.evaluate("() => document.querySelector('#player .fb .btn.primary').click()"); pg.wait_for_timeout(120)
                for _ in range(40):
                    s3 = pg.evaluate(STATE)
                    if not s3 or s3.get('done') or s3['index'] != s['index'] or s3['id'] != s['id']: break
                    pg.wait_for_timeout(80)
            done = pg.evaluate("() => !!document.querySelector('#player .done-wrap')")
            ok = done and not wrong and not errs
            print('%-4s %-20s %2d questions asked%s' % ('ok' if ok else 'FAIL', lid, asked, '' if done else '  (did not reach the end)'))
            for w in wrong: print('      wrong:', w)
            for e in errs: print('      page error:', e[:300])
            if not ok: bad.append(lid)
            pg.context.close()
        b.close()
finally:
    srv.terminate(); srv.wait(); shutil.rmtree(work, ignore_errors=True)
print('all lessons played through' if not bad else 'FAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
