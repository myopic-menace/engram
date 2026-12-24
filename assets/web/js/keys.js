/* Keyboard, mouse and slow-graphics support, for Engram on a laptop (the same app, running in Waydroid).
   The keys are listed for the person in KEYS below (Settings, or the ? key). */
(function () {
  'use strict';
  var E = window.Engram, html = document.documentElement;
  var KEYS = [
    ['In a lesson or review', [['Space or Enter', 'Main button, or flip the card'], ['1 to 9', 'Pick an answer or a tile'], ['Backspace', 'Take the last tile back'], ['T or F', 'True or false'], ['← →', 'Not yet or Got it; back and on']]],
    ['Everywhere', [['Esc', 'Back'], ['Ctrl 1 to 4', 'Today, Library, Review, Stats'], ['/', 'Search'], ['↑ ↓ Page Up Page Down', 'Scroll, or move in a menu'], ['Ctrl Enter', 'Save or go on while typing'], ['Ctrl + and Ctrl −', 'Lesson text size']]],
    ['Two players', [['1 to 4', 'The left player\'s answers'], ['7 to 0', 'The right player\'s answers']]]
  ];
  E.ACTIONS.keys = function () {
    E.ui.sheet('<h3>Keyboard</h3>' + KEYS.map(function (g) { return '<div class="kicker">' + g[0] + '</div><div class="infolist">' + g[1].map(function (k) { return '<div class="inforow"><span class="muted">' + k[1] + '</span><b>' + k[0] + '</b></div>'; }).join('') + '</div>'; }).join('') + '<div class="btnrow"><button class="btn primary" data-x>Done</button></div>', function (el) { el.querySelector('[data-x]').onclick = E.ui.closeSheet; });
  };

  /* ---------- Mouse or finger ----------
     Android names the touchscreen as the main pointer and Waydroid's mouse as one that can't hover, so (hover) and
     (pointer) media queries never see a laptop. What the person really uses decides instead. */
  var DESK = 'engram-mouse';
  function mouse(on) {
    if (html.classList.contains('mouse') === on) return;
    html.classList.toggle('mouse', on);
    try { if (on) localStorage.setItem(DESK, '1'); else localStorage.removeItem(DESK); } catch (e) {}
  }
  try { if (localStorage.getItem(DESK)) html.classList.add('mouse'); } catch (e) {}
  ['pointermove', 'pointerdown'].forEach(function (t) { document.addEventListener(t, function (e) { if (e.pointerType === 'mouse') mouse(true); else if (e.pointerType === 'touch') mouse(false); }, { capture: true, passive: true }); });
  /** Someone with a mouse or a keyboard: Settings then shows the list of keys. */
  E.atDesk = function () { return html.classList.contains('mouse') || typed; };
  var typed = false;

  /* A row that runs off the side is pulled along with the mouse, as a finger does. */
  function sideways(n) { for (; n && n !== document.body && n.nodeType === 1; n = n.parentElement) if (n.scrollWidth > n.clientWidth + 2 && /auto|scroll/.test(getComputedStyle(n).overflowX)) return n; return null; }
  var pull = null;
  document.addEventListener('pointerdown', function (e) {
    pull = null; if (e.pointerType !== 'mouse' || e.button || e.target.matches('input, textarea, select')) return;
    var row = sideways(e.target); if (row && !row.closest('.md')) pull = { row: row, x: e.clientX, left: row.scrollLeft, on: false }; // words in a lesson are for selecting
  }, true);
  document.addEventListener('pointermove', function (e) {
    if (!pull) return;
    if (!(e.buttons & 1)) { drop(); return; }
    var dx = e.clientX - pull.x;
    if (!pull.on && Math.abs(dx) < 6) return;
    if (!pull.on) { pull.on = true; pull.row.style.scrollSnapType = 'none'; }
    pull.row.scrollLeft = pull.left - dx;
  }, true);
  function drop() { var p = pull; pull = null; if (p && p.on) { p.row.style.scrollSnapType = ''; swallow = Date.now(); } }
  var swallow = 0;
  ['pointerup', 'pointercancel'].forEach(function (t) { document.addEventListener(t, drop, true); });
  document.addEventListener('click', function (e) { if (e.isTrusted && e.detail && Date.now() - swallow < 60) { e.preventDefault(); e.stopPropagation(); } swallow = 0; }, true); // letting go of the row opens nothing

  /* ---------- Keyboard ---------- */
  /* Was the button in focus reached with a key, or only clicked? (:focus-visible turns true at the next key press either way.)
     After a click, Enter still means Check and Space still scrolls. */
  var lastKey = false, reached = null;
  document.addEventListener('pointerdown', function () { lastKey = false; reached = null; }, true);
  document.addEventListener('keydown', function () { lastKey = true; }, true);
  document.addEventListener('focusin', function (e) { reached = lastKey ? e.target : null; });
  /** Cards that open something are reached with Tab, like the buttons. */
  E.reach = function (root) { root.querySelectorAll('.tap:not(button):not(a):not([tabindex])').forEach(function (n) { n.tabIndex = 0; if (!n.querySelector('button')) n.setAttribute('role', 'button'); }); };
  function vis(n) { return n && !n.disabled && n.offsetParent !== null ? n : null; }
  var aim = null;
  function scroll(box, key, shift) {
    if (!box) return false;
    var page = box.clientHeight * 0.88, top = aim && aim.box === box && Date.now() - aim.at < 400 ? aim.top : box.scrollTop; // a second press during the glide adds to it
    var to = { ArrowDown: top + 64, ArrowUp: top - 64, PageDown: top + page, PageUp: top - page, ' ': top + (shift ? -page : page), Home: 0, End: box.scrollHeight }[key];
    if (to == null) return false;
    to = Math.max(0, Math.min(box.scrollHeight - box.clientHeight, to));
    var glide = !E.motionOff() && /Page| /.test(key); aim = glide ? { box: box, top: to, at: Date.now() } : null;
    box.scrollTo({ top: to, behavior: glide ? 'smooth' : 'auto' });
    return true;
  }
  var SIZES = [0.9, 1, 1.15, 1.3];
  function textSize(by) {
    var s = E.state().settings, i = SIZES.indexOf(s.textScale), n = by ? SIZES[Math.max(0, Math.min(SIZES.length - 1, (i < 0 ? 1 : i) + by))] : 1;
    if (n === s.textScale) return;
    s.textScale = n; html.style.setProperty('--ts', String(n)); E.save();
    if (E.route().name === 'settings') E.refresh();
    E.ui.toast('Lesson text size ' + ['S', 'M', 'L', 'XL'][SIZES.indexOf(n)]);
  }
  function inSheet(e, sheet, typing) {
    var a = document.activeElement;
    if (e.key === 'Enter' && e.ctrlKey) { var b = vis(sheet.querySelector('.btn.primary')); if (b) { e.preventDefault(); if (!e.repeat) b.click(); } return; }
    if (typing || e.ctrlKey || !/^Arrow(Up|Down)$/.test(e.key)) return;
    var items = [].filter.call(sheet.querySelectorAll('.mopt'), vis), i = items.indexOf(a); if (!items.length) return;
    e.preventDefault(); items[i < 0 ? (e.key === 'ArrowDown' ? 0 : items.length - 1) : (i + (e.key === 'ArrowDown' ? 1 : items.length - 1)) % items.length].focus();
  }
  document.addEventListener('keydown', function (e) {
    if (!E.state()) return;
    if (e.key && e.key !== 'Unidentified' && e.key.length > 1 && !/^(Enter|Backspace|GoBack|Process)$/.test(e.key)) typed = true; // a key no on-screen keyboard has
    if (e.defaultPrevented || e.metaKey || e.isComposing) return;
    var a = document.activeElement, typing = a && a.matches('input:not([type=range]), textarea, select, [contenteditable]'), sheets = document.querySelectorAll('.sheet.on');
    if (sheets.length) { inSheet(e, sheets[sheets.length - 1], typing); return; }
    var p = E.Player && E.Player.isOpen() ? document.getElementById('player') : null, hit = null, key = e.key;
    if (e.altKey) { if (key === 'ArrowLeft' && !typing) { e.preventDefault(); E.back(); } return; }
    if (key === 'Escape') { e.preventDefault(); if (typing) a.blur(); E.back(); return; }
    if (e.ctrlKey) {
      if (key === 'Enter') hit = p ? vis(p.querySelector('.fb.on .btn.primary')) || vis(p.querySelector('.pfoot .btn')) : vis(document.querySelector('#view [data-next], #view [data-make]'));
      else if (/^[1-4]$/.test(key) && !p) hit = document.querySelectorAll('#tabs button')[key - 1];
      else if (key === '=' || key === '+') { e.preventDefault(); textSize(1); } else if (key === '-') { e.preventDefault(); textSize(-1); } else if (key === '0') { e.preventDefault(); textSize(0); }
      if (hit) { e.preventDefault(); if (!e.repeat) hit.click(); }
      return;
    }
    if (typing) return;
    if (key === '?') { e.preventDefault(); E.ACTIONS.keys(); return; }
    var go = key === 'Enter' || key === ' ', tabbed = a && a === reached, slider = a && a.matches('input[type=range]');
    if (slider && !go) return;
    if (!p) {
      if (go && tabbed && a.matches('.tap:not(button)')) { e.preventDefault(); if (!e.repeat) a.click(); return; }
      if (go && tabbed && a !== document.body) return; // reached with Tab: it gets the key itself
      if (key === '/') { var q = vis(document.querySelector('#view .lsearch input, #view .search input')); if (q) { e.preventDefault(); q.focus(); } return; }
      if (key !== 'Enter' && scroll(document.getElementById('view'), key, e.shiftKey)) e.preventDefault();
      return;
    }
    var card = p.querySelector('.flash'), grades = card && card.classList.contains('flipped') ? p.querySelector('.grades') : null, body = p.querySelector('.pbody');
    if (go && tabbed && p.contains(a) && a.matches('button, summary, a') && !(card && card.contains(a))) return;
    if (grades) {
      var gs = grades.querySelectorAll('[data-g]');
      hit = key === 'ArrowLeft' ? gs[0] : key === 'ArrowRight' || go ? grades.querySelector('[data-g="3"]') : /^[1-9]$/.test(key) ? gs[+key - 1] : null;
    } else if (card && (go || key === 'ArrowUp' || key === 'ArrowDown')) hit = card;
    else if (/^[1-9]$/.test(key)) hit = vis(p.querySelectorAll('.pbody .opt')[key - 1]) || tile(p, +key);
    else if (/^[tf]$/i.test(key)) hit = vis(p.querySelector('.tf [data-v="' + (/t/i.test(key) ? 1 : 0) + '"]'));
    else if (key === 'Backspace') hit = [].filter.call(p.querySelectorAll('.answer-line [data-p]'), vis).pop() || [].filter.call(p.querySelectorAll('.blank.filled'), vis).pop();
    else if (key === 'ArrowLeft') { var back = p.querySelector('[data-prev]'); hit = back && back.style.visibility !== 'hidden' ? back : null; }
    else if (go || key === 'ArrowRight' && onward()) hit = vis(p.querySelector('.fb.on .btn.primary')) || vis(p.querySelector('.pfoot .btn'));
    if (hit) { e.preventDefault(); if (!e.repeat) hit.click(); }
    else if (!go && scroll(grades && scrolls(card.querySelector('.back .dface')) || body, key, e.shiftKey)) e.preventDefault();
  });
  function scrolls(n) { return n && n.scrollHeight > n.clientHeight + 2 ? n : null; }
  /** The right arrow only moves on from something read, never past a question. */
  function onward() { var c = E.Player._cur(); return !!(c && c.ctl && !c.ctl.graded); }
  /** Tiles are picked by their place. Tiles that are numbers themselves are left out: "2" should not pick another one. */
  function tile(p, n) { var b = p.querySelectorAll('.pbody .bank .chip'), t = b[n - 1]; return t && !t.classList.contains('used') && ![].some.call(b, function (x) { return /^\s*[\d.,−-]+\s*$/.test(x.textContent); }) ? t : null; }
  /** Without a graphics chip the glass blur is drawn by the processor, so it is left out. */
  E.lite = function () {
    try {
      var gl = document.createElement('canvas').getContext('webgl'), x = gl && gl.getExtension('WEBGL_debug_renderer_info');
      var name = gl ? String(gl.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : gl.RENDERER)) : 'none', lose = gl && gl.getExtension('WEBGL_lose_context');
      if (lose) lose.loseContext();
      return /swiftshader|llvmpipe|softpipe|software|^none$/i.test(name);
    } catch (e) { return false; }
  };
  /** Asking starts the graphics chip, so "it has one" is remembered for a week, or until the browser part is updated. */
  function liteNow() {
    var k = 'engram.gpu', v = navigator.userAgent, old = null, week = 7 * 864e5;
    try { old = JSON.parse(localStorage.getItem(k)); } catch (e) { }
    if (old && old.v === v && Math.abs(Date.now() - old.at) < week) return false;
    var lite = E.lite();
    try { if (lite) localStorage.removeItem(k); else localStorage.setItem(k, JSON.stringify({ v: v, at: Date.now() })); } catch (e) { }
    return lite;
  }
  setTimeout(function () { document.documentElement.classList.toggle('lite', liteNow()); }, 300);
})();
