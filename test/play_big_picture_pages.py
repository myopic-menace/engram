#!/usr/bin/env python3
"""Plays the small games of The Big Picture course by touch, each in a phone-sized page, and checks that each one can be finished.

   python3 test/play_big_picture_pages.py [folder for pictures]

A game has to reach its end (Engram.complete), fit a narrow phone without sideways scrolling, and raise no errors."""
import functools, http.server, os, socketserver, sys, threading, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PAGES = ROOT + '/course-src/big-picture/pages/'
SHOTS = sys.argv[1] if len(sys.argv) > 1 else None
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, p): p = p.split('?')[0]; return ROOT + '/assets' + p if p.startswith(('/sdk/', '/web/')) else PAGES + p.strip('/')
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start(); URL = 'http://127.0.0.1:%d/' % srv.server_address[1]

def rule(pg, shot):
    for t in ((8, 10, 12), (1, 2, 3), (3, 2, 1)):
        for i, v in enumerate(t): pg.fill('.three input >> nth=%d' % i, str(v))
        pg.click('#test')
    shot('tests'); pg.click('#know'); pg.click('#opts button >> nth=2')
def sure(pg, shot):
    for i in range(10):
        pg.click('[data-v] >> nth=%d' % (i % 2))
        if not i: shot('one')
        pg.click('#chips button >> nth=%d' % (i % 5))
def switch(pg, shot):
    one = list('12345678ABCDEFGH'); mix = [x for p in zip('12345678', 'ABCDEFGH') for x in p]
    for seq in (one, mix):
        pg.click('#go')
        for x in seq: pg.click('#pad button:text-is("%s")' % x)
        shot('round')
def shower(pg, shot):   # a patient hand: one turn, then wait
    pg.click('#go')
    for _ in range(2): pg.click('[data-d="20"]')
    pg.wait_for_timeout(6500); shot('waiting')
    pg.wait_for_function('window.__done', timeout=30000)
def fishing(pg, shot):
    for _ in range(10):
        if pg.is_visible('#go'): break
        pg.click('#pick button >> nth=0')
    shot('alone'); pg.click('#go'); shot('meeting'); pg.click('#pick button >> nth=2'); pg.wait_for_function('window.__done', timeout=9000)
def riot(pg, shot):
    pg.click('#go'); pg.wait_for_function('!document.getElementById("go").disabled || /All/.test(document.getElementById("note").textContent)', timeout=9000)
    shot('all'); pg.click('#sq button:text-is("1")'); pg.click('#go'); pg.wait_for_function('window.__done', timeout=9000)
def dilemma(pg, shot):
    for x in '#s#s#s#s#s#s#s#k'.split('#')[1:]: pg.click('#' + x)
    shot('echo'); pg.click('#go')
    for _ in range(8): pg.click('#k')
GAMES = dict(rule=rule, sure=sure, switch=switch, shower=shower, fishing=fishing, riot=riot, dilemma=dilemma)
bad = [f for f in os.listdir(PAGES) if f[:-5] not in GAMES]
for f in bad: print('FAIL', f, 'has no player here')
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'])
    for name, play in GAMES.items():
        if not os.path.exists(PAGES + name + '.html'): continue
        errs = []; pg = b.new_context(viewport={'width': 330, 'height': 760}, has_touch=True, device_scale_factor=2).new_page()
        pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
        pg.goto(URL + name + '.html'); pg.evaluate("() => { const f = Engram.complete; Engram.complete = o => { window.__done = true; return f(o); }; }")
        n = [0]
        def shot(tag):
            n[0] += 1
            if SHOTS: os.makedirs(SHOTS, exist_ok=True); pg.screenshot(path='%s/%s-%d-%s.png' % (SHOTS, name, n[0], tag), full_page=True)
        shot('start')
        try: play(pg, shot)
        except Exception as e: errs.append(str(e)[:300])
        pg.wait_for_timeout(400); shot('end')
        if not pg.evaluate('!!window.__done'): errs.append('never finished')
        if pg.evaluate('document.documentElement.scrollWidth > innerWidth'): errs.append('scrolls sideways')
        print('ok  ' if not errs else 'FAIL', name, *errs)
        if errs: bad.append(name)
    b.close()
sys.exit(1 if bad else 0)
