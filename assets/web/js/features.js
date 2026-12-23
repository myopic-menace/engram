/* Engram 2.0 features: review-item intake, daily plan, rest days, weak spots, notebook, memory settings. */
(function () {
  'use strict';
  var E = window.Engram, L = window.EngramLogic, MD = window.EngramMD, IC = window.ICON, G = window.EngramGraph;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var esc = MD.esc, h = E.h, ui = E.ui, VIEWS = E.VIEWS, BIND = E.BIND, ACTIONS = E.ACTIONS;
  function st() { return E.state(); }
  function C() { return E.courses(); }
  function ic(name, px) { return IC[name].replace('<svg', '<svg style="width:' + px + 'px;height:' + px + 'px;flex:none"'); }

  /* ================= Bringing items into review ================= */
  // "New review items per day" spreads a binge of lessons over the following days instead of creating a pile-up.
  function introDay(from) {
    var s = st(), cap = s.settings.newPerDay || 0, d = from, guard = 0;
    if (!cap) return d;
    while ((s.intro[d] || 0) >= cap && guard++ < 365) d = L.addDays(d, 1);
    return d;
  }
  function claim(day) {
    var s = st(), today = E.today();
    Object.keys(s.intro).forEach(function (k) { if (k < today) delete s.intro[k]; });
    s.intro[day] = (s.intro[day] || 0) + 1;
  }
  /** Record one rating for the personal scheduler (first rating of the day per item). Returns its index. */
  E.logReview = function (key, grade) {
    var s = st();
    if (!s.revlog) s.revlog = [];
    s.revlog.push([key, E.today(), grade]);
    if (s.revlog.length > 60000) s.revlog.splice(0, s.revlog.length - 60000);
    return s.revlog.length - 1;
  };
  function introduceKey(k, delay) {
    var s = st();
    if (s.srs[k]) return;
    var day = introDay(L.addDays(E.today(), delay || 1)); claim(day);
    s.srs[k] = L.newItem(day);
  }
  function introduceCard(cid, c) {
    var s = st(), k = cid + '|card|' + c.id;
    if (s.srs[k]) return;
    var day = introDay(L.addDays(E.today(), 1)); claim(day);
    s.srs[k] = L.newItem(day);
  }
  /** Flagged with "Hold it out of reviews" before it had a place in the reviews: held from the start. */
  function holdFlagged(k) {
    var s = st(), it = s.srs[k];
    if (it && !it.suspended && (s.flags || []).some(function (f) { return f.hold && f.k === k; })) { it.suspended = true; it.flagHeld = true; }
  }
  /** first: { stepKey: grade } — how each question went on the first try in the lesson (1 missed, 2 needed a hint, 3 right). */
  E.addLessonToSrs = function (cid, lesson, first) {
    var s = st(), today = E.today(), m = C()[cid];
    first = first || {};
    (lesson.steps || []).forEach(function (step) {
      var reviewable = !step.predict && (E.Player.isGraded(step) ? step.review !== false : (step.type === 'page' && step.graded && step.review === true));
      if (!reviewable || (step.pool && !first[step._key])) return; // extra questions that weren't needed stay out
      var k = cid + '|' + lesson.id + '|' + step._key;
      if (s.srs[k]) return;
      var day = introDay(today); claim(day);
      if (day !== today) { s.srs[k] = L.newItem(day); holdFlagged(k); return; } // over today's cap: starts on a later day
      var g = first[step._key] || 3, it = L.review(L.newItem(today), g, today, s.settings.retention);
      s.srs[k] = g === 1 ? L.graduate(it, today) : it; // missed in the lesson: back tomorrow
      holdFlagged(k);
      if (first[step._key]) E.logReview(k, g); // the lesson's first try is the item's first rating
    });
    (m.cards || []).forEach(function (c) { if (!c.lesson || c.lesson === lesson.id) introduceCard(cid, c); });
    E.Vocab.introduce(cid, lesson, introduceKey); // words: recognise and listen from tomorrow, produce the day after
  };
  /** After a course update: unlock cards for lessons already finished, and drop a saved place that no longer matches. */
  E.syncCards = function (cid) {
    var s = st(), m = C()[cid], p = s.progress[cid] || {};
    if (!m) return;
    if (s.resume && s.resume.cid === cid && s.resume.ver !== (m.version || '')) s.resume = null;
    var anyDone = Object.keys(p).some(function (l) { return p[l].done; });
    (m.cards || []).forEach(function (c) { if (c.lesson ? (p[c.lesson] && p[c.lesson].done) : anyDone) introduceCard(cid, c); });
  };

  /* ================= Weak spots ================= */
  function weakKeys() {
    var s = st(), used = E.inUse();
    return Object.keys(s.miss).filter(function (k) { return s.miss[k] > 0 && !(s.srs[k] && s.srs[k].suspended) && used(k); }).sort(function (a, b) { return s.miss[b] - s.miss[a]; });
  }
  E.weakKeys = weakKeys;
  function weakLessons() {
    var s = st(), by = {};
    weakKeys().forEach(function (k) { var p = k.split('|'); if (p[1] === 'card') return; var id = p[0] + '|' + p[1]; by[id] = (by[id] || 0) + s.miss[k]; });
    return Object.keys(by).filter(function (id) { return by[id] >= 2 && E.lessonInfo(id.split('|')[0], id.split('|')[1]); })
      .sort(function (a, b) { return by[b] - by[a]; }).slice(0, 3).map(function (id) { return { cid: id.split('|')[0], lid: id.split('|')[1], n: by[id] }; });
  }
  ACTIONS.weak = function () { E.Player.startPractice(weakKeys().slice(0, 10)); };

  /* ================= Rest days (streak pause) ================= */
  function fmtDay(k) { return new Date(+k.slice(0, 4), +k.slice(5, 7) - 1, +k.slice(8, 10)).toLocaleDateString(undefined, { weekday: 'short', month: 'short', day: 'numeric' }); }
  function upcomingRest() { var t = E.today(); return Object.keys(st().pauses).filter(function (k) { return k >= t; }).sort(); }
  function setRest(keys) { keys.forEach(function (k) { st().pauses[k] = 1; }); E.save(); E.refresh(); E.haptic('success'); ui.toast(keys.length === 1 ? 'Rest day set' : keys.length + ' rest days set'); }
  ACTIONS.pause = function () {
    var t = E.today(), dow = new Date(+t.slice(0, 4), +t.slice(5, 7) - 1, +t.slice(8, 10)).getDay();
    var sat = L.addDays(t, (6 - dow + 7) % 7), weekend = dow === 0 ? [t] : [sat, L.addDays(sat, 1)];
    var items = [
      { label: 'Today', icon: 'moon', go: function () { setRest([t]); } },
      { label: 'Today and tomorrow', icon: 'moon', go: function () { setRest([t, L.addDays(t, 1)]); } },
      { label: 'The next 3 days', icon: 'moon', go: function () { setRest([t, L.addDays(t, 1), L.addDays(t, 2)]); } },
      { label: (dow === 6 || dow === 0 ? 'This weekend' : 'The coming weekend') + ' (' + weekend.map(fmtDay).join(', ') + ')', icon: 'moon', go: function () { setRest(weekend); } }
    ];
    if (upcomingRest().length) items.push({ label: 'Clear rest days', icon: 'close', danger: true, go: function () { upcomingRest().forEach(function (k) { delete st().pauses[k]; }); E.save(); E.refresh(); ui.toast('Rest days cleared'); } });
    ui.menu('Pause the streak', items);
  };

  /* ================= Today: the daily plan ================= */
  function target() { // what to learn next: a lesson left half-way, else the next lesson of the most recent course
    var s = st(), cs = C(), r = s.resume;
    if (r && E.isLive(r.cid) && E.lessonInfo(r.cid, r.lid)) { var i = E.lessonInfo(r.cid, r.lid); return { cid: r.cid, unit: i.unit, lesson: i.lesson, resume: true }; }
    var ids = Object.keys(cs).filter(E.isLive), cid = s.lastCourse && E.isLive(s.lastCourse) && E.nextLesson(s.lastCourse) ? s.lastCourse : null;
    if (!cid) cid = ids.filter(function (i2) { return E.nextLesson(i2); }).sort(function (a, b) { return (s.meta[b].last || 0) - (s.meta[a].last || 0); })[0] || null;
    if (!cid) return null;
    var nx = E.nextLesson(cid); return { cid: cid, unit: nx.unit, lesson: nx.lesson };
  }
  E.target = target;

  /* ================= Dice: pick a lesson for me ================= */
  // every live course with a lesson left; each roll takes that course's next lesson (its own order is kept)
  function diceOptions() {
    return Object.keys(C()).filter(E.isLive).map(function (cid) { var nx = E.nextLesson(cid); return nx ? { cid: cid, unit: nx.unit, lesson: nx.lesson } : null; }).filter(Boolean);
  }
  E.diceOptions = diceOptions;
  var lastRoll = null;
  function rollOnce() {
    var all = diceOptions(); if (!all.length) return null;
    var pool = all.length > 1 ? all.filter(function (o) { return o.cid !== lastRoll; }) : all; // never the same course twice in a row
    var pick = pool[Math.floor(Math.random() * pool.length)]; lastRoll = pick.cid; return { pick: pick, n: all.length };
  }
  ACTIONS.dice = function () {
    var r = rollOnce(); if (!r) { E.ui.toast('Every course is complete'); return; }
    E.haptic('tick');
    E.ui.sheet('<div class="diceroll"><div class="die">' + ic('dice', 46) + '</div><div class="dicepick"></div></div>', function (el) {
      var box = el.querySelector('.dicepick'), die = el.querySelector('.die');
      function show(res) {
        var o = res.pick, m = C()[o.cid];
        box.innerHTML = '<div class="kicker" style="margin:0 0 6px">Rolled ' + (res.n > 1 ? 'from ' + res.n + ' courses' : '· your only course with lessons left') + '</div>' +
          '<div class="glass card" ' + h.accentStyle(m) + '><div class="continue"><div class="cicon">' + h.courseIcon(m) + '</div><div class="grow"><div class="muted small ellipsis">' + esc(m.title) + ' · ' + esc(o.unit.title) + '</div><div style="font-weight:700;font-size:18px">' + esc(o.lesson.title) + '</div>' +
          (o.lesson.minutes ? '<div class="muted small">' + o.lesson.minutes + ' min</div>' : '') + '</div></div></div>' +
          '<div class="btnrow">' + (res.n > 1 ? '<button class="btn" data-a="again">' + ic('dice', 18) + 'Roll again</button>' : '') + '<button class="btn primary" data-a="go" data-cid="' + esc(o.cid) + '" data-lid="' + esc(o.lesson.id) + '">' + ic('play', 16) + 'Start lesson</button></div>';
        box.classList.remove('in'); void box.offsetWidth; box.classList.add('in');
      }
      function spin(res) {
        die.classList.remove('spin'); void die.offsetWidth; die.classList.add('spin');
        setTimeout(function () { E.haptic('success'); show(res); }, E.motionOff && E.motionOff() ? 0 : 520);
      }
      spin(r);
      el.addEventListener('click', function (e) {
        var b = e.target.closest('[data-a]'); if (!b) return;
        E.haptic('tap');
        if (b.dataset.a === 'again') { var r2 = rollOnce(); if (r2) spin(r2); return; }
        if (b.dataset.a === 'go') { var cid = b.dataset.cid, lid = b.dataset.lid; E.ui.closeSheet(); if (E.Fun) E.Fun.diceLesson = cid + '|' + lid; setTimeout(function () { E.Player.startLesson(cid, lid); }, 120); }
      });
    });
  };
  function planRow(done, n, title, sub, attr) {
    return '<button class="planrow' + (done ? ' done' : '') + '" ' + attr + '><span class="pnum">' + (done ? ic('check', 16) : n) + '</span><span class="grow"><b>' + title + '</b><small>' + sub + '</small></span>' + (done ? '' : ic('play', 14)) + '</button>';
  }
  VIEWS.today = function () {
    var s = st(), today = E.today(), d = s.days[today] || {}, sc = L.score(d, s.settings), streak = L.streak(s.days, today, s.pauses), act = L.active(d), rest = !!s.pauses[today];
    var html = '<div class="hdr"><div class="grow"><h1>' + h.greeting() + '</h1><div class="sub">' + new Date().toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric' }) + '</div></div>' + (diceOptions().length ? '<button class="iconbtn dicebtn" data-act="dice" aria-label="Pick a lesson for me">' + IC.dice + '</button>' : '') + '<button class="iconbtn" data-go="settings" aria-label="Settings">' + IC.gear + '</button></div>';
    // Duskfall 2.0: Today is the one screen with art. The streak is the glass number; the score sits in a frosted card.
    var note = rest ? 'Rest day' : act || !streak ? '' : 'Keep it alive', size = streak < 100 ? 168 : streak < 1000 ? 132 : 104;
    html = '<div class="art" aria-hidden="true"></div>' + html.replace('class="hdr"', 'class="hdr on-art"') +
      '<button class="lead on-art" data-act="pause"><span class="sk-gnum" data-sk-num="' + streak + '" style="--sk-gn:' + size + 'px"></span><span class="lead-t"><span class="fl' + (act ? '' : ' cold') + '">' + IC.flameLine + '</span><span class="kicker mint">Day streak</span>' + (note ? '<span class="lead-n">' + note + '</span>' : '') + '</span></button>' +
      '<div class="glass card tap scorecard" data-go="stats"><div class="ring">' + ui.ring(sc.total / 100, 62, 6) + '<div class="val">' + sc.total + '</div></div><div class="grow"><div class="kicker inline">Productivity score</div><div class="score-t">' + L.tier(sc.total) + '</div></div></div>';
    if (!Object.keys(C()).length) {
      return html + '<div class="glass card empty">' + IC.book + '<div style="font-weight:650;color:var(--text);margin-bottom:6px">No courses yet</div><div class="small">Import a course .zip to start learning.</div><button class="btn primary" style="margin-top:16px" data-act="import">' + IC.plus + 'Import course</button></div>';
    }
    var due = E.dueCount(), t = target(), goal = s.settings.dailyLessons, lessons = d.lessons || 0, weak = weakKeys().length, n = 0, rows = '', cta = '';
    // reviews first: recalling yesterday's material before adding new material is the efficient order
    rows += planRow(!due, ++n, 'Reviews', due ? due + ' due · most at risk first' : (d.reviews ? d.reviews + ' done today' : 'Nothing due'), due ? 'data-review=""' : 'data-go="review"');
    if (t) {
      var m = C()[t.cid];
      rows += planRow(lessons >= goal, ++n, (t.resume ? 'Resume: ' : 'Learn: ') + esc(t.lesson.title), esc(m.title) + ' · ' + lessons + ' of ' + goal + ' lesson' + (goal > 1 ? 's' : '') + ' today', 'data-play="' + esc(t.cid) + '|' + esc(t.lesson.id) + '"');
    } else rows += planRow(true, ++n, 'Lessons', 'Every course is complete. Import another to keep going.', 'data-go="library"');
    if (weak) rows += planRow(false, ++n, 'Weak spots', weak + ' item' + (weak > 1 ? 's' : '') + ' you keep missing · optional', 'data-act="weak"');
    if (due) cta = '<button class="btn primary block" data-review="">' + ic('review', 20) + 'Start reviews</button>';
    else if (t && lessons < goal) cta = '<button class="btn primary block" data-play="' + esc(t.cid) + '|' + esc(t.lesson.id) + '">' + ic('play', 18) + (t.resume ? 'Resume lesson' : 'Start lesson') + '</button>';
    else if (t) cta = '<button class="btn block" data-play="' + esc(t.cid) + '|' + esc(t.lesson.id) + '">' + ic('play', 18) + 'Goal met · keep going</button>';
    html += '<div class="kicker">Today\'s plan</div><div class="glass card plan"' + (t ? h.accentStyle(C()[t.cid]) : '') + '>' + rows + (cta ? '<div style="margin-top:14px">' + cta + '</div>' : '') + '</div>';
    html += '<div class="kicker">This week</div><div class="glass card">' + h.weekBars() + '</div>';
    return html;
  };

  /* ================= Review ================= */
  VIEWS.review = function () {
    var s = st(), cs = C(), today = E.today(), due = E.dueCount();
    var html = '<div class="hdr"><div class="grow"><h1>Review</h1><div class="sub">Spaced repetition · target ' + Math.round((s.settings.retention || 0.9) * 100) + '% recall</div></div></div>';
    html += '<div class="glass card center" style="padding:26px 18px"><div class="ring" style="margin:0 auto">' + ui.ring(due ? 1 : 0, 104, 10) + '<div class="val">' + due + '</div></div><div style="font-weight:700;font-size:18px;margin-top:12px">' + (due ? 'Ready to review' : 'All caught up') + '</div><div class="muted small" style="margin:4px 0 16px">' +
      (due > s.settings.reviewBatch ? 'No rush: ' + s.settings.reviewBatch + ' per session, the most at-risk first. Missing a day costs little.' : due ? 'Each item comes back just before you would forget it' : 'New reviews appear as you finish lessons') + '</div>' +
      '<button class="btn primary block" data-review=""' + (due ? '' : ' disabled') + '>' + IC.review + 'Start review</button></div>';
    var counts = {}, total = 0, fc = [0, 0, 0, 0, 0, 0, 0], rv = 0, ok = 0, used = E.inUse();
    Object.keys(s.srs).forEach(function (k) {
      var cid = k.split('|')[0], it = s.srs[k]; if (it.suspended || !used(k)) return; total++;
      var off = it.due <= today ? 0 : L.daysBetween(today, it.due);
      if (off === 0) counts[cid] = (counts[cid] || 0) + 1;
      if (off < 7) fc[off]++;
    });
    for (var i = 0; i < 30; i++) { var dd = s.days[L.addDays(today, -i)]; if (dd) { rv += dd.rv || 0; ok += dd.rvOk || 0; } }
    html += '<div class="statgrid"><div class="glass"><b>' + fc[1] + '</b><span>tomorrow</span></div><div class="glass"><b>' + total + '</b><span>in memory</span></div><div class="glass"><b>' + (rv ? Math.round(ok / rv * 100) + '%' : '—') + '</b><span>recalled (30 d)</span></div></div>';
    var max = Math.max.apply(null, fc.concat([1])), names = ['S', 'M', 'T', 'W', 'T', 'F', 'S'];
    html += '<div class="kicker">Coming up</div><div class="glass card"><div class="week">' + fc.map(function (n, j) {
      var k = L.addDays(today, j), dow = new Date(+k.slice(0, 4), +k.slice(5, 7) - 1, +k.slice(8, 10)).getDay();
      return '<div class="col"><div class="n">' + (n || '') + '</div><div class="b alt' + (n ? '' : ' zero') + (j === 0 ? ' today' : '') + '" style="height:' + Math.max(4, n / max * 100) + '%"></div><div class="d">' + (j === 0 ? 'now' : names[dow]) + '</div></div>';
    }).join('') + '</div></div>';
    var weak = weakKeys(), wl = weakLessons();
    html += '<div class="kicker">Weak spots</div><div class="glass card"><div class="row"><div class="cicon" style="--cacc:var(--lav)">' + ic('target', 26) + '</div><div class="grow"><div style="font-weight:700;font-size:17px">' + (weak.length ? weak.length + ' item' + (weak.length > 1 ? 's' : '') + ' you keep missing' : 'No weak spots') + '</div><div class="muted small">' + (weak.length ? 'Extra practice. It doesn\'t change the review schedule.' : 'Anything you miss shows up here for extra practice.') + '</div></div></div>' +
      (weak.length ? '<button class="btn block" style="margin-top:14px" data-act="weak">' + ic('play', 16) + 'Practice ' + Math.min(10, weak.length) + '</button>' : '') +
      wl.map(function (w) { var info = E.lessonInfo(w.cid, w.lid); return '<button class="planrow" style="margin-top:10px" data-play="' + esc(w.cid) + '|' + esc(w.lid) + '"><span class="pnum">' + w.n + '</span><span class="grow"><b>Redo: ' + esc(info.lesson.title) + '</b><small>' + esc(cs[w.cid].title) + ' · most misses come from here</small></span>' + ic('play', 14) + '</button>'; }).join('') + '</div>';
    var cids = Object.keys(counts);
    if (cids.length > 1) {
      html += '<div class="kicker">By course</div><div class="glass card rowlist">'; // 2.15: rows in one card
      cids.forEach(function (cid) {
        var m = cs[cid];
        html += '<div class="course tap"' + h.accentStyle(m) + ' data-review="' + esc(cid) + '"><div class="cicon">' + h.courseIcon(m) + '</div><div class="grow"><div style="font-weight:700" class="ellipsis">' + esc(m.title) + '</div><div class="meta">' + counts[cid] + ' due</div></div>' + ic('play', 20) + '</div>';
      });
      html += '</div>';
    }
    return html;
  };

  /* ================= Settings ================= */
  VIEWS.settings = function () {
    var s = st().settings;
    function seg(key, vals, fmt) { return '<div class="seg">' + vals.map(function (v) { return '<button data-set="' + key + '" data-v="' + v + '" aria-pressed="' + (s[key] === v) + '" class="' + (s[key] === v ? 'on' : '') + '">' + (fmt ? fmt(v) : v) + '</button>'; }).join('') + '</div>'; }
    function tog(key) { return '<button class="toggle' + (s[key] ? ' on' : '') + '" role="switch" aria-checked="' + !!s[key] + '" data-tog="' + key + '" aria-label="' + ({ reduceMotion: 'Reduce motion', haptics: 'Haptics', sounds: 'Sounds' }[key] || key) + '"></button>'; }
    function act(name, icon, title, sub) { return '<button class="set" style="width:100%;text-align:left" data-act="' + name + '">' + ic(icon, 22).replace('flex:none', 'flex:none;color:var(--text2)') + '<div class="t"><div>' + title + '</div><div>' + sub + '</div></div></button>'; }
    var diag = E.Bridge.call('diag') || {}, rest = upcomingRest();
    var html = '<div class="hdr"><button class="iconbtn" data-back>' + IC.back + '</button><h1>Settings</h1></div>';
    // Duskfall 2.13: one palette, so the accent picker is gone (the saved accent stays in settings, unused).
    html += '<div class="kicker">Look</div><div class="glass card">' +
      '<div class="set"><div class="t"><div>Open to</div></div>' + seg('openTo', [0, 1, 2], function (v) { return ['Today', 'Lessons', 'Flashcards'][v]; }) + '</div>' +
      '<div class="set"><div class="t"><div>Lesson text size</div></div>' + seg('textScale', [0.9, 1, 1.15, 1.3], function (v) { return { 0.9: 'S', 1: 'M', 1.15: 'L', 1.3: 'XL' }[v]; }) + '</div><div class="set"><div class="t"><div>Reduce motion</div></div>' + tog('reduceMotion') + '</div><div class="set"><div class="t"><div>Haptics</div></div>' + tog('haptics') + '</div>' + (E.atDesk() ? '<button class="set" style="width:100%;text-align:left" data-act="keys"><div class="t"><div>Keyboard</div><div>Keys for studying without the mouse</div></div></button>' : '') + '</div>';
    html += '<div class="kicker">Goals & score</div><div class="glass card">' +
      '<div class="set"><div class="t"><div>Daily lessons</div><div>Counts toward Learn</div></div>' + seg('dailyLessons', [1, 2, 3, 5]) + '</div>' +
      '<div class="set"><div class="t"><div>Focus minutes</div><div>Counts toward Focus</div></div>' + seg('focusMinutes', [10, 15, 20, 30]) + '</div>' +
      '<div class="set"><div class="t"><div>New day starts</div><div>For late nights</div></div>' + seg('dayStart', [0, 2, 4], function (v) { return v ? v + ' am' : '12 am'; }) + '</div></div>';
    html += '<div class="kicker">Memory</div><div class="glass card">' +
      '<div class="set"><div class="t"><div>Target recall %</div><div>Higher = more reviews</div></div>' + seg('retention', [0.8, 0.85, 0.9, 0.95], function (v) { return Math.round(v * 100); }) + '</div>' +
      '<div class="set"><div class="t"><div>New items a day</div><div>Spreads out a binge</div></div>' + seg('newPerDay', [10, 20, 40, 0], function (v) { return v || '∞'; }) + '</div>' +
      '<div class="set"><div class="t"><div>Reviews per session</div></div>' + seg('reviewBatch', [10, 20, 30, 50]) + '</div>' + personalRow() + '</div>';
    html += '<div class="kicker">Course fixes</div><div class="glass card" style="padding:4px 18px">' + act('voices', 'play', 'Voices for language courses', 'Check which languages can be read aloud, and add a voice') + act('flags', 'flag', 'Flagged questions' + (E.Flags && E.Flags.count() ? ' · ' + E.Flags.count() : ''), 'Questions you marked as wrong or confusing; share them for fixing') + act('removed', 'trash', 'Removed cards' + (E.Removed && E.Removed.list().length ? ' · ' + E.Removed.list().length : ''), 'Cards you took out of reviews; restore any of them') + '</div>';
    html += '<div class="kicker">Reminder & pacing</div><div class="glass card">' +
      '<div class="set"><div class="t"><div>Daily reminder</div><div>' + (s.remind ? 'Only if you haven\'t studied yet · skips rest days' : 'One gentle nudge a day, never more') + '</div></div>' +
      (s.remind ? '<input type="time" class="tinput" data-remat value="' + esc(s.remindAt || '19:00') + '">' : '') + '<button class="toggle' + (s.remind ? ' on' : '') + '" role="switch" aria-checked="' + !!s.remind + '" data-act="remind" aria-label="Daily reminder"></button></div>' +
      '<div class="set"><div class="t"><div>Checkpoints</div><div>A pause point every few screens</div></div>' + seg('checkpointEvery', [0, 3, 4, 5], function (v) { return v || 'Off'; }) + '</div></div>';
    html += '<div class="kicker">Streak</div><div class="glass card" style="padding:6px 18px">' + act('pause', 'moon', 'Rest days', rest.length ? 'Paused: ' + rest.map(fmtDay).join(', ') : 'Pause the streak for drill weekends or days off') + '</div>';
    html += '<div class="kicker">Data</div><div class="glass card" style="padding:6px 18px">' +
      act('export', 'download', 'Export backup', 'Progress, folders and courses in one file') + act('restore', 'upload', 'Restore backup', 'Replaces everything on this device') +
      '<div class="set"><div class="t"><div>Automatic backup</div><div>' + (s.autoBackup === false ? 'Off' : st().autoErr ? 'The last one didn\'t save: ' + esc(st().autoErr) : 'Once a day, to Download/Engram' + (st().autoAt ? ' · last ' + fmtDay(st().autoAt) : '')) + '</div></div><button class="toggle' + (s.autoBackup === false ? '' : ' on') + '" role="switch" aria-checked="' + (s.autoBackup !== false) + '" data-act="autobackup" aria-label="Automatic backup"></button></div>' +
      act('bin', 'trash', 'Recently removed', 'Courses and decks, kept for 30 days') + act('sample', 'book', 'Reinstall built-in courses', 'Every course and flashcard deck that comes with Engram') + '</div>';
    html += '<div class="kicker">About</div><div class="glass card"><div class="set"><div class="t"><div>Engram</div><div>Version ' + esc(diag.version || E.version) + ' · course format 1 · offline</div></div></div>' +
      '<button class="set" style="width:100%;text-align:left" data-act="diag"><div class="t"><div>Diagnostics</div><div>' + (diag.crash ? '<span style="color:var(--rose)">A crash was recorded — tap to view</span>' : 'Crash and error log') + '</div></div></button></div>';
    return html;
  };

  /* ================= Personal scheduler ================= */
  function personalRow() {
    var s = st(), n = L.personal.buildSeqs(s.revlog || []).n, need = L.personal.MIN_FIT_REVIEWS, p = s.settings.personal;
    var sub = p ? 'Fitted to your memory on ' + fmtDay(p.day) + ' · predictions ' + p.gain + '% better' : n >= need ? 'Ready: ' + n + ' reviews to learn from' : 'Learns from your reviews · ' + n + ' of ' + need + ' so far';
    return '<div class="set"><div class="t"><div>Personal scheduler</div><div>' + sub + '</div></div>' +
      (p ? '<button class="btn small ghost" data-act="unpersonal">Defaults</button>' : '') + '<button class="btn small' + (n >= need ? ' primary' : '') + '" data-act="personal"' + (n >= need ? '' : ' disabled') + '>' + (p ? 'Refit' : 'Fit') + '</button></div>';
  }
  ACTIONS.personal = function () {
    var s = st(), f = L.personal.makeFitter(s.revlog || [], null, {});
    if (!f.ok) return ui.toast('Needs ' + f.need + ' reviews; you have ' + f.n);
    var sh = ui.sheet('<h3>Fitting to your memory</h3><p class="muted">Learning from ' + f.n + ' reviews. This takes a few seconds.</p><div class="bar" style="margin:16px 0"><i style="width:0"></i></div><div class="pres"></div>');
    var bar = $('.bar > i', sh), res = $('.pres', sh);
    (function run() {
      var t0 = Date.now();
      while (Date.now() - t0 < 40) if (f.step()) break;
      bar.style.width = Math.round(f.progress() * 100) + '%';
      if (f.progress() < 1) return setTimeout(run, 0);
      var r = f.result(), gain = Math.round((1 - r.after.loss / r.before.loss) * 100);
      if (!r.improved) {
        res.innerHTML = '<p>The default model already predicts your memory well (difference under 1%). Keeping the defaults.</p><div class="btnrow"><button class="btn primary" data-x>OK</button></div>';
      } else {
        s.settings.fsrsW = r.w; s.settings.personal = { day: E.today(), gain: gain, n: r.n };
        L.setParams(r.w); E.save(true);
        res.innerHTML = '<p><b>Done.</b> Recall predictions are ' + gain + '% more accurate for you (error ' + r.before.rmse.toFixed(3) + ' → ' + r.after.rmse.toFixed(3) + '). Future reviews use your personal model.</p><div class="btnrow"><button class="btn primary" data-x>Great</button></div>';
        E.haptic('success');
      }
      $('[data-x]', res).onclick = function () { ui.closeSheet(); E.refresh(); };
    })();
  };
  ACTIONS.unpersonal = function () {
    var s = st(); delete s.settings.fsrsW; delete s.settings.personal; L.setParams(null); E.save(true); E.refresh(); ui.toast('Back to the default model');
  };

  /* ================= Course notebook ================= */
  // Everything a course has taught, to reread and search: explanations, live graphs, model answers and key facts.
  var nbQuery = '', nbFor = null; // what was searched for, and in which course
  VIEWS.notebook = function (cid) {
    var m = C()[cid];
    if (!m) return '<div class="hdr"><button class="iconbtn" data-back>' + IC.back + '</button><h1>Not found</h1></div>';
    if (nbFor !== cid) { nbFor = cid; nbQuery = ''; }
    return '<div' + h.accentStyle(m) + '><div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><div class="grow"><h1 style="font-size:24px">Notebook</h1><div class="sub ellipsis">' + esc(m.title) + '</div></div></div>' +
      '<div class="search glass">' + ic('search', 20) + '<input type="search" placeholder="Search this course" value="' + esc(nbQuery) + '" autocomplete="off" autocapitalize="off"></div><div id="nb"><div class="muted center" style="padding:30px">Loading…</div></div></div>';
  };
  BIND.notebook = function (v, cid) {
    h.bindCommon(v);
    var m = C()[cid]; if (!m) return;
    var all = h.allLessons(m), p = st().progress[cid] || {}, host = $('#nb', v), input = $('.search input', v);
    Promise.all(all.map(function (x) { return E.loadLesson(cid, x.lesson.id).catch(function () { return null; }); })).then(function (lessons) {
      if (!host.isConnected) return;
      var base = E.base(cid);
      var items = all.map(function (x, i) {
        var les = lessons[i] || { steps: [] }, parts = [];
        (les.steps || []).forEach(function (s) {
          if (s.type === 'text') parts.push({ t: 'md', md: s.md });
          else if (s.type === 'scene') parts.push({ t: 'md', md: (s.title ? '### ' + s.title + '\n\n' : '') + s.frames.map(function (f) { return f.md + (f.more ? '\n\n' + f.more : ''); }).join('\n\n') });
          else if (s.type === 'graph') parts.push({ t: 'graph', spec: s, md: s.md || '' });
          else if (s.type === 'explain') parts.push({ t: 'qa', q: s.prompt, a: s.model });
          else if (s.type === 'words') parts.push({ t: 'words', step: s, md: (s.ids || []).map(function (id) { var v = E.Vocab.get(cid, id); return v ? v.word + ' ' + (v.reading || '') + ' ' + v.meaning + ' ' + (v.example || '') : ''; }).join(' ') });
        });
        var cards = (m.cards || []).filter(function (c) { return c.lesson === x.lesson.id; });
        var text = [x.lesson.title, x.unit.title].concat(parts.map(function (q) { return (q.md || '') + ' ' + (q.q || '') + ' ' + (q.a || ''); }), cards.map(function (c) { return c.front + ' ' + c.back; })).join(' ').toLowerCase();
        return { unit: x.unit, lesson: x.lesson, parts: parts, cards: cards, text: text, done: !!(p[x.lesson.id] && p[x.lesson.id].done) };
      });
      function body(it) {
        var out = '';
        it.parts.forEach(function (q, j) {
          if (q.t === 'md') out += '<div class="md">' + MD.render(q.md, base) + '</div>';
          else if (q.t === 'graph') out += '<div class="nbgraph" data-g="' + j + '"></div>';
          else if (q.t === 'words') out += '<div class="nbwords" data-w="' + j + '"></div>';
          else out += '<div class="callout callout-question"><div class="callout-title">' + MD.inline(q.q, base) + '</div><div class="md">' + MD.render(q.a, base) + '</div></div>';
        });
        if (it.cards.length) out += '<div class="kicker" style="margin-left:0">Key facts</div>' + it.cards.map(function (c) { return '<div class="fact"><div class="md q">' + MD.render(c.front, base) + '</div><div class="md a">' + MD.render(c.back, base) + '</div></div>'; }).join('');
        return out || '<div class="muted small">This lesson is all practice — nothing to reread.</div>';
      }
      function draw() {
        var q = nbQuery.trim().toLowerCase(), html = '', lastUnit = null, shown = 0;
        items.forEach(function (it, i) {
          if (q && it.text.indexOf(q) < 0) return;
          shown++;
          if (it.unit !== lastUnit) { html += '<div class="kicker">' + esc(it.unit.title) + '</div>'; lastUnit = it.unit; }
          html += '<details class="glass nb" data-i="' + i + '"><summary><span class="grow"><b>' + esc(it.lesson.title) + '</b><small>' + (it.done ? 'Finished' : 'Not finished yet') + (it.cards.length ? ' · ' + it.cards.length + ' key fact' + (it.cards.length > 1 ? 's' : '') : '') + '</small></span>' + ic('chev', 18) + '</summary><div class="nbbody"></div></details>';
        });
        var vp = E.Vocab.progress(cid).filter(function (x) { return !q || (x.v.word + ' ' + (x.v.reading || '') + ' ' + x.v.meaning).toLowerCase().indexOf(q) >= 0; });
        if (vp.length) { shown++; html += '<div class="kicker">Vocabulary · ' + vp.filter(function (x) { return x.known != null; }).length + ' of ' + E.Vocab.list(cid).length + ' learned</div><div class="glass card vocablist">' + vp.map(function (x) {
          var v = x.v, pct = x.known == null ? null : Math.round(x.known * 100);
          return '<div class="vrow' + (x.known == null ? ' locked' : '') + '"><div class="grow"><span class="vw sm">' + esc(v.word) + '</span>' + (v.reading ? '<span class="vr">' + esc(v.reading) + '</span>' : '') + '<div class="vm">' + esc(v.meaning) + '</div></div>' + E.Audio.html(E.Vocab.audioOf(cid, v), cid, { slow: false }) + '<span class="vstr" title="recall chance today">' + (pct == null ? 'new' : pct + '%') + '</span></div>';
        }).join('') + '</div>'; }
        host.innerHTML = shown ? html : '<div class="glass card empty">' + IC.search + '<div>Nothing in this course matches “' + esc(nbQuery) + '”.</div></div>';
        if (q && shown <= 3) host.querySelectorAll('details').forEach(function (d) { d.open = true; });
      }
      host.addEventListener('toggle', function (e) {
        var d = e.target; if (!d.open || d._filled) return;
        d._filled = true;
        var it = items[+d.dataset.i], b = $('.nbbody', d);
        b.innerHTML = body(it);
        b.querySelectorAll('.nbwords').forEach(function (w) { E.Vocab.renderWords(Object.assign({}, it.parts[+w.dataset.w].step, { autoplay: false }), w, { cid: cid, base: base }); });
        E.Vocab.gloss(b, cid);
        b.querySelectorAll('.nbgraph').forEach(function (g) {
          var spec = Object.assign({}, it.parts[+g.dataset.g].spec); delete spec.goal;
          E._cleanup.push(G.mount(g, spec, { base: base }).destroy);
        });
      }, true);
      var timer = null;
      input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(function () { nbQuery = input.value; draw(); }, 150); });
      draw();
    });
  };
})();
