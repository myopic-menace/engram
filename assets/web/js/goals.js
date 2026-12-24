/* Engram 2.9: goals.
   Daily quests (three a day, a chest for all three), the year heatmap, "Just 2 minutes", a gentle
   welcome back after a gap, course mastery runs, and a Monday recap of the week before. */
(function () {
  'use strict';
  var E = window.Engram, L = window.EngramLogic, MD = window.EngramMD, F = E.Fun;
  var esc = MD.esc, ui = E.ui, VIEWS = E.VIEWS, BIND = E.BIND, ACTIONS = E.ACTIONS, ic = F.ic;
  function st() { return E.state(); }
  function fun() { var S = st(); if (!S.fun) S.fun = {}; return S.fun; }
  function C() { return E.courses(); }
  function today() { return E.today(); }
  function dayRec(k) { return st().days[k] || {}; }
  var active = L.active;
  function addDays(k, n) { var d = F.parseDay(k); d.setDate(d.getDate() + n); return F.dayKey(d); }
  function dueNow() { return E.dueCount(); }

  /* ================= Today's own counters ================= */
  function qday() { var f = fun(); if (!f.qday || f.qday.d !== today()) f.qday = { d: today(), combo: 0, flawless: 0, dice: 0, quick: 0 }; return f.qday; }
  var answered = F.answered;
  F.answered = function (correct, cur) { answered.apply(this, arguments); if (cur && cur.combo > qday().combo) qday().combo = cur.combo; };
  var finished = F.finished;
  F.finished = function (cur, info) {
    var q = qday();
    if (cur.kind === 'lesson' && cur.answered >= 3 && cur.correct === cur.answered) q.flawless++;
    if (cur.kind === 'lesson' && F.diceLesson && cur.lesson && F.diceLesson === cur.cid + '|' + cur.lesson.id) { q.dice++; F.diceLesson = null; }
    if (cur.quick) q.quick++;
    finished.apply(this, arguments);
    if (cur.mastery) masteryResult(cur);
    if (cur.comeback && F.earn('comeback:' + today(), true)) chip('gift', 'Welcome back · a chest is waiting');
    setTimeout(checkQuests, 1600);
  };
  function chip(icon, text) {
    var box = document.querySelector('#player .donechips');
    if (!box) { var anchor = document.querySelector('#player .done-wrap h2 + p') || document.querySelector('#player .done-wrap h2'); if (!anchor) return; anchor.insertAdjacentHTML('afterend', '<div class="donechips"></div>'); box = document.querySelector('#player .donechips'); }
    box.insertAdjacentHTML('beforeend', '<span class="dchip" style="animation-delay:.9s">' + ic(icon, 15) + esc(text) + '</span>');
  }

  /* ================= Daily quests ================= */
  var POOL = [
    [ // steady
      { id: 'lesson1', text: 'Finish a lesson', goal: 1, v: function (d) { return d.lessons || 0; } },
      { id: 'review10', text: 'Do 10 reviews', goal: 10, v: function (d) { return d.reviews || 0; } },
      { id: 'answer20', text: 'Answer 20 questions', goal: 20, v: function (d) { return d.answered || 0; } }
    ],
    [ // a push
      { id: 'right25', text: 'Get 25 answers right', goal: 25, v: function (d) { return d.correct || 0; } },
      { id: 'mins12', text: 'Study for 12 minutes', goal: 12, v: function (d) { return Math.floor((d.ms || 0) / 60000); } },
      { id: 'pts120', text: 'Earn 120 league points', goal: 120, v: function (d) { return F.pointsOf(d); } },
      { id: 'lesson2', text: 'Finish 2 lessons', goal: 2, v: function (d) { return d.lessons || 0; } }
    ],
    [ // something fun
      { id: 'combo8', text: 'Get 8 right in a row', goal: 8, v: function () { return qday().combo; } },
      { id: 'flawless', text: 'Finish a lesson with no mistakes', goal: 1, v: function () { return qday().flawless; } },
      { id: 'dice', text: 'Finish a lesson the dice picks', goal: 1, v: function () { return qday().dice; } },
      { id: 'quick', text: 'Do a 2-minute review', goal: 1, v: function () { return qday().quick; } },
      { id: 'clear', text: 'Clear every due review', goal: 1, v: function (d) { return (d.reviews || 0) > 0 && dueNow() === 0 ? 1 : 0; } }
    ]
  ];
  function hash(s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
  /** Pure: the three quests for a day key. */
  F.questsFor = function (k, due) { // due: reviews waiting when the day began; without enough of them no quest asks for reviews
    return POOL.map(function (g, i) { var ok = due == null ? g : g.filter(function (q) { return !(due < ({ review10: 10, quick: 1, clear: 1 }[q.id] || 0)); }); return ok[hash(k + ':' + i) % ok.length]; });
  };
  function quests() {
    var d = dayRec(today());
    return F.questsFor(today(), E.day().dueStart).map(function (q) { var v = Math.min(q.goal, q.v(d)); return { id: q.id, text: q.text, goal: q.goal, v: v, done: v >= q.goal }; });
  }
  F.quests = quests;
  function checkQuests() {
    if (!Object.keys(C()).length) return;
    var qs = quests(); if (!qs.every(function (q) { return q.done; })) return;
    if (F.earn('quests:' + today(), true)) { F.sound('promo'); F.toast({ icon: 'gift', title: 'Daily quests complete', sub: 'All three done. A chest is waiting on Today.' }); }
  }
  F.checkQuests = checkQuests;
  function questCard() {
    var qs = quests(), n = qs.filter(function (q) { return q.done; }).length, all = n === 3;
    return '<div class="kicker row" style="justify-content:space-between"><span>Daily quests</span><span class="setprog' + (all ? ' done' : '') + '">' + (all ? ic('check', 13) + 'Chest earned' : n + ' / 3') + '</span></div><div class="glass card quests">' +
      qs.map(function (q) {
        var pct = q.v / q.goal;
        return '<div class="quest' + (q.done ? ' done' : '') + '"><span class="qring" style="--p:' + (pct * 100).toFixed(0) + '">' + (q.done ? ic('check', 14) : '') + '</span><div class="grow"><div class="qt">' + esc(q.text) + '</div>' + (q.goal > 1 && !q.done ? '<div class="muted small">' + q.v + ' of ' + q.goal + '</div>' : '') + '</div></div>';
      }).join('') + (all ? '' : '<div class="muted small" style="margin-top:6px">Finish all three for a reward chest. New quests tomorrow.</div>') + '</div>';
  }

  /* ================= Welcome back ================= */
  function gapDays() {
    var S = st(), t = today(); if (active(S.days[t])) return 0;
    var keys = Object.keys(S.days).filter(function (k) { return k < t && active(S.days[k]); }).sort(); if (!keys.length) return 0;
    var last = keys[keys.length - 1], n = 0, k = addDays(last, 1);
    while (k < t && n < 400) { if (!S.pauses[k]) n++; k = addDays(k, 1); }
    return n;
  }
  F.gapDays = gapDays;

  /* ================= Today additions ================= */
  function quickSays(learned) { // what startQuick will really bring
    var due = dueNow(), n = Math.min(5, due || learned), one = n === 1;
    return due ? n + ' quick review' + (one ? '' : 's') + (due > 5 ? ', most at risk first' : '') : n + ' quick question' + (one ? '' : 's') + ' from things you\'ve learned';
  }
  var todayView = VIEWS.today;
  VIEWS.today = function () {
    var html = todayView.apply(this, arguments);
    if (!Object.keys(C()).length) return html;
    var top = '', gap = gapDays(), S = st(), used = E.inUse(), learned = Object.keys(S.srs).filter(function (k) { return !S.srs[k].suspended && !L.isNew(S.srs[k]) && used(k); }).length;
    if (gap >= 2 && learned) top += '<div class="glass card comeback"><div class="row" style="gap:14px"><div class="chestmini">' + F.chestSvg() + '</div><div class="grow"><div style="font-weight:750;font-size:17px">Welcome back</div><div class="muted small">Good to see you. A 5-question warm-up gets you going again, and there\'s a chest in it.</div></div></div><button class="btn primary block" data-act="comeback" style="margin-top:12px">' + ic('play', 16) + 'Start the warm-up</button></div>';
    if (learned) top += '<button class="glass card tap quickcard" data-act="quick"><span class="qicon">' + ic('review', 20) + '</span><div class="grow"><div style="font-weight:700">Just 2 minutes</div><div class="muted small">' + quickSays(learned) + '</div></div>' + ic('play', 18) + '</button>';
    var at = html.indexOf('<div class="kicker">');
    html = at < 0 ? html + top : html.slice(0, at) + top + html.slice(at);
    var qc = questCard(), at2 = html.indexOf('<div class="kicker">This week');
    return at2 < 0 ? html + qc : html.slice(0, at2) + qc + html.slice(at2);
  };
  ACTIONS.quick = function () { E.haptic('tap'); E.Player.startQuick(); };
  ACTIONS.comeback = function () { E.haptic('tap'); E.Player.startQuick({ comeback: true }); };
  var todayBind = BIND.today;
  BIND.today = function () { var r = todayBind.apply(this, arguments); checkQuests(); setTimeout(maybeRecap, 700); return r; };

  /* ================= Year heatmap ================= */
  function heatmap() {
    var S = st(), t = today(), start = F.parseDay(F.weekOf(t)); start.setDate(start.getDate() - 7 * 52);
    var cells = '', k = F.dayKey(start), days = 0, best = 0, bestK = null, months = '', lastM = -1, col = 0;
    while (k <= t) {
      var d = F.parseDay(k), dowi = (d.getDay() + 6) % 7, p = F.pointsOf(S.days[k]);
      if (dowi === 0) { if (d.getMonth() !== lastM && d.getDate() <= 7 && col < 49) { // a name needs four weeks of room
        months += '<span style="grid-column:' + (col + 1) + '">' + d.toLocaleDateString(undefined, { month: 'short' }) + '</span>'; lastM = d.getMonth(); } col++; }
      var did = active(S.days[k]); // the streak counts every day you did something, points or not
      var lv = !did && !p ? 0 : p < 40 ? 1 : p < 100 ? 2 : p < 180 ? 3 : 4;
      if (did || p) { days++; if (p > best) { best = p; bestK = k; } }
      cells += '<i class="l' + lv + (S.pauses[k] && !p ? ' rest' : '') + (k === t ? ' now' : '') + '" style="grid-column:' + col + ';grid-row:' + (dowi + 1) + '" title="' + k + ' · ' + p + ' pts"></i>';
      k = addDays(k, 1);
    }
    return '<div class="kicker">Your year</div><div class="glass card yearheat"><div class="heatwrap"><div class="hmonths" style="grid-template-columns:repeat(' + col + ',minmax(0,1fr))">' + months + '</div><div class="hgrid" style="grid-template-columns:repeat(' + col + ',minmax(0,1fr))">' + cells + '</div></div>' +
      '<div class="row small" style="margin-top:10px;gap:10px"><span class="grow muted">' + days + ' study day' + (days === 1 ? '' : 's') + ' in the last year' + (bestK ? ' · best day ' + best + ' pts' : '') + '</span><span class="hkey"><i class="l0"></i><i class="l1"></i><i class="l2"></i><i class="l3"></i><i class="l4"></i></span></div></div>';
  }
  var statsView = VIEWS.stats;
  VIEWS.stats = function () {
    var html = statsView.apply(this, arguments).replace(/<div class="kicker">Last 5 weeks<\/div><div class="glass card"><div class="heat">[\s\S]*?<\/div><\/div>/, ''), add = heatmap() + '<button class="glass card tap recapbtn" data-act="recap"><span class="qicon">' + ic('trophy', 20) + '</span><div class="grow"><div style="font-weight:700">Last week\'s recap</div><div class="muted small">Your week in one card</div></div>' + ic('chev', 18).replace('<svg', '<svg class="chevr"') + '</button>';
    var at = html.indexOf('<div class="kicker">', html.indexOf('league') + 1);
    return at < 0 ? html + add : html.slice(0, at) + add + html.slice(at);
  };

  /* ================= Weekly recap ================= */
  /** Pure-ish: a summary of the week starting `wk` (a Monday key). */
  F.weekSummary = function (wk) {
    var S = st(), out = { wk: wk, pts: 0, lessons: 0, reviews: 0, answered: 0, correct: 0, ms: 0, active: 0, best: null, crowns: 0, chests: 0 };
    for (var i = 0; i < 7; i++) {
      var k = addDays(wk, i), r = S.days[k]; if (!r) continue;
      var p = F.pointsOf(r); out.pts += p; out.lessons += r.lessons || 0; out.reviews += r.reviews || 0; out.answered += r.answered || 0; out.correct += r.correct || 0; out.ms += r.ms || 0;
      if (active(r)) out.active++;
      if (p && (!out.best || p > out.best.p)) out.best = { k: k, p: p };
    }
    var got = (fun().chests || {}).got || {}, end = addDays(wk, 7);
    Object.keys(got).forEach(function (k) { if (got[k] >= wk && got[k] < end) { out.chests++; if (/^crown:/.test(k)) out.crowns++; } });
    var lg = F.league(S.days, S.pauses, end), h = lg.hist.filter(function (x) { return x.wk === wk; })[0];
    out.change = h ? h.change : 0; out.div = F.DIVS[h ? h.div : lg.div][0];
    return out;
  };
  function recapSheet(wk) {
    var w = F.weekSummary(wk), acc = w.answered ? Math.round(w.correct / w.answered * 100) + '%' : '—';
    var d0 = F.parseDay(wk), d6 = F.parseDay(addDays(wk, 6)), fmt = function (d) { return d.toLocaleDateString(undefined, { month: 'short', day: 'numeric' }); };
    var stat = function (v, l) { return '<div class="glass stat"><b>' + v + '</b><span>' + l + '</span></div>'; };
    var html = '<div class="recap"><div class="kicker" style="margin-top:0">Week of ' + fmt(d0) + ' – ' + fmt(d6) + '</div><h3>' + (w.active ? (w.active >= 5 ? 'A strong week' : w.active >= 3 ? 'A solid week' : 'A start') : 'A quiet week') + '</h3>' +
      '<div class="recapgrid">' + stat(w.pts, 'league points') + stat(w.lessons, 'lessons') + stat(w.reviews, 'reviews') + stat(acc, 'accuracy') + stat(E.fmtTime(w.ms), 'focused') + stat(w.active + '/7', 'days studied') + '</div>' +
      '<div class="recaplines">' +
      (w.best ? '<div>' + ic('star', 15) + 'Best day: ' + F.parseDay(w.best.k).toLocaleDateString(undefined, { weekday: 'long' }) + ' · ' + w.best.p + ' pts</div>' : '') +
      '<div>' + ic('trophy', 15) + (w.change > 0 ? 'Promoted to ' + esc(w.div) : w.change < 0 ? 'Moved to ' + esc(w.div) : 'Stayed in ' + esc(w.div)) + '</div>' +
      (w.crowns ? '<div>' + ic('crown', 15) + w.crowns + ' unit crown' + (w.crowns > 1 ? 's' : '') + ' earned</div>' : '') +
      (w.chests ? '<div>' + ic('gift', 15) + w.chests + ' chest' + (w.chests > 1 ? 's' : '') + ' earned</div>' : '') + '</div>' +
      '<div class="btnrow"><button class="btn" data-a="stats">See stats</button><button class="btn primary" data-a="ok">Onward</button></div></div>';
    ui.sheet(html, function (el) {
      el.addEventListener('click', function (e) { var b = e.target.closest('[data-a]'); if (!b) return; E.haptic('tap'); ui.closeSheet(); if (b.dataset.a === 'stats') setTimeout(function () { E.go('stats'); }, 200); });
    });
  }
  function maybeRecap() {
    var f = fun(), wk = F.weekOf(today()), last = addDays(wk, -7);
    if (f.recapWk === wk) return;
    if (!f.recapWk) { f.recapWk = wk; E.save(); return; } // starts next Monday
    f.recapWk = wk; E.save();
    if (document.querySelector('.sheet.on') || document.querySelector('#player.on')) return;
    if (F.weekSummary(last).active) recapSheet(last);
  }
  ACTIONS.recap = function () { recapSheet(addDays(F.weekOf(today()), -7)); };

  /* ================= Course mastery ================= */
  var ROMAN = ['', 'I', 'II', 'III'];
  function mastery(cid) { var f = fun(); if (!f.mastery) f.mastery = {}; return f.mastery[cid] || (f.mastery[cid] = { lvl: 0 }); }
  function courseDone(cid) {
    var m = C()[cid], p = st().progress[cid] || {}; if (!m) return false;
    var all = []; (m.units || []).forEach(function (u) { all = all.concat(u.lessons); });
    return all.length > 0 && all.every(function (l) { return p[l.id] && p[l.id].done; });
  }
  function masteryResult(cur) {
    var cid = cur.mastery, ms = mastery(cid), acc = cur.answered ? cur.correct / cur.answered : 0;
    ms.last = today(); ms.best = Math.max(ms.best || 0, acc);
    if (acc >= 0.9 && ms.lvl < 3) {
      ms.lvl++; E.save(); F.earn('mastery:' + cid + ':' + ms.lvl, true); F.sound('promo');
      chip('crown', 'Mastery ' + ROMAN[ms.lvl] + ' reached · a chest is waiting');
    } else { E.save(); chip('target', Math.round(acc * 100) + '% on first tries' + (ms.lvl < 3 ? ' · 90% raises mastery' : '')); }
  }
  function masteryCard(cid) {
    var ms = mastery(cid), m = C()[cid], ready = ms.last !== today() && ms.lvl < 3;
    var stars = [1, 2, 3].map(function (i) { return '<span class="mstar' + (i <= ms.lvl ? ' on' : '') + '">' + ic('crown', 18) + '</span>'; }).join('');
    return '<div class="kicker">Mastery</div><div class="glass card mastery"><div class="row" style="gap:12px"><div class="mstars">' + stars + '</div><div class="grow"><div style="font-weight:700">' + (ms.lvl ? 'Mastery ' + ROMAN[ms.lvl] + (ms.lvl === 3 ? ' · complete' : '') : 'Course finished') + '</div><div class="muted small">' +
      (ms.lvl >= 3 ? 'You\'ve mastered ' + esc(m.title) + '. Reviews keep it fresh.' : ready ? '15 mixed questions from the whole course. 90% on first tries raises your mastery and earns a chest.' : 'Next run tomorrow: a day between runs makes the level mean more.') + '</div></div></div>' +
      (ready ? '<button class="btn primary block" data-mastery="' + esc(cid) + '" style="margin-top:12px">' + ic('play', 16) + 'Start mastery run ' + ROMAN[ms.lvl + 1] + '</button>' : '') + '</div>';
  }
  F.masteryLevel = function (cid) { return mastery(cid).lvl; };
  var courseView = VIEWS.course;
  VIEWS.course = function (cid) {
    var html = courseView.apply(this, arguments);
    if (!courseDone(cid)) return html;
    var at = html.indexOf('<div class="glass unit');
    if (at < 0) at = html.indexOf('<div class="kicker">');
    return at < 0 ? html + masteryCard(cid) : html.slice(0, at) + masteryCard(cid) + html.slice(at);
  };
  var courseBind = BIND.course;
  BIND.course = function (v, cid) {
    var r = courseBind.apply(this, arguments);
    v.addEventListener('click', function (e) { var b = e.target.closest('[data-mastery]'); if (b) { e.stopPropagation(); E.haptic('tap'); E.Player.startMastery(b.dataset.mastery); } });
    return r;
  };
})();
