/* Looks at every picture in the courses: each frame of every scene, and every picture under a question, before and after the answer.
   Flags words that run into each other, run out of the picture, or can't be told from the shape behind them.
   Run: node test/looks_pictures.js [course-folder-name ...]   (exits 1 when something is wrong; SHOTS=<folder> saves a picture of each find) */
const { chromium } = require('playwright'), { spawn } = require('child_process'), fs = require('fs'), path = require('path');
const ROOT = path.dirname(__dirname), PORT = +process.env.PORT || 8931, SHOTS = process.env.SHOTS;
const names = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(ROOT + '/course-src').filter(c => !c.startsWith('deck-'));

/* Runs in the page. Returns [lesson, step, frame, problem] for one course. */
const look = async cid => {
  const E = Engram, out = [], host = document.createElement('div');
  host.style.cssText = 'position:fixed;left:0;top:0;width:340px;z-index:9999;background:#0E1528'; document.body.appendChild(host); E.motionOff = () => true;
  const lum = c => { const a = c.map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * a[0] + .7152 * a[1] + .0722 * a[2]; };
  const rgb = s => { const m = /#([0-9a-f]{6})/i.exec(s); return m ? [0, 2, 4].map(i => parseInt(m[1].substr(i, 2), 16)) : (/\d+/.test(s) ? s.match(/[\d.]+/g).slice(0, 3).map(Number) : null); };
  const seenAt = n => { let o = 1; for (let p = n; p && p.tagName !== 'svg'; p = p.parentElement) o *= +(p.getAttribute('opacity') || 1) * (p === n ? +(p.getAttribute('fill-opacity') || 1) : 1); return o; };
  /* The colour behind a point: every shape under it, mixed over the dark card. */
  const behind = (text, x, y) => {
    const svg = text.closest('svg'), below = document.elementsFromPoint(x, y).filter(n => svg.contains(n) && n !== svg && n.tagName !== 'text' && (text.compareDocumentPosition(n) & 2)).reverse();
    let c = [24, 32, 56];
    below.forEach(n => {
      const f = getComputedStyle(n).fill, g = /url\("?#([^")]+)/.exec(f); let col = null;
      if (g) { const st = document.getElementById(g[1]).querySelectorAll('stop'), a = rgb(st[1].getAttribute('stop-color')), b = rgb(st[2].getAttribute('stop-color')); col = a.map((v, i) => v * .6 + b[i] * .4); } else if (f !== 'none') col = rgb(f);
      if (col) { const o = seenAt(n); c = c.map((v, i) => v * (1 - o) + col[i] * o); }
    });
    return c;
  };
  const check = (where, frame) => {
    const svg = host.querySelector('svg'), S = svg.getBoundingClientRect(), bad = t => out.push([...where, frame, t]);
    const T = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim() && seenAt(t) > .3).map(t => { const q = t.getBoundingClientRect(), size = parseFloat(t.style.fontSize) || 16, up = /rotate\((-90|90)\)/.test(t.parentElement.getAttribute('transform') || ''), i = (up ? q.width : q.height) * .2; // the letters fill the middle of their line
      const r = up ? { left: q.left + i, right: q.right - i, top: q.top, height: q.width, width: q.width - 2 * i } : q; return { t, r, size, s: t.textContent.trim(), top: up ? q.top : q.top + i, bot: up ? q.bottom : q.bottom - i }; });
    T.forEach((a, i) => {
      if (a.r.left < S.left + 3 || a.r.right > S.right - 3 || a.top < S.top + 3 || a.bot > S.bottom - 3) bad('too close to the edge: "' + a.s + '" ' + Math.round(Math.min(a.r.left - S.left, S.right - a.r.right, a.top - S.top, S.bottom - a.bot)) + 'px');
      if (a.r.height < 11) bad('tiny: "' + a.s + '" ' + Math.round(a.r.height) + 'px');
      for (let j = i + 1; j < T.length; j++) { const b = T[j], x = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), y = Math.min(a.bot, b.bot) - Math.max(a.top, b.top); if (x > 1.5 && y > 1.5) bad('words over words: "' + a.s + '" / "' + b.s + '"'); else if (y > 4 && x > -3 && Math.abs(a.size - b.size) < 2 && Math.abs(a.r.top - b.r.top) < 3 && !/^[×=+−÷·→≈]/.test(a.s + b.s) && !/^[×=+−÷·→≈]/.test(b.s)) bad('words touch: "' + a.s + '" / "' + b.s + '"'); }
      const fg = rgb(getComputedStyle(a.t).fill), o = seenAt(a.t); if (!fg) return;
      let low = 0, n = 0, worst = 99; for (let q = 1; q < 8; q++) { const bg = behind(a.t, a.r.left + a.r.width * q / 8, (a.top + a.bot) / 2), l1 = lum(fg.map((v, i) => v * o + bg[i] * (1 - o))), l2 = lum(bg), c = (Math.max(l1, l2) + .05) / (Math.min(l1, l2) + .05); n++; worst = Math.min(worst, c); if (c < 2.5) low++; }
      if (low / n > .25) bad('hard to read on its background: "' + a.s + '" ' + worst.toFixed(1));
    });
  };
  await document.fonts.ready; await Promise.all(['500 16px Jost'].map(f => document.fonts.load(f)));
  for (const u of E.courses()[cid].units) for (const l of u.lessons) {
    const steps = (await E.loadLesson(cid, l.id)).steps;
    for (const s of steps) {
      const show = (spec, opt, sets, tag) => { host.textContent = ''; const sc = E.Scene.mount(host, spec, opt); sets.forEach(([n, f]) => { f && f(sc); check([l.id, s.id], n); }); sc.destroy(); };
      if (s.type === 'scene') show(s, {}, s.frames.map((f, k) => [k, sc => sc.go(k)]));
      if (s.pic) {
        const spec = s.pic.items ? s.pic : steps.filter(x => x.id === s.pic.scene)[0], opt = { frame: s.pic.frame || 0, set: s.pic.set }, sets = [['question', null]];
        if (s.after) sets.push(['after', sc => sc.show(s.after)]);
        Object.keys(s.shows || {}).forEach(k => sets.push(['shows ' + k, sc => sc.show(s.shows[k][0] || s.shows[k].set || s.shows[k])]));
        show(spec, opt, sets);
      }
    }
  }
  host.remove(); return out;
};

