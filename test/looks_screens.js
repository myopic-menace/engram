/* Walks every screen and sheet the way a thumb would and looks at each one: a view, everything its buttons open, and what those open.
   Flags what a person would notice: things off the screen, cut or covered words, words that touch their card's edge or each other,
   buttons too small to hit, a list whose end hides behind the tab bar, a screen that Back does not leave.
   Then the longest questions of every kind, before and after an answer.
   Run: node test/looks_screens.js [size ...]   (exits 1 when something is wrong; SHOTS=<folder> saves every screen, ONLY=questions or ONLY=play skips the rest) */
const { chromium } = require('playwright'), { spawn } = require('child_process'), fs = require('fs'), path = require('path'), seed = require('./looks_seed');
const ROOT = path.dirname(__dirname), PORT = +process.env.PORT || 8951, SHOTS = process.env.SHOTS;
// name: [width, height, lesson text size]
const SIZES = { phone: [393, 852, 1], big: [393, 852, 1.3], small: [320, 640, 1.3], side: [780, 360, 1], laptop: [1280, 760, 1] };
const names = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(SIZES);
const COURSES = fs.readdirSync(ROOT + '/course-src');
const SKIP = /import|export|restore|back ?up|share|reload|reinstall|diagnos|copy/i; // these leave the app or wait for a file

