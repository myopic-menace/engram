/* Scratch paper: a sheet to work on by hand under (or beside) a question with numbers in it.
   The question stays in view. What was written stays with its question, also when the app is closed, until another sheet is started. */
(function () {
  'use strict';
  var E = window.Engram, IC = window.ICON, P = E.Pad = {}, KEEP = 'engram-pad';
  var now = null, box = null; // now: { key, ink: [{ p: [x, y, …], w }] } for the question on the screen
  var ERASER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m4 14 9-9 7 7-8 8H8z"/><path d="m9 9 7 7M12 20h8"/></svg>';
  function icon(svg) { return svg.replace('<svg', '<svg style="width:18px;height:18px"'); }
  function load(key) { try { var o = JSON.parse(localStorage.getItem(KEEP)); if (o && o.key === key && Array.isArray(o.ink)) return o; } catch (e) {} return { key: key, ink: [] }; }
  function keep() { try { if (!now.ink.length) { localStorage.removeItem(KEEP); return; } var t = JSON.stringify(now); if (t.length < 600000) localStorage.setItem(KEEP, t); } catch (e) {} }
  /** Is there something here to work out? A typed number or formula, an equation, or a question with at least two numbers. */
  P.wants = function (s) {
    if (!s || !E.Player.isGraded(s) || /^(truefalse|match|write|explain|label|page|graph|element|words|cloze)$/.test(s.type)) return false;
    if (s.type === 'balance' || s._vals || s.type === 'input' && (s.math || s.numeric || typeof s.answer === 'number')) return true;
    var t = String(s.prompt || s.text || ''); return /\$[^$]*[=+\-^\\]/.test(t) || (t.replace(/\b(1[5-9]|20)\d\d\b/g, '').match(/\d[\d.,]*/g) || []).length > 1; // years are not sums
  };
  /** Called for every question as it appears. */
  P.offer = function (entry, wrap) {
    P.close(); now = null; var s = entry.step; if (!P.wants(s)) return;
    now = load(entry.key + '|' + (s._vi || 0) + '|' + JSON.stringify(s._vals || ''));
    var b = document.createElement('button'); b.className = 'hintbtn padbtn'; b.innerHTML = icon(IC.edit) + 'Scratch paper'; b.onclick = function () { E.haptic('tap'); P.open(); };
    var hint = wrap.querySelector('.hintbtn'); if (hint) hint.insertAdjacentElement('afterend', b); else wrap.appendChild(b);
  };
  P.isOpen = function () { return !!box; };
  P.close = function () { if (!box) return false; box._off(); box.remove(); box = null; document.getElementById('player').classList.remove('padon'); if (now) keep(); return true; };
  P.open = function () {
    if (box || !now) return; var player = document.getElementById('player'), a = document.activeElement; if (a && a.matches('input, textarea')) a.blur();
    box = document.createElement('div'); box.className = 'pad'; box.setAttribute('role', 'group'); box.setAttribute('aria-label', 'Scratch paper');
    box.innerHTML = '<div class="padbar"><button class="iconbtn" data-p="undo" aria-label="Undo the last line">' + IC.undo + '</button><button class="iconbtn" data-p="rub" aria-label="Eraser" aria-pressed="false">' + ERASER + '</button><button class="iconbtn" data-p="clear" aria-label="Clear the paper">' + IC.trash + '</button><span class="grow"></span><button class="btn small" data-p="done">Done</button></div><canvas aria-label="Write here"></canvas>';
    player.insertBefore(box, player.querySelector('.pfoot')); player.classList.add('padon');
    // the question stays readable: the paper takes what is left under it, between half and seven tenths of the screen
    var body = player.querySelector('.pbody'), ask = body.querySelector('.prompt') || body.querySelector('.sbody') || body;
    body.scrollTop += ask.getBoundingClientRect().top - body.getBoundingClientRect().top - 6;
    var room = player.getBoundingClientRect().bottom - ask.getBoundingClientRect().bottom - 14; box.style.flexBasis = Math.max(50, Math.min(70, 100 * room / player.clientHeight)) + '%';
    body.scrollTop += ask.getBoundingClientRect().top - body.getBoundingClientRect().top - 6;
    var cv = box.querySelector('canvas'), x = cv.getContext('2d'), dpr = 1, W = 0, H = 0, top = 0, line = null, rub = false, pts = {}, pan = null, pen = false, past = [], mine = now;
    function size() { var r = cv.getBoundingClientRect(); if (!r.width) return; dpr = Math.min(3, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); draw(); }
    function draw() {
      x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, W, H); x.fillStyle = 'rgba(200,215,255,.16)';
      for (var gy = 24 - top % 24; gy < H; gy += 24) for (var gx = 12; gx < W; gx += 24) x.fillRect(gx, gy, 1.5, 1.5); // dots, to line numbers up
      x.translate(0, -top); x.strokeStyle = x.fillStyle = '#EDF2FF'; x.lineCap = x.lineJoin = 'round'; mine.ink.forEach(stroke); if (line) stroke(line);
    }
    function stroke(s) {
      var p = s.p, i; x.lineWidth = s.w;
      if (p.length < 5) { x.beginPath(); x.arc(p[0], p[1], s.w * 0.75, 0, 7); x.fill(); return; }
      x.beginPath(); x.moveTo(p[0], p[1]); for (i = 2; i < p.length - 2; i += 2) x.quadraticCurveTo(p[i], p[i + 1], (p[i] + p[i + 2]) / 2, (p[i + 1] + p[i + 3]) / 2); x.lineTo(p[p.length - 2], p[p.length - 1]); x.stroke();
    }
    function at(e) { var r = cv.getBoundingClientRect(); return [Math.round((e.clientX - r.left) * 10) / 10, Math.round((e.clientY - r.top + top) * 10) / 10]; }
    function mark() { past.push(mine.ink.slice()); if (past.length > 60) past.shift(); }
    function wipe(q) { // the lines under the finger go, whole
      var left = mine.ink.filter(function (s) { var p = s.p; for (var i = 0; i < p.length; i += 2) { var ax = p[i], ay = p[i + 1], bx = i + 2 < p.length ? p[i + 2] : ax, by = i + 2 < p.length ? p[i + 3] : ay, l = (bx - ax) * (bx - ax) + (by - ay) * (by - ay), t = l ? Math.max(0, Math.min(1, ((q[0] - ax) * (bx - ax) + (q[1] - ay) * (by - ay)) / l)) : 0, dx = ax + t * (bx - ax) - q[0], dy = ay + t * (by - ay) - q[1]; if (dx * dx + dy * dy < 144) return false; } return true; });
      if (left.length !== mine.ink.length) { if (!wiped) { mark(); wiped = true; } mine.ink = left; draw(); }
    }
    var wiped = false;
    cv.addEventListener('pointerdown', function (e) {
      if (e.button) return; e.preventDefault(); try { cv.setPointerCapture(e.pointerId); } catch (z) {}
      if (e.pointerType === 'pen') pen = true; pts[e.pointerId] = e.clientY; var n = Object.keys(pts).length;
      if (n === 2 || pen && e.pointerType === 'touch') { line = null; pan = { id: e.pointerId, y: e.clientY, top: top }; draw(); return; } // two fingers (or the hand beside a pen) move the paper
      if (n > 2) return; wiped = false; if (rub) wipe(at(e)); else { line = { p: at(e), w: 2.6 }; draw(); }
    });
    cv.addEventListener('pointermove', function (e) {
      if (!(e.pointerId in pts)) return; pts[e.pointerId] = e.clientY;
      if (pan) { if (pan.id === e.pointerId) slide(pan.top + pan.y - e.clientY); return; }
      if (rub) { wipe(at(e)); return; } if (!line) return;
      (e.getCoalescedEvents && e.getCoalescedEvents().length ? e.getCoalescedEvents() : [e]).forEach(function (c) { var q = at(c), p = line.p; if (Math.hypot(q[0] - p[p.length - 2], q[1] - p[p.length - 1]) > 1.2) p.push(q[0], q[1]); }); draw();
    });
    function slide(y) { top = Math.max(0, Math.min(4000, y)); draw(); }
    function up(e) { if (!(e.pointerId in pts)) return; delete pts[e.pointerId]; if (pan) { if (!Object.keys(pts).length) pan = null; return; } if (line && e.type !== 'pointercancel') { mark(); mine.ink.push(line); } line = null; draw(); keep(); }
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    cv.addEventListener('wheel', function (e) { e.preventDefault(); slide(top + e.deltaY); }, { passive: false });
    function undo() { if (!past.length && mine.ink.length) past.push(mine.ink.slice(0, -1)); if (past.length) { mine.ink = past.pop(); draw(); keep(); } }
    function rubber(on) { rub = on; var b = box.querySelector('[data-p="rub"]'); b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }
    box.addEventListener('click', function (e) {
      var b = e.target.closest('[data-p]'); if (!b) return; E.haptic('tick'); var d = b.dataset.p;
      if (d === 'undo') undo(); else if (d === 'rub') rubber(!rub); else if (d === 'clear') { if (mine.ink.length) { mark(); mine.ink = []; top = 0; rubber(false); draw(); keep(); } } else P.close();
    });
    function keys(e) { if (e.key.toLowerCase() === 'z' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); e.stopPropagation(); undo(); } }
    function typing(e) { if (e.target.matches('input, textarea') && !box.contains(e.target) && !E.atDesk()) P.close(); } // the keyboard needs the room
    addEventListener('keydown', keys, true); player.addEventListener('focusin', typing); addEventListener('resize', size);
    var ro = window.ResizeObserver ? new ResizeObserver(size) : null; if (ro) ro.observe(cv); else size();
    box._off = function () { removeEventListener('keydown', keys, true); player.removeEventListener('focusin', typing); removeEventListener('resize', size); if (ro) ro.disconnect(); };
    var low = mine.ink.reduce(function (m, s) { return Math.max(m, s.p[1]); }, 0); size(); if (low > H) slide(low - H / 2);
  };
  var back = E.back;
  E.back = function () { if (box && !document.querySelector('.sheet.on')) { P.close(); return true; } return back.apply(this, arguments); };
})();
