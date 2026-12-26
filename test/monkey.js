/* Taps, types, drags, goes back, leaves and returns at random, like a child with the phone, and watches for what must never happen:
   an error, a broken word on the screen, a number that isn't one in the saved state, a screen with nothing to press, a place Back can't leave,
   progress that differs after a restart, memory that only grows. The seed makes a run repeatable.
   Run: SECONDS_EACH=60 node test/monkey.js [seed ...]   (exits 1 when something is wrong; prints the last steps before it) */
const { chromium } = require('playwright'), { spawn } = require('child_process'), path = require('path'), fake = require('./fake_phone'), seedLife = require('./looks_seed');
const ROOT = path.dirname(__dirname), PORT = +process.env.PORT || 9101, LONG = (+process.env.SECONDS_EACH || 45) * 1000;
const seeds = process.argv.slice(2).length ? process.argv.slice(2).map(Number) : [1, 2, 3, 4];
const CS = ['biology', 'mathematics', 'physics', 'chemistry', 'home-repair', 'calculus-first-look', 'sampler', 'deck-dinosaurs', 'deck-fossils', 'big-picture', 'earth-dinosaurs', 'outdoors'];
const SIZES = [[393, 852], [360, 640], [852, 393], [1280, 760]];
const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const WORDS = ['12', '0.5', '-3', '1/2', '', 'Trilobite', '我', '   ', '9999999999999', '"><b>x', '$x^2$', 'a'.repeat(300), '🦕'];

const look = () => { // what's on top, and anything that is wrong right now
  const sheets = document.querySelectorAll('.sheet.on'), top = sheets[sheets.length - 1] || document.querySelector('#duel.on') || document.querySelector('#player.on:not(.out)') || document.querySelector('.view:not(.leave)'), out = [], S = Engram.state();
  const t = top.innerText || '', m = /undefined|\bNaN\b|\[object|Invalid Date|\{=[a-z]/.exec(t); if (m && !top.querySelector('textarea')) out.push('odd words: ' + t.slice(Math.max(0, m.index - 40), m.index + 40).replace(/\n/g, '|'));
  if (top.querySelector('.err')) out.push('an error is shown: ' + top.querySelector('.err').innerText.slice(0, 120));
  const can = [...top.querySelectorAll('button,[role=button],[data-course],[data-card],summary,input,textarea,a[href],.tap,.opt,.chip')].concat(sheets.length || document.querySelector('#duel.on, #player.on:not(.out)') ? [] : [...document.querySelectorAll('#tabs button')]);
  const spots = can.filter(e => { const r = e.getBoundingClientRect(); return r.width > 4 && r.height > 4 && !e.disabled && r.bottom > 0 && r.top < innerHeight && !e.closest('[inert]'); }).map(e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, Math.min(innerHeight - 2, Math.max(2, r.top + r.height / 2)), (e.getAttribute('aria-label') || e.innerText || e.className || e.tagName).slice(0, 30).replace(/\n/g, '|'), /INPUT|TEXTAREA/.test(e.tagName) ? e.type : '']; });
  const below = can.some(e => { const r = e.getBoundingClientRect(); return r.width > 4 && !e.disabled && r.top >= innerHeight && !e.closest('[inert]'); }) && [top, ...top.querySelectorAll('*')].some(e => e.scrollHeight > e.clientHeight + 4 && /auto|scroll/.test(getComputedStyle(e).overflowY)); // further down, one scroll away
  if (!spots.length && !below) out.push('nothing to press');
  (function walk(o, p, n) { if (n > 6) return; for (const k in o) { const v = o[k]; if (typeof v === 'number' && !isFinite(v)) out.push('state: ' + p + k + ' is ' + v); else if (v && typeof v === 'object') walk(v, p + k + '.', n + 1); } })(S, '', 0);
  Object.keys(S.days).forEach(d => { const x = S.days[d]; if ((x.correct || 0) > (x.answered || 0)) out.push('state: more right than answered on ' + d); Object.keys(x).forEach(k => { if (typeof x[k] === 'number' && x[k] < 0) out.push('state: ' + d + ' ' + k + ' is ' + x[k]); }); });
  return { out, spots, where: sheets.length ? 'sheet' : top.id === 'player' ? 'player' : 'view' };
};

