/* Finding the words on a picture: which run of ink a finger points at, and which words belong to one label.
   Pure, so node can test it. Sizes are in the picture's own pixels. */
(function (root) {
  'use strict';
  /** The label under a tap, from brightness alone (for words the reader missed, handwriting too): { x, y, w, h } or null.
      gray: one byte per pixel. */
  function labelAt(gray, W, H, tx, ty) {
    var k = Math.max(W, H) / 1200, x0 = Math.max(0, Math.round(tx - 340 * k)), x1 = Math.min(W, Math.round(tx + 340 * k)), y0 = Math.max(0, Math.round(ty - 110 * k)), y1 = Math.min(H, Math.round(ty + 110 * k));
    var w = x1 - x0, h = y1 - y0, x, y, i; if (w < 8 || h < 8) return null;
    // the paper is the commonest brightness close to the finger
    var hist = new Array(32).fill(0), nx = 70 * k, ny = 30 * k;
    for (y = Math.max(y0, Math.round(ty - ny)); y < Math.min(y1, ty + ny); y++) for (x = Math.max(x0, Math.round(tx - nx)); x < Math.min(x1, tx + nx); x++) hist[gray[y * W + x] >> 3]++;
    var paper = hist.indexOf(Math.max.apply(null, hist)) * 8 + 4, diff = [], ink = new Uint8Array(w * h), far = 0;
    for (y = Math.max(y0, Math.round(ty - ny)); y < Math.min(y1, ty + ny); y++) for (x = Math.max(x0, Math.round(tx - nx)); x < Math.min(x1, tx + nx); x++) diff.push(Math.abs(gray[y * W + x] - paper));
    diff.sort(function (a, b) { return a - b; }); far = diff[Math.floor(diff.length * 0.98)] || 0; if (far < 30) return null;
    var cut = Math.max(24, far * 0.42);
    for (y = 0; y < h; y++) for (x = 0; x < w; x++) if (Math.abs(gray[(y + y0) * W + x + x0] - paper) > cut) ink[y * w + x] = 1;
    // letters: joined ink that is neither a line, a frame nor part of the drawing
    var bits = [], stack = [];
    for (i = 0; i < ink.length; i++) if (ink[i] === 1) {
      var b = { l: w, r: 0, t: h, b: 0, n: 0 }; stack.push(i); ink[i] = 2;
      while (stack.length) {
        var p = stack.pop(), px = p % w, py = (p - px) / w; b.n++; if (px < b.l) b.l = px; if (px > b.r) b.r = px; if (py < b.t) b.t = py; if (py > b.b) b.b = py;
        for (var dy = -1; dy < 2; dy++) for (var dx = -1; dx < 2; dx++) { var qx = px + dx, qy = py + dy, q = qy * w + qx; if (qx >= 0 && qy >= 0 && qx < w && qy < h && ink[q] === 1) { ink[q] = 2; stack.push(q); } }
      }
      var bw = b.r - b.l + 1, bh = b.b - b.t + 1, full = b.n / (bw * bh);
      if (b.n < 4 * k || b.l === 0 || b.r === w - 1 || b.t === 0 || b.b === h - 1) continue;
      if (bh > 80 * k || bh > 42 * k && bw < 6 * k || bh < 6 * k && bw > 26 * k || bw > 14 * bh && full > 0.5 || full < 0.13 && bw > 30 * k) continue;
      bits.push(b);
    }
    function away(b) { var ax = Math.max(b.l - (tx - x0), (tx - x0) - b.r, 0), ay = Math.max(b.t - (ty - y0), (ty - y0) - b.b, 0); return Math.sqrt(ax * ax + ay * ay); }
    bits.sort(function (a, b) { return away(a) - away(b); });
    var first = bits.filter(function (b) { return b.b - b.t > 5 * k; })[0]; if (!first || away(first) > 26 * k) return null;
    var box = { l: first.l, r: first.r, t: first.t, b: first.b }, size = first.b - first.t + 1, more = true, letters = 1, used = [first];
    while (more) {
      more = false;
      for (i = 0; i < bits.length; i++) {
        var c = bits[i]; if (used.indexOf(c) >= 0) continue;
        var ch = c.b - c.t + 1, over = Math.min(box.b, c.b) - Math.max(box.t, c.t), side = Math.max(c.l - box.r, box.l - c.r), across = Math.min(box.r, c.r) - Math.max(box.l, c.l), up = Math.max(c.t - box.b, box.t - c.b);
        var line = over > 0.4 * Math.min(ch, size) && side < 0.85 * size && ch < 2.4 * size, below = across > 0.5 * Math.min(c.r - c.l, box.r - box.l) && up < 0.8 * size && ch < 1.9 * size;
        if (!line && !below) continue;
        box.l = Math.min(box.l, c.l); box.r = Math.max(box.r, c.r); box.t = Math.min(box.t, c.t); box.b = Math.max(box.b, c.b); size = Math.max(size, Math.min(ch, 60 * k)); used.push(c); letters++; more = true;
      }
    }
    if (box.r - box.l > 0.95 * w || letters < 2 && box.r - box.l < 0.4 * size) return null;
    var pad = Math.max(2, 0.2 * size);
    return clamp({ x: x0 + box.l - pad, y: y0 + box.t - pad, w: box.r - box.l + 1 + 2 * pad, h: box.b - box.t + 1 + 2 * pad }, W, H);
  }
  function clamp(b, W, H) { var x = Math.max(0, b.x), y = Math.max(0, b.y); return { x: x, y: y, w: Math.min(W, b.x + b.w) - x, h: Math.min(H, b.y + b.h) - y }; }
  /** A found label with the letters the reader missed at either end, or null when nothing more touches it. line: how tall its letters are. */
  function grow(gray, W, H, b) {
    var s = b.line || b.h, l = b.x, r = b.x + b.w, t = b.y, d = b.y + b.h, more = false;
    [b.x + Math.min(b.w / 2, 0.6 * s), b.x + b.w - Math.min(b.w / 2, 0.6 * s)].forEach(function (x) {
      var f = labelAt(gray, W, H, x, b.y + b.h / 2); if (!f || f.h > b.h + 1.2 * s) return;
      var left = b.x - f.x, right = f.x + f.w - b.x - b.w;
      if (left > 0.3 * s && left < 2.6 * s) { l = Math.min(l, f.x); more = true; t = Math.min(t, f.y); d = Math.max(d, f.y + f.h); }
      if (right > 0.3 * s && right < 2.6 * s) { r = Math.max(r, f.x + f.w); more = true; t = Math.min(t, f.y); d = Math.max(d, f.y + f.h); }
    });
    return more ? clamp({ x: l, y: t, w: r - l, h: d - t }, W, H) : null;
  }
  /** The reader's words, put together into labels: next to each other on a line, or lines close under each other.
      words: [{ x, y, w, h, text, sure }], sure 0 to 100. Returns [{ x, y, w, h, text }]. */
  function group(words, W, H) {
    var ok = words.filter(function (a) { var t = a.text.replace(/[^\p{L}\p{N}]/gu, ''); return t && a.h > 5 && a.w > 3 && a.h < 0.2 * H && (a.sure >= 60 || a.sure >= 35 && t.length > 3) && (t.length > 1 || /\p{L}|\d/u.test(t) && a.sure >= 80); });
    var lines = [];
    ok.sort(function (a, b) { return a.x - b.x; }).forEach(function (a) {
      var home = lines.filter(function (l) { var over = Math.min(l.y + l.h, a.y + a.h) - Math.max(l.y, a.y), gap = a.x - (l.x + l.w), s = Math.min(l.h, a.h); return over > 0.45 * s && gap < 0.9 * Math.max(l.size, a.h) && gap > -0.5 * a.w && Math.max(l.size, a.h) < 2.6 * s; })[0];
      if (!home) { lines.push({ x: a.x, y: a.y, w: a.w, h: a.h, size: a.h, text: a.text }); return; }
      join(home, a); home.size = Math.max(home.size, a.h); home.text += ' ' + a.text;
    });
    lines.sort(function (a, b) { return a.y - b.y; });
    var out = [];
    lines.forEach(function (l) {
      var up = out.filter(function (o) {
        var gap = l.y - (o.y + o.h), across = Math.min(o.x + o.w, l.x + l.w) - Math.max(o.x, l.x), mid = Math.abs(o.x + o.w / 2 - l.x - l.w / 2), left = Math.abs(o.x - l.x);
        return gap > -0.3 * l.h && gap < 0.65 * Math.max(o.size, l.size) && across > 0.5 * Math.min(o.w, l.w) && Math.max(o.size, l.size) < 2.3 * Math.min(o.size, l.size) && (mid < 0.8 * l.size || left < 0.5 * l.size);
      })[0];
      if (!up) { out.push(l); return; }
      join(up, l); up.size = l.size; up.text = /\p{L}-$/u.test(up.text) ? up.text.slice(0, -1) + l.text : up.text + ' ' + l.text;
    });
    return out.map(function (l) {
      var pad = Math.max(2, 0.14 * l.size), b = clamp({ x: l.x - pad, y: l.y - pad, w: l.w + 2 * pad, h: l.h + 2 * pad }, W, H);
      b.text = tidy(l.text); b.line = l.size; return b;
    }).filter(function (l) { return l.text; });
  }
  /** Several readings of the same picture as one. Each catches words the others miss; where two overlap, the surer and longer one stays. */
  function merge(readings) {
    var all = [];
    readings.forEach(function (ws, i) { ws.forEach(function (a) { var t = a.text.replace(/[^\p{L}\p{N}]/gu, ''); if (t && (i === 0 || a.sure >= 80 && t.length > 1 || a.sure >= 70 && t.length > 3)) all.push({ a: a, v: a.sure * Math.min(8, t.length + 2) }); }); });
    all.sort(function (p, q) { return q.v - p.v; });
    var out = [];
    all.forEach(function (p) {
      var a = p.a; if (a.sure < 35) return;
      if (!out.some(function (b) { var x = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x), y = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y); return x > 0 && y > 0 && x * y > 0.25 * Math.min(a.w * a.h, b.w * b.h); })) out.push(a);
    });
    return out;
  }
  function join(a, b) { var r = Math.max(a.x + a.w, b.x + b.w), d = Math.max(a.y + a.h, b.y + b.h); a.x = Math.min(a.x, b.x); a.y = Math.min(a.y, b.y); a.w = r - a.x; a.h = d - a.y; }
  /** Stray marks around the words (the end of a pointer line reads as a dash) are left out. */
  function tidy(t) {
    t = t.replace(/[’‘]/g, '\'').replace(/^[^\p{L}\p{N}(]+|[^\p{L}\p{N})%°'"!?]+$/gu, '').replace(/\s+/g, ' ');
    if ((t.match(/\(/g) || []).length !== (t.match(/\)/g) || []).length) t = t.replace(/^\(|\)$|\($/g, '');
    return t.trim();
  }
  var api = { labelAt: labelAt, grow: grow, group: group, merge: merge, tidy: tidy };
  root.EngramWords = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
