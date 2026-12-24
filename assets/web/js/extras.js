/* Engram 2.3: per-course stats, milestones (with rough college-credit equivalence), daily reminder wiring. */
(function () {
  'use strict';
  var E = window.Engram, L = window.EngramLogic, MD = window.EngramMD, IC = window.ICON;
  var esc = MD.esc, h = E.h, ui = E.ui, VIEWS = E.VIEWS, BIND = E.BIND, ACTIONS = E.ACTIONS, CR = L.credits;
  var st = function () { return E.state(); }, C = function () { return E.courses(); };

  /* ================= Per-course counters ================= */
  E.cstat = function (cid) {
    var S = st(); if (!S || !cid) return null;
    if (!S.cstats) S.cstats = {};
    return S.cstats[cid] || (S.cstats[cid] = { a: 0, c: 0, ms: 0, rv: 0 });
  };

  /* ================= Credits ================= */
  function credit(cid) {
    var m = C()[cid], pr = h.courseProgress(cid), total = CR.of(m);
    return { total: total, earned: Math.round(total * pr.pct * 100) / 100, subject: CR.subject(m), pct: pr.pct, authored: !!(m && m.credits) };
  }
  function bySubject() {
    var out = {}, sum = 0;
    Object.keys(C()).forEach(function (cid) {
      var c = credit(cid); if (!c.earned) return;
      out[c.subject] = (out[c.subject] || 0) + c.earned; sum += c.earned;
    });
    return { subjects: out, total: Math.round(sum * 100) / 100 };
  }
  function fmtCr(n) { return !n ? '0' : n >= 10 ? Math.round(n) : n >= 1 ? n.toFixed(1).replace(/\.0$/, '') : n.toFixed(2).replace(/0$/, ''); }

  /* ================= Milestones ================= */
  var STREAK = [3, 7, 14, 30, 60, 100, 200, 365], LESSONS = [1, 10, 25, 50, 100, 250, 500], REVIEWS = [100, 500, 1000, 5000];
  var M = E.Milestones = {};
  /** Every milestone reached right now: [{ id, icon, title, sub }] */
  M.reached = function () {
    var S = st(), today = E.today(), out = [], lessons = 0, reviews = 0;
    Object.keys(S.days).forEach(function (k) { lessons += S.days[k].lessons || 0; reviews += S.days[k].reviews || 0; });
    var streak = L.streak(S.days, today, S.pauses);
    STREAK.forEach(function (n) { if (streak >= n) out.push({ id: 'streak:' + n, icon: 'flame', title: n + '-day streak', sub: n >= 30 ? 'A real habit now. Remarkable consistency.' : 'Showing up is most of it.' }); });
    LESSONS.forEach(function (n) { if (lessons >= n) out.push({ id: 'lessons:' + n, icon: 'star', title: n === 1 ? 'First lesson done' : n + ' lessons finished', sub: n === 1 ? 'The hardest one is the first.' : 'Bite by bite, it adds up.' }); });
    REVIEWS.forEach(function (n) { if (reviews >= n) out.push({ id: 'reviews:' + n, icon: 'review', title: n.toLocaleString() + ' reviews', sub: 'Each one makes the memory last longer.' }); });
    Object.keys(C()).forEach(function (cid) {
      var m = C()[cid], c = credit(cid), pct = Math.round(c.pct * 100);
      if (m.draft) return; // still being written: finishing what exists isn't finishing the course
      [25, 50, 75, 100].forEach(function (q) {
        if (pct < q) return;
        var t = q === 100 ? 'Finished ' + m.title : q === 50 ? 'Halfway through ' + m.title : q + '% of ' + m.title;
        var sub = c.total >= 0.5 ? '≈ ' + fmtCr(c.earned) + ' of ' + fmtCr(c.total) + ' college credit hours in ' + c.subject + '.' : q === 100 ? 'Every lesson done. Reviews keep it fresh.' : 'Keep the momentum.';
        out.push({ id: 'course:' + cid + ':' + q, icon: q === 100 ? 'trophy' : 'target', title: t, sub: sub });
      });
      (Array.isArray(m.equivalents) ? m.equivalents : []).forEach(function (q, i) {
        if (q && pct >= q.at && q.text) out.push({ id: 'eq:' + cid + ':' + i + ':' + q.at, icon: 'cap', title: q.text, sub: m.title + ' · ' + pct + '% complete' });
      });
    });
    var bs = bySubject();
    Object.keys(bs.subjects).forEach(function (sj) {
      CR.SUBJECT.forEach(function (t) { if (bs.subjects[sj] >= t[0]) out.push({ id: 'subj:' + sj.toLowerCase() + ':' + t[0], icon: 'cap', title: 'You\'ve done ' + CR.phrase(t, sj), sub: '≈ ' + fmtCr(bs.subjects[sj]) + ' credit hours. A rough equivalence, not a credential.' }); });
    });
    CR.TOTAL.forEach(function (t) { if (bs.total >= t[0]) out.push({ id: 'total:' + t[0], icon: 'cap', title: 'That\'s ' + t[1], sub: '≈ ' + fmtCr(bs.total) + ' credit hours across all courses.' }); });
    return out;
  };
  // On the first run after updating, count what was already reached without a flood of toasts.
  function ensureInit() {
    var S = st(); if (!S || S.msInit) return;
    if (!S.msEarned) S.msEarned = {}; if (!S.msLog) S.msLog = [];
    M.reached().forEach(function (x) { if (!S.msEarned[x.id]) S.msEarned[x.id] = E.today(); });
    S.msInit = 1; E.save();
  }
  M.check = function () {
    ensureInit();
    var S = st(), fresh = M.reached().filter(function (x) { return !S.msEarned[x.id]; });
    if (!fresh.length) return [];
    fresh.forEach(function (x) { S.msEarned[x.id] = E.today(); S.msLog.push({ id: x.id, day: E.today(), title: x.title, sub: x.sub, icon: x.icon }); });
    if (S.msLog.length > 200) S.msLog = S.msLog.slice(-200);
    E.save();
    // the most meaningful first, and at most three in a row
    var rank = function (x) { return /^(total|subj|eq)/.test(x.id) ? 0 : /^course/.test(x.id) ? 1 : 2; };
    var top = {}; // when several steps of one ladder are crossed at once, only the highest is announced
    fresh.forEach(function (x) { var g = /^eq:/.test(x.id) ? x.id : x.id.replace(/:[^:]+$/, ''); top[g] = x; });
    Object.keys(top).map(function (g) { return top[g]; }).sort(function (a, b) { return rank(a) - rank(b); }).slice(0, 3).forEach(M.toast);
    return fresh;
  };

  /* ---------- Toast cards ---------- */
  var q = [], showing = false, hideNow = null, wait = 0;
  /** A lesson or review starts: the card on screen leaves, and the ones behind it wait until the questions are over. */
  M.hush = function () { if (hideNow) hideNow(); };
  function busy() { var c = E.Player && E.Player._cur(); return !!c && !c.finished; }
  M.toast = function (x) { q.push(x); if (!showing) next(); };
  function next() {
    clearTimeout(wait);
    if (!q.length) { showing = false; return; }
    showing = true;
    if (busy()) { wait = setTimeout(next, 700); return; }
    var x = q.shift();
    var el = document.createElement('div');
    el.className = 'mstoast glass';
    el.setAttribute('role', 'status');
    el.innerHTML = '<div class="msi">' + (IC[x.icon] || IC.star) + '</div><div class="grow"><div class="mst">' + esc(x.title) + '</div><div class="mss">' + esc(x.sub || '') + '</div></div>';
    document.body.appendChild(el);
    E.haptic('success');
    requestAnimationFrame(function () { requestAnimationFrame(function () { el.classList.add('on'); }); });
    var gone = false;
    function hide() { if (gone) return; gone = true; hideNow = null; el.classList.remove('on'); setTimeout(function () { el.remove(); next(); }, 320); }
    hideNow = el.onclick = hide;
    setTimeout(hide, 5200);
  }

  /* ================= Per-course stats card ================= */
  function courseStats(cid) {
    var S = st(), m = C()[cid], cs = (S.cstats || {})[cid] || { a: 0, c: 0, ms: 0, rv: 0 }, pr = h.courseProgress(cid), today = E.today(), wk = L.addDays(today, 7);
    var items = 0, due7 = 0, rsum = 0, rn = 0, used = E.inUse(), live = E.isLive(cid);
    Object.keys(S.srs).forEach(function (k) {
      if (k.split('|')[0] !== cid) return;
      var it = S.srs[k]; if (it.suspended || (live && !used(k))) return;
      if (!L.isNew(it)) items++;
      if (it.due <= wk) due7++;
      if (!L.isNew(it)) { rsum += L.retrievability(it, today); rn++; }
    });
    var p = S.progress[cid] || {}, weak = null;
    h.allLessons(m).forEach(function (x) { var r = p[x.lesson.id]; if (r && r.done && r.best != null && r.best < 0.85 && (!weak || r.best < weak.best)) weak = { l: x.lesson, best: r.best }; });
    var c = credit(cid);
    function cell(v, label) { return '<div class="glass"><b' + (String(v).length > 5 ? ' class="long"' : '') + '>' + v + '</b><span>' + label + '</span></div>'; }
    var html = '<div class="kicker">Your stats</div><div class="statgrid cstats">' +
      cell(pr.done + '/' + pr.total, 'lessons') + cell(cs.a ? Math.round(cs.c / cs.a * 100) + '%' : '—', 'accuracy') + cell(h.fmtTime ? h.fmtTime(cs.ms) : E.fmtTime(cs.ms), 'time') +
      cell(cs.rv, 'reviews') + cell(items, 'in memory') + cell(rn ? Math.round(rsum / rn * 100) + '%' : '—', 'recall today') + '</div>';
    var lines = [];
    lines.push('<div class="set"><div class="t"><div>' + due7 + ' due in the next 7 days</div><div>' + (due7 ? 'Spaced out so a few a day keeps them' : 'Nothing coming up') + '</div></div></div>');
    if (weak) lines.push('<button class="set" style="width:100%;text-align:left" data-lesson="' + esc(weak.l.id) + '"><div class="t"><div>Weakest: ' + esc(weak.l.title) + '</div><div>Best ' + Math.round(weak.best * 100) + '% on first tries · tap to redo</div></div></button>');
    if (c.total >= 0.25) lines.push('<div class="set"><div class="t"><div>≈ ' + fmtCr(c.earned) + ' of ' + fmtCr(c.total) + ' credit hours · ' + esc(c.subject) + '</div><div>' + (c.authored ? 'Set by the course author' : 'Estimated from lesson time') + ' · rough equivalence, not a credential</div></div></div>');
    if (!cs.a && pr.done) lines.push('<div class="muted small" style="padding:6px 0 2px">Time and accuracy are counted from version 2.3 on.</div>');
    return html + '<div class="glass card" style="padding:4px 18px;margin-top:10px">' + lines.join('') + '</div>';
  }
  var courseView = VIEWS.course;
  VIEWS.course = function (cid) {
    ensureInit();
    var html = courseView(cid), at = html.search(/<div class="glass unit( won)?">/);
    if (!C()[cid] || at < 0) return html;
    return html.slice(0, at) + voiceBanner(cid) + courseStats(cid) + '<div class="kicker">Lessons</div>' + html.slice(at);
  };
  /* Language course without a voice on this phone: say so up front, with the fix one tap away. */
  var voiceRetry = {};
  function voiceBanner(cid) {
    var m = C()[cid]; if (!m || !m.language || !E.Audio) return '';
    var info = E.Audio.voiceInfo(m.language);
    if (info.ready) return '';
    if (info.starting) {
      if (!voiceRetry[cid]) { voiceRetry[cid] = 1; setTimeout(function () { if (E.route && E.route().name === 'course' && E.route().arg === cid) E.refresh(); }, 1500); }
      return '';
    }
    var name = E.Audio.langName(m.language);
    return '<button class="glass card voicewarn" data-voice="' + esc(m.language) + '"><span class="vw-i">' + IC.play + '</span><div class="t"><b>No ' + esc(name) + ' voice on this phone</b><div class="small muted">Words can\'t be read aloud yet. Tap to see the two ways to add one.</div></div></button>';
  }
  document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('[data-voice]'); if (b && E.Audio) { E.haptic('tap'); E.Audio.voiceHelp(b.dataset.voice); } });
  ACTIONS.voices = function () {
    var langs = {};
    Object.keys(C()).forEach(function (cid) { var m = C()[cid]; if (m.language && E.isLive(cid)) (langs[m.language] = langs[m.language] || []).push(m.title); });
    var keys = Object.keys(langs);
    if (!keys.length) return ui.toast('None of your courses needs a voice yet. Language courses will show up here.');
    if (keys.length === 1) return E.Audio.voiceHelp(keys[0]);
    ui.menu('Voices', keys.map(function (k) { var ok = E.Audio.voiceInfo(k).ready; return { label: E.Audio.langName(k) + (ok ? ' · ready' : ' · not installed'), icon: 'play', go: function () { E.Audio.voiceHelp(k); } }; }));
  };

  /* ================= Stats: milestones & credit equivalence ================= */
  var statsView = VIEWS.stats;
  VIEWS.stats = function () {
    ensureInit();
    var S = st(), html = statsView(), bs = bySubject(), subs = Object.keys(bs.subjects).sort(function (a, b) { return bs.subjects[b] - bs.subjects[a]; });
    html += '<div class="kicker">College equivalence</div><div class="glass card">';
    if (!subs.length) html += '<div class="muted small">Finish lessons to start earning rough credit-hour equivalents. One credit hour is about 15 hours of instruction.</div>';
    else {
      html += '<div class="row" style="gap:14px;margin-bottom:10px">' + IC.cap.replace('<svg', '<svg style="width:30px;height:30px;color:var(--acc)"') + '<div class="grow"><div style="font-weight:650">≈ ' + fmtCr(bs.total) + ' credit hours</div><div class="muted small">' + (CR.reached(CR.TOTAL, bs.total) ? 'That\'s ' + CR.reached(CR.TOTAL, bs.total)[1] : 'Next: ' + CR.TOTAL[0][1] + ' at ' + CR.TOTAL[0][0]) + '</div></div></div>';
      subs.forEach(function (sj) {
        var n = bs.subjects[sj], r = CR.reached(CR.SUBJECT, n), nx = CR.next(CR.SUBJECT, n), lo = r ? r[0] : 0, hi = nx ? nx[0] : lo || 1;
        html += '<div class="eqrow"><div class="row"><b class="grow ellipsis">' + esc(sj) + '</b><span class="muted small">' + fmtCr(n) + ' cr</span></div>' +
          '<div class="bar"><i style="width:' + Math.min(100, Math.round((n - lo) / Math.max(0.01, hi - lo) * 100)) + '%"></i></div>' +
          '<div class="muted small">' + (r ? esc(CR.phrase(r, sj).replace(/^./, function (c) { return c.toUpperCase(); })) + (nx ? ' · next: ' + esc(CR.phrase(nx, sj)) : '') : 'Next: ' + esc(CR.phrase(nx, sj)) + ' at ' + nx[0] + ' cr') + '</div></div>';
      });
      html += '<div class="muted small" style="margin-top:10px">A rough guide by credit hours (about 15 hours of instruction each), not an accredited credential.</div>';
    }
    html += '</div>';
    var log = (S.msLog || []).slice(-8).reverse(), n = Object.keys(S.msEarned || {}).length;
    html += '<div class="kicker">Milestones · ' + n + '</div><div class="glass card" style="padding:6px 18px">' + (log.length ? log.map(function (x) {
      return '<div class="set"><span class="msi sm">' + (IC[x.icon] || IC.star) + '</span><div class="t"><div>' + esc(x.title) + '</div><div>' + esc(x.sub || '') + '</div></div><span class="muted small">' + esc(x.day.slice(5).replace('-', '/')) + '</span></div>';
    }).join('') : '<div class="set"><div class="t"><div>' + (n ? n + ' reached before milestones were tracked' : 'None yet') + '</div><div>Streaks, lesson counts and course progress show up here</div></div></div>') + '</div>';
    return html;
  };
  ['today', 'library'].forEach(function (k) { var f = VIEWS[k]; VIEWS[k] = function (a) { ensureInit(); return f.apply(this, arguments); }; });

  /* ================= Flag a question =================
     One tap in a lesson or review marks a question that looked wrong or confusing. The list can be shared
     (to Claude, a note, an email) with everything needed to find and fix it in the course files. */
  var F = E.Flags = {};
  var REASONS = [['wrong', 'Answer seems wrong'], ['unclear', 'Confusing wording'], ['picture', 'Picture or tap problem'], ['hard', 'Not taught yet / too hard'], ['other', 'Something else']];
  function keyOf(en) { return en.key || en.srsKey || (en.cid + '|' + (en.lid || '') + '|' + ((en.step && en.step.id) || '')); }
  function plain(md) { return String(md || '').replace(/\$\$?([^$]*)\$\$?/g, '$1').replace(/[*_`#>]|==/g, '').replace(/!\[[^\]]*\]\([^)]*\)/g, '[picture]').replace(/\s+/g, ' ').trim().slice(0, 220); }
  /** Flag without the sheet (used by "Remove and flag it"). */
  F.quick = function (en, session, reason, note) {
    var S = st(), k = keyOf(en), s = en.step || {}, m = C()[en.cid] || {}, li = en.lid ? E.lessonInfo(en.cid, en.lid) : null;
    S.flags = (S.flags || []).filter(function (f) { return f.k !== k; });
    S.flags.push({ k: k, cid: en.cid, cv: m.version || '', ct: m.title || en.cid, lid: en.lid || '', lt: li ? li.lesson.title : '', sid: s.id || '', type: en.card ? 'card' : s.type, vi: s._vi || 0,
      prompt: plain(s.prompt || s.text || (en.card && en.card.front) || ''), reason: reason || 'other', note: note || '', hold: false, day: E.today(), where: session ? session.kind : '' });
    E.save();
  };
  F.unquick = function (en) { var S = st(), k = keyOf(en); S.flags = (S.flags || []).filter(function (f) { return f.k !== k; }); E.save(); };

  /* ================= Removed cards (taken out of reviews for good, restorable) ================= */
  var R = E.Removed = {};
  R.add = function (en, k) {
    var S = st(), s = en.step || {}, m = C()[en.cid] || {}, li = en.lid ? E.lessonInfo(en.cid, en.lid) : null;
    S.removed = (S.removed || []).filter(function (r) { return r.k !== k; });
    S.removed.push({ k: k, cid: en.cid, ct: m.title || en.cid, lt: li ? li.lesson.title : '', prompt: plain(s.prompt || s.text || (en.card && en.card.front) || (en.vocab && en.vocab.word) || ''), day: E.today() });
  };
  R.drop = function (k) { var S = st(); S.removed = (S.removed || []).filter(function (r) { return r.k !== k; }); };
  R.list = function () { var S = st(); return (S.removed || []).filter(function (r) { var it = S.srs[r.k]; return it && it.removed; }); };
  R.restore = function (k) { var S = st(), it = S.srs[k]; if (it) { delete it.removed; if (!it.flagHeld) delete it.suspended; } R.drop(k); E.save(); };
  R.manage = function () {
    var list = R.list().slice().reverse();
    var html = '<h3>Removed cards</h3><p class="muted small" style="margin:0 0 12px">' + (list.length ? 'These never come back in reviews. Restore one to put it back on its old schedule.' : 'Nothing removed. In a review, tap ⋯ at the top and choose Delete card for one that doesn\'t make sense.') + '</p>' +
      '<div class="flaglist">' + list.map(function (r) {
        return '<div class="glass card" style="padding:12px 14px;margin-bottom:8px"><div class="muted small ellipsis">' + esc(r.ct) + (r.lt ? ' · ' + esc(r.lt) : '') + ' · ' + esc(r.day) + '</div><div style="margin:4px 0 8px">' + esc(r.prompt || r.k) + '</div><button class="btn small" data-restore="' + esc(r.k) + '">Restore</button></div>';
      }).join('') + '</div>';
    ui.sheet(html, function (el) {
      el.addEventListener('click', function (e) {
        var b = e.target.closest('[data-restore]'); if (!b) return;
        E.haptic('success'); R.restore(b.dataset.restore); var card = b.closest('.card'); card.style.opacity = '.4'; b.outerHTML = '<span class="muted small">Restored</span>'; E.refresh();
      });
    });
  };
  ACTIONS.removed = function () { R.manage(); };

  F.has = function (en) { var k = keyOf(en); return (st().flags || []).some(function (f) { return f.k === k; }); };
  F.count = function (cid) { return (st().flags || []).filter(function (f) { return !cid || f.cid === cid; }).length; };
  F.open = function (en, session) {
    var S = st(), k = keyOf(en), old = (S.flags || []).filter(function (f) { return f.k === k; })[0], s = en.step || {};
    var html = '<h3>' + (old ? 'Flagged' : 'Flag this question') + '</h3><p class="muted small" style="margin:0 0 12px">' + esc(plain(s.prompt || s.text || (en.card && en.card.front) || '')) + '</p>' +
      '<div class="chips flagr">' + REASONS.map(function (r) { return '<button class="chip' + (old && old.reason === r[0] ? ' on' : '') + '" data-r="' + r[0] + '">' + r[1] + '</button>'; }).join('') + '</div>' +
      '<textarea class="field" rows="2" maxlength="300" placeholder="Note (optional): what looked off?" style="margin-top:12px;resize:none">' + esc(old ? old.note || '' : '') + '</textarea>' +
      '<label class="set" style="padding:10px 0"><div class="t"><div>Hold it out of reviews</div><div>Until you remove the flag</div></div><input type="checkbox" class="hold"' + (!old || old.hold ? ' checked' : '') + '></label>' +
      '<div class="btnrow">' + (old ? '<button class="btn" data-a="del">Remove flag</button>' : '<button class="btn" data-a="x">Cancel</button>') + '<button class="btn primary" data-a="ok">' + (old ? 'Save' : 'Flag it') + '</button></div>';
    var reason = old ? old.reason : null;
    ui.sheet(html, function (el) {
      el.addEventListener('click', function (e) {
        var c = e.target.closest('[data-r]');
        if (c) { reason = c.dataset.r; el.querySelectorAll('[data-r]').forEach(function (b) { b.classList.toggle('on', b === c); }); E.haptic('tick'); return; }
        var a = e.target.closest('[data-a]'); if (!a) return;
        if (a.dataset.a === 'x') { ui.closeSheet(); return; }
        S.flags = (S.flags || []).filter(function (f) { return f.k !== k; });
        var it = S.srs[en.srsKey || k];
        if (a.dataset.a === 'del') { letGo(it); ui.closeSheet(); E.save(); setFlagBtn(false); ui.toast('Flag removed'); return; }
        var m = C()[en.cid] || {}, hold = el.querySelector('.hold').checked, li = en.lid ? E.lessonInfo(en.cid, en.lid) : null;
        S.flags.push({ k: k, cid: en.cid, cv: m.version || '', ct: m.title || en.cid, lid: en.lid || '', lt: li ? li.lesson.title : '', sid: s.id || '', type: en.card ? 'card' : s.type, vi: s._vi || 0,
          prompt: plain(s.prompt || s.text || (en.card && en.card.front) || ''), reason: reason || 'other', note: el.querySelector('textarea').value.trim(), hold: hold, day: E.today(),
          where: session ? session.kind : '' });
        if (it) { if (hold && !it.suspended) { it.suspended = true; it.flagHeld = true; } else if (!hold) letGo(it); }
        E.haptic('success'); ui.closeSheet(); E.save(); setFlagBtn(true); ui.toast('Flagged. Share the list from Settings when you\'re ready.');
      });
    });
  };
  function setFlagBtn(on) { var b = document.querySelector('#player [data-flag]'); if (b) b.classList.toggle('on', on); }
  F.report = function (cid) {
    var list = (st().flags || []).filter(function (f) { return !cid || f.cid === cid; }), by = {};
    list.forEach(function (f) { (by[f.cid] = by[f.cid] || []).push(f); });
    var out = ['Engram flagged questions (' + list.length + ')', ''];
    Object.keys(by).forEach(function (c) {
      var fs = by[c]; out.push('Course: ' + fs[0].ct + ' (' + c + (fs[0].cv ? ' v' + fs[0].cv : '') + ')');
      fs.forEach(function (f) {
        var r = REASONS.filter(function (x) { return x[0] === f.reason; })[0];
        out.push('- ' + (f.lid ? 'lesson ' + f.lid + (f.lt ? ' "' + f.lt + '"' : '') + ', ' : '') + (f.sid ? 'step ' + f.sid : f.type) + (f.vi ? ' (variant ' + f.vi + ')' : '') + ' · ' + (r ? r[1] : f.reason));
        if (f.prompt) out.push('  Q: ' + f.prompt);
        if (f.note) out.push('  Note: ' + f.note);
      });
      out.push('');
    });
    return out.join('\n');
  };
  F.manage = function (cid) {
    var list = (st().flags || []).filter(function (f) { return !cid || f.cid === cid; });
    if (!list.length) return ui.toast('No flagged questions. Use the flag at the top of any question.');
    var html = '<h3>Flagged questions · ' + list.length + '</h3><div class="flaglist">' + list.map(function (f) {
      var r = REASONS.filter(function (x) { return x[0] === f.reason; })[0];
      return '<div class="set"><div class="t"><div>' + esc(f.prompt || f.sid) + '</div><div>' + esc(f.ct + (f.lt ? ' · ' + f.lt : '') + ' · ' + (r ? r[1] : '')) + (f.note ? '<br>“' + esc(f.note) + '”' : '') + '</div></div><button class="iconbtn" data-del="' + esc(f.k) + '" aria-label="Remove">' + IC.close + '</button></div>';
    }).join('') + '</div><div class="btnrow"><button class="btn" data-a="clear">Clear all</button><button class="btn primary" data-a="share">Share for fixing</button></div>' +
      '<p class="muted small" style="margin:10px 0 0">Send the list to whoever builds the course (for example, paste it to Claude with the course zip). Remove a flag once the fixed course is imported.</p>';
    ui.sheet(html, function (el) {
      el.addEventListener('click', function (e) {
        var d = e.target.closest('[data-del]'), a = e.target.closest('[data-a]');
        if (d) { unflag(function (f) { return f.k === d.dataset.del; }); d.closest('.set').remove(); E.haptic('tick'); if (!F.count(cid)) ui.closeSheet(); return; }
        if (!a) return;
        if (a.dataset.a === 'share') { share(F.report(cid)); return; }
        if (a.dataset.a === 'clear') ui.confirm('Clear all flags?', 'Questions held out of reviews come back into them.', 'Clear', true).then(function (yes) { if (yes) { unflag(function (f) { return !cid || f.cid === cid; }); ui.closeSheet(); E.refresh(); } });
      });
    });
  };
  /** A flag stops holding a card. One that was also deleted stays out. */
  function letGo(it) { if (it && it.flagHeld) { delete it.flagHeld; if (!it.removed) delete it.suspended; } }
  function unflag(test) {
    var S = st();
    S.flags = (S.flags || []).filter(function (f) {
      if (!test(f)) return true;
      letGo(S.srs[f.k]);
      return false;
    });
    E.save();
  }
  function share(text) {
    var r = E.Bridge.call('shareText', { text: text, title: 'Engram flagged questions' });
    if (r && r.ok) return;
    try { navigator.clipboard.writeText(text).then(function () { ui.toast('Copied to the clipboard'); }, function () { ui.toast('Could not share'); }); } catch (e) { ui.toast('Could not share'); }
  }
  ACTIONS.flags = function () { F.manage(); };

  /* ================= Daily reminder ================= */
  function syncReminder(announce) {
    var s = st().settings, t = String(s.remindAt || '19:00').split(':');
    var r = E.Bridge.call('reminder', { on: !!s.remind, hour: +t[0] || 0, minute: +t[1] || 0 }) || {};
    if (announce && s.remind) {
      if (!E.Bridge.native) return ui.toast('Reminder set for ' + fmtClock(s.remindAt));
      // the permission prompt is asynchronous; look again once it has had time to answer
      setTimeout(function () {
        if (!s.remind) return; // switched off again meanwhile
        var again = E.Bridge.call('reminder', {}) || {};
        ui.toast(again.allowed ? 'Reminder set for ' + fmtClock(s.remindAt) : 'Allow notifications for Engram in Android settings to get the reminder', 4000);
      }, r.allowed ? 0 : 5000);
    }
  }
  E.afterRestore = function () { if (E.Bridge.native) syncReminder(false); }; // the restored reminder setting reaches the phone's alarm at once
  function fmtClock(v) { var t = String(v || '19:00').split(':'), hh = +t[0]; return (hh % 12 || 12) + ':' + t[1] + (hh < 12 ? ' am' : ' pm'); }
  ACTIONS.remind = function () { var s = st().settings; s.remind = !s.remind; var b = document.querySelector('#view [data-act=remind]'); if (b) b.classList.toggle('on'); E.haptic('tick'); E.save(); syncReminder(true); setTimeout(E.refresh, E.motionOff() ? 0 : 200); };
  var bindSettings = BIND.settings;
  BIND.settings = function (v) {
    bindSettings.apply(this, arguments);
    var inp = v.querySelector('[data-remat]');
    if (inp) inp.addEventListener('change', function () { if (!/^\d\d:\d\d$/.test(inp.value)) return; st().settings.remindAt = inp.value; E.save(); syncReminder(true); });
  };
  // keep the phone's alarm in step with the saved setting (after a restore, or a reinstall)
  var syncedOnce = false;
  var todayView = VIEWS.today;
  VIEWS.today = function () {
    if (!syncedOnce && E.Bridge.native) {
      syncedOnce = true;
      var s = st().settings, r = E.Bridge.call('reminder', {}) || {};
      if (!!r.on !== !!s.remind || (s.remind && (r.hour * 60 + r.minute) !== (function (t) { return +t[0] * 60 + +t[1]; })(String(s.remindAt).split(':')))) syncReminder(false);
    }
    return todayView.apply(this, arguments);
  };
})();