const audit = () => {
  const out = [], W = innerWidth, H = innerHeight, stack = document.querySelectorAll('.sheet.on'), root = stack[stack.length - 1] || document.querySelector('.pad') || document.querySelector('#duel.on') || document.querySelector('#player.on') || document.querySelector('#view');
  if (document.documentElement.scrollWidth > W + 1) out.push('the page is wider than the screen');
  const T = root.innerText, m = /undefined|NaN|\[object|\bnull\b|\{=/.exec(T); if (m) out.push('odd words: ' + T.slice(Math.max(0, m.index - 30), m.index + 30));
  const name = e => (typeof e.className === 'string' ? e.tagName.toLowerCase() + '.' + e.className.trim().split(/\s+/).join('.') : 'svg') + ' "' + (e.innerText || e.getAttribute('aria-label') || '').slice(0, 36).replace(/\n/g, '|') + '"';
  const sideways = e => { for (let p = e.parentElement; p && p !== document.body; p = p.parentElement) if (/(auto|scroll)/.test(getComputedStyle(p).overflowX) && p.scrollWidth > p.clientWidth + 1) return true; return false; };
  const hidden = e => { if (e.checkVisibility && !e.checkVisibility()) return true; for (let p = e; p && p !== document.body; p = p.parentElement) { const c = getComputedStyle(p); if (c.visibility === 'hidden' || c.display === 'none' || +c.opacity < .05) return true; } return false; };
  const all = [...root.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && !(e.closest('svg') && e.tagName !== 'svg') && !e.closest('.katex,.graph,.art,[aria-hidden=true],iframe,.eltable,.ptable') && !hidden(e); });
  const words = []; // each run of text, with the box it really takes up
  all.forEach(e => {
    const r = e.getBoundingClientRect(), cs = getComputedStyle(e);
    if ((r.right > W + 1 || r.left < -1) && (e.matches('button,input,textarea,img,video') || [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) && !sideways(e) && !(e.parentElement && root.contains(e.parentElement) && (e.parentElement.getBoundingClientRect().right > W + 1 || e.parentElement.getBoundingClientRect().left < -1) && e.parentElement !== root)) out.push('off the screen: ' + name(e) + ' ' + Math.round(r.left) + '..' + Math.round(r.right));
    const more = getComputedStyle(e, '::after'), ext = more.content !== 'none' && more.position === 'absolute' ? -(parseFloat(more.top) || 0) * 2 : 0; // a wider place to tap, drawn around it
    if (e.matches('button,[role=button],input:not([type=range]):not([type=checkbox]),a[href],summary') && (r.width < 30 || r.height + Math.max(0, ext) < 26)) out.push('small to tap ' + Math.round(r.width) + 'x' + Math.round(r.height) + ': ' + name(e));
    if (/INPUT|TEXTAREA|SELECT|SVG/i.test(e.tagName)) return;
    [...e.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).forEach(n => { const g = document.createRange(); g.selectNodeContents(n); const b = g.getBoundingClientRect(); if (b.width && b.height) words.push({ e, b, s: n.textContent.trim().slice(0, 36), size: parseFloat(cs.fontSize), rects: [...g.getClientRects()].map(q => ({ left: q.left, right: q.right, top: q.top + q.height * .2, bottom: q.bottom - q.height * .2 })) }); });
  });
  const seen = new Set();
  words.forEach(w => {
    if (w.size < 9.5) out.push('tiny ' + w.size.toFixed(1) + 'px: "' + w.s + '"');
    // the nearest box that cuts, and the nearest one with an edge you can see
    for (let p = w.e, edge = false; p && root.contains(p); p = p.parentElement) {
      const c = getComputedStyle(p), r = p.getBoundingClientRect();
      const cx = /hidden|clip/.test(c.overflowX) && p !== root, cy = /hidden|clip/.test(c.overflowY) && p !== root;
      if (cx || cy) {
        const x = cx ? Math.max(r.left - w.b.left, w.b.right - r.right) : 0, y = cy ? Math.max(r.top - w.b.top, w.b.bottom - r.bottom) : 0;
        if (!seen.has(w) && (x > 2 || y > w.size * .35)) { seen.add(w); const soft = c.textOverflow === 'ellipsis' || c.webkitLineClamp !== 'none'; if (!soft || /^H\d$/.test(w.e.tagName) || w.e.closest('button.btn')) out.push((soft ? 'shortened: "' : 'cut: "') + w.s + '" in ' + name(p).split(' "')[0]); }
        const s = q => ({ left: cx ? Math.max(q.left, r.left) : q.left, right: cx ? Math.min(q.right, r.right) : q.right, top: cy ? Math.max(q.top, r.top) : q.top, bottom: cy ? Math.min(q.bottom, r.bottom) : q.bottom });
        w.b = s(w.b); w.rects = w.rects.map(s).filter(q => q.right > q.left && q.bottom > q.top); // what's left to see
      }
      if (/(auto|scroll)/.test(c.overflowX) && p.scrollWidth > p.clientWidth + 1) break;
      const line = parseFloat(c.borderLeftWidth) && !/, 0\)$|transparent/.test(c.borderLeftColor), fill = c.backgroundImage !== 'none' || !/, 0\)$|transparent/.test(c.backgroundColor);
      if (!edge && p !== root && r.width > 40 && r.height > 18 && (line || fill) && parseFloat(c.borderTopLeftRadius) > 3) { edge = true; const gap = Math.min(w.b.left - r.left, r.right - w.b.right), up = Math.min(w.b.top - r.top, r.bottom - w.b.bottom) + (parseFloat(getComputedStyle(w.e).lineHeight) - w.size) / 3; if (gap < 5 && gap > -40) out.push('close to its edge (' + Math.round(gap) + 'px): "' + w.s + '" in ' + name(p).split(' "')[0]); else if (up < -1) out.push('taller than its box: "' + w.s + '" in ' + name(p).split(' "')[0]); }
    }
  });
  for (let i = 0; i < words.length; i++) for (let j = i + 1; j < words.length; j++) {
    const a = words[i], b = words[j]; if (a.e.contains(b.e) || b.e.contains(a.e) || a.e.closest('.face') && b.e.closest('.face') || a.e.closest('.pfoot,.fb') !== b.e.closest('.pfoot,.fb')) continue;
    if (a.rects.some(p => b.rects.some(q => Math.min(p.right, q.right) - Math.max(p.left, q.left) > 2 && Math.min(p.bottom, q.bottom) - Math.max(p.top, q.top) > Math.min(p.bottom - p.top, q.bottom - q.top) * .3))) out.push('words over words: "' + a.s + '" / "' + b.s + '"');
  }
  // what's left to see of a button that is partly scrolled away
  const left = e => { const r = e.getBoundingClientRect(), p = e.closest('.pbody'), q = p && p.getBoundingClientRect(); return q ? { left: r.left, right: r.right, top: Math.max(r.top, q.top), bottom: Math.min(r.bottom, q.bottom) } : r; };
  const bs = all.filter(e => e.matches('button,input:not([type=range]),textarea') && !e.closest('.el,.match,.eltable,.ptable,.pfoot,.fb'));
  for (let i = 0; i < bs.length; i++) for (let j = i + 1; j < bs.length; j++) { if (bs[i].contains(bs[j]) || bs[j].contains(bs[i]) || bs[i].closest('.face') !== bs[j].closest('.face')) continue; const a = left(bs[i]), b = left(bs[j]); if (Math.min(a.right, b.right) - Math.max(a.left, b.left) > 4 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 4) out.push('buttons overlap: ' + name(bs[i]) + ' / ' + name(bs[j])); }
  // scroll to the end: the last thing on the screen has to come out from behind the tab bar or the footer
  const fb = root.querySelector('.fb.on'), good = fb && !root.querySelector('.scene') && root.querySelector('.opt.right'); if (good && good.getBoundingClientRect().bottom > fb.getBoundingClientRect().top + 2) out.push('the right answer is behind the feedback: "' + good.innerText.trim().slice(0, 30) + '"');
  const box = root.matches('.sheet') ? root : root.id === 'player' ? root.querySelector('.pbody') : root;
  if (box) {
    const top = box.scrollTop; box.scrollTop = 1e6; const foot = root.id === 'player' ? root.querySelector('.fb.on') || root.querySelector('.fb.show') || root.querySelector('.pfoot') : root.id === 'view' ? document.querySelector('#tabs') : null;
    const f = foot && foot.getBoundingClientRect(), low = f && f.top > H / 2 && f.height ? f.top : Math.min(H, box.getBoundingClientRect().bottom);
    const last = words.filter(w => box.contains(w.e) && !w.e.closest('.pfoot,.fb')).map(w => { const g = document.createRange(); g.selectNodeContents(w.e); return [g.getBoundingClientRect().bottom, w.s]; }).sort((a, b) => b[0] - a[0])[0];
    if (last && last[0] > low + 1) out.push('its end stays hidden: "' + last[1] + '" ' + Math.round(last[0] - low) + 'px');
    box.scrollTop = top;
  }
  return [...new Set(out)];
};

