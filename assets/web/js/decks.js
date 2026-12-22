/* Flashcard decks the learner makes: name, description and picture per card.
   A deck is stored as a course folder with "deck": true and no lessons, so reviews, backups and restore already cover it. */
(function () {
  'use strict';
  var E = window.Engram, L = window.EngramLogic, MD = window.EngramMD, IC = window.ICON;
  var esc = MD.esc, ui = E.ui, VIEWS = E.VIEWS, BIND = E.BIND, ACTIONS = E.ACTIONS, h = E.h;
  var D = E.Decks = {};
  function S() { return E.state(); }
  function C() { return E.courses(); }
  function ic(name, px) { return IC[name].replace('<svg', '<svg style="width:' + px + 'px;height:' + px + 'px;flex:none"'); }
  function rid() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 6); }
  function key(cid, id) { return cid + '|card|' + id; }
  function n(count, word) { return count + ' ' + word + (count === 1 ? '' : 's'); }

  /* ---------- Data ---------- */
  D.is = function (cid) { return !!(C()[cid] && C()[cid].deck); };
  D.list = function () { return Object.keys(C()).filter(D.is).sort(function (a, b) { return ((S().meta[b] || {}).last || 0) - ((S().meta[a] || {}).last || 0) || C()[a].title.localeCompare(C()[b].title); }); };
  function find(cid, id) { return (C()[cid].cards || []).filter(function (c) { return c.id === id; })[0]; }
  function ready(cid) { return (C()[cid].cards || []).filter(L.cardReady); }
  function write(cid) {
    var m = Object.assign({}, C()[cid]); delete m._base;
    var r = E.Bridge.call('saveDeck', { deck: JSON.stringify(m) });
    if (!r || !r.ok) { ui.toast('Couldn\'t save: ' + ((r && r.error) || 'try again'), 4000); return false; }
    return true;
  }
  /** Every finished card starts today. */
  function schedule(cid) {
    ready(cid).forEach(function (c) { var k = key(cid, c.id); if (!S().srs[k]) S().srs[k] = L.newItem(E.today()); });
    E.save();
  }
  /** With a test date, cards that would come back too late are moved up to the last days before it. */
  D.plan = function (only) {
    (only ? [only] : D.list()).forEach(function (cid) {
      var t = C()[cid].test, its = {}; if (!t || t <= E.today()) return;
      ready(cid).forEach(function (c) { var it = S().srs[key(cid, c.id)]; if (it) its[key(cid, c.id)] = it; });
      var moved = L.testPlan(its, E.today(), t); Object.keys(moved).forEach(function (k) { S().srs[k].due = moved[k]; });
    });
  };
  function daysTo(t) { return L.daysBetween(E.today(), t); }
  /** Cards likely to be remembered on the test day. */
  function solid(cid) { return ready(cid).filter(function (c) { var it = S().srs[key(cid, c.id)]; return it && !L.isNew(it) && L.retrievability(it, C()[cid].test) >= 0.85; }).length; }
  D.create = function (title) {
    var id = 'deck.' + rid();
    C()[id] = { format: 1, id: id, title: title, deck: true, units: [], cards: [], _base: '/courses/' + encodeURIComponent(id) + '/' };
    if (!write(id)) { delete C()[id]; return null; }
    S().meta[id] = { folder: null, added: Date.now(), last: Date.now() }; E.save();
    return id;
  };
  function pic(cid, c, cls) { return c.img ? '<img class="' + cls + '" src="' + esc(E.url(cid, c.img)) + '" alt="">' : ''; }
  function thumb(cid) {
    var c = (C()[cid].cards || []).filter(function (x) { return x.img; })[0];
    return c ? pic(cid, c, 'dthumb') : '<span class="dthumb">' + ic('cards', 24) + '</span>';
  }

  /* ---------- Pictures: made smaller on the phone, so a deck stays light ---------- */
  function shrink(file) {
    return new Promise(function (res, rej) {
      var u = URL.createObjectURL(file), im = new Image();
      im.onload = function () {
        var k = Math.min(1, 1200 / Math.max(im.naturalWidth, im.naturalHeight)), cv = document.createElement('canvas');
        cv.width = Math.max(1, Math.round(im.naturalWidth * k)); cv.height = Math.max(1, Math.round(im.naturalHeight * k));
        cv.getContext('2d').drawImage(im, 0, 0, cv.width, cv.height); URL.revokeObjectURL(u);
        res(cv.toDataURL('image/webp', 0.85));
      };
      im.onerror = function () { URL.revokeObjectURL(u); rej(new Error('That picture type can\'t be opened')); };
      im.src = u;
    });
  }
  function storePicture(cid, file) {
    return shrink(file).then(function (data) {
      var name = rid() + (/^data:image\/webp/.test(data) ? '.webp' : '.png');
      var r = E.Bridge.call('savePicture', { id: cid, name: name, data: data.slice(data.indexOf(',') + 1) });
      if (!r || !r.ok) throw new Error((r && r.error) || 'Couldn\'t save the picture');
      return 'img/' + name;
    });
  }
  function choose(multiple) {
    return new Promise(function (res) {
      var i = document.createElement('input'); i.type = 'file'; i.accept = 'image/*'; i.multiple = !!multiple;
      i.onchange = function () { res(Array.prototype.slice.call(i.files)); };
      i.click();
    });
  }
  function addPictures(cid) {
    choose(true).then(function (files) {
      if (!files.length) return;
      ui.toast('Adding ' + n(files.length, 'picture') + '…', 60000);
      var first = null, bad = 0, chain = Promise.resolve();
      files.forEach(function (f) { // one at a time, so a big batch doesn't run out of memory
        chain = chain.then(function () { return storePicture(cid, f); }).then(function (img) {
          var c = { id: rid(), front: '', back: '', img: img }; first = first || c.id; C()[cid].cards.push(c);
        }).catch(function () { bad++; });
      });
      chain.then(function () {
        if (first) write(cid);
        ui.toast(bad ? n(bad, 'picture') + ' couldn\'t be opened' : n(files.length, 'picture') + ' added. Now name them.');
        if (first) E.go('card', cid + '|' + first); else E.refresh();
      });
    });
  }

  /* ---------- Library ---------- */
  var lib = VIEWS.library, libBind = BIND.library;
  VIEWS.library = function () {
    var html = lib.apply(this, arguments).replace(/data-act="import" aria-label="Import course"/, 'data-act="add" aria-label="Add"');
    var ds = D.list(); if (!ds.length) return html;
    var at = html.indexOf('</div>') + 6; // right after the title row
    return html.slice(0, at) + '<div class="kicker">Flashcards</div><div class="glass card rowlist">' + ds.map(function (cid) {
      var due = E.dueCount(cid);
      return '<button class="course tap" data-deck="' + esc(cid) + '">' + thumb(cid) + '<div class="grow"><div class="ellipsis">' + esc(C()[cid].title) + '</div><div class="meta">' + n(C()[cid].cards.length, 'card') + (due ? ' · ' + due + ' to study' : '') + '</div></div></button>';
    }).join('') + '</div><div class="kicker">Courses</div>' + html.slice(at);
  };
  BIND.library = function (v) {
    var r = libBind.apply(this, arguments);
    v.addEventListener('click', function (e) { var t = e.target.closest('[data-deck]'); if (t) { E.haptic('tap'); E.go('deck', t.dataset.deck); } });
    return r;
  };
  ACTIONS.newdeck = function () {
    ui.prompt('New deck', '', 'Create').then(function (t) { if (!t) return; var id = D.create(t); if (id) { E.haptic('success'); E.go('deck', id); } });
  };
  ACTIONS.add = function () {
    ui.menu('Add', [
      { label: 'New flashcard deck', icon: 'cards', go: ACTIONS.newdeck },
      { label: 'Import a deck or course file', icon: 'upload', go: ACTIONS.import }
    ]);
  };
  D.imported = function (r) {
    var cid = r.id; S().meta[cid].last = Date.now(); schedule(cid);
    ui.toast((r.replaced ? 'Updated ' : 'Added ') + C()[cid].title);
    if (E.route().name === 'deck' && E.route().arg === cid) E.refresh(); else { E.go('library'); E.go('deck', cid); }
  };

  /* ---------- One deck ---------- */
  VIEWS.deck = function (cid) {
    var m = C()[cid];
    if (!m) return '<div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><h1>Deck not found</h1></div>';
    var due = E.dueCount(cid), ok = ready(cid).length, cards = m.cards;
    var html = '<div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><h1>' + esc(m.title) + '</h1><button class="iconbtn" data-dmenu aria-label="Deck options">' + IC.more + '</button></div>';
    if (!cards.length) return html + '<div class="glass card dways">' + ways() + '</div>';
    if (m.test && m.test >= E.today()) {
      var left = daysTo(m.test), sl = solid(cid);
      html += '<div class="glass card dtest"><div class="row"><div class="grow"><b>' + (left ? n(left, 'day') : 'Today') + '</b><span>' + (left ? 'until the test' : 'is the test') + '</span></div><div><b>' + sl + '</b><span>of ' + ok + ' solid</span></div></div><div class="bar"><i style="width:' + (ok ? Math.round(sl / ok * 100) : 0) + '%"></i></div></div>';
    }
    html += '<div class="kicker">' + (due ? 'Study · ' + due + ' due' : ok ? 'Practice · nothing due' : 'Name your cards first') + '</div><div class="glass card dways">' +
      MODES.map(function (w) { return '<button class="mopt" data-study="' + w[0] + '"' + (ok ? '' : ' disabled') + '>' + IC[w[1]] + '<span class="grow">' + w[2] + '<small>' + w[3] + '</small></span></button>'; }).join('') + '</div>';
    return html + '<div class="kicker row" style="justify-content:space-between"><span>' + n(cards.length, 'card') + '</span><button class="btn small" data-add>' + ic('plus', 16) + 'Add</button></div><div class="glass card rowlist">' + cards.map(function (c) {
      return '<button class="course tap dcard" data-card="' + esc(c.id) + '">' + pic(cid, c, 'dthumb') + '<div class="grow"><div>' + (esc(c.front) || '<span class="muted">No name yet</span>') + '</div>' + (c.back ? '<div class="meta dclip">' + esc(c.back) + '</div>' : c.front ? '<div class="meta">No description yet</div>' : '') + '</div></button>';
    }).join('') + '</div>';
  };
  var MODES = [['cards', 'cards', 'Cards', 'Flip, then say if you knew it'], ['type', 'edit', 'Type it', 'Read the description, type the word'], ['quiz', 'checkCircle', 'Quiz', 'Pick or type the word']];
  function ways() {
    return [['one', 'edit', 'Write a card'], ['pics', 'grid', 'Start from pictures'], ['list', 'cards', 'Paste a list']].map(function (w) {
      return '<button class="mopt" data-way="' + w[0] + '">' + IC[w[1]] + '<span class="grow">' + w[2] + '</span></button>';
    }).join('');
  }
  function way(cid, w) { if (w === 'one') E.go('card', cid + '|'); else if (w === 'pics') addPictures(cid); else pasteList(cid); }
  BIND.deck = function (v, cid) {
    h.bindCommon(v); if (!C()[cid]) return;
    if (S().meta[cid]) S().meta[cid].last = Date.now();
    D.plan(cid); E.save();
    v.addEventListener('click', function (e) {
      var t = e.target.closest('[data-way],[data-study],[data-add],[data-card],[data-dmenu]'); if (!t) return;
      E.haptic('tap'); var d = t.dataset;
      if (d.way) way(cid, d.way);
      else if (d.card) E.go('card', cid + '|' + d.card);
      else if (d.study) study(cid, d.study);
      else if (d.dmenu != null) menu(cid);
      else ui.sheet('<h3>Add cards</h3>' + ways(), function (el) {
        el.addEventListener('click', function (ev) { var b = ev.target.closest('[data-way]'); if (b) { ui.closeSheet(); way(cid, b.dataset.way); } }); // no delay: opening the picture picker needs the tap itself
      });
    });
  };
  function study(cid, mode) {
    if (E.dueCount(cid)) E.Player.startReview(cid, mode);
    else E.Player.startPractice(ready(cid).map(function (c) { return key(cid, c.id); }), cid, mode);
  }
  var ASK = [['', 'The picture, if there is one'], ['name', 'The name'], ['text', 'The description']];
  function menu(cid) {
    var m = C()[cid];
    ui.menu(m.title, [
      { label: 'Rename', icon: 'edit', go: function () { ui.prompt('Rename deck', m.title).then(function (t) { if (t) { m.title = t; write(cid); E.refresh(); } }); } },
      { label: m.test ? 'Change test date' : 'Set a test date', icon: 'clock', go: function () { testDate(cid); } },
      m.cards.length ? { label: 'What to show first', icon: 'cards', go: function () { ui.menu('Show first', ASK.map(function (a) { return { label: a[1], sel: (m.ask || '') === a[0], go: function () { m.ask = a[0]; write(cid); } }; })); } } : null,
      m.cards.length ? { label: 'Save as a file to share', icon: 'download', go: function () {
        E.Bridge.async('exportDeck', { id: cid, name: (m.title.replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '') || 'deck') + '.zip' }).then(function (r) { if (r && r.ok) ui.toast('Deck saved'); else if (r && !r.cancelled) ui.toast('Couldn\'t save: ' + (r.error || '')); });
      } } : null,
      { label: 'Delete deck', icon: 'trash', danger: true, go: function () {
        ui.confirm('Delete ' + m.title + '?', 'Its ' + n(m.cards.length, 'card') + ' and pictures are gone for good.', 'Delete', true).then(function (ok) {
          if (!ok) return;
          E.Bridge.call('deleteCourse', { id: cid }); delete C()[cid]; delete S().meta[cid];
          ['srs', 'miss', 'edits'].forEach(function (b) { Object.keys(S()[b] || {}).forEach(function (k) { if (k.split('|')[0] === cid) delete S()[b][k]; }); });
          E.save(true); E.go('library'); ui.toast('Deck deleted');
        });
      } }
    ]);
  }

  function testDate(cid) {
    var m = C()[cid];
    ui.sheet('<h3>Test date</h3><p class="muted small">Every card comes up once more in the last days before it.</p><input type="date" class="field" aria-label="Test date" min="' + L.addDays(E.today(), 1) + '" value="' + esc(m.test || '') + '"><div class="btnrow"><button class="btn" data-a="0">' + (m.test ? 'Remove date' : 'Cancel') + '</button><button class="btn primary" data-a="1">Save</button></div>', function (el) {
      el.addEventListener('click', function (e) {
        var b = e.target.closest('[data-a]'); if (!b) return;
        var v = el.querySelector('input').value;
        if (b.dataset.a === '1') { if (!v || v <= E.today()) { ui.toast('Pick a day after today'); return; } m.test = v; } else delete m.test;
        write(cid); D.plan(cid); E.save(); ui.closeSheet(); E.refresh();
      });
    });
  }

  /* ---------- Paste a list ---------- */
  function pasteList(cid) {
    ui.sheet('<h3>Paste a list</h3><p class="muted small">One card per line: name - description</p><textarea class="field ta" rows="8" aria-label="Your list" placeholder="Trilobite - Sea animal with a hard shell in three parts"></textarea><p class="muted small dcount" aria-live="polite"></p><div class="btnrow"><button class="btn" data-a="0">Cancel</button><button class="btn primary" data-a="1" disabled>Add</button></div>', function (el) {
      var ta = el.querySelector('textarea'), note = el.querySelector('.dcount'), go = el.querySelector('[data-a="1"]'), got = L.parseCards('');
      ta.addEventListener('input', function () {
        got = L.parseCards(ta.value); go.disabled = !got.cards.length; go.textContent = got.cards.length ? 'Add ' + n(got.cards.length, 'card') : 'Add';
        note.textContent = got.skipped.length ? 'Needs a dash after the name: ' + got.skipped.slice(0, 2).map(function (s) { return '“' + s.slice(0, 40) + '”'; }).join(', ') + (got.skipped.length > 2 ? ' and ' + (got.skipped.length - 2) + ' more' : '') : '';
      });
      setTimeout(function () { ta.focus(); }, 350);
      el.addEventListener('click', function (e) {
        var b = e.target.closest('[data-a]'); if (!b) return;
        if (b.dataset.a === '1') {
          got.cards.forEach(function (c) { C()[cid].cards.push({ id: rid(), front: c.front, back: c.back }); });
          if (!write(cid)) return;
          schedule(cid); E.haptic('success'); ui.toast(n(got.cards.length, 'card') + ' added');
        }
        ui.closeSheet(); E.refresh();
      });
    });
  }

  /* ---------- Write or change one card ---------- */
  function form(cid, c) {
    return '<button class="dpic' + (c.img ? ' has' : '') + '" data-pic>' + (c.img ? pic(cid, c, '') + '<span class="dpicx" data-nopic role="button" aria-label="Remove picture">' + ic('close', 18) + '</span>' : ic('plus', 22) + '<span>Add a picture</span>') + '</button>' +
      '<input class="field" data-f="front" placeholder="Name" aria-label="Name" autocapitalize="sentences" value="' + esc(c.front || '') + '">' +
      '<textarea class="field ta" data-f="back" rows="4" placeholder="Description" aria-label="Description">' + esc(c.back || '') + '</textarea>';
  }
  /** Keeps the card in step with the fields; saving happens by itself on every way out. */
  function editor(root, cid, c, changed) {
    var isNew = !find(cid, c.id), was = JSON.stringify([c.front, c.back, c.img]);
    function read() { root.querySelectorAll('[data-f]').forEach(function (f) { c[f.dataset.f] = f.value.trim(); }); }
    var ed = {
      save: function () {
        if (!C()[cid] || ed.gone) return;
        read();
        if (JSON.stringify([c.front, c.back, c.img]) === was) return;
        if (isNew) { if (!c.front && !c.back && !c.img) return; C()[cid].cards.push(c); isNew = false; }
        c.at = Date.now(); was = JSON.stringify([c.front, c.back, c.img]); write(cid); schedule(cid);
      }
    };
    root.addEventListener('click', function (e) {
      if (e.target.closest('[data-nopic]')) { read(); delete c.img; E.haptic('tick'); changed(); return; }
      if (e.target.closest('[data-pic]')) {
        choose(false).then(function (f) { return f[0] && storePicture(cid, f[0]); }).then(function (img) { if (!img) return; read(); c.img = img; changed(); }).catch(function (x) { ui.toast(x.message, 4000); });
      }
    });
    root.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.matches('input')) { e.preventDefault(); root.querySelector('textarea').focus(); } });
    return ed;
  }
  function waiting(cid, except) { return C()[cid].cards.filter(function (c) { return !L.cardReady(c) && c.id !== except; }); }
  var draft = null, redraw = false; // the new card on screen, kept while its picture is added
  VIEWS.card = function (arg) {
    var cid = arg.split('|')[0], id = arg.slice(cid.length + 1), m = C()[cid], c = m && (id ? find(cid, id) : (draft = draft && draft.cid === cid ? draft : { cid: cid, c: { id: rid(), front: '', back: '' } }).c);
    var head = '<div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><h1>' + (id ? 'Card' : 'New card') + '</h1>';
    if (!c) return head + '</div><div class="muted">This card is gone.</div>';
    var left = id ? waiting(cid, id).length : 0;
    return head + (id ? '<button class="iconbtn" data-del aria-label="Delete card">' + IC.trash + '</button>' : '') + '</div><div class="dform">' + form(cid, c) +
      '<button class="btn primary block" data-next>' + (left ? 'Next · ' + left + ' left to name' : id ? 'Done' : 'Add and keep going') + '</button></div>';
  };
  BIND.card = function (v, arg) {
    h.bindCommon(v);
    var cid = arg.split('|')[0], id = arg.slice(cid.length + 1), c = C()[cid] && (id ? find(cid, id) : draft && draft.c); if (!c) return;
    var ed = editor(v, cid, c, function () { redraw = true; E.refresh(); redraw = false; });
    function hidden() { if (document.hidden) ed.save(); }
    document.addEventListener('visibilitychange', hidden, true);
    E._cleanup.push(function () { document.removeEventListener('visibilitychange', hidden, true); ed.save(); if (!id && !redraw) draft = null; });
    v.querySelector('[data-next]').onclick = function () {
      ed.save(); E.haptic('success');
      if (!id) {
        if (!find(cid, c.id)) { ui.toast('Write a name first'); return; }
        ui.toast('Added · ' + n(C()[cid].cards.length, 'card')); E.refresh();
        var f = document.querySelector('#view [data-f="front"]'); if (f) f.focus();
        return;
      }
      var nx = waiting(cid, id)[0];
      if (nx) E.go('card', cid + '|' + nx.id, { replace: true }); else E.back();
    };
    var del = v.querySelector('[data-del]');
    if (del) del.onclick = function () {
      var cards = C()[cid].cards, at = cards.indexOf(c), k = key(cid, id), it = S().srs[k];
      ed.gone = true; cards.splice(at, 1); delete S().srs[k]; delete S().miss[k]; write(cid); E.save(); E.haptic('tick'); E.back();
      ui.actionToast('Card deleted', 'Undo', function () { if (!C()[cid]) return; cards.splice(at, 0, c); if (it) S().srs[k] = it; write(cid); schedule(cid); E.refresh(); });
    };
    if (!id && !c.front && !c.img) v.querySelector('[data-f="front"]').focus({ preventScroll: true });
  };

  /* ---------- Studying ---------- */
  function side(cid, c, parts, hint) {
    var words = '';
    if (parts.name && c.front) words += '<div class="dname">' + esc(c.front) + '</div>';
    if (parts.text && c.back) words += '<div class="dtext">' + esc(c.back) + '</div>';
    return '<div class="dface">' + (parts.img ? pic(cid, c, 'dimg') : '') + words + '</div>' + (hint ? '<div class="tap">Tap to flip</div>' : '');
  }
  /** The first side shows one thing to recall from; the other side always shows the whole card. */
  D.firstSide = function (c, ask) {
    if (ask === 'text' && c.back) return { text: 1 };
    if (ask === 'name' && c.front) return { name: 1 };
    return c.img ? { img: 1 } : c.front ? { name: 1 } : { text: 1 };
  };
  /** The word is asked for from its description (or its picture when it has none). */
  function ask(cid, c, wrap, entry, p) {
    var it = S().srs[key(cid, c.id)], names = {}, others = [];
    ready(cid).forEach(function (x) { var k = (x.front || '').toLowerCase(); if (x.front && k !== c.front.toLowerCase() && !names[k]) { names[k] = 1; others.push(x.front); } });
    var known = it && (it.reps || 0) >= 2 && it.s >= 4, pick = p.mode === 'quiz' && others.length && !known; // words already known well get typed
    var opts = pick ? L.shuffle(L.shuffle(others).slice(0, 3).concat(c.front)) : [], done = false;
    wrap.innerHTML = '<div class="glass card dask">' + (c.back ? '<div>' + esc(L.hideName(c.back, c.front)) + '</div>' : pic(cid, c, 'dimg')) + '</div>' +
      (pick ? '<div class="opts">' + opts.map(function (o, i) { return '<button class="opt" data-o="' + i + '"><span class="key">' + (i + 1) + '</span><span>' + esc(o) + '</span></button>'; }).join('') + '</div>' : '<input class="field dtype" aria-label="Type the word" placeholder="Type the word" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="done">') + '<div class="dfb" aria-live="polite"></div>';
    function settle(verdict, said) {
      if (done) return; done = true;
      var ok = verdict !== 'no';
      wrap.querySelector('.dfb').innerHTML = '<div class="glass card dres ' + (ok ? 'ok' : 'no') + '">' + (c.back ? pic(cid, c, 'dthumb') : '') + '<div class="grow"><b>' + (verdict === 'right' ? 'Right' : verdict === 'close' ? 'Right, spelled ' + esc(c.front) : esc(c.front)) + '</b>' + (!ok && said ? '<small>You ' + (pick ? 'picked ' : 'typed ') + esc(said) + '</small>' : '') + '</div>' + (!ok && !pick && said ? '<button class="btn small" data-knew>I was right</button>' : '') + '</div>';
      var grade = ok ? (pick || verdict === 'close' ? 2 : 3) : 1; // picking from a list is easier than recalling, so it counts for a little less
      var kn = wrap.querySelector('[data-knew]'); if (kn) kn.onclick = function () { grade = 3; next(); };
      p.footer('Next', true, next); E.haptic(ok ? 'success' : 'error');
      var gone = false; function next() { if (gone) return; gone = true; p.record(entry, grade >= 2, grade); p.advance(); }
      wrap.scrollIntoView({ block: 'end' });
    }
    if (pick) {
      p.footer('', false, null, true);
      wrap.querySelector('.opts').addEventListener('click', function (e) {
        var b = e.target.closest('[data-o]'); if (!b || done) return;
        var said = opts[+b.dataset.o], ok = said === c.front;
        wrap.querySelectorAll('.opt').forEach(function (x) { x.disabled = true; if (opts[+x.dataset.o] === c.front) x.classList.add('right'); });
        if (!ok) b.classList.add('wrong');
        settle(ok ? 'right' : 'no', said);
      });
      return;
    }
    var inp = wrap.querySelector('input');
    function check() { if (done) return; inp.readOnly = true; inp.blur(); settle(L.typedName(c.front, inp.value), inp.value.trim()); }
    function foot() { if (!done) p.footer(inp.value.trim() ? 'Check' : 'I don\'t know', true, check); }
    inp.addEventListener('input', foot); foot();
    inp.addEventListener('keydown', function (e) { if (e.key === 'Enter' && inp.value.trim()) { e.preventDefault(); e.stopPropagation(); check(); } });
    inp.focus({ preventScroll: true });
  }
  D.renderCard = function (entry, wrap, p) {
    var c = find(entry.cid, entry.card.id) || entry.card, cid = entry.cid, at = 0;
    if ((p.mode === 'type' || p.mode === 'quiz') && c.front) { ask(cid, c, wrap, entry, p); return { graded: false, custom: true }; }
    wrap.innerHTML = '<div class="flash deckflash"><div class="inner"><div class="face front glass">' + side(cid, c, D.firstSide(c, C()[cid].ask), true) + '</div><div class="face back glass">' + side(cid, c, { img: 1, name: 1, text: 1 }) + '</div></div></div>' +
      '<div class="grades g2" style="display:none"><button class="btn g1" data-g="1">Not yet</button><button class="btn g5" data-g="3">Got it</button></div>';
    var flash = wrap.querySelector('.flash'), grades = wrap.querySelector('.grades');
    function flip() {
      if (flash.classList.contains('flipped')) return;
      flash.classList.add('flipped'); E.haptic('tick'); grades.style.display = ''; p.footer('', false, null, true); p.touch(); at = Date.now();
    }
    flash.onclick = flip; p.footer('Show answer', true, flip);
    grades.addEventListener('click', function (e) {
      var b = e.target.closest('[data-g]'); if (!b || Date.now() - at < 300) return;
      var foot = document.querySelector('#player .pfoot'); if (foot) foot.style.display = '';
      p.record(entry, +b.dataset.g >= 2, +b.dataset.g); p.advance();
    });
    return { graded: false, custom: true };
  };
  D.playerMenu = function (en) {
    ui.menu('This card', [
      { label: 'Edit card', icon: 'edit', go: function () { editSheet(en.cid, en.card.id); } },
      { label: 'Skip until tomorrow', icon: 'clock', go: function () { E.Player.buryCurrent(); } }
    ]);
  };
  function editSheet(cid, id) {
    var c = find(cid, id); if (!c) return;
    ui.sheet('<h3>Edit card</h3><div class="dform">' + form(cid, c) + '<button class="btn primary block" data-done>Done</button></div>', function (el) {
      var ed = editor(el.querySelector('.dform'), cid, c, function () {
        var t = el.querySelector('.dform'), btn = t.querySelector('[data-done]'); t.innerHTML = form(cid, c); t.appendChild(btn);
      });
      el.querySelector('[data-done]').onclick = function () { ui.closeSheet(); };
      el._onClose = function () { ed.save(); E.Player.rerender(); };
    });
  }
})();