async function run(b, seed, port) { // each with its own server, which keeps the decks it makes
  const URL0 = 'http://localhost:' + port + '/', srv = spawn('python3', [ROOT + '/tools/preview.py', ...CS.map(c => ROOT + '/course-src/' + c), '--no-open', '--port=' + port], { stdio: 'ignore' });
  try { for (let i = 0; i < 100; i++) { try { await fetch(URL0, { signal: AbortSignal.timeout(2000) }); break; } catch (e) { await new Promise(r => setTimeout(r, 100)); } } return await play(b, seed, URL0); } finally { srv.kill(); }
}
async function play(b, seed, URL0) {
  const R = rng(seed), pick = a => a[Math.floor(R() * a.length)], size = SIZES[seed % SIZES.length], trail = [], found = [];
  const ctx = await b.newContext({ viewport: { width: size[0], height: size[1] }, reducedMotion: seed % 3 ? 'reduce' : 'no-preference', timezoneId: 'America/Denver', locale: 'en-US' }), p = await ctx.newPage(); p.setDefaultTimeout(4000);
  const bad = w => { if (found.some(f => f[0] === w)) return; found.push([w, trail.slice(-12)]); };
  p.on('pageerror', e => bad('page error: ' + e.message + ' ' + (e.stack || '').split('\n')[1])); p.on('dialog', d => d.dismiss()); p.on('crash', () => bad('the page crashed'));
  await p.addInitScript(fake, {}); await p.goto(URL0); await p.waitForFunction('window.Engram && Engram.state && Engram.state()'); await p.waitForTimeout(200); if (seed % 4) { await seedLife(p); await p.evaluate(() => Engram.Decks.plan()); }
  const cdp = await ctx.newCDPSession(p); await cdp.send('Performance.enable'); const size0 = async () => { await cdp.send('HeapProfiler.collectGarbage'); const m = (await cdp.send('Performance.getMetrics')).metrics, g = n => m.find(x => x.name === n).value; return { nodes: g('Nodes'), listeners: g('JSEventListeners'), mb: g('JSHeapUsedSize') / 1e6 }; };
  const home = async () => { for (let i = 0; i < 14; i++) { const at = await p.evaluate(() => { const n = document.querySelectorAll('.sheet.on').length + (document.querySelector('#duel.on, #player.on:not(.out)') ? 1 : 0); if (!n && document.querySelector('#tabs [data-tab=today].on')) return true; Engram.back(); return false; }); if (at) return true; await p.waitForTimeout(60); } return false; };
  // A page that freezes answers nothing, and the calls below would wait for it for ever: say where it is stuck and what came before.
  let beat = Date.now(), stack = ''; await cdp.send('Debugger.enable'); cdp.on('Debugger.paused', e => { stack = e.callFrames.slice(0, 6).map(c => (c.functionName || '?') + ' ' + c.url.split('/').pop() + ':' + (c.location.lineNumber + 1) + ':' + c.location.columnNumber).join(' < '); cdp.send('Debugger.resume').catch(() => {}); });
  const watch = setInterval(() => { if (Date.now() - beat < 30000) return; clearInterval(watch); cdp.send('Debugger.pause').catch(() => {}); setTimeout(() => { console.log('FAIL seed ' + seed + ', stuck at step ' + n + (stack ? ' in ' + stack : ', page idle') + '\n         after: ' + trail.slice(-12).join(' > ')); process.exit(1); }, 5000); }, 1000);
  const t0 = Date.now(); let n = 0, first = null, last = null;
  while (Date.now() - t0 < LONG) {
    n++; beat = Date.now(); let s; try { s = await p.evaluate(look); } catch (e) { if (/context was destroyed|navigation/.test(e.message)) { await p.waitForTimeout(300); continue; } bad('looking failed: ' + e.message.split('\n')[0]); break; }
    if (s.out.some(o => o === 'nothing to press')) { await p.waitForTimeout(700); s = await p.evaluate(look); } s.out.forEach(bad);
    const r = R();
    try {
      if (r < .74 && s.spots.length) { const x = pick(s.spots); trail.push(s.where + ' tap ' + x[2] + (x[3] ? ' (' + x[3] + ')' : '')); await p.mouse.click(x[0], x[1], { clickCount: R() < .1 ? 2 : 1 }); if (x[3] && !/range|checkbox|file/.test(x[3])) { const w = pick(WORDS); trail.push('type ' + w.slice(0, 20)); await p.keyboard.insertText(w); if (R() < .4) await p.keyboard.press('Enter'); } }
      else if (r < .82) { const y = Math.round((R() - .35) * size[1] * 1.6); trail.push('scroll ' + y); await p.mouse.move(size[0] / 2, size[1] / 2); await p.mouse.wheel(0, y); }
      else if (r < .87) { trail.push('drag'); await p.mouse.move(R() * size[0], R() * size[1]); await p.mouse.down(); await p.mouse.move(R() * size[0], R() * size[1], { steps: 4 }); await p.mouse.up(); }
      else if (r < .93) { trail.push('back'); await p.evaluate(() => { Engram.back(); }); }
      else if (r < .95) { trail.push('leave and return'); await p.evaluate(() => { Engram.leaving(); document.dispatchEvent(new Event('visibilitychange')); }); }
      else if (r < .96) { const z = pick(SIZES); trail.push('turn to ' + z); size[0] = z[0]; size[1] = z[1]; await p.setViewportSize({ width: z[0], height: z[1] }); }
      else if (r < .97) { trail.push('restart'); await p.waitForTimeout(400); const a = await p.evaluate(() => { Engram.leaving(); const S = Engram.state(); return JSON.stringify([S.progress, S.srs, S.days, S.folders, S.settings]).replace(/"ms":\d+/g, ''); }); await p.reload(); await p.waitForFunction('window.Engram && Engram.state && Engram.state()'); const z = await p.evaluate(() => { const S = Engram.state(); return JSON.stringify([S.progress, S.srs, S.days, S.folders, S.settings]).replace(/"ms":\d+/g, ''); }); if (a !== z) { let i = 0; while (a[i] === z[i]) i++; bad('after a restart: ' + a.slice(Math.max(0, i - 60), i + 60) + '  became  ' + z.slice(Math.max(0, i - 60), i + 60)); } }
      else { trail.push('home'); if (!await home()) bad('Back does not lead home'); else if (!first && n > 150) first = await size0(); else if (first) last = await size0(); }
    } catch (e) { bad('stopped: ' + e.message.split('\n')[0]); }
    await p.waitForTimeout(R() < .2 ? 320 : 25);
  }
  if (last && (last.nodes > first.nodes * 3 + 6000 || last.listeners > first.listeners * 3 + 1500 || last.mb > first.mb + 60)) bad('memory grows: ' + JSON.stringify(first) + ' to ' + JSON.stringify(last));
  await ctx.close(); clearInterval(watch); console.log((found.length ? 'FAIL' : 'ok  ') + ' seed ' + seed + ', ' + n + ' steps' + (last ? ', ' + Math.round(first.mb) + ' to ' + Math.round(last.mb) + ' MB' : ''));
  found.forEach(f => console.log('     ' + f[0] + '\n         after: ' + f[1].join(' > '))); return found.length;
}
(async () => {
  const b = await chromium.launch(), bad = (await Promise.all(seeds.map((s, i) => run(b, s, PORT + i)))).reduce((a, x) => a + x, 0); await b.close();
  console.log(bad ? bad + ' problems' : 'nothing broke'); process.exit(bad ? 1 : 0);
})();
