/* Engram page SDK v1 — for custom interactive pages inside a course zip.
 * Include: <script src="/sdk/engram.js"></script>
 *
 *   Engram.onReady(fn)            fn({ saved, graded, review, params }) once the app has connected
 *                                 (params = the step's "params" object from the lesson JSON, if any)
 *   Engram.complete({ correct })  finish the activity (graded pages: correct true/false; optional answer text)
 *   Engram.next()                 ungraded pages: move on (same as tapping Continue)
 *   Engram.save(obj)              keep small JSON state for this page (restored as `saved` next time)
 *   Engram.haptic('tap'|'tick'|'success'|'error')
 *   Engram.renderMath(el)         render $…$ and $$…$$ inside el with KaTeX (loaded on demand)
 *   Engram.color(name)            palette color, e.g. Engram.color('teal')
 *
 * Pages run sandboxed and offline: no network, no cookies, no localStorage. Everything must be in the zip.
 */
(function () {
  'use strict';
  var parentWin = window.parent !== window ? window.parent : null;
  var readyFns = [], info = null, standalone = !parentWin;
  function send(type, extra) {
    if (!parentWin) return;
    var m = { __engram: 1, type: type };
    for (var k in extra || {}) m[k] = extra[k];
    parentWin.postMessage(m, '*');
  }
  window.addEventListener('message', function (e) {
    var d = e.data;
    if (e.source !== parentWin || !d || d.__engram !== 1) return;
    if (d.type === 'init') {
      info = { saved: d.saved, graded: d.graded, review: d.review, params: d.params };
      var r = document.documentElement.style;
      for (var k in d.theme || {}) if (d.theme[k]) r.setProperty(k, d.theme[k]);
      readyFns.splice(0).forEach(function (f) { try { f(info); } catch (x) { console.error(x); } });
      reportHeight();
    }
  });
  var lastH = 0;
  function reportHeight() {
    if (document.body && document.body.classList.contains('e-full')) return;
    var h = Math.ceil(Math.max(document.body.scrollHeight, document.body.offsetHeight)) + 2; // body, not the viewport, so it can shrink too
    if (Math.abs(h - lastH) > 2) { lastH = h; send('height', { px: h }); }
  }
  var katexLoading = null;
  function loadKatex() {
    if (window.katex) return Promise.resolve();
    if (katexLoading) return katexLoading;
    katexLoading = new Promise(function (res) {
      var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '/sdk/katex/katex.min.css'; document.head.appendChild(l);
      var s = document.createElement('script'); s.src = '/sdk/katex/katex.min.js';
      s.onload = function () { var c = document.createElement('script'); c.src = '/sdk/katex/mhchem.min.js'; c.onload = c.onerror = function () { res(); }; document.head.appendChild(c); };
      s.onerror = function () { res(); }; document.head.appendChild(s);
    });
    return katexLoading;
  }
  var COLORS = { teal: '#86DCCB', aqua: '#A8E4F2', peri: '#BFD2FF', violet: '#B3A4E8', lavender: '#C4BBE8', rose: '#EFA8C8', sky: '#9ABFDB', ice: '#D3EFF7', link: '#A8DCF5', mist: '#A3AAB5',
    text: '#F0F4FA', text2: '#CAD4E5', muted: '#97A5BC', ink: '#17263E', base: '#172136', card: '#262E45', raised: '#364564', plum: '#302D4E', hi: '#4B5984' };
  window.Engram = {
    version: 1,
    standalone: standalone,
    onReady: function (fn) { if (info) fn(info); else readyFns.push(fn); if (standalone) setTimeout(function () { if (!info) { info = { saved: null, graded: false, review: false }; readyFns.splice(0).forEach(function (f) { f(info); }); } }, 0); },
    complete: function (r) { r = r || {}; send('complete', { correct: r.correct !== false, answer: r.answer || null }); if (standalone) console.log('[Engram] complete', r); },
    next: function () { send('next'); },
    save: function (obj) { send('save', { data: obj }); },
    haptic: function (kind) { send('haptic', { kind: kind || 'tap' }); },
    color: function (n) { var v = getComputedStyle(document.documentElement).getPropertyValue('--' + n).trim(); return v || COLORS[n] || n; },
    renderMath: function (el) {
      el = el || document.body;
      return loadKatex().then(function () {
        if (!window.katex) return;
        var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), nodes = [], n;
        while ((n = walker.nextNode())) if (/\$/.test(n.nodeValue) && !(n.parentNode.closest && n.parentNode.closest('script,style,code,.katex'))) nodes.push(n);
        nodes.forEach(function (t) {
          var html = t.nodeValue.replace(/&/g, '&amp;').replace(/</g, '&lt;')
            .replace(/\$\$([^$]+)\$\$/g, function (_, x) { return window.katex.renderToString(x, { displayMode: true, throwOnError: false }); })
            .replace(/\$([^$]+)\$/g, function (_, x) { return window.katex.renderToString(x, { throwOnError: false }); });
          var span = document.createElement('span'); span.innerHTML = html; t.parentNode.replaceChild(span, t);
        });
        reportHeight();
      });
    }
  };
  var lastTouch = 0;
  function touched() { var n = Date.now(); if (n - lastTouch > 5000) { lastTouch = n; send('touch'); } }
  function start() {
    send('ready');
    document.addEventListener('pointerdown', touched, true); document.addEventListener('keydown', touched, true); document.addEventListener('input', touched, true);
    if (window.ResizeObserver) new ResizeObserver(reportHeight).observe(document.documentElement);
    setTimeout(reportHeight, 50); setTimeout(reportHeight, 400);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