(async () => {
  const srv = spawn('python3', [ROOT + '/tools/preview.py', ...names.map(c => ROOT + '/course-src/' + c), '--no-open', '--port=' + PORT], { stdio: 'ignore' });
  let bad = 0;
  try {
    const url = 'http://localhost:' + PORT + '/'; for (let i = 0; i < 100; i++) { try { await fetch(url); break; } catch (e) { await new Promise(r => setTimeout(r, 100)); } }
    const b = await chromium.launch({ args: ['--font-render-hinting=none'] });
    await Promise.all(names.map(async c => {
      const id = JSON.parse(fs.readFileSync(ROOT + '/course-src/' + c + '/course.json')).id, p = await b.newPage({ viewport: { width: 393, height: 852 } });
      await p.goto(url); await p.waitForFunction('window.Engram && Engram.state && Engram.state()');
      const found = await p.evaluate(look, id), by = {};
      found.forEach(([l, s, f, t]) => { const k = c + ' ' + l + '/' + s + ' ' + t; (by[k] = by[k] || []).push(f); });
      Object.keys(by).forEach(k => { bad++; console.log(k + '  [' + by[k].join(', ') + ']'); });
    }));
    await b.close();
  } finally { srv.kill(); }
  console.log(bad ? bad + ' problems' : 'every picture is fine'); process.exit(bad ? 1 : 0);
})();