async function walk(b, sz, url, found) {
  const [w, h, ts] = SIZES[sz], ctx = await b.newContext({ viewport: { width: w, height: h }, reducedMotion: 'reduce', hasTouch: true }), p = await ctx.newPage(); p.setDefaultTimeout(4000);
  let at = '', n = 0; const say = t => { const k = t; (found[k] = found[k] || {}); (found[k][sz] = found[k][sz] || []).push(at); };
  p.on('pageerror', e => say('error: ' + e.message)); p.on('dialog', d => d.dismiss());
  await p.goto(url); await p.waitForFunction('window.Engram && Engram.state && Engram.state()'); await p.waitForTimeout(300); const deck = await seed(p);
  await p.evaluate(s => { const S = Engram.state(); S.settings.textScale = s; S.settings.reduceMotion = true; document.documentElement.style.setProperty('--ts', s); Engram.Milestones.toast = () => {}; window.open = () => null; window.keep = JSON.stringify(S); window.cards = JSON.stringify(Engram.courses()); }, ts);
  // a sheet still sliding in on a slow machine is not where it will be
  const still = () => p.evaluate(() => Promise.race([Promise.all([...document.querySelectorAll('.sheet.on')].flatMap(s => s.getAnimations()).map(a => a.finished.catch(() => {}))), new Promise(r => setTimeout(r, 2000))]).then(() => {}));
  const look = async tag => { at = tag; await still(); (await p.evaluate(audit)).forEach(say); if (SHOTS) await p.screenshot({ path: SHOTS + '/' + sz + '-' + String(++n).padStart(3, '0') + '-' + tag.replace(/\W+/g, '_').slice(0, 70) + '.png' }); };
  const start = ([v, a]) => p.evaluate(([v, a]) => { let i = 9; while (Engram.ui.closeSheet() && i--); document.querySelectorAll('.sheet:not(.on)').forEach(e => e.remove()); const S = Engram.state(), was = JSON.parse(window.keep); if (Engram.Duel.isOpen()) Engram.Duel.end(); Object.keys(S).forEach(k => { delete S[k]; }); Object.assign(S, was); if (Engram.Player.isOpen()) Engram.Player.requestClose(); Engram.go('today'); Object.keys(Engram.h.opened).forEach(k => { delete Engram.h.opened[k]; }); if (v === 'today') Engram.refresh(); else Engram.go(v, a); document.querySelector('#view').scrollTop = 0; }, [v, a]);
  // where we are, said so that the same place reached twice looks the same
  const where = () => p.evaluate(() => { const s = document.querySelectorAll('.sheet.on'), t = s[s.length - 1]; if (t) return 'sheet ' + (t.querySelector('h3') || t).innerText.slice(0, 40) + ' ' + t.querySelectorAll('button').length; if (Engram.Duel.isOpen()) return 'duel'; if (Engram.Player.isOpen()) return 'player ' + (Engram.Player._cur() || {}).kind + ' ' + (Engram.Player._cur() || {}).mode; const v = document.querySelector('#view'); return 'view ' + (v.querySelector('h1,h2') || v).innerText.slice(0, 40) + ' ' + v.children.length + ' ' + [...v.querySelectorAll('button')].filter(b => b.offsetParent).length; });
  const buttons = () => p.evaluate(() => { const s = document.querySelectorAll('.sheet.on'), t = s[s.length - 1]; if (t && t.classList.contains('center')) return []; const root = t || (document.querySelector('#duel.on, #player.on') ? null : document.querySelector('#view')); if (!root) return []; const kinds = {}; return [...root.querySelectorAll('button,[role=button],[data-act],[data-go],[data-course],[data-lesson]')].map((e, i) => { const r = e.getBoundingClientRect(), k = e.tagName + e.className.replace(/\b(on|sel|locked|done)\b/g, '') + Object.keys(e.dataset).join() + (e.dataset.act || e.dataset.go || e.dataset.set || (e.dataset.fold || '').split('|')[0] || e.id || ''); kinds[k] = (kinds[k] || 0) + 1; return { i, t: (e.getAttribute('aria-label') || e.innerText || '').trim().slice(0, 40).replace(/\s+/g, ' '), k, n: kinds[k], ok: r.width > 0 && r.height > 0 && !e.disabled }; }).filter(x => x.ok); });
  const press = i => p.evaluate(i => { const s = document.querySelectorAll('.sheet.on'), root = s[s.length - 1] || document.querySelector('#view'), e = root.querySelectorAll('button,[role=button],[data-act],[data-go],[data-course],[data-lesson]')[i]; if (e) e.click(); }, i);
  const bio = 'ev.biology2', seenPlaces = new Set(), LIB = ['classic', 'cards', 'shelf', 'compact', 'journey'];
  const roots = [['today'], ['library'], ['course', bio], ['course', 'ev.mathematics2'], ['deck', deck], ['notebook', bio], ['review'], ['stats'], ['settings'], ['collection'], ['card', deck + '|c0'], ['card', deck + '|'], ['cardlist', deck], ['deck', 'deck.fossils'], ['label', deck + '|img/map.png']];
  for (const v of process.env.ONLY ? [] : LIB) { await start(['today']); await p.evaluate(v => { Engram.state().settings.libView = v; Engram.go('library'); }, v); await p.waitForTimeout(250); await look('library as ' + v); }
  for (const r of process.env.ONLY ? [] : roots) {
    const todo = [[]];
    while (todo.length) {
      const way = todo.shift(), tag = r[0] + (r[1] && r[1].indexOf('|') < 0 ? ' ' + r[1].replace(/^d.*-.*/, 'deck') : '') + way.map(x => ' > ' + x.t).join('');
      at = tag; await start(r); await p.waitForTimeout(r[0] === 'notebook' ? 500 : 120);
      const home = await where(); let before = home;
      for (const x of way) { before = await where(); await press(x.i); await p.waitForTimeout(280); }
      const here = await where(); if (way.length && (here === before || seenPlaces.has(here))) continue;
      if (!seenPlaces.has(here)) { seenPlaces.add(here); await look(tag); }
      if (way.length < 2) (await buttons()).filter(x => !SKIP.test(x.t) && x.n <= 2).forEach(x => todo.push(way.concat([x])));
      if (way.length) { // Back leads out, one step at a time
        let k = 0, now = here; while (k++ < 8 && await p.evaluate(() => { const c = Engram.Player._cur(); return Engram.back() && !(c && c.finished); })) { await p.waitForTimeout(120); }
        now = await p.evaluate(() => document.querySelectorAll('.sheet.on').length + ' ' + (Engram.Player.isOpen() || Engram.Duel.isOpen())); if (now !== '0 false') say('Back does not lead out: ' + here);
      }
    }
  }
  // the longest questions of every kind
  const kinds = await p.evaluate(async () => { const o = {}; for (const c of Object.keys(Engram.courses())) for (const u of Engram.courses()[c].units || []) for (const l of u.lessons) (await Engram.loadLesson(c, l.id)).steps.forEach((x, i) => { const k = x.type + (x.pic ? ' with a picture' : ''); (o[k] = o[k] || []).push([c, l.id, i, JSON.stringify([x.prompt, x.options, x.items, x.pairs, x.frames && x.frames.map(f => f.md), x.text, x.md]).length]); }); Object.keys(o).forEach(k => { o[k] = o[k].sort((a, b) => b[3] - a[3]).slice(0, 3).concat(o[k].slice(-1)); }); return o; });
  for (const k of process.env.ONLY === 'play' ? [] : Object.keys(kinds)) for (const [c, l, i] of kinds[k]) {
    at = 'question ' + k + ' ' + l + ' #' + i; await start(['today']);
    await p.evaluate(([c, l]) => Engram.Player.startLesson(c, l, { fresh: true }), [c, l]); await p.waitForFunction('Engram.Player._cur() && document.querySelector("#player.on")').catch(() => {}); await p.waitForTimeout(150);
    const t = await p.evaluate(i => { const c = Engram.Player._cur(), s = c.lesson.steps[i], n = c.queue.findIndex(e => e.src === s); if (n > 0) c.queue.splice(0, n); else if (n < 0 && c.pool) c.queue = [c.pool.make(s, { pool: true })]; c.index = c.maxIndex = 0; Engram.Player.rerender(); return [s.type, s.answer]; }, i); await p.waitForTimeout(t[0] === 'page' ? 600 : 220);
    await look(at);
    if (t[0] === 'scene') { for (let q = 0; q < 7; q++) { const more = await p.evaluate(() => { const b = document.querySelector('#player .pfoot .btn'); if (!b || document.querySelectorAll('#player .scdots i, #player .sdots i').length < 1) return false; const a = Engram.Player._cur().index; if (document.querySelector('#player .scdots i:last-child.on, #player .sdots i:last-child.on')) return false; b.click(); return a === Engram.Player._cur().index; }); if (!more) break; await p.waitForTimeout(120); await look(at + ' frame ' + (q + 2)); } }
    if (/^(choice|truefalse|input)$/.test(t[0])) {
      const check = () => p.evaluate(() => document.querySelector('#player .pfoot .btn').click());
      if (t[0] === 'input') await p.fill('#player input', '99999').catch(() => {}); else await p.evaluate(([y, a]) => { document.querySelectorAll('#player .opt')[y === 'choice' ? ([].concat(a)[0] + 1) % 2 : a ? 1 : 0].click(); }, t);
      const said = () => p.waitForSelector('#player .fb.on', { timeout: 700 }).then(() => true, () => false);
      await p.waitForTimeout(120); await check(); if (!await said()) { await check(); if (!await said()) { say('Check does nothing'); continue; } }
      await p.waitForTimeout(400); await look(at + ' answered');
    }
  }
  for (const m of ['cards', 'type', 'quiz', 'dig', 'rocks']) { at = 'study ' + m; await start(['today']); await p.evaluate(([d, m]) => Engram.Player.startReview(d, m), [deck, m]); await p.waitForTimeout(500); await look(at); if (m === 'cards') { await p.click('#player .pfoot .btn'); await p.waitForTimeout(400); await look(at + ' back'); } if (m === 'type') { await p.fill('.dtype', 'wrong').catch(() => {}); await p.evaluate(() => document.querySelector('#player .pfoot .btn').click()); await p.waitForTimeout(300); await look(at + ' wrong'); } }
  // a label asked on its picture, before and after an answer
  at = 'spot'; await start(['today']); await p.evaluate(d => { const c = Engram.courses()[d]; c.ask = 'name'; c.cards = JSON.parse(window.cards)[d].cards.filter(x => x.box); Engram.Player.startReview(d, 'quiz'); }, deck); await p.waitForSelector('#player .spots [data-at]').catch(() => say('no places to tap')); await p.waitForTimeout(400); await look(at);
  await p.locator('#player .spots [data-at]').first().click({ force: true }); await p.waitForTimeout(500); if (!await p.locator('#player .dres').count()) say('a tap on the picture does nothing'); await look(at + ' answered');
  // scratch paper under a question
  at = 'scratch paper'; await start(['today']); await p.evaluate(() => { const S = Engram.state(), k = Object.keys(S.srs).filter(k => k.startsWith('ev.mathematics2|')); k.forEach(x => { if (x !== k[0]) delete S.srs[x]; }); S.srs[k[0]].due = Engram.today(); Engram.Player.startReview('ev.mathematics2'); }); await p.waitForTimeout(500);
  await p.evaluate(() => { if (!document.querySelector('.padbtn')) { const c = Engram.Player._cur(); Engram.Pad.offer({ key: 'x', step: { type: 'input', numeric: true, prompt: '1 + 1' } }, document.querySelector('#player .step')); } Engram.Pad.open(); }); await p.waitForTimeout(300); await look(at); await p.evaluate(() => { Engram.back(); }); if (await p.evaluate(() => Engram.Pad.isOpen() || !Engram.Player.isOpen())) say('Back does not just put the paper away');
  // two players: the names, waiting, a question, an answer, the end
  const two = 'two players'; at = two; await start(['today']); await p.evaluate(() => Engram.Duel.setup()); await p.waitForTimeout(400); await look(two + ' setup'); await p.click('.sheet.on [data-start]'); await p.waitForSelector('[data-ready]'); await p.waitForTimeout(400); await look(two + ' ready'); for (const i of [0, 1]) await p.click('[data-ready="' + i + '"]');
  for (let q = 0; q < 40; q++) {
    const ph = await p.waitForFunction(() => { const g = Engram.Duel._game(); return g.phase === 'over' ? 'over' : g.phase === 'ask' && g.open[0] && g.open[1] ? 'ask' : 0; }, null, { timeout: 9000 }).then(h => h.jsonValue()); if (ph === 'over') break;
    await look(two + ' question ' + q); await p.evaluate(() => { const g = Engram.Duel._game(); document.querySelectorAll('#duel .h1 [data-pick]')[g.qs[g.at].right].dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, cancelable: true })); }); await p.waitForTimeout(150); if (q < 2) await look(two + ' won ' + q); await p.click('[data-skip]').catch(() => {});
  }
  await p.waitForTimeout(400); await look(two + ' over'); await p.evaluate(() => document.querySelector('#duel .h1 [data-log]').click()); await p.waitForTimeout(400); await look(two + ' answers');
  await ctx.close(); return seenPlaces.size;
}

