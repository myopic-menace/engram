/* Engram lesson, review and practice player. */
(function () {
  'use strict';
  var E = window.Engram, L = window.EngramLogic, MD = window.EngramMD, IC = window.ICON, G = window.EngramGraph, V = window.EngramValidate, CH = window.EngramChem;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var esc = MD.esc;
  var P = E.Player = {};
  var cur = null; // active session
  var MAX_RETRIES = 2;

  var TYPE_LABEL = { scene: '', choice: 'Choose', truefalse: 'True or false', input: 'Answer', match: 'Match the pairs', order: 'Put in order', build: 'Build the answer', cloze: 'Fill the blanks', write: 'Write it', explain: 'In your own words', graph: 'Explore', page: '', text: '', words: 'New words', label: 'Label it', balance: 'Balance the equation', element: 'Periodic table' };

  P.isOpen = function () { return !!cur; };
  P._cur = function () { return cur; };

  /* ---------- Queue entries ---------- */
  // An entry is one thing to show: a lesson step (src = the authored step, step = the concrete variant shown) or a flashcard.
  function isGraded(s) { return V.GRADED.indexOf(s.type) >= 0 && !(s.type === 'element' && !s.answer); }
  P.isGraded = isGraded;
  function mkEntry(src, o) {
    var e = Object.assign({ src: src }, o);
    if (src) {
      try { e.step = L.resolveStep(src, o.vi || 0, null, false, o.vals); delete e.vals; }
      catch (err) { E.reportError(err); e.step = Object.assign({}, src, { _vi: 0 }); }
    }
    return applyEdits(e);
  }
  /** The learner's own edits to a review card (S.edits[srsKey]): wording per variant, explanation, a personal note; front/back for flashcards. */
  function applyEdits(e) {
    var ed = e && e.srsKey && (E.state().edits || {})[e.srsKey]; if (!ed) return e;
    var note = ed.note ? '\n\n> [!note] Your note\n> ' + String(ed.note).replace(/\n/g, '\n> ') : '';
    if (e.step) {
      var v = (ed.byVi || {})[e.step._vi || 0] || {}, st2 = Object.assign({}, e.step);
      var put = function (t) { return e.step._vals ? L.fill(t, e.step._vals) : t; }; // a question with changing numbers is edited as written, {=a} and all
      if (v.prompt != null) { if (st2.type === 'cloze') st2.text = put(v.prompt); else st2.prompt = put(v.prompt); }
      if (v.explain != null) st2.explain = put(v.explain);
      if (note) st2.explain = (st2.explain || '') + note;
      e.step = st2;
    } else if (e.card) {
      var base = e.cardSrc || e.card; e.cardSrc = base;
      e.card = Object.assign({}, base, ed.front != null ? { front: ed.front } : {}, ed.back != null ? { back: ed.back } : {});
      if (note) e.card.back = (e.card.back || '') + note;
    }
    e.edited = true; return e;
  }
  P.applyEdits = applyEdits;
  function again(entry, extra) {
    return mkEntry(entry.src, Object.assign({ base: entry.base, cid: entry.cid, lid: entry.lid, key: entry.key, requeue: entry.requeue, srsKey: entry.srsKey,
      courseTitle: entry.courseTitle, lessonSteps: entry.lessonSteps, card: entry.cardSrc || entry.card, retry: true, vi: entry.step ? (entry.step._vi || 0) + 1 : 0 }, extra));
  }
  function bumpMiss(entry, by) {
    var S = E.state(), k = entry.key; if (!k) return;
    var n = Math.max(0, (S.miss[k] || 0) + by);
    if (n) S.miss[k] = n; else delete S.miss[k];
  }
  function fmtIvl(d) { return d < 1 ? 'today' : d < 30 ? d + 'd' : d < 365 ? Math.round(d / 30) + ' mo' : (d / 365).toFixed(1).replace(/\.0$/, '') + ' y'; }

  /* ---------- Session plumbing ---------- */
  function open(session) {
    if (cur && Date.now() - cur.openedAt < 1000) return; // a double tap on Start opens one session, not two
    if (cur) leave();
    cur = session; session.openedAt = Date.now();
    var el = $('#player');
    el.innerHTML = '<div class="ptop"><button class="iconbtn" data-x aria-label="Close">' + IC.close + '</button><button class="iconbtn" data-prev aria-label="Previous screen" style="visibility:hidden">' + IC.back + '</button><div class="bar"><i style="width:0"></i></div><div class="pcount muted small" style="width:44px;flex:none;text-align:right"></div><button class="iconbtn flagbtn" data-flag aria-label="Flag this question" style="visibility:hidden">' + IC.flag + '</button></div>' +
      '<div class="pbody"></div><div class="pfoot"><button class="btn primary" disabled>Check</button></div><div class="fb"></div>';
    if (session.accent) el.style.setProperty('--ca', E.safeAccent(session.accent)); else el.style.removeProperty('--ca'); // Duskfall: controls keep the one gradient
    clearTimeout(closeTimer); el.classList.remove('out');
    if (!el.classList.contains('on')) opener = document.activeElement;
    el.classList.add('on'); E.ui.inert();
    $('#tabs').classList.add('hide');
    $('[data-x]', el).onclick = function () { E.haptic('tap'); P.requestClose(); };
    $('[data-prev]', el).onclick = function () { E.haptic('tap'); if (P.stepBack()) return; if (canLookBack()) lookBack(); else P.undoLast(); };
    $('[data-flag]', el).onclick = function () {
      E.haptic('tap'); var en = cur && cur.queue[cur.index]; if (!en) return;
      if (cur.kind !== 'lesson' && en.srsKey && E.state().srs[en.srsKey]) { P.cardMenu(); return; } // reviews: the ⋯ menu
      var flag = function () { if (E.Flags) E.Flags.open(en, cur); }, can = canDo(en);
      if (can.look && can.flag) E.ui.menu('', [{ label: 'Look back', icon: 'book', go: lookBack }, { label: E.Flags && E.Flags.has(en) ? 'Flagged · change or remove the flag' : 'Flag this question', icon: 'flag', go: flag }]);
      else if (can.look) lookBack(); else if (can.flag) flag();
    };
    var ot = $('#toast'); if (ot) ot.classList.remove('on'); // a message from the last screen doesn't follow into this one
    if (E.Milestones && E.Milestones.hush) E.Milestones.hush();
    session.lastTouch = Date.now();
    session.timer = setInterval(tick, 1000);
    el.addEventListener('pointerdown', touch, true);
    el.addEventListener('keydown', touch, true);
    showNext();
  }
  ['click', 'keydown', 'input'].forEach(function (t) { $('#player').addEventListener(t, function (e) { if (!cur) { e.stopPropagation(); e.preventDefault(); } }, true); }); // a tap while the player slides away does nothing
  function touch() { if (cur) cur.lastTouch = Date.now(); }
  function tick() {
    if (!cur || document.hidden) return;
    if (Date.now() - cur.lastTouch > 90000) return; // idle: stop counting focus time
    E.day().ms += 1000; cur.ms += 1000;
    var e = cur.queue[cur.index], cs = E.cstat(e && e.cid || cur.cid); if (cs) cs.ms += 1000;
    if (cur.ms % 15000 === 0) { saveResume(); E.save(); }
  }
  var closeTimer = null, opener = null; // opener: what was tapped to get here; the keyboard goes back to it
  function leave() {
    if (E.Pad) E.Pad.close();
    clearInterval(cur.timer);
    if (cur.ctl && cur.ctl.destroy) cur.ctl.destroy();
    window.removeEventListener('message', onPageMessage);
    E.Audio.stop(); E.closeGloss();
    cur = null;
  }
  function close() {
    if (!cur) return;
    leave();
    var el = $('#player');
    $('#tabs').classList.remove('hide');
    E.save(); E.refresh();
    clearTimeout(closeTimer);
    if (E.motionOff()) { el.classList.remove('on'); el.innerHTML = ''; } else el.classList.add('out'); // slides away, showing the screen underneath
    E.ui.inert();
    if (opener && opener.isConnected && opener !== document.body) try { opener.focus({ preventScroll: true }); } catch (e) {}
    opener = null;
    if (!E.motionOff()) closeTimer = setTimeout(function () { el.classList.remove('on', 'out'); el.innerHTML = ''; }, 240);
  }
  /* Going back: earlier screens can be reread and earlier questions retried, but a second try never changes
     scores, accuracy or the review schedule. Forward again returns to where you were. */
  function revisiting() { return !!cur && cur.index < (cur.maxIndex || 0); }
  function canStepBack() { return !!cur && cur.kind === 'lesson' && !cur.finished && !cur.checking && (cur.index > 0 || !!(cur.ctl && cur.ctl.canBack && cur.ctl.canBack())); }
  P.canStepBack = canStepBack;
  /* Picked up halfway: there is no screen before this one, but what was explained earlier can still be opened. */
  function canLookBack() { return !!cur && cur.kind === 'lesson' && !cur.finished && !cur.checking && cur.done > 0 && !canStepBack() && earlierContent(cur.queue[cur.index]).length > 0; }
  P.stepBack = function () {
    if (!canStepBack()) return false;
    if (cur.ctl && cur.ctl.back && cur.ctl.back()) return true; // one step back inside a moving picture
    E.Audio.stop(); E.closeGloss();
    cur.maxIndex = Math.max(cur.maxIndex || 0, cur.index);
    cur.index--;
    cur.goingBack = true;
    showNext();
    return true;
  };
  /* ---------- Undo the last review answer ---------- */
  function clone(x) { return x === undefined ? undefined : JSON.parse(JSON.stringify(x)); }
  function snapshot(entry) {
    var S = E.state(), k = entry.srsKey;
    return { index: cur.index, qlen: cur.queue.length, key: k, item: k ? clone(S.srs[k]) : undefined, day: clone(S.days[E.today()]), dayKey: E.today(),
      cs: S.cstats ? clone(S.cstats[entry.cid]) : undefined, cid: entry.cid, revlen: (S.revlog || []).length, mk: entry.key, miss: entry.key ? S.miss[entry.key] : undefined,
      ctr: { answered: cur.answered, correct: cur.correct, done: cur.done, combo: cur.combo, bestCombo: cur.bestCombo }, fun: clone((S.fun || {}).qday) };
  }
  function canUndo() { return !!cur && cur.kind === 'review' && !!cur.undo && !cur.checking && !cur.finished; }
  P.undoLast = function () {
    if (!canUndo()) return false;
    var u = cur.undo, S = E.state();
    E.Audio.stop(); E.closeGloss();
    if (u.key) { if (u.item) S.srs[u.key] = keepOut(u.item, S.srs[u.key]); else delete S.srs[u.key]; }
    if (u.day) S.days[u.dayKey] = u.day; else delete S.days[u.dayKey];
    if (S.cstats && u.cid) { if (u.cs) S.cstats[u.cid] = u.cs; else delete S.cstats[u.cid]; }
    if (S.revlog) S.revlog.length = Math.min(S.revlog.length, u.revlen);
    if (u.mk) { if (u.miss) S.miss[u.mk] = u.miss; else delete S.miss[u.mk]; }
    Object.keys(u.ctr).forEach(function (k) { cur[k] = u.ctr[k]; });
    if (S.fun) { if (u.fun) S.fun.qday = u.fun; }
    cur.queue.length = u.qlen; cur.index = u.index; cur.undo = null; cur.snapNow = null; cur.goingBack = true;
    E.save(); showNext(); E.ui.toast('Answer undone. Try it again.');
    return true;
  };
  P.canUndo = canUndo;
  /* Held by a flag, or removed: that was decided after the answer, so changing or undoing the answer doesn't change it. */
  function keepOut(it, now) {
    if (now) ['suspended', 'flagHeld', 'removed'].forEach(function (f) { if (now[f]) it[f] = now[f]; else delete it[f]; });
    return it;
  }
  /* A card that was skipped or removed comes back (Undo). Still on the next card: show it again at once. Further on: it comes after the one on screen. */
  function bringBack(idx, en, later) {
    en.gone = false;
    if (cur.index === idx + 1 && !cur.checking) {
      later.forEach(function (p) { cur.queue.splice(p[0], 0, p[1]); });
      cur.index = idx; cur.snapNow = null; cur.goingBack = true; showNext(); return;
    }
    var back = [mkEntry(en.src, Object.assign({}, en, { vi: en.step ? en.step._vi || 0 : 0, card: en.cardSrc || en.card }))].concat(later.map(function (p) { return p[1]; }));
    Array.prototype.splice.apply(cur.queue, [cur.index + 1, 0].concat(back));
    [cur.undo, cur.snapNow].forEach(function (u) { if (u) u.qlen += back.length; });
    setProgress();
  }
  /* ---------- Remove the current card from reviews for good (restorable in Settings) ---------- */
  P.removeCurrent = function (flag) {
    if (!cur) return;
    var shown = cur.checking; // its answer is on screen: it stays there until Continue
    var S = E.state(), en = cur.queue[cur.index], k = en && en.srsKey, it = k && S.srs[k]; if (!it) return;
    var idx = cur.index, later = [];
    for (var i = cur.queue.length - 1; i > idx; i--) if (cur.queue[i].srsKey === k) later.unshift([i, cur.queue.splice(i, 1)[0]]);
    var before = { suspended: it.suspended, removed: it.removed };
    it.suspended = true; it.removed = E.today();
    if (E.Removed) E.Removed.add(en, k);
    if (flag && E.Flags && E.Flags.quick) E.Flags.quick(en, cur, 'unclear', 'Removed from reviews');
    if (!shown) { en.gone = true; cur.index++; cur.snapNow = null; }
    E.haptic('tick'); E.save(); if (!shown) showNext(); else setProgress();
    var session = cur;
    E.ui.actionToast(flag ? 'Removed and flagged' : 'Removed from reviews', 'Undo', function () {
      var x = S.srs[k];
      if (x) {
        if (before.suspended) x.suspended = before.suspended; else delete x.suspended;
        if (before.removed) x.removed = before.removed; else delete x.removed;
      }
      if (E.Removed) E.Removed.drop(k);
      if (flag && E.Flags && E.Flags.unquick) E.Flags.unquick(en);
      if (cur === session && !cur.finished) { if (shown) { later.forEach(function (p) { cur.queue.splice(Math.max(p[0], cur.index + 1), 0, p[1]); }); setProgress(); } else bringBack(idx, en, later); }
      E.save(); E.refresh && E.refresh();
    });
  };
  /* ---------- The ⋯ menu on review cards ---------- */
  P.cardMenu = function () {
    var en = cur && cur.queue[cur.index]; if (!en || !en.srsKey) return;
    if (E.Decks && E.Decks.is(en.cid)) { E.Decks.playerMenu(en); return; }
    var flagged = E.Flags && E.Flags.has(en), hasEdits = !!(E.state().edits || {})[en.srsKey];
    E.ui.menu('This card', [
      { label: 'Edit card', icon: 'edit', go: function () { P.editCurrent(); } },
      hasEdits ? { label: 'Undo my edits', icon: 'reset', go: function () { P.clearEdits(); } } : null,
      { label: flagged ? 'Flagged · change or remove the flag' : 'Flag for fixing', icon: 'flag', go: function () { if (E.Flags) E.Flags.open(en, cur); } },
      cur.checking ? null : { label: 'Skip until tomorrow', icon: 'clock', go: function () { P.buryCurrent(); } }, // already answered
      { label: 'Card info', icon: 'info', go: function () { P.cardInfo(); } },
      { label: 'Delete card', icon: 'trash', danger: true, go: function () { P.removeCurrent(false); } }
    ]);
  };
  /** What the button at the top right offers on this screen. */
  function canDo(en) {
    if (cur.kind !== 'lesson' && en.srsKey && E.state().srs[en.srsKey]) return { menu: true };
    return { look: earlierContent(en).length > 0, flag: !!en.card || !!en.step && isGraded(en.step) };
  }
  P.rerender = function () { rerenderCurrent(); };
  function rerenderCurrent() {
    if (!cur) return;
    var en = cur.queue[cur.index]; if (!en) return;
    var fresh = en.src ? mkEntry(en.src, Object.assign({}, en, { vi: en.step ? en.step._vi || 0 : 0 })) : applyEdits(Object.assign({}, en, { card: en.cardSrc || en.card }));
    cur.queue[cur.index] = fresh;
    if (!cur.checking) showNext(); else E.ui.toast('Saved · you\'ll see it from the next time this card comes up');
  }
  P.editCurrent = function () {
    var en = cur && cur.queue[cur.index]; if (!en || !en.srsKey) return;
    var S = E.state(); S.edits = S.edits || {}; var ed = S.edits[en.srsKey] || {}, vi = en.step ? en.step._vi || 0 : 0, v = (ed.byVi || {})[vi] || {};
    var src = en.src ? L.resolveStep(en.src, vi, null, true) : null, vals = en.step && en.step._vals, card = en.cardSrc || en.card;
    function field(id, label, val, rows, hint) { return '<label class="edf"><span>' + label + '</span><textarea data-ed="' + id + '" rows="' + rows + '">' + MD.esc(val == null ? '' : val) + '</textarea>' + (/[$\\*_]/.test(val || '') || id === 'prompt' || id === 'front' ? '<div class="edprev md" data-pv="' + id + '"></div>' : '') + (hint ? '<small class="muted">' + hint + '</small>' : '') + '</label>'; }
    var html = '<h3>Edit card</h3><p class="muted small" style="margin:0 0 12px">Your changes only affect your copy. Answers stay as they are; flag the card if an answer is wrong.</p>';
    if (src) {
      html += field('prompt', src.type === 'cloze' ? 'Sentence ({{blanks}} are the answers)' : 'Question', v.prompt != null ? v.prompt : (src.type === 'cloze' ? src.text : src.prompt), 3, vals ? 'The numbers change every time. Keep the {=…} parts where a number belongs.' : L.variantCount(en.src) > 1 ? 'This card has several versions; this edits the one showing now.' : '');
      html += field('explain', 'Explanation after answering', v.explain != null ? v.explain : src.explain, 4);
    } else {
      html += field('front', 'Front', ed.front != null ? ed.front : card.front, 3);
      html += field('back', 'Back', ed.back != null ? ed.back : card.back, 4);
    }
    html += field('note', 'Your note', ed.note || '', 3, 'Shown after you answer, every time. A memory hook, a tip, anything.');
    html += '<div class="btnrow"><button class="btn" data-a="x">Cancel</button><button class="btn primary" data-a="save">Save</button></div>';
    E.ui.sheet(html, function (el) {
      function pv(t) { var box = el.querySelector('[data-pv="' + t.dataset.ed + '"]'); if (!box) return; try { box.innerHTML = '<small>Preview</small>' + MD.render((vals ? L.fill(t.value, vals) : t.value).replace(/\{\{([^}]+)\}\}/g, '==$1=='), en.base); } catch (e) { box.textContent = t.value; } }
      el.querySelectorAll('textarea[data-ed]').forEach(function (t) { pv(t); t.addEventListener('input', function () { pv(t); }); });
      el.addEventListener('click', function (e) {
        var b = e.target.closest('[data-a]'); if (!b) return;
        if (b.dataset.a === 'x') { E.ui.closeSheet(); return; }
        var val = function (id) { var t = el.querySelector('[data-ed="' + id + '"]'); return t ? t.value.replace(/\s+$/, '') : null; };
        var out = Object.assign({}, ed);
        if (src) {
          out.byVi = Object.assign({}, ed.byVi || {}); var nv = {};
          var pr = val('prompt'), ex = val('explain'), orig = src.type === 'cloze' ? src.text : src.prompt;
          if (pr && pr !== orig) { if (src.type === 'cloze' && (pr.match(/\{\{[^}]+\}\}/g) || []).join() !== (orig.match(/\{\{[^}]+\}\}/g) || []).join()) { E.ui.toast('Keep the {{blanks}} the same: they are the answers'); return; } nv.prompt = pr; }
          if (ex !== (src.explain || '')) nv.explain = ex;
          if (Object.keys(nv).length) out.byVi[vi] = nv; else delete out.byVi[vi];
          if (!Object.keys(out.byVi).length) delete out.byVi;
        } else {
          var fr = val('front'), bk = val('back');
          if (fr && fr !== card.front) out.front = fr; else delete out.front;
          if (bk && bk !== card.back) out.back = bk; else delete out.back;
        }
        var nt = val('note'); if (nt) out.note = nt; else delete out.note;
        if (Object.keys(out).length) S.edits[en.srsKey] = out; else delete S.edits[en.srsKey];
        E.save(); E.haptic('success'); E.ui.closeSheet(); E.ui.toast('Card updated'); rerenderCurrent();
      });
    });
  };
  P.clearEdits = function () {
    var en = cur && cur.queue[cur.index]; if (!en) return;
    var S = E.state(), old = (S.edits || {})[en.srsKey]; if (!old) return;
    delete S.edits[en.srsKey]; E.save(); rerenderCurrent();
    E.ui.actionToast('Back to the original card', 'Undo', function () { S.edits[en.srsKey] = old; E.save(); if (cur) rerenderCurrent(); });
  };
  /** Skip until tomorrow: due tomorrow, memory untouched, later copies leave this session. */
  P.buryCurrent = function () {
    if (!cur || cur.checking) return;
    var S = E.state(), en = cur.queue[cur.index], k = en && en.srsKey, it = k && S.srs[k]; if (!it) return;
    var idx = cur.index, later = [], oldDue = it.due;
    for (var i = cur.queue.length - 1; i > idx; i--) if (cur.queue[i].srsKey === k) later.unshift([i, cur.queue.splice(i, 1)[0]]);
    var tomorrow = L.addDays(E.today(), 1);
    if (it.due < tomorrow) it.due = tomorrow; // extra practice can show a card that is due much later: that date stays
    en.gone = true; cur.index++; cur.snapNow = null; E.haptic('tick'); E.save(); showNext();
    var session = cur;
    E.ui.actionToast('Skipped until tomorrow', 'Undo', function () {
      if (S.srs[k] === it) it.due = oldDue;
      if (cur === session && !cur.finished) bringBack(idx, en, later);
      E.save();
    });
  };
  P.cardInfo = function () {
    var en = cur && cur.queue[cur.index]; if (!en) return;
    var S = E.state(), it = S.srs[en.srsKey] || {}, today = E.today(), li = en.lid ? E.lessonInfo(en.cid, en.lid) : null;
    var R = L.isNew(it) ? null : Math.round(L.retrievability(it, today) * 100);
    var row = function (a, b) { return '<div class="inforow"><span class="muted">' + a + '</span><b>' + b + '</b></div>'; };
    var fmt = function (k) { if (!k) return '—'; var p = k.split('-'); return new Date(+p[0], +p[1] - 1, +p[2]).toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' }); };
    var html = '<h3>Card info</h3><div class="infolist">' +
      row('Course', MD.esc(en.courseTitle || en.cid)) + (li ? row('Lesson', MD.esc(li.lesson.title)) : '') +
      row('Type', en.card ? 'Flashcard' : ({ input: 'Typed answer', choice: 'Multiple choice', truefalse: 'True or false', match: 'Matching', order: 'Put in order', build: 'Build the answer', cloze: 'Fill the blanks', label: 'Label the picture', balance: 'Balance the equation', element: 'Periodic table', write: 'Handwriting', explain: 'Explain it' }[en.step && en.step.type] || MD.esc((en.step && en.step.type) || ''))) +
      row('Next due', fmt(it.due)) + row('Last reviewed', fmt(it.last)) +
      (R != null ? row('Chance you remember it today', R + '%') : '') +
      (it.s ? row('Memory strength', (it.s >= 30 ? Math.round(it.s / 30) + ' month' + (Math.round(it.s / 30) > 1 ? 's' : '') : Math.max(1, Math.round(it.s)) + ' day' + (Math.round(it.s) > 1 ? 's' : ''))) : '') +
      row('Reviews', it.reps || 0) + row('Times forgotten', it.lapses || 0) +
      ((S.edits || {})[en.srsKey] ? row('Edited by you', 'Yes') : '') + '</div>' +
      '<p class="muted small" style="margin:10px 0 0">Memory strength is roughly how long until your chance of remembering drops to 90%.</p>' +
      '<div class="btnrow"><button class="btn" data-a="x">Close</button>' + (li ? '<button class="btn" data-a="lesson">Open its lesson</button>' : '') + '</div>';
    E.ui.sheet(html, function (el) {
      el.addEventListener('click', function (e) {
        var b = e.target.closest('[data-a]'); if (!b) return; E.ui.closeSheet();
        if (b.dataset.a === 'lesson') { var cid = en.cid, lid = en.lid; P.requestClose(true); setTimeout(function () { E.go('course', cid); setTimeout(function () { var n = document.querySelector('.node[data-lesson="' + lid + '"]'); if (n) n.scrollIntoView({ block: 'center', behavior: 'smooth' }); }, 500); }, 350); }
      });
    });
  };
  P.requestClose = function () {
    if (!cur) return;
    var mid = cur.kind === 'lesson' && !cur.finished && answeredCount() > 0;
    if (mid) P.keepPlace();
    close();
    if (mid) E.ui.toast('Saved your place');
  };
  /** Remember where a lesson was left, so it can be picked up later (also survives the app being closed). */
  /* S.resume is the lesson left last. Opening another one puts it aside in S.places, so each keeps its own place. */
  var MAX_PLACES = 40;
  function putAside(cid, lid) {
    var S = E.state(), r = S.resume, all = S.places = S.places || {}, ks;
    delete all[cid + '|' + lid];
    if (!r || r.cid === cid && r.lid === lid) return;
    all[r.cid + '|' + r.lid] = r;
    ks = Object.keys(all).sort(function (a, b) { return (all[a].ts || 0) - (all[b].ts || 0); });
    while (ks.length > MAX_PLACES) delete all[ks.shift()];
  }
  /** The saved place in a lesson, or null. */
  P.placeIn = function (cid, lid) {
    var S = E.state(), r = S.resume;
    return r && r.cid === cid && r.lid === lid ? r : (S.places || {})[cid + '|' + lid] || null;
  };
  function forgetPlace(cid, lid) {
    var S = E.state();
    if (S.resume && S.resume.cid === cid && S.resume.lid === lid) S.resume = null;
    if (S.places) delete S.places[cid + '|' + lid];
  }
  /* With the answer on screen, that question is already counted: it isn't asked again. */
  function settled() { return cur.settledAt === cur.index && !revisiting() ? 1 : 0; }
  function answeredCount() { return cur.done + settled(); }
  function saveResume() {
    if (!cur || cur.kind !== 'lesson' || cur.finished || answeredCount() < 1) return;
    var m = E.courses()[cur.cid];
    putAside(cur.cid, cur.lesson.id);
    E.state().resume = { cid: cur.cid, lid: cur.lesson.id, ver: (m && m.version) || '', ts: Date.now(),
      rest: cur.queue.slice(Math.max(cur.index, cur.maxIndex || 0) + settled()).map(function (e) { var x = { k: e.src._key, r: e.retry ? 1 : 0, t: e.tries || 0 }; if (e.step && e.step._vals) { x.v = e.step._vi || 0; x.n = e.step._vals; } return x; }),
      done: answeredCount(), answered: cur.answered, correct: cur.correct, ms: cur.ms, first: cur.first };
    if (cur.pool) E.state().resume.pool = { row: cur.pool.row, n: cur.pool.n };
  }
  /* Leaving with something typed but not checked yet: it's there again when the lesson is picked up. */
  P.keepPlace = function () {
    saveResume();
    var r = E.state().resume, box = $('#player .step input.field, #player .step textarea.field'); if (!r || !cur || r.cid !== cur.cid || r.lid !== (cur.lesson || {}).id) return;
    if (box && !box.disabled && box.value.trim() && !cur.checking && !revisiting()) r.typed = box.value; else delete r.typed;
  };
  function setProgress() {
    var ahead = Math.max(cur.index, cur.maxIndex || 0), left = cur.queue.length - ahead, total = cur.done + left + (poolOpen() ? Math.max(0, cur.pool.need - cur.pool.row - (inPool() ? 1 : 0)) : 0);
    var at = cur.done - (ahead - cur.index); // when looking back, the bar steps back too
    $('#player .ptop .bar > i').style.width = (total ? Math.max(0, at) / total * 100 : 0) + '%';
    $('#player .ptop .bar').classList.toggle('near', !!total && at / total >= 0.8);
    $('#player .pcount').textContent = cur.kind === 'lesson' ? '' : Math.min(cur.index + 1, cur.queue.length) + '/' + cur.queue.length;
    $('#player .pcount').style.width = cur.kind === 'lesson' ? '0px' : '44px'; // fixed for the whole session, so the bar never changes length
  }
  function tooSoon() { return !!cur && Date.now() - (cur.shownAt || 0) < 300; }
  function footer(label, enabled, onClick, hide) {
    var b = $('#player .pfoot .btn');
    b.textContent = label; b.disabled = !enabled;
    // a double tap must not skip the step that just appeared
    b.onclick = onClick ? function (e) { if (!tooSoon()) onClick(e); } : null;
    $('#player .pfoot').style.display = hide ? 'none' : '';
  }

  /* "When I've got it": a lesson can end with a pool of extra questions, asked until enough in a row are right
     (course: "finish": { "inARow": 3 } and "pool": true on the questions). */
  function poolOpen() { return !!cur && !!cur.pool && cur.pool.row < cur.pool.need && cur.pool.n < cur.pool.max; }
  function inPool() { var e = cur && cur.queue[cur.index]; return !!(e && e.pool); }
  function nextPool() {
    var pl = cur.pool, i = pl.n % pl.items.length, lap = Math.floor(pl.n / pl.items.length);
    cur.queue.push(pl.make(pl.items[i], lap ? { pool: true, retry: true, vi: lap } : { pool: true }));
  }

  function showNext() {
    cur.shownAt = Date.now(); if (E.Pad) E.Pad.close();
    while (cur.queue[cur.index] && cur.queue[cur.index].gone) cur.index++; // skipped or removed, and then an earlier answer was undone
    var oldStop = $('#player .cpstop'); if (oldStop) oldStop.remove();
    cur.hintUsed = false;
    setProgress();
    if (cur.ctl && cur.ctl.destroy) cur.ctl.destroy();
    cur.ctl = null;
    window.removeEventListener('message', onPageMessage);
    var body = $('#player .pbody');
    body.className = 'pbody'; body.style.paddingBottom = '';
    body.scrollTop = 0;
    if (cur.index >= cur.queue.length && poolOpen()) { nextPool(); setProgress(); }
    if (cur.index >= cur.queue.length) return finish();
    var entry = cur.queue[cur.index];
    if (cur.kind === 'review') {
      if (cur.snapNow && cur.snapNow.graded && cur.snapNow.index !== cur.index) cur.undo = cur.snapNow;
      cur.snapNow = snapshot(entry);
    }
    var pv = $('#player [data-prev]'); pv.style.visibility = canStepBack() || canLookBack() || canUndo() ? '' : 'hidden';
    pv.setAttribute('aria-label', canStepBack() ? 'Previous screen' : canLookBack() ? 'Earlier in this lesson' : 'Undo last answer'); var wantUndo = !canStepBack() && canUndo(); if (pv.classList.contains('undo') !== wantUndo) { pv.classList.toggle('undo', wantUndo); pv.innerHTML = wantUndo ? IC.undo : IC.back; }
    var fl = $('#player [data-flag]'); if (fl) {
      // one button: a menu when there is more than one thing behind it, else that thing itself
      var can = canDo(entry), m = can.menu ? 'menu' : can.look && can.flag ? 'more' : can.look ? 'look' : 'flag', flagged = !!(E.Flags && E.Flags.has(entry));
      fl.style.visibility = can.menu || can.look || can.flag ? '' : 'hidden';
      if (fl.dataset.mode !== m) { fl.dataset.mode = m; fl.innerHTML = m === 'look' ? IC.book : m === 'flag' ? IC.flag : IC.more; fl.setAttribute('aria-label', { menu: 'Card options', more: 'Question options', look: 'Look back', flag: 'Flag this question' }[m]); }
      fl.classList.toggle('on', m === 'flag' && flagged); fl.classList.toggle('flagdot', (m === 'menu' || m === 'more') && flagged);
    }
    var wrap = document.createElement('div'); wrap.className = 'step' + (cur.goingBack ? ' back' : '');
    cur.goingBack = false;
    body.innerHTML = ''; body.appendChild(wrap);
    try {
      cur.ctl = renderEntry(entry, wrap, body);
    } catch (e) {
      E.reportError(e);
      wrap.innerHTML = '<div class="err">This step could not be shown: ' + esc(e.message) + '</div>';
      cur.ctl = { graded: false };
    }
    var c = cur.ctl;
    if (c.custom) return; // controller drives the footer itself
    if (c.graded) {
      footer('Check', c.ready ? c.ready() : false, function () { doCheck(entry); });
      c.onReady = function (ok) { if (!cur || cur.ctl !== c || cur.checking) return; footer('Check', ok, function () { doCheck(entry); }); };
    } else {
      footer(entry.continueLabel || 'Continue', true, function () { E.haptic('tap'); advance(); });
    }
  }

  function doCheck(entry) {
    var c = cur.ctl;
    if (!c || cur.checking) return;
    var r = c.check();
    if (!r) return;
    cur.checking = true; if (E.Pad) E.Pad.close();
    record(entry, r.correct);
    showFeedback(entry, r);
  }

  /** Book-keeping for one answer. grade (optional): 1 Again, 2 Hard, 3 Good, 4 Easy. */
  function record(entry, correct, grade) {
    var s = entry.step || {}, d = E.day();
    cur.answeredAny = true;
    if (revisiting()) { E.haptic(correct ? 'success' : 'error'); return; } // a second look at an earlier screen: practice only
    cur.settledAt = cur.index;
    if (s.predict) { E.haptic(correct ? 'success' : 'tap'); return; } // a guess before being taught: never counted
    if (!entry.retry) {
      d.answered++; if (correct) d.correct++; cur.answered++; if (correct) cur.correct++;
      var cs = E.cstat(entry.cid); if (cs) { cs.a++; if (correct) cs.c++; }
    }
    grade = grade || (correct ? (cur.hintUsed ? 2 : 3) : 1);
    if (cur.kind === 'lesson') {
      if (!entry.retry) { cur.first[entry.src._key] = grade; if (!correct) bumpMiss(entry, 1); }
      // missed questions come back at the end, at most twice, as a different variant when there is one
      if (entry.pool && cur.pool) { cur.pool.n++; cur.pool.row = correct ? cur.pool.row + 1 : 0; }
      if (!correct && entry.requeue !== false && !entry.pool && (entry.tries || 0) < MAX_RETRIES) cur.queue.push(again(entry, { tries: (entry.tries || 0) + 1 }));
    } else if (cur.kind === 'review') {
      gradeSrs(entry, grade);
      if (cur.snapNow && cur.snapNow.index === cur.index) cur.snapNow.graded = true;
    } else if (cur.kind === 'practice') {
      bumpMiss(entry, correct ? -1 : 1);
      if (!correct && !entry.retry) cur.queue.push(again(entry, { tries: 1 }));
    }
    E.haptic(correct ? 'success' : 'error');
    if (E.Fun) E.Fun.answered(correct, cur);
    E.save();
  }
  function gradeSrs(entry, grade) {
    var S = E.state(), today = E.today(), it = S.srs[entry.srsKey], d = E.day();
    if (!it) return;
    if (entry.retry) { // second look in the same session: once recalled, it leaves for a day or more
      if (grade >= 2 && it.due <= today) S.srs[entry.srsKey] = L.graduate(it, today);
      return;
    }
    entry._prev = it;
    d.reviews++;
    var csr = E.cstat(entry.cid); if (csr) csr.rv++;
    entry._logi = E.logReview(entry.srsKey, grade);
    if (!L.isNew(it)) { d.rv = (d.rv || 0) + 1; if (grade >= 2) d.rvOk = (d.rvOk || 0) + 1; }
    applyGrade(entry, grade);
    if (grade >= 3) bumpMiss(entry, -1);
    if (grade === 1) { bumpMiss(entry, 1); cur.queue.push(again(entry, { tries: 1 })); }
  }
  function applyGrade(entry, grade) {
    var S = E.state(), it = keepOut(L.review(entry._prev, grade, E.today(), S.settings.retention), S.srs[entry.srsKey]);
    if (entry.step && entry.step._vi != null) it.v = entry.step._vi;
    S.srs[entry.srsKey] = it; entry._grade = grade;
    if (entry._logi != null && S.revlog[entry._logi]) S.revlog[entry._logi][2] = grade;
  }

  function showFeedback(entry, r) {
    var fb = $('#player .fb'), s = entry.step, S = E.state();
    if (entry.pool && cur.pool) document.querySelectorAll('#player .inrow i').forEach(function (d, i) { d.className = i < cur.pool.row ? 'on' : ''; });
    var praise = ['Nice!', 'Correct!', 'Exactly.', 'Nailed it.', 'Great work!', 'Spot on.'];
    var title = r.correct ? praise[Math.floor(Math.random() * praise.length)] : (entry.retry ? 'Still not quite' : 'Not quite');
    if (s.predict) title = r.correct ? 'Good instinct!' : 'Good guess. Here\'s the catch';
    // "Show what I did": the picture plays out the answer that was picked, then what really happens
    var pic = cur.ctl && cur.ctl.pic, mine = pic && !r.correct && s.shows && s.shows[r.picked];
    if (pic) { $('#player .pbody').scrollTop = 0; if (mine) pic.show(mine.set, 'Your answer', 'mine'); else if (s.after) pic.show(s.after, r.correct ? '' : 'What really happens', ''); }
    // with a picture on top the choices are below the panel, so it says which one was right
    if (!r.correct && pic && s.type === 'choice') r.answer = [].concat(s.answer).map(function (i) { return MD.inline(s.options[i], entry.base); }).join(', ');
    var right = !r.correct && r.answer ? '<div class="correct">Answer: <b>' + r.answer + '</b></div>' : '';
    var html = '<div class="fbh">' + (r.correct ? IC.checkCircle : s.predict ? IC.bulb : IC.xCircle) + title + '</div>';
    if (!mine) html += right;
    if (mine) html += '<div class="md note">' + MD.render(mine.note, entry.base) + '</div>';
    else if (!r.correct && r.note) html += '<div class="md note">' + MD.render(r.note, entry.base) + '</div>';
    if (s.explain) html += '<div class="md fbx"' + (mine ? ' hidden' : '') + '>' + (mine ? right : '') + MD.render(s.explain, entry.base) + '</div>';
    if (s._audioAfter) html += '<div class="saud" style="margin:-4px 0 12px">' + E.Audio.html(s._audioAfter, entry.cid) + '</div>';
    else if (!r.correct && cur.kind === 'lesson' && entry.requeue !== false && (entry.tries || 0) < MAX_RETRIES && !entry.pool && !revisiting()) html += '<div class="md"><p>You\'ll see this one again at the end.</p></div>';
    if (revisiting()) html += '<div class="md small-note"><p>Second look: this one doesn\'t count toward your score or reviews.</p></div>';
    var it = entry.srsKey ? S.srs[entry.srsKey] : null;
    if (!r.correct && cur.kind === 'review' && it && (it.lapses || 0) >= 3 && entry.lid) {
      var info = E.lessonInfo(entry.cid, entry.lid);
      if (info) html += '<div class="md small-note"><p>This one keeps slipping. Redoing <b>' + esc(info.lesson.title) + '</b> may help more than drilling it.</p></div>';
    }
    // optional confidence tap: changes how soon the item comes back
    var chips = cur.kind === 'review' && r.correct && entry._prev && !entry.retry;
    if (chips) {
      var plan = L.plan(entry._prev, E.today(), S.settings.retention);
      html += '<div class="conf">' + [[2, 'Unsure'], [3, 'Got it'], [4, 'Easy']].map(function (g) {
        return '<button class="chipbtn' + (entry._grade === g[0] ? ' on' : '') + '" data-conf="' + g[0] + '">' + g[1] + '<small>' + fmtIvl(plan[g[0]].ivl) + '</small></button>';
      }).join('') + '</div>';
    }
    html += '<button class="btn primary block">' + (mine ? 'See what really happens' : 'Continue') + '</button>';
    fb.innerHTML = html;
    var fx = $('.fbx', fb); if (fx && s.gloss !== false) E.Vocab.gloss(fx, entry.cid);
    fb.className = 'fb' + (s.predict && !r.correct ? ' neutral' : r.correct ? '' : ' bad');
    requestAnimationFrame(function () { fb.classList.add('on'); });
    roomAbove(fb, !pic);
    $('#player .pfoot').style.visibility = 'hidden';
    fb.onclick = !chips ? null : function (e) { // one handler at a time: the panel is shared by every question
      var b = e.target.closest('[data-conf]'); if (!b) return;
      applyGrade(entry, +b.dataset.conf); E.haptic('tick'); E.save();
      fb.querySelectorAll('[data-conf]').forEach(function (x) { x.classList.toggle('on', x === b); });
    };
    var fbAt = Date.now();
    $('.btn.primary', fb).onclick = function () {
      if (Date.now() - fbAt < 300) return;
      E.haptic('tap');
      if (mine) { // second half: the same picture, done right
        mine = null; fbAt = Date.now(); pic.show(s.after || {}, 'What really happens', '');
        $('.fbh', fb).textContent = 'What really happens'; var nt = $('.note', fb); if (nt) nt.remove(); if ($('.fbx', fb)) $('.fbx', fb).hidden = false;
        roomAbove(fb, false);
        fb.classList.remove('bad'); $('.btn.primary', fb).textContent = 'Continue'; return;
      }
      fb.classList.remove('on');
      $('#player .pfoot').style.visibility = '';
      cur.checking = false;
      advance();
    };
  }
  /* The panel lies over the end of the question: the question gets that much more room to scroll,
     and the right answer (or what was typed) comes out from behind it by itself. */
  function roomAbove(fb, show) {
    var b = $('#player .pbody'); if (!b || b.classList.contains('page-full')) return;
    var top = innerHeight - fb.offsetHeight; b.style.paddingBottom = Math.max(24, Math.ceil(b.getBoundingClientRect().bottom - top) + 20) + 'px';
    var at = show && ($('.opt.right', b) || $('input.field, input[type=text], input', b)); if (!at) return;
    setTimeout(function () { // once the new room is laid out
      if (!at.isConnected || !fb.classList.contains('on')) return;
      var hid = at.getBoundingClientRect().bottom + 14 - top; if (hid > 0) b.scrollBy({ top: hid, behavior: E.motionOff() ? 'auto' : 'smooth' });
    }, 80);
  }
  function advance() {
    E.Audio.stop(); E.closeGloss();
    var again = revisiting();
    if (!again) { E.day().steps++; cur.done++; cur.sinceCp = (cur.sinceCp || 0) + 1; }
    cur.index++;
    saveResume();
    if (!again && checkpointDue()) return showCheckpoint();
    showNext();
  }
  /* Checkpoints: natural stopping points inside a lesson. Authors mark them with "checkpoint": true on the step
     that starts a new chunk; lessons without any get one every few screens (Settings → Checkpoints). */
  function checkpointDue() {
    if (!cur || cur.kind !== 'lesson' || cur.index >= cur.queue.length) return false;
    var next = cur.queue[cur.index], steps = cur.lesson.steps || [];
    if (next.retry) return false; // the end-of-lesson retries are one short chunk
    if (steps.some(function (x) { return x && x.checkpoint; })) return !!(next.src && next.src.checkpoint) && cur.sinceCp > 0;
    var every = E.state().settings.checkpointEvery;
    if (!every) return false;
    var left = cur.queue.length - cur.index;
    return cur.sinceCp >= every && left >= 2; // never just before the last screen
  }
  function showCheckpoint() {
    cur.sinceCp = 0; cur.shownAt = Date.now();
    setProgress();
    $('#player [data-prev]').style.visibility = 'hidden'; $('#player [data-flag]').style.visibility = 'hidden';
    var body = $('#player .pbody'), left = cur.queue.length - cur.index, total = cur.done + left;
    body.className = 'pbody'; body.style.paddingBottom = ''; body.scrollTop = 0;
    body.innerHTML = '<div class="done-wrap step cpwrap"><div class="ring" style="width:120px;height:120px">' + E.ui.ring(cur.done / total, 120, 10) + '<div class="val" style="font-size:22px">' + cur.done + '/' + total + '</div></div>' +
      '<h2>Checkpoint</h2><p>Good place to pause. If you stop here, your place is saved and you\'ll pick up right after this.</p><div class="muted small">About ' + Math.max(1, Math.round(left * 0.5)) + ' min left in this lesson</div></div>';
    E.haptic('tick');
    footer('Keep going', true, function () { E.haptic('tap'); showNext(); });
    var stop = document.createElement('button'); stop.className = 'btn ghost cpstop'; stop.textContent = 'Stop here';
    stop.style.cssText = 'width:100%;max-width:640px;display:flex;margin:10px auto 0';
    stop.onclick = function () { if (tooSoon()) return; E.haptic('tap'); saveResume(); close(); E.ui.toast('Saved. Pick up any time from Today.'); };
    $('#player .pfoot').appendChild(stop);
  }

  /* ---------- Step renderers ---------- */
  function renderEntry(entry, wrap, body) {
    if (entry.card) return renderCard(entry, wrap);
    var s = entry.step, base = entry.base;
    var kind = { choice: 1, truefalse: 1, input: 1 }[s.type] ? '' : TYPE_LABEL[s.type] || ''; // answers to pick and a box to type in speak for themselves
    var label = s.label || (s.predict ? 'Take a guess' : kind);
    if (entry.retry) label = 'Try again' + (kind ? ' · ' + kind : '');
    else if (cur.kind === 'review') label = 'Review · ' + entry.courseTitle;
    else if (cur.kind === 'practice') label = (cur.mastery ? 'Mastery' : cur.quick ? 'Quick practice' : 'Weak spot') + ' · ' + entry.courseTitle;
    var head = label ? '<div class="qtype">' + esc(label) + '</div>' : '';
    // away from its lesson, a question like "So should you walk out?" needs to say what it's about
    var from = cur.kind !== 'lesson' && entry.lid ? E.lessonInfo(entry.cid, entry.lid) : null;
    if (from) head += '<div class="qfrom">' + esc(from.lesson.title) + '</div>';
    if (entry.pool && cur.pool) { var got = ''; for (var gi = 0; gi < cur.pool.need; gi++) got += '<i class="' + (gi < cur.pool.row ? 'on' : '') + '"></i>'; head = '<div class="inrow" role="img" aria-label="' + cur.pool.row + ' of ' + cur.pool.need + ' right in a row"><span>' + cur.pool.need + ' in a row and you\'ve got it</span>' + got + '</div>'; }
    var prompt = (s._wordPrompt ? '<div class="vprompt">' + s._wordPrompt + '</div>' : '') + (s.prompt ? '<div class="prompt">' + MD.render(s.prompt, base) + '</div>' : '');
    var audio = s.audio ? '<div class="saud">' + E.Audio.html(s.audio, entry.cid, { big: !s.prompt || s.type === 'choice' && s.label === 'Listen' }) + '</div>' : '';
    var hint = s.hint ? '<button class="hintbtn">' + IC.bulb.replace('<svg', '<svg style="width:18px;height:18px"') + 'Hint</button><div class="hint md" style="display:none">' + MD.render(s.hint, base) + '</div>' : '';
    var fn = R[s.type];
    if (!fn) throw new Error('Unknown step type "' + s.type + '"');
    var hasCtx = s.type !== 'graph' && s.type !== 'text' && s.type !== 'page' && (s.ref || s.figure || s.pic);
    wrap.innerHTML = head + (hasCtx ? '<div class="sctx"></div>' : '') + audio + prompt + '<div class="sbody"></div>' + hint;
    if (s.audio && s.autoplay !== false && (s.autoplay || s.type !== 'text')) setTimeout(function () { if (cur && cur.queue[cur.index] === entry) E.Audio.play(s.audio, entry.cid); }, 350);
    if (E.Pad) E.Pad.offer(entry, wrap);
    var hb = s.hint && $('.hintbtn', wrap);
    if (hb) hb.onclick = function () { $('.hint', wrap).style.display = ''; hb.style.display = 'none'; cur.hintUsed = true; E.haptic('tap'); };
    var ctxDestroy = hasCtx ? renderContext(s, $('.sctx', wrap), entry) : null;
    var c = fn(s, $('.sbody', wrap), base, entry, body);
    if (ctxDestroy) { if (ctxDestroy.pic) c.pic = ctxDestroy.pic; var d0 = c.destroy; c.destroy = function () { ctxDestroy(); if (d0) d0(); }; }
    // tap-to-gloss course vocabulary: on by default in teaching steps, off in questions (it would give answers away)
    var teaching = s.type === 'text' || s.type === 'words' || s.type === 'graph';
    if (s.gloss === true || (teaching && s.gloss !== false)) E.Vocab.gloss(wrap, entry.cid);
    return c;
  }
  function lessonStepsFor(entry) {
    if (entry.lessonSteps) return entry.lessonSteps;
    return cur && cur.lesson ? cur.lesson.steps : [];
  }
  /* A question can carry its own figure, or re-show an earlier step (ref), so it stands alone in reviews too. */
  function renderContext(s, host, entry) {
    var spec = null, md = null;
    if (s.pic) { // a frame of an earlier picture, or one made for this question
      var ps = s.pic.items ? s.pic : lessonStepsFor(entry).filter(function (x) { return x && x.id === s.pic.scene; })[0];
      if (!ps) return null;
      var sc = E.Scene.mount(host, ps, { frame: s.pic.frame || 0, set: s.pic.set }), off = function () { sc.destroy(); };
      off.pic = sc; return off;
    }
    if (s.figure) spec = s.figure;
    else if (s.ref) {
      var src = lessonStepsFor(entry).filter(function (x) { return x && x.id === s.ref; })[0];
      if (src && src.type === 'graph') spec = src;
      else if (src && src.type === 'text') md = src.md;
    }
    if (spec) {
      spec = Object.assign({}, spec); delete spec.goal;
      if (s.ref && !s.figure) spec.md = null;
      host.innerHTML = '<div class="ctxlabel">' + (s.figure ? '' : 'From earlier. You can still move it.') + '</div>';
      var g = G.mount(host, spec, { base: entry.base });
      return g.destroy;
    }
    if (md) host.innerHTML = '<details class="ctxtext glass"><summary>From earlier</summary><div class="md">' + MD.render(md, entry.base) + '</div></details>';
    return null;
  }
  function earlierContent(entry) {
    if (!cur || cur.kind !== 'lesson' || !entry || !entry.src) return [];
    var steps = cur.lesson.steps || [], idx = steps.indexOf(entry.src);
    if (idx < 0 || entry.retry) idx = steps.length;
    return steps.slice(0, idx).filter(function (x) { return x && (x.type === 'text' || x.type === 'graph' || x.type === 'scene'); });
  }
  function lookBack() {
    var entry = cur.queue[cur.index], items = earlierContent(entry), base = entry.base;
    var sh = E.ui.sheet('<h3>Earlier in this lesson</h3><div class="lbwrap"></div><div class="btnrow"><button class="btn primary" data-x>Back to the lesson</button></div>', function (el) {
      $('[data-x]', el).onclick = function () { E.ui.closeSheet(); };
    });
    var host = $('.lbwrap', sh), destroys = [];
    sh._onClose = function () { destroys.forEach(function (d) { if (d) d(); }); };
    items.forEach(function (st) {
      var box = document.createElement('div'); box.className = 'lbitem';
      host.appendChild(box);
      if (st.type === 'text') box.innerHTML = '<div class="md">' + MD.render(st.md, base) + '</div>';
      else if (st.type === 'scene') { var sc = E.Scene.mount(box, st, { frame: 99 }); destroys.push(sc.destroy); box.insertAdjacentHTML('beforeend', st.frames.map(function (f) { return E.Scene.words(f, base); }).join('')); }
      else { var spec = Object.assign({}, st); delete spec.goal; destroys.push(G.mount(box, spec, { base: base }).destroy); }
    });
    setTimeout(function () { var last = host.lastElementChild; if (last) last.scrollIntoView({ block: 'start' }); }, 380);
  }
  function ctl(graded) {
    var c = { graded: graded };
    c.changed = function () { if (c.onReady) c.onReady(c.ready()); };
    return c;
  }
  var R = {};
  R.text = function (s, el, base) {
    el.innerHTML = '<div class="md">' + MD.render(s.md, base) + '</div>';
    return ctl(false);
  };
  /* A picture that explains itself: Next moves it on, and the words under it change with it. */
  R.scene = function (s, el, base) {
    var c = ctl(false), k = 0, n = s.frames.length; c.custom = true;
    el.classList.add('scn');
    el.innerHTML = (s.title ? '<h2 class="sch">' + MD.inline(s.title, base) + '</h2>' : '') + '<div class="scp"></div>' + (n > 1 ? '<div class="scdots" aria-hidden="true">' + s.frames.map(function () { return '<i></i>'; }).join('') + '</div>' : '') + '<div class="scw" aria-live="polite"></div>';
    var pic = E.Scene.mount($('.scp', el), s), w = $('.scw', el);
    var body = $('#player .pbody');
    /* Words that go on below the edge fade out there, so a sentence cut in half doesn't look like the end. */
    function more() { if (el.isConnected) body.classList.toggle('more', body.scrollHeight - body.clientHeight - body.scrollTop > 6); }
    function show(move) {
      if (move) { pic.go(k); body.scrollTop = 0; }
      w.innerHTML = '<div class="scf">' + E.Scene.words(s.frames[k], base) + '</div>';
      el.querySelectorAll('.scdots i').forEach(function (d, i) { d.className = i <= k ? 'on' : ''; });
      footer(k < n - 1 ? 'Next' : 'Continue', true, function () { E.haptic('tap'); if (k < n - 1) { k++; cur.shownAt = Date.now(); show(true); prevBtn(); } else advance(); });
      more();
    }
    function prevBtn() { $('#player [data-prev]').style.visibility = canStepBack() || canLookBack() ? '' : 'hidden'; }
    c.back = function () { if (!k) return false; k--; show(true); prevBtn(); return true; };
    c.canBack = function () { return k > 0; };
    /* The words matter as much as the picture: it shrinks until the longest of them fits above the button. */
    function fit() {
      var svg = $('svg', el), foot = $('#player .pfoot'); if (!svg || !el.isConnected) return;
      svg.style.maxHeight = ''; w.style.minHeight = '';
      var now = w.innerHTML, most = 0; w.style.minHeight = '0';
      s.frames.forEach(function (f) { w.innerHTML = '<div>' + E.Scene.words(f, base) + '</div>'; most = Math.max(most, w.offsetHeight); });
      w.innerHTML = now; w.style.minHeight = '';
      if (getComputedStyle(el).display === 'grid') return; // side by side
      var over = w.getBoundingClientRect().top + $('#player .pbody').scrollTop + most + 8 - foot.getBoundingClientRect().top;
      if (over > 0) svg.style.maxHeight = Math.max(120, svg.getBoundingClientRect().height - over) + 'px';
    }
    function refit() { fit(); more(); }
    addEventListener('resize', refit); body.addEventListener('scroll', more, { passive: true });
    c.destroy = function () { removeEventListener('resize', refit); body.removeEventListener('scroll', more); body.classList.remove('more'); pic.destroy(); };
    show(false); refit(); setTimeout(more, 400);
    return c;
  };
  R.choice = function (s, el, base) {
    var multi = Array.isArray(s.answer) && s.answer.length !== 1;
    var answers = Array.isArray(s.answer) ? s.answer : [s.answer];
    var order = s.options.map(function (_, i) { return i; });
    if (s.shuffle !== false) order = L.shuffle(order);
    var sel = [];
    el.innerHTML = (multi ? '<div class="muted small" style="margin:-10px 0 14px">Select all that apply</div>' : '') + '<div class="opts">' + order.map(function (oi, n) {
      return '<button class="opt" data-o="' + oi + '"><span class="key">' + (n + 1) + '</span><span class="grow md" style="font-size:inherit">' + MD.inline(s.options[oi], base) + '</span></button>';
    }).join('') + '</div>';
    var c = ctl(true);
    el.addEventListener('click', function (e) {
      var b = e.target.closest('[data-o]'); if (!b || cur.checking) return;
      var o = +b.dataset.o;
      E.haptic('tick');
      if (multi) { var i = sel.indexOf(o); if (i >= 0) sel.splice(i, 1); else sel.push(o); }
      else sel = [o];
      el.querySelectorAll('.opt').forEach(function (x) { x.classList.toggle('sel', sel.indexOf(+x.dataset.o) >= 0); });
      c.changed();
    });
    c.ready = function () { return sel.length > 0; };
    c.check = function () {
      var ok = sel.length === answers.length && sel.every(function (x) { return answers.indexOf(x) >= 0; });
      el.querySelectorAll('.opt').forEach(function (x) {
        var o = +x.dataset.o; x.classList.remove('sel');
        if (answers.indexOf(o) >= 0) x.classList.add('right'); else if (sel.indexOf(o) >= 0) x.classList.add('wrong');
      });
      // feedback written for the specific wrong option that was picked
      var note = null;
      if (!ok && Array.isArray(s.feedback)) {
        var wrong = sel.filter(function (x) { return answers.indexOf(x) < 0 && s.feedback[x]; })[0];
        if (wrong != null) note = s.feedback[wrong];
      }
      return { correct: ok, note: note, picked: sel[0] };
    };
    return c;
  };
  R.truefalse = function (s, el) {
    var sel = null;
    el.innerHTML = '<div class="tf"><button class="opt" data-v="1">True</button><button class="opt" data-v="0">False</button></div>';
    var c = ctl(true);
    el.addEventListener('click', function (e) {
      var b = e.target.closest('[data-v]'); if (!b || cur.checking) return;
      sel = b.dataset.v === '1'; E.haptic('tick');
      el.querySelectorAll('.opt').forEach(function (x) { x.classList.toggle('sel', x === b); });
      c.changed();
    });
    c.ready = function () { return sel !== null; };
    c.check = function () {
      var ok = sel === s.answer;
      el.querySelectorAll('.opt').forEach(function (x) {
        var v = x.dataset.v === '1'; x.classList.remove('sel');
        if (v === s.answer) x.classList.add('right'); else if (v === sel) x.classList.add('wrong');
      });
      return { correct: ok, answer: ok ? null : (s.answer ? 'True' : 'False'), picked: String(sel) };
    };
    return c;
  };
  R.input = function (s, el, base) {
    if (s.math) return mathInput(s, el, base);
    var numeric = typeof s.answer === 'number' || s.numeric;
    el.innerHTML = '<div class="row"><input class="field grow" autocomplete="off" autocapitalize="off" spellcheck="false" ' + (numeric ? 'inputmode="decimal"' : '') + ' placeholder="' + esc(s.placeholder || (numeric ? 'Number' : 'Your answer')) + '">' +
      (numeric ? '<button class="iconbtn pm" type="button" aria-label="Plus or minus">±</button>' : '') + (s.unit ? '<span class="muted" style="font-weight:600">' + MD.inline(s.unit, base) + '</span>' : '') + '</div>';
    var inp = $('input', el), c = ctl(true), pm = $('.pm', el);
    if (pm) pm.onclick = function () {
      if (cur.checking) return;
      var v = inp.value.trim(); inp.value = /^[-−]/.test(v) ? v.slice(1) : '-' + v; E.haptic('tick'); c.changed();
    };
    inp.addEventListener('input', function () { c.changed(); });
    inp.addEventListener('keydown', function (e) { if (e.key === 'Enter' && c.ready() && !cur.checking) { inp.blur(); $('#player .pfoot .btn').click(); } });
    setTimeout(function () { try { inp.focus(); } catch (e) {} }, 380);
    c.ready = function () { return inp.value.trim().length > 0; };
    c.check = function () {
      if (numeric && L.unreadable(s, inp.value)) { E.ui.toast('Type just the number, like 12 or 0.5'); inp.focus(); return null; } // a typing slip isn't a wrong answer
      inp.blur(); inp.disabled = true;
      var ok = L.checkInput(s, inp.value);
      inp.style.borderColor = ok ? 'var(--teal)' : 'var(--rose)';
      return { correct: ok, answer: ok ? null : MD.inline(String(s.display || s.answer), base), note: ok ? null : L.matchMistake(s, inp.value) };
    };
    return c;
  };
  /* Typed formulas: checked by mathematical equivalence, with a live preview and a key row for ^ ( ) √ */
  function mathInput(s, el, base) {
    var keys = s.keys || ['x', '^', '(', ')', '√', '/', '·'];
    el.innerHTML = '<div class="row"><input class="field grow mathin" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="' + esc(s.placeholder || 'e.g. 3x^2 + 2') + '">' + (s.unit ? '<span class="muted" style="font-weight:600">' + MD.inline(s.unit, base) + '</span>' : '') + '</div>' +
      '<div class="mkeys">' + keys.map(function (k) { return '<button type="button" class="chip mk" data-k="' + esc(k) + '">' + esc(k) + '</button>'; }).join('') + '<button type="button" class="chip mk" data-k="⌫" aria-label="Delete">⌫</button></div>' +
      '<div class="mprev muted"></div>';
    var inp = $('input', el), prev = $('.mprev', el), c = ctl(true);
    function draw() {
      var v = inp.value.trim();
      if (!v) { prev.innerHTML = '<span class="small">Type a formula. The answer is checked by its math, so any equivalent form counts.</span>'; return; }
      try { prev.innerHTML = window.katex.renderToString(L.mathToTex(v), { throwOnError: true, displayMode: true }); } catch (e) { prev.innerHTML = '<span class="small">…</span>'; }
    }
    el.addEventListener('click', function (e) {
      var b = e.target.closest('[data-k]'); if (!b || cur.checking) return;
      var k = b.dataset.k, st = inp.selectionStart != null ? inp.selectionStart : inp.value.length, en = inp.selectionEnd != null ? inp.selectionEnd : st, v = inp.value;
      var ins = { '√': 'sqrt(', '·': '*' }[k] || k;
      if (k === '⌫') { if (st === en && st > 0) st--; inp.value = v.slice(0, st) + v.slice(en); inp.setSelectionRange(st, st); }
      else { inp.value = v.slice(0, st) + ins + v.slice(en); inp.setSelectionRange(st + ins.length, st + ins.length); }
      E.haptic('tick'); draw(); c.changed(); inp.focus();
    });
    inp.addEventListener('input', function () { draw(); c.changed(); });
    inp.addEventListener('keydown', function (e) { if (e.key === 'Enter' && c.ready() && !cur.checking) { inp.blur(); $('#player .pfoot .btn').click(); } });
    setTimeout(function () { try { inp.focus(); } catch (e) {} }, 380);
    draw();
    c.ready = function () { return inp.value.trim().length > 0; };
    c.check = function () {
      if (!L.mathReadable(inp.value)) { E.ui.toast('That can\'t be read as a formula yet. Check for a missing bracket'); inp.focus(); return null; }
      inp.blur(); inp.disabled = true;
      var ok = L.checkInput(s, inp.value);
      inp.style.borderColor = ok ? 'var(--teal)' : 'var(--rose)';
      var shown = s.display || ('$' + L.mathToTex(String(s.answer)) + '$');
      return { correct: ok, answer: ok ? null : MD.inline(shown, base), note: ok ? null : L.matchMistake(s, inp.value) };
    };
    return c;
  }
  R.match = function (s, el, base, entry) {
    var left = L.shuffle(s.pairs.map(function (p, i) { return i; })), right = L.shuffle(s.pairs.map(function (p, i) { return i; }));
    el.innerHTML = '<div class="match"><div class="col">' + left.map(function (i) { return '<button class="opt" data-l="' + i + '">' + MD.inline(s.pairs[i][0], base) + '</button>'; }).join('') +
      '</div><div class="col">' + right.map(function (i) { return '<button class="opt" data-r="' + i + '">' + MD.inline(s.pairs[i][1], base) + '</button>'; }).join('') + '</div></div>';
    var c = ctl(true), selL = null, selR = null, matched = 0, mistakes = 0;
    c.custom = true;
    footer('Match all pairs', false);
    // two pairs can share a side ("warm" twice): either tile is right
    function same(i, j) { var a = s.pairs[i], b = s.pairs[j]; return i === j || a[0] === b[0] || a[1] === b[1]; }
    el.addEventListener('click', function (e) {
      var b = e.target.closest('.opt'); if (!b || b.classList.contains('right') || cur.checking) return;
      E.haptic('tick');
      if (b.dataset.l != null) { if (selL) selL.classList.remove('sel'); selL = b; } else { if (selR) selR.classList.remove('sel'); selR = b; }
      b.classList.add('sel');
      if (selL && selR) {
        var a = selL, z = selR;
        selL = selR = null;
        if (same(+a.dataset.l, +z.dataset.r)) {
          a.classList.remove('sel'); z.classList.remove('sel'); a.classList.add('right'); z.classList.add('right');
          setTimeout(function () { a.classList.add('gone'); z.classList.add('gone'); }, 10);
          matched++; E.haptic('success');
          if (matched === s.pairs.length) {
            var ok = mistakes === 0;
            cur.checking = true;
            setTimeout(function () { if (!cur) return; record(entry, ok); showFeedback(entry, { correct: ok, answer: ok ? null : mistakes + ' mismatch' + (mistakes > 1 ? 'es' : '') + ' along the way' }); }, 450);
          }
        } else {
          mistakes++; E.haptic('error');
          a.classList.add('wrong', 'shake'); z.classList.add('wrong', 'shake');
          setTimeout(function () { [a, z].forEach(function (x) { x.classList.remove('wrong', 'shake'); if (x !== selL && x !== selR) x.classList.remove('sel'); }); }, 420);
        }
      }
    });
    return c;
  };
  function tiles(s, el, base, items, correctSeq, vertical) {
    var bank = L.shuffle(items.map(function (t, i) { return { t: t, i: i }; }));
    var placed = [];
    var ph = '<span class="ph">' + (vertical ? 'Tap items in the right order' : 'Tap tiles to build your answer') + '</span>';
    el.innerHTML = '<div class="answer-line' + (vertical ? ' vertical' : '') + '">' + ph + '</div><div class="chips bank">' +
      bank.map(function (b) { return '<button class="chip" data-b="' + b.i + '">' + MD.inline(b.t, base) + '</button>'; }).join('') + '</div>';
    var line = $('.answer-line', el), c = ctl(true);
    function draw() {
      line.innerHTML = placed.length ? placed.map(function (i, n) { return '<button class="chip" data-p="' + n + '">' + (vertical ? '<span class="muted" style="margin-right:8px">' + (n + 1) + '</span>' : '') + MD.inline(items[i], base) + '</button>'; }).join('') : ph;
      el.querySelectorAll('.bank .chip').forEach(function (x) { x.classList.toggle('used', placed.indexOf(+x.dataset.b) >= 0); });
      c.changed();
    }
    el.addEventListener('click', function (e) {
      if (cur.checking) return;
      var b = e.target.closest('[data-b]'), p = e.target.closest('[data-p]');
      if (b) { if (placed.indexOf(+b.dataset.b) >= 0) return; placed.push(+b.dataset.b); E.haptic('tick'); draw(); }
      else if (p) { placed.splice(+p.dataset.p, 1); E.haptic('tick'); draw(); }
    });
    c.ready = function () { return vertical ? placed.length === items.length : placed.length > 0; };
    c.check = function () {
      var got = placed.map(function (i) { return items[i]; });
      var ok = L.sameArray(got, correctSeq);
      line.style.borderColor = ok ? 'var(--teal)' : 'var(--rose)';
      return { correct: ok, answer: ok ? null : correctSeq.map(function (t) { return MD.inline(t, base); }).join(vertical ? ' → ' : ' ') };
    };
    return c;
  }
  R.order = function (s, el, base) { return tiles(s, el, base, s.items.slice(), s.items, true); };
  R.build = function (s, el, base) { return tiles(s, el, base, s.answer.concat(s.distractors || []), s.answer, false); };
  R.cloze = function (s, el, base) {
    var blanks = [], parts = String(s.text).split(/\{\{([^}]+)\}\}/);
    var html = '';
    parts.forEach(function (p, i) {
      if (i % 2) { blanks.push(p.split('|')[0].trim()); html += '<span class="blank" data-k="' + (blanks.length - 1) + '">&nbsp;</span>'; }
      else html += MD.inline(p, base);
    });
    var all = blanks.concat(s.distractors || []);
    var bankItems = L.shuffle(all.map(function (t, i) { return { t: t, i: i }; }));
    el.innerHTML = '<div class="cloze">' + html + '</div><div class="chips bank">' + bankItems.map(function (b) { return '<button class="chip" data-b="' + b.i + '">' + MD.inline(b.t, base) + '</button>'; }).join('') + '</div>';
    var fill = blanks.map(function () { return null; }), focus = 0, c = ctl(true);
    function draw() {
      el.querySelectorAll('.blank').forEach(function (x) {
        var k = +x.dataset.k; x.innerHTML = fill[k] == null ? '&nbsp;' : MD.inline(all[fill[k]], base);
        x.classList.toggle('filled', fill[k] != null); x.classList.toggle('focus', k === focus);
      });
      el.querySelectorAll('.bank .chip').forEach(function (x) { x.classList.toggle('used', fill.indexOf(+x.dataset.b) >= 0); });
      c.changed();
    }
    el.addEventListener('click', function (e) {
      if (cur.checking) return;
      var b = e.target.closest('[data-b]'), k = e.target.closest('.blank');
      if (k) { var n = +k.dataset.k; if (fill[n] != null) fill[n] = null; focus = n; E.haptic('tick'); draw(); return; }
      if (b) {
        if (fill.indexOf(+b.dataset.b) >= 0) return;
        if (focus == null || fill[focus] != null) focus = fill.indexOf(null);
        if (focus < 0) return;
        fill[focus] = +b.dataset.b; E.haptic('tick');
        var nx = fill.indexOf(null, focus); focus = nx < 0 ? fill.indexOf(null) : nx;
        draw();
      }
    });
    draw();
    c.ready = function () { return fill.every(function (f) { return f != null; }); };
    c.check = function () {
      var ok = true;
      el.querySelectorAll('.blank').forEach(function (x) {
        var k = +x.dataset.k, right = L.norm(all[fill[k]]) === L.norm(blanks[k]);
        x.classList.remove('focus'); x.classList.add(right ? 'right' : 'wrong'); if (!right) ok = false;
      });
      return { correct: ok, answer: ok ? null : blanks.map(function (t) { return MD.inline(t, base); }).join(', ') };
    };
    return c;
  };
  /* Explain it back: recall and explain from memory, then compare with a model answer and grade yourself. */
  R.explain = function (s, el, base, entry) {
    var c = ctl(true); c.custom = true;
    el.innerHTML = '<textarea class="field ta" rows="5" placeholder="Type it here, or say it out loud"></textarea><div class="muted small" style="margin-top:10px">Answer from memory first. Putting it in your own words is what makes it stick.</div>';
    var ta = $('textarea', el);
    footer('Compare with a model answer', true, reveal);
    function reveal() {
      var mine = ta.value.trim(), pts = s.points || [], ticked = {};
      var html = (mine ? '<div class="kicker" style="margin-top:0">Your answer</div><div class="glass card mine">' + esc(mine).replace(/\n/g, '<br>') + '</div>' : '') +
        '<div class="kicker"' + (mine ? '' : ' style="margin-top:0"') + '>Model answer</div><div class="glass card"><div class="md">' + MD.render(s.model, base) + '</div></div>';
      if (pts.length) html += '<div class="kicker">Tick what you covered</div><div class="opts pts">' + pts.map(function (p, i) {
        return '<button class="opt" data-pt="' + i + '"><span class="key">✓</span><span class="grow md" style="font-size:inherit">' + MD.inline(p, base) + '</span></button>';
      }).join('') + '</div>';
      else html += '<div class="kicker">How did you do?</div>';
      el.innerHTML = html;
      cur.shownAt = Date.now();
      function finish(grade) {
        if (cur.checking) return;
        cur.checking = true;
        record(entry, grade >= 2, grade);
        cur.checking = false;
        advance();
      }
      if (pts.length) {
        el.addEventListener('click', function (e) {
          var b = e.target.closest('[data-pt]'); if (!b) return;
          var i = b.dataset.pt; ticked[i] = !ticked[i]; b.classList.toggle('sel', !!ticked[i]); E.haptic('tick');
        });
        footer('Done', true, function () {
          var n = Object.keys(ticked).filter(function (k) { return ticked[k]; }).length, f = n / pts.length;
          finish(f >= 0.999 ? 3 : f >= 0.5 ? 2 : 1);
        });
      } else {
        footer('', false, null, true);
        var g = document.createElement('div'); g.className = 'grades g3';
        g.innerHTML = '<button class="btn g1" data-g="1">Missed it</button><button class="btn g3" data-g="2">Partly</button><button class="btn g5" data-g="3">Got it</button>';
        el.appendChild(g);
        g.addEventListener('click', function (e) {
          var b = e.target.closest('[data-g]'); if (!b || Date.now() - cur.shownAt < 300) return;
          $('#player .pfoot').style.display = ''; finish(+b.dataset.g);
        });
      }
    }
    return c;
  };
  R.write = function (s, el, base, entry) { return E.Hanzi.render(s, el, entry, ctl(true), footer, record, showFeedback); };
  R.words = function (s, el, base, entry) { E.Vocab.renderWords(s, el, entry); return ctl(false); };

  /* Label the image. mode "tap": name a part, tap where it is. mode "name": label numbered pins from a word bank. */
  R.label = function (s, el, base, entry) {
    var mode = s.mode === 'name' ? 'name' : 'tap', targets = s.targets.map(function (t, i) { return Object.assign({ i: i }, t, L.labelPin(t)); });
    var ask = mode === 'tap' ? L.shuffle(targets).slice(0, s.ask || targets.length) : targets;
    el.innerHTML = '<div class="lbl-q"></div><div class="lblimg glass"><img src="' + esc(E.url(entry.cid, s.image)) + '" alt="" draggable="false"><div class="pins"></div></div>' + (mode === 'name' ? '<div class="chips bank"></div>' : '');
    var box = $('.lblimg', el), pins = $('.pins', el), q = $('.lbl-q', el), c = ctl(true), mistakes = 0, k = 0, busy = false;
    function pinHtml(t, cls, text) { return '<span class="pin ' + (cls || '') + '" data-t="' + t.i + '" style="left:' + t.x + '%;top:' + t.y + '%">' + (text != null ? '<b>' + text + '</b>' : '') + '</span>'; }
    if (mode === 'tap') {
      c.custom = true; footer('Tap the picture', false);
      var next = function () {
        if (k && (!cur || cur.ctl !== c)) return; // left this screen meanwhile
        busy = false;
        if (k >= ask.length) {
          cur.checking = true;
          // one slip in four or more parts still counts (as Hard); more than that is a miss
          var ok = mistakes === 0 || (mistakes === 1 && ask.length >= 4), grade = mistakes === 0 ? 3 : ok ? 2 : 1;
          setTimeout(function () { if (!cur) return; record(entry, ok, grade); showFeedback(entry, { correct: ok, answer: ok ? null : mistakes + (mistakes === 1 ? ' miss' : ' misses') + '. The names are on the picture now.', note: null }); }, 500);
          return;
        }
        q.innerHTML = '<div class="lbl-ask">Tap: <b>' + MD.inline(ask[k].label, base) + '</b><span class="muted small"> · ' + (k + 1) + ' of ' + ask.length + '</span></div>';
      };
      box.addEventListener('click', function (e) {
        if (busy || cur.checking || k >= ask.length) return; // until the next part is named, a tap has nothing to answer
        busy = true;
        var r = box.getBoundingClientRect(), px = (e.clientX - r.left) / r.width * 100, py = (e.clientY - r.top) / r.height * 100;
        var want = ask[k], ok = L.labelHit(targets, want.i, px, py, r.height / r.width);
        if (ok) { pins.insertAdjacentHTML('beforeend', pinHtml(want, 'right', MD.inline(want.label, base))); E.haptic('success'); }
        else {
          mistakes++; E.haptic('error');
          pins.insertAdjacentHTML('beforeend', '<span class="pin wrong" style="left:' + px + '%;top:' + py + '%"></span>' + pinHtml(want, 'show', MD.inline(want.label, base)));
        }
        k++; setTimeout(next, ok ? 250 : 900);
      });
      next();
      return c;
    }
    // name mode
    var bankItems = L.shuffle(targets.map(function (t) { return { t: t.label, i: t.i }; }).concat((s.distractors || []).map(function (d, j) { return { t: d, i: 1000 + j }; })));
    var fill = {}, focus = 0;
    q.innerHTML = '<div class="muted small">Tap a pin, then its name.</div>';
    function draw() {
      pins.innerHTML = targets.map(function (t, n) {
        var f = fill[t.i]; return pinHtml(t, 'num' + (focus === t.i ? ' focus' : '') + (f != null ? ' filled' : ''), f != null ? (n + 1) + ' · ' + MD.inline(lab(f), base) : n + 1);
      }).join('');
      $('.bank', el).innerHTML = bankItems.map(function (b) { var used = Object.keys(fill).some(function (k2) { return fill[k2] === b.i; }); return '<button class="chip' + (used ? ' used' : '') + '" data-b="' + b.i + '">' + MD.inline(b.t, base) + '</button>'; }).join('');
      c.changed();
    }
    function lab(i) { var b = bankItems.filter(function (x) { return x.i === i; })[0]; return b ? b.t : ''; }
    el.addEventListener('click', function (e) {
      if (cur.checking) return;
      var p = e.target.closest('.pin'), b = e.target.closest('[data-b]');
      if (p) { var ti = +p.dataset.t; if (fill[ti] != null) delete fill[ti]; focus = ti; E.haptic('tick'); draw(); return; }
      if (b) {
        if (b.classList.contains('used')) return;
        if (focus == null || fill[focus] != null) { var free = targets.filter(function (t) { return fill[t.i] == null; })[0]; focus = free ? free.i : null; }
        if (focus == null) return;
        fill[focus] = +b.dataset.b; E.haptic('tick');
        var nf = targets.filter(function (t) { return fill[t.i] == null; })[0]; focus = nf ? nf.i : null;
        draw();
      }
    });
    draw();
    c.ready = function () { return targets.every(function (t) { return fill[t.i] != null; }); };
    c.check = function () {
      var ok = true;
      targets.forEach(function (t) { if (fill[t.i] !== t.i && L.norm(lab(fill[t.i])) !== L.norm(t.label)) ok = false; });
      pins.innerHTML = targets.map(function (t, n) { var right = fill[t.i] === t.i || L.norm(lab(fill[t.i])) === L.norm(t.label); return pinHtml(t, right ? 'right' : 'show', (n + 1) + ' · ' + MD.inline(t.label, base)); }).join('');
      return { correct: ok, answer: ok ? null : 'shown on the picture' };
    };
    return c;
  };

  /* Balance a chemical equation with coefficient steppers and a live atom count. */
  R.balance = function (s, el, base) {
    var species = s.reactants.concat(s.products), coefs = species.map(function () { return 1; }), max = s.max || 12;
    var sol = s.answer || CH.solveBalance(s.reactants, s.products, max);
    function tex(f) { try { return window.katex.renderToString(CH.tex(f), { throwOnError: false }); } catch (e) { return esc(f); } }
    var html = '<div class="eq">';
    species.forEach(function (f, i) {
      if (i === s.reactants.length) html += '<span class="eqop">→</span>'; else if (i > 0) html += '<span class="eqop">+</span>';
      html += '<span class="sp"><span class="stepper"><button data-d="-1" data-i="' + i + '">−</button><b data-c="' + i + '">1</b><button data-d="1" data-i="' + i + '">+</button></span><span class="fm">' + tex(f) + '</span></span>';
    });
    html += '</div>' + (s.hideTally ? '' : '<div class="tally glass"></div>');
    el.innerHTML = html;
    var c = ctl(true), changed = false;
    function draw() {
      coefs.forEach(function (k, i) { $('[data-c="' + i + '"]', el).textContent = k; });
      if (s.hideTally) return;
      var r = CH.checkBalance(s.reactants, s.products, coefs), t = r.tally;
      $('.tally', el).innerHTML = '<div class="trow th"><span>Atom</span><span>Left</span><span>Right</span></div>' + t.elements.map(function (a) {
        var l = t.left[a] || 0, rr = t.right[a] || 0; return '<div class="trow ' + (l === rr ? 'ok' : 'off') + '"><span>' + a + '</span><span>' + l + '</span><span>' + rr + '</span></div>';
      }).join('') + (t.charged ? '<div class="trow ' + (t.chargeLeft === t.chargeRight ? 'ok' : 'off') + '"><span>charge</span><span>' + t.chargeLeft + '</span><span>' + t.chargeRight + '</span></div>' : '');
    }
    el.addEventListener('click', function (e) {
      var b = e.target.closest('[data-d]'); if (!b || cur.checking) return;
      var i = +b.dataset.i; coefs[i] = Math.max(1, Math.min(max, coefs[i] + +b.dataset.d)); changed = true; E.haptic('tick'); draw(); c.changed();
    });
    draw();
    c.ready = function () { return changed; };
    c.check = function () {
      var r = CH.checkBalance(s.reactants, s.products, coefs), ok = r.balanced && r.lowest;
      var note = null;
      if (r.balanced && !r.lowest) note = 'Balanced, but not with the smallest whole numbers. Divide every coefficient by the same number.';
      else if (!r.balanced) note = 'Not balanced yet: ' + r.unbalanced.join(', ') + (r.unbalanced.length > 1 ? ' differ' : ' differs') + ' between the two sides.';
      var ans = sol ? species.map(function (f, i) { return (i === 0 ? '' : i === s.reactants.length ? ' → ' : ' + ') + (sol[i] > 1 ? sol[i] + ' ' : '') + tex(f); }).join('') : null;
      return { correct: ok, answer: ok ? null : ans, note: ok ? null : note };
    };
    return c;
  };

  /* Periodic table: tap the element(s) asked for, or explore freely when there is no answer. */
  R.element = function (s, el, base) {
    var graded = !!s.answer, answers = graded ? [].concat(s.answer).map(function (a) { return CH.element(a); }).filter(Boolean) : [];
    var colors = s.colors != null ? !!s.colors : !graded, sel = [];
    var cells = '';
    CH.ELEMENTS.forEach(function (e) {
      cells += '<button class="el' + (colors ? ' c-' + e.cat : '') + '" data-z="' + e.z + '" style="grid-row:' + (e.row > 7 ? e.row + 1 : e.row) + ';grid-column:' + e.col + '"><i>' + e.z + '</i><b>' + e.sym + '</b></button>';
    });
    el.innerHTML = '<div class="ptwrap"><div class="ptable">' + cells + '<span class="ptgap" style="grid-row:8;grid-column:1"></span></div></div><div class="elinfo glass"><span class="muted small">' + (graded ? 'Tap an element' + (answers.length > 1 ? ' (or several)' : '') + ', then Check.' : 'Tap any element for details.') + '</span></div>';
    var c = ctl(graded), info = $('.elinfo', el), wrap = $('.ptwrap', el);
    // scroll so the most relevant part is in view (the answer's column on review, else the left edge)
    setTimeout(function () { var t = s.focus ? CH.element(s.focus) : null; if (t) { var b = $('[data-z="' + t.z + '"]', el); if (b) wrap.scrollLeft = Math.max(0, b.offsetLeft - wrap.clientWidth / 2); } }, 50);
    function show(e) { info.innerHTML = '<div class="row"><div class="elbig' + (colors ? ' c-' + e.cat : '') + '"><i>' + e.z + '</i><b>' + e.sym + '</b></div><div class="grow"><b style="font-size:17px">' + e.name + '</b><div class="muted small">' + (s.hideDetails && graded ? '' : 'Atomic number ' + e.z + ' · ' + e.mass + ' u<br>' + CH.CATEGORY_NAMES[e.cat] + ' · period ' + e.period + (e.group ? ', group ' + e.group : '')) + '</div></div></div>'; }
    el.addEventListener('click', function (e) {
      var b = e.target.closest('[data-z]'); if (!b || cur.checking) return;
      var z = +b.dataset.z, x = CH.ELEMENTS[z - 1]; E.haptic('tick');
      if (graded) {
        var multi = answers.length > 1, i = sel.indexOf(z);
        if (multi) { if (i >= 0) sel.splice(i, 1); else sel.push(z); } else sel = [z];
        el.querySelectorAll('.el.sel').forEach(function (n2) { n2.classList.remove('sel'); });
        sel.forEach(function (z2) { $('[data-z="' + z2 + '"]', el).classList.add('sel'); });
        if (s.hideDetails) info.innerHTML = '<b>' + (multi ? sel.length + ' selected' : x.sym) + '</b>'; else show(x);
        c.changed();
      } else show(x);
    });
    if (graded) {
      c.ready = function () { return sel.length > 0; };
      c.check = function () {
        var want = answers.map(function (a) { return a.z; }), ok = sel.length === want.length && sel.every(function (z) { return want.indexOf(z) >= 0; });
        el.querySelectorAll('.el.sel').forEach(function (n2) { n2.classList.remove('sel'); });
        want.forEach(function (z) { $('[data-z="' + z + '"]', el).classList.add('right'); });
        sel.forEach(function (z) { if (want.indexOf(z) < 0) $('[data-z="' + z + '"]', el).classList.add('wrong'); });
        var t = $('[data-z="' + want[0] + '"]', el); if (t) wrap.scrollLeft = Math.max(0, t.offsetLeft - wrap.clientWidth / 2);
        return { correct: ok, answer: ok ? null : answers.map(function (a) { return a.name + ' (' + a.sym + ')'; }).join(', ') };
      };
    }
    return c;
  };

  R.graph = function (s, el, base) {
    var graded = !!s.goal, c = ctl(graded), g;
    g = G.mount(el, s, { base: base, onGoal: function () { c.changed(); } });
    c.destroy = g.destroy;
    if (graded) {
      c.ready = function () { return g.goalMet(); };
      c.check = function () { return { correct: g.goalMet() }; };
    }
    return c;
  };

  /* ---------- Custom interactive pages (sandboxed iframe) ---------- */
  var pageFrame = null, pageEntry = null;
  function themeVars() {
    var cs = getComputedStyle(document.documentElement), out = {};
    ['--base', '--top', '--card', '--raised', '--plum', '--hi', '--div', '--text', '--text2', '--muted', '--ink', '--mist', '--ice', '--sky', '--aqua', '--link', '--peri', '--lav', '--violet', '--teal', '--rose', '--acc']
      .forEach(function (k) { out[k] = cs.getPropertyValue(k).trim(); });
    out['--cacc'] = getComputedStyle($('#player')).getPropertyValue('--cacc').trim() || out['--acc'];
    return out;
  }
  function onPageMessage(e) {
    if (!pageFrame || e.source !== pageFrame.contentWindow) return;
    var d = e.data; if (!d || d.__engram !== 1 || !cur) return;
    touch();
    var c = cur.ctl, S = E.state(), key = pageEntry.cid + '|' + pageEntry.step.src;
    switch (d.type) {
      case 'ready':
        pageFrame.contentWindow.postMessage({ __engram: 1, type: 'init', theme: themeVars(), saved: S.pages[key] || null, graded: !!pageEntry.step.graded, review: cur.kind !== 'lesson', params: pageEntry.step.params || null }, '*');
        break;
      case 'height':
        if (pageEntry.step.height == null && typeof d.px === 'number') pageFrame.style.height = Math.max(120, Math.min(4000, d.px)) + 'px';
        break;
      case 'save':
        try { var j = JSON.stringify(d.data); if (j.length < 200000) { S.pages[key] = JSON.parse(j); E.save(); } } catch (x) {}
        break;
      case 'touch': break;
      case 'haptic': E.haptic(d.kind || 'tap'); break;
      case 'complete':
        if (pageEntry.step.graded) {
          if (cur.checking || c.completed) return;
          c.completed = true; cur.checking = true;
          var ok = d.correct !== false;
          record(pageEntry.entry, ok);
          showFeedback(pageEntry.entry, { correct: ok, answer: !ok && d.answer ? esc(String(d.answer)) : null });
        } else { c.completed = true; footer('Continue', true, function () { E.haptic('tap'); advance(); }); }
        break;
      case 'next':
        if (!pageEntry.step.graded && !cur.checking) advance();
        break;
    }
  }
  R.page = function (s, el, base, entry, body) {
    var full = s.height === 'full';
    if (full) { body.className = 'pbody page-full'; body.firstChild.style.height = '100%'; el.parentNode.style.maxWidth = 'none'; el.style.height = '100%'; }
    var f = document.createElement('iframe');
    f.className = 'pageframe';
    f.setAttribute('sandbox', 'allow-scripts');
    f.setAttribute('referrerpolicy', 'no-referrer');
    f.setAttribute('loading', 'eager');
    f.style.height = full ? '100%' : (typeof s.height === 'number' ? s.height + 'px' : '360px');
    f.src = E.url(entry.cid, s.src);
    el.appendChild(f);
    pageFrame = f; pageEntry = { cid: entry.cid, step: s, entry: entry };
    window.addEventListener('message', onPageMessage);
    var c = ctl(!!s.graded);
    c.custom = true;
    if (s.graded) footer('Finish the activity', false); else footer('Continue', s.mustComplete ? false : true, function () { E.haptic('tap'); advance(); });
    return c;
  };

  /* ---------- Flashcards ---------- */
  function renderCard(entry, wrap) {
    var card = entry.card, base = entry.base, S = E.state(), practice = cur.kind === 'practice';
    if (E.Decks && E.Decks.is(entry.cid)) return E.Decks.renderCard(entry, wrap, { mode: cur.mode, session: cur, footer: footer, record: record, advance: advance, touch: touch });
    var it = S.srs[entry.srsKey], plan = it && !practice && !entry.retry ? L.plan(it, E.today(), S.settings.retention) : null;
    function sub(g) { return plan ? '<small>' + (g === 1 ? 'today' : fmtIvl(plan[g].ivl)) + '</small>' : ''; }
    wrap.innerHTML = '<div class="qtype">' + esc(entry.retry ? 'Again · Flashcard' : (practice ? 'Weak spot · ' : 'Flashcard · ') + entry.courseTitle) + '</div><div class="flash"><div class="inner">' +
      '<div class="face front glass"><div class="md">' + MD.render(card.front, base) + '</div>' + (card.frontAudio ? E.Audio.html(card.frontAudio, entry.cid) : '') + '<div class="tap">Tap to flip</div></div>' +
      '<div class="face back glass"><div class="md">' + MD.render(card.back, base) + '</div>' + (card.audio ? E.Audio.html(card.audio, entry.cid) : '') + '</div></div></div><div class="grades' + (practice || entry.retry ? ' g2' : '') + '" style="display:none">' +
      (practice || entry.retry
        ? '<button class="btn g1" data-g="1">Missed it</button><button class="btn g5" data-g="3">Got it</button>'
        : '<button class="btn g1" data-g="1">Again' + sub(1) + '</button><button class="btn g3" data-g="2">Hard' + sub(2) + '</button><button class="btn g4" data-g="3">Good' + sub(3) + '</button><button class="btn g5" data-g="4">Easy' + sub(4) + '</button>') + '</div>';
    var flash = $('.flash', wrap), grades = $('.grades', wrap), c = { graded: false, custom: true }, flippedAt = 0;
    if (card.frontAudio) setTimeout(function () { if (cur && cur.queue[cur.index] === entry && !flash.classList.contains('flipped')) E.Audio.play(card.frontAudio, entry.cid); }, 350);
    function flip() {
      if (flash.classList.contains('flipped')) return;
      if (card.audio) E.Audio.play(card.audio, entry.cid);
      flash.classList.add('flipped'); E.haptic('tick'); grades.style.display = ''; footer('', false, null, true); touch(); flippedAt = Date.now();
    }
    flash.onclick = function (e) { if (!e.target.closest('[data-aud]')) flip(); };
    footer('Show answer', true, flip);
    grades.addEventListener('click', function (e) {
      var b = e.target.closest('[data-g]'); if (!b || Date.now() - flippedAt < 300) return;
      var g = +b.dataset.g;
      $('#player .pfoot').style.display = '';
      record(entry, g >= 2, g);
      advance();
    });
    return c;
  }

  /* ---------- Finish ---------- */
  /** What comes after this, one tap away: the next lesson, the reviews still waiting, or the day's lesson. [label, go, its name] or null. */
  function goOn() {
    var cid = cur.cid, mode = cur.mode, S = E.state(), t;
    if (cur.kind === 'lesson') { t = E.nextLesson(cid); return t && ['Next lesson', function () { P.startLesson(cid, t.lesson.id); }, 'Next: ' + t.lesson.title]; }
    if (cur.kind !== 'review' || cur.quick || !cur.queue.length) return null;
    var more = E.dueCount(cid);
    if (more) return ['Review ' + Math.min(more, S.settings.reviewBatch) + ' more', function () { P.startReview(cid, mode); }];
    t = cid ? null : E.target();
    return t && (E.day().lessons || 0) < S.settings.dailyLessons ? [t.resume ? 'Resume lesson' : 'Next lesson', function () { P.startLesson(t.cid, t.lesson.id); }, (t.resume ? 'Resume: ' : 'Next: ') + t.lesson.title] : null;
  }
  function finish() {
    cur.finished = true;
    var S = E.state(), d = E.day(), acc = cur.answered ? cur.correct / cur.answered : 1;
    var title, sub, prevInfo = null;
    if (cur.kind === 'lesson') {
      var p = S.progress[cur.cid] = S.progress[cur.cid] || {}, prev = p[cur.lesson.id];
      prevInfo = prev ? { done: !!prev.done, best: prev.best || 0 } : null;
      E.addLessonToSrs(cur.cid, cur.lesson, cur.first);
      p[cur.lesson.id] = { done: prev && prev.done || Date.now(), last: Date.now(), best: Math.max(prev && prev.best || 0, acc), runs: (prev && prev.runs || 0) + 1 };
      d.lessons++;
      forgetPlace(cur.cid, cur.lesson.id);
      title = prev && prev.done ? 'Practice complete' : 'Lesson complete';
      sub = cur.lesson.title;
      if (cur.pool && cur.pool.row >= cur.pool.need) title = 'You\'ve got it';
    } else if (cur.kind === 'practice') { title = cur.mastery ? 'Mastery run complete' : 'Practice complete'; sub = cur.deck ? 'Extra practice. The next review day stays the same.' : cur.mastery ? 'Score 90% or more on first tries to raise your mastery.' : cur.quick ? 'Two minutes well spent.' : 'Weak spots get weaker every time you do this.'; }
    else { title = 'Review complete'; var more = E.dueCount(cur.cid); sub = !cur.queue.length ? '' : more ? more + ' more ' + (more > 1 ? 'are' : 'is') + ' ready whenever you are.' : 'Your memories just got a little stronger.'; }
    var sc = L.score(d, S.settings), st = L.streak(S.days, E.today(), S.pauses);
    setTimeout(function () { if (E.Milestones) E.Milestones.check(); }, 900);
    E.save(true);
    var sparks = '';
    var cols = ['#86DCCB', '#A8E4F2', '#BFD2FF', '#B3A4E8', '#EFA8C8'];
    for (var i = 0; i < 14; i++) { var a = i / 14 * Math.PI * 2, r = 70 + (i % 3) * 14; sparks += '<i style="background:' + cols[i % 5] + ';--dx:' + Math.round(Math.cos(a) * r) + 'px;--dy:' + Math.round(Math.sin(a) * r) + 'px;animation-delay:' + (0.15 + i * 0.012).toFixed(3) + 's"></i>'; }
    var body = $('#player .pbody'), next = goOn(); body.className = 'pbody'; body.style.paddingBottom = '';
    body.innerHTML = '<div class="done-wrap step"><div class="burst">' + sparks + '<div class="core">' + IC.check + '</div></div><h2>' + esc(title) + '</h2><p>' + esc(sub) + '</p>' +
      '<p class="donesum">' + (cur.answered ? Math.round(acc * 100) + '% right · ' : '') + Math.max(1, Math.round(cur.ms / 60000)) + ' min</p>' +
      '<button class="btn ghost small" data-donemore aria-expanded="false">More</button><div class="donemore" hidden>' +
      '<div class="qcard glass card">' + E.h.line('flameLine', 'Day streak', st) + E.h.line('stats', 'Today\'s score · ' + L.tier(sc.total), sc.total) + (next && next[2] ? '<div class="donenext">' + esc(next[2]) + '</div>' : '') + '</div></div></div>';
    $('[data-donemore]', body).onclick = function () { var m = $('.donemore', body); m.hidden = false; this.remove(); E.haptic('tick'); m.scrollIntoView({ block: 'nearest', behavior: E.motionOff() ? 'auto' : 'smooth' }); };
    if (E.Decks && E.Decks.finished) E.Decks.finished(cur, body);
    $('#player .ptop .bar > i').style.width = '100%';
    $('#player .pcount').textContent = '';
    var fl0 = $('#player [data-flag]'); if (fl0) fl0.style.visibility = 'hidden'; $('#player [data-prev]').style.visibility = 'hidden';
    E.haptic('success');
    if (E.Fun) E.Fun.finished(cur, { prev: prevInfo, acc: acc });
    if (next) {
      footer(next[0], true, function () { close(); next[1](); });
      var extra = document.createElement('button'); extra.className = 'btn ghost'; extra.textContent = 'Done for now';
      extra.style.cssText = 'width:100%;max-width:640px;display:flex;margin:10px auto 0';
      extra.onclick = function () { if (!tooSoon()) close(); };
      $('#player .pfoot').appendChild(extra);
    } else footer('Done', true, function () { close(); });
  }

  /* ---------- Entry points ---------- */
  /** opts.fresh: ignore a saved place and start from the top. */
  P.startLesson = function (cid, lid, opts) {
    var m = E.courses()[cid];
    if (!m) return E.ui.toast('Course not installed');
    E.loadLesson(cid, lid).then(function (lesson) {
      var base = E.base(cid), S = E.state(), steps = lesson.steps || [];
      function entryFor(s, extra) {
        return mkEntry(s, Object.assign({ base: base, cid: cid, lid: lid, key: cid + '|' + lid + '|' + s._key, requeue: isGraded(s) && s.type !== 'explain' }, extra));
      }
      var fin = lesson.finish, pooled = fin ? steps.filter(function (s) { return s.pool; }) : [], pool = null;
      if (pooled.length) pool = { need: fin.inARow || 3, max: fin.max || Math.max(8, pooled.length + 2), row: 0, n: 0, items: pooled, make: function (s, x) { return entryFor(s, Object.assign({ requeue: false }, x)); } };
      var rs = P.placeIn(cid, lid), queue = null, session = { kind: 'lesson', cid: cid, lesson: lesson, index: 0, done: 0, answered: 0, correct: 0, ms: 0, first: {}, accent: m.accent };
      // a course update keeps the place as long as every question it points to is still there
      var fits = rs && (rs.ver === (m.version || '') || (rs.rest || []).length > 0 && rs.rest.every(function (x) { return steps.some(function (y) { return y._key === x.k; }); }));
      if (fits && !(opts && opts.fresh)) {
        queue = (rs.rest || []).map(function (x) {
          var s = steps.filter(function (y) { return y._key === x.k; })[0];
          var same = x.n ? { vi: x.v || 0, vals: x.n } : {}; // the numbers it already had
          if (s && pool && s.pool) return entryFor(s, Object.assign({ pool: true, requeue: false }, x.r ? { retry: true } : {}, same));
          return s ? entryFor(s, Object.assign(x.r ? { retry: true, tries: x.t || 1, vi: x.t || 1 } : {}, same)) : null;
        }).filter(Boolean);
        if (pool && rs.pool) { pool.row = rs.pool.row; pool.n = rs.pool.n; }
        if (queue.length || (rs.done && !(rs.rest || []).length)) /* nothing left: everything was answered, so it opens on the finish */ { session.done = rs.done || 0; session.answered = rs.answered || 0; session.correct = rs.correct || 0; session.ms = rs.ms || 0; session.first = rs.first || {}; }
        else queue = null;
      }
      var resumed = !!queue;
      if (!queue) { queue = steps.filter(function (s) { return !(pool && s.pool); }).map(function (s) { return entryFor(s); }); forgetPlace(cid, lid); }
      session.queue = queue; session.pool = pool;
      S.lastCourse = cid; if (S.meta[cid]) S.meta[cid].last = Date.now();
      open(session);
      if (resumed) {
        var box = rs.typed && $('#player .step input.field, #player .step textarea.field'); if (box && !box.disabled) { box.value = rs.typed; box.dispatchEvent(new Event('input')); }
        E.ui.toast('Picking up where you left off');
      }
    }).catch(function (e) { E.reportError(e); E.ui.toast('Could not open lesson: ' + e.message, 4000); });
  };
  /** Build entries for stored item keys ("course|lesson|step" or "course|card|id"). */
  function entriesFor(keys, purge) {
    var S = E.state(), C = E.courses();
    return Promise.all(keys.map(function (k) {
      var p = k.split('|'), c = p[0], m = C[c], base = E.base(c), it = S.srs[k];
      if (!m) return null;
      if (p[1] === 'vocab') {
        var v = E.Vocab.get(c, p[2]), step = v ? E.Vocab.step(c, v, p[3]) : null;
        if (!v) { if (purge) { delete S.srs[k]; delete S.miss[k]; } return null; }
        if (!step) return applyEdits({ card: { front: v.word, back: '**' + v.meaning + '**' + (v.reading ? '\n\n' + v.reading : ''), audio: E.Vocab.audioOf(c, v) }, base: base, cid: c, key: k, srsKey: k, courseTitle: m.title });
        return mkEntry(step, { base: base, cid: c, key: k, srsKey: k, courseTitle: m.title, requeue: false });
      }
      if (p[1] === 'card') {
        var card = (m.cards || []).filter(function (x) { return x.id === p.slice(2).join('|'); })[0];
        if (card && m.deck && !L.cardReady(card)) return null; // still waiting for its words
        if (!card) { if (purge) { delete S.srs[k]; delete S.miss[k]; } return null; }
        return applyEdits({ card: card, base: base, cid: c, key: k, srsKey: k, courseTitle: m.title });
      }
      return E.loadLesson(c, p[1]).then(function (lesson) {
        var sk = p.slice(2).join('|');
        var step = (lesson.steps || []).filter(function (s) { return s._key === sk; })[0];
        if (!step) { if (purge) { delete S.srs[k]; delete S.miss[k]; } return null; }
        // a different variant from the one shown last time, so the idea is tested rather than the wording
        var n = L.variantCount(step), vi = n > 1 ? (it && it.v != null ? it.v + 1 : 1) : 0;
        return mkEntry(step, { base: base, cid: c, lid: p[1], key: k, srsKey: k, courseTitle: m.title, requeue: false, lessonSteps: lesson.steps, vi: vi });
      }).catch(function () { return null; });
    })).then(function (list) { return list.filter(Boolean); });
  }
  P.startReview = function (cid, mode) { // mode: how a flashcard deck asks (cards, type, quiz)
    var S = E.state(), today = E.today(), C = E.courses();
    var keys = E.dueKeys(cid);
    // most at risk of being forgotten first
    keys.sort(function (a, b) { return L.retrievability(S.srs[a], today) - L.retrievability(S.srs[b], today); });
    if (!(cid && C[cid] && C[cid].deck)) keys = keys.slice(0, S.settings.reviewBatch); // a deck is studied whole
    if (!keys.length) return E.ui.toast('Nothing due right now');
    entriesFor(keys, true).then(function (entries) {
      entries = L.shuffle(entries);
      if (!entries.length) { E.save(); E.refresh(); return E.ui.toast('Nothing due right now'); }
      open({ kind: 'review', cid: cid, mode: mode, queue: entries, index: 0, done: 0, answered: 0, correct: 0, ms: 0, first: {}, accent: cid && C[cid] ? C[cid].accent : null });
    });
  };
  /** "Just 2 minutes": 5 due reviews (most at risk first), or, with nothing due, 5 practice items that are fading. */
  P.startQuick = function (opts) {
    var S = E.state(), today = E.today(), n = (opts && opts.n) || 5;
    var due = E.dueKeys();
    due.sort(function (a, b) { return L.retrievability(S.srs[a], today) - L.retrievability(S.srs[b], today); });
    var kind = 'review', keys = due.slice(0, n);
    if (!keys.length) {
      kind = 'practice'; var used = E.inUse();
      keys = Object.keys(S.srs).filter(function (k) { var it = S.srs[k]; return !it.suspended && !L.isNew(it) && used(k); })
        .sort(function (a, b) { return L.retrievability(S.srs[a], today) - L.retrievability(S.srs[b], today); }).slice(0, n);
    }
    if (!keys.length) return E.ui.toast('Finish a lesson first: its questions become your reviews');
    entriesFor(keys, true).then(function (entries) {
      if (!entries.length) return E.ui.toast('Nothing to practise right now');
      open({ kind: kind, quick: true, comeback: !!(opts && opts.comeback), queue: L.shuffle(entries), index: 0, done: 0, answered: 0, correct: 0, ms: 0, first: {}, accent: null });
    });
  };
  /** Mastery run for a finished course: 15 random items from the whole course, first tries count. Doesn't change the schedule. */
  P.startMastery = function (cid) {
    var S = E.state(), pre = cid + '|';
    var keys = L.shuffle(Object.keys(S.srs).filter(function (k) { return k.indexOf(pre) === 0 && !S.srs[k].suspended; })).slice(0, 15);
    if (keys.length < 5) return E.ui.toast('Not enough review items in this course yet');
    entriesFor(keys, true).then(function (entries) {
      if (!entries.length) return;
      open({ kind: 'practice', mastery: cid, queue: L.shuffle(entries), index: 0, done: 0, answered: 0, correct: 0, ms: 0, first: {}, accent: E.courses()[cid] ? E.courses()[cid].accent : null });
    });
  };
  /** Extra practice on the items missed most. Does not change the review schedule. */
  P.startPractice = function (keys, deck, mode) {
    if (!keys || !keys.length) return E.ui.toast('No weak spots right now');
    entriesFor(keys, true).then(function (entries) {
      entries = L.shuffle(entries);
      if (!entries.length) { E.save(); E.refresh(); return E.ui.toast('No weak spots right now'); }
      open({ kind: 'practice', deck: deck, mode: mode, queue: entries, index: 0, done: 0, answered: 0, correct: 0, ms: 0, first: {}, accent: '#C4BBE8' });
    });
  };
})();
