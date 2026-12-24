/* The two flashcard games. Both show a description (or the picture, when the deck shows that first) and ask for the word; the session, grading and schedule are the normal ones. */
(function () {
  'use strict';
  var E = window.Engram, G = E.Games = {}, BONE = '#EFE6D2';
  function esc(s) { return window.EngramMD.esc(s); }
  function line(d, w) { return '<path d="' + d + '" fill="none" stroke="' + BONE + '" stroke-width="' + (w || 5) + '" stroke-linecap="round" stroke-linejoin="round"/>'; }
  function row(n, f) { var o = ''; for (var i = 0; i < n; i++) o += f(i); return o; }
  var FOSSILS = [
    { name: 'A theropod, the same group as T. rex', art: function () {
      return line('M14 112C60 126 96 104 130 92C170 78 200 84 226 72C244 62 250 52 260 46', 6) + row(6, function (k) { return line('M' + (140 + k * 14) + ' ' + (90 - k * 2.4) + 'c-6 16-4 28 6 38', 3.5); }) + row(5, function (k) { return line('M' + (34 + k * 18) + ' ' + (116 - k * 2) + 'l-4-9', 3); }) +
        '<path d="M254 40c10-14 32-18 56-8 10 4 12 12 6 14l-34 4 28 6c4 4-2 9-10 9-24 0-42-6-46-25z" fill="' + BONE + '"/><circle cx="276" cy="38" r="5" fill="#3a2f2a"/><path d="M286 50l4 6 5-6 5 6 5-6" fill="none" stroke="#3a2f2a" stroke-width="2"/>' +
        line('M136 92l-12 30 22 22-8 26h18', 6) + line('M146 90l14 32-12 24 14 24h16', 5) + line('M220 82l10 16-10 8M220 106l-6 5M220 106l1 8', 4);
    } },
    { name: 'A sauropod, one of the long-necked giants', art: function () {
      return line('M12 146C44 140 70 118 104 108C140 98 172 100 198 106C232 104 252 74 270 44', 6) + row(6, function (k) { return line('M' + (118 + k * 14) + ' ' + (105 - (k < 3 ? k : 5 - k)) + 'c-5 14-3 26 5 34', 3.5); }) + row(5, function (k) { return line('M' + (34 + k * 15) + ' ' + (138 - k * 7) + 'l-4-8', 3); }) + row(5, function (k) { return line('M' + (222 + k * 11) + ' ' + (100 - k * 12) + 'l-7-5', 3); }) +
        '<path d="M262 40c4-14 20-18 34-10 9 5 12 13 5 15l-20 4c-10 2-20 0-19-9z" fill="' + BONE + '"/><circle cx="277" cy="35" r="3.5" fill="#3a2f2a"/>' +
        line('M108 108l-6 32 6 32h14', 6) + line('M122 106l6 34-4 32h14', 5) + line('M190 106l-6 34 4 32h14', 6) + line('M202 106l8 32-2 34h14', 5);
    } }
  ];
  var SOIL = ['#8a6a4b', '#7a5c41', '#93724f', '#735640', '#866648', '#7c5f45'];
  function state(s) { return s.game || (s.game = { total: s.queue.length, got: {}, fossil: Math.floor(Math.random() * FOSSILS.length) }); }
  function dug(g) { return Object.keys(g.got).length; }
  function digArt(g, open) {
    var cols = 4, rows = 3, w = 340 / cols, hh = 200 / rows, all = cols * rows, gone = open == null ? Math.floor(dug(g) / g.total * all) : open;
    return '<svg class="digart" viewBox="0 0 340 200" role="img" aria-label="' + (gone >= all ? FOSSILS[g.fossil].name : 'A fossil, partly dug out') + '">' + FOSSILS[g.fossil].art() + row(all, function (k) {
      var x = (k % cols) * w, y = Math.floor(k / cols) * hh;
      return '<g class="slab' + (k < gone ? ' off' : '') + '"><rect x="' + x + '" y="' + y + '" width="' + (w + 1) + '" height="' + (hh + 1) + '" fill="' + SOIL[(k * 5 + Math.floor(k / cols)) % 6] + '"/><path d="M' + (x + 12) + ' ' + (y + 24) + 'l16-6 14 9M' + (x + 40) + ' ' + (y + 48) + 'l14-5 12 7" stroke="rgba(0,0,0,.22)" stroke-width="3" fill="none" stroke-linecap="round"/></g>';
    }) + '</svg>';
  }
  G.scene = function (mode, s, text, pic) {
    var g = state(s);
    if (mode === 'dig') return '<div class="digbox">' + digArt(g) + '</div>';
    if (pic) text = '';
    return text || pic ? '<div class="sky"><svg class="ground" viewBox="0 0 340 40" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40V22l40-10 50 14 60-18 70 16 60-12 60 12v16z" fill="#5a4a4a"/></svg><div class="rock' + (pic ? ' withpic' : text.length > 110 ? ' long' : '') + '">' + (pic || esc(text.length > 240 ? text.slice(0, 237) + '…' : text)) + '</div></div>' : '';
  };
  /** Falling rocks: the clock stands still while a menu is open or the app is hidden. With reduced motion the rock waits. */
  G.run = function (mode, s, wrap, landed) {
    var sky = wrap.querySelector('.sky'), rock = wrap.querySelector('.rock'); if (mode !== 'rocks' || !rock) return;
    if (E.motionOff()) { rock.style.top = '12%'; return; }
    var g = state(s), ms = 13000 - 5000 * Math.min(1, dug(g) / g.total) + Math.max(0, rock.textContent.length - 60) * 45, run = 0, last = performance.now();
    function frame(t) {
      if (!rock.isConnected || rock.classList.contains('hit') || rock.classList.contains('down')) return;
      if (!document.querySelector('.sheet.on')) run += Math.min(60, t - last); last = t;
      var q = Math.min(1, run / ms); rock.style.transform = 'translateY(' + q * Math.max(0, sky.clientHeight - rock.offsetHeight - 14) + 'px)';
      if (q < 1) requestAnimationFrame(frame); else { rock.classList.add('down'); landed(); }
    }
    requestAnimationFrame(frame);
  };
  G.answered = function (mode, s, key, ok, wrap) {
    var g = state(s); if (ok) g.got[key] = 1;
    if (mode === 'dig') { var n = Math.floor(dug(g) / g.total * 12); wrap.querySelectorAll('.slab').forEach(function (x, i) { x.classList.toggle('off', i < n); }); }
    else { var r = wrap.querySelector('.rock'); if (r) r.classList.add(ok ? 'hit' : 'down'); }
  };
  G.found = function (s, body) {
    var g = state(s), b = body.querySelector('.burst'), all = dug(g) >= g.total; if (!b) return;
    b.outerHTML = '<div class="digbox" style="width:100%;max-width:420px">' + digArt(g) + '</div>';
    body.querySelector('h2').textContent = all ? 'You dug it all out' : 'Good digging';
    body.querySelector('h2 + p').textContent = all ? FOSSILS[g.fossil].name + '.' : 'The rest is still in the rock. Play again to finish it.';
  };
})();
