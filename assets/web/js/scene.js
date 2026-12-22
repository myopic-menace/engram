/* Pictures that explain themselves one step at a time ("scene" steps), and the same pictures under a question.
   Everything is drawn from a small set of soft, rounded shapes, so a course only says what is where and what changes. */
(function () {
  'use strict';
  var E = window.Engram, MD = window.EngramMD, esc = MD.esc, uid = 0;
  var INK = { mint: ['#9FE9DC', '#4FA79C'], lav: ['#D3C4F5', '#8C78C9'], white: ['#F4F6FA', '#AEB6CC'], sky: ['#A9D8F5', '#4C86B8'], deep: ['#5E94C4', '#1F3F6E'], sand: ['#F0D9B0', '#B98F5A'],
    amber: ['#FFD98F', '#D99A3E'], coral: ['#F7B9A5', '#C4705C'], leaf: ['#BCE3A2', '#5F9A58'], slate: ['#7C8BB0', '#3C4A70'], pink: ['#F6AFC4', '#B45C7C'] };
  var NUM = ['x', 'y', 's', 'o', 'r', 'wr', 'n', 'rot'], BASE = { x: 0, y: 0, s: 1, o: 1, r: 10, wr: 0, n: 0, rot: 0 };
  function f1(v) { return Math.round(v * 10) / 10; }

  /* Fixed, evenly scattered spots, so a picture never jitters when the number of dots changes. */
  function spots(it) {
    var b = it.box || [0, 0, 340, 260], av = it.avoid, out = [], seed = it.seed || 7, max = Math.max.apply(null, [it.max || 0, it.n || 0, 40]);
    function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
    for (var i = 0; i < max; i++) {
      var best = null, bd = -1;
      for (var k = 0; k < 24; k++) {
        var p = [b[0] + rnd() * b[2], b[1] + rnd() * b[3]], d = 1e9;
        if (av && Math.hypot(p[0] - av[0], p[1] - av[1]) < av[2]) continue;
        out.forEach(function (q) { d = Math.min(d, Math.hypot(p[0] - q[0], p[1] - q[1])); });
        if (d > bd) { bd = d; best = p; }
      }
      if (best) out.push(best);
    }
    return out;
  }
  /* A cell's skin: a circle that wrinkles as it loses water. */
  function skin(r, wr) {
    var d = '';
    for (var i = 0; i < 72; i++) { var a = i / 72 * Math.PI * 2, q = r * (1 + wr * (.1 * Math.sin(a * 7) + .05 * Math.sin(a * 11 + 1))); d += (i ? 'L' : 'M') + f1(Math.cos(a) * q * 1.06) + ' ' + f1(Math.sin(a) * q); }
    return d + 'Z';
  }
  function drop(r) { return 'M0 ' + f1(-r * 1.5) + 'C' + f1(r * .5) + ' ' + f1(-r * .7) + ' ' + r + ' ' + f1(-r * .2) + ' ' + r + ' ' + f1(r * .3) + 'A' + r + ' ' + r + ' 0 0 1 ' + (-r) + ' ' + f1(r * .3) + 'C' + (-r) + ' ' + f1(-r * .2) + ' ' + f1(-r * .5) + ' ' + f1(-r * .7) + ' 0 ' + f1(-r * 1.5) + 'Z'; }
  function draw(it, st, fill, t) {
    var c = fill(it.color || 'white');
    switch (it.shape) {
      case 'ball': return '<circle r="' + f1(st.r) + '" fill="' + c + '"/>';
      case 'drop': return '<path d="' + drop(f1(st.r)) + '" fill="' + fill(it.color || 'mint') + '"/>';
      case 'cell': return '<path d="' + skin(st.r, st.wr) + '" fill="' + fill(it.color || 'lav') + '" fill-opacity=".9" stroke="' + INK[it.color || 'lav'][0] + '" stroke-width="3.5" stroke-linejoin="round"/>' + (it.nucleus === false ? '' : '<circle cx="' + f1(-st.r * .22) + '" cy="' + f1(st.r * .2) + '" r="' + f1(st.r * .27) + '" fill="' + fill('slate') + '" opacity=".75"/>');
      case 'path': return '<path d="' + esc(it.d) + '" fill="' + (it.line ? 'none' : c) + '"' + (it.line ? ' stroke="' + INK[it.color || 'white'][0] + '" stroke-width="' + it.line + '" stroke-linecap="round" stroke-linejoin="round"' : '') + '/>';
      case 'dots': return it._spots.slice(0, Math.round(st.n)).map(function (p) { return '<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="' + f1(st.r) + '" fill="' + c + '"/>'; }).join('');
      case 'text': return '<text text-anchor="' + (it.anchor || 'middle') + '" style="font-size:' + (it.size || 16) + 'px;fill:' + (it.color ? INK[it.color][0] : '#F4F6FA') + '">' + esc(st.text != null ? st.text : it.text || '') + '</text>';
      case 'arrow': {
        var a = Math.atan2(it.to[1], it.to[0]), h = function (o) { return f1(it.to[0] - 11 * Math.cos(a + o)) + ' ' + f1(it.to[1] - 11 * Math.sin(a + o)); };
        return '<path d="M0 0L' + it.to + 'M' + h(.6) + 'L' + it.to + 'L' + h(-.6) + '" fill="none" stroke="' + INK[it.color || 'mint'][0] + '" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>';
      }
      case 'flow': { // drops travelling along a line, over a faint track that ends in an arrow, so the direction shows even when nothing moves
        var m = it.count || 3, out = draw({ shape: 'arrow', to: it.to, color: it.color }, st, fill).replace('stroke-width="4"', 'stroke-width="3" opacity=".5"');
        for (var i = 0; i < m; i++) { var u = ((i + .3) / m + (t || 0)) % 1, e = Math.min(1, u * 5, (1 - u) * 5); out += '<g transform="translate(' + f1(it.to[0] * u) + ' ' + f1(it.to[1] * u) + ')" opacity="' + f1(e) + '">' + (it.dot ? '<circle r="' + (it.size || 6) + '"' : '<path d="' + drop(it.size || 6) + '"') + ' fill="' + fill(it.color || 'mint') + '"/></g>'; }
        return out;
      }
    }
    return '';
  }

  /** The state of every item after frame k: each frame only says what changes. */
  function stateAt(spec, k, extra) {
    var st = {};
    (spec.items || []).forEach(function (it) { var o = st[it.id] = {}; NUM.forEach(function (p) { o[p] = it[p] != null ? it[p] : BASE[p]; }); });
    var apply = function (set) { Object.keys(set || {}).forEach(function (id) { if (st[id]) Object.assign(st[id], set[id]); }); };
    (spec.frames || []).slice(0, k + 1).forEach(function (f) { apply(f.set); });
    apply(extra);
    return st;
  }
  function mount(host, spec, opt) {
    opt = opt || {};
    var id = 'sc' + (++uid), w = spec.w || 340, h = spec.h || 260, items = spec.items || [], k = opt.frame == null ? 0 : Math.min(opt.frame, (spec.frames || [{}]).length - 1);
    items.forEach(function (it) { if (it.shape === 'dots' && !it._spots) Object.defineProperty(it, '_spots', { value: spots(it), configurable: true }); });
    var used = {}, fill = function (c) { used[c] = 1; return 'url(#' + id + '-' + c + ')'; };
    var defs = Object.keys(INK).map(function (c) { return '<radialGradient id="' + id + '-' + c + '" cx=".36" cy=".28" r=".85"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="' + INK[c][0] + '"/><stop offset="1" stop-color="' + INK[c][1] + '"/></radialGradient>'; }).join('');
    var box = document.createElement('div'); box.className = 'scene';
    box.innerHTML = '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img" aria-label="' + esc(spec.alt || '') + '"><defs>' + defs + '</defs>' + items.map(function () { return '<g></g>'; }).join('') + '</svg><span class="sctag" hidden></span>';
    host.appendChild(box);
    var gs = box.querySelectorAll('svg > g'), tag = box.querySelector('.sctag'), now = stateAt(spec, k, opt.set), raf = 0, tick = 0, flows = items.some(function (it) { return it.shape === 'flow'; }), dead = false, last = {};
    function paint(t, all) {
      items.forEach(function (it, i) {
        var st = now[it.id], g = gs[i], moving = it.shape === 'flow' && st.o > .01;
        var key = JSON.stringify(st); if (!all && !moving && last[it.id] === key) return; last[it.id] = key;
        g.setAttribute('transform', 'translate(' + f1(st.x) + ' ' + f1(st.y) + ')' + (st.rot ? ' rotate(' + f1(st.rot) + ')' : '') + (st.s !== 1 ? ' scale(' + Math.round(st.s * 1000) / 1000 + ')' : ''));
        g.setAttribute('opacity', Math.round(st.o * 100) / 100);
        g.innerHTML = st.o > .01 ? draw(it, st, fill, t) : '';
      });
    }
    function still() { return E.motionOff && E.motionOff(); }
    function loop(ts) { // drops keep moving, at a calm 30 frames a second
      if (dead) return; tick = 0;
      if (!flows || still()) return;
      if (!raf && items.some(function (it) { return it.shape === 'flow' && now[it.id].o > .01; }) && ts - (loop.at || 0) > 32) { loop.at = ts; paint(ts / 2600 % 1); }
      tick = requestAnimationFrame(loop);
    }
    function to(next, done) {
      cancelAnimationFrame(raf); raf = 0;
      if (still()) { now = next; paint(0, true); return; }
      var from = now, t0 = 0;
      now = JSON.parse(JSON.stringify(from));
      (function step(ts) {
        if (dead) return;
        if (!t0) t0 = ts || performance.now();
        var u = Math.min(1, ((ts || t0) - t0) / 850), e = u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
        Object.keys(next).forEach(function (id2) { NUM.forEach(function (p) { now[id2][p] = from[id2][p] + (next[id2][p] - from[id2][p]) * e; }); if (next[id2].text !== undefined) now[id2].text = next[id2].text; else delete now[id2].text; });
        paint((ts || 0) / 2600 % 1);
        if (u < 1) raf = requestAnimationFrame(step); else { raf = 0; now = next; paint((ts || 0) / 2600 % 1, true); }
      })(performance.now());
    }
    paint(0, true); if (flows) tick = requestAnimationFrame(loop);
    return {
      el: box,
      frame: function () { return k; },
      go: function (n) { k = n; to(stateAt(spec, k)); },
      /** Shows a change on top of the current frame, with a small caption: "Your answer", "What really happens". */
      show: function (set, caption, cls) { var both = JSON.parse(JSON.stringify(opt.set || {})); Object.keys(set || {}).forEach(function (id3) { both[id3] = Object.assign(both[id3] || {}, set[id3]); }); to(stateAt(spec, k, both)); tag.hidden = !caption; tag.textContent = caption || ''; tag.className = 'sctag ' + (cls || ''); },
      destroy: function () { dead = true; cancelAnimationFrame(raf); cancelAnimationFrame(tick); }
    };
  }
  function words(f, base) { return '<div class="md">' + MD.render(f.md || '', base) + '</div>' + (f.more ? '<details class="why"><summary>' + esc(f.ask || 'Why?') + '</summary><div class="md">' + MD.render(f.more, base) + '</div></details>' : ''); }
  E.Scene = { mount: mount, stateAt: stateAt, words: words };
})();
