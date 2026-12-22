/* Keyboard and slow-graphics support, for Engram on a laptop (the same app, running in Waydroid).
   Space or Enter: flip the card, or press the main button. 1-9: choose an answer. Left and right: Not yet, Got it. Escape: back. */
(function () {
  'use strict';
  var E = window.Engram;
  function vis(n) { return n && !n.disabled && n.offsetParent !== null ? n : null; }
  document.addEventListener('keydown', function (e) {
    if (e.defaultPrevented || e.altKey || e.metaKey || e.isComposing || document.querySelector('.sheet.on')) return; // sheets have their own keys
    var a = document.activeElement, typing = a && a.matches('input:not([type=range]), textarea, select, [contenteditable]'), p = E.Player && E.Player.isOpen() ? document.getElementById('player') : null, hit = null;
    if (e.key === 'Escape') { e.preventDefault(); if (typing) a.blur(); E.back(); return; }
    if (e.key === 'Enter' && e.ctrlKey) hit = document.querySelector('#view [data-next]');
    else if (e.ctrlKey || typing || !p) return;
    else {
      var go = e.key === 'Enter' || e.key === ' ', card = p.querySelector('.flash'), grades = card && card.classList.contains('flipped') ? p.querySelector('.grades') : null;
      if (go && a && p.contains(a) && a.matches('button, summary, a') && a.matches(':focus-visible') && !(card && card.contains(a))) return; // reached with Tab: it gets the key itself
      if (grades) {
        var gs = grades.querySelectorAll('[data-g]');
        hit = e.key === 'ArrowLeft' ? gs[0] : e.key === 'ArrowRight' || go ? grades.querySelector('[data-g="3"]') : /^[1-9]$/.test(e.key) ? gs[+e.key - 1] : null;
      } else if (card && (go || e.key === 'ArrowUp' || e.key === 'ArrowDown')) hit = card;
      else if (/^[1-9]$/.test(e.key)) hit = vis(p.querySelectorAll('.pbody .opt')[+e.key - 1]);
      else if (go) hit = vis(p.querySelector('.fb.on .btn.primary')) || vis(p.querySelector('.pfoot .btn'));
    }
    if (hit) { e.preventDefault(); if (!e.repeat) hit.click(); }
  });
  /** Without a graphics chip the glass blur is drawn by the processor, so it is left out. */
  E.lite = function () {
    try {
      var gl = document.createElement('canvas').getContext('webgl'), x = gl && gl.getExtension('WEBGL_debug_renderer_info');
      var name = gl ? String(gl.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : gl.RENDERER)) : 'none', lose = gl && gl.getExtension('WEBGL_lose_context');
      if (lose) lose.loseContext();
      return /swiftshader|llvmpipe|softpipe|software|^none$/i.test(name);
    } catch (e) { return false; }
  };
  setTimeout(function () { document.documentElement.classList.toggle('lite', E.lite()); }, 300);
})();
