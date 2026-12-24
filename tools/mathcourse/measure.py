#!/usr/bin/env python3
"""Measures how wide each character is in the font the pictures use (Jost 500), so kit.py can place words and
raised exponents exactly. Writes jost500.json next to this file. Run it again only if the font changes."""
import json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright
PORT = 8792
here = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(here)); FR = ROOT + '/tools/frames'
open(FR + '/measure.html', 'w').write('''<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="/web/app.css"></head><body>
<div class="scene"><svg viewBox="0 0 340 260" width="340"><text id="t" style="font-size:100px"></text></svg></div></body></html>''')
srv = subprocess.Popen([sys.executable, FR + '/serve.py', ROOT + '/assets', FR, str(PORT)])
time.sleep(.8)
chars = [chr(c) for c in range(33, 127)] + list('−×÷→≈√·¢°“”‘’…—–²³¹←π∫′½¼⅓⅛≤≥∞≡ₙλθ')
try:
    with sync_playwright() as p:
        chrome = os.environ.get('CHROME') or next((c for c in ('/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser') if os.path.exists(c)), None)
        b = p.chromium.launch(executable_path=chrome, args=['--no-sandbox']) if chrome else p.chromium.launch()
        pg = b.new_page(); pg.goto('http://127.0.0.1:%d/measure.html' % PORT); pg.evaluate('document.fonts.load("500 100px Jost")'); pg.wait_for_timeout(600)
        out = pg.evaluate('''chars => { const t = document.getElementById('t'), w = {};
          const len = s => { t.textContent = s; return t.getComputedTextLength(); };
          chars.forEach(c => { w[c] = len(c) / 100; }); w[' '] = (len('0 0') - len('00')) / 100;
          return [w, getComputedStyle(t).fontFamily, document.fonts.check('500 100px Jost')]; }''', chars)
        b.close()
finally:
    srv.terminate(); os.remove(FR + '/measure.html')
json.dump(out[0], open(here + '/jost500.json', 'w'), ensure_ascii=False, sort_keys=True)
print(out[1], out[2], {k: round(v, 3) for k, v in out[0].items() if k in '0123456789 −×÷=→().,$%'})
