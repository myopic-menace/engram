/* Engram app shell: bridge, state, library, views. */
(function () {
  'use strict';
  var L = window.EngramLogic, MD = window.EngramMD, V = window.EngramValidate, IC = window.ICON;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var esc = MD.esc;
  var E = window.Engram = window.Engram || {};
  E.version = '2.35.0';

  /* ================= Bridge ================= */
  var Bridge = E.Bridge = { native: !!window.EngramNative, token: null, pending: {}, n: 0 };
  Bridge.call = function (method, args) {
    if (this.native) {
      var r = window.EngramNative.call(this.token, method, JSON.stringify(args || {}));
      return r ? JSON.parse(r) : null;
    }
    return Preview[method] ? Preview[method](args || {}) : null;
  };
  Bridge.async = function (method, args) {
    var self = this;
    return new Promise(function (res) {
      var id = ++self.n;
      self.pending[id] = res;
      if (self.native) {
        var r = self.call(method, Object.assign({ cb: id }, args || {}));
        if (r && r.ok === false) { delete self.pending[id]; res(r); } // refused on the spot: no answer will follow
      }
      else Promise.resolve(Preview[method](args || {})).then(function (r) { window.__engramCb(id, JSON.stringify(r)); });
    });
  };
  window.__engramCb = function (id, json) {
    var f = Bridge.pending[id]; delete Bridge.pending[id];
    if (f) f(typeof json === 'string' ? JSON.parse(json) : json);
  };

  /* Desktop preview bridge (preview.py serves /api/*). */
  var Preview = {
    getState: function () { try { return { state: localStorage.getItem('engram-state') }; } catch (e) { return { state: null }; } },
    saveState: function (a) { try { localStorage.setItem('engram-state', a.state); } catch (e) {} return { ok: true }; },
    listCourses: function () {
      var x = new XMLHttpRequest(); x.open('GET', '/api/courses', false);
      try { x.send(); return { courses: JSON.parse(x.responseText) }; } catch (e) { return { courses: [] }; }
    },
    importCourse: function () {
      return pickFile('.zip').then(function (f) {
        if (!f) return { ok: false, cancelled: true };
        return fetch('/api/import?name=' + encodeURIComponent(f.name), { method: 'POST', body: f }).then(function (r) { return r.json(); });
      });
    },
    deleteCourse: function (a) { var x = new XMLHttpRequest(); x.open('POST', '/api/delete?id=' + encodeURIComponent(a.id), false); x.send(); return { ok: true }; },
    binCourse: function (a) { var b = JSON.parse(localStorage['engram-bin'] || '[]'), m = COURSES[a.id]; b.unshift({ key: Date.now() + '_' + a.id, id: a.id, title: m.title, deck: !!m.deck, cards: (m.cards || []).length, at: Date.now(), info: a.info }); localStorage['engram-bin'] = JSON.stringify(b); return pvCall('/api/bin?id=' + encodeURIComponent(a.id)); },
    listBin: function () { return { items: JSON.parse(localStorage['engram-bin'] || '[]') }; },
    unbin: function (a) { var b = JSON.parse(localStorage['engram-bin'] || '[]'), x = b.filter(function (i) { return i.key === a.key; })[0]; localStorage['engram-bin'] = JSON.stringify(b.filter(function (i) { return i !== x; })); pvCall('/api/unbin?id=' + encodeURIComponent(x.id)); return { ok: true, info: x.info }; },
    autoBackup: function () { return { ok: true }; },
    exportBackup: function (a) {
      var blob = new Blob([a.state], { type: 'application/json' }), u = URL.createObjectURL(blob), l = document.createElement('a');
      l.href = u; l.download = a.name.replace(/\.zip$/, '.json'); l.click(); return { ok: true, note: 'Preview saves progress only' };
    },
    importBackup: function () {
      return pickFile('.json').then(function (f) { return f ? f.text().then(function (t) { return { ok: true, state: t }; }) : { ok: false, cancelled: true }; });
    },
    saveDeck: function (a) { var x = new XMLHttpRequest(); x.open('POST', '/api/deck', false); x.send(a.deck); return JSON.parse(x.responseText); },
    savePicture: function (a) {
      var b = atob(a.data), u = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
      var x = new XMLHttpRequest(); x.open('POST', '/api/picture?id=' + encodeURIComponent(a.id) + '&name=' + encodeURIComponent(a.name), false); x.send(new Blob([u])); return JSON.parse(x.responseText);
    },
    exportDeck: function () { return { ok: false, error: 'only on the phone' }; },
    haptic: function () { return null; }, updateWidget: function () { return null; },
    diag: function () { return { crash: null, errors: '', version: E.version + ' (preview)' }; }, clearDiag: function () { return null; },
    logError: function (a) { console.warn('[engram]', a.msg); return null; },
    installSample: function () { return { ok: true, results: [] }; }, exit: function () { return null; }, pendingIntent: function () { return null; }
  };
  function pvCall(url) { var x = new XMLHttpRequest(); x.open('POST', url, false); x.send(); return JSON.parse(x.responseText); }
  function pickFile(accept) {
    return new Promise(function (res) {
      var i = document.createElement('input'); i.type = 'file'; i.accept = accept;
      i.onchange = function () { res(i.files[0] || null); };
      i.click();
    });
  }

  /* ================= State ================= */
  var S; // persisted state
  var DEFAULTS = { accent: '#A8E4F2', dayStart: 0, dailyLessons: 2, focusMinutes: 15, reviewBatch: 20, haptics: true, reduceMotion: false, retention: 0.9, newPerDay: 20, checkpointEvery: 0, textScale: 1, openTo: 0, remind: false, remindAt: '19:00', sounds: true, soundLevel: 0.5 };
  function freshState() {
    return { v: 2, settings: Object.assign({}, DEFAULTS), folders: [], meta: {}, progress: {}, srs: {}, days: {}, pages: {}, intro: {}, miss: {}, pauses: {}, revlog: [], cstats: {}, flags: [], msEarned: {}, msLog: [], resume: null, lastCourse: null, created: Date.now() };
  }
  function loadState() {
    var got = Bridge.call('getState') || {}, raw = got.state, st = null;
    E.lost = !!got.lost; // there was progress on this phone, and it can't be read
    if (raw) { try { st = JSON.parse(raw); } catch (e) { st = null; } }
    S = migrate(st || freshState());
  }
  function migrate(st) {
    var f = freshState();
    for (var k in f) if (st[k] == null) st[k] = f[k];
    st.settings = Object.assign({}, DEFAULTS, st.settings || {});
    // Engram 1.x scheduled reviews with SM-2; convert each item to the FSRS memory model once
    Object.keys(st.srs).forEach(function (k) { st.srs[k] = L.migrateItem(st.srs[k]); });
    if (!st.cp0) { st.settings.checkpointEvery = 0; st.cp0 = 1; } // 2.5: mid-lesson check-ins are off unless turned on
    if (!st.fl1) { if (st.settings.accent === '#BFD2FF') st.settings.accent = '#A8E4F2'; st.fl1 = 1; } // 2.12: Frostline, aqua is the default accent
    st.v = 2;
    L.setParams(st.settings.fsrsW || null); // personal scheduler, if fitted
    return st;
  }
  var saveTimer = null;
  function save(now) {
    clearTimeout(saveTimer);
    var go = function () { var r = Bridge.call('saveState', { state: JSON.stringify(S) }); pushWidget(); notSaved(r && r.ok === false ? r.error || 'failed' : null); };
    if (now) go(); else saveTimer = setTimeout(go, 250);
  }
  E.save = save;
  /** Saving failed (a full phone): say so, once every few minutes until it works again. */
  var toldAt = 0;
  function notSaved(why) {
    if (!why) { if (toldAt) { toldAt = 0; ui.toast('Your progress is saved again'); } return; }
    if (document.hidden || Date.now() - toldAt < 180000) return;
    toldAt = Date.now(); ui.toast('Your progress isn\'t being saved: ' + why, 8000);
  }
  E.state = function () { return S; };
  E.today = function () { return L.dayKey(Date.now(), S.settings.dayStart); };
  E.day = function () {
    var k = E.today();
    if (!S.days[k]) S.days[k] = { lessons: 0, reviews: 0, answered: 0, correct: 0, ms: 0, steps: 0 };
    var d = S.days[k];
    if (d.dueStart == null) d.dueStart = dueCount();
    return d;
  };

  /* ================= Courses ================= */
  var COURSES = {}; // id → manifest (+ _base)
  E.courses = function () { return COURSES; };
  function refreshCourses() {
    var r = Bridge.call('listCourses') || { courses: [] };
    COURSES = {};
    (r.courses || []).forEach(function (c) {
      if (!c || !c.manifest || !c.manifest.id) return;
      var m = c.manifest; m._base = '/courses/' + encodeURIComponent(m.id) + '/';
      COURSES[m.id] = m;
      if (!S.meta[m.id]) S.meta[m.id] = { folder: null, added: Date.now() };
    });
  }
  E.base = function (cid) { return COURSES[cid] ? COURSES[cid]._base : ''; };
  /** URL of a file inside a course; encodes each path segment (spaces, #, unicode) and keeps any ?query. */
  E.url = function (cid, path) {
    var m = /^([^?#]*)(.*)$/.exec(String(path).replace(/^\.?\//, ''));
    return E.base(cid) + m[1].split('/').map(encodeURIComponent).join('/') + m[2];
  };
  var lessonCache = {};
  E.loadLesson = function (cid, lid) {
    var m = COURSES[cid]; if (!m) return Promise.reject(new Error('Course not installed'));
    var key = cid + '|' + lid;
    if (lessonCache[key]) return Promise.resolve(lessonCache[key]);
    var info = lessonInfo(cid, lid);
    if (!info) return Promise.reject(new Error('Lesson not found'));
    var l = info.lesson;
    var p = l.src ? fetch(E.url(cid, l.src)).then(function (r) { if (!r.ok) throw new Error('Missing ' + l.src); return r.json(); })
      .then(function (body) { return Object.assign({}, l, body, { id: l.id, title: l.title || body.title }); }) : Promise.resolve(l);
    return p.then(function (lesson) {
      (lesson.steps || []).forEach(function (s, i) { if (s && !s.id) s._key = '#' + i; else if (s) s._key = s.id; });
      lessonCache[key] = lesson; return lesson;
    });
  };
  function lessonInfo(cid, lid) {
    var m = COURSES[cid]; if (!m) return null;
    for (var u = 0; u < m.units.length; u++) for (var i = 0; i < m.units[u].lessons.length; i++)
      if (m.units[u].lessons[i].id === lid) return { unit: m.units[u], lesson: m.units[u].lessons[i], ui: u, li: i };
    return null;
  }
  E.lessonInfo = lessonInfo;
  function allLessons(m) { var a = []; (m.units || []).forEach(function (u) { u.lessons.forEach(function (l) { a.push({ unit: u, lesson: l }); }); }); return a; }
  function courseProgress(cid) {
    var m = COURSES[cid]; var all = allLessons(m), p = S.progress[cid] || {}, done = 0;
    all.forEach(function (x) { if (p[x.lesson.id] && p[x.lesson.id].done) done++; });
    return { done: done, total: all.length, pct: all.length ? done / all.length : 0 };
  }
  function nextLesson(cid) {
    var m = COURSES[cid]; if (!m) return null;
    var all = allLessons(m), p = S.progress[cid] || {};
    for (var i = 0; i < all.length; i++) if (!(p[all[i].lesson.id] && p[all[i].lesson.id].done)) return all[i];
    return null;
  }
  E.nextLesson = nextLesson;
  function courseIcon(m, size) {
    var ic = m.icon || (m.title || '?').trim()[0];
    if (/\.(png|jpe?g|webp|svg)$/i.test(ic)) { var u = MD.safeUrl(ic, m._base); return u ? '<img src="' + esc(u) + '" alt="">' : ''; }
    return esc(ic);
  }
  /** Red and rose read as "wrong" and "stop", so they never colour a course: they become violet. */
  function safeAccent(hex) {
    var m = /^#?([0-9a-f]{6})$/i.exec(String(hex || '').trim()); if (!m) return hex;
    var n = parseInt(m[1], 16), r = (n >> 16) / 255, g = (n >> 8 & 255) / 255, b = (n & 255) / 255;
    var mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn, hue = 0, sat = mx ? d / mx : 0;
    if (d) hue = mx === r ? ((g - b) / d + 6) % 6 * 60 : mx === g ? ((b - r) / d + 2) * 60 : ((r - g) / d + 4) * 60;
    return (sat > 0.18 && (hue >= 315 || hue <= 35)) ? '#B3A4E8' : hex;
  }
  E.safeAccent = safeAccent;
  function accentStyle(m) { return m && m.accent ? ' style="--ca:' + esc(safeAccent(m.accent)) + '"' : ''; } // Duskfall: a course's colour tints only its own icon

  /* ================= UI helpers ================= */
  var ui = E.ui = {};
  function haptic(k) { if (S.settings.haptics) Bridge.call('haptic', { kind: k || 'tap' }); }
  E.haptic = haptic;
  ui.toast = function (msg, ms) {
    var t = $('#toast'); t.textContent = msg; t.classList.add('on');
    clearTimeout(ui._tt); ui._tt = setTimeout(function () { t.classList.remove('on'); }, ms || 2600);
  };
  /** A toast with one action button (e.g. Undo). The action is offered for `ms` (default 5 s). */
  ui.actionToast = function (msg, label, fn, ms) {
    var t = $('#atoast');
    if (!t) { t = document.createElement('div'); t.id = 'atoast'; t.className = 'glass'; document.body.appendChild(t); }
    t.innerHTML = '<span class="grow">' + esc(msg) + '</span><button class="btn small">' + esc(label) + '</button>';
    t.classList.add('on');
    t.querySelector('button').onclick = function () { clearTimeout(ui._at); t.classList.remove('on'); haptic('tap'); fn(); };
    clearTimeout(ui._at); ui._at = setTimeout(function () { t.classList.remove('on'); }, ms || 5000);
  };
  var sheetStack = [];
  /* Duskfall sheets: an anchored full-width bottom sheet (or, with opts.center, a centred dialog for
     confirmations). The page behind goes inert, focus moves in and stays in, and returns to the opener on close.
     Back, Escape, a tap on the dimmed background, or a downward drag on the handle close it. */
  function sheetInert() {
    var top = sheetStack[sheetStack.length - 1];
    var inLesson = $('#player.on:not(.out)'); // a lesson covers the page behind it as well
    ['#app', '#tabs', '#player', '#toast', '#atoast'].forEach(function (s, i) { var n = $(s); if (n) { if (top || (inLesson && i < 2)) n.setAttribute('inert', ''); else n.removeAttribute('inert'); } });
    sheetStack.forEach(function (s) { if (s === top) s.removeAttribute('inert'); else s.setAttribute('inert', ''); });
  }
  ui.inert = sheetInert;
  function focusables(el) { return Array.prototype.filter.call(el.querySelectorAll('button, [href], input, select, textarea, summary, [tabindex]:not([tabindex="-1"])'), function (n) { return !n.disabled && n.offsetParent !== null; }); }
  ui.sheet = function (html, onMount, opts) {
    var el = document.createElement('div'), center = !!(opts && opts.center);
    el.className = 'sheet glass' + (center ? ' center' : '');
    el.setAttribute('role', center ? 'alertdialog' : 'dialog'); el.setAttribute('aria-modal', 'true'); el.tabIndex = -1;
    el.innerHTML = '<div class="grab" aria-hidden="true"></div>' + html;
    var h = el.querySelector('h3'); if (h) { h.id = 'sh' + Math.random().toString(36).slice(2, 7); el.setAttribute('aria-labelledby', h.id); }
    el._opener = document.activeElement;
    document.body.appendChild(el);
    $('#scrim').classList.add('on');
    sheetStack.push(el);
    sheetInert();
    requestAnimationFrame(function () { requestAnimationFrame(function () { el.classList.add('on'); }); });
    if (onMount) onMount(el);
    if (!el.contains(document.activeElement)) { try { el.focus({ preventScroll: true }); } catch (e) {} }
    var grab = el.querySelector('.grab'), y0 = null;
    grab.addEventListener('pointerdown', function (e) { y0 = e.clientY; try { grab.setPointerCapture(e.pointerId); } catch (x) {} });
    grab.addEventListener('pointerup', function (e) {
      if (y0 === null) return; var dy = e.clientY - y0; y0 = null;
      if (dy > 54 && sheetStack[sheetStack.length - 1] === el && !dirty(el)) ui.closeSheet();
    });
    return el;
  };
  function dirty(el) { return Array.prototype.some.call(el.querySelectorAll('input:not([type=checkbox]):not([type=range]), textarea'), function (i) { return i.value !== i.defaultValue; }); }
  ui.closeSheet = function () {
    var el = sheetStack.pop(); if (!el) return false;
    if (el._onClose) { try { el._onClose(); } catch (e) {} }
    el.classList.remove('on'); el.setAttribute('inert', ''); // a second tap while it slides away does nothing
    setTimeout(function () { el.remove(); }, 500);
    if (!sheetStack.length) $('#scrim').classList.remove('on');
    sheetInert();
    var back = el._opener; if (back && back.isConnected && back.focus) { try { back.focus({ preventScroll: true }); } catch (e) {} }
    return true;
  };
  /* Duskfall slider: the gradient fills the track only up to the white thumb. */
  ui.fillRange = function (r) { var lo = +(r.min || 0), hi = +(r.max || 100), v = +r.value; r.style.setProperty('--sk-fill', (hi > lo ? Math.max(0, Math.min(100, 100 * (v - lo) / (hi - lo))) : 0) + '%'); };
  function fillAll(root) { Array.prototype.forEach.call((root || document).querySelectorAll('input[type=range]'), ui.fillRange); }
  document.addEventListener('input', function (e) { if (e.target.matches && e.target.matches('input[type=range]')) ui.fillRange(e.target); }, true);
  document.addEventListener('change', function (e) { if (e.target.matches && e.target.matches('input[type=range]')) ui.fillRange(e.target); }, true);
  if (window.MutationObserver) { var fillQ = 0; new MutationObserver(function (ms) { if (!fillQ && ms.some(function (m) { return m.addedNodes.length && !m.target.ownerSVGElement; }) /* a moving picture redraws itself every frame */) fillQ = requestAnimationFrame(function () { fillQ = 0; fillAll(); }); }).observe(document.documentElement, { childList: true, subtree: true }); }
  document.addEventListener('keydown', function (e) {
    var top = sheetStack[sheetStack.length - 1]; if (!top) return;
    if (e.key === 'Escape') { e.preventDefault(); ui.closeSheet(); return; }
    if (e.key !== 'Tab') return;
    var f = focusables(top); if (!f.length) { e.preventDefault(); return; }
    var i = f.indexOf(document.activeElement);
    if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
  });
  ui.menu = function (title, items) {
    items = items.filter(Boolean);
    var html = (title ? '<h3>' + esc(title) + '</h3>' : '') + items.map(function (it, i) {
      return '<button class="mopt' + (it.danger ? ' danger' : '') + (it.sel ? ' sel' : '') + '" data-i="' + i + '">' + (it.icon ? IC[it.icon] : '') + '<span class="grow">' + esc(it.label) + '</span>' + (it.sel ? IC.check : '') + '</button>';
    }).join('');
    ui.sheet(html, function (el) {
      el.addEventListener('click', function (e) {
        var b = e.target.closest('[data-i]'); if (!b) return;
        haptic('tap'); ui.closeSheet(); setTimeout(function () { items[+b.dataset.i].go(); }, 60);
      });
    });
  };
  ui.confirm = function (title, body, okLabel, danger) {
    return new Promise(function (res) {
      var done = false;
      ui.sheet('<h3>' + esc(title) + '</h3><p class="muted">' + esc(body) + '</p><div class="btnrow"><button class="btn" data-a="0">Cancel</button><button class="btn ' + (danger ? 'danger' : 'primary') + '" data-a="1">' + esc(okLabel || 'OK') + '</button></div>', function (el) {
        el.addEventListener('click', function (e) {
          var b = e.target.closest('[data-a]'); if (!b || done) return;
          done = true; ui.closeSheet(); res(b.dataset.a === '1');
        });
        setTimeout(function () { var c = el.querySelector('[data-a="0"]'); if (c && !done) c.focus({ preventScroll: true }); }, 0); // the safe choice has focus
      }, { center: true });
    });
  };
  ui.prompt = function (title, value, okLabel) {
    return new Promise(function (res) {
      var done = false;
      ui.sheet('<h3>' + esc(title) + '</h3><input class="field" maxlength="40" value="' + esc(value || '') + '" style="margin-top:12px"><div class="btnrow"><button class="btn" data-a="0">Cancel</button><button class="btn primary" data-a="1">' + esc(okLabel || 'Save') + '</button></div>', function (el) {
        var inp = $('input', el);
        setTimeout(function () { inp.focus(); inp.select(); }, 350);
        function finish(ok) { if (done) return; done = true; ui.closeSheet(); res(ok ? inp.value.trim() : null); }
        inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') finish(true); });
        el.addEventListener('click', function (e) { var b = e.target.closest('[data-a]'); if (b) finish(b.dataset.a === '1'); });
      });
    });
  };
  function ring(pct, size, stroke, colors) {
    var r = (size - stroke) / 2, c = 2 * Math.PI * r, id = 'rg' + Math.random().toString(36).slice(2, 7);
    colors = colors || ['#BAF8F0', '#B4C0FF', '#E4C0F4'];
    return '<svg viewBox="0 0 ' + size + ' ' + size + '"><defs><linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1">' +
      colors.map(function (c2, i) { return '<stop offset="' + (i / (colors.length - 1)) + '" stop-color="' + c2 + '"/>'; }).join('') + '</linearGradient></defs>' +
      '<circle cx="' + size / 2 + '" cy="' + size / 2 + '" r="' + r + '" fill="none" stroke="rgba(255,255,255,.16)" stroke-width="' + stroke + '"/>' +
      '<circle cx="' + size / 2 + '" cy="' + size / 2 + '" r="' + r + '" fill="none" stroke="url(#' + id + ')" stroke-width="' + stroke + '" class="rg" stroke-linecap="round" stroke-dasharray="' + c + '" stroke-dashoffset="' + (c * (1 - Math.max(0, Math.min(1, pct)))) + '" style="--c:' + c + ';transition:stroke-dashoffset .48s cubic-bezier(.45,.05,.25,1)"/></svg>';
  }
  ui.ring = ring;

  /* ================= Router ================= */
  var TABS = [['today', 'Today', 'today'], ['library', 'Library', 'library'], ['review', 'Review', 'review'], ['stats', 'Stats', 'stats']];
  var route = { name: 'today', arg: null };
  var history = [];
  function isTab(n) { return TABS.some(function (t) { return t[0] === n; }); }
  function tabIndex(n) { for (var i = 0; i < TABS.length; i++) if (TABS[i][0] === n) return i; return -1; }
  function tabOf(n) { return n === 'course' || n === 'notebook' || n === 'deck' || n === 'card' || n === 'cardlist' || n === 'label' ? 'library' : n === 'settings' ? 'today' : n; }
  function motionOff() { return !!S.settings.reduceMotion || (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches); }
  E.go = function (name, arg, opts) {
    var v = $('#view');
    if (name === route.name && (arg || null) === route.arg && isTab(name)) { // tapping the current tab again: back to the top
      if (v) v.scrollTo({ top: 0, behavior: motionOff() ? 'auto' : 'smooth' });
      return;
    }
    var from = route, dir;
    if (isTab(name) && isTab(from.name)) dir = tabIndex(name) > tabIndex(from.name) ? 'fwd' : 'back';
    else dir = isTab(name) && !(opts && opts.keep) ? 'back' : 'push';
    from.top = v ? v.scrollTop : 0; // so Back returns to the same place
    if (!(opts && opts.replace)) history.push(from);
    if (isTab(name) && !(opts && opts.keep)) history = [];
    if (history.length > 30) history.shift();
    route = { name: name, arg: arg || null };
    render(dir);
  };
  E.back = function () {
    if (ui.closeSheet()) return true;
    if (E.Player && E.Player.isOpen()) { if (!E.Player.stepBack()) E.Player.requestClose(); return true; }
    if (history.length) { route = history.pop(); render('pop', route.top); return true; }
    if (route.name !== 'today') { route = { name: 'today', arg: null }; render('back'); return true; }
    return false;
  };
  E.refresh = function () { render(false); };
  var leaving = null;
  function render(anim, restoreTop) {
    E._cleanup.splice(0).forEach(function (f) { try { f(); } catch (e) {} });
    var old = $('#view');
    var top = old.scrollTop;
    var at = document.activeElement, kept = !anim && at && old.contains(at) && at.matches(':focus-visible') ? focusables(old).indexOf(at) : -1, keptTag = at && at.tagName; // redrawn in place: the keyboard stays where it was
    var fn = VIEWS[route.name] || VIEWS.today;
    var html;
    dueNow = {};
    try { html = fn(route.arg); } catch (e) { reportError(e); html = '<div class="err">Something went wrong: ' + esc(e.message) + '</div>'; } finally { dueNow = null; }
    var v = document.createElement('div'); v.id = 'view';
    v.innerHTML = html;
    if (anim && !motionOff()) {
      // the old screen slides away underneath while the new one arrives
      if (leaving) leaving.remove();
      old.removeAttribute('id'); old.className = 'view leave ' + anim;
      old.parentNode.insertBefore(v, old);
      leaving = old;
      setTimeout(function () { old.remove(); if (leaving === old) leaving = null; }, 230);
    } else old.replaceWith(v);
    v.className = 'view' + (anim ? ' enter ' + anim : '');
    v.scrollTop = anim ? (restoreTop || 0) : top;
    if (BIND[route.name]) BIND[route.name](v, route.arg);
    if (E.reach) E.reach(v);
    if (kept >= 0) { var same = focusables(v)[kept]; if (same && same.tagName === keptTag) same.focus({ preventScroll: true }); }
    placeSegs(v, !!anim);
    $('#bg').classList.toggle('under', route.name === 'today'); // the darker fade that meets the art
    updateTabs();
  }
  /* The tab bar is built once; the highlight bubble slides between tabs. */
  function updateTabs() {
    var bar = $('#tabs'), tab = tabOf(route.name);
    if (!bar.firstChild) {
      bar.setAttribute('aria-label', 'Main');
      bar.innerHTML = '<i class="pill" aria-hidden="true"></i>' + TABS.map(function (t) { return '<button data-tab="' + t[0] + '" aria-label="' + t[1] + '">' + IC[t[2]] + '<span>' + t[1] + '</span><span class="badge" hidden></span></button>'; }).join('');
    }
    var on = null;
    Array.prototype.forEach.call(bar.querySelectorAll('button'), function (b) {
      var is = b.dataset.tab === tab;
      if (is) on = b;
      b.classList.toggle('on', is);
      if (is) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current');
      if (b.dataset.tab === 'review') {
        var n = dueCount(), bd = b.querySelector('.badge'), txt = n > 99 ? '99+' : String(n);
        b.setAttribute('aria-label', n ? 'Review, ' + n + ' due' : 'Review');
        if (bd.hidden !== !n || bd.textContent !== txt) { bd.hidden = !n; bd.textContent = txt; if (n) { bd.classList.remove('bump'); void bd.offsetWidth; bd.classList.add('bump'); } }
      }
    });
    placeMarker(bar, on);
  }
  /* Duskfall 2.0: the gradient marker slides to the new choice at one length (320 ms); a quick second tap retargets it. */
  function slideTo(ind, x, y, w, animate) {
    ind.classList.toggle('go', animate && !motionOff());
    ind.style.width = w + 'px'; ind.style.transform = 'translate(' + x + 'px,' + y + 'px)';
  }
  function placeMarker(bar, on) {
    var pill = bar.querySelector('.pill');
    if (!pill || !on || !on.offsetWidth) return;
    slideTo(pill, on.offsetLeft + (on.offsetWidth - 20) / 2, on.offsetTop + on.offsetHeight - 5, 20, !!pill.style.width);
    pill.style.opacity = 1;
  }
  /* The same marker under a row of choices. A choice redraws the screen, so the last place is remembered per row. */
  var segAt = {};
  function placeSegs(root, still) {
    Array.prototype.forEach.call((root || document).querySelectorAll('.seg'), function (g) {
      var bs = Array.prototype.slice.call(g.querySelectorAll('button')), on = g.querySelector('button.on'), ind = g.querySelector('.ind');
      if (!on || !on.offsetWidth) { if (ind) ind.remove(); return; }
      var key = on.dataset.set || 'libSort', w = Math.min.apply(null, [42].concat(bs.map(function (b) { return b.offsetWidth - 8; })));
      var x = on.offsetLeft + (on.offsetWidth - w) / 2, y = on.offsetTop + on.offsetHeight - 3, was = segAt[key];
      if (!ind) {
        ind = document.createElement('i'); ind.className = 'ind'; ind.setAttribute('aria-hidden', 'true'); g.appendChild(ind);
        if (was && !still) { slideTo(ind, was[0], was[1], w, false); void ind.offsetWidth; }
      }
      slideTo(ind, x, y, w, !still && !!was);
      segAt[key] = [x, y];
    });
  }
  window.addEventListener('resize', function () { placeSegs(null, true); var b = $('#tabs'), on = b && b.querySelector('button.on'), p = b && b.querySelector('.pill'); if (on && p) { p.style.width = ''; placeMarker(b, on); } });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { placeSegs(null, true); });
  /** Archived courses are hidden from Today, the library list, reviews and weak spots; nothing is deleted. */
  function isLive(cid) { return !!COURSES[cid] && !(S.meta[cid] && S.meta[cid].archived); }
  E.isLive = isLive;
  /** A test for review keys: is there still something to show for it? Not for archived or removed courses, lessons and cards, or deck cards waiting for their words. */
  function inUse() {
    var by = {};
    return function (k) {
      var p = k.split('|'), cid = p[0], c = by[cid];
      if (!c) {
        c = by[cid] = { live: isLive(cid), lesson: {}, card: {}, vocab: {} };
        if (c.live) {
          allLessons(COURSES[cid]).forEach(function (x) { c.lesson[x.lesson.id] = 1; });
          (COURSES[cid].cards || []).forEach(function (x) { if (!COURSES[cid].deck || L.cardReady(x)) c.card[x.id] = 1; });
          (COURSES[cid].vocab || []).forEach(function (x) { c.vocab[x.id] = 1; });
        }
      }
      if (!c.live) return false;
      return !!(p[1] === 'card' ? c.card[p.slice(2).join('|')] : p[1] === 'vocab' ? c.vocab[p[2]] : c.lesson[p[1]]);
    };
  }
  E.inUse = inUse;
  /** What a review would really ask today. */
  E.dueKeys = function (cid) { return L.dueKeys(S.srs, E.today(), cid || null).filter(inUse()); };
  /* A screen asks for the count of every course: while one is being drawn, all of them are counted once. */
  var dueNow = null;
  function dueCount(cid) {
    if (!dueNow) return E.dueKeys(cid).length;
    if (!dueNow.by) { dueNow.by = {}; dueNow.all = 0; E.dueKeys().forEach(function (k) { var c = k.split('|')[0]; dueNow.by[c] = (dueNow.by[c] || 0) + 1; dueNow.all++; }); }
    return cid ? dueNow.by[cid] || 0 : dueNow.all;
  }
  E.dueCount = dueCount;

  /* ================= Views ================= */
  var VIEWS = E.VIEWS = {}, BIND = E.BIND = {};
  E._cleanup = [];
  function greeting() { var h = new Date().getHours(); return h < 5 ? 'Late night' : h < 12 ? 'Good morning' : h < 17 ? 'Good afternoon' : 'Good evening'; }
  /** The day that counts now: at 1 am, with days that start at 4 am, it is still yesterday. */
  function dayName() { var k = E.today(); return new Date(+k.slice(0, 4), +k.slice(5, 7) - 1, +k.slice(8, 10)).toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric' }); }
  function weekBars() {
    var today = E.today(), out = [], names = ['S', 'M', 'T', 'W', 'T', 'F', 'S'];
    for (var i = 6; i >= 0; i--) {
      var k = L.addDays(today, -i), d = S.days[k], s = L.score(d, S.settings).total;
      var dt = new Date(+k.slice(0, 4), +k.slice(5, 7) - 1, +k.slice(8, 10));
      out.push('<div class="col"><div class="n">' + (s || '') + '</div><div class="b' + (s ? '' : ' zero') + (i === 0 ? ' today' : '') + '" style="height:' + Math.max(4, s) + '%"></div><div class="d">' + names[dt.getDay()] + '</div></div>');
    }
    return '<div class="week">' + out.join('') + '</div>';
  }

  /* ---------- One line for each thing; what is behind it opens right under it ----------
     line(): icon (a name in ICON, or markup), title and value as markup. o: attr, cls, stat (a name for the value), due (a small count), end ('play', or '' for no arrow), say (read aloud instead).
     fold(): a line that opens. Whether it is open is remembered until the app starts again. */
  var opened = {};
  function line(icon, title, val, o) {
    o = o || {};
    var plain = !o.attr, tag = plain ? 'div' : 'button';
    return '<' + tag + ' class="ql' + (o.cls ? ' ' + o.cls : '') + '"' + (plain ? '' : ' ' + o.attr) + (o.stat ? ' data-stat="' + o.stat + '"' : '') + (o.say ? ' aria-label="' + o.say + '"' : '') + '>' + (icon ? '<span class="i">' + (IC[icon] || icon) + '</span>' : '') +
      '<b>' + title + '</b>' + (o.due ? '<span class="due">' + o.due + '</span>' : '') + (val || val === 0 ? '<span class="v">' + val + '</span>' : '') + (plain || o.end === '' ? '' : IC[o.end || 'chev'].replace('<svg', '<svg class="e' + (o.end ? '' : ' chevr') + '"')) + '</' + tag + '>';
  }
  function fold(id, icon, title, val, body, o) {
    var on = !!opened[id]; o = o || {};
    return line(icon, title, val, Object.assign({}, o, { end: null, attr: (o.attr || '') + ' data-fold="' + esc(id) + '" aria-expanded="' + on + '"' })).replace(' chevr"', '"') + '<div class="qbody"' + (on ? '' : ' hidden') + '>' + body + '</div>';
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-fold]'); if (!t) return;
    var body = t.nextElementSibling, on = body.hidden; opened[t.dataset.fold] = on;
    body.hidden = !on; t.setAttribute('aria-expanded', on); haptic('tick'); placeSegs(body, true);
    t.dispatchEvent(new CustomEvent('fold', { bubbles: true, detail: on }));
    var v = on && t.closest('#view'); if (!v) return; // opened low on the screen: what came out moves up into sight, its line stays on top
    var tabs = $('#tabs'), bar = tabs.getBoundingClientRect(), box = v.getBoundingClientRect(), end = bar.height && bar.top > box.top + box.height / 2 ? bar.top : box.bottom;
    var by = Math.min(body.getBoundingClientRect().bottom + 12 - end, t.getBoundingClientRect().top - box.top - 12); if (by > 0) v.scrollBy({ top: by, behavior: motionOff() ? 'auto' : 'smooth' });
  });
  /** A card of such lines. */
  function lines(h, cls) { return '<div class="glass card qcard' + (cls ? ' ' + cls : '') + '">' + h + '</div>'; }

  VIEWS.today = function () {
    var today = E.today(), d = S.days[today], sc = L.score(d, S.settings), st = L.streak(S.days, today, S.pauses), act = L.active(d);
    var ids = Object.keys(COURSES);
    var html = '<div class="hdr"><div class="grow"><h1>' + greeting() + '</h1><div class="sub">' + dayName() + '</div></div><button class="iconbtn" data-go="settings" aria-label="Settings">' + IC.gear + '</button></div>';
    html += '<div class="hero"><div class="glass"><div class="flame' + (act ? '' : ' cold') + '">' + IC.flame + '</div><div class="stat-big">' + st + '</div><div class="stat-label">day streak' + (act || !st ? '' : ' · keep it alive') + '</div></div>' +
      '<div class="glass tap" data-go="stats"><div class="ring">' + ring(sc.total / 100, 104, 10) + '<div class="val">' + sc.total + '</div></div><div class="tierchip">' + L.tier(sc.total) + '</div></div></div>';
    if (!ids.length) {
      html += '<div class="glass card empty">' + IC.book + '<div style="font-weight:650;color:var(--text);margin-bottom:6px">No courses yet</div><div class="small">Import a course .zip to start learning.</div><button class="btn primary" style="margin-top:16px" data-act="import">' + IC.plus + 'Import course</button></div>';
      return html;
    }
    var cid = S.lastCourse && COURSES[S.lastCourse] ? S.lastCourse : null;
    if (!cid || !nextLesson(cid)) cid = ids.filter(function (i) { return nextLesson(i); }).sort(function (a, b) { return (S.meta[b].last || 0) - (S.meta[a].last || 0); })[0] || null;
    if (cid) {
      var m = COURSES[cid], nx = nextLesson(cid), pr = courseProgress(cid);
      html += '<div class="kicker">Continue</div><div class="glass card tap"' + accentStyle(m) + ' data-play="' + esc(cid) + '|' + esc(nx.lesson.id) + '"><div class="continue"><div class="cicon">' + courseIcon(m) + '</div><div class="grow"><div class="muted small ellipsis">' + esc(m.title) + ' · ' + esc(nx.unit.title) + '</div><div style="font-weight:700;font-size:18px" class="ellipsis">' + esc(nx.lesson.title) + '</div><div class="bar" style="margin-top:10px"><i style="width:' + Math.round(pr.pct * 100) + '%"></i></div></div><div class="iconbtn" style="background:var(--cacc);color:var(--ink);border:0">' + IC.play + '</div></div></div>';
    }
    var due = dueCount();
    html += '<div class="glass card tap" data-go="review"><div class="row"><div class="cicon" style="--cacc:var(--violet)">' + IC.review.replace('<svg', '<svg style="width:26px;height:26px"') + '</div><div class="grow"><div style="font-weight:700;font-size:17px">' + (due ? due + ' review' + (due === 1 ? '' : 's') + ' due' : 'Reviews all clear') + '</div><div class="muted small">' + (due ? 'Spaced repetition keeps it in long-term memory' : 'New reviews appear as you finish lessons') + '</div></div></div></div>';
    html += '<div class="kicker">This week</div><div class="glass card">' + weekBars() + '</div>';
    return html;
  };
  BIND.today = function (v) {
    bindCommon(v);
    Array.prototype.forEach.call(v.querySelectorAll('.sk-gnum'), E.glassNumber);
    // frosted glass only over the art: the cards that start in its 520px, and the round buttons beside the title
    Array.prototype.forEach.call(v.children, function (c) { if (c.classList.contains('glass') && c.offsetTop < 520) c.classList.add('frost'); });
    Array.prototype.forEach.call(v.querySelectorAll('.hdr .iconbtn'), function (b) { b.classList.add('frost'); });
  };

  VIEWS.library = function () {
    var html = '<div class="hdr"><h1>Library</h1><button class="iconbtn" data-act="newfolder" aria-label="New folder">' + IC.folderPlus + '</button><button class="iconbtn" data-act="import" aria-label="Import course" style="background:var(--acc);color:var(--ink);border:0">' + IC.plus + '</button></div>';
    var all = Object.keys(COURSES).filter(function (id) { return !COURSES[id].deck; }), ids = all.filter(isLive), archived = all.filter(function (id) { return !isLive(id); });
    if (!all.length && E.Decks && E.Decks.list().length) return html + '<div class="muted small" style="padding:0 8px">None yet. Tap + to import one.</div>';
    if (!all.length) return html + '<div class="glass card empty">' + IC.library + '<div style="font-weight:650;color:var(--text);margin-bottom:6px">Your library is empty</div><div class="small">Tap + to import a course .zip. Each zip is one full course.</div></div>';
    var byFolder = {};
    ids.forEach(function (id) { var f = S.meta[id].folder; if (!S.folders.some(function (x) { return x.id === f; })) f = '_'; (byFolder[f] = byFolder[f] || []).push(id); });
    function byName(list) { return list.sort(function (a, b) { return COURSES[a].title.localeCompare(COURSES[b].title); }); }
    function row(id) {
      var m = COURSES[id], pr = courseProgress(id), due = dueCount(id);
      return line(courseIcon(m), esc(m.title), pr.done + '/' + pr.total, { attr: 'data-course="' + esc(id) + '"', due: due, end: '', say: esc(m.title) + ', ' + pr.done + ' of ' + pr.total + ' lessons' + (due ? ', ' + due + ' due' : '') });
    }
    function section(fid, name, open, count, body) { // a folder's own menu shows once it is open
      return '<div class="qfold">' + line('folder', esc(name), count, { attr: 'data-toggle="' + esc(fid) + '" aria-expanded="' + open + '"' }).replace(' chevr"', '"') +
        (open && folderById(fid) ? '<button class="iconbtn" data-fmenu="' + esc(fid) + '" aria-label="Folder options">' + IC.more + '</button>' : '') + '</div>' + (open ? '<div class="qbody in">' + body + '</div>' : '');
    }
    var out = byName(byFolder._ || []).map(row).join('');
    S.folders.forEach(function (f) {
      var list = byName(byFolder[f.id] || []);
      out += section(f.id, f.name, f.open !== false, list.length, list.map(row).join('') || '<div class="muted small">Empty. Move a course here from its ⋯ menu.</div>');
    });
    if (archived.length) out += section('_arch', 'Archived', !!S.archiveOpen, archived.length, '<div class="muted small">Hidden from Today and paused in reviews. Progress is kept.</div>' + byName(archived).map(function (id) {
      var m = COURSES[id];
      return '<div class="qfold archived">' + line(courseIcon(m), esc(m.title), '', { attr: 'data-course="' + esc(id) + '"', end: '' }) + '<button class="btn small" data-unarch="' + esc(id) + '">Restore</button></div>';
    }).join(''));
    html += lines(out);
    return html;
  };
  BIND.library = function (v) {
    bindCommon(v);
    v.addEventListener('click', function (e) {
      var t;
      if ((t = e.target.closest('[data-unarch]'))) { e.stopPropagation(); setArchived(t.dataset.unarch, false); return; }
      if ((t = e.target.closest('[data-cmenu]'))) { e.stopPropagation(); courseMenu(t.dataset.cmenu); return; }
      if ((t = e.target.closest('[data-fmenu]'))) { folderMenu(t.dataset.fmenu); return; }
      if ((t = e.target.closest('[data-toggle]'))) {
        var fid = t.dataset.toggle;
        if (fid === '_arch') S.archiveOpen = !S.archiveOpen; else { var f = folderById(fid); f.open = f.open === false; }
        haptic('tick'); save(); E.refresh(); return;
      }
      if ((t = e.target.closest('[data-course]'))) { E.go('course', t.dataset.course); }
    });
  };
  function folderById(id) { return S.folders.filter(function (f) { return f.id === id; })[0]; }
  function newFolder(name) { var f = { id: 'f' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5), name: name, open: true }; S.folders.push(f); return f; }
  function folderMenu(fid) {
    var f = folderById(fid), i = S.folders.indexOf(f);
    var items = [{ label: 'Rename', icon: 'edit', go: function () { ui.prompt('Rename folder', f.name).then(function (n) { if (n) { f.name = n; save(); E.refresh(); } }); } }];
    if (i > 0) items.push({ label: 'Move up', icon: 'up', go: function () { S.folders.splice(i, 1); S.folders.splice(i - 1, 0, f); save(); E.refresh(); } });
    if (i < S.folders.length - 1) items.push({ label: 'Move down', icon: 'down', go: function () { S.folders.splice(i, 1); S.folders.splice(i + 1, 0, f); save(); E.refresh(); } });
    items.push({ label: 'Delete folder', icon: 'trash', danger: true, go: function () {
      ui.confirm('Delete "' + f.name + '"?', 'Courses inside move to Unfiled. Nothing is uninstalled.', 'Delete', true).then(function (ok) {
        if (!ok) return; S.folders.splice(S.folders.indexOf(f), 1);
        Object.keys(S.meta).forEach(function (k) { if (S.meta[k].folder === fid) S.meta[k].folder = null; });
        save(); E.refresh();
      });
    } });
    ui.menu(f.name, items);
  }
  function chooseFolder(cid, suggested) {
    var cur = S.meta[cid].folder;
    var items = S.folders.map(function (f) { return { label: f.name, icon: 'folder', sel: f.id === cur, go: function () { S.meta[cid].folder = f.id; save(); E.refresh(); } }; });
    var hasSug = suggested && !S.folders.some(function (f) { return f.name.toLowerCase() === suggested.toLowerCase(); });
    if (hasSug) items.push({ label: 'New folder: ' + suggested, icon: 'folderPlus', go: function () { S.meta[cid].folder = newFolder(suggested).id; save(); E.refresh(); } });
    items.push({ label: 'New folder…', icon: 'folderPlus', go: function () { ui.prompt('New folder', '', 'Create').then(function (n) { if (n) { S.meta[cid].folder = newFolder(n).id; save(); E.refresh(); } }); } });
    items.push({ label: 'Unfiled', icon: 'library', sel: !cur || !folderById(cur), go: function () { S.meta[cid].folder = null; save(); E.refresh(); } });
    ui.menu('Put "' + (COURSES[cid] ? COURSES[cid].title : cid) + '" in…', items);
  }
  function setArchived(cid, on) {
    if (!S.meta[cid]) S.meta[cid] = { folder: null, added: Date.now() };
    S.meta[cid].archived = on;
    if (on && S.lastCourse === cid) S.lastCourse = null;
    if (on && S.resume && S.resume.cid === cid) { (S.places = S.places || {})[cid + '|' + S.resume.lid] = S.resume; S.resume = null; }
    haptic('success'); save(); E.refresh();
    ui.toast(on ? 'Archived. Find it at the bottom of the Library.' : 'Restored');
  }
  function courseMenu(cid) {
    var m = COURSES[cid], arch = !isLive(cid);
    ui.menu(m.title, [
      E.Duel && !arch ? { label: 'Two players', icon: 'trophy', go: function () { E.Duel.setup(cid); } } : null,
      { label: 'Move to folder', icon: 'move', go: function () { chooseFolder(cid, m.suggestedFolder); } },
      E.Flags && E.Flags.count(cid) ? { label: 'Flagged questions (' + E.Flags.count(cid) + ')', icon: 'flag', go: function () { E.Flags.manage(cid); } } : null,
      arch ? { label: 'Restore from archive', icon: 'upload', go: function () { setArchived(cid, false); } }
           : { label: 'Archive (hide)', icon: 'archive', go: function () { setArchived(cid, true); } },
      { label: 'Check course', icon: 'shield', go: function () { checkCourse(cid); } },
      { label: 'Reset progress', icon: 'reset', go: function () {
        ui.confirm('Reset progress?', 'Clears finished lessons and reviews for ' + m.title + '. The course stays installed.', 'Reset', true).then(function (ok) {
          if (!ok) return; var had = courseInfo(cid); delete S.progress[cid]; dropSrs(cid); save(); E.refresh();
          ui.actionToast('Progress reset', 'Undo', function () { putInfo(cid, had); save(true); E.refresh(); });
        });
      } },
      { label: 'Remove course', icon: 'trash', danger: true, go: function () {
        ui.confirm('Remove ' + m.title + '?', 'It waits in Settings → Recently removed for 30 days, with your progress.', 'Remove', true).then(function (ok) { if (ok) E.toBin(cid); });
      } }
    ]);
  }
  /* Everything the app remembers about one course, so removing it can be undone. */
  var PER_KEY = ['srs', 'miss', 'edits'], PER_COURSE = ['progress', 'meta', 'cstats'];
  function courseInfo(cid) {
    var o = {};
    PER_KEY.forEach(function (b) { o[b] = {}; Object.keys(S[b] || {}).forEach(function (k) { if (k.split('|')[0] === cid) o[b][k] = S[b][k]; }); });
    PER_COURSE.forEach(function (b) { if (S[b] && S[b][cid]) o[b] = S[b][cid]; });
    if (S.resume && S.resume.cid === cid) o.resume = S.resume; // the place in a lesson
    o.places = {}; Object.keys(S.places || {}).forEach(function (k) { if (k.split('|')[0] === cid) o.places[k] = S.places[k]; });
    return JSON.parse(JSON.stringify(o));
  }
  function putInfo(cid, o) {
    PER_KEY.forEach(function (b) { S[b] = Object.assign(S[b] || {}, o[b] || {}); });
    PER_COURSE.forEach(function (b) { if (o[b]) { S[b] = S[b] || {}; S[b][cid] = o[b]; } });
    S.places = Object.assign(S.places || {}, o.places || {});
    if (o.resume) { if (!S.resume) S.resume = o.resume; else S.places[cid + '|' + o.resume.lid] = o.resume; }
    if (S.meta[cid] && S.meta[cid].folder && !S.folders.some(function (f) { return f.id === S.meta[cid].folder; })) S.meta[cid].folder = null;
  }
  E.toBin = function (cid) {
    var r = Bridge.call('binCourse', { id: cid, info: JSON.stringify(courseInfo(cid)) });
    if (!r || !r.ok) { ui.toast('Couldn\'t remove it'); return; }
    PER_COURSE.forEach(function (b) { if (S[b]) delete S[b][cid]; }); dropSrs(cid);
    Object.keys(S.edits || {}).forEach(function (k) { if (k.split('|')[0] === cid) delete S.edits[k]; });
    if (S.lastCourse === cid) S.lastCourse = null;
    refreshCourses(); save(true);
    if (route.name === 'course' || route.name === 'deck') E.go('library', null, { replace: true }); else E.refresh();
    ui.actionToast('Removed', 'Undo', function () { var x = E.bin().filter(function (i) { return i.id === cid; })[0]; if (x) unbin(x.key, cid); });
  };
  E.bin = function () { var r = Bridge.call('listBin'); return (r && r.items) || []; };
  function hideUndo() { var t = $('#atoast'); if (t) t.classList.remove('on'); }
  function unbin(key, cid) {
    var r = Bridge.call('unbin', { key: key });
    if (!r || !r.ok) { ui.toast((r && r.error) || 'Couldn\'t bring it back'); return false; }
    var o = {}; try { o = JSON.parse(r.info); } catch (e) {}
    putInfo(cid, o); Object.keys(lessonCache).forEach(function (k) { if (k.split('|')[0] === cid) delete lessonCache[k]; });
    refreshCourses(); save(true); E.refresh(); hideUndo(); ui.toast('It\'s back in your Library'); return true;
  }
  E.binSheet = function () {
    hideUndo();
    var list = E.bin(), now = Date.now();
    ui.sheet('<h3>Recently removed</h3>' + (list.length ? '<div class="binlist">' + list.map(function (x) {
      var left = Math.max(1, 30 - Math.floor((now - x.at) / 864e5));
      return '<div class="set"><div class="t"><div>' + esc(x.title) + '</div><div>' + (x.deck ? x.cards + (x.cards === 1 ? ' card · ' : ' cards · ') : '') + left + (left === 1 ? ' day' : ' days') + ' left</div></div><button class="btn small" data-key="' + esc(x.key) + '" data-id="' + esc(x.id) + '">Bring back</button></div>';
    }).join('') + '</div>' : '<p class="muted">Nothing here. Courses and decks you remove wait here for 30 days.</p>') + '<div class="btnrow"><button class="btn" data-x>Close</button></div>', function (el) {
      el.addEventListener('click', function (e) { var b = e.target.closest('[data-key]'); if (e.target.closest('[data-x]')) ui.closeSheet(); else if (b && unbin(b.dataset.key, b.dataset.id)) ui.closeSheet(); });
    });
  };
  /* One full backup a day, saved to Download/Engram, so it is still there if the app is removed. Only when something changed. */
  var backing = false;
  /** A short fingerprint of everything the learner made or did: it differs as soon as any of it does. */
  function changeMark() {
    var t = JSON.stringify([Object.keys(COURSES).sort(), S.srs, S.progress, S.edits, S.flags, S.removed, S.folders, S.meta, S.pauses, S.settings,
      Object.keys(COURSES).filter(function (c) { return COURSES[c].deck; }).sort().map(function (c) { var m = COURSES[c]; return [m.title, m.test, m.ask, m.cards]; })]);
    for (var i = 0, a = 5381, b = 52711; i < t.length; i++) { var c = t.charCodeAt(i); a = (a * 33) ^ c; b = (b * 31) ^ c; }
    return t.length + '.' + (a >>> 0).toString(36) + (b >>> 0).toString(36);
  }
  E.autoBackup = function (now) {
    if (S.settings.autoBackup === false && !now) return Promise.resolve();
    var decks = Object.keys(COURSES).some(function (c) { return COURSES[c].deck; });
    if (!decks && !Object.keys(S.progress).length) return Promise.resolve(); // nothing of the learner's own yet
    if (!now && (S.autoAt === E.today() || backing)) return Promise.resolve();
    var mark = changeMark();
    if (!now && S.autoMark === mark) return Promise.resolve();
    backing = true;
    var stamp = E.today() + (now ? '-' + Date.now() : '');
    return Bridge.async('autoBackup', { state: JSON.stringify(S), name: 'engram-auto-' + stamp + '.zip' }).then(function (r) {
      backing = false;
      if (r && r.ok) { S.autoAt = E.today(); S.autoMark = mark; S.autoErr = null; } else S.autoErr = (r && r.error) || 'failed';
      save(); return r;
    });
  };
  function dropSrs(cid) {
    Object.keys(S.srs).forEach(function (k) { if (k.split('|')[0] === cid) delete S.srs[k]; });
    Object.keys(S.miss).forEach(function (k) { if (k.split('|')[0] === cid) delete S.miss[k]; });
    if (S.resume && S.resume.cid === cid) S.resume = null;
    Object.keys(S.places || {}).forEach(function (k) { if (k.split('|')[0] === cid) delete S.places[k]; });
  }
  function checkCourse(cid) {
    var m = COURSES[cid];
    ui.toast('Checking…');
    V.validate(m, {
      readJson: function (p) { return fetch(E.url(cid, p)).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); },
      exists: function (p) { return fetch(E.url(cid, p), { method: 'HEAD' }).then(function (r) { return r.ok; }).catch(function () { return false; }); }
    }).then(function (r) {
      var list = r.errors.map(function (e) { return '✗ ' + e; }).concat(r.warnings.map(function (w) { return '⚠ ' + w; }));
      ui.sheet('<h3>' + (r.ok ? 'Course looks good' : 'Course has problems') + '</h3><p class="muted">' + r.units + ' units · ' + r.lessons + ' lessons · ' + r.errors.length + ' errors · ' + r.warnings.length + ' warnings</p>' +
        (list.length ? '<pre class="diag">' + esc(list.join('\n')) + '</pre>' : '') + '<div class="btnrow"><button class="btn" data-x>Done</button></div>', function (el) { $('[data-x]', el).onclick = ui.closeSheet; });
    });
  }

  VIEWS.course = function (cid) {
    var m = COURSES[cid];
    if (!m) return '<div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><h1>Not found</h1></div>';
    var pr = courseProgress(cid), nx = nextLesson(cid), p = S.progress[cid] || {}, due = dueCount(cid);
    var html = '<div' + accentStyle(m) + '><div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><div class="grow"></div><button class="iconbtn" data-cmenu="' + esc(cid) + '" aria-label="Course options">' + IC.more + '</button></div>';
    html += '<div class="glass chead"><div class="row"><div class="cicon" style="width:64px;height:64px;font-size:30px">' + courseIcon(m) + '</div><div class="grow"><div class="muted small">' + esc(m.subtitle || (m.author ? 'by ' + m.author : '')) + '</div></div><div class="ring" style="width:58px;height:58px">' + ring(pr.pct, 58, 6) + '<div class="val" style="font-size:14px">' + Math.round(pr.pct * 100) + '%</div></div></div>' +
      '<h2>' + esc(m.title) + '</h2>' + (m.description ? '<button class="cdesc' + (opened['about|' + cid] ? ' open' : '') + '" data-more aria-expanded="' + !!opened['about|' + cid] + '"><span>' + MD.inline(m.description, m._base) + '</span><b>More</b></button>' : '') +
      '<div class="btnrow">' + (nx ? '<button class="btn primary" data-play="' + esc(cid) + '|' + esc(nx.lesson.id) + '">' + IC.play + (pr.done ? 'Continue' : 'Start') + '</button>' : '<button class="btn primary" disabled>' + IC.check + 'Complete</button>') +
      (due ? '<button class="iconbtn cround" data-review="' + esc(cid) + '" aria-label="Review ' + due + ' due">' + IC.review + '<span class="due">' + (due > 99 ? '99+' : due) + '</span></button>' : '') +
      '<button class="iconbtn cround" data-nb aria-label="Notebook">' + IC.book + '</button></div></div><!--units-->';
    var seq = !!m.sequential, unlocked = true;
    var wonRow = false; // finished parts fold up to one line each, in one card
    m.units.forEach(function (u, ui2) {
      var udone = u.lessons.filter(function (l) { return p[l.id] && p[l.id].done; }).length, won = udone === u.lessons.length && udone > 0;
      if (!won && wonRow) { html += '</div>'; wonRow = false; }
      if (won && !wonRow) { html += '<div class="glass card qcard wonunits">'; wonRow = true; }
      var unitHead = html; html = '';
      if (!won) html += '<div class="glass unit"><div class="row" style="gap:10px;align-items:flex-start"><h3 class="grow">' + esc(u.title) + '</h3><span class="uprog">' + IC.crown + udone + '/' + u.lessons.length + '</span></div>' + (u.description ? '<p>' + MD.inline(u.description, m._base) + '</p>' : '') + '</div>'; else if (u.description) html += '<p class="muted small">' + MD.inline(u.description, m._base) + '</p>';
      html += '<div class="path" data-unit="' + esc(u.id) + '">';
      u.lessons.forEach(function (l, i) {
        var done = p[l.id] && p[l.id].done, isNext = nx && nx.lesson.id === l.id, locked = seq && !unlocked, perfect = done && (p[l.id].best || 0) >= 1;
        var off = Math.round(Math.sin((i + ui2 * 0.7) * 1.15) * 28);
        html += '<div class="pnode" data-off="' + off + '" style="display:flex;justify-content:center;transform:translateX(' + off + '%)"><button class="node' + (done ? ' done' : '') + (perfect ? ' perfect' : '') + (isNext ? ' next' : '') + (locked ? ' locked' : '') + '" data-lesson="' + esc(l.id) + '">' +
          (isNext ? '<span class="start">' + (pr.done ? 'NEXT' : 'START') + '</span>' : '') +
          '<div class="disc">' + (done ? IC.check.replace('<svg', '<svg class="ic"') : locked ? IC.lock.replace('<svg', '<svg class="ic"') : (l.icon ? '<span style="font-size:28px">' + esc(l.icon) + '</span>' : IC.star.replace('<svg', '<svg class="ic"'))) + '</div>' +
          '<div class="lbl">' + esc(l.title) + '</div>' + (l.minutes ? '<div class="mins">' + l.minutes + ' min</div>' : '') + '</button></div>';
        if (!done) unlocked = false;
      });
      var coff = Math.round(Math.sin((u.lessons.length + ui2 * 0.7) * 1.15) * 28);
      html += '<div class="pnode" data-off="' + coff + '" style="display:flex;justify-content:center;transform:translateX(' + coff + '%)"><button class="node crown' + (won ? ' won' : '') + '" data-crown="' + esc(u.id) + '"><div class="disc">' + IC.crown.replace('<svg', '<svg class="ic"') + '</div><div class="lbl">' + (won ? 'Unit crown earned' : 'Unit crown') + '</div><div class="mins">' + udone + ' of ' + u.lessons.length + ' lessons</div></button></div>';
      html += '</div>';
      html = unitHead + (won ? fold('unit|' + cid + '|' + u.id, 'crown', esc(u.title), udone + '/' + u.lessons.length, html, { cls: 'unit won' }) : html);
    });
    if (wonRow) html += '</div>';
    return html + '</div>';
  };
  BIND.course = function (v, cid) {
    bindCommon(v);
    S.lastCourse = cid; if (S.meta[cid]) S.meta[cid].last = Date.now(); save();
    var about = $('.cdesc', v), words = about && about.firstChild;
    if (about && !about.classList.contains('open') && words.scrollHeight <= words.clientHeight + 2) { about.classList.add('all'); about.disabled = true; } // it all fits on the line
    v.addEventListener('click', function (e) {
      var t;
      if ((t = e.target.closest('[data-more]'))) { var on = t.classList.toggle('open'); opened['about|' + cid] = on; t.setAttribute('aria-expanded', on); haptic('tick'); return; }
      if ((t = e.target.closest('[data-nb]'))) { haptic('tap'); E.go('notebook', cid); return; }
      if ((t = e.target.closest('[data-cmenu]'))) { courseMenu(cid); return; }
      if ((t = e.target.closest('[data-lesson]'))) { haptic('tap'); lessonSheet(cid, t.dataset.lesson, t.classList.contains('locked')); }
      if ((t = e.target.closest('[data-crown]'))) { haptic('tap'); if (E.Fun) E.Fun.crownSheet(cid, t.dataset.crown); }
    });
  };
  function lessonSheet(cid, lid, locked) {
    var m = COURSES[cid], info = lessonInfo(cid, lid), p = (S.progress[cid] || {})[lid];
    var mid = !!E.Player.placeIn(cid, lid);
    var html = '<div' + accentStyle(m) + '><div class="muted small">' + esc(info.unit.title) + '</div><h3>' + esc(info.lesson.title) + '</h3>' +
      (info.lesson.description ? '<p class="muted" style="margin:4px 0 0">' + MD.inline(info.lesson.description, m._base) + '</p>' : '') +
      '<p class="small muted">' + (info.lesson.minutes ? info.lesson.minutes + ' min · ' : '') + (mid ? 'In progress · your place is saved' : p && p.done ? 'Finished · best ' + Math.round((p.best || 0) * 100) + '% accuracy' : 'Not started') + '</p>' +
      (locked ? '<p class="small" style="color:var(--rose)">Finish the earlier lessons first.</p>' : '') +
      '<div class="btnrow"><button class="btn" data-a="0">Close</button><button class="btn primary" data-a="1"' + (locked ? ' disabled' : '') + '>' + IC.play + (mid ? 'Resume' : p && p.done ? 'Practice again' : 'Start') + '</button></div>' +
      (mid ? '<button class="btn ghost block small" style="margin-top:10px" data-a="2">Start over</button>' : '') + '</div>';
    ui.sheet(html, function (el) {
      el.addEventListener('click', function (e) {
        var b = e.target.closest('[data-a]'); if (!b) return;
        ui.closeSheet();
        if (b.dataset.a === '1') E.Player.startLesson(cid, lid); else if (b.dataset.a === '2') E.Player.startLesson(cid, lid, { fresh: true });
      });
    });
  }

  VIEWS.review = function () {
    var today = E.today(), due = dueCount();
    var html = '<div class="hdr"><div class="grow"><h1>Review</h1><div class="sub">Spaced repetition</div></div></div>';
    html += '<div class="glass card center" style="padding:26px 18px"><div class="ring" style="margin:0 auto">' + ring(due ? 1 : 0, 104, 10) + '<div class="val">' + due + '</div></div><div style="font-weight:700;font-size:18px;margin-top:12px">' + (due ? 'Ready to review' : 'All caught up') + '</div><div class="muted small" style="margin:4px 0 16px">' + (due ? 'Up to ' + Math.min(due, S.settings.reviewBatch) + ' items per session' : 'Come back tomorrow. Memories strengthen in between.') + '</div>' +
      '<button class="btn primary block" data-review=""' + (due ? '' : ' disabled') + '>' + IC.review + 'Start review</button></div>';
    var counts = {}, tomorrow = 0, week = 0, total = 0;
    Object.keys(S.srs).forEach(function (k) {
      var cid = k.split('|')[0]; if (!COURSES[cid]) return; total++;
      var it = S.srs[k];
      if (L.isDue(it, today)) counts[cid] = (counts[cid] || 0) + 1;
      else if (it.due <= L.addDays(today, 1)) tomorrow++;
      else if (it.due <= L.addDays(today, 7)) week++;
    });
    html += '<div class="statgrid"><div class="glass"><b>' + tomorrow + '</b><span>tomorrow</span></div><div class="glass"><b>' + week + '</b><span>this week</span></div><div class="glass"><b>' + total + '</b><span>in memory</span></div></div>';
    var cids = Object.keys(counts);
    if (cids.length) {
      html += '<div class="kicker">By course</div>';
      cids.forEach(function (cid) {
        var m = COURSES[cid];
        html += '<div class="glass course tap"' + accentStyle(m) + ' data-review="' + esc(cid) + '"><div class="cicon">' + courseIcon(m) + '</div><div class="grow"><div style="font-weight:700" class="ellipsis">' + esc(m.title) + '</div><div class="meta">' + counts[cid] + ' due</div></div>' + IC.play.replace('<svg', '<svg style="width:20px;height:20px;color:var(--cacc)"') + '</div>';
      });
    }
    return html;
  };
  BIND.review = function (v) { bindCommon(v); };

  VIEWS.stats = function () {
    var today = E.today(), d = S.days[today], sc = L.score(d, S.settings);
    var keys = Object.keys(S.days), lessons = 0, reviews = 0, ans = 0, cor = 0, ms = 0, best = 0, perfect = 0;
    keys.forEach(function (k) {
      var x = S.days[k]; lessons += x.lessons || 0; reviews += x.reviews || 0; ans += x.answered || 0; cor += x.correct || 0; ms += x.ms || 0;
      var s = L.score(x, S.settings).total; best = Math.max(best, s); if (s >= 100) perfect++;
    });
    var wk = 0; for (var i = 0; i < 7; i++) wk += L.score(S.days[L.addDays(today, -i)], S.settings).total;
    var first = keys.filter(function (k) { return L.active(S.days[k]); }).sort()[0], since = first ? Math.max(1, Math.min(7, L.daysBetween(first, today) + 1)) : 7; // someone new isn't averaged over days before they started
    var completed = Object.keys(COURSES).filter(function (c) { var p = courseProgress(c); return p.total && p.done === p.total; }).length;
    var html = '<div class="hdr"><div class="grow"><h1>Stats</h1></div></div>';
    html += '<div class="glass card"><div class="row"><div class="ring" style="width:110px;height:110px;flex:none">' + ring(sc.total / 100, 110, 11) + '<div class="val">' + sc.total + '</div></div><div class="grow parts">' +
      [['Learn', sc.parts.learn, (S.days[today] && S.days[today].dueStart) || (d && d.reviews) ? 40 : 65], ['Review', sc.parts.review, 25], ['Accuracy', sc.parts.accuracy, 20], ['Focus', sc.parts.focus, 15]].map(function (p) {
        return '<div class="prow"><span>' + p[0] + '</span><div class="bar"><i style="width:' + (p[2] ? Math.round(p[1] / p[2] * 100) : 0) + '%"></i></div><span>' + Math.round(p[1]) + '/' + p[2] + '</span></div>';
      }).join('') + '</div></div><div class="muted small" style="margin-top:6px">Today: <b style="color:var(--text)">' + L.tier(sc.total) + '</b> · goal ' + S.settings.dailyLessons + ' lesson' + (S.settings.dailyLessons > 1 ? 's' : '') + ' and ' + S.settings.focusMinutes + ' focused min</div></div>';
    var week = []; for (var w = 0; w < 7; w++) week.push(L.score(S.days[L.addDays(today, -w)], S.settings).total);
    var streak = L.streak(S.days, today, S.pauses), longest = L.longestStreak(S.days, S.pauses), avg = Math.round(wk / since), right = ans ? Math.round(cor / ans * 100) + '%' : '—', installed = Object.keys(COURSES).filter(function (c) { return !COURSES[c].deck; }).length;
    html += lines('<div class="qsum"><span data-stat="streak"><b>' + streak + '</b>streak</span><span data-stat="7-day avg"><b>' + avg + '</b>7-day average</span><span data-stat="accuracy"><b>' + right + '</b>accuracy</span></div>');
    var F = E.Fun || {}, credit = E.creditLines ? E.creditLines() : { college: '', milestones: '' };
    html += lines(fold('stats.week', 'stats', 'Last 7 days', 'best ' + Math.max.apply(null, week), weekBars()) +
      fold('stats.streaks', 'flameLine', 'Streaks', 'longest ' + longest, line('', 'Now', streak) + line('', 'Longest', longest, { stat: 'longest' })) +
      fold('stats.all', 'book', 'All time', lessons + ' lesson' + (lessons === 1 ? '' : 's'), line('', 'Lessons', lessons, { stat: 'lessons' }) + line('', 'Reviews', reviews, { stat: 'reviews' }) + line('', 'Time learning', fmtTime(ms), { stat: 'learning' }) + line('', 'Best day', best, { stat: 'best day' }) + line('', 'Peak days', perfect, { stat: 'peak days' })) +
      fold('stats.courses', 'library', 'Courses', installed, line('', 'Installed', installed, { stat: 'installed' }) + line('', 'Completed', completed, { stat: 'completed' }) + line('', 'Folders', S.folders.length, { stat: 'folders' })) +
      (F.yearLine ? F.yearLine() : '') + (F.leagueLine ? F.leagueLine('stats.league') : '') + (F.yearLine ? line('gift', 'Last week\'s recap', '', { attr: 'data-act="recap"' }) : '') + credit.college + credit.milestones);
    return html;
  };
  function fmtTime(ms) { var m = Math.round(ms / 60000); return m < 60 ? m + 'm' : (m / 60).toFixed(m < 600 ? 1 : 0) + 'h'; }
  BIND.stats = function (v) { bindCommon(v); };

  var ACCENTS = [['#A8E4F2', 'Aqua'], ['#BFD2FF', 'Periwinkle'], ['#86DCCB', 'Teal'], ['#C4BBE8', 'Lavender'], ['#B3A4E8', 'Violet'], ['#9ABFDB', 'Sky'], ['#D3EFF7', 'Ice']];
  VIEWS.settings = function () {
    var st = S.settings;
    function seg(key, vals, fmt) { return '<div class="seg">' + vals.map(function (v) { return '<button data-set="' + key + '" data-v="' + v + '" aria-pressed="' + (st[key] === v) + '" class="' + (st[key] === v ? 'on' : '') + '">' + (fmt ? fmt(v) : v) + '</button>'; }).join('') + '</div>'; }
    function tog(key) { return '<button class="toggle' + (st[key] ? ' on' : '') + '" role="switch" aria-checked="' + !!st[key] + '" data-tog="' + key + '" aria-label="' + ({ reduceMotion: 'Reduce motion', haptics: 'Haptics', sounds: 'Sounds' }[key] || key) + '"></button>'; }
    var diag = Bridge.call('diag') || {};
    var html = '<div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><h1>Settings</h1></div>';
    // Duskfall has one palette, so the accent picker is gone; the saved accent is kept untouched in settings.
    html += '<div class="kicker">Look</div><div class="glass card">' +
      '<div class="set"><div class="t"><div>Reduce motion</div></div>' + tog('reduceMotion') + '</div><div class="set"><div class="t"><div>Haptics</div></div>' + tog('haptics') + '</div></div>';
    html += '<div class="kicker">Goals & score</div><div class="glass card">' +
      '<div class="set"><div class="t"><div>Daily lessons</div><div>Counts toward Learn</div></div>' + seg('dailyLessons', [1, 2, 3, 5]) + '</div>' +
      '<div class="set"><div class="t"><div>Focus minutes</div><div>Counts toward Focus</div></div>' + seg('focusMinutes', [10, 15, 20, 30]) + '</div>' +
      '<div class="set"><div class="t"><div>Reviews per session</div></div>' + seg('reviewBatch', [10, 20, 30, 50]) + '</div>' +
      '<div class="set"><div class="t"><div>New day starts</div><div>For late nights</div></div>' + seg('dayStart', [0, 2, 4], function (v) { return v ? v + ' am' : '12 am'; }) + '</div></div>';
    html += '<div class="kicker">Data</div><div class="glass card" style="padding:6px 18px">' +
      '<button class="set" style="width:100%;text-align:left" data-act="export">' + IC.download.replace('<svg', '<svg style="width:22px;height:22px;color:var(--text2)"') + '<div class="t"><div>Export backup</div><div>Progress, folders and courses in one file</div></div></button>' +
      '<button class="set" style="width:100%;text-align:left" data-act="restore">' + IC.upload.replace('<svg', '<svg style="width:22px;height:22px;color:var(--text2)"') + '<div class="t"><div>Restore backup</div><div>Replaces everything on this phone</div></div></button>' +
      '<button class="set" style="width:100%;text-align:left" data-act="sample">' + IC.book.replace('<svg', '<svg style="width:22px;height:22px;color:var(--text2)"') + '<div class="t"><div>Reinstall sample course</div><div>Calculus: A First Look</div></div></button></div>';
    html += '<div class="kicker">About</div><div class="glass card"><div class="set"><div class="t"><div>Engram</div><div>Version ' + esc(diag.version || E.version) + ' · course format 1 · offline</div></div></div>' +
      '<button class="set" style="width:100%;text-align:left" data-act="diag"><div class="t"><div>Diagnostics</div><div>' + (diag.crash ? '<span style="color:var(--rose)">A crash was recorded. Tap to view.</span>' : 'Crash and error log') + '</div></div></button></div>';
    return html;
  };
  BIND.settings = function (v) {
    bindCommon(v);
    v.addEventListener('click', function (e) {
      var t;
      if ((t = e.target.closest('[data-set]'))) { S.settings[t.dataset.set] = +t.dataset.v; haptic('tick'); applyTheme(); save(); var sg = t.parentNode.querySelector('.on'); if (sg) sg.classList.remove('on'); t.classList.add('on'); placeSegs(t.closest('.view')); setTimeout(E.refresh, motionOff() ? 0 : 340); return; }
      if ((t = e.target.closest('[data-tog]'))) { var was = motionOff(); S.settings[t.dataset.tog] = !S.settings[t.dataset.tog]; t.classList.toggle('on'); haptic('tick'); applyTheme(); save(); setTimeout(E.refresh, was ? 0 : 200); return; }
      if ((t = e.target.closest('[data-accent]'))) { S.settings.accent = t.dataset.accent; haptic('tick'); applyTheme(); save(); E.refresh(); return; }
    });
  };
  function applyTheme() {
    if (safeAccent(S.settings.accent) !== S.settings.accent) S.settings.accent = '#B3A4E8'; // rose was removed as an app colour in 2.9
    // Duskfall 2.13: one palette; S.settings.accent is kept as saved but no longer paints anything
    document.documentElement.classList.toggle('reduce-motion', !!S.settings.reduceMotion);
    document.documentElement.style.setProperty('--ts', String(S.settings.textScale || 1));
  }
  E.applyTheme = applyTheme;

  function bindCommon(v) {
    v.addEventListener('click', function (e) {
      var t;
      if ((t = e.target.closest('[data-back]'))) { haptic('tap'); E.back(); return; }
      if ((t = e.target.closest('[data-go]'))) { haptic('tap'); E.go(t.dataset.go, null, { keep: t.dataset.go === 'settings' }); return; }
      if ((t = e.target.closest('[data-play]'))) { e.stopPropagation(); haptic('tap'); var p = t.dataset.play.split('|'); E.Player.startLesson(p[0], p[1]); return; }
      if ((t = e.target.closest('[data-review]'))) { e.stopPropagation(); haptic('tap'); E.Player.startReview(t.dataset.review || null); return; }
      if ((t = e.target.closest('[data-act]'))) { ACTIONS[t.dataset.act] && ACTIONS[t.dataset.act](); }
    });
  }

  /* ================= Actions ================= */
  var ACTIONS = E.ACTIONS = {};
  ACTIONS.import = function () { Bridge.async('importCourse').then(afterImport); };
  ACTIONS.newfolder = function () { ui.prompt('New folder', '', 'Create').then(function (n) { if (n) { newFolder(n); save(); E.refresh(); haptic('success'); } }); };
  function afterImport(r) {
    if (!r || r.cancelled) return;
    if (r.many) { afterImports(r.many); return; }
    if (!r.ok) { haptic('error'); ui.sheet('<h3>Couldn\'t import</h3><p class="muted">' + esc(r.error || 'Unknown error') + '</p><div class="btnrow"><button class="btn" data-x>OK</button></div>', function (el) { $('[data-x]', el).onclick = ui.closeSheet; }); return; }
    Object.keys(lessonCache).forEach(function (k) { if (k.split('|')[0] === r.id) delete lessonCache[k]; });
    var isNew = !S.meta[r.id];
    refreshCourses(); if (r.replaced) syncCards(r.id); save();
    haptic('success');
    var m = COURSES[r.id];
    if (!m) { E.refresh(); return; }
    if (m.deck) { E.Decks.imported(r); return; }
    ui.toast((r.replaced ? 'Updated ' : 'Imported ') + m.title + (r.replaced && r.prevVersion ? ' (' + r.prevVersion + ' → ' + (m.version || '?') + ')' : ''));
    if (isNew) {
      var sug = m.suggestedFolder, match = sug && S.folders.filter(function (f) { return f.name.toLowerCase() === sug.toLowerCase(); })[0];
      if (match) S.meta[r.id].folder = match.id;
      route = { name: 'library' }; history = []; render(true);
      setTimeout(function () { chooseFolder(r.id, sug); }, 400);
    } else E.refresh();
  }
  /** Several files at once, shared from another app: one message for all of them, and which ones didn't work. */
  function afterImports(list) {
    var ok = list.filter(function (r) { return r.ok; }), bad = list.filter(function (r) { return !r.ok; });
    lessonCache = {}; refreshCourses();
    ok.forEach(function (r) { if (r.replaced) syncCards(r.id); });
    save(); E.refresh(); haptic(bad.length ? 'error' : 'success');
    var said = ok.length ? 'Imported ' + ok.length + ' of ' + list.length + ' files' : 'Couldn\'t import';
    if (!bad.length) { ui.toast('Imported ' + ok.length + ' files'); return; }
    ui.sheet('<h3>' + said + '</h3>' + bad.map(function (r) { return '<p class="muted">' + (r.file ? esc(r.file) + ': ' : '') + esc(r.error || 'Unknown error') + '</p>'; }).join('') + '<div class="btnrow"><button class="btn" data-x>OK</button></div>', function (el) { $('[data-x]', el).onclick = ui.closeSheet; });
  }
  E.afterImport = afterImport;
  ACTIONS.export = function () {
    var name = 'engram-backup-' + E.today() + '.zip';
    Bridge.async('exportBackup', { state: JSON.stringify(S), name: name }).then(function (r) {
      if (r && r.ok) ui.toast('Backup saved' + (r.note ? '. ' + r.note : '')); else if (r && !r.cancelled) ui.toast('Backup failed: ' + (r.error || ''));
    });
  };
  ACTIONS.bin = function () { E.binSheet(); };
  ACTIONS.autobackup = function () { var g = S.settings; g.autoBackup = g.autoBackup === false; haptic('tick'); save(); E.refresh(); };
  setTimeout(function () { if (S) E.autoBackup(); }, 9000);
  document.addEventListener('visibilitychange', function () { if (S && COURSES && document.hidden) E.autoBackup(); });
  ACTIONS.restore = function () {
    ui.confirm('Restore a backup?', 'This replaces all progress, folders and courses on this device with the backup. A copy of what you have now is saved to Download/Engram first.', 'Choose file', true).then(function (ok) {
      if (ok) restore();
    });
  };
  function restore() {
    (E.lost ? Promise.resolve() : E.autoBackup(true)).then(function (b) { // a copy of how things are now comes first
      return !b || b.ok ? true : ui.confirm('Restore without a copy?', 'What you have now couldn\'t be saved first (' + (b.error || 'failed') + '). Restoring replaces it.', 'Restore anyway', true);
    }).then(function (go) { return go ? Bridge.async('importBackup') : null; }).then(function (r) {
      if (!r || r.cancelled) return;
      if (!r.ok) { ui.toast('Restore failed: ' + (r.error || '')); return; }
      try { S = migrate(JSON.parse(r.state)); } catch (e) { ui.toast('Backup file is damaged'); return; }
      E.lost = false; lessonCache = {}; refreshCourses(); applyTheme(); save(true); E.go('today'); E.refresh(); if (E.afterRestore) E.afterRestore(); ui.toast('Backup restored');
    });
  }
  ACTIONS.sample = function () {
    Bridge.async('installSample').then(function (r) {
      lessonCache = {}; refreshCourses();
      (r.results || []).forEach(function (x) { if (x.ok) { placeSample(x.id); } });
      var rs = r.results || [], bad = rs.filter(function (x) { return !x.ok && !x.skipped; }).length;
      save(); ui.toast(!r.ok ? 'Couldn\'t install: ' + (r.error || '') : bad ? bad + ' of ' + rs.length + ' built-in courses couldn\'t be installed' : 'Built-in courses and decks installed'); E.refresh();
    });
  };
  /** File a built-in course in its suggested folder (call after refreshCourses so the manifest is known). */
  function placeSample(id) {
    if (!S.meta[id]) S.meta[id] = { folder: null, added: Date.now() };
    if (COURSES[id] && COURSES[id].deck) return; // decks have their own list
    if (!S.meta[id].folder) {
      var name = (COURSES[id] && COURSES[id].suggestedFolder) || 'Fundamentals';
      var f = S.folders.filter(function (x) { return x.name.toLowerCase() === name.toLowerCase(); })[0] || newFolder(name);
      S.meta[id].folder = f.id;
    }
  }
  ACTIONS.diag = function () {
    var d = Bridge.call('diag') || {};
    var txt = 'Engram ' + (d.version || E.version) + '\n' + (d.device || '') + '\n\n' + (d.crash ? '— Last crash —\n' + d.crash + '\n\n' : 'No crashes recorded.\n\n') + (d.errors ? '— Errors —\n' + d.errors : 'No errors logged.');
    ui.sheet('<h3>Diagnostics</h3><pre class="diag">' + esc(txt) + '</pre><div class="btnrow"><button class="btn" data-c>Clear</button><button class="btn primary" data-x>Done</button></div>', function (el) {
      $('[data-x]', el).onclick = ui.closeSheet;
      $('[data-c]', el).onclick = function () { Bridge.call('clearDiag'); ui.closeSheet(); ui.toast('Cleared'); E.refresh(); };
    });
  };

  function syncCards(cid) { return E.syncCards(cid); } // defined in features.js with the rest of the review-item intake

  /* ================= Widget ================= */
  function pushWidget() {
    if (!Bridge.native) return;
    var today = E.today(), d = S.days[today], sc = L.score(d, S.settings), lastActive = null;
    Object.keys(S.days).forEach(function (k) { if (L.active(S.days[k]) && (!lastActive || k > lastActive)) lastActive = k; });
    var nx = E.target ? E.target() : null, used = inUse(), dueOn = {}; // reviews due by each of the next days, so the widget and the reminder stay right while the app is closed
    for (var i = 0; i < 15; i++) dueOn[L.addDays(today, i)] = 0;
    Object.keys(S.srs).forEach(function (k) { var it = S.srs[k]; if (!it.suspended && used(k)) Object.keys(dueOn).forEach(function (d2) { if (it.due <= d2) dueOn[d2]++; }); });
    Bridge.call('updateWidget', { streak: L.streak(S.days, today, S.pauses), lastActive: lastActive, aliveUntil: L.aliveUntil(S.days, today, S.pauses), rest: !!S.pauses[today], scoreDay: today, score: sc.total, tier: L.tier(sc.total), due: dueOn[today], dueOn: dueOn, next: nx ? nx.lesson.title : '', course: nx ? COURSES[nx.cid].title : '', dayStart: S.settings.dayStart, restDays: Object.keys(S.pauses).filter(function (k) { return k >= today; }) });
  }

  E.h = { opened: opened, line: line, fold: fold, lines: lines, courseIcon: courseIcon, accentStyle: accentStyle, courseProgress: courseProgress, weekBars: weekBars, greeting: greeting, dayName: dayName, bindCommon: bindCommon, fmtTime: fmtTime, allLessons: allLessons, ACCENTS: ACCENTS };

  /* ================= Errors ================= */
  function reportError(e) {
    var msg = (e && (e.stack || e.message)) || String(e);
    try { Bridge.call('logError', { msg: msg.slice(0, 2000) }); } catch (x) {}
  }
  E.reportError = reportError;
  E.route = function () { return route; };
  E.motionOff = motionOff;
  E.fmtTime = fmtTime;
  window.addEventListener('error', function (e) { reportError(e.error || e.message); });
  window.addEventListener('unhandledrejection', function (e) { reportError(e.reason); });

  /* ================= Boot ================= */
  E.insets = function (top, bottom, kb) {
    var r = document.documentElement.style;
    r.setProperty('--st', top + 'px'); r.setProperty('--sb', bottom + 'px'); r.setProperty('--kb', (kb || 0) + 'px');
  };
  E.handleIntent = function () {
    for (var r; (r = Bridge.call('pendingIntent')) && r.kind === 'import';) afterImport(r.result);
  };
  var booted = false;
  function boot(token) {
    if (booted) return; booted = true;
    Bridge.token = token || null;
    loadState();
    var updated = [], fresh = [];
    if (Bridge.native) {
      var r = Bridge.call('seedSample') || {}; // installs on first launch; refreshes built-in courses after an app update
      (r.results || []).forEach(function (x) { if (x.ok && x.replaced) updated.push(x.id); else if (x.ok) fresh.push(x.id); });
    }
    S.sampleSeeded = true;
    refreshCourses();
    fresh.forEach(placeSample);
    updated.forEach(syncCards);
    if (!Bridge.native) Object.keys(COURSES).forEach(function (id) { if (!S.meta[id].folder && /^engram\./.test(id)) placeSample(id); });
    E.day(); save(true);
    applyTheme();
    $('#tabs').addEventListener('click', function (e) { var b = e.target.closest('[data-tab]'); if (b) { haptic('tick'); E.go(b.dataset.tab); } });
    window.addEventListener('resize', function () { var pl = $('#tabs .pill'); if (pl) { pl.style.width = ''; pl._x = null; updateTabs(); } });
    $('#scrim').addEventListener('click', function () { ui.closeSheet(); });
    if (S.settings.openTo) { // where this person wants to land: 1 lessons, 2 flashcards
      route = { name: 'library', arg: null };
      var dk = S.settings.openTo === 2 && E.Decks.list()[0]; if (dk) { history = [route]; route = { name: 'deck', arg: dk }; }
    }
    if (E.Decks) E.Decks.plan();
    if (E.Fun && E.Fun.applyLook) E.Fun.applyLook(); // the chosen sky is there from the first screen
    render(true);
    E.handleIntent();
    if (E.lost) {
      S.autoAt = E.today(); // no backup of an empty app beside the good ones today
      ui.confirm('Your progress can\'t be read', 'The file Engram keeps on this device is damaged. Engram saves a copy every day in Download/Engram: choose the newest one to get your progress back. You can also do it later, in Settings.', 'Choose a backup').then(function (ok) { if (ok) restore(); });
    }
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) { E.leaving(); return; }
      freshen();
    });
    /** Never lose the last answer or the place in a lesson if the app is killed in the background. Android calls this too, as a window closes. */
    E.leaving = function () { if (E.Player && E.Player.keepPlace) E.Player.keepPlace(); save(true); };
    function freshen() {
      shown = stamp(); E.Decks.plan(); E.day();
      // someone writing keeps their words, cursor and picture: the picture picker also counts as leaving the app
      var at = document.activeElement, writing = route.name === 'card' || route.name === 'cardlist' || (at && at.closest('#view') && at.matches('input,textarea'));
      if (!writing && !(E.Player && E.Player.isOpen())) E.refresh(); else shown = '';
    }
    // a laptop window can stay open for days without ever being hidden: a new day (or a new greeting) still arrives
    function stamp() { return E.today() + greeting(); }
    var shown = stamp();
    function clock() { if (document.hidden || shown === stamp() || document.querySelector('.sheet.on')) return; var day = shown.slice(0, 10) !== E.today(); freshen(); if (day) { save(); E.autoBackup(); } }
    setInterval(clock, 30000); window.addEventListener('focus', clock); E.clock = clock;
  }
  window.__engramBoot = boot;
  if (!Bridge.native) document.addEventListener('DOMContentLoaded', function () { boot(null); });
  else setTimeout(function () { if (!booted) document.body.insertAdjacentHTML('beforeend', '<div class="err" style="position:fixed;top:40%;left:20px;right:20px;z-index:99">Engram could not connect to the app shell. Close and reopen it.</div>'); }, 6000);
})();
