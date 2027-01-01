/* Do Engram's numbers agree? Fills the app with lives of different shapes (new, steady, full of gaps, back after weeks, old data with
   parts missing, everything finished), at different times of day, works out each number here on its own, and compares it with what
   Today, Review, Stats, the course page, the weekly recap, the tab and the home screen widget say. Also: do the words fit the hour?
   Run: node test/numbers.js [life ...]   (exits 1 when something disagrees; SAY=1 prints the screens) */
const { chromium } = require('playwright'), { spawn } = require('child_process'), path = require('path');
const ROOT = path.dirname(__dirname), PORT = +process.env.PORT || 8971, CS = ['biology', 'calculus-first-look', 'home-repair'], TZ = 'America/Chicago';
// [now, the day it counts as, day start, days ago → the day's numbers, options]
const D = (l, r, a, c, m, x) => Object.assign({ lessons: l, reviews: r, answered: a, correct: c, ms: m * 6e4, steps: a, rv: r, rvOk: Math.round(r * .9), dueStart: r }, x);
const every = (from, to, f) => { const o = {}; for (let i = from; i <= to; i++) { const d = f(i); if (d) o[i] = d; } return o; };
const LIVES = {
  new: ['2026-12-24T09:10', '2026-12-24', 0, {}, { srs: 0 }],
  first_day: ['2026-12-24T19:40', '2026-12-24', 0, { 0: D(2, 0, 14, 12, 16) }, { srs: 9 }],
  morning: ['2026-12-24T07:05', '2026-12-24', 0, every(1, 13, i => D(i % 3, 12, 30, 26, 15)), { srs: 60 }],
  evening_done: ['2026-12-24T20:30', '2026-12-24', 0, every(0, 13, i => D(2, 20, 40, 40, 20)), { srs: 0 }],
  evening_nothing: ['2026-12-24T22:50', '2026-12-24', 0, every(1, 6, i => D(1, 5, 9, 7, 8)), { srs: 200 }],
  past_midnight: ['2026-12-25T01:30', '2026-12-24', 4, every(0, 8, i => D(1, 5, 9, 7, 8)), { srs: 30 }],
  just_after_day_start: ['2026-12-25T04:01', '2026-12-25', 4, every(1, 8, i => D(1, 5, 9, 7, 8)), { srs: 30 }],
  gaps: ['2026-12-24T12:30', '2026-12-24', 0, every(0, 60, i => i % 4 ? D(i % 2, 7, 11, 8, 6) : null), { srs: 45 }],
  rest_days: ['2026-12-24T16:59', '2026-12-24', 0, every(2, 20, i => i === 5 || i === 6 ? null : D(1, 7, 11, 8, 6)), { srs: 45, rest: [0, 1, 5, 6] }],
  back_after_weeks: ['2026-12-24T18:00', '2026-12-24', 0, every(23, 40, i => D(1, 7, 11, 8, 6)), { srs: 90 }],
  old_data: ['2026-12-24T11:00', '2026-12-24', 0, every(0, 10, i => [{ lessons: 1 }, { steps: 4 }, { ms: 5e5 }, { reviews: 3, answered: 3, correct: 2 }, {}][i % 5]), { srs: 12, bare: 1 }],
  clocks_change: ['2026-11-03T08:00', '2026-11-03', 0, every(0, 12, i => D(1, 7, 11, 8, 6)), { srs: 45 }],
  monday: ['2026-12-21T08:00', '2026-12-21', 0, every(1, 12, i => D(1, 0, 0, 0, 6)), { srs: 45 }],
  long: ['2026-12-24T13:00', '2026-12-24', 0, every(0, 1099, i => D(3, 40, 90, 88, 75)), { srs: 900 }],
  all_finished: ['2026-12-24T13:00', '2026-12-24', 0, every(0, 5, i => D(1, 7, 11, 8, 6)), { srs: 45, all: 1 }],
};
const names = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(LIVES);
const add = (k, n) => new Date(Date.parse(k + 'T12:00Z') + n * 864e5).toISOString().slice(0, 10);
const did = d => !!d && (d.lessons || 0) + (d.reviews || 0) + (d.answered || 0) + (d.steps || 0) > 0;

