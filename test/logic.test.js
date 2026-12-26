// Node tests for pure JS logic: expressions, markdown, FSRS, score, streak, variants, answer checking.
const assert = require('assert');
const X = require('../assets/web/js/expr.js'), L = require('../assets/web/js/logic.js'), MD = require('../assets/web/js/md.js');
let n = 0; function t(name, fn) { try { fn(); n++; } catch (e) { console.log('FAIL', name, e.message); process.exitCode = 1; } }
const near = (a, b, eps = 1e-6) => assert.ok(Math.abs(a - b) < eps, a + ' != ' + b);
t('arith', () => { near(X.evaluate('2+3*4^2'), 50); near(X.evaluate('-2^2'), -4); near(X.evaluate('2x', { x: 3 }), 6); near(X.evaluate('(1+2)(3)'), 9); });
t('funcs', () => { near(X.evaluate('sin(pi/2)+sqrt(16)+abs(-2)'), 7); near(X.evaluate('ln(e)'), 1); near(X.evaluate('max(1,5,3)'), 5); });
t('compare', () => { near(X.evaluate('a != b', { a: 1, b: 2 }), 1); near(X.evaluate('a == b', { a: 2, b: 2 }), 1); near(X.evaluate('3 > 2'), 1); });
t('scope fns', () => { const s = new X.Scope({ f: 'x^2', g: 'f(x)+1' }); near(s.compile('g(3)')({}), 10); near(s.compile('slope(f,2)')({}), 4, 1e-4); near(s.compile('area(f,0,3)')({}), 9, 1e-6); });
t('params', () => { const s = new X.Scope({ f: 'a*x' }); near(s.compile('f(2)')({ a: 3 }), 6); });
t('errors', () => { assert.throws(() => X.evaluate('2+')); assert.throws(() => X.evaluate('foo(2)')); assert.throws(() => X.evaluate('y')); assert.throws(() => X.evaluate('alert`1`')); });
t('no globals', () => { assert.throws(() => X.evaluate('constructor')); assert.throws(() => X.evaluate('process')); });
t('expr ignores prototype names', () => { assert.throws(() => X.evaluate('constructor(1)')); assert.throws(() => X.evaluate('toString(1)')); assert.throws(() => X.evaluate('__fn')); assert.throws(() => new X.Scope({ f: 'x' }).compile('slope(constructor,1)')({})); });
t('md basic', () => { const h = MD.render('# Hi\n\n**b** *i* `c`\n\n- a\n- b'); assert.ok(h.includes('<h2>Hi</h2>') && h.includes('<strong>b</strong>') && h.includes('<em>i</em>') && h.includes('<ul>')); });
t('md escapes html', () => { const h = MD.render('<img src=x onerror=alert(1)> <script>x</script>'); assert.ok(!h.includes('<img src=x') && !h.includes('<script>')); });
t('md callout', () => { assert.ok(MD.render('> [!tip] Hey\n> body').includes('callout-tip')); });
t('md images local only', () => { assert.ok(MD.render('![a](https://evil.com/x.png)').indexOf('evil') < 0); assert.ok(MD.render('![a](img/x.png)', '/courses/c/').includes('/courses/c/img/x.png')); assert.ok(MD.render('![a](../../x.png)', '/c/').indexOf('x.png') < 0); });
t('md numbered list carries on after other text', () => { const h = MD.render('1. a\n\ntext\n\n2. b\n3. c'); assert.ok(h.includes('<ol><li>a') && h.includes('<ol start="2"><li>b</li><li>c'), h); });
t('changing numbers filled into typed text', () => { assert.equal(L.fill('{=a} + {=a*2} {=oops(} {{x}}', { a: 3 }), '3 + 6 {=oops(} {{x}}'); });
t('md table', () => { assert.ok(MD.render('| a | b |\n|---|---|\n| 1 | 2 |').includes('<td>1</td>')); });
t('md money is not math', () => { const h = MD.render('It costs $40 and then $50 more.'); assert.ok(h.includes('$40') && h.includes('$50'), h); assert.ok(MD.render('Escaped \\$5 here').includes('$5')); });
t('dayKey', () => { const ts = new Date(2026, 10, 15, 1, 30).getTime(); assert.equal(L.dayKey(ts, 0), '2026-11-15'); assert.equal(L.dayKey(ts, 2), '2026-11-14'); });
t('addDays', () => { assert.equal(L.addDays('2026-12-31', 1), '2027-01-01'); assert.equal(L.addDays('2026-03-01', -1), '2026-02-28'); });
t('streak', () => {
  const d = { '2026-11-13': { lessons: 1 }, '2026-11-14': { reviews: 2 }, '2026-11-15': { answered: 1 } };
  assert.equal(L.streak(d, '2026-11-15'), 3);
  assert.equal(L.streak(d, '2026-11-16'), 3, 'today not yet active keeps streak');
  assert.equal(L.streak(d, '2026-11-17'), 0);
  assert.equal(L.longestStreak({ '2026-01-01': { lessons: 1 }, '2026-01-02': { lessons: 1 }, '2026-01-05': { lessons: 1 } }), 2);
});
t('streak with rest days', () => {
  const d = { '2026-11-10': { lessons: 1 }, '2026-11-11': { lessons: 1 }, '2026-11-14': { lessons: 1 } };
  const rest = { '2026-11-12': 1, '2026-11-13': 1 };
  assert.equal(L.streak(d, '2026-11-14'), 1, 'gap without rest days breaks');
  assert.equal(L.streak(d, '2026-11-14', rest), 3, 'rest days bridge the gap but do not count');
  assert.equal(L.streak(d, '2026-11-16', { '2026-11-15': 1, '2026-11-16': 1 }), 1, 'paused today and yesterday keeps the streak');
  assert.equal(L.streak(d, '2026-11-17', { '2026-11-15': 1 }), 0, 'an unpaused missed day breaks it');
  assert.equal(L.longestStreak(d, rest), 3);
  assert.equal(L.aliveUntil(d, '2026-11-14', {}), '2026-11-15');
  assert.equal(L.aliveUntil(d, '2026-11-14', { '2026-11-15': 1, '2026-11-16': 1 }), '2026-11-17');
  assert.equal(L.streak({}, '2026-11-14', { '2026-11-13': 1 }), 0);
});
t('score', () => {
  const st = { dailyLessons: 2, focusMinutes: 15 };
  assert.equal(L.score({}, st).total, 0);
  assert.equal(L.score({ lessons: 2, answered: 10, correct: 10, ms: 15 * 60000 }, st).total, 100);
  assert.equal(L.score({ lessons: 2, answered: 10, correct: 10, ms: 15 * 60000, dueStart: 10, reviews: 10 }, st).total, 100);
  assert.equal(L.score({ lessons: 2, answered: 10, correct: 10, ms: 15 * 60000, dueStart: 10, reviews: 0 }, st).total, 75);
  assert.equal(L.tier(100), 'Peak'); assert.equal(L.tier(0), 'Idle'); assert.equal(L.tier(72), 'Focused');
});
t('fsrs basics', () => {
  near(L.fsrs.retr(0, 5), 1); near(L.fsrs.retr(5, 5), 0.9, 1e-6);            // stability = days until recall chance is 90%
  assert.equal(L.fsrs.interval(10, 0.9), 10); assert.ok(L.fsrs.interval(10, 0.8) > 10 && L.fsrs.interval(10, 0.95) < 10);
  let it = L.review(L.newItem('2026-11-15'), 3, '2026-11-15', 0.9);
  assert.ok(!it.new && it.reps === 1 && it.due > '2026-11-15');
  const before = it.s; it = L.review(it, 3, it.due, 0.9); assert.ok(it.s > before, 'recall grows stability');
  const lapsed = L.review(it, 1, it.due, 0.9);
  assert.equal(lapsed.due, it.due, 'Again stays due today'); assert.ok(lapsed.s < it.s && lapsed.lapses === 1 && lapsed.d > it.d);
  const grad = L.graduate(lapsed, it.due); assert.ok(grad.due > it.due && grad.relearn === undefined);
  const p = L.plan(it, it.due, 0.9); assert.ok(p[1].ivl <= p[2].ivl && p[2].ivl < p[3].ivl && p[3].ivl < p[4].ivl);
  const late = L.plan(it, L.addDays(it.due, 30), 0.9); assert.ok(late[3].s > p[3].s, 'remembering after a long gap earns a bigger boost (no backlog punishment)');
  assert.ok(L.retrievability(it, it.due) < 0.92 && L.retrievability(it, it.due) > 0.85);
});
t('fsrs matches the reference implementation (ts-fsrs)', () => {
  let ref; try { ref = require('/root/tc/npm/tsfsrs/package/dist/index.cjs'); } catch (e) { console.log('  (ts-fsrs not available — reference check skipped)'); return; }
  for (const retention of [0.9, 0.8, 0.95]) {
    const f = new ref.FSRS(ref.generatorParameters({ enable_fuzz: false, enable_short_term: false, request_retention: retention, maximum_interval: 730 }));
    for (const seq of [[3, 3, 3, 3, 3], [3, 2, 1, 3, 4], [1, 3, 3, 1, 2], [4, 4, 3, 2, 3], [2, 1, 1, 3, 3]]) {
      let card = ref.createEmptyCard(new Date(Date.UTC(2026, 0, 1, 12))), now = new Date(Date.UTC(2026, 0, 1, 12));
      let mine = L.newItem('2026-01-01'), day = '2026-01-01';
      seq.forEach((g, i) => {
        const r = f.next(card, now, g); card = r.card;
        const p = L.plan(mine, day, retention)[g];
        near(p.s, card.stability, 1e-4); near(p.d, card.difficulty, 1e-4);
        assert.equal(p.ivl, card.scheduled_days, `interval seq ${seq} step ${i} retention ${retention}`);
        mine = L.review(mine, g, day, retention); if (g === 1) mine = L.graduate(mine, day);
        // review late on purpose to exercise the overdue path
        const gap = card.scheduled_days + (i % 2 ? 3 : 0);
        now = new Date(now.getTime() + gap * 86400000); day = L.addDays(day, gap);
      });
    }
  }
});
t('migrate from SM-2', () => {
  assert.deepEqual(L.migrateItem({ due: '2026-11-16', ivl: 0, ease: 2.5, reps: 0, lapses: 0 }), { due: '2026-11-16', new: 1, lapses: 0 });
  const m = L.migrateItem({ due: '2026-11-20', ivl: 6, ease: 2.5, reps: 2, lapses: 0, last: '2026-11-14' });
  assert.ok(m.s === 6 && m.d >= 1 && m.d <= 10 && m.due === '2026-11-20' && m.last === '2026-11-14');
  const same = { due: 'x', s: 3, d: 5 }; assert.strictEqual(L.migrateItem(same), same);
});
t('due keys', () => {
  const srs = { 'c|l|a': { due: '2026-11-10' }, 'c|l|b': { due: '2026-11-20' }, 'd|l|a': { due: '2026-11-01' } };
  assert.deepEqual(L.dueKeys(srs, '2026-11-15'), ['d|l|a', 'c|l|a']); assert.deepEqual(L.dueKeys(srs, '2026-11-15', 'c'), ['c|l|a']);
});
t('variants', () => {
  const step = { id: 'q', type: 'input', prompt: 'base', answer: 1, explain: 'e', variants: [{ prompt: 'v1', answer: 2 }, { prompt: 'v2', answer: 3 }] };
  assert.equal(L.variantCount(step), 3);
  assert.equal(L.resolveStep(step, 0).prompt, 'base'); assert.equal(L.resolveStep(step, 1).answer, 2);
  const r = L.resolveStep(step, 5); assert.equal(r.prompt, 'v2'); assert.equal(r.explain, 'e'); assert.equal(r.id, 'q'); assert.ok(!r.variants);
});
t('random numbers', () => {
  const step = { id: 'q', type: 'input', prompt: 'If $f(x)=x^{{=n}}$, find $f\'({=a})$', answer: '=n*a^(n-1)', explain: 'It is {=n*a^(n-1)} and half is {=n/2|1}',
    vars: { n: [2, 3, 4], a: { min: 1, max: 3 } }, require: 'a != n', mistakes: [{ answer: '=a^n', feedback: 'plugged in first' }] };
  const seen = new Set();
  for (let i = 0; i < 40; i++) {
    const r = L.resolveStep(step, 0, L.seeded(i)), v = r._vals;
    assert.ok(v.a !== v.n); assert.equal(r.answer, v.n * Math.pow(v.a, v.n - 1));
    assert.ok(r.prompt.includes('x^{' + v.n + '}') && r.prompt.includes("f'(" + v.a + ')'), r.prompt);
    assert.ok(r.explain.includes(String(r.answer)) && r.explain.includes((v.n / 2).toFixed(1)));
    assert.equal(r.mistakes[0].answer, Math.pow(v.a, v.n)); assert.ok(!r.vars);
    seen.add(r.prompt);
  }
  assert.ok(seen.size > 3, 'draws vary');
  assert.equal(L.resolveStep(step, 0, L.seeded(7)).prompt, L.resolveStep(step, 0, L.seeded(7)).prompt, 'same seed, same numbers');
  assert.equal(L.resolveStep({ type: 'build', answer: ['=', '5'], vars: { a: [1] } }, 0).answer[0], '=');
});
t('checkInput', () => {
  assert.ok(L.checkInput({ answer: 2 }, ' 2.0 ')); assert.ok(L.checkInput({ answer: 0.5 }, '1/2')); assert.ok(!L.checkInput({ answer: 2 }, '2.1'));
  assert.ok(L.checkInput({ answer: 2, tolerance: 0.05 }, '2.04')); assert.ok(L.checkInput({ answer: 'Mitochondria', accept: ['mitochondrion'] }, 'mitochondrion'));
  assert.ok(L.checkInput({ answer: 'Paris' }, ' paris. ')); assert.ok(!L.checkInput({ answer: 'Paris', caseSensitive: true }, 'paris'));
  // the unit, a dollar sign or "about" may come along, but a thousand or a million may not be dropped
  [[12, '12 miles', 'miles'], [20, '20%', '%'], [5, '$5', 'dollars'], [1.5, '1 1/2'], [30, 'about 30'], [7, 'x = 7'], [2, '2 million', 'million']].forEach(x => {
    assert.ok(L.checkInput({ answer: x[0], unit: x[2] }, x[1]), x[1]); assert.ok(!L.checkInput({ answer: x[0] + 1, unit: x[2] }, x[1]), x[1]); });
  assert.ok(!L.checkInput({ answer: 1.2 }, '1.2k')); assert.ok(L.unreadable({ answer: 12 }, 'twelve')); assert.ok(L.unreadable({ answer: 12 }, '12-14')); assert.ok(!L.unreadable({ answer: 12 }, '13'));
  assert.ok(L.checkInput({ answer: 1200 }, '1,200')); assert.ok(L.checkInput({ answer: -3 }, '−3'));
  assert.equal(L.matchMistake({ answer: 4, mistakes: [{ answer: 1, feedback: 'F' }] }, '1'), 'F'); assert.equal(L.matchMistake({ answer: 4, mistakes: [{ answer: 1, feedback: 'F' }] }, '2'), null);
});
t('personal scheduler: fitting recovers a different learner', () => {
  // simulate a learner whose memory fades faster than the defaults assume, reviewing on the default schedule
  const truth = L.fsrs.W.slice(); truth[0] = 0.08; truth[1] = 0.5; truth[2] = 0.9; truth[3] = 3.0; truth[8] = 1.3; truth[20] = 0.3;
  const T = L.makeFsrs(truth), D = L.makeFsrs(L.fsrs.W), rnd = L.seeded(42), log = [];
  for (let item = 0; item < 220; item++) {
    let day = L.addDays('2026-01-01', item % 30), st = null, tst = null;
    const first = rnd() < 0.2 ? 1 : 3;
    log.push(['k' + item, day, first]); st = D.next(null, 0, first); tst = T.next(null, 0, first);
    for (let r = 0; r < 5; r++) {
      const gap = D.interval(st.s, 0.9); day = L.addDays(day, gap);
      const recalled = rnd() < T.retr(gap, tst.s), g = recalled ? 3 : 1;
      log.push(['k' + item, day, g]); st = D.next(st, gap, g); tst = T.next(tst, gap, g);
    }
  }
  assert.equal(L.personal.fitParams(log.slice(0, 100)).ok, false, 'too little history is refused');
  const res = L.personal.fitParams(log, null, { iters: 80 });
  assert.ok(res.ok && res.n >= 1000, 'fits on ' + res.n);
  assert.ok(res.after.loss < res.before.loss * 0.97, 'loss ' + res.before.loss.toFixed(4) + ' → ' + res.after.loss.toFixed(4));
  assert.ok(res.improved && res.w.length === 21 && res.w[0] <= res.w[1] && res.w[1] <= res.w[2] && res.w[2] <= res.w[3]);
  const truthLoss = L.personal.evalLoss(truth, L.personal.buildSeqs(log).seqs).loss;
  assert.ok(res.after.loss < truthLoss * 1.05, 'close to the true learner (' + truthLoss.toFixed(4) + ')');
  L.setParams(res.w); assert.deepEqual(L.fsrs.W, res.w); L.setParams(null); near(L.fsrs.W[0], 0.212);
});
t('math answers', () => {
  const T = [['2x+3','3+2*x',1],['2x+3','2x+4',0],['x^2-1','(x-1)(x+1)',1],['3x^2+2','3x²+2',1],['x(x+1)','x^2+x',1],['2xy','2*x*y',1],['sin(x)^2+cos(x)^2','1',1],
    ['y=2x+3','2x+3',1],['2y=4x+6','y=2x+3',1],['y=2x+3','y=2x+4',0],['e^x','exp(x)',1],['sqrt(x)','x^(1/2)',1],['2x','2y',0],['x+1','x+1+z',0],['2pi r','2*pi*r',1],['x<3','3>x',1],['x<3','x>3',0],['4/(2x)','2/x',1],['x^4+x/2','x⁴+½x',1],['x^10','x¹⁰',1],['x<=3','x ≤ 3',1],['x+1','X + 1',1]];
  T.forEach(([a, b, e]) => assert.equal(+L.mathEqual(a, b), e, a + ' vs ' + b));
  assert.ok(L.mathReadable('3x^2 + 2')); assert.ok(L.mathReadable('y = 2x')); assert.ok(!L.mathReadable('2(x+1')); assert.ok(!L.mathReadable('3x +'));
  // the preview shows what is counted
  assert.equal(L.mathToTex('1/2x'), '\\frac{1}{2}x'); assert.equal(L.mathToTex('x/12'), '\\frac{x}{12}'); assert.equal(L.mathToTex('1/2^3'), '1/2^{3}'); assert.equal(L.mathToTex('(x+1)/(2x)'), '\\frac{x+1}{2x}');
  assert.ok(L.checkInput({ math: true, answer: '3x^2+2' }, '2 + 3x^2')); assert.ok(!L.checkInput({ math: true, answer: '3x^2+2' }, '3x^2'));
  assert.ok(L.checkInput({ math: true, answer: 12 }, '12')); assert.ok(!L.checkInput({ math: true, answer: '2x' }, 'garbage(('));
  assert.equal(L.matchMistake({ math: true, answer: '3x^2', mistakes: [{ answer: 'x^3', feedback: 'F' }] }, 'x³'), 'F');
});
t('chemistry', () => {
  const C = require('../assets/web/js/chem.js');
  assert.equal(C.ELEMENTS.length, 118); assert.equal(C.element('na').name, 'Sodium'); assert.equal(C.element('Gold').sym, 'Au'); assert.equal(C.element(26).sym, 'Fe');
  assert.deepEqual(C.parseFormula('Fe2(SO4)3').atoms, { Fe: 2, S: 3, O: 12 }); assert.equal(C.parseFormula('SO4^2-').charge, -2);
  assert.deepEqual(C.parseFormula('CuSO4·5H2O').atoms, { Cu: 1, S: 1, O: 9, H: 10 });
  assert.throws(() => C.parseFormula('Xq2')); assert.throws(() => C.parseFormula('Ca(OH2'));
  assert.deepEqual(C.solveBalance(['C3H8', 'O2'], ['CO2', 'H2O']), [1, 5, 3, 4]);
  assert.deepEqual(C.solveBalance(['Al', 'Cu^2+'], ['Al^3+', 'Cu']), [2, 3, 2, 3]);
  const r = C.checkBalance(['H2', 'O2'], ['H2O'], [2, 1, 1]); assert.ok(!r.balanced && r.unbalanced.join() === 'H,O');
  assert.ok(C.checkBalance(['H2', 'O2'], ['H2O'], [4, 2, 4]).balanced && !C.checkBalance(['H2', 'O2'], ['H2O'], [4, 2, 4]).lowest);
});
t('credit equivalence', () => {
  const CR = L.credits;
  assert.equal(CR.of({ credits: 3 }), 3);
  assert.equal(CR.of({ units: [{ lessons: [{ minutes: 450 }, { minutes: 450 }] }] }), 1); // 15 hours → 1 credit
  assert.equal(CR.of({ units: [{ lessons: [{}, {}, {}] }] }), 0.02); // 5 min default per lesson
  assert.equal(CR.subject({ subject: 'biology', title: 'X' }), 'Biology'); assert.equal(CR.subject({ tags: ['math'], title: 'X' }), 'Math'); assert.equal(CR.subject({ title: 'Calc' }), 'Calc');
  assert.equal(CR.reached(CR.SUBJECT, 2.9), null); assert.equal(CR.reached(CR.SUBJECT, 24)[0], 24); assert.equal(CR.next(CR.SUBJECT, 24)[0], 40); assert.equal(CR.next(CR.TOTAL, 500), null);
  assert.equal(CR.phrase(CR.reached(CR.SUBJECT, 30), 'Biology'), "roughly the Biology coursework of an associate's degree");
});
t('label taps: rings, points and slack', () => {
  const rings = [{ i: 0, circle: [50, 50, 47.5] }, { i: 1, circle: [50, 50, 45.5] }, { i: 2, circle: [50, 50, 26] }, { i: 3, circle: [50, 50, 9] }];
  const hit = (w, x, y) => L.labelHit(rings, w, x, y, 1);
  assert.ok(hit(1, 15, 50), 'left side of the mantle is the mantle');           // this was judged "inner core" before
  assert.ok(!hit(3, 15, 50));
  assert.ok(hit(2, 50, 70) && hit(3, 52, 51) && hit(1, 80, 80));
  assert.ok(hit(0, 50, 3.5) && hit(0, 50, 6) && hit(0, 50, 1), 'thin crust: on it, a bit inside, a bit outside');
  assert.ok(!hit(0, 50, 15), 'deep in the mantle is not the crust');
  assert.ok(hit(2, 50, 75.5) && hit(1, 50, 76.5), 'right on the outer-core line counts for both sides');
  const pts = [{ i: 0, x: 30, y: 50 }, { i: 1, x: 70, y: 50 }];
  assert.ok(L.labelHit(pts, 0, 38, 55, 1) && !L.labelHit(pts, 0, 66, 50, 1));
  assert.ok(L.labelHit([{ i: 0, x: 40, y: 50 }, { i: 1, x: 60, y: 50 }], 0, 50.5, 50, 1), 'about halfway: benefit of the doubt');
  assert.ok(!L.labelHit(pts, 0, 30, 90, 1), 'beyond reach');
  const box = [{ i: 0, rect: [10, 10, 30, 30] }, { i: 1, poly: [[60, 10], [90, 10], [75, 40]] }];
  assert.ok(L.labelHit(box, 0, 20, 20, 1) && L.labelHit(box, 0, 42, 20, 1) && !L.labelHit(box, 0, 75, 20, 1) && L.labelHit(box, 1, 75, 20, 1));
  assert.deepEqual(L.labelPin({ circle: [40, 60, 5] }), { x: 40, y: 60 });
});
t('typed numbers: correctly rounded answers count', () => {
  const s = { answer: 13 / 9 };
  assert.ok(L.checkInput(s, '1.44') && L.checkInput(s, '1.444') && !L.checkInput(s, '1.45') && !L.checkInput(s, '1.4'));
  assert.ok(L.checkInput({ answer: 2 / 3 }, '0.67') && !L.checkInput({ answer: 2 / 3 }, '0.66'));
  assert.ok(!L.checkInput({ answer: 0.004 }, '0.00'), 'not for tiny answers');
  assert.ok(L.checkInput({ answer: 12 }, '12') && !L.checkInput({ answer: 12 }, '12.4'));
});
t('a short formula keeps its punctuation; a long one can still wrap', () => {
  global.katex = require('../assets/sdk/katex/katex.min.js');
  assert.ok(/class="nb-m">.*<\/span>\.<\/span>/.test(MD.inline('derivative of $x^5$.')));
  assert.ok(!/nb-m/.test(MD.inline('so $y = x + 1$.')) && !/nb-m/.test(MD.inline('`code`.')));
  delete global.katex;
});
t('decks: a card needs two of its three parts', () => {
  assert.ok(L.cardReady({ front: 'a', back: 'b' }) && L.cardReady({ img: 'img/a.webp', front: 'a' }));
  assert.ok(!L.cardReady({ img: 'img/a.webp', front: ' ' }) && !L.cardReady({ front: 'a' }));
});
t('decks: pasted notes become cards', () => {
  const r = L.parseCards('Trilobite - Sea animal\n2. Mantle: hot rock\n\n• K-T boundary – thin clay layer\nPangaea\tOne continent\tx\n#separator:tab\njust words\nT. rex = big theropod\nwell-known - a - b');
  assert.deepEqual(r.cards.map(c => c.front), ['Trilobite', 'Mantle', 'K-T boundary', 'Pangaea', 'T. rex', 'well-known']);
  assert.equal(r.cards[5].back, 'a - b'); assert.equal(r.cards[3].back, 'One continent x'); assert.deepEqual(r.skipped, ['just words']);
});
t('decks: typed names forgive small slips, not other words', () => {
  assert.equal(L.typedName('Sedimentary rock', 'the sedimentary  Rock'), 'right');
  assert.equal(L.typedName('Mantle', 'mantel'), 'close'); assert.equal(L.typedName('Trilobite', 'trilobyte'), 'close');
  assert.equal(L.typedName('Magma', 'lava'), 'no'); assert.equal(L.typedName('Core', 'cope'), 'no'); assert.equal(L.typedName('65 million', '66 million'), 'no');
  assert.equal(L.typedName('Mantle', ''), 'no');
});
t('decks: the description never gives the word away', () => {
  assert.equal(L.hideName('A fault is a crack; faults move.', 'Fault'), 'A ____ is a crack; ____ move.');
  assert.equal(L.hideName('T. rex was a T. rex', 'T. rex'), '____ was a ____');
});
t('decks: every card is seen again in the days before a test', () => {
  const it = (s, due, last) => ({ s, d: 5, due, last });
  const items = { strong: it(60, '2027-04-01', '2027-01-20'), weak: it(8, '2027-03-01', '2027-01-20'), soon: it(3, '2027-02-02', '2027-01-30'), done: it(9, '2027-03-01', '2027-02-08'), fresh: { due: '2027-02-01', new: 1 } };
  const p = L.testPlan(items, '2027-02-01', '2027-02-10');
  assert.deepEqual(Object.keys(p).sort(), ['strong', 'weak']);
  assert.ok(p.strong < p.weak && p.strong >= '2027-02-05' && p.weak < '2027-02-10');
  assert.deepEqual(L.testPlan(items, '2027-02-10', '2027-02-10'), {});
  const eve = L.testPlan({ a: it(9, '2027-03-01', '2027-01-01') }, '2027-02-09', '2027-02-10'); assert.equal(eve.a, '2027-02-09');
});
t('decks: planned day by day, no card comes up twice in the days before a test and none is missed', () => {
  const add = L.addDays, test = '2027-02-10', seen = {}, items = {};
  for (let i = 0; i < 40; i++) items['c' + i] = { s: 3 + i * 2, d: 5, due: add('2027-01-25', i), last: '2027-01-20' };
  for (let day = '2027-01-25'; day < test; day = add(day, 1)) {
    const plan = L.testPlan(items, day, test), due = Object.keys(items).filter(k => (plan[k] || items[k].due) <= day);
    if (day >= '2027-02-05') assert.ok(due.length <= 24, due.length + ' cards on ' + day);
    due.forEach(k => { if (day >= '2027-02-05') seen[k] = (seen[k] || 0) + 1; items[k].last = day; items[k].due = add(day, 20); items[k].s += 10; });
  }
  assert.equal(Object.keys(seen).length, 40); assert.ok(Object.values(seen).every(n => n === 1), 'a card came up twice');
});
t('decks: the short way of writing a name counts', () => {
  assert.equal(L.typedName('Tyrannosaurus rex', 'T. rex'), 'right'); assert.equal(L.typedName('Divergent boundary', 'divergent'), 'right'); assert.equal(L.typedName('Banded iron formation', 'BIF'), 'right');
  assert.equal(L.typedName('Trace fossil', 'body'), 'no'); assert.equal(L.typedName('Corythosaurus', 'duckbill', ['duckbill']), 'right'); assert.equal(L.typedName('Tyrannosaurus rex', 'rex'), 'no');
});
t('decks: two of the three wrong names are close to the right one, and none is the right one', () => {
  const cards = [['Triassic', 'Period 252 to 201 million years ago'], ['Jurassic', 'Period 201 to 143 million years ago'], ['Cretaceous', 'Period 143 to 66 million years ago'], ['Magma', 'Melted rock below ground'], ['Lava', 'Melted rock above ground'], ['Pluton', 'Body of rock cooled deep down'], ['Delta', 'Mud dropped where a river ends']].map(c => ({ front: c[0], back: c[1] }));
  for (let i = 0; i < 40; i++) { const g = L.lookalikes('Triassic', cards[0].back, cards, L.seeded(i)); assert.equal(new Set(g).size, 3); assert.ok(!g.includes('Triassic')); assert.ok(g.includes('Jurassic') || g.includes('Cretaceous'), g.join()); }
});
const W = require('../assets/web/js/words.js');
t('labels: words on one line or stacked close together are one label, columns are not', () => {
  const w = (text, x, y, ww) => ({ text, x, y, w: ww, h: 22, sure: 90 }), g = W.group([w('Secondary', 100, 100, 120), w('cone', 130, 128, 60), w('Magma', 500, 100, 90), w('chamber', 598, 100, 100), w('Vent', 100, 400, 60)], 1000, 700);
  assert.deepEqual(g.map(x => x.text).sort(), ['Magma chamber', 'Secondary cone', 'Vent']);
});
t('labels: a tap finds the ink under it and nothing on empty paper', () => {
  const gray = new Uint8Array(1000 * 600).fill(240); for (let y = 200; y < 224; y++) for (let x = 300; x < 420; x++) if (x % 12 < 5) gray[y * 1000 + x] = 20;
  const b = W.labelAt(gray, 1000, 600, 350, 212); assert.ok(b && b.x <= 300 && b.x + b.w >= 412 && b.y <= 200 && b.y + b.h >= 223 && b.w < 180, JSON.stringify(b));
  assert.equal(W.labelAt(gray, 1000, 600, 700, 450), null);
});
t('labels: a box that starts after the first letter grows to it, a right one stays', () => {
  const gray = new Uint8Array(1000 * 600).fill(240); for (let y = 200; y < 224; y++) for (let x = 300; x < 420; x++) if (x % 12 < 5) gray[y * 1000 + x] = 20;
  const cut = W.grow(gray, 1000, 600, { x: 322, y: 197, w: 98, h: 30, line: 24 }); assert.ok(cut && cut.x <= 300 && cut.x + cut.w >= 412 && cut.w < 180, JSON.stringify(cut));
  assert.equal(W.grow(gray, 1000, 600, { x: 296, y: 196, w: 124, h: 32, line: 24 }), null);
});
console.log('logic tests: ' + n + ' passed' + (process.exitCode ? ' (with failures)' : ''));

// The validator answers later, so its checks run after the count above.
{
  const V = require('../assets/web/js/validate.js');
  const errs = item => V.validate({ format: 1, id: 'ev.t', title: 'T', units: [{ id: 'u', title: 'U', lessons: [{ id: 'l', title: 'L', steps: [{ id: 's', type: 'scene', alt: 'x', items: [item], frames: [{ md: 'Hi', set: { m: { v: 1, bw: 40 } } }] }] }] }] },
    { readJson: () => Promise.resolve(null), exists: () => Promise.resolve(true) }).then(r => r.errors.length);
  Promise.all([{ id: 'm', shape: 'mol', atoms: [['O', 0, 0], ['H', 9, 9]], bonds: [[0, 1]] }, { id: 'm', shape: 'gas', n: 5 }, { id: 'm', shape: 'mol', atoms: [['O', 0, 0]], bonds: [[0, 1]] }, { id: 'm', shape: 'mol' }].map(errs))
    .then(r => { assert.deepEqual(r, [0, 0, 1, 1]); console.log('scene checks: molecules and gas passed'); })
    .catch(e => { process.exitCode = 1; console.log('FAIL validator: molecules and gas in a scene', e.message); });
}
