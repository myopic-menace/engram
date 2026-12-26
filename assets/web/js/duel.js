/* Two players, one phone: the same question on both ends of the screen, the first right answer gets the point, a wrong one sits out that question.
   Questions come from any deck or course. A game never touches reviews, streaks or points; only the two names and their wins are kept (S.duel). */
(function () {
  'use strict';
  var E = window.Engram, L = window.EngramLogic, MD = window.EngramMD, IC = window.ICON, esc = MD.esc, ui = E.ui, U = E.Duel = {}, g = null;
  function C() { return E.courses(); }
  function set() { var S = E.state(), d = S.duel = S.duel || {}; if (!d.a) d.a = 'Player 1'; if (!d.b) d.b = 'Player 2'; if ([5, 7, 10].indexOf(d.to) < 0) d.to = 7; if ([0, 1, 2].indexOf(d.head) < 0) d.head = 0; d.won = d.won || {}; return d; }
  function live() { return Object.keys(C()).filter(function (id) { return C()[id].deck ? cardsOf(id).length : E.isLive(id) && (C()[id].units || []).length; }); }
  function cardsOf(id) {
    var seen = {}, cs = (C()[id].cards || []).filter(function (c) { var k = (c.front || '').trim().toLowerCase(); if (!k || seen[k] || !(c.back || c.img)) return false; return (seen[k] = 1); });
    return cs.length >= 4 ? cs : [];
  }
  function srcName(id) { return id && C()[id] ? C()[id].title : 'Everything'; }

  /* ---------- Questions: { q: html, pic: html, opts: [html], right: index, why: html, from: title } ---------- */
  /** Asked out of the blue, these make no sense: they go on from the screen before ("So why…", "Why does it…", "What do you do first?", "the same trick"). */
  var LEANS = [
    /^\W*(so|and|but|then|or|also|still|instead)\b/i, /^(it|they|he|she|this|these|those|its|their|his|her|that)\b/i,
    /^\W*((in|on|at|with|for|from|to|after|before|by) )?(why|how|what|where|when|who|which)( (much|many|long|often|far|else|\w+ly))?( (do|does|did|is|are|was|were|can|could|would|will|has|had|have|must|should|might|makes?|made|helps?|helped|kills?|causes?|caused)(n['’]t)?)? (it|its|they|their|them|he|she|his|him|her|this|these|those|that)\b/i,
    /\b(the same (idea|trick|thing|rule|reason|pattern|way|story|principle|mistake)|like (this|that)|(this|these|that|those) (story|lesson|picture|case|trick|idea|rule|chain)s?)\b/i,
    /\b(too|either|as well)[.?!]$/i, /^[^.!:]{0,60}\b(first|next|instead|here|now|then|again)\?$/i
  ];
  /** A lesson question that can be read at a glance and stands alone. */
  U.fits = function (s) {
    if (!s || (s.type !== 'choice' && s.type !== 'truefalse') || s.pic || s.ref || s.figure || s.audio || s.predict || s.context || !s.prompt || s.prompt.length > 170 || /!\[|\$\$|\n\s*\n|\|/.test(s.prompt) || LEANS.some(function (r) { return r.test(s.prompt.trim()); })) return false;
    if (s.type === 'truefalse') return true;
    return !(Array.isArray(s.answer) && s.answer.length !== 1) && s.options.length >= 2 && s.options.length <= 4 && s.options.every(function (o) { return String(o).length <= 60 && !/!\[/.test(o); });
  };
  function fromStep(cid, lesson, src) {
    var s = L.resolveStep(src, 0), base = E.base(cid), opts, right;
    if (s.type === 'truefalse') { opts = ['True', 'False']; right = s.answer === true || s.answer === 'true' ? 0 : 1; }
    else {
      var a = Array.isArray(s.answer) ? s.answer[0] : s.answer, order = s.options.map(function (_, i) { return i; }); if (s.shuffle !== false) order = L.shuffle(order);
      opts = order.map(function (i) { return MD.inline(String(s.options[i]), base); }); right = order.indexOf(a);
    }
    if (right < 0 || new Set(opts).size !== opts.length) return null;
    var plain = function (t) { return String(t).toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim(); }, ans = s.type === 'choice' ? plain(s.options[a]) : '';
    var tells = ans && (' ' + plain(lesson.title) + ' ').indexOf(' ' + ans + ' ') >= 0; // a title that names the answer waits for The answers
    return { id: cid + '|' + lesson.id + '|' + src._key, about: tells ? '' : lesson.title, q: MD.render(s.prompt, base), opts: opts, right: right, why: s.explain ? MD.render(s.explain, base) : '', from: lesson.title };
  }
  function fromCard(cid, c) {
    var all = cardsOf(cid), pool = c.box && E.Labels ? E.Labels.near(cid, c, all) : all, opts = L.shuffle(L.lookalikes(c.front, c.back, pool).concat(c.front)), pic = '';
    if (opts.length < 3) return null;
    var img = c.img && (c.box || C()[cid].ask !== 'text' || !c.back);
    if (img) pic = c.box && E.Labels && E.Labels.on(c) ? E.Labels.picture(cid, c, 'dimg') : '<img src="' + esc(E.url(cid, c.img)) + '" alt="">';
    var text = c.back ? L.hideName(c.back, c.front) : ''; if (text.length > 170) text = text.slice(0, 167) + '…';
    return { id: cid + '|card|' + c.id, q: img ? '' : '<p>' + esc(text) + '</p>', pic: pic, opts: opts.map(esc), right: opts.indexOf(c.front), why: c.back ? '<p>' + esc(c.back) + '</p>' : '', from: C()[cid].title };
  }
  /** `want` different questions, spread over whatever was chosen. Lessons are opened a few at a time until there are enough. */
  U.gather = function (src, want, not) {
    var ids = src && C()[src] ? [src] : live(), cards = [], lessons = [];
    ids.forEach(function (id) {
      if (C()[id].deck) cardsOf(id).forEach(function (c) { cards.push([id, c]); });
      else C()[id].units.forEach(function (u) { u.lessons.forEach(function (l) { lessons.push([id, l.id]); }); });
    });
    var share = !lessons.length ? want : Math.min(Math.round(want * 0.35), cards.length), out = [], fresh = function (q) { return q && !(not && not[q.id]); };
    L.shuffle(cards).some(function (x) { var q = fromCard(x[0], x[1]); if (fresh(q)) out.push(q); return out.length >= share; });
    lessons = L.shuffle(lessons);
    function more() {
      if (out.length >= want || !lessons.length) return Promise.resolve(L.shuffle(out));
      return Promise.all(lessons.splice(0, 12).map(function (x) {
        return E.loadLesson(x[0], x[1]).then(function (l) {
          L.shuffle((l.steps || []).filter(U.fits)).slice(0, src ? 4 : 2).forEach(function (s) { try { var q = fromStep(x[0], l, s); if (fresh(q)) out.push(q); } catch (e) { E.reportError(e); } });
        }).catch(function () {});
      })).then(more);
    }
    return more();
  };

  /* ---------- Before the game ---------- */
  function seg(name, vals, now) { return '<div class="dmodes dset" role="group" data-seg="' + name + '">' + vals.map(function (v) { return '<button data-v="' + v[0] + '" aria-pressed="' + (v[0] === now) + '" class="' + (v[0] === now ? 'on' : '') + '">' + esc(v[1]) + '</button>'; }).join('') + '</div>'; }
  U.setup = function (from) {
    var d = set(), src = from || (d.src && C()[d.src] ? d.src : '');
    function short(n) { return n.length > 11 ? n.slice(0, 10) + '…' : n; }
    ui.sheet('<h3>Two players</h3><p class="muted small">Lay the phone between you. First right answer gets the point. A wrong one sits out that question.</p><div class="row dnames"><input class="field" data-n="a" maxlength="14" aria-label="First player" value="' + esc(d.a) + '"><input class="field" data-n="b" maxlength="14" aria-label="Second player" value="' + esc(d.b) + '"></div>' +
      '<div class="kicker">Questions from</div><button class="btn block" data-src></button><div class="kicker">First to</div>' + seg('to', [[5, '5'], [7, '7'], [10, '10']], d.to) + '<div class="kicker">Two seconds ahead</div><div data-headbox></div><p class="muted small dwins"></p><button class="btn primary block" data-start>' + IC.play.replace('<svg', '<svg style="width:18px;height:18px"') + 'Start</button>', function (el) {
      var srcB = el.querySelector('[data-src]'), box = el.querySelector('[data-headbox]');
      function paint() {
        srcB.textContent = srcName(src);
        box.innerHTML = seg('head', [[0, 'Nobody'], [1, short(d.a)], [2, short(d.b)]], d.head);
        var x = d.won[d.a.toLowerCase()] || 0, y = d.won[d.b.toLowerCase()] || 0; el.querySelector('.dwins').textContent = x || y ? 'Games won: ' + d.a + ' ' + x + ', ' + d.b + ' ' + y : '';
      }
      paint();
      el.addEventListener('input', function (e) { var i = e.target; if (i.dataset.n) { d[i.dataset.n] = i.value.trim() || (i.dataset.n === 'a' ? 'Player 1' : 'Player 2'); paint(); } });
      el.addEventListener('click', function (e) {
        var t = e.target.closest('button'); if (!t) return; E.haptic('tap');
        if (t.dataset.v != null) { d[t.parentNode.dataset.seg] = +t.dataset.v; t.parentNode.querySelectorAll('button').forEach(function (b) { var on = b === t; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); return; }
        if (t.dataset.src != null) {
          var ids = live().sort(function (a, b) { return !!C()[b].deck - !!C()[a].deck || C()[a].title.localeCompare(C()[b].title); });
          ui.menu('Questions from', [''].concat(ids).map(function (id) { return { label: srcName(id), icon: !id ? 'dice' : C()[id].deck ? 'cards' : 'library', sel: src === id, go: function () { src = id; paint(); } }; })); return;
        }
        if (t.dataset.start != null) {
          t.disabled = true; if (!from) d.src = src; E.save();
          U.gather(src, d.to * 4).then(function (qs) {
            if (!el.isConnected || !el.classList.contains('on') && !document.body.contains(el)) return;
            if (qs.length < 5) { t.disabled = false; ui.toast('Not enough short questions here. Pick something else.'); return; }
            ui.closeSheet(); start(qs, src);
          });
        }
      });
    });
  };

  /* ---------- The game ---------- */
  var root = null;
  function start(qs, src) {
    var d = set();
    g = { qs: qs, src: src, to: d.to, names: [d.a, d.b], head: d.head, score: [0, 0], at: -1, out: [false, false], open: [false, false], ready: [false, false], phase: 'ready', seen: {}, log: [], timers: [] };
    if (!root) { root = document.createElement('div'); root.id = 'duel'; document.body.appendChild(root); }
    root.innerHTML = half(0) + '<div class="dmid"><button class="iconbtn" data-pause aria-label="Pause">' + '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M9 6v12M15 6v12"/></svg>' + '</button><i></i><button class="btn small" data-skip hidden></button></div>' + half(1);
    document.documentElement.classList.add('dueling'); root.classList.add('on');
    [0, 1].forEach(function (i) { say(i, '<div class="dready"><b>' + esc(g.names[i]) + '</b><button class="btn primary" data-ready="' + i + '">Tap when ready</button>' + (E.atDesk() ? '<span>Keys ' + (i ? '7 8 9 0' : '1 2 3 4') + '</span>' : '') + '</div>'); });
    score();
  }
  function half(i) { return '<section class="dhalf h' + i + '" data-half="' + i + '"><header><span class="dwho"></span><span class="dpips" role="img"></span></header><div class="dbody"></div></section>'; }
  function H(i) { return root.querySelector('.h' + i); }
  function say(i, html) { H(i).querySelector('.dbody').innerHTML = html; }
  function score() {
    [0, 1].forEach(function (i) {
      H(i).querySelector('.dwho').textContent = g.names[i]; var p = '', n = H(i).querySelector('.dpips'); for (var k = 0; k < g.to; k++) p += '<i class="' + (k < g.score[i] ? 'on' : '') + '"></i>';
      n.innerHTML = p; n.setAttribute('aria-label', g.score[i] + ' of ' + g.to + ' points');
    });
  }
  /* Timers stop while the game is paused or the app is hidden, and go on with what was left. */
  function later(ms, f) { var t = { left: ms, f: f, from: Date.now() }; t.id = setTimeout(run, ms); function run() { g && g.timers.splice(g.timers.indexOf(t), 1); f(); } t.run = run; g.timers.push(t); }
  function clear() { if (g) g.timers.splice(0).forEach(function (t) { clearTimeout(t.id); }); }
  function hold(on) {
    if (!g || g.held === on) return; g.held = on;
    g.timers.forEach(function (t) { if (on) { clearTimeout(t.id); t.left = Math.max(50, t.left - (Date.now() - t.from)); } else { t.from = Date.now(); t.id = setTimeout(t.run, t.left); } });
  }
  function next() {
    clear(); g.at++; g.phase = 'ask'; g.out = [false, false]; g.open = [false, false];
    if (g.at >= g.qs.length) { // a long, even game: fetch more, and only then start over
      g.phase = 'wait'; var mine = g; U.gather(g.src, 12, g.seen).then(function (more) { if (g !== mine) return; g.qs = g.qs.concat(more.length ? more : L.shuffle(g.qs)); g.at--; next(); }); return;
    }
    var q = g.qs[g.at]; g.seen[q.id] = 1;
    [0, 1].forEach(function (i) {
      say(i, '<div class="dq">' + (q.about ? '<div class="dqt">' + esc(q.about) + '</div>' : '') + (q.pic ? '<div class="dqp">' + q.pic + '</div>' : '') + (q.q ? '<div class="md">' + q.q + '</div>' : '') + '</div><div class="dopts' + (q.opts.length % 2 === 0 && q.opts.every(function (o) { return o.replace(/<[^>]+>/g, '').length < 17; }) ? ' two' : '') + '">' + q.opts.map(function (o, k) { return '<button class="opt" data-pick="' + k + '" disabled><span>' + o + '</span></button>'; }).join('') + '</div><div class="dsay" aria-live="polite"></div>');
      fit(i); H(i).className = 'dhalf h' + i;
      later(900 + (g.head && g.head - 1 !== i ? 2000 : 0), function () { if (g.phase !== 'ask') return; g.open[i] = true; H(i).querySelectorAll('[data-pick]').forEach(function (b) { b.disabled = false; }); });
    });
    mid('Skip');
  }
  function mid(t) { var b = root.querySelector('[data-skip]'); b.hidden = !t; b.textContent = t || ''; }
  /** Both halves are small: the words shrink until everything fits. */
  function fit(i) {
    var b = H(i).querySelector('.dbody'), f = b.clientWidth > 460 && b.clientHeight > 380 ? 27 : 21;
    do { b.style.setProperty('--df', f + 'px'); f--; } while (f >= 12 && b.scrollHeight > b.clientHeight + 1);
    b.querySelectorAll('img').forEach(function (im) { if (!im.complete) im.onload = function () { if (g && im.isConnected) fit(i); }; });
  }
  function pick(i, k) {
    if (g.phase !== 'ask' || !g.open[i] || g.out[i] || g.held) return;
    var q = g.qs[g.at], b = H(i).querySelectorAll('[data-pick]')[k];
    if (k === q.right) { g.score[i]++; score(); E.haptic('success'); if (E.Fun) E.Fun.sound('correct', g.score[i]); settle(i); return; }
    g.out[i] = true; b.classList.add('wrong'); H(i).classList.add('out'); H(i).querySelectorAll('[data-pick]').forEach(function (x) { x.disabled = true; }); H(i).querySelector('.dsay').textContent = 'Not that one. ' + g.names[1 - i] + ' can still get it.';
    E.haptic('error'); if (E.Fun) E.Fun.sound('wrong'); if (g.out[1 - i]) settle(-1);
  }
  function settle(who) {
    clear(); g.phase = 'shown'; var q = g.qs[g.at]; g.log.push({ q: q, who: who });
    [0, 1].forEach(function (i) {
      H(i).classList.remove('out'); H(i).classList.toggle('won', who === i);
      H(i).querySelectorAll('[data-pick]').forEach(function (b, k) { b.disabled = true; b.classList.toggle('right', k === q.right); });
      H(i).querySelector('.dsay').textContent = who === i ? 'Your point' : who < 0 ? 'Nobody\'s point' : g.names[who] + ' got it';
      if (E.Labels) E.Labels.reveal(H(i));
    });
    if (who >= 0 && g.score[who] >= g.to) { g.phase = 'end'; mid(''); later(1500, function () { over(who); }); return; }
    mid('Next'); later(3200, next);
  }
  function over(w) {
    g.phase = 'over'; var d = set(), k = g.names[w].toLowerCase(); d.won[k] = (d.won[k] || 0) + 1; E.save(); E.haptic('success'); if (E.Fun) E.Fun.sound('promo'); mid('');
    var x = root.querySelector('[data-pause]'); x.innerHTML = IC.close; x.setAttribute('aria-label', 'Close');
    [0, 1].forEach(function (i) {
      H(i).className = 'dhalf h' + i + (i === w ? ' won' : '');
      say(i, '<div class="dready"><b>' + (i === w ? 'You win' : esc(g.names[w]) + ' wins') + '</b><span>' + g.score[i] + ' to ' + g.score[1 - i] + '</span><div class="row"><button class="btn small" data-log>The answers</button><button class="btn primary small" data-again>Play again</button></div></div>');
    });
  }
  function answers() {
    ui.sheet('<h3>The answers</h3><div class="dlog">' + g.log.map(function (x) { return '<div class="dlg"><div class="muted small">' + esc(x.q.from) + '</div>' + (x.q.q ? '<div class="md">' + x.q.q + '</div>' : '') + '<div class="dlga"><div>' + x.q.opts[x.q.right] + '</div><span>' + (x.who < 0 ? '' : esc(g.names[x.who])) + '</span></div>' + (x.q.why ? '<div class="md muted">' + x.q.why + '</div>' : '') + '</div>'; }).join('') + '</div><button class="btn primary block" data-x>Close</button>', function (el) { el.querySelector('[data-x]').onclick = function () { ui.closeSheet(); }; });
  }
  function again() {
    var o = g; clear();
    U.gather(o.src, o.to * 4, o.seen).then(function (qs) { if (g !== o) return; if (qs.length < o.to * 2) return U.gather(o.src, o.to * 4).then(function (all) { if (g === o) start(all, o.src); }); start(qs, o.src); });
  }
  function pause() {
    if (!g || document.querySelector('.sheet.on')) return; if (g.phase === 'over' || g.phase === 'ready') { end(); return; } // nothing to lose yet
    hold(true); var stay = true;
    ui.sheet('<h3>Paused</h3><p class="muted">' + esc(g.names[0]) + ' ' + g.score[0] + ', ' + esc(g.names[1]) + ' ' + g.score[1] + '</p><div class="btnrow"><button class="btn" data-a="end">End</button><button class="btn primary" data-a="on">Go on</button></div>', function (el) {
      el._leave = function () { stay = false; ui.closeSheet(); end(); }; // Back once pauses, Back again leaves
      el._onClose = function () { if (stay) hold(false); };
      el.addEventListener('click', function (e) { var b = e.target.closest('[data-a]'); if (!b) return; E.haptic('tap'); stay = b.dataset.a === 'on'; ui.closeSheet(); if (!stay) end(); });
    }, { center: true });
  }
  function end() { if (!g) return; clear(); g = null; root.classList.remove('on'); root.innerHTML = ''; document.documentElement.classList.remove('dueling'); E.refresh(); }
  U.isOpen = function () { return !!g; }; U.end = end;
  U._game = function () { return g; };

  /* The first finger down wins, so answers count on touch, not on release: two people press at nearly the same moment. */
  document.addEventListener('pointerdown', function (e) {
    if (!g || !root.contains(e.target)) return; var b = e.target.closest('[data-pick]'); if (!b || b.disabled) return;
    e.preventDefault(); pick(+b.closest('[data-half]').dataset.half, +b.dataset.pick);
  }, true);
  document.addEventListener('click', function (e) {
    if (!g || !root.contains(e.target)) return; var t = e.target.closest('button'); if (!t) return;
    if (t.dataset.pick != null) { if (!e.detail && !t.disabled) pick(+t.closest('[data-half]').dataset.half, +t.dataset.pick); return; } // a screen reader or the keyboard
    E.haptic('tap');
    if (t.dataset.ready != null) { var i = +t.dataset.ready; if (g.ready[i]) return; g.ready[i] = true; t.textContent = 'Ready'; t.disabled = true; if (g.ready[0] && g.ready[1]) { g.phase = 'count'; [0, 1].forEach(function (k) { say(k, '<div class="dready"><b>Here it comes</b></div>'); }); later(1100, next); } }
    else if (t.dataset.pause != null) pause();
    else if (t.dataset.skip != null) { if (g.phase === 'ask') settle(-1); else if (g.phase === 'shown') next(); }
    else if (t.dataset.log != null) answers();
    else if (t.dataset.again != null) again();
  });
  /* On a laptop: 1 to 4 on the left, 7 to 0 on the right. */
  addEventListener('keydown', function (e) {
    if (!g || document.querySelector('.sheet.on') || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); pause(); return; }
    var l = '1234'.indexOf(e.key), r = '7890'.indexOf(e.key); if (e.key.length === 1 && (l >= 0 || r >= 0) && !e.repeat) { var i = l >= 0 ? 0 : 1; if (g.phase === 'ready') { var b = root.querySelector('[data-ready="' + i + '"]'); if (b) b.click(); } else if (H(i).querySelectorAll('[data-pick]')[l >= 0 ? l : r]) pick(i, l >= 0 ? l : r); }
    if (e.key !== 'Tab' && e.key !== 'Enter' && e.key !== ' ') e.preventDefault(); e.stopPropagation();
  }, true);
  document.addEventListener('visibilitychange', function () { if (g && document.hidden && g.phase !== 'over' && g.phase !== 'ready') pause(); });
  addEventListener('resize', function () { if (g && /ask|shown|end/.test(g.phase)) [0, 1].forEach(fit); });
  var back = E.back;
  E.back = function () {
    var s = document.querySelector('.sheet.on'); if (g && !s) { pause(); return true; } if (g && s._leave) { s._leave(); return true; }
    return back.apply(this, arguments);
  };

  /* ---------- Where it starts: a deck's games, a course's menu, the end of the Library ---------- */
  E.ACTIONS.duel = function () { E.haptic('tap'); U.setup(); };
  var lib = E.VIEWS.library;
  E.VIEWS.library = function () {
    var html = lib.apply(this, arguments); if (!live().length) return html;
    return html + '<button class="glass card tap quickcard duelcard" data-act="duel"><span class="qicon">' + IC.trophy.replace('<svg', '<svg style="width:20px;height:20px"') + '</span><div class="grow"><div style="font-weight:700">Two players</div><div class="muted small">One phone between you, first right answer wins</div></div></button>';
  };
})();
