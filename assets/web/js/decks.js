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
  function find(cid, id) { return ((C()[cid] || {}).cards || []).filter(function (c) { return c.id === id; })[0]; }
  function names(cid) { var seen = {}; return ready(cid).map(function (c) { return c.front; }).filter(function (f) { var k = (f || '').toLowerCase(); if (!k || seen[k]) return false; return (seen[k] = 1); }); }
  function ready(cid) { return (C()[cid].cards || []).filter(L.cardReady); }
  function write(cid) {
    var m = Object.assign({}, C()[cid]); delete m._base;
    var r = E.Bridge.call('saveDeck', { deck: JSON.stringify(m) });
    if (!r || !r.ok) { ui.toast('Couldn\'t save: ' + ((r && r.error) || 'try again'), 4000); return false; }
    return true;
  }
  /** A starter deck comes with the app. Its cards wait until its Study button is pressed, so nobody finds a pile they didn't ask for. */
  function begun(cid) { var m = C()[cid]; return !m.starter || (m.cards || []).some(function (c) { return S().srs[key(cid, c.id)]; }); }
  /** Every finished card starts today. */
  function schedule(cid) {
    ready(cid).forEach(function (c) { var k = key(cid, c.id); if (!S().srs[k]) S().srs[k] = L.newItem(E.today()); });
    E.save();
  }
  /** With a test date, cards that would come back too late are moved up to the last days before it. */
  D.plan = function (only) {
    (only ? [only] : Object.keys(C()).filter(D.is)).filter(begun).forEach(function (cid) {
      ready(cid).forEach(function (c) { var k = key(cid, c.id); if (!S().srs[k]) S().srs[k] = L.newItem(E.today()); });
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
  function pic(cid, c, cls, open) { if (c.box && E.Labels.on(c)) return E.Labels.picture(cid, c, cls, open); return c.img ? '<img class="' + cls + '" src="' + esc(E.url(cid, c.img)) + '" alt="">' : ''; }
  function thumb(cid) {
    var c = (C()[cid].cards || []).filter(function (x) { return x.img; })[0];
    return c ? pic(cid, { img: c.img }, 'dthumb') : '<span class="dthumb">' + ic('cards', 24) + '</span>';
  }

  /* ---------- Pictures: made smaller on the phone, so a deck stays light ---------- */
  function shrink(file, side) {
    return new Promise(function (res, rej) {
      var u = URL.createObjectURL(file), im = new Image();
      im.onload = function () {
        var k = Math.min(1, (side || 1200) / Math.max(im.naturalWidth, im.naturalHeight)), cv = document.createElement('canvas');
        cv.width = Math.max(1, Math.round(im.naturalWidth * k)); cv.height = Math.max(1, Math.round(im.naturalHeight * k));
        cv.getContext('2d').drawImage(im, 0, 0, cv.width, cv.height); URL.revokeObjectURL(u);
        res(cv.toDataURL('image/webp', 0.85));
      };
      im.onerror = function () { URL.revokeObjectURL(u); rej(new Error('That picture type can\'t be opened')); };
      im.src = u;
    });
  }
  function storePicture(cid, file, side) {
    return shrink(file, side).then(function (data) {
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

  D.kit = { find: find, key: key, rid: rid, write: write, begun: begun, schedule: schedule, storePicture: storePicture, choose: choose }; // for labels.js
  /** The rows of a deck: a labeled picture is one row, however many labels it has. */
  function rowsOf(cid, cards) {
    var seen = {};
    return cards.map(function (c) {
      if (c.box) {
        if (seen[c.img]) return ''; seen[c.img] = 1; var all = cards.filter(function (x) { return x.box && x.img === c.img; });
        return '<button class="course tap dcard" data-label="' + esc(c.img) + '">' + pic(cid, { img: c.img }, 'dthumb') + '<div class="grow"><div>Picture with ' + n(all.length, 'label') + '</div><div class="meta dclip">' + esc(all.map(function (x) { return x.front || 'no name yet'; }).join(', ')) + '</div></div></button>';
      }
      return '<button class="course tap dcard" data-card="' + esc(c.id) + '">' + pic(cid, c, 'dthumb') + '<div class="grow"><div>' + (esc(c.front) || '<span class="muted">No name yet</span>') + '</div>' + (c.back ? '<div class="meta dclip">' + esc(c.back) + '</div>' : c.front ? '<div class="meta">No description yet</div>' : '') + '</div></button>';
    }).join('');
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
    var html = '<div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><h1' + (m.title.length > 22 ? ' class="longname"' : '') + '>' + esc(m.title) + '</h1><button class="iconbtn" data-dmenu aria-label="Deck options">' + IC.more + '</button></div>';
    if (!cards.length) return html + '<div class="glass card empty">' + IC.cards + '<div class="small">Paste your class notes, write cards one at a time, or start from pictures.</div><button class="btn primary" style="margin-top:16px" data-add>' + ic('plus', 18) + 'Add cards</button></div>';
    if (m.test && m.test >= E.today()) {
      var left = daysTo(m.test), sl = solid(cid);
      html += '<div class="glass card dtest"><div class="row"><div class="grow"><b>' + (left ? n(left, 'day') : 'Today') + '</b><span>' + (left ? 'until the test' : 'is the test') + '</span></div><div><b>' + sl + '</b><span>of ' + ok + ' solid</span></div></div><div class="bar"><i style="width:' + (ok ? Math.round(sl / ok * 100) : 0) + '%"></i></div></div>';
    }
    var md = mode();
    html += '<div class="glass card dstudy"><button class="btn primary block" data-study' + (ok ? '' : ' disabled') + '>' + ic('play', 18) + (due || (ok && !begun(cid)) ? 'Study ' + n(due || ok, 'card') : ok ? 'Practice ' + (ok === 1 ? '1 card' : 'all ' + ok) : 'Name your cards first') + '</button>' +
      '<div class="dmodes" role="group" aria-label="Study with">' + MODES.map(function (w) { return '<button data-mode="' + w[0] + '" aria-pressed="' + (md === w[0]) + '" class="' + (md === w[0] ? 'on' : '') + '">' + w[1] + '</button>'; }).join('') + '</div></div>';
    return html + '<div class="kicker row" style="justify-content:space-between"><span>' + n(cards.length, 'card') + '</span><button class="btn small" data-add>' + ic('plus', 16) + 'Add</button></div><div class="glass card rowlist">' + rowsOf(cid, cards) + '</div>';
  };
  var MODES = [['cards', 'Cards'], ['type', 'Type'], ['quiz', 'Quiz'], ['game', 'Game']];
  /** The way used last is the one the Study button starts. */
  function mode() { var m = S().deckMode; return MODES.some(function (w) { return w[0] === m; }) ? m : 'cards'; }
  BIND.deck = function (v, cid) {
    h.bindCommon(v); if (!C()[cid]) return;
    if (S().meta[cid]) S().meta[cid].last = Date.now();
    D.plan(cid); E.save();
    v.addEventListener('click', function (e) {
      var t = e.target.closest('[data-mode],[data-study],[data-add],[data-card],[data-label],[data-dmenu]'); if (!t) return;
      E.haptic('tap'); var d = t.dataset;
      if (d.mode) { S().deckMode = d.mode; E.save(); v.querySelectorAll('[data-mode]').forEach(function (b) { var on = b === t; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); }
      else if (d.card) E.go('card', cid + '|' + d.card);
      else if (d.label) E.go('label', cid + '|' + d.label);
      else if (d.study != null) study(cid, mode());
      else if (d.dmenu != null) menu(cid);
      else E.go('cardlist', cid);
    });
  };
  function study(cid, mode) {
    if (mode === 'game') {
      if (names(cid).length < 3) { ui.toast('Games need at least 3 named cards'); return; }
      ui.menu('Game', [
        { label: 'Fossil dig', icon: 'search', go: function () { study(cid, 'dig'); } },
        { label: 'Falling rocks', icon: 'down', go: function () { study(cid, 'rocks'); } },
        { label: 'Two players', icon: 'trophy', go: function () { E.Duel.setup(cid); } }
      ]);
      return;
    }
    if (!begun(cid)) schedule(cid);
    if (E.dueCount(cid)) E.Player.startReview(cid, mode);
    else E.Player.startPractice(ready(cid).map(function (c) { return key(cid, c.id); }), cid, mode);
  }
  var ASK = [['', 'The picture, if there is one'], ['name', 'The name'], ['text', 'The description']];
  function menu(cid) {
    var m = C()[cid];
    ui.menu(m.title, [
      { label: 'Rename', icon: 'edit', go: function () { ui.prompt('Rename deck', m.title).then(function (t) { if (t) { m.title = t; write(cid); E.refresh(); } }); } },
      { label: m.test ? 'Change test date' : 'Set a test date', icon: 'clock', go: function () { testDate(cid); } },
      m.cards.length ? { label: 'What to show first', icon: 'cards', go: function () { ui.menu('Show first', ASK.map(function (a) { return { label: a[1], sel: (m.ask || '') === a[0], go: function () { m.ask = a[0]; write(cid); E.refresh(); } }; })); } } : null,
      m.cards.length ? { label: 'Save as a file to share', icon: 'download', go: function () {
        E.Bridge.async('exportDeck', { id: cid, name: (m.title.replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '') || 'deck') + '.zip' }).then(function (r) { if (r && r.ok) ui.toast('Deck saved'); else if (r && !r.cancelled) ui.toast('Couldn\'t save: ' + (r.error || '')); });
      } } : null,
      { label: 'Delete deck', icon: 'trash', danger: true, go: function () {
        ui.confirm('Delete ' + m.title + '?', 'Its ' + n(m.cards.length, 'card') + ' wait in Settings → Recently removed for 30 days.', 'Delete', true).then(function (ok) { if (ok) E.toBin(cid); });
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
        write(cid); if (m.test) schedule(cid); D.plan(cid); E.save(); ui.closeSheet(); E.refresh();
      });
    });
  }

  /* ---------- Paste a list ---------- */
  var listText = {}; // per deck, kept while switching to one card and back
  function addTabs(cid, one) {
    return '<div class="dmodes dadd">' + [['cardlist', 'List', !one], ['card', 'One card', one]].map(function (t) { return '<button data-tabto="' + t[0] + '" aria-pressed="' + t[2] + '" class="' + (t[2] ? 'on' : '') + '">' + t[1] + '</button>'; }).join('') + '</div>';
  }
  function bindTabs(v, cid) {
    v.addEventListener('click', function (e) {
      var t = e.target.closest('[data-tabto]'); if (t && !t.classList.contains('on')) { E.haptic('tick'); E.go(t.dataset.tabto, t.dataset.tabto === 'card' ? cid + '|' : cid, { replace: true }); }
      if (e.target.closest('[data-pics]')) addPictures(cid);
      if (e.target.closest('[data-labels]')) E.Labels.start(cid);
    });
  }
  VIEWS.cardlist = function (cid) {
    var head = '<div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><h1>Add cards</h1></div>';
    if (!C()[cid]) return head;
    return head + addTabs(cid, false) + '<div class="dform"><p class="muted small" style="margin:0">One card per line: name - description</p><textarea class="field ta dlist" rows="9" aria-label="Your list" placeholder="Trilobite - Sea animal with a hard shell in three parts">' + esc(listText[cid] || '') + '</textarea><p class="muted small dcount" aria-live="polite"></p><button class="btn primary block" data-make disabled>Add</button><button class="btn ghost block" data-pics>Start from pictures</button><button class="btn ghost block" data-labels>Label a picture</button></div>';
  };
  BIND.cardlist = function (v, cid) {
    h.bindCommon(v); if (!C()[cid]) return; bindTabs(v, cid);
    var ta = v.querySelector('textarea'), note = v.querySelector('.dcount'), go = v.querySelector('[data-make]'), got;
    function look() {
      listText[cid] = ta.value; got = L.parseCards(ta.value); go.disabled = !got.cards.length; go.textContent = got.cards.length ? 'Add ' + n(got.cards.length, 'card') : 'Add';
      note.textContent = got.skipped.length ? 'Needs a dash after the name: ' + got.skipped.slice(0, 2).map(function (s) { return '“' + s.slice(0, 40) + '”'; }).join(', ') + (got.skipped.length > 2 ? ' and ' + (got.skipped.length - 2) + ' more' : '') : '';
    }
    ta.addEventListener('input', look); look();
    go.onclick = function () {
      var cards = C()[cid].cards, had = cards.length;
      got.cards.forEach(function (c) { cards.push({ id: rid(), front: c.front, back: c.back, at: Date.now() }); });
      if (!write(cid)) { cards.length = had; return; } // the list is still there to try again
      listText[cid] = got.skipped.join('\n'); if (begun(cid)) schedule(cid); E.haptic('success'); ui.toast(n(got.cards.length, 'card') + ' added');
      if (listText[cid]) E.refresh(); else E.back(); // lines that weren't cards stay, ready to be fixed
    };
  };

  /* ---------- Write or change one card ---------- */
  function form(cid, c) {
    return (c.box ? pic(cid, c, 'dimg', true) : '<button class="dpic' + (c.img ? ' has' : '') + '" data-pic>' + (c.img ? pic(cid, c, '') + '<span class="dpicx" data-nopic role="button" aria-label="Remove picture">' + ic('close', 18) + '</span>' : ic('plus', 22) + '<span>Add a picture</span>') + '</button>') +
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
        c.at = Date.now(); if (C()[cid].starter) c.mine = true; was = JSON.stringify([c.front, c.back, c.img]); write(cid); if (begun(cid)) schedule(cid);
      }
    };
    root.addEventListener('click', function (e) {
      if (e.target.closest('[data-nopic]')) { read(); delete c.img; E.haptic('tick'); changed(); return; }
      if (e.target.closest('[data-pic]')) {
        choose(false).then(function (f) { return f[0] && storePicture(cid, f[0]); }).then(function (img) { if (!img || !C()[cid]) return; read(); c.img = img; ed.save(); changed(); }).catch(function (x) { ui.toast(x.message, 4000); });
      }
    });
    root.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.matches('input')) { e.preventDefault(); root.querySelector('textarea').focus(); } });
    return ed;
  }
  function waiting(cid, except) { return C()[cid].cards.filter(function (c) { return !c.box && !L.cardReady(c) && c.id !== except; }); }
  var draft = null, redraw = false; // the new card on screen, kept while its picture is added
  VIEWS.card = function (arg) {
    var cid = arg.split('|')[0], id = arg.slice(cid.length + 1), m = C()[cid], c = m && (id ? find(cid, id) : (draft = draft && draft.cid === cid ? draft : { cid: cid, c: { id: rid(), front: '', back: '' } }).c);
    var head = '<div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><h1>' + (id ? 'Card' : 'Add cards') + '</h1>';
    if (!c) return head + '</div><div class="muted">This card is gone.</div>';
    var left = id ? waiting(cid, id).length : 0;
    return head + (id ? '<button class="iconbtn" data-del aria-label="Delete card">' + IC.trash + '</button>' : '') + '</div>' + (id ? '' : addTabs(cid, true)) + '<div class="dform">' + form(cid, c) +
      '<button class="btn primary block" data-next>' + (left ? 'Next · ' + left + ' left to name' : id ? 'Done' : 'Add and keep going') + '</button>' + (id ? '' : '<button class="btn ghost block" data-pics>Start from pictures</button><button class="btn ghost block" data-labels>Label a picture</button>') + '</div>';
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
      ed.gone = true; cards.splice(at, 1); if (C()[cid].starter) C()[cid].gone = (C()[cid].gone || []).concat(id); delete S().srs[k]; delete S().miss[k]; write(cid); E.save(); E.haptic('tick'); E.back();
      ui.actionToast('Card deleted', 'Undo', function () { if (!C()[cid]) return; if (!find(cid, id)) C()[cid].cards.splice(at, 0, c); if (C()[cid].gone) C()[cid].gone = C()[cid].gone.filter(function (x) { return x !== id; }); if (it) S().srs[k] = it; write(cid); if (begun(cid)) schedule(cid); E.refresh(); });
    };
    if (!id) bindTabs(v, cid);
    if (!id && !c.front && !c.img) v.querySelector('[data-f="front"]').focus({ preventScroll: true });
  };

  /* ---------- Studying ---------- */
  function side(cid, c, parts, hint) {
    var words = '';
    if (parts.name && c.front) words += '<div class="dname">' + esc(c.front) + '</div>';
    if (parts.text && c.back) words += '<div class="dtext">' + esc(c.back) + '</div>';
    return '<div class="dface">' + (parts.img ? pic(cid, c, 'dimg', !!parts.name) : '') + words + '</div>' + (hint ? '<div class="tap">Tap to flip</div>' : '');
  }
  /** The first side shows one thing to recall from; the other side always shows the whole card. */
  D.firstSide = function (c, ask) {
    if (ask === 'text' && c.back) return { text: 1 };
    if (ask === 'name' && c.front) return { name: 1 };
    return c.img ? { img: 1 } : c.front ? { name: 1 } : { text: 1 };
  };
  /** The word is asked for from what the deck shows first: its picture, or its description (also when that is all there is). */
  function ask(cid, c, wrap, entry, p) {
    if (c.box && C()[cid].ask === 'name' && (p.mode === 'quiz' || p.mode === 'type') && E.Labels.canSpot(cid, c)) { E.Labels.spot(cid, c, wrap, entry, p); return; } // the name is shown, its place on the picture is asked
    var it = S().srs[key(cid, c.id)], others = L.lookalikes(c.front, c.back, c.box ? E.Labels.near(cid, c, ready(cid)) : ready(cid));
    var game = p.mode === 'dig' || p.mode === 'rocks', known = it && (it.reps || 0) >= 1 && it.s >= 1.2, pick = others.length && (game || p.mode === 'quiz' && !known); // the quiz lets you pick a new word, and has you type one you got before
    var opts = pick ? L.shuffle(others.concat(c.front)) : [], done = false, seen = !!c.img && (!C()[cid].ask || !c.back || !!c.box), helped = false; // seen: asked from the picture
    var text = c.back ? L.hideName(c.back, c.front) : '', scene = game && pick ? E.Games.scene(p.mode, p.session, text, seen ? pic(cid, c, 'rockpic') : '') : '';
    wrap.innerHTML = (scene || '') + (scene && p.mode === 'rocks' && (seen || text) ? '' : '<div class="glass card dask' + (seen ? ' seen' : '') + '">' + (seen ? pic(cid, c, 'dimg') + (text ? '<button class="hintbtn" data-words>' + ic('bulb', 16) + 'Show the description</button>' : '') : '<div>' + esc(text) + '</div>') + '</div>') +
      (pick ? '<div class="opts' + (scene ? ' dpair' : '') + '">' + opts.map(function (o, i) { return '<button class="opt" data-o="' + i + '"><span class="key">' + (i + 1) + '</span><span>' + esc(o) + '</span></button>'; }).join('') + '</div>' : '<input class="field dtype" aria-label="Type the word" placeholder="Type the word" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="done">') + '<div class="dfb" aria-live="polite"></div>';
    var words = wrap.querySelector('[data-words]');
    if (words) words.onclick = function () { helped = true; E.haptic('tick'); words.outerHTML = '<div class="dhelp">' + esc(text) + '</div>'; };
    function settle(verdict, said) {
      if (done) return; done = true;
      var ok = verdict !== 'no'; if (c.box) E.Labels.reveal(wrap);
      if (scene) E.Games.answered(p.mode, p.session, entry.key, ok, wrap);
      if (scene && ok) { E.haptic('success'); wrap.querySelectorAll('.opt').forEach(function (x) { x.disabled = true; }); setTimeout(function () { if (E.Player._cur() === p.session && wrap.isConnected) { p.record(entry, true, 2); p.advance(); } }, 700); return; }
      // the other half of the card, big enough to learn from: the picture after a description, the description after a picture
      var rest = !seen && c.img ? pic(cid, c, 'dimg') : seen && text && !helped ? '<div class="dhelp">' + esc(c.back) + '</div>' : '';
      wrap.querySelector('.dfb').innerHTML = '<div class="glass card dres ' + (ok ? 'ok' : 'no') + '">' + '<div class="grow"><b>' + (verdict === 'right' ? 'Right' : verdict === 'close' ? 'Right, spelled ' + esc(c.front) : esc(c.front)) + '</b>' + (!ok && said ? '<small>You ' + (pick ? 'picked ' : 'typed ') + esc(said) + '</small>' : '') + '</div>' + (!ok && !pick && said ? '<button class="btn small" data-knew>I was right</button>' : '') + rest + '</div>';
      if (words && words.isConnected) words.remove();
      if (seen && pick) wrap.querySelectorAll('.opt').forEach(function (x) { if (!x.classList.contains('right') && !x.classList.contains('wrong')) x.remove(); }); // room for the picture beside its name
      var grade = ok ? (pick || helped || verdict === 'close' ? 2 : 3) : 1; // picking from a list, or with the description open, is easier than recalling, so it counts for a little less
      var kn = wrap.querySelector('[data-knew]'); if (kn) kn.onclick = function () { grade = 3; next(); };
      p.session.shownAt = Date.now(); // a double tap on Check doesn't skip the answer
      p.footer('Next', true, next); E.haptic(ok ? 'success' : 'error');
      var gone = false; function next() { if (gone) return; gone = true; p.record(entry, grade >= 2, grade); p.advance(); }
      wrap.scrollIntoView({ block: 'end' });
    }
    if (pick) {
      p.footer('', false, null, true);
      if (scene) E.Games.run(p.mode, p.session, wrap, function () { wrap.querySelectorAll('.opt').forEach(function (x) { x.disabled = true; if (opts[+x.dataset.o] === c.front) x.classList.add('right'); }); settle('no', ''); });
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
    function check() { if (done) return; inp.readOnly = true; inp.blur(); settle(L.typedName(c.front, inp.value, c.also), inp.value.trim()); }
    function foot() { if (!done) p.footer(inp.value.trim() ? 'Check' : 'I don\'t know', true, check); }
    inp.addEventListener('input', foot); foot();
    inp.addEventListener('keydown', function (e) { if (e.key === 'Enter' && inp.value.trim()) { e.preventDefault(); e.stopPropagation(); check(); } });
    inp.focus({ preventScroll: true });
  }
  D.renderCard = function (entry, wrap, p) {
    var c = find(entry.cid, entry.card.id) || entry.card, cid = entry.cid, at = 0;
    if (p.mode && p.mode !== 'cards' && c.front) { ask(cid, c, wrap, entry, p); return { graded: false, custom: true }; }
    wrap.innerHTML = '<div class="flash deckflash"><div class="inner"><div class="face front glass">' + side(cid, c, D.firstSide(c, C()[cid].ask), true) + '</div><div class="face back glass">' + side(cid, c, { img: 1, name: 1, text: 1 }) + '</div></div></div>' +
      '<div class="grades g2" style="display:none"><button class="btn g1" data-g="1">Not yet</button><button class="btn g5" data-g="3">Got it</button></div>';
    var flash = wrap.querySelector('.flash'), grades = wrap.querySelector('.grades');
    function flip() {
      if (flash.classList.contains('flipped')) return;
      flash.classList.add('flipped'); E.haptic('tick'); grades.style.display = ''; p.footer('', false, null, true); p.touch(); at = Date.now();
    }
    // once flipped, the card can also be swiped: left is Not yet, right is Got it
    var x0 = null, dx = 0;
    flash.addEventListener('pointerdown', function (e) { if (flash.classList.contains('flipped')) { x0 = e.clientX; dx = 0; } });
    flash.addEventListener('pointermove', function (e) {
      if (x0 === null) return; dx = e.clientX - x0;
      if (Math.abs(dx) > 8) { if (!flash.hasPointerCapture(e.pointerId)) flash.setPointerCapture(e.pointerId); flash.style.transform = 'translateX(' + dx + 'px) rotate(' + dx / 26 + 'deg)'; }
    });
    function let_go(e) { if (x0 === null) return; x0 = null; var far = e.type === 'pointerup' && Math.abs(dx) > 90; if (far) grades.querySelector(dx > 0 ? '[data-g="3"]' : '[data-g="1"]').click(); if (!far || flash.isConnected) flash.style.transform = ''; }
    flash.addEventListener('pointerup', let_go); flash.addEventListener('pointercancel', let_go);
    flash.onclick = flip; p.footer('Show answer', true, flip);
    grades.addEventListener('click', function (e) {
      var b = e.target.closest('[data-g]'); if (!b || Date.now() - at < 300) return;
      var foot = document.querySelector('#player .pfoot'); if (foot) foot.style.display = '';
      p.record(entry, +b.dataset.g >= 2, +b.dataset.g); p.advance();
    });
    return { graded: false, custom: true };
  };
  D.finished = function (session, body) { if (session.mode === 'dig') E.Games.found(session, body); };
  D.playerMenu = function (en) {
    ui.menu('This card', [
      { label: 'Edit card', icon: 'edit', go: function () { editSheet(en.cid, en.card.id); } },
      E.Player._cur().checking ? null : { label: 'Skip until tomorrow', icon: 'clock', go: function () { E.Player.buryCurrent(); } }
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