async function live(b, name, url) {
  const [now, day, start, ago, o] = LIVES[name], bad = [], is = (what, got, want) => { if (JSON.stringify(got) !== JSON.stringify(want)) bad.push(what + ': ' + JSON.stringify(got) + ', should be ' + JSON.stringify(want)); };
  const ctx = await b.newContext({ viewport: { width: 393, height: 852 }, reducedMotion: 'reduce', timezoneId: TZ, locale: 'en-US' }), p = await ctx.newPage(); p.setDefaultTimeout(5000);
  p.on('pageerror', e => bad.push('error: ' + e.message));
  await p.clock.install({ time: new Date(now + ':00' + (now < '2026-11-01' ? '-05:00' : '-06:00')) });
  await p.goto(url); await p.waitForFunction('window.Engram && Engram.state && Engram.state()');
  const days = {}; Object.keys(ago).forEach(i => { days[add(day, -i)] = ago[i]; });
  const rest = {}; (o.rest || []).forEach(i => { rest[add(day, -i)] = 1; });
  const due = await p.evaluate(async ([days, rest, start, o, day]) => {
    const S = Engram.state(), L = EngramLogic; S.settings.dayStart = start; S.settings.reduceMotion = true; S.days = JSON.parse(JSON.stringify(days)); S.pauses = rest; S.srs = {}; S.progress = {}; S.lastCourse = null; Engram.Milestones.toast = () => {};
    const C = Engram.courses(), want = {}; let n = 0;
    for (const c of Object.keys(C)) for (const u of C[c].units || []) for (const [i, l] of u.lessons.entries()) {
      if (o.all || i < 3 && o.srs) (S.progress[c] = S.progress[c] || {})[l.id] = { done: Date.now(), best: .9, runs: 1 };
      const les = await Engram.loadLesson(c, l.id);
      for (const s of les.steps) if (n < o.srs && ['choice', 'truefalse', 'input'].includes(s.type) && !s.noReview) { const d = L.addDays(day, n++ % 11 - 3), k = c + '|' + l.id + '|' + s._key; S.srs[k] = { due: d, s: 5, d: 5, last: L.addDays(day, -8), reps: 2, lapses: 0 }; want[k] = d; }
    }
    return want;
  }, [days, rest, start, o, day]);
  const got = await p.evaluate(async day => {
    const E = Engram, q = (s, r) => (r || document).querySelector(s), txt = e => e ? e.textContent.trim() : null, wait = t => new Promise(r => setTimeout(r, t)), v = () => q('.view:not(.leave)'), out = { today: E.today() };
    const stats = () => { const o = {}; v().querySelectorAll('[data-stat]').forEach(g => { o[g.dataset.stat] = txt(q('.v', g) || q('b', g)); }); return o; };
    const bars = w => [...w.querySelectorAll('.col')].map(c => [+txt(q('.n', c)) || 0, txt(q('.d', c))]);
    const card = id => q('[data-fold="' + id + '"]', v()).nextElementSibling;
    const go = async (r, a) => { E.go(r, a); await wait(150); v().querySelectorAll('[data-fold][aria-expanded=false]').forEach(b => b.click()); out.words = (out.words || '') + '\n== ' + r + '\n' + v().innerText; };
    out.used = Object.keys(E.state().srs).filter(E.inUse()).length;
    E.day(); const sent = []; window.EngramNative = { call: (t, m, a) => { if (m === 'updateWidget') sent.push(JSON.parse(a)); return '{"ok":true}'; } }; E.Bridge.native = true; E.save(true); E.Bridge.native = false; delete window.EngramNative; out.widget = sent[0];
    await go('review'); await go('today');
    out.t = { avg: txt(q('[data-fold="today.week"] .v', v())), hello: txt(q('h1', v())).replace(/\s*★.*/, ''), date: txt(q('.sub', v())), streak: +q('[data-sk-num]').dataset.skNum, note: txt(q('.lead-n')), score: +txt(q('.scorecard .val')), tier: txt(q('.score-t')), week: bars(card('today.week')), plan: [...v().querySelectorAll('.planrow')].map(r => [txt(q('b', r)), txt(q('.v', r)), r.classList.contains('done')]), badge: (b => b && b.checkVisibility() ? txt(b) : null)(q('#tabs [data-tab=review] .badge')) };
    await go('review'); out.r = { ring: +txt(q('.ring .val', v())), s: stats(), up: bars(card('review.week')), by: [...v().querySelectorAll('.bycourse .v')].map(m => parseInt(m.textContent)) };
    await go('stats'); out.s = { ring: +txt(q('.ring .val', v())), s: stats(), parts: [...v().querySelectorAll('.prow')].map(r => txt(r.lastElementChild)), week: bars(card('stats.week')), year: txt(q('.yearheat .grow')), lit: v().querySelectorAll('.hgrid i:not(.l0)').length, cells: v().querySelectorAll('.hgrid i').length };
    E.ACTIONS.recap(); await wait(100); const rs = q('.sheet.on'); out.recap = {}; rs.querySelectorAll('.stat').forEach(x => { out.recap[txt(q('span', x))] = txt(q('b', x)); }); out.words += '\n== recap\n' + rs.innerText; E.ui.closeSheet(); await wait(100);
    out.c = {}; for (const c of Object.keys(E.courses())) if (!E.courses()[c].deck) { await go('course', c); out.c[c] = v().innerText; }
    return out;
  }, day);
  if (process.env.SAY) console.log('\n######## ' + name + ' ' + now + '\n' + got.words.replace(/\n+/g, ' | ').replace(/\| ==/g, '\n==').slice(0, +process.env.SAY > 1 ? 1e5 : 4000) + '\n' + JSON.stringify(got.widget));

  // the streak, counted here
  let streak = 0, k = day, first = Object.keys(days).sort()[0] || day; if (!did(days[k])) k = add(k, -1); for (; k >= first && (did(days[k]) || rest[k]); k = add(k, -1)) if (did(days[k])) streak++;
  is('the day', got.today, day); is('streak on Today', got.t.streak, streak); is('streak on Stats', +got.s.s.streak, streak); is('streak on the widget', got.widget.streak, streak);
  if (+got.s.s.longest < streak) bad.push('the longest streak is shorter than this one: ' + got.s.s.longest + ' < ' + streak);
  is('score on Stats', got.s.ring, got.t.score); is('score on the widget', got.widget.score, got.t.score); is('today in the week', got.t.week[6][0], got.t.score); is('the week on Today and Stats', got.t.week, got.s.week);
  is('level on the widget', got.widget.tier, got.t.tier); if (!did(days[day]) && got.t.score) bad.push('a score without doing anything: ' + got.t.score);
  const parts = got.s.parts.map(x => x.split('/').map(Number)), sum = parts.reduce((a, x) => a + x[0], 0); if (Math.abs(sum - got.t.score) > 2) bad.push('the parts add up to ' + sum + ', the score is ' + got.t.score);
  is('the parts can reach 100', parts.reduce((a, x) => a + x[1], 0) >= 100, true);
  // reviews
  const on = d => Object.values(due).filter(x => x <= d).length, n = on(day); is('review items in use', got.used, Object.keys(due).length);
  is('due on Review', got.r.ring, n); is('due on the widget', got.widget.due, n); is('due on Today', parseInt(got.t.plan[0][1]) || 0, n || (days[day] || {}).reviews || 0); is('badge', got.t.badge, n ? n > 99 ? '99+' : '' + n : null);
  if (got.r.by.length) is('due by course adds up', got.r.by.reduce((a, x) => a + x, 0), n);
  let left = 0; got.r.up.forEach((x, i) => { left += x[0]; is('due by day +' + i, left, on(add(day, i))); is('widget by day +' + i, got.widget.dueOn[add(day, i)], on(add(day, i))); }); is('tomorrow', +got.r.s.tomorrow, got.r.up[1][0]); is('in memory', +got.r.s['in memory'], Object.keys(due).length);
  // totals
  const all = Object.values(days), sumOf = (f, l) => (l || all).reduce((a, d) => a + (d[f] || 0), 0); is('lessons in all', got.s.s.lessons, '' + sumOf('lessons')); is('reviews in all', got.s.s.reviews, '' + sumOf('reviews'));
  is('accuracy', got.s.s.accuracy, sumOf('answered') ? Math.round(sumOf('correct') / sumOf('answered') * 100) + '%' : '—');
  is('days studied in the year', parseInt(got.s.year), Object.keys(days).filter(d => did(days[d]) && d > add(day, -365)).length > 300 ? parseInt(got.s.year) : got.s.lit);
  // last week, Monday to Sunday
  const dow = (new Date(day + 'T12:00Z').getUTCDay() + 6) % 7, mon = add(day, -dow - 7), wk = [0, 1, 2, 3, 4, 5, 6].map(i => days[add(mon, i)]).filter(Boolean);
  is('the average on Today', parseInt(got.t.avg.replace(/\D+/, '')), +got.s.s['7-day avg']);
  is('recap lessons', +got.recap.lessons, sumOf('lessons', wk)); is('recap reviews', +got.recap.reviews, sumOf('reviews', wk)); is('recap days', got.recap['days studied'], wk.filter(did).length + '/7'); is('recap accuracy', got.recap.accuracy, sumOf('answered', wk) ? Math.round(sumOf('correct', wk) / sumOf('answered', wk) * 100) + '%' : '—');
  is('seven days average', +got.s.s['7-day avg'], Math.round(got.s.week.reduce((a, x) => a + x[0], 0) / Math.max(1, Math.min(7, first ? Math.round((Date.parse(day) - Date.parse(first)) / 864e5) + 1 : 1))));
  // words that fit the hour and the log
  const h = +now.slice(11, 13), hello = h < 5 ? 'Late night' : h < 12 ? 'Good morning' : h < 17 ? 'Good afternoon' : 'Good evening'; if (!got.t.hello.startsWith(hello)) bad.push('says "' + got.t.hello + '" at ' + now.slice(11));
  is('the date', got.t.date, new Date(day + 'T12:00Z').toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', timeZone: 'UTC' })); is('the last bar is today', got.t.week[6][1], got.t.date[0]);
  is('the note by the streak', got.t.note, rest[day] ? 'Rest day' : streak && !did(days[day]) ? 'Keep it alive' : null);
  const learn = got.t.plan[1]; if (o.all) is('nothing left to learn', [learn[0], got.widget.next], ['Lessons', '']); else { is('next lesson on the widget', got.widget.next, learn[0]); is('lessons today', learn[1].split('/')[0], '' + ((days[day] || {}).lessons || 0)); }
  const odd = /.{0,30}(undefined|NaN|Infinity|\[object|\bnull\b|Invalid Date|-\d+ (due|day|lesson)|\b1 (days|lessons|reviews|items|points|weeks) ).{0,30}/.exec(got.words); if (odd) bad.push('odd words: ' + odd[0]);
  (got.words.match(/\d+%/g) || []).forEach(x => { if (parseInt(x) > 100) bad.push('more than everything: ' + x); });
  await ctx.close(); return bad;
}

(async () => {
  const srv = spawn('python3', [ROOT + '/tools/preview.py', ...CS.map(c => ROOT + '/course-src/' + c), '--no-open', '--port=' + PORT], { stdio: 'ignore' }), url = 'http://localhost:' + PORT + '/'; let n = 0;
  try {
    for (let i = 0; i < 100; i++) { try { await fetch(url); break; } catch (e) { await new Promise(r => setTimeout(r, 100)); } }
    const b = await chromium.launch();
    for (const x of names) { const bad = await live(b, x, url).catch(e => ['stopped: ' + e.message.split('\n')[0]]); n += bad.length; console.log(x + (bad.length ? '' : ': fine')); bad.forEach(t => console.log('   ' + t)); }
    await b.close();
  } finally { srv.kill(); }
  console.log(n ? n + ' problems' : 'the numbers agree'); process.exit(n ? 1 : 0);
})();
