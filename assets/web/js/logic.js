/* Engram pure logic: days, streak, productivity score, FSRS scheduling, step variants, answer checking. No DOM. */
(function (root) {
  'use strict';
  var DAY = 86400000;
  var X = root.EngramExpr || (typeof require !== 'undefined' ? require('./expr.js') : null);

  function pad(n) { return (n < 10 ? '0' : '') + n; }
  /** Local day key, shifted so the day starts at `startHour` (0–4). */
  function dayKey(ts, startHour) {
    var d = new Date((ts == null ? Date.now() : ts) - (startHour || 0) * 3600000);
    return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  }
  function keyToDate(k) { var p = k.split('-'); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function addDays(k, n) {
    var d = keyToDate(k); d.setDate(d.getDate() + n);
    return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  }
  function daysBetween(a, b) { return Math.round((keyToDate(b) - keyToDate(a)) / DAY); }
  function clamp(v, a, b) { return Math.min(Math.max(v, a), b); }

  function active(day) { return !!day && ((day.lessons || 0) + (day.reviews || 0) + (day.answered || 0) + (day.steps || 0)) > 0; }

  /* ---------- Streak (rest days neither count nor break it) ---------- */
  function firstKey(days) { var ks = Object.keys(days).sort(); return ks.length ? ks[0] : null; }
  function streak(days, today, pauses) {
    pauses = pauses || {};
    var n = 0, k = today, first = firstKey(days);
    if (!first) return 0;
    if (!active(days[k])) k = addDays(k, -1); // today isn't over yet
    while (k >= first) {
      if (active(days[k])) n++;
      else if (!pauses[k]) break;
      k = addDays(k, -1);
    }
    return n;
  }
  function longestStreak(days, pauses) {
    pauses = pauses || {};
    var keys = Object.keys(days).filter(function (k) { return active(days[k]); }).sort();
    var best = 0, run = 0, prev = null;
    keys.forEach(function (k) {
      var joined = false;
      if (prev) {
        joined = true;
        for (var d = addDays(prev, 1); d < k; d = addDays(d, 1)) if (!pauses[d]) { joined = false; break; }
      }
      run = joined ? run + 1 : 1; best = Math.max(best, run); prev = k;
    });
    return best;
  }
  /** The last day on which doing something still continues the streak (null if there is no streak). */
  function aliveUntil(days, today, pauses) {
    pauses = pauses || {};
    var last = null;
    Object.keys(days).forEach(function (k) { if (k <= today && active(days[k]) && (!last || k > last)) last = k; });
    if (!last) return null;
    var d = addDays(last, 1), guard = 0;
    while (pauses[d] && guard++ < 400) d = addDays(d, 1);
    return d;
  }

  /**
   * Daily productivity score, 0–100.
   *  Learn 40  — new lessons vs daily goal
   *  Review 25 — due reviews cleared (if nothing was due, Learn is worth 65)
   *  Accuracy 20 — first-try correct answers
   *  Focus 15 — active minutes vs target
   */
  function score(day, settings) {
    day = day || {};
    settings = settings || {};
    var goal = Math.max(1, settings.dailyLessons || 2), target = Math.max(1, settings.focusMinutes || 15);
    var lessons = day.lessons || 0, reviews = day.reviews || 0, answered = day.answered || 0, correct = day.correct || 0;
    var mins = (day.ms || 0) / 60000;
    var due = day.dueStart || 0;
    var parts = {};
    if (due > 0) {
      parts.learn = Math.min(1, lessons / goal) * 40;
      parts.review = Math.min(1, reviews / Math.min(due, settings.reviewBatch || 20)) * 25;
    } else if (reviews > 0) {
      parts.learn = Math.min(1, lessons / goal) * 40;
      parts.review = 25;
    } else {
      parts.learn = Math.min(1, lessons / goal) * 65;
      parts.review = 0;
    }
    parts.accuracy = answered > 0 ? (correct / answered) * 20 : 0;
    parts.focus = Math.min(1, mins / target) * 15;
    var total = Math.round(parts.learn + parts.review + parts.accuracy + parts.focus);
    if (!active(day)) total = 0;
    return { total: Math.max(0, Math.min(100, total)), parts: parts };
  }
  var TIERS = [[100, 'Peak'], [90, 'Locked in'], [70, 'Focused'], [40, 'Charged'], [1, 'Spark'], [0, 'Idle']];
  function tier(s) { for (var i = 0; i < TIERS.length; i++) if (s >= TIERS[i][0]) return TIERS[i][1]; return 'Idle'; }

  /* ---------- Spaced repetition: FSRS-6 (default parameters), day granularity ----------
   * Formulas follow the open-source reference implementation (ts-fsrs 5.x, long-term scheduler);
   * test/logic.test.js checks this code against it.
   * Grades: 1 Again, 2 Hard, 3 Good, 4 Easy.
   * Item: { due, s (stability, days), d (difficulty 1–10), last, reps, lapses, v (last variant shown) }
   * New item (not rated yet): { due, new: 1 }
   */
  var DEFAULT_W = [0.212, 1.2931, 2.3065, 8.2956, 6.4133, 0.8334, 3.0194, 0.001, 1.8722, 0.1666, 0.796, 1.4835, 0.0614, 0.2629, 1.6483, 0.6014, 1.8729, 0.5425, 0.0912, 0.0658, 0.1542];
  var S_MIN = 0.001, S_MAX = 36500, MAX_IVL = 730;
  /** An FSRS model for one parameter set (the defaults, or parameters fitted to this learner). */
  function makeFsrs(w) {
    var W = w.slice(), DECAY = -W[20], FACTOR = Math.exp(Math.log(0.9) / DECAY) - 1;
    var f = {
      W: W,
      retr: function (t, s) { return Math.pow(1 + FACTOR * t / s, DECAY); },
      interval: function (s, retention, max) {
        var mod = (Math.pow(retention || 0.9, 1 / DECAY) - 1) / FACTOR;
        return Math.min(Math.max(1, Math.round(s * mod)), max || MAX_IVL);
      },
      d0raw: function (g) { return W[4] - Math.exp((g - 1) * W[5]) + 1; },
      d0: function (g) { return clamp(f.d0raw(g), 1, 10); },
      s0: function (g) { return Math.max(W[g - 1], 0.1); },
      nextD: function (d, g) {
        var nd = d + (-W[6] * (g - 3)) * (10 - d) / 9;
        return clamp(W[7] * f.d0raw(4) + (1 - W[7]) * nd, 1, 10);
      },
      /** state: {s, d} or null for a first rating; t: days since the last review. */
      next: function (state, t, g) {
        if (!state || !state.s) return { s: f.s0(g), d: f.d0(g) };
        var s = state.s, d = state.d, r = f.retr(t, s), ns;
        if (g === 1) {
          var sf = clamp(W[11] * Math.pow(d, -W[12]) * (Math.pow(s + 1, W[13]) - 1) * Math.exp((1 - r) * W[14]), S_MIN, S_MAX);
          ns = Math.min(Math.max(s, S_MIN), sf);
        } else {
          ns = clamp(s * (1 + Math.exp(W[8]) * (11 - d) * Math.pow(s, -W[9]) * (Math.exp((1 - r) * W[10]) - 1) * (g === 2 ? W[15] : 1) * (g === 4 ? W[16] : 1)), S_MIN, S_MAX);
        }
        return { s: ns, d: f.nextD(d, g) };
      }
    };
    return f;
  }
  var fsrs = makeFsrs(DEFAULT_W);
  /** Use fitted parameters (an array of 21 numbers), or null for the defaults. */
  function setParams(w) { fsrs = makeFsrs(w && w.length === 21 ? w : DEFAULT_W); api.fsrs = fsrs; }

  /* ---------- Personal scheduler: fit FSRS to this learner's own review history ----------
   * log: [[itemKey, day, grade], …] — one first-of-the-day rating per item (the lesson counts as the first rating).
   * Minimises log loss of predicted recall over every review that has a previous one, by gradient descent
   * (Adam with numeric gradients), within the same bounds as the reference optimizer, and pulled gently
   * toward the defaults so a small history can't produce extreme parameters.
   */
  var FIT_IDX = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 20];
  var LO = [0.001, 0.001, 0.001, 0.001, 1, 0.001, 0.001, 0.001, 0, 0, 0.001, 0.001, 0.001, 0.001, 0, 0, 1, 0, 0, 0, 0.1];
  var HI = [100, 100, 100, 100, 10, 4, 4, 0.75, 4.5, 0.8, 3.5, 5, 0.25, 0.9, 4, 1, 6, 2, 2, 0.8, 0.8];
  function buildSeqs(log) {
    var by = {};
    (log || []).forEach(function (r) { if (r && r[0] && r[1] && r[2] >= 1 && r[2] <= 4) (by[r[0]] = by[r[0]] || []).push(r); });
    var seqs = [], n = 0;
    Object.keys(by).forEach(function (k) {
      var rs = by[k].sort(function (a, b) { return a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : 0; }), seq = [], prev = null;
      rs.forEach(function (r) {
        if (prev && r[1] === prev) return; // one rating per day
        seq.push([prev ? daysBetween(prev, r[1]) : 0, r[2]]); prev = r[1];
      });
      if (seq.length > 1) { seqs.push(seq); n += seq.length - 1; }
    });
    return { seqs: seqs, n: n };
  }
  function evalLoss(w, seqs) {
    var f = makeFsrs(w), loss = 0, n = 0, sq = 0;
    for (var i = 0; i < seqs.length; i++) {
      var seq = seqs[i], st = null;
      for (var j = 0; j < seq.length; j++) {
        var t = seq[j][0], g = seq[j][1];
        if (st) {
          var r = clamp(f.retr(t, st.s), 1e-4, 1 - 1e-4), y = g > 1 ? 1 : 0;
          loss -= y * Math.log(r) + (1 - y) * Math.log(1 - r); sq += (y - r) * (y - r); n++;
        }
        st = f.next(st, t, g);
      }
    }
    return { loss: n ? loss / n : 0, rmse: n ? Math.sqrt(sq / n) : 0, n: n };
  }
  var MIN_FIT_REVIEWS = 400;
  /** A fitter you can drive one iteration at a time (so the screen stays responsive): {ok, n, need, step() → bool done, result()} */
  function makeFitter(log, start, opts) {
    opts = opts || {};
    var need = opts.min != null ? opts.min : MIN_FIT_REVIEWS, data = buildSeqs(log);
    if (data.n < need) return { ok: false, n: data.n, need: need };
    var w = (start && start.length === 21 ? start : DEFAULT_W).slice(), seqs = data.seqs;
    var before = evalLoss(DEFAULT_W, seqs), iters = opts.iters || 120, lr = 0.02, b1 = 0.9, b2 = 0.999, m = {}, v = {};
    var reg = 2 / Math.max(50, data.n); // gentle pull toward the defaults; fades as history grows
    function obj(x) {
      var l = evalLoss(x, seqs).loss, r = 0;
      FIT_IDX.forEach(function (i) {
        // initial stabilities span five orders of magnitude, so they are compared on a log scale
        var d = i < 4 ? Math.log(x[i] / DEFAULT_W[i]) / Math.LN10 : (x[i] - DEFAULT_W[i]) / (HI[i] - LO[i]) * 4;
        r += d * d;
      });
      return l + reg * r;
    }
    var best = w.slice(), bestObj = obj(w), it = 0, done = false;
    return {
      ok: true, n: data.n, iters: iters,
      progress: function () { return done ? 1 : it / iters; },
      step: function () {
        if (done) return true;
        var f0 = obj(w);
        FIT_IDX.forEach(function (i) {
          var x = w.slice(), g, logScale = i < 4; // initial stabilities are fitted on a log scale
          if (logScale) {
            var hl = 1e-3; x[i] = w[i] * Math.exp(hl); var a = obj(x); x[i] = w[i] * Math.exp(-hl); var bq = obj(x);
            g = (a - bq) / (2 * hl); // d(objective)/d(ln w)
          } else {
            var span = HI[i] - LO[i], h = span * 1e-4, up = Math.min(HI[i], w[i] + h), dn = Math.max(LO[i], w[i] - h);
            x[i] = up; var hi = obj(x); x[i] = dn; var lo = obj(x);
            g = (hi - lo) / (up - dn) * span; // gradient in normalised units
          }
          m[i] = b1 * (m[i] || 0) + (1 - b1) * g; v[i] = b2 * (v[i] || 0) + (1 - b2) * g * g;
          var mh = m[i] / (1 - Math.pow(b1, it + 1)), vh = v[i] / (1 - Math.pow(b2, it + 1)), stepv = lr * mh / (Math.sqrt(vh) + 1e-8);
          w[i] = clamp(logScale ? w[i] * Math.exp(-stepv * 5) : w[i] - stepv * (HI[i] - LO[i]), LO[i], HI[i]);
        });
        if (w[0] > w[1]) w[1] = w[0]; if (w[1] > w[2]) w[2] = w[1]; if (w[2] > w[3]) w[3] = w[2]; // initial stability rises with the grade
        var fo = obj(w);
        if (fo < bestObj) { bestObj = fo; best = w.slice(); }
        it++;
        if (it >= iters || (Math.abs(f0 - fo) < 1e-7 && it > 20)) done = true;
        return done;
      },
      result: function () {
        var after = evalLoss(best, seqs);
        return { ok: true, w: best.map(function (x) { return +x.toFixed(4); }), before: before, after: after, n: data.n, improved: after.loss < before.loss * 0.99 };
      }
    };
  }
  function fitParams(log, start, opts) {
    var f = makeFitter(log, start, opts);
    if (!f.ok) return f;
    while (!f.step()) { /* run to completion */ }
    return f.result();
  }
  var fsrsApi = { DEFAULT_W: DEFAULT_W, makeFsrs: makeFsrs, setParams: setParams, buildSeqs: buildSeqs, evalLoss: evalLoss, fitParams: fitParams, makeFitter: makeFitter, MIN_FIT_REVIEWS: MIN_FIT_REVIEWS };
  function newItem(due) { return { due: due, 'new': 1 }; }
  function isNew(it) { return !!it['new'] || !it.s; }
  /** What each grade would do right now: { 1: {s,d,ivl}, 2: …, 3: …, 4: … } (ivl in days, ordered Again ≤ Hard < Good < Easy). */
  function plan(item, today, retention) {
    var st = isNew(item) ? null : { s: item.s, d: item.d };
    var t = st && item.last ? Math.max(0, daysBetween(item.last, today)) : 0;
    var p = {};
    [1, 2, 3, 4].forEach(function (g) { var n = fsrs.next(st, t, g); p[g] = { s: n.s, d: n.d, ivl: fsrs.interval(n.s, retention) }; });
    p[1].ivl = Math.min(p[1].ivl, p[2].ivl);
    p[2].ivl = Math.max(p[2].ivl, p[1].ivl + 1);
    p[3].ivl = Math.max(p[3].ivl, p[2].ivl + 1);
    p[4].ivl = Math.max(p[4].ivl, p[3].ivl + 1);
    return p;
  }
  /** Apply a grade. After "Again" the item stays due today (it is re-asked in the session); call graduate() once it is recalled. */
  function review(item, grade, today, retention) {
    var p = plan(item, today, retention)[grade], it = Object.assign({}, item);
    var wasNew = isNew(item);
    delete it['new'];
    it.s = p.s; it.d = p.d; it.last = today; it.reps = (it.reps || 0) + 1; it.lapses = it.lapses || 0;
    if (grade === 1) { if (!wasNew) it.lapses++; it.due = today; it.relearn = p.ivl; }
    else { it.due = addDays(today, p.ivl); delete it.relearn; }
    return it;
  }
  function graduate(item, today) {
    var it = Object.assign({}, item);
    it.due = addDays(today, Math.max(1, it.relearn || 1)); delete it.relearn;
    return it;
  }
  /** Chance (0–1) that the item can be recalled today. */
  function retrievability(item, today) {
    if (isNew(item) || !item.last) return 0.5;
    return fsrs.retr(Math.max(0, daysBetween(item.last, today)), item.s);
  }
  /** Convert an item from the old SM-2 scheduler (Engram 1.x). */
  function migrateItem(o) {
    if (!o || o.s != null || o['new']) return o;
    if (!o.reps || !o.ivl) return { due: o.due, 'new': 1, lapses: o.lapses || 0 };
    return { due: o.due, s: Math.max(1, o.ivl), d: clamp(fsrs.d0(3) + (2.5 - (o.ease || 2.5)) * 5, 1, 10), last: o.last || addDays(o.due, -o.ivl), reps: o.reps, lapses: o.lapses || 0 };
  }
  /* ---------- Rough college-credit equivalence (1 credit hour ≈ 15 hours of instruction) ---------- */
  var credits = {
    HOURS_PER_CREDIT: 15,
    SUBJECT: [[3, 'about one college course in {s}'], [9, 'about three college courses in {s}'], [18, 'roughly a minor in {s}'], [24, 'roughly the {s} coursework of an associate\'s degree'], [40, 'roughly the {s} coursework of a bachelor\'s major']],
    TOTAL: [[15, 'a full semester of college'], [30, 'a full year of college'], [60, 'an associate\'s degree\'s worth of credits'], [120, 'a bachelor\'s degree\'s worth of credits']],
    /** Credit hours a whole course is worth: the author's "credits", or an estimate from lesson minutes. */
    of: function (m) {
      if (!m) return 0;
      if (typeof m.credits === 'number' && m.credits > 0) return m.credits;
      var min = 0; (m.units || []).forEach(function (u) { (u.lessons || []).forEach(function (l) { min += l.minutes || 5; }); });
      return Math.round(min / 60 / credits.HOURS_PER_CREDIT * 100) / 100;
    },
    subject: function (m) { var t = m && (m.subject || (m.tags && m.tags[0]) || m.title) || 'General'; return t.charAt(0).toUpperCase() + t.slice(1); },
    /** The highest threshold reached in a table, or null. */
    reached: function (table, n) { var r = null; table.forEach(function (t) { if (n >= t[0]) r = t; }); return r; },
    next: function (table, n) { for (var i = 0; i < table.length; i++) if (n < table[i][0]) return table[i]; return null; },
    phrase: function (t, subject) { return t[1].replace('{s}', subject); }
  };
  function isDue(item, today) { return !item.suspended && item.due <= today; }
  function dueKeys(srs, today, courseFilter) {
    return Object.keys(srs).filter(function (k) {
      return isDue(srs[k], today) && (!courseFilter || k.split('|')[0] === courseFilter);
    }).sort(function (a, b) { return srs[a].due < srs[b].due ? -1 : srs[a].due > srs[b].due ? 1 : 0; });
  }
  /** A deck card can be studied once two of its three parts (picture, name, description) are there. */
  function cardReady(c) { return [c.img, c.front, c.back].filter(function (x) { return x && String(x).trim(); }).length >= 2; }
  /** A typed name against the card: 'right', 'close' (a small spelling slip) or 'no'. */
  function typedName(want, got, also) {
    var best = 'no', all = [want].concat(also || []), w = String(want || '').trim().split(/\s+/);
    if (w.length === 2 && /^[A-Z]/.test(w[0]) && /^[a-z]/.test(w[1])) {
      if (/^(boundary|fossil|wave|rock|formation|fault|plate|layer)$/.test(w[1])) all.push(w[0]); // "divergent" for Divergent boundary
      else all.push(w[0][0] + ' ' + w[1]); // "T. rex" for Tyrannosaurus rex
    }
    if (w.length > 2) all.push(w.filter(function (x) { return !/^(of|the|and|a|an|in)$/i.test(x); }).map(function (x) { return x[0]; }).join('')); // BIF for Banded iron formation
    all.forEach(function (x, i) { var r = typedOne(x, got, i > 0); if (r === 'right' || (r === 'close' && best === 'no')) best = r; });
    return best;
  }
  function typedOne(want, got, short) {
    function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/^\s*(the|a|an)\s+/, '').replace(/[^\p{L}\p{N}]/gu, ''); }
    var a = norm(want), b = norm(got); if (!b) return 'no'; if (a === b) return 'right';
    if (/\d/.test(a + b)) return 'no'; // 65 and 66 million are different answers
    var room = a.length >= 9 ? 2 : a.length >= (short ? 7 : 5) ? 1 : 0, prev = [], i, j;
    if (Math.abs(a.length - b.length) > room) return 'no';
    var two = null; for (j = 0; j <= b.length; j++) prev[j] = j;
    for (i = 1; i <= a.length; i++) {
      var row = [i];
      for (j = 1; j <= b.length; j++) {
        row[j] = Math.min(prev[j] + 1, row[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (two && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) row[j] = Math.min(row[j], two[j - 2] + 1); // swapped letters
      }
      two = prev; prev = row;
    }
    return prev[b.length] <= room ? 'close' : 'no';
  }
  /** The description with the answer hidden, for asking "which word is this?". */
  function hideName(text, name) {
    var w = String(name || '').trim().replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); if (!w) return text;
    return String(text).replace(new RegExp('(^|[^\\p{L}\\p{N}])' + w + '(?:e?s)?(?=$|[^\\p{L}\\p{N}])', 'giu'), '$1____'); // its plural gives it away too
  }
  /** Other names to choose from beside `name`, the ones most easily confused with it first: words of the same kind (two eras, two rocks)
      share words in their descriptions. Two of the closest and one from anywhere, so the list isn't the same every time. */
  function lookalikes(name, back, cards, rnd) {
    rnd = rnd || Math.random;
    function words(t) { var o = {}; (String(t || '').toLowerCase().match(/\p{L}{4,}/gu) || []).forEach(function (w) { if (!/^(with|that|this|from|they|their|them|than|into|over|about|most|some|have|were|when|where|which|made|also|only|very|like|until)$/.test(w)) o[w.replace(/(?:es|s)$/, '')] = 1; }); return o; }
    var seen = {}, mine = words(name + ' ' + back), many = {}, list = [];
    seen[String(name).toLowerCase()] = 1;
    cards.forEach(function (c) { var k = String(c.front || '').toLowerCase(); if (!k || seen[k]) return; seen[k] = 1; var w = words(c.front + ' ' + c.back); Object.keys(w).forEach(function (x) { many[x] = (many[x] || 0) + 1; }); list.push({ n: c.front, w: w, r: rnd() }); });
    list.forEach(function (x) { x.s = 0; Object.keys(x.w).forEach(function (w) { if (mine[w]) x.s += 1 / many[w] + 0.2; }); });
    list.sort(function (a, b) { return b.s - a.s || a.r - b.r; });
    var top = list.slice(0, 4).filter(function (x) { return x.s >= list[0].s / 2; }); if (top.length < 2) top = list.slice(0, 2);
    var near = shuffle(top, rnd).slice(0, 2), rest = shuffle(list.filter(function (x) { return near.indexOf(x) < 0; }), rnd);
    return near.concat(rest).slice(0, 3).map(function (x) { return x.n; });
  }
  /** Before a test every card gets one more look in the last five days, the shakiest closest to the test.
      items: { key: srs item }. Returns { key: earlier due day } for the ones that must move. */
  function testPlan(items, today, test) {
    var out = {}; if (!test || test <= today) return out;
    // the five days are counted back from the test, so they don't move along with today; what is left is spread over the days left
    var span = Math.min(5, daysBetween(today, test)), first = addDays(test, -span), since = addDays(test, -5);
    var keys = Object.keys(items).filter(function (k) { return !isNew(items[k]) && !items[k].suspended && !(items[k].last >= since); }).sort(function (a, b) { return items[b].s - items[a].s; });
    keys.forEach(function (k, i) {
      var it = items[k], slot = addDays(first, Math.floor(i * span / keys.length));
      if (it.due <= slot) return; // comes up sooner anyway
      out[k] = slot;
    });
    return out;
  }
  /** Pasted notes, one card per line: "name - description", or tab-separated as Quizlet and Anki export them. */
  function parseCards(text) {
    var cards = [], skipped = [];
    String(text || '').split(/\r?\n/).forEach(function (raw) {
      var line = raw.trim(); if (!line || /^#(separator|html|tags|columns|deck|notetype|guid)\b/i.test(line)) return;
      var m = /^([^\t]+)\t+(.+)$/.exec(line);
      if (m) m[2] = m[2].replace(/\t+/g, ' ');
      else {
        line = line.replace(/^(?:[•*▪◦·‣]|[-–—](?=\s))\s*/, '').replace(/^\d{1,3}[.)]\s+/, '');
        m = /^(.+?)(?:\s+[-–—=]+\s+|\s*[–—]\s*|:\s+)(.+)$/.exec(line);
      }
      if (m && m[1].trim() && m[2].trim()) cards.push({ front: m[1].trim(), back: m[2].trim() }); else skipped.push(line);
    });
    return { cards: cards, skipped: skipped };
  }
  function shuffle(a, rnd) {
    rnd = rnd || Math.random; a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function seeded(seed) { // mulberry32
    var a = seed >>> 0;
    return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  }

  /* ---------- Step variants and random numbers ----------
   * "variants": [ {…fields that replace the base…}, … ]   hand-written alternates (index 0 is the base step)
   * "vars": { "n": [2, 3, 4], "a": { "min": 1, "max": 9, "step": 1 } }, optional "require": "a != n"
   *   then {=expr} (or {=expr|2} for 2 decimals) in any text, and "answer": "=expr"
   */
  function variantCount(step) { return 1 + (Array.isArray(step.variants) ? step.variants.length : 0); }
  function fmtNum(v, digits) {
    if (typeof v !== 'number' || !isFinite(v)) return '?';
    if (digits != null) return v.toFixed(digits);
    var r = Math.round(v * 1e4) / 1e4;
    return String(r === 0 ? 0 : r);
  }
  function drawVars(spec, rnd) {
    var names = Object.keys(spec.vars || {}), vals = {};
    for (var tries = 0; tries < 80; tries++) {
      names.forEach(function (n) {
        var v = spec.vars[n];
        if (Array.isArray(v)) vals[n] = v[Math.floor(rnd() * v.length)];
        else { var st = v.step || 1, cnt = Math.floor((v.max - v.min) / st + 1e-9) + 1; vals[n] = +(v.min + Math.floor(rnd() * cnt) * st).toFixed(8); }
      });
      if (!spec.require || X.evaluate(spec.require, vals)) break;
    }
    return vals;
  }
  function subst(str, vals) {
    return str.replace(/\{=([^{}|]+)(?:\|(\d))?\}/g, function (_, e, dg) { return fmtNum(X.evaluate(e, vals), dg == null ? null : +dg); });
  }
  /** The same for text the learner wrote: a slip in a {=…} shows as typed instead of losing the card. */
  function fill(str, vals) {
    return String(str).replace(/\{=[^{}]+\}/g, function (m) { try { return subst(m, vals); } catch (e) { return m; } });
  }
  var KEEP = { id: 1, type: 1, ref: 1, src: 1, vars: 1, require: 1, variants: 1, _key: 1 };
  function deep(v, vals, key) {
    if (typeof v === 'string') {
      if ((key === 'answer' || key === 'accept') && v.length > 1 && v.charAt(0) === '=') {
        try { return +X.evaluate(v.slice(1), vals).toFixed(8); } catch (e) { /* a literal tile such as "=" */ }
      }
      return subst(v, vals);
    }
    if (Array.isArray(v)) return v.map(function (x) { return deep(x, vals, key); });
    if (v && typeof v === 'object') { var o = {}; Object.keys(v).forEach(function (k) { o[k] = KEEP[k] ? v[k] : deep(v[k], vals, k); }); return o; }
    return v;
  }
  /** The concrete step to show: variant `vi` of `step`, with any random numbers filled in (asWritten: left as {=…}). */
  function resolveStep(step, vi, rnd, asWritten, kept) { // kept: the numbers this question had before, when its place was saved
    var n = variantCount(step);
    vi = (((vi || 0) % n) + n) % n;
    var base = Object.assign({}, step);
    if (vi > 0) Object.assign(base, step.variants[vi - 1]);
    delete base.variants;
    if (base.vars && !asWritten) {
      var vals = kept && Object.keys(base.vars).every(function (k) { return typeof kept[k] === 'number'; }) ? kept : drawVars(base, rnd || Math.random);
      base = deep(base, vals);
      base._vals = vals;
      delete base.vars; delete base.require;
    }
    base._vi = vi; base._key = step._key; base.id = step.id; base.type = step.type;
    return base;
  }

  /* ---------- Answer checking ---------- */
  function norm(s) { return String(s == null ? '' : s).trim().toLowerCase().replace(/\s+/g, ' ').replace(/[.!?]+$/, ''); }
  /* "12 miles", "$5", "about 20", "15%": the number in what was typed, without the words around it. Two numbers are left alone. */
  function bareNum(s, unit) {
    s = String(s).trim().replace(/−/g, '-').replace(/^(?:about|approx(?:imately)?\.?|roughly|[~≈=x])\s*(?:=\s*)?/i, '').replace(/^(-?)\s*[$€£]\s*/, '$1').replace(/^\+\s*/, '');
    var mixed = /^(-?)(\d+)\s+(\d+)\s*\/\s*(\d+)(?=\s*[^\d]*$)/.exec(s); // 1 1/2
    if (mixed && +mixed[4]) return (mixed[1] ? -1 : 1) * (+mixed[2] + mixed[3] / mixed[4]);
    var big = /\d\s*(k|dozen|hundred|thousand|million|billion|trillion)\b/i.exec(s); // "1.2k" isn't 1.2
    if (big && String(unit || '').toLowerCase().indexOf(big[1].toLowerCase()) < 0) return NaN;
    var m = /^(-?(?:\d[\d,]*\.?\d*|\.\d+)(?:\s*\/\s*\d+(?:\.\d+)?)?)\s*(?:%|°|[a-zµ][^\d]*(?:\/\s*[a-z][^\d]*)?[²³]?)?\.?$/i.exec(s);
    return m ? parseNum(m[1]) : NaN;
  }
  /** Nothing in it can be read as a number, so it says nothing about what the learner knows. */
  function unreadable(step, value) {
    if (!isNaN(parseNum(value)) || !isNaN(bareNum(value, step.unit))) return false;
    return ![step.answer].concat(step.accept || []).some(function (a) { return typeof a === 'string' && norm(a) === norm(value); });
  }
  function parseNum(s) {
    s = String(s).trim().replace(/,/g, '').replace(/−/g, '-');
    var f = /^(-?\d+(?:\.\d+)?)\s*\/\s*(-?\d+(?:\.\d+)?)$/.exec(s);
    if (f) return parseFloat(f[1]) / parseFloat(f[2]);
    if (!/^-?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?$/i.test(s)) return NaN;
    return parseFloat(s);
  }
  /* "1.44" for 13/9 = 1.444…: an answer given to 2+ decimal places counts when it is the true value correctly rounded. */
  function roundedOk(raw, v, a) {
    var m = /\.(\d+)\s*$/.exec(String(raw).trim()); if (!m || m[1].length < 2 || !isFinite(a)) return false;
    var half = 0.5 * Math.pow(10, -m[1].length);
    return Math.abs(v - a) <= half + 1e-12 && Math.abs(a) >= half * 20; // not for tiny answers, where rounding hides the value
  }
  /* ---------- Label taps ----------
     A target is a point (x, y in % of the picture, with an optional reach r in % of its width) or a region:
     "circle": [cx, cy, r], "rect": [x, y, w, h] or "poly": [[x, y], …]. Regions nest: a tap inside several
     belongs to the smallest (so rings like the Earth's layers work). Taps close to the right place count. */
  var LABEL_REACH = 18, LABEL_SLACK = 4;
  function shapeOf(t) { return t.circle ? 'circle' : t.rect ? 'rect' : t.poly ? 'poly' : null; }
  function regionArea(t, ar) {
    if (t.circle) return Math.PI * t.circle[2] * t.circle[2];
    if (t.rect) return t.rect[2] * t.rect[3] * ar;
    var a = 0, P = t.poly; for (var i = 0, j = P.length - 1; i < P.length; j = i++) a += (P[j][0] + P[i][0]) * (P[j][1] - P[i][1]) * ar;
    return Math.abs(a / 2);
  }
  // distance (in % of width) from the tap to the region: 0 inside, else to the nearest edge
  function regionDist(t, x, y, ar) {
    if (t.circle) { var c = t.circle; return Math.max(0, Math.hypot(x - c[0], (y - c[1]) * ar) - c[2]); }
    var P = t.rect ? [[t.rect[0], t.rect[1]], [t.rect[0] + t.rect[2], t.rect[1]], [t.rect[0] + t.rect[2], t.rect[1] + t.rect[3]], [t.rect[0], t.rect[1] + t.rect[3]]] : t.poly;
    var inside = false, best = 1e9;
    for (var i = 0, j = P.length - 1; i < P.length; j = i++) {
      var xi = P[i][0], yi = P[i][1] * ar, xj = P[j][0], yj = P[j][1] * ar, Y = y * ar;
      if ((yi > Y) !== (yj > Y) && x < (xj - xi) * (Y - yi) / (yj - yi) + xi) inside = !inside;
      var dx = xj - xi, dy = yj - yi, l2 = dx * dx + dy * dy, u = l2 ? Math.max(0, Math.min(1, ((x - xi) * dx + (Y - yi) * dy) / l2)) : 0;
      best = Math.min(best, Math.hypot(x - xi - u * dx, Y - yi - u * dy));
    }
    return inside ? 0 : best;
  }
  // distance from the tap to a region's boundary when the tap is inside it
  function edgeDist(t, x, y, ar) {
    if (t.circle) { var c = t.circle; return Math.abs(c[2] - Math.hypot(x - c[0], (y - c[1]) * ar)); }
    var P = t.rect ? [[t.rect[0], t.rect[1]], [t.rect[0] + t.rect[2], t.rect[1]], [t.rect[0] + t.rect[2], t.rect[1] + t.rect[3]], [t.rect[0], t.rect[1] + t.rect[3]]] : t.poly, best = 1e9;
    for (var i = 0, j = P.length - 1; i < P.length; j = i++) {
      var xi = P[i][0], yi = P[i][1] * ar, xj = P[j][0], yj = P[j][1] * ar, dx = xj - xi, dy = yj - yi, l2 = dx * dx + dy * dy, Y = y * ar;
      var u = l2 ? Math.max(0, Math.min(1, ((x - xi) * dx + (Y - yi) * dy) / l2)) : 0;
      best = Math.min(best, Math.hypot(x - xi - u * dx, Y - yi - u * dy));
    }
    return best;
  }
  /** Is a tap at (x, y) a hit on target number `want`? ar = picture height / width. */
  function labelHit(targets, want, x, y, ar) {
    ar = ar || 1;
    var W = targets.filter(function (t, i) { return (t.i != null ? t.i : i) === want; })[0]; if (!W) return false;
    var regions = targets.filter(shapeOf), points = targets.filter(function (t) { return !shapeOf(t); });
    var inside = regions.filter(function (t) { return regionDist(t, x, y, ar) === 0; })
      .sort(function (a, b) { return regionArea(a, ar) - regionArea(b, ar); });
    if (shapeOf(W)) {
      if (inside[0] === W) return true;
      if (inside.indexOf(W) >= 0) return edgeDist(inside[0], x, y, ar) <= LABEL_SLACK;   // just over the line into a smaller part
      if (inside.length) return edgeDist(inside[0], x, y, ar) <= LABEL_SLACK && regionDist(W, x, y, ar) <= LABEL_SLACK; // just outside
      return regionDist(W, x, y, ar) <= LABEL_SLACK;
    }
    if (inside.length && edgeDist(inside[0], x, y, ar) > LABEL_SLACK) return false;    // clearly inside another part
    var d = function (t) { return Math.hypot(x - t.x, (y - t.y) * ar); }, dw = d(W), reach = W.r || LABEL_REACH, closest = 1e9;
    points.forEach(function (t) { if (t !== W) closest = Math.min(closest, d(t)); });
    // nearest wins; when two parts are about equally near, the asked one gets the benefit of the doubt
    return dw <= reach && (dw <= closest || dw <= closest * 1.3 + 2);
  }
  /** Where a target's pin goes: its x/y, or the middle of its region. */
  function labelPin(t) {
    if (t.x != null && t.y != null) return { x: t.x, y: t.y };
    if (t.circle) return { x: t.circle[0], y: t.circle[1] };
    if (t.rect) return { x: t.rect[0] + t.rect[2] / 2, y: t.rect[1] + t.rect[3] / 2 };
    if (t.poly) { var sx = 0, sy = 0; t.poly.forEach(function (p) { sx += p[0]; sy += p[1]; }); return { x: sx / t.poly.length, y: sy / t.poly.length }; }
    return { x: 50, y: 50 };
  }
  function checkInput(step, value) {
    var answers = [step.answer].concat(step.accept || []);
    for (var i = 0; i < answers.length; i++) {
      var a = answers[i];
      if (step.math) { if (typeof a === 'number' ? Math.abs(parseNum(value) - a) <= (step.tolerance || 1e-9) || mathEqual(String(a), value) : mathEqual(String(a), value, { positive: step.positive })) return true; continue; }
      if (typeof a === 'number' || step.numeric) {
        var v = parseNum(value); if (isNaN(v)) v = bareNum(value, step.unit);
        var t = step.tolerance != null ? step.tolerance : 1e-9;
        if (!isNaN(v) && (Math.abs(v - Number(a)) <= t || roundedOk(String(value).replace(/[^\d.]+$/, ''), v, Number(a)))) return true;
      } else if (step.caseSensitive ? String(value).trim() === String(a).trim() : norm(value) === norm(a)) return true;
    }
    return false;
  }
  /** Feedback for a known wrong answer ("mistakes": [{ "answer": 1, "feedback": "…" }]), or null. */
  function matchMistake(step, value) {
    var ms = step.mistakes || [];
    for (var i = 0; i < ms.length; i++) {
      var m = ms[i];
      if (m && checkInput({ answer: m.answer, accept: m.accept, tolerance: step.tolerance, numeric: step.numeric, unit: step.unit, math: step.math, positive: step.positive, caseSensitive: step.caseSensitive }, value)) return m.feedback || null;
    }
    return null;
  }
  /* ---------- Typed math: "2x + 3" vs "3 + 2*x" ---------- */
  function splitEq(str) {
    var t = String(str).replace(/≤/g, '<=').replace(/≥/g, '>=').replace(/\s+/g, ' ').trim();
    var m = /^(.*?)(<=|>=|=|<|>)(.*)$/.exec(t);
    if (!m) return null;
    return { l: m[1], op: m[2], r: m[3] };
  }
  /** True when two typed expressions (or equations) are mathematically the same. */
  function mathEqual(a, b, opts) {
    opts = opts || {};
    a = String(a); b = String(b);
    if (a === a.toLowerCase()) b = b.toLowerCase(); // a keyboard's capital X is the same x
    // an expression compared with "y = …" / "f(x) = …": compare the right-hand sides
    var ea = splitEq(a), eb = splitEq(b);
    if (ea && !eb && /^\s*[a-z]\s*(\(\s*[a-z]\s*\))?\s*$/i.test(ea.l)) { a = ea.r; ea = null; }
    if (eb && !ea && /^\s*[a-z]\s*(\(\s*[a-z]\s*\))?\s*$/i.test(eb.l)) { b = eb.r; eb = null; }
    if (!!ea !== !!eb) return false;
    if (ea && ea.op !== eb.op && !(ea.op === '=' || eb.op === '=')) {
      // 2x < 4 vs 4 > 2x: flip the second
      var flip = { '<': '>', '>': '<', '<=': '>=', '>=': '<=' };
      if (flip[eb.op] === ea.op) eb = { l: eb.r, op: ea.op, r: eb.l }; else return false;
    }
    if (ea && ea.op !== eb.op) return false;
    try {
      var vs = {}, va = X.mathVars(ea ? ea.l + '+' + ea.r : a), vb = X.mathVars(eb ? eb.l + '+' + eb.r : b);
      va.forEach(function (v) { vs[v] = 1; }); vb.forEach(function (v) { vs[v] = 1; });
      if (vb.some(function (v) { return va.indexOf(v) < 0; }) && !opts.anyVars) return false;
      var names = Object.keys(vs);
      var fa = ea ? diff(ea) : X.compileMath(a), fb = eb ? diff(eb) : X.compileMath(b);
      var rnd = seeded(12345), agree = 0, ratio = null;
      for (var k = 0; k < 24 && agree < 8; k++) {
        var env = {};
        names.forEach(function (n) { env[n] = (rnd() * 4 - 2) || 0.37; });
        if (opts.positive) names.forEach(function (n) { env[n] = Math.abs(env[n]) + 0.1; });
        var x = fa(env), y = fb(env);
        if (!isFinite(x) || !isFinite(y)) continue;
        if (ea && ea.op === '=') {
          // equations are the same if one side-difference is a constant multiple of the other
          if (Math.abs(x) < 1e-9 && Math.abs(y) < 1e-9) { agree++; continue; }
          if (Math.abs(y) < 1e-12) return false;
          var r = x / y; if (ratio == null) ratio = r; else if (Math.abs(r - ratio) > 1e-6 * Math.max(1, Math.abs(ratio))) return false;
        } else if (ea) {
          var r2 = x / y; if (!(r2 > 0) || (ratio != null && Math.abs(r2 - ratio) > 1e-6 * Math.max(1, ratio))) return false; ratio = r2;
        } else if (Math.abs(x - y) > 1e-7 * Math.max(1, Math.abs(x), Math.abs(y))) return false;
        agree++;
      }
      return agree >= 3;
    } catch (e) { return false; }
    function diff(eq) { var l = X.compileMath(eq.l), r = X.compileMath(eq.r); return function (env) { return l(env) - r(env); }; }
  }
  /** False while a typed formula can't be read at all (a bracket left open), which says nothing about what the learner knows. */
  function mathReadable(src) {
    var e = splitEq(src);
    try { (e ? [e.l, e.r] : [src]).forEach(function (side) { X.compileMath(side); }); return true; } catch (err) { return false; }
  }
  /** Rough TeX for a typed expression, for the live preview. */
  function mathToTex(src) {
    var s = String(src).replace(/\*\*/g, '^').replace(/\s+/g, ' ').trim();
    if (!s) return '';
    s = s.replace(/sqrt\s*\(([^()]*)\)/g, '\\sqrt{$1}').replace(/√\s*\(([^()]*)\)/g, '\\sqrt{$1}');
    s = s.replace(/\^\s*\(([^()]*)\)/g, '^{$1}').replace(/\^\s*(-?[0-9.]+|[a-zA-Z])/g, '^{$1}');
    s = s.replace(/\(([^()]*)\)\s*\/\s*\(([^()]*)\)/g, '\\frac{$1}{$2}');
    // only what is really divided goes under the line: 1/2x is counted as (1/2)·x, and must look it
    s = s.replace(/([0-9a-zA-Z.]+|\\sqrt\{[^}]*\})\s*\/\s*(\d*\.?\d+(?![\d.])|pi\b|[a-zA-Z](?![a-zA-Z]))(?!\s*\^)/g, '\\frac{$1}{$2}');
    s = s.replace(/\*/g, ' \\cdot ').replace(/<=/g, '\\le ').replace(/>=/g, '\\ge ').replace(/\bpi\b/g, '\\pi ');
    s = s.replace(/\b(sin|cos|tan|ln|log|exp)\b/g, '\\$1 ');
    return s;
  }
  function sameArray(a, b) {
    if (a.length !== b.length) return false;
    for (var i = 0; i < a.length; i++) if (norm(a[i]) !== norm(b[i])) return false;
    return true;
  }

  var api = {
    setParams: setParams, makeFsrs: makeFsrs,
    dayKey: dayKey, addDays: addDays, daysBetween: daysBetween, active: active, streak: streak,
    longestStreak: longestStreak, aliveUntil: aliveUntil, score: score, tier: tier,
    fsrs: fsrs, newItem: newItem, cardReady: cardReady, parseCards: parseCards, typedName: typedName, lookalikes: lookalikes, hideName: hideName, testPlan: testPlan, personal: fsrsApi, isNew: isNew, plan: plan, review: review, graduate: graduate, retrievability: retrievability, credits: credits, labelHit: labelHit, labelPin: labelPin, roundedOk: roundedOk,
    migrateItem: migrateItem, isDue: isDue, dueKeys: dueKeys, shuffle: shuffle, seeded: seeded,
    variantCount: variantCount, resolveStep: resolveStep, fill: fill, fmtNum: fmtNum,
    mathEqual: mathEqual, mathReadable: mathReadable, mathToTex: mathToTex, checkInput: checkInput, unreadable: unreadable, matchMistake: matchMistake, sameArray: sameArray, norm: norm, parseNum: parseNum
  };
  root.EngramLogic = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
