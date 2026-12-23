/* Engram interactive graph step: plots, sliders, draggable points, shading, Riemann sums, readouts, goals. */
(function (root) {
  'use strict';
  var X = root.EngramExpr, MD = root.EngramMD;
  var COLORS = { teal: '#9FFFE6', aqua: '#BAF8F0', peri: '#C3D4FF', periwinkle: '#C3D4FF', violet: '#E4C0F4', lavender: '#B4C0FF', lav: '#B4C0FF',
    rose: '#FFB0C8', sky: '#C3D4FF', ice: '#D6F6F2', link: '#BAF8F0', mist: '#AEB6CC', text: '#F4F6FA', muted: '#AEB6CC' };
  function col(c, fallback) { if (!c) return fallback; if (COLORS[c]) return COLORS[c]; return /^#[0-9a-f]{3,8}$/i.test(c) ? c : fallback; }
  function rgba(hex, a) {
    var h = hex.replace('#', ''); if (h.length === 3) h = h.split('').map(function (c) { return c + c; }).join('');
    return 'rgba(' + parseInt(h.slice(0, 2), 16) + ',' + parseInt(h.slice(2, 4), 16) + ',' + parseInt(h.slice(4, 6), 16) + ',' + a + ')';
  }
  function niceStep(range, target) {
    var raw = range / target, p = Math.pow(10, Math.floor(Math.log10(raw))), n = raw / p;
    return (n < 1.5 ? 1 : n < 3 ? 2 : n < 7 ? 5 : 10) * p;
  }
  function fmt(v, digits) {
    if (!isFinite(v)) return v > 0 ? '∞' : v < 0 ? '−∞' : '—';
    var d = digits == null ? 2 : digits, s = (Math.abs(v) < 1e-9 ? 0 : v).toFixed(d);
    if (d > 0) s = s.replace(/\.?0+$/, '');
    if (+s === 0) s = '0'; // not "−0"
    return s.replace('-', '−');
  }

  function mount(host, step, opts) {
    opts = opts || {};
    var defs = {}, params = {}, sc, compiled = {};
    (step.plots || []).forEach(function (p) { if (p.name) defs[p.name] = p.expr; });
    sc = new X.Scope(defs);
    (step.params || []).forEach(function (p) { params[p.name] = p.value != null ? p.value : p.min; });
    function C(src) { src = String(src); if (!compiled[src]) compiled[src] = sc.compile(src); return compiled[src]; }
    function ev(src, extra) {
      try { var v = Object.assign({}, params, extra || {}); var r = C(src)(v); return typeof r === 'number' ? r : NaN; } catch (e) { return NaN; }
    }
    var xr = step.x || [-5, 5], yr = step.y || [-5, 5];
    var wrap = document.createElement('div');
    var html = '';
    if (step.md) html += '<div class="md">' + MD.render(step.md, opts.base) + '</div>';
    html += '<div class="graph glass"><canvas></canvas></div>';
    if (step.readouts && step.readouts.length) html += '<div class="readouts">' + step.readouts.map(function (r, i) { return '<div class="readout">' + MD.inline(r.label || r.expr, opts.base) + '<b data-ro="' + i + '"></b></div>'; }).join('') + '</div>';
    if (step.params && step.params.length) html += '<div class="params">' + step.params.map(function (p, i) {
      return '<div class="param"><label>' + MD.inline(p.label || p.name, opts.base) + '</label>' +
        '<button class="nudge" data-nd="' + i + '|-1" aria-label="Decrease">−</button>' +
        '<input type="range" data-p="' + i + '" min="' + p.min + '" max="' + p.max + '" step="any" value="' + params[p.name] + '">' +
        '<button class="nudge" data-nd="' + i + '|1" aria-label="Increase">+</button>' +
        '<button class="pout" data-po="' + i + '" aria-label="Type a value"></button></div>';
    }).join('') + '</div>';
    if (step.goal) html += '<div class="goal"><span class="gi"></span><span>' + MD.inline(step.goal.text || 'Reach the goal', opts.base) + '</span></div>';
    wrap.innerHTML = html;
    host.appendChild(wrap);
    var cv = wrap.querySelector('canvas'), ctx = cv.getContext('2d'), box = wrap.querySelector('.graph');
    var W = 0, H = 0, dpr = Math.max(1, Math.min(3, root.devicePixelRatio || 1));
    function size() {
      W = box.clientWidth || 340; H = Math.round(step.height || Math.min(W * 0.78, 420));
      cv.width = W * dpr; cv.height = H * dpr; cv.style.height = H + 'px';
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    function px(x) { return (x - xr[0]) / (xr[1] - xr[0]) * W; }
    function py(y) { return H - (y - yr[0]) / (yr[1] - yr[0]) * H; }
    function ux(p) { return xr[0] + p / W * (xr[1] - xr[0]); }

    function draw() {
      ctx.clearRect(0, 0, W, H);
      // grid
      var sx = step.gridX || niceStep(xr[1] - xr[0], 8), sy = step.gridY || niceStep(yr[1] - yr[0], 6);
      ctx.lineWidth = 1; ctx.font = '11px Jost, system-ui, sans-serif'; ctx.fillStyle = 'rgba(174,182,204,.8)';
      ctx.strokeStyle = 'rgba(255,255,255,.07)';
      ctx.beginPath();
      for (var gx = Math.ceil(xr[0] / sx) * sx; gx <= xr[1] + 1e-9; gx += sx) { ctx.moveTo(px(gx), 0); ctx.lineTo(px(gx), H); }
      for (var gy = Math.ceil(yr[0] / sy) * sy; gy <= yr[1] + 1e-9; gy += sy) { ctx.moveTo(0, py(gy)); ctx.lineTo(W, py(gy)); }
      ctx.stroke();
      // axes
      ctx.strokeStyle = 'rgba(255,255,255,.38)'; ctx.lineWidth = 1.4; ctx.beginPath();
      var ax = Math.min(Math.max(py(0), 0), H), ay = Math.min(Math.max(px(0), 0), W);
      ctx.moveTo(0, ax); ctx.lineTo(W, ax); ctx.moveTo(ay, 0); ctx.lineTo(ay, H); ctx.stroke();
      ctx.textAlign = 'center'; ctx.textBaseline = 'top';
      for (gx = Math.ceil(xr[0] / sx) * sx; gx <= xr[1] + 1e-9; gx += sx) if (Math.abs(gx) > 1e-9 && px(gx) > 10 && px(gx) < W - 10) ctx.fillText(fmt(gx, 2), px(gx), Math.min(ax + 4, H - 14));
      ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
      for (gy = Math.ceil(yr[0] / sy) * sy; gy <= yr[1] + 1e-9; gy += sy) if (Math.abs(gy) > 1e-9 && py(gy) > 8 && py(gy) < H - 8) ctx.fillText(fmt(gy, 2), Math.max(ay - 5, 24), py(gy));
      if (step.xLabel) { ctx.textAlign = 'right'; ctx.textBaseline = 'bottom'; ctx.fillText(step.xLabel, W - 6, ax - 4); }
      if (step.yLabel) { ctx.textAlign = 'left'; ctx.textBaseline = 'top'; ctx.fillText(step.yLabel, ay + 6, 6); }

      // shading under curves
      (step.shade || []).forEach(function (s) {
        var a = ev(s.from), b = ev(s.to), c = col(s.color, '#9FFFE6');
        if (!isFinite(a) || !isFinite(b)) return;
        var lo = Math.min(a, b), hi = Math.max(a, b), n = 160;
        ctx.beginPath(); ctx.moveTo(px(lo), py(0));
        for (var i = 0; i <= n; i++) { var x = lo + (hi - lo) * i / n, y = ev(s.fn + '(x)', { x: x }); if (isFinite(y)) ctx.lineTo(px(x), py(y)); }
        ctx.lineTo(px(hi), py(0)); ctx.closePath();
        var g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, rgba(c, .42)); g.addColorStop(1, rgba(c, .12));
        ctx.fillStyle = g; ctx.fill();
      });
      // Riemann rectangles
      (step.riemann || []).forEach(function (r) {
        var a = ev(r.from), b = ev(r.to), n = Math.max(1, Math.min(400, Math.round(ev(r.n)))), c = col(r.color, '#E4C0F4');
        if (!isFinite(a) || !isFinite(b) || !isFinite(n)) return;
        var w = (b - a) / n;
        for (var i = 0; i < n; i++) {
          var x0 = a + i * w, xs = r.rule === 'right' ? x0 + w : r.rule === 'mid' ? x0 + w / 2 : x0;
          var y = ev(r.fn + '(x)', { x: xs }); if (!isFinite(y)) continue;
          ctx.fillStyle = rgba(c, .28); ctx.strokeStyle = rgba(c, .85); ctx.lineWidth = 1;
          var top = Math.min(py(y), py(0)), hgt = Math.abs(py(y) - py(0));
          ctx.fillRect(px(x0), top, px(x0 + w) - px(x0), hgt); ctx.strokeRect(px(x0), top, px(x0 + w) - px(x0), hgt);
        }
      });
      // plots
      var lines = [], labels = [], dots = [];
      (step.plots || []).forEach(function (p, pi) {
        if (p.hidden) return;
        var c = col(p.color, ['#BAF8F0', '#FFB0C8', '#E4C0F4', '#9FFFE6'][pi % 4]);
        ctx.strokeStyle = c; ctx.lineWidth = p.width || 3; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
        ctx.setLineDash(p.dashed ? [8, 7] : []);
        ctx.shadowColor = rgba(c, .55); ctx.shadowBlur = p.dashed ? 0 : 10;
        ctx.beginPath();
        var n = Math.max(200, W), pen = false, prevY = null, line = [];
        for (var i = 0; i <= n; i++) {
          var x = xr[0] + (xr[1] - xr[0]) * i / n, y = ev(p.expr, { x: x });
          if (p.domain) { var d0 = ev(p.domain[0]), d1 = ev(p.domain[1]); if (x < d0 || x > d1) { pen = false; continue; } }
          if (!isFinite(y) || (prevY != null && Math.abs(py(y) - py(prevY)) > H * 1.5)) { pen = false; prevY = isFinite(y) ? y : null; continue; }
          var Y = Math.max(-H, Math.min(2 * H, py(y)));
          if (pen) ctx.lineTo(px(x), Y); else ctx.moveTo(px(x), Y);
          line.push([px(x), Y, pen]); pen = true; prevY = y;
        }
        lines.push(line);
        ctx.stroke(); ctx.setLineDash([]); ctx.shadowBlur = 0;
        if (p.label) {
          var spots = [], at = p.labelAt != null ? [p.labelAt] : [.78, .9, .66, .54, .42, .3, .18, .06].map(function (f) { return xr[0] + (xr[1] - xr[0]) * f; });
          at.forEach(function (lx) { var ly = ev(p.expr, { x: lx }); if (isFinite(ly)) [[10, -14], [-10, -14, 1], [10, 16], [-10, 16, 1]].forEach(function (o) { spots.push([px(lx) + o[0], py(ly) + o[1], o[2]]); }); });
          labels.push({ id: 'f' + pi, text: p.label, color: c, spots: spots });
        }
      });
      // points
      (step.points || []).forEach(function (pt, qi) {
        var x = ev(pt.x), y = ev(pt.y), c = col(pt.color, '#F4F6FA');
        if (!isFinite(x) || !isFinite(y)) return;
        if (pt.guides) { ctx.setLineDash([4, 5]); ctx.strokeStyle = rgba(c, .5); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(px(x), py(y)); ctx.lineTo(px(x), py(0)); ctx.moveTo(px(x), py(y)); ctx.lineTo(px(0), py(y)); ctx.stroke(); ctx.setLineDash([]); }
        ctx.beginPath(); ctx.arc(px(x), py(y), pt.drag ? 11 : 6, 0, Math.PI * 2);
        if (pt.hollow) { ctx.fillStyle = '#0A0E18'; ctx.fill(); ctx.strokeStyle = c; ctx.lineWidth = 2.5; ctx.stroke(); }
        else { ctx.fillStyle = pt.drag ? rgba(c, .25) : c; ctx.fill(); }
        if (pt.drag) { ctx.beginPath(); ctx.arc(px(x), py(y), 6.5, 0, Math.PI * 2); ctx.fillStyle = c; ctx.fill(); ctx.strokeStyle = 'rgba(6,10,20,.9)'; ctx.lineWidth = 2; ctx.stroke(); }
        var X = px(x), Y = py(y); dots.push([X, Y, pt.drag ? 11 : 7]);
        if (pt.label) labels.push({ id: 'p' + qi, text: pt.label, color: c, spots: [[16, -16], [-16, -16, 1], [16, 18], [-16, 18, 1], [20, 0], [-20, 0, 1], [18, -34], [-18, -34, 1], [18, 36], [-18, 36, 1]].map(function (o) { return [X + o[0], Y + o[1], o[2]]; }) });
      });
      drawLabels(labels, lines, dots, W, H);
    }

    /** Names go on last, each in the first spot clear of every line, point and other name. A name stays in its spot while that spot is clear, so it doesn't jump about during a drag. */
    var spotOf = {};
    function drawLabels(labels, lines, dots, W, H) {
      ctx.font = '600 14px Jost, system-ui, sans-serif'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
      var taken = [];
      labels.forEach(function (l) {
        var w = ctx.measureText(l.text).width, best = null, bestCost = Infinity;
        function box(s) { var x = s[2] ? s[0] - w : s[0]; x = Math.max(6, Math.min(W - w - 6, x)); var y = Math.max(12, Math.min(H - 12, s[1])); return [x, y - 9, x + w, y + 9]; }
        function cost(b) {
          var n = 0;
          lines.forEach(function (ln) {
            for (var i = 1; i < ln.length; i++) {
              var a = ln[i - 1], c = ln[i]; if (!c[2] || c[0] < b[0] - 3 || a[0] > b[2] + 3) continue;
              if (Math.max(a[1], c[1]) >= b[1] - 2 && Math.min(a[1], c[1]) <= b[3] + 2) n++;
            }
          });
          dots.forEach(function (d) { if (d[0] + d[2] > b[0] && d[0] - d[2] < b[2] && d[1] + d[2] > b[1] && d[1] - d[2] < b[3]) n += 40; });
          taken.forEach(function (t) { if (t[2] > b[0] - 4 && t[0] < b[2] + 4 && t[3] > b[1] && t[1] < b[3]) n += 200; });
          return n;
        }
        var order = l.spots.map(function (_, i) { return i; }), last = spotOf[l.id];
        if (last != null && last < order.length) order.unshift(last);
        for (var i = 0; i < order.length && bestCost > 0; i++) { var b = box(l.spots[order[i]]), n = cost(b); if (n < bestCost) { bestCost = n; best = b; spotOf[l.id] = order[i]; } }
        if (!best) return;
        taken.push(best); ctx.textAlign = 'left';
        ctx.strokeStyle = 'rgba(14,20,36,.85)'; ctx.lineWidth = 4; ctx.strokeText(l.text, best[0], (best[1] + best[3]) / 2);
        ctx.fillStyle = l.color; ctx.fillText(l.text, best[0], (best[1] + best[3]) / 2);
      });
    }

    var goalMet = false;
    function update() {
      (step.params || []).forEach(function (p, i) { var o = wrap.querySelector('[data-po="' + i + '"]'); if (o) o.textContent = fmt(params[p.name], p.digits != null ? p.digits : 2); });
      (step.readouts || []).forEach(function (r, i) { var o = wrap.querySelector('[data-ro="' + i + '"]'); if (o) o.textContent = fmt(ev(r.expr), r.digits) + (r.unit ? ' ' + r.unit : ''); });
      if (step.goal) {
        var v = ev(step.goal.expr), g = step.goal, met;
        if (g.equals != null) met = Math.abs(v - g.equals) <= (g.tolerance != null ? g.tolerance : 0.05);
        else met = (g.below == null || v < g.below) && (g.above == null || v > g.above);
        met = !!met && isFinite(v);
        var el = wrap.querySelector('.goal');
        var changed = met !== goalMet;
        goalMet = met; el.classList.toggle('met', met);
        if (changed && opts.onGoal) opts.onGoal(met);
        if (changed && met) { hap('success'); el.classList.remove('pop'); void el.offsetWidth; el.classList.add('pop'); }
        el.querySelector('.gi').innerHTML = met ? root.ICON.checkCircle : root.ICON.target;
      }
      draw();
    }
    /* ---- precise control: magnetic snapping, ± nudges, type-a-value, relative point dragging ---- */
    function hap(k) { if (root.Engram && root.Engram.haptic) root.Engram.haptic(k); }
    function fine(p) { return p.step || niceStep(p.max - p.min, 100); }        // one nudge
    function snapTo(p, v) {
      var range = p.max - p.min, r = range * 0.015;
      v = Math.max(p.min, Math.min(p.max, v));
      if (p.step) return { v: +Math.min(p.max, Math.round((v - p.min) / p.step) * p.step + p.min).toFixed(6), snapped: false };
      // 1) the goal: if it can be met within a hair of here, land exactly where it is best met
      if (step.goal && !goalAt(p, v)) {
        var best = null;
        for (var k = -12; k <= 12; k++) { var t = v + r * k / 12; if (t < p.min || t > p.max) continue; if (goalAt(p, t) && (best == null || Math.abs(t - v) < Math.abs(best - v))) best = t; }
        if (best != null) return { v: +centre(p, best).toFixed(6), snapped: true };
      }
      // 2) round numbers: whole and half units (or the grid of this range)
      var unit = p.snap || niceStep(range, 10), near = Math.round(v / unit) * unit;
      if (Math.abs(near - v) <= r) return { v: +near.toFixed(6), snapped: true };
      return { v: +(Math.round(v / fine(p) / 0.1) * fine(p) * 0.1).toFixed(6), snapped: false };
    }
    function goalAt(p, t) {
      var g = step.goal, v = ev(g.expr, (function () { var o = {}; o[p.name] = t; return o; })());
      if (!isFinite(v)) return false;
      return g.equals != null ? Math.abs(v - g.equals) <= (g.tolerance != null ? g.tolerance : 0.05) : (g.below == null || v < g.below) && (g.above == null || v > g.above);
    }
    // for "equals" goals, slide along the met region to the value that hits it most exactly
    function centre(p, t) {
      var g = step.goal; if (g.equals == null) return t;
      var o = {}, best = t, bd = Infinity, r = (p.max - p.min) * 0.02;
      for (var k = -40; k <= 40; k++) { var u = t + r * k / 40; if (u < p.min || u > p.max) continue; o[p.name] = u; var d = Math.abs(ev(g.expr, o) - g.equals); if (d < bd) { bd = d; best = u; } }
      var f = fine(p) / 10; return Math.round(best / f) * f;
    }
    var lastSnap = {};
    function setParam(i, raw, exact) {
      var p = step.params[i], r = exact ? { v: +Math.max(p.min, Math.min(p.max, raw)).toFixed(6), snapped: false } : snapTo(p, raw);
      if (r.snapped && lastSnap[i] !== r.v) hap('tick');
      lastSnap[i] = r.snapped ? r.v : null;
      params[p.name] = r.v;
      var sl = wrap.querySelector('[data-p="' + i + '"]'); if (sl && +sl.value !== r.v) sl.value = r.v;
      if (sl && root.Engram && root.Engram.ui && root.Engram.ui.fillRange) root.Engram.ui.fillRange(sl);
      update(); if (opts.onInteract) opts.onInteract();
    }
    wrap.addEventListener('input', function (e) {
      var i = e.target.dataset.p; if (i == null) return;
      setParam(+i, parseFloat(e.target.value));
    });
    // − / + : one fine step per tap; hold to keep going
    var rep = null;
    function nudge(i, dir) { var p = step.params[i], f = fine(p), o = p.step ? p.min : 0; setParam(i, Math.round((params[p.name] + dir * f - o) / f) * f + o, true); }
    function stopRep() { clearTimeout(rep); clearInterval(rep); rep = null; }
    wrap.addEventListener('pointerdown', function (e) {
      var b = e.target.closest('[data-nd]'); if (!b) return;
      e.preventDefault();
      var a = b.dataset.nd.split('|'), go = function () { nudge(+a[0], +a[1]); };
      go(); hap('tick'); stopRep();
      rep = setTimeout(function () { rep = setInterval(go, 70); }, 380);
      b.addEventListener('pointerleave', stopRep, { once: true }); // a mouse can slide off and let go anywhere
      root.addEventListener('pointerup', stopRep, { once: true }); root.addEventListener('pointercancel', stopRep, { once: true });
    });
    wrap.addEventListener('click', function (e) { var b = e.target.closest('[data-nd]'); if (!b || e.detail) return; var a = b.dataset.nd.split('|'); nudge(+a[0], +a[1]); hap('tick'); }); // from the keyboard
    // tap the number to type an exact value
    wrap.addEventListener('click', function (e) {
      var b = e.target.closest('.pout'); if (!b || b.querySelector('input')) return;
      var i = +b.dataset.po, p = step.params[i];
      b.innerHTML = '<input type="text" inputmode="decimal" value="' + params[p.name] + '">';
      var inp = b.querySelector('input'); inp.focus(); inp.select();
      var done = false;
      function commit() {
        if (done) return; done = true;
        var v = parseFloat(String(inp.value).replace('−', '-').replace(',', '.'));
        b.innerHTML = '';
        if (isFinite(v)) setParam(i, v, true); else update();
      }
      inp.addEventListener('keydown', function (k) { if (k.key === 'Enter') { k.preventDefault(); commit(); } });
      inp.addEventListener('blur', commit);
    });
    // dragging points that control a param: moves with the finger from where it was (no jump), so the dot stays visible
    var dragging = null;
    function hit(e) {
      var r = cv.getBoundingClientRect(), mx = e.clientX - r.left, my = e.clientY - r.top, best = null, bd = 40;
      (step.points || []).forEach(function (pt) {
        if (!pt.drag) return;
        var d = Math.hypot(px(ev(pt.x)) - mx, py(ev(pt.y)) - my); if (d < bd) { bd = d; best = pt; }
      });
      return best;
    }
    function setFromPointer(e) {
      var i = (step.params || []).map(function (q) { return q.name; }).indexOf(dragging.pt.drag);
      if (i < 0) return;
      var r = cv.getBoundingClientRect(), dx = ux(e.clientX - r.left) - ux(dragging.x0 - r.left);
      setParam(i, dragging.v0 + dx);
    }
    cv.addEventListener('pointerdown', function (e) {
      var h = hit(e); if (!h) return;
      dragging = { pt: h, x0: e.clientX, v0: params[h.drag] }; cv.setPointerCapture(e.pointerId); e.preventDefault();
    });
    cv.addEventListener('pointermove', function (e) { if (dragging) setFromPointer(e); });
    cv.addEventListener('pointerup', function () { dragging = null; });
    cv.addEventListener('pointercancel', function () { dragging = null; });
    var ro = root.ResizeObserver ? new ResizeObserver(function () { size(); draw(); }) : null;
    if (ro) ro.observe(box);
    size(); update();
    return { goalMet: function () { return goalMet; }, destroy: function () { stopRep(); if (ro) ro.disconnect(); } };
  }
  root.EngramGraph = { mount: mount, fmt: fmt };
})(typeof window !== 'undefined' ? window : globalThis);