(async () => {
  const srv = spawn('python3', [ROOT + '/tools/preview.py', ...COURSES.map(c => ROOT + '/course-src/' + c), '--no-open', '--port=' + PORT], { stdio: 'ignore' }), url = 'http://localhost:' + PORT + '/', found = {};
  if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
  try {
    for (let i = 0; i < 100; i++) { try { await fetch(url); break; } catch (e) { await new Promise(r => setTimeout(r, 100)); } }
    const b = await chromium.launch({ args: ['--font-render-hinting=none'] }), n = await Promise.all(names.map(s => walk(b, s, url, found).catch(e => { console.error(e.stack); found['the walk stopped: ' + e.message.split('\n')[0]] = { [s]: ['?'] }; return 0; })));
    await b.close(); console.log('looked at', names.map((s, i) => s + ' ' + n[i]).join(', '), 'places');
  } finally { srv.kill(); }
  const ks = Object.keys(found).sort(); ks.forEach(k => console.log(k + '\n      ' + Object.keys(found[k]).map(s => s + ': ' + [...new Set(found[k][s])].slice(0, 2).join('; ') + (found[k][s].length > 2 ? ' +' + (found[k][s].length - 2) : '')).join(' | ')));
  console.log(ks.length ? ks.length + ' problems' : 'every screen is fine'); process.exit(ks.length ? 1 : 0);
})();
