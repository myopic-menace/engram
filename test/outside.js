/* What happens around the app, and what its settings really do, on a make-believe phone (fake_phone.js):
   a full phone, a damaged save, saves from old versions with parts missing, leaving in the middle of a question, midnight, turning the phone,
   files opened from other apps, a voice that isn't there, a course that is gone; then every setting, checked by what it changes.
   Nothing may fail without saying so. Run: node test/outside.js [part of a name ...]   (exits 1 when something is wrong) */
const { chromium } = require('playwright'), { spawn } = require('child_process'), path = require('path'), assert = require('assert'), fake = require('./fake_phone'), seed = require('./looks_seed');
const ROOT = path.dirname(__dirname), PORT = +process.env.PORT || 8981, CS = ['biology', 'mathematics', 'calculus-first-look', 'deck-fossils', 'sampler'], URL0 = 'http://localhost:' + PORT + '/', only = process.argv.slice(2);
const BIO = 'ev.biology2', T = [];
const check = (name, f, opt) => T.push([name, f, opt || {}]);
const said = async (p, re) => { await p.waitForFunction(s => new RegExp(s).test((document.querySelector('#toast.on') || {}).textContent || ''), re.source, { timeout: 3000 }).catch(async () => { throw new Error('never says ' + re + ', but: ' + await p.evaluate(() => document.querySelector('#toast').textContent)); }); };
const lesson = async (p, n) => { await p.evaluate(([c, n]) => { return Engram.Player.startLesson(c, Engram.courses()[c].units[0].lessons[0].id, { fresh: true }); }, [BIO, n]); await p.waitForFunction('Engram.Player._cur()'); };
const go = (p, r, a) => p.evaluate(([r, a]) => { Engram.go(r, a); return new Promise(f => setTimeout(f, 120)); }, [r, a]);
const views = async p => { for (const [r, a] of [['today'], ['library'], ['course', BIO], ['review'], ['stats'], ['settings'], ['collection'], ['notebook', BIO]]) { await go(p, r, a); const t = await p.evaluate(() => document.querySelector('.view:not(.leave)').innerText); assert(t.length > 20, r + ' is empty'); assert(!/undefined|NaN|\[object|Invalid Date/.test(t), r + ' says ' + (/.{0,30}(undefined|NaN|\[object|Invalid Date).{0,30}/.exec(t) || [])[0]); } };

/* ---------- around the app ---------- */
check('a full phone: says that progress is not saved, once, and that it is again', async p => {
  await p.evaluate(() => { phone.fail('saveState', { ok: false, error: 'this device is full. Free up some space and try again.' }); Engram.save(true); }); await said(p, /isn't being saved: this device is full/);
  await p.evaluate(() => { document.querySelector('#toast').textContent = ''; Engram.save(true); }); assert.equal(await p.textContent('#toast'), '', 'says it on every save');
  await p.evaluate(() => { phone.fail('saveState', null); Engram.save(true); }); await said(p, /saved again/);
});
check('a damaged save: says so and offers the backup', async p => {
  await p.waitForSelector('.sheet.on'); assert(/can't be read/.test(await p.textContent('.sheet.on'))); assert.equal((await p.evaluate(() => phone.asked('autoBackup'))).length, 0);
  await p.evaluate(() => { phone.backup = { ok: true, state: JSON.stringify({ v: 2, days: { '2026-01-02': { lessons: 3, answered: 4, correct: 4, steps: 9 } }, progress: { 'ev.biology2': {} } }) }; });
  await p.click('.sheet.on .btn.primary'); await said(p, /Backup restored/); assert.equal(await p.evaluate(() => Engram.state().days['2026-01-02'].lessons), 3); assert.equal((await p.evaluate(() => phone.asked('autoBackup'))).length, 0, 'an empty copy beside the good ones');
}, { state: 'damaged' });
check('a first start says nothing about lost progress', async p => { assert.equal(await p.evaluate(() => document.querySelectorAll('.sheet.on').length), 0); await views(p); });
check('a save from version 1.1 comes up whole', async p => {
  await views(p); const s = await p.evaluate(() => { const S = Engram.state(); return [S.progress['engram.calculus-first-look'].limits.best, S.folders[0].name, S.days['2026-11-13'].lessons, Object.keys(S.srs).length, S.settings.retention]; });
  assert.deepEqual(s, [.8, 'Fundamentals', 2, 2, .9]);
}, { state: JSON.stringify({ v: 1, settings: { accent: '#86DCCB', dailyLessons: 2, reviewBatch: 20 }, folders: [{ id: 'f1', name: 'Fundamentals', open: true }], meta: { 'engram.calculus-first-look': { folder: 'f1', added: 1 } }, progress: { 'engram.calculus-first-look': { limits: { done: 1, last: 1, best: .8, runs: 1 } } },
  srs: { 'engram.calculus-first-look|what-is-calculus|odometer': { due: '2026-11-10', ivl: 6, ease: 2.6, reps: 2, lapses: 0, last: '2026-11-04' }, 'engram.calculus-first-look|limits|hole-limit': { due: '2026-11-10', ivl: 1, ease: 2.3, reps: 1, lapses: 1, last: '2026-11-09' } }, days: { '2026-11-13': { lessons: 2, answered: 8, correct: 7, ms: 3e5, steps: 12, dueStart: 0 } }, pages: {}, created: 1, sampleSeeded: true }) });
check('a save with any one part missing or empty still opens every screen', async p => {
  await seed(p); await lesson(p); await p.evaluate(() => { Engram.Player.keepPlace && Engram.Player.keepPlace(); Engram.save(true); }); const full = await p.evaluate(() => localStorage.getItem('phone-state')), S = JSON.parse(full), errs = p.errs, bad = [];
  const tryIt = async (what, s) => { errs.length = 0; await p.evaluate(t => { Object.defineProperty(document, 'hidden', { value: false, configurable: true }); phone.fail('saveState', { ok: true }); localStorage.setItem('phone-state', t); }, JSON.stringify(s)); await p.reload(); await p.waitForFunction('window.Engram && Engram.state && Engram.state()'); try { await views(p); } catch (e) { bad.push(what + ': ' + e.message.split('\n')[0]); } if (errs.length) bad.push(what + ': ' + errs[0]); };
  for (const k of Object.keys(S)) { const s = JSON.parse(full); delete s[k]; await tryIt('without ' + k, s); if (S[k] && typeof S[k] === 'object') { const e = JSON.parse(full); e[k] = Array.isArray(S[k]) ? [] : {}; await tryIt('empty ' + k, e); } }
  assert.deepEqual(bad, []);
});
check('Two players opens from the very end of the Library', async p => {
  await go(p, 'library'); await p.waitForTimeout(400); await p.mouse.move(196, 400); await p.mouse.wheel(0, 20000); await p.waitForTimeout(500);
  const at = await p.evaluate(() => { const r = document.querySelector('.view:not(.leave) .duelcard').getBoundingClientRect(), x = r.left + r.width / 2, hit = y => !!(document.elementFromPoint(x, y) || document.body).closest('.duelcard'); return { x, y: r.top + r.height / 2, clear: hit(r.top + 3) && hit(r.bottom - 3) }; });
  assert(at.clear, 'something lies over the button'); await p.mouse.click(at.x, at.y); await p.waitForSelector('.sheet.on [data-start]');
});
check('Two players asks only what stands alone, says which lesson it is from, and keeps an answer with bold words in one piece', async p => {
  const r = await p.evaluate(async () => {
    const q = prompt => ({ type: 'choice', prompt, options: ['a', 'b'], answer: 0 }), F = Engram.Duel.fits;
    return { leans: ['So why is the bird fine?', 'What do you do first?', 'Why does it work?', 'They feel fine. Why?', 'Which habit is the same idea?'].filter(t => F(q(t))), fine: ['Why does sweat cool you?', 'A lid on a pot makes water boil sooner. Why?', 'What is sin 180°?', 'Someone is unconscious but breathing. What do you do?'].filter(t => !F(q(t))),
      qs: (await Engram.Duel.gather('ev.biology2', 20)).map(x => [x.from, x.about]) };
  });
  assert.deepEqual(r.leans, []); assert.deepEqual(r.fine, []); assert(r.qs.length >= 20 && r.qs.filter(x => x[1] && x[1] === x[0]).length > 14, JSON.stringify(r.qs));
  await p.evaluate(() => { Engram.Duel.setup('ev.biology2'); }); await p.click('.sheet.on [data-start]'); await p.waitForSelector('[data-ready]'); await p.click('[data-ready="0"]'); await p.click('[data-ready="1"]'); await p.waitForSelector('.dqt', { timeout: 9000 });
  await p.evaluate(() => { const g = Engram.Duel._game(); g.log.push({ q: Object.assign({}, g.qs[0], { opts: ['The <strong>signed area</strong> under f'], right: 0 }), who: 0 }); g.phase = 'over'; document.querySelector('.h1 .dbody').innerHTML = '<button data-log>x</button>'; }); await p.click('[data-log]');
  assert.equal(await p.evaluate(() => { const a = document.querySelector('.dlga'); return a.children.length + a.children[0].innerText; }), '2The signed area under f');
});
check('no scratch paper for fill-in-the-rule questions', async p => { assert.deepEqual(await p.evaluate(() => [Engram.Pad.wants({ type: 'cloze', text: 'For every {{4}} feet up, go 1 foot out. Keep 3 points on.' }), Engram.Pad.wants({ type: 'input', prompt: '12 x 4', answer: 48 })]), [false, true]); });
check('leaving in the middle of a question and being closed keeps the place', async p => {
  await lesson(p); await p.evaluate(() => { const c = Engram.Player._cur(); c.index = c.maxIndex = 2; c.done = 2; Engram.Player.rerender(); }); await p.waitForTimeout(300);
  const at = await p.evaluate(() => { const c = Engram.Player._cur(), at = [c.lesson.id, c.index]; Engram.leaving(); return at; }); await p.reload(); await p.waitForFunction('Engram.state && Engram.state()'); await go(p, 'today');
  const r = await p.evaluate(() => Engram.state().resume); assert(r && r.lid === at[0], 'the lesson is forgotten'); assert(/resume/i.test(await p.innerText('.view:not(.leave)')), 'Today does not offer to resume');
});
check('a half-done question keeps its numbers and what was typed, and the page behind is out of reach', async p => {
  await p.evaluate(async () => { const C = Engram.courses(), c = 'ev.mathematics2'; for (const u of C[c].units) for (const l of u.lessons) { const x = await Engram.loadLesson(c, l.id), i = x.steps.findIndex(s => s.type === 'input' && s.vars && !s.pool && !s.math); if (i < 1) continue; await Engram.Player.startLesson(c, l.id, { fresh: true }); const q = Engram.Player._cur(); q.index = q.maxIndex = q.done = i; Engram.Player.rerender(); window._l = l.id; return; } });
  const at = () => p.evaluate(() => { const c = Engram.Player._cur(); return [JSON.stringify(c.queue[c.index].step._vals), document.querySelector('#player input').value]; }); await p.fill('#player input', '12'); const a = await at(), l = await p.evaluate(() => { Engram.leaving(); return window._l; });
  for (let i = 0; i < 3; i++) { await p.reload(); await p.waitForFunction('Engram.state && Engram.state()'); await p.evaluate(l => Engram.Player.startLesson('ev.mathematics2', l), l); await p.waitForSelector('#player input'); assert.deepEqual(await at(), a); await p.evaluate(() => Engram.leaving()); }
  assert(await p.evaluate(() => document.querySelector('#app').hasAttribute('inert')), 'Tab reaches the page behind'); await p.click('#player [data-x]'); await p.waitForTimeout(400); assert(!await p.evaluate(() => document.querySelector('#app').hasAttribute('inert')), 'the page stays out of reach');
});
check('on its side and on a small phone with large text, the words of every picture are in sight', async p => {
  const ls = await p.evaluate(() => Engram.courses()['ev.biology2'].units.flatMap(u => u.lessons.map(l => l.id))), bad = [];
  for (const [w, h, ts] of [[852, 393, 1], [360, 640, 1.3]]) {
    await p.setViewportSize({ width: w, height: h }); await p.evaluate(ts => { Engram.state().settings.textScale = ts; document.documentElement.style.setProperty('--ts', ts); }, ts);
    for (const l of ls.filter((_, i) => i % 6 === 0)) { await p.waitForTimeout(1010); await p.evaluate(l => Engram.Player.startLesson('ev.biology2', l, { fresh: true }), l); await p.waitForTimeout(450);
      for (let k = 0; k < 6; k++) { const r = await p.evaluate(() => { const e = document.querySelector('#player .scw'); return e && e.lastElementChild.getBoundingClientRect().bottom > document.querySelector('#player .pfoot').getBoundingClientRect().top + 8; }); if (r === null) break; if (r) bad.push(w + 'x' + h + ' ' + l + ' screen ' + (k + 1)); await p.click('#player .pfoot .btn'); await p.waitForTimeout(330); } }
  }
  assert.deepEqual(bad, []);
});
check('a quick second tap never skips a pause, an answer or the end of a lesson', async p => {
  const twice = async sel => { const b = await p.locator(sel).last().boundingBox(); await p.evaluate(([x, y]) => new Promise(f => { const tap = () => { const e = document.elementFromPoint(x, y); if (e) e.click(); }; tap(); setTimeout(() => { tap(); f(); }, 40); }), [b.x + b.width / 2, b.y + b.height - 8]); await p.waitForTimeout(200); };
  await p.evaluate(() => { Engram.state().settings.checkpointEvery = 3; }); await lesson(p); await p.waitForTimeout(350);
  await p.evaluate(() => { const c = Engram.Player._cur(), mk = k => ({ src: { type: 'text', md: 'Words ' + k, _key: 'w' + k }, step: { type: 'text', md: 'Words ' + k }, base: c.queue[0].base, cid: c.cid, lid: c.lesson.id }); c.lesson.steps.forEach(s => { delete s.checkpoint; }); c.queue = [1, 2, 3, 4, 5, 6].map(mk); c.index = c.maxIndex = 0; c.pool = null; c.sinceCp = 2; Engram.Player.rerender(); });
  await p.waitForTimeout(350); await twice('#player .pfoot .btn'); assert(await p.locator('#player .cpwrap').count(), 'the second tap pressed a button on the pause');
  await p.evaluate(() => { const c = Engram.Player._cur(); c.index = c.maxIndex = 5; Engram.Player.rerender(); }); await p.waitForTimeout(350); await twice('#player .pfoot .btn'); assert(await p.locator('#player .done-wrap').count(), 'the second tap closed the end of the lesson');
  await p.waitForTimeout(1000); await p.evaluate(() => { const c = Engram.Decks.list()[0]; Engram.Decks.plan(); const S = Engram.state(); Engram.courses()[c].cards.forEach(x => { S.srs[c + '|card|' + x.id] = EngramLogic.newItem(Engram.today()); }); return Engram.Player.startReview(c, 'type'); });
  await p.waitForSelector('#player .dtype'); await p.fill('#player .dtype', 'nothing like it'); await p.waitForTimeout(350); await twice('#player .pfoot .btn'); assert(await p.locator('#player .dres').count(), 'the second tap skipped the answer');
});
check('an answer being written in your own words is kept on leaving', async p => {
  await lesson(p); await p.evaluate(() => { const c = Engram.Player._cur(), st = { type: 'explain', prompt: 'Why?', model: 'So.', _key: c.lesson.steps[2]._key }; c.queue[2] = Object.assign({}, c.queue[2], { src: st, step: st }); c.index = c.maxIndex = c.done = 2; Engram.Player.rerender(); });
  await p.fill('#player textarea', 'Because it does'); assert.equal(await p.evaluate(() => { Engram.leaving(); return Engram.state().resume.typed; }), 'Because it does');
});
check('a formula that can\'t be read yet is asked again, not graded', async p => {
  await lesson(p); await p.evaluate(() => { const c = Engram.Player._cur(), st = { type: 'input', math: true, prompt: 'Double it', answer: '2x + 2', _key: c.lesson.steps[2]._key }; c.queue[2] = Object.assign({}, c.queue[2], { src: st, step: st }); c.index = c.maxIndex = c.done = 2; Engram.Player.rerender(); });
  await p.fill('#player .mathin', '2(x+1'); await p.waitForTimeout(400); await p.click('#player .pfoot .btn'); await p.waitForTimeout(200); assert(!await p.evaluate(() => Engram.Player._cur().checking), 'graded a half-typed formula');
  await p.fill('#player .mathin', '2(X+1)'); await p.click('#player .pfoot .btn'); await p.waitForTimeout(300); assert(!await p.locator('#player .fb .correct').count() && await p.locator('#player .fb .fbh').count(), 'the same formula was marked wrong');
});
check('words that go on below the edge fade out, and a missed picture stays beside its name', async p => {
  await p.setViewportSize({ width: 740, height: 360 }); await p.evaluate(() => { document.documentElement.style.setProperty('--ts', 1.3); }); await lesson(p);
  await p.evaluate(() => { const c = Engram.Player._cur(), e = c.queue.find(q => q.step.type === 'scene'), f = Object.assign({}, e.step.frames[0], { say: undefined, md: 'Many words here. '.repeat(30) }); const st = Object.assign({}, e.step, { frames: [Object.assign({}, e.step.frames[0], { md: f.md, text: f.md, words: f.md, say: f.md })] }); c.queue[c.index] = Object.assign({}, e, { src: st, step: st }); Engram.Player.rerender(); });
  await p.waitForTimeout(500); assert(await p.evaluate(() => document.querySelector('#player .pbody').classList.contains('more')), 'nothing shows that the words go on'); await p.evaluate(() => { document.querySelector('#player .pbody').scrollTop = 9999; }); await p.waitForTimeout(150); assert(!await p.evaluate(() => document.querySelector('#player .pbody').classList.contains('more')));
  await p.evaluate(() => { Engram.back(); }); await p.setViewportSize({ width: 360, height: 740 }); await p.evaluate(() => { document.documentElement.style.setProperty('--ts', 1); document.querySelectorAll('.sheet.on').forEach(x => x.remove()); const S = Engram.state(), c = 'deck.fossils'; Engram.courses()[c].cards.slice(0, 6).forEach(x => { S.srs[c + '|card|' + x.id] = EngramLogic.newItem(Engram.today()); }); return Engram.Player.startReview(c, 'quiz'); });
  await p.waitForSelector('#player .dimg'); await p.evaluate(() => { const src = document.querySelector('#player .dimg').src, right = Engram.courses()['deck.fossils'].cards.find(x => src.includes(x.img)).front; [...document.querySelectorAll('#player .opt')].find(x => !x.textContent.includes(right)).click(); }); await p.waitForTimeout(400);
  assert.equal(await p.locator('#player .opt').count(), 2); assert(await p.evaluate(() => { const r = document.querySelector('#player .dimg').getBoundingClientRect(), t = document.querySelector('#player .pbody').getBoundingClientRect().top; return r.bottom - Math.max(t, r.top) > 0.5 * r.height; }), 'most of the picture is gone');
});
check('after some reviews the rest are one tap away, then the lesson of the day', async p => {
  await seed(p); const run = async () => { await p.evaluate(() => { const c = Engram.Player._cur(); c.index = c.queue.length - 1; const S = Engram.state(), k = [...new Set(c.queue.map(e => e.srsKey))]; k.forEach(x => { S.srs[x].due = EngramLogic.addDays(Engram.today(), 3); }); Engram.Player.buryCurrent(); }); };
  await p.evaluate(() => { const S = Engram.state(), ks = Engram.dueKeys(); S.settings.reviewBatch = 10; ks.slice(14).forEach(k => { S.srs[k].due = EngramLogic.addDays(Engram.today(), 5); }); S.days[Engram.today()] = { lessons: 0, answered: 1, correct: 1, steps: 1, reviews: 0, ms: 0 }; return Engram.Player.startReview(null); }); await p.waitForFunction('Engram.Player._cur()');
  assert.equal(await p.evaluate(() => Engram.Player._cur().queue.length), 10); await run();
  const next = () => p.evaluate(() => { const c = Engram.Player._cur(); c.shownAt = 0; const b = document.querySelector('#player .pfoot .btn'); return b.textContent; });
  if (!await p.locator('#player .done-wrap').count()) throw new Error('the review does not end');
  assert.equal(await next(), 'Review 4 more'); await p.waitForTimeout(1000); await p.click('#player .pfoot .btn'); await p.waitForFunction('Engram.Player._cur() && Engram.Player._cur().queue.length === 4'); await run();
  assert(/^(Next|Resume) lesson$/.test(await next()), 'no lesson offered: ' + await next()); await p.click('#player [data-donemore]'); assert(/(Next|Resume): \S/.test(await p.innerText('#player .donemore')), 'its name is not behind More');
});
check('midnight passes while the app is open', async p => {
  await go(p, 'today'); const a = await p.textContent('.view:not(.leave) .sub'); await p.clock.setSystemTime(new Date(Date.now() + 864e5)); await p.evaluate(() => Engram.clock()); await p.waitForTimeout(300);
  assert.notEqual(await p.textContent('.view:not(.leave) .sub'), a, 'still shows yesterday');
}, { clock: 1 });
check('turning the phone keeps a half-typed answer', async p => {
  await p.evaluate(async () => { const C = Engram.courses(), c = 'ev.mathematics2'; for (const u of C[c].units) for (const l of u.lessons) { const x = await Engram.loadLesson(c, l.id), i = x.steps.findIndex(s => s.type === 'input'); if (i < 0) continue; await Engram.Player.startLesson(c, l.id, { fresh: true }); const q = Engram.Player._cur(), n = q.queue.findIndex(e => e.src === x.steps[i]); q.queue.splice(0, n); q.index = 0; Engram.Player.rerender(); return; } });
  await p.fill('#player input', '12.5'); await p.setViewportSize({ width: 780, height: 360 }); await p.waitForTimeout(200); assert.equal(await p.inputValue('#player input'), '12.5'); await p.setViewportSize({ width: 393, height: 852 }); await p.evaluate(() => { document.dispatchEvent(new Event('visibilitychange')); }); assert.equal(await p.inputValue('#player input'), '12.5');
});
check('a file from another app that cannot be used says why', async p => { await p.evaluate(() => Engram.afterImport({ ok: false, error: 'No course.json in this zip' })); await p.waitForTimeout(300); assert(/No course\.json/.test(await p.innerText('body')), 'says nothing'); });
check('a file opened before the app is ready is not lost', async p => { assert(/Not a zip/.test(await p.innerText('body')), 'says nothing'); }, { setup: ph => ph.intents.push({ ok: false, error: 'Not a zip file' }) });
check('backups that fail say so', async p => {
  await p.evaluate(() => { phone.fail('exportBackup', { ok: false, error: 'this device is full. Free up some space and try again.' }); Engram.ACTIONS.export(); }); await said(p, /Backup failed: this device is full/);
  await p.evaluate(async () => { Engram.state().progress['ev.biology2'] = {}; Engram.state().autoAt = null; Engram.state().autoMark = null; phone.fail('autoBackup', { ok: false, error: 'this device is full. Free up some space and try again.' }); await Engram.autoBackup(); }); await go(p, 'settings'); assert(/Didn't save/.test(await p.innerText('[data-fold="set.backup"]')), 'the line says nothing'); await p.click('[data-fold="set.backup"]'); assert(/last one didn't save: this device is full/.test(await p.innerText('.view:not(.leave)')));
});
check('a course that is gone leaves no broken screen', async p => {
  await lesson(p); await p.evaluate(() => { Engram.leaving(); Engram.Player.close && Engram.Player.close(); const f = Engram.Bridge.call; Engram.Bridge.call = function (m, a) { const r = f.call(this, m, a); if (m === 'listCourses') r.courses = r.courses.filter(c => c.manifest.id !== 'ev.biology2'); return r; }; phone.calls.length = 0; });
  await p.evaluate(() => { while (Engram.back()) { } }); await p.route('**/api/courses', async r => { const x = await r.fetch(), j = await x.json(); r.fulfill({ json: j.filter(c => c.manifest.id !== 'ev.biology2') }); }); await p.reload(); await p.waitForFunction('Engram.state && Engram.state()');
  for (const v of ['today', 'library', 'review', 'stats', 'settings']) { await go(p, v); assert(!/undefined|NaN/.test(await p.innerText('.view:not(.leave)')), v); }
});
check('nothing is asked of the internet', async p => { await views(p); await lesson(p); assert.deepEqual(p.away, []); });

/* ---------- every setting does what it says ---------- */
const set = async (p, k, v) => { await go(p, 'settings'); await p.evaluate(([k, v]) => { const b = document.querySelector('.view:not(.leave) [data-set="' + k + '"][data-v="' + v + '"]'); if (!b) throw Error('no button for ' + k + ' ' + v); b.click(); }, [k, v]); await p.waitForTimeout(450); assert.equal(await p.evaluate(k => document.querySelector('.view:not(.leave) [data-set="' + k + '"].on').dataset.v, k), '' + v, 'the button for ' + k + ' does not show it'); await p.waitForFunction(([k, v]) => JSON.parse(localStorage['phone-state']).settings[k] === v, [k, v], { timeout: 3000 }).catch(() => { throw new Error(k + ' is not saved'); }); };
const press = async (p, sel) => { await go(p, 'settings'); const was = await p.evaluate(s => { const b = document.querySelector('.view:not(.leave) ' + s), w = b.getAttribute('aria-checked'); b.click(); return w; }, sel); await p.waitForTimeout(400); assert.notEqual(await p.evaluate(s => document.querySelector('.view:not(.leave) ' + s).getAttribute('aria-checked'), sel), was, sel + ' does not move'); };
check('setting: open to', async p => { for (const [v, want] of [[1, 'library'], [2, 'deck'], [0, 'today']]) { await set(p, 'openTo', v); await p.reload(); await p.waitForFunction('Engram.state && Engram.state()'); assert.equal(await p.evaluate(() => Engram.route().name), want); } });
check('setting: lesson text size', async p => { const got = []; for (const v of [.9, 1, 1.15, 1.3]) { await set(p, 'textScale', v); await lesson(p); await p.waitForTimeout(150); got.push(await p.evaluate(() => Math.max(...[...document.querySelectorAll('#player .pbody *')].filter(e => e.innerText && !e.children.length).map(e => parseFloat(getComputedStyle(e).fontSize))))); await p.evaluate(() => { Engram.Player.keepPlace(); while (Engram.back()) { } }); } assert(got[0] < got[1] && got[1] < got[2] && got[2] < got[3], 'sizes: ' + got); });
check('setting: reduce motion', async p => { await press(p, '[data-tog=reduceMotion]'); assert.equal(await p.evaluate(() => Engram.motionOff()), true); await press(p, '[data-tog=reduceMotion]'); assert.equal(await p.evaluate(() => Engram.motionOff()), false); }, { motion: 1 });
check('setting: haptics', async p => { const n = () => p.evaluate(() => { phone.calls.length = 0; Engram.haptic('tap'); return phone.asked('haptic').length; }); assert.equal(await n(), 1); await press(p, '[data-tog=haptics]'); assert.equal(await n(), 0); });
check('setting: sounds and volume', async p => {
  const n = () => p.evaluate(async () => { let k = 0, top = 0; const A = window.AudioContext, o = A.prototype.createOscillator, g = AudioParam.prototype.linearRampToValueAtTime, x = AudioParam.prototype.exponentialRampToValueAtTime, sv = AudioParam.prototype.setValueAtTime; A.prototype.createOscillator = function () { k++; return o.apply(this, arguments); }; [['linearRampToValueAtTime', g], ['exponentialRampToValueAtTime', x], ['setValueAtTime', sv]].forEach(([n, f]) => { AudioParam.prototype[n] = function (v) { if (this.maxValue > 1e30 && v <= 1) top = Math.max(top, v); return f.apply(this, arguments); }; }); Engram.Fun.sound('correct'); await new Promise(r => setTimeout(r, 200)); A.prototype.createOscillator = o; AudioParam.prototype.linearRampToValueAtTime = g; AudioParam.prototype.exponentialRampToValueAtTime = x; AudioParam.prototype.setValueAtTime = sv; return [k, top]; });
  await go(p, 'settings'); await p.mouse.click(5, 5); const a = await n(); assert(a[0] > 0, 'no sound'); await set(p, 'soundLevel', 1); const b = await n(); assert(b[1] >= a[1], 'Normal is not louder than Soft: ' + a + ' / ' + b); await press(p, '[data-tog=sounds]'); assert.equal((await n())[0], 0, 'sounds are off and it still plays');
});
check('setting: daily lessons and focus minutes', async p => { await set(p, 'dailyLessons', 5); await set(p, 'focusMinutes', 30); await go(p, 'today'); assert(/\b0\/5\b/.test(await p.innerText('.view:not(.leave)'))); await go(p, 'stats'); assert(/goal 5 lessons and 30 focused min/.test(await p.innerText('.view:not(.leave)'))); });
check('setting: new day starts', async p => { const d = () => p.evaluate(() => Engram.today()); const a = await d(); await set(p, 'dayStart', 4); assert.notEqual(await d(), a); await set(p, 'dayStart', 0); assert.equal(await d(), a); }, { clock: '2026-12-25T01:30:00' });
check('setting: target recall', async p => { const due = async v => { await set(p, 'retention', v); return p.evaluate(() => EngramLogic.fsrs.interval(20, Engram.state().settings.retention)); }; const a = await due(.8), b = await due(.9), c = await due(.95); assert(a > b && b > c, [a, b, c]); await go(p, 'settings'); assert(/95%/.test(await p.innerText('[data-fold="set.memory"]'))); });
check('setting: new items a day', async p => { for (const [v, first] of [[10, 10], [0, 45]]) { await set(p, 'newPerDay', v); const n = await p.evaluate(() => { const S = Engram.state(), t = Engram.today(); S.srs = {}; S.intro = {}; const id = Engram.Decks.create('n' + Math.random()); const m = Engram.courses()[id]; for (let i = 0; i < 45; i++) m.cards.push({ id: 'k' + i, front: 'f' + i, back: 'b' + i }); const l = Engram.courses()['ev.biology2'].units[0].lessons; return [id, t]; }); await p.evaluate(async ([id]) => { Engram.syncCards(id); }, n); const got = await p.evaluate(([id, t]) => Object.keys(Engram.state().srs).filter(k => k.startsWith(id) && Engram.state().srs[k].due <= t).length, n); if (v) assert(got <= first, 'a day gets ' + got + ' with a limit of ' + v); } });
check('setting: reviews per session', async p => { await seed(p); for (const v of [10, 30]) { await set(p, 'reviewBatch', v); const n = await p.evaluate(async () => { const S = Engram.state(), t = Engram.today(); Object.values(S.srs).forEach(i => { i.due = t; }); await Engram.Player.startReview(null); await new Promise(r => setTimeout(r, 400)); const n = Engram.Player._cur().queue.length; while (Engram.back()) { } return n; }); assert.equal(n, v); } });
check('setting: checkpoints', async p => {
  const stopsAt = every => p.evaluate(async ([c, every]) => {
    Engram.state().settings.checkpointEvery = every; let id;
    for (const u of Engram.courses()[c].units) for (const l of u.lessons) if (!id) { const x = await Engram.loadLesson(c, l.id); if (!x.steps.some(s => s.checkpoint) && x.steps.length > 6) id = l.id; }
    if (!id) return 'every lesson has its own';
    await Engram.Player.startLesson(c, id, { fresh: true }); const q = Engram.Player._cur(), wait = ms => new Promise(r => setTimeout(r, ms));
    const words = { id: 'w', type: 'text', md: 'Words.' }; q.queue.splice(0, 99, ...Array.from({ length: 8 }, (_, i) => Object.assign({}, q.queue[0], { src: words, step: words, key: 'w' + i }))); q.index = 0; Engram.Player.rerender();
    for (let i = 0; i < 7; i++) { await wait(420); if (document.querySelector('.cpwrap')) return i; const b = document.querySelector('#player .pfoot .btn'); if (b) b.click(); }
    return 0;
  }, ['ev.mathematics2', every]);
  assert.equal(await stopsAt(3), 3); assert.equal(await stopsAt(0), 0);
});
check('setting: daily reminder and its time', async p => { await press(p, '[data-act=remind]'); assert.deepEqual(await p.evaluate(() => [phone.reminder.on, phone.reminder.hour, phone.reminder.minute]), [true, 19, 0]); await p.evaluate(() => { const i = document.querySelector('.view:not(.leave) [data-remat]'); i.value = '07:45'; i.dispatchEvent(new Event('change', { bubbles: true })); }); await said(p, /7:45 am/); assert.deepEqual(await p.evaluate(() => [phone.reminder.hour, phone.reminder.minute]), [7, 45]); await press(p, '[data-act=remind]'); assert.equal(await p.evaluate(() => phone.reminder.on), false); });
check('setting: automatic backup', async p => { const n = () => p.evaluate(async () => { const S = Engram.state(); S.progress['ev.biology2'] = {}; S.autoAt = S.autoMark = null; phone.calls.length = 0; await Engram.autoBackup(); return phone.asked('autoBackup').length; }); assert.equal(await n(), 1); await press(p, '[data-act=autobackup]'); assert.equal(await n(), 0); });

(async () => {
  const srv = spawn('python3', [ROOT + '/tools/preview.py', ...CS.map(c => ROOT + '/course-src/' + c), '--no-open', '--port=' + PORT], { stdio: 'ignore' }); let bad = 0;
  try {
    for (let i = 0; i < 100; i++) { try { await fetch(URL0); break; } catch (e) { await new Promise(r => setTimeout(r, 100)); } }
    const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }), todo = T.filter(t => !only.length || only.some(o => t[0].includes(o)));
    const one = async ([name, f, o]) => {
      const ctx = await b.newContext({ viewport: { width: 393, height: 852 }, reducedMotion: o.motion ? 'no-preference' : 'reduce', timezoneId: 'America/Chicago', locale: 'en-US' }), p = await ctx.newPage(); p.setDefaultTimeout(5000); p.errs = []; p.away = [];
      p.on('pageerror', e => p.errs.push(e.message)); p.on('request', r => { if (/^http/.test(r.url()) && !r.url().startsWith(URL0)) p.away.push(r.url()); });
      if (o.clock) await p.clock.install({ time: new Date(o.clock === 1 ? '2026-12-24T18:00:00Z' : o.clock + '-06:00') });
      if (o.setup) await p.addInitScript('window.phoneSetup = ' + o.setup); await p.addInitScript(fake, { state: o.state });
      try { await p.goto(URL0); await p.waitForFunction('window.Engram && Engram.state && Engram.state()'); await p.waitForTimeout(250); await f(p); if (p.errs.length) throw new Error('page error: ' + p.errs[0]); console.log('ok   ' + name); }
      catch (e) { bad++; console.log('FAIL ' + name + '\n       ' + e.message.split('\n').slice(0, 14).join('\n       ')); }
      await ctx.close();
    };
    await Promise.all([0, 1, 2, 3].map(async () => { while (todo.length) await one(todo.shift()); })); await b.close();
  } finally { srv.kill(); }
  console.log(bad ? bad + ' failed' : 'all fine'); process.exit(bad ? 1 : 0);
})();
