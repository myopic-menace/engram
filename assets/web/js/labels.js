/* Label a picture: every label on a diagram, a slide or a lab sheet becomes a flashcard with that word covered.
   Such a card is a normal deck card plus "box" [x, y, w, h] (parts of the picture, 0 to 1) and "size" [w, h] (the picture's pixels).
   The words are read on the phone (reader.js); a tap finds a label it missed (words.js); a drag draws one by hand. */
(function () {
  'use strict';
  var E = window.Engram, L = window.EngramLogic, W = window.EngramWords, IC = window.ICON, esc = window.EngramMD.esc, ui = E.ui, D = E.Decks, X = D.kit, B = E.Labels = {};
  function C() { return E.courses(); }
  function same(cid, img) { return ((C()[cid] || {}).cards || []).filter(function (c) { return c.img === img && B.on(c); }); }
  B.on = function (c) { return !!(c && Array.isArray(c.box) && c.box.length === 4 && Array.isArray(c.size) && c.size[0] > 0 && c.size[1] > 0 && c.img); };
  function px(c) { return { x: c.box[0] * c.size[0], y: c.box[1] * c.size[1], w: c.box[2] * c.size[0], h: c.box[3] * c.size[1] }; }
  function rect(b, cls, more) { var r = Math.min(b.h, b.w) * 0.18; return '<rect class="' + cls + '" x="' + b.x.toFixed(1) + '" y="' + b.y.toFixed(1) + '" width="' + b.w.toFixed(1) + '" height="' + b.h.toFixed(1) + '" rx="' + r.toFixed(1) + '"' + (more || '') + '/>'; }
  function image(cid, c) { return '<image href="' + esc(E.url(cid, c.img)) + '" width="' + c.size[0] + '" height="' + c.size[1] + '" preserveAspectRatio="none"/>'; }
  /** The picture with every label covered. The one asked for stands out; once shown (open), its word can be read. */
  function covers(cid, c, open) {
    return same(cid, c.img).concat(find(cid, c) ? [] : [c]).filter(function (o) { return o.id !== c.id; }).map(function (o) { return rect(px(o), 'cov'); }).join('') + asked(px(c), c.size, open);
  }
  function find(cid, c) { return same(cid, c.img).some(function (o) { return o.id === c.id; }); }
  function asked(b, size, open) {
    var gw = Math.max(b.w, size[0] * 0.075), gh = Math.max(b.h, size[0] * 0.05), s = Math.min(gh * 0.86, gw * 0.9), big = { x: b.x - (gw - b.w) / 2, y: b.y - (gh - b.h) / 2, w: gw, h: gh }; // big enough to find on a phone
    return '<g class="askd' + (open ? ' open' : '') + '">' + rect(big, 'cov me') + '<text class="q" x="' + (b.x + b.w / 2) + '" y="' + (b.y + b.h / 2) + '" font-size="' + s.toFixed(1) + '" text-anchor="middle" dominant-baseline="central">?</text>' + rect(b, 'ringd') + '</g>';
  }
  B.picture = function (cid, c, cls, open) {
    if (/dthumb/.test(cls)) return crop(cid, c, cls);
    var w = c.size[0], h = c.size[1];
    return '<div class="occ ' + cls + '" style="--ar:' + (w / h).toFixed(4) + '"><svg viewBox="0 0 ' + w + ' ' + h + '" role="img" aria-label="Picture with a covered label">' + image(cid, c) + covers(cid, c, open) + '</svg></div><button class="hintbtn occz" data-near="' + esc(cid + '|' + c.id) + '">' + IC.search + 'Look closer</button>';
  };
  /** Just the label and a little around it. */
  function crop(cid, c, cls) {
    var b = px(c), pad = b.h * 0.35, vw = b.w + 2 * pad, vh = b.h + 2 * pad;
    return '<svg class="' + cls + '" viewBox="' + [b.x - pad, b.y - pad, vw, vh].map(function (n) { return n.toFixed(1); }).join(' ') + '" aria-hidden="true">' + image(cid, c) + '</svg>';
  }
  /** Shows the word on the picture that is on the screen. */
  B.reveal = function (root) { root.querySelectorAll('.askd').forEach(function (g) { g.classList.add('open'); }); };
  /** Other names to choose from: the labels of the same picture first. */
  B.near = function (cid, c, cards) {
    var seen = {}, mine = cards.filter(function (o) { var k = (o.front || '').toLowerCase(); if (!o.box || o.img !== c.img || !k || k === c.front.toLowerCase() || seen[k]) return false; return (seen[k] = 1); });
    return mine.length >= 3 ? mine.concat(c) : cards;
  };
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-near]'); if (!t) return;
    e.preventDefault(); e.stopPropagation(); E.haptic('tap');
    var p = t.dataset.near.split('|'), c = X.find(p[0], p.slice(1).join('|')), g = t.parentNode.querySelector('.occ .askd'); if (!B.on(c)) return;
    var b = px(c), wide = Math.max(2, Math.min(5, 0.12 * c.size[1] / b.h));
    ui.sheet('<h3>Look closer</h3><div class="occnear"><div style="width:' + Math.round(wide * 100) + '%"><svg viewBox="0 0 ' + c.size[0] + ' ' + c.size[1] + '" role="img" aria-label="The picture, larger">' + image(p[0], c) + (g ? covers(p[0], c, g.classList.contains('open')) : '') + '</svg></div></div><div class="btnrow"><button class="btn primary" data-x>Close</button></div>', function (el) {
      var box = el.querySelector('.occnear'); el.querySelector('[data-x]').onclick = function () { ui.closeSheet(); };
      box.scrollLeft = (c.box[0] + c.box[2] / 2) * box.scrollWidth - box.clientWidth / 2; box.scrollTop = (c.box[1] + c.box[3] / 2) * box.scrollHeight - box.clientHeight / 2;
    });
  }, true);

  /* ---------- "Where is it?": the name is given, the place is tapped ---------- */
  B.canSpot = function (cid, c) { return B.on(c) && c.front && same(cid, c.img).length > 1; };
  B.spot = function (cid, c, wrap, entry, p) {
    var all = same(cid, c.img), w = c.size[0], h = c.size[1], done = false;
    wrap.innerHTML = '<div class="glass card dask seen spotq"><div class="dname" style="margin:4px 0 12px">' + esc(c.front) + '</div><div class="occ dimg spots" style="--ar:' + (w / h).toFixed(4) + '"><svg viewBox="0 0 ' + w + ' ' + h + '">' + image(cid, c) + all.map(function (o, i) { return rect(px(o), 'cov', ' data-at="' + i + '" tabindex="0" role="button" aria-label="Place ' + (i + 1) + '"'); }).join('') + '</svg></div></div><div class="muted small spoth">Tap where it belongs</div><div class="dfb" aria-live="polite"></div>';
    var svg = wrap.querySelector('svg'); p.footer('', false, null, true);
    function pick(i) {
      if (done) return; done = true;
      var o = all[i], ok = o.id === c.id || (o.front || '').toLowerCase() === c.front.toLowerCase(), me = ok ? i : all.indexOf(c);
      svg.innerHTML = image(cid, c) + all.map(function (q, k) { return k === me ? rect(px(q), 'ringd') : rect(px(q), 'cov' + (k === i ? ' bad' : '')); }).join('');
      wrap.querySelector('.spoth').remove();
      wrap.querySelector('.dfb').innerHTML = '<div class="glass card dres ' + (ok ? 'ok' : 'no') + '"><div class="grow"><b>' + (ok ? 'Right' : esc(c.front) + ' is here') + '</b>' + (!ok && o.front ? '<small>You tapped ' + esc(o.front) + '</small>' : '') + '</div></div>';
      p.session.shownAt = Date.now(); E.haptic(ok ? 'success' : 'error');
      var gone = false; p.footer('Next', true, function () { if (gone) return; gone = true; p.record(entry, ok, ok ? 2 : 1); p.advance(); });
      wrap.scrollIntoView({ block: 'end' });
    }
    /* small covers sit close together: the nearest one within a fingertip counts */
    svg.addEventListener('click', function (e) {
      var m = svg.getBoundingClientRect(), k = w / m.width, x = (e.clientX - m.left) * k, y = (e.clientY - m.top) * k, best = -1, d = 26 * k;
      if (!e.clientX && !e.clientY) return;
      all.forEach(function (o, i) { var b = px(o), ax = Math.max(b.x - x, x - b.x - b.w, 0), ay = Math.max(b.y - y, y - b.y - b.h, 0), a = Math.sqrt(ax * ax + ay * ay); if (a < d) { d = a; best = i; } });
      if (best >= 0) pick(best);
    });
    svg.addEventListener('keydown', function (e) { var r = e.target.closest('[data-at]'); if (r && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); e.stopPropagation(); pick(+r.dataset.at); } });
  };

  /* ---------- The page where labels are found and named ---------- */
  var fresh = null; // the picture just chosen, as large as it came, for reading
  B.start = function (cid) {
    X.choose(false).then(function (f) {
      if (!f[0]) return;
      ui.toast('Opening the picture…', 60000);
      return Promise.all([X.storePicture(cid, f[0], 1600), big(f[0])]).then(function (r) {
        ui.toast('', 1); if (!C()[cid]) return;
        fresh = { cid: cid, img: r[0], canvas: r[1] }; E.go('label', cid + '|' + r[0], { replace: E.route().name === 'cardlist' || E.route().name === 'card' });
      });
    }).catch(function (x) { ui.toast(x.message, 4000); });
  };
  function big(src) { // a file, or the address of a stored picture, on a canvas good for reading
    return new Promise(function (res, rej) {
      var im = new Image(), u = typeof src === 'string' ? src : URL.createObjectURL(src);
      im.onload = function () {
        var side = Math.max(im.naturalWidth, im.naturalHeight), k = Math.min(2400 / side, Math.max(1, 1600 / side)), cv = document.createElement('canvas');
        cv.width = Math.max(1, Math.round(im.naturalWidth * k)); cv.height = Math.max(1, Math.round(im.naturalHeight * k));
        var x = cv.getContext('2d', { willReadFrequently: true }); x.fillStyle = '#fff'; x.fillRect(0, 0, cv.width, cv.height); x.drawImage(im, 0, 0, cv.width, cv.height);
        if (u !== src) URL.revokeObjectURL(u); res(cv);
      };
      im.onerror = function () { if (u !== src) URL.revokeObjectURL(u); rej(new Error('That picture type can\'t be opened')); };
      im.src = u;
    });
  }
  function grey(cv) { var d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data, g = new Uint8Array(cv.width * cv.height); for (var i = 0; i < g.length; i++) g[i] = (d[i * 4] * 3 + d[i * 4 + 1] * 6 + d[i * 4 + 2]) / 10; return g; }

  E.VIEWS.label = function (arg) {
    var cid = arg.split('|')[0];
    return '<div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><h1>Label a picture</h1></div>' + (C()[cid] ? '<div class="lbtop"><div class="lbstage"><svg></svg><div class="lbwait" hidden><span>Reading the words…</span></div></div>' +
      '<div class="lbline"><p class="muted small lbhow"></p><button class="iconbtn lbzoom" aria-label="Zoom">' + IC.search + '</button></div></div><div class="glass card rowlist lbrows" hidden></div><button class="btn primary block" data-done>Done</button>' : '<div class="muted">This deck is gone.</div>');
  };
  E.BIND.label = function (v, arg) {
    E.h.bindCommon(v);
    var cid = arg.split('|')[0], img = arg.slice(cid.length + 1); if (!C()[cid]) return;
    var svg = v.querySelector('.lbstage svg'), rows = v.querySelector('.lbrows'), how = v.querySelector('.lbhow'), doneB = v.querySelector('[data-done]'), wait = v.querySelector('.lbwait'), zoomB = v.querySelector('.lbzoom');
    var labs = same(cid, img).map(function (c) { return { id: c.id, front: c.front || '', b: px(c) }; }), had = labs.length, size = had ? same(cid, img)[0].size : null, sel = null, view = null, canvas = null, gray = null, alive = true, gone = [], reading = false;
    var k = 1; // canvas pixels per picture pixel

    /* ----- saving: by itself, on every way out ----- */
    function save() {
      var m = C()[cid]; if (!m || !size) return 0;
      var before = JSON.stringify(m.cards), added = 0;
      gone.forEach(function (id) { var c = X.find(cid, id); if (c) { m.cards.splice(m.cards.indexOf(c), 1); delete E.state().srs[X.key(cid, id)]; delete E.state().miss[X.key(cid, id)]; if (m.starter) m.gone = (m.gone || []).concat(id); } });
      labs.forEach(function (l) {
        var c = X.find(cid, l.id), box = [l.b.x / size[0], l.b.y / size[1], l.b.w / size[0], l.b.h / size[1]].map(function (n) { return Math.round(n * 1e4) / 1e4; }), name = l.front.trim();
        if (!c) { c = { id: l.id, front: name, back: '', img: img, box: box, size: size, at: Date.now() }; m.cards.push(c); if (name) added++; }
        else if (c.front !== name || JSON.stringify(c.box) !== JSON.stringify(box)) { if (!c.front && name) added++; c.front = name; c.box = box; c.at = Date.now(); if (m.starter) c.mine = true; }
      });
      if (JSON.stringify(m.cards) === before) return 0;
      if (!X.write(cid)) return 0;
      if (X.begun(cid)) X.schedule(cid);
      return added;
    }

    /* ----- the picture ----- */
    function draw() {
      if (!size) return;
      svg.setAttribute('viewBox', [view.x, view.y, view.w, view.h].map(function (n) { return n.toFixed(1); }).join(' '));
      var u = view.w / (svg.clientWidth || 350);
      svg.innerHTML = '<image href="' + esc(E.url(cid, img)) + '" width="' + size[0] + '" height="' + size[1] + '"/>' + labs.map(function (l) {
        return rect(l.b, 'lb' + (l === sel ? ' on' : ''), ' stroke-width="' + ((l === sel ? 2.6 : 1.6) * u).toFixed(2) + '"') + (l === sel ? '<circle class="lbh" cx="' + (l.b.x + l.b.w) + '" cy="' + (l.b.y + l.b.h) + '" r="' + (7 * u).toFixed(1) + '"/>' : '');
      }).join('') + (rough ? rect(rough, 'lb on', ' stroke-width="' + (2 * u).toFixed(2) + '"') : '');
      zoomB.classList.toggle('on', view.w < size[0] - 1);
    }
    var rough = null;
    function look(x, y, w) { // a window on the picture w wide with x, y in its middle
      w = Math.max(size[0] / 6, Math.min(size[0], w)); var h = w * size[1] / size[0];
      view = { x: Math.max(0, Math.min(size[0] - w, x - w / 2)), y: Math.max(0, Math.min(size[1] - h, y - h / 2)), w: w, h: h };
    }
    function pick(l, row) {
      sel = l;
      if (l && view.w < size[0] - 1) { var cx = l.b.x + l.b.w / 2, cy = l.b.y + l.b.h / 2; if (cx < view.x + l.b.w / 2 || cx > view.x + view.w - l.b.w / 2 || cy < view.y || cy > view.y + view.h) look(cx, cy, view.w); }
      draw(); rows.querySelectorAll('.lbrow').forEach(function (r) { r.classList.toggle('on', !!l && r.dataset.id === l.id); });
      if (l && row) { var r = rows.querySelector('[data-id="' + l.id + '"]'); if (r) near(r); }
    }
    function near(r) { var a = r.getBoundingClientRect(), t = v.querySelector('.lbtop'), top = getComputedStyle(t).position === 'sticky' ? t.getBoundingClientRect().height + v.getBoundingClientRect().top : v.getBoundingClientRect().top, low = innerHeight - 100; if (a.top < top || a.bottom > low) v.scrollBy({ top: a.top - top - 16, behavior: E.motionOff() ? 'auto' : 'smooth' }); }

    /* ----- the list of names ----- */
    function list() {
      rows.hidden = !labs.length;
      rows.innerHTML = labs.map(function (l) {
        return '<div class="lbrow" data-id="' + l.id + '">' + crop(cid, { img: img, size: size, box: [l.b.x / size[0], l.b.y / size[1], l.b.w / size[0], l.b.h / size[1]] }, 'lbcrop') + '<input class="field" aria-label="Name of this label" placeholder="Name" autocomplete="off" spellcheck="false" enterkeyhint="next" value="' + esc(l.front) + '"><button class="iconbtn" data-off aria-label="Remove this label">' + IC.close + '</button></div>';
      }).join('');
      tell();
    }
    function tell() {
      var blank = labs.filter(function (l) { return !l.front.trim(); }).length, now = labs.length - blank;
      doneB.textContent = reading ? 'Done' : had || !now ? 'Done' : 'Add ' + now + (now === 1 ? ' card' : ' cards');
      how.textContent = reading ? '' : !labs.length ? 'Tap a label on the picture, or drag a box around it.' : blank ? blank + (blank === 1 ? ' label still needs a name.' : ' labels still need a name.') : 'Tap a label that was missed, and take out what you don\'t need. Each one is covered when it is asked.';
    }
    function lab(id) { return labs.filter(function (l) { return l.id === id; })[0]; }
    function add(b, name) { var l = { id: X.rid(), front: name || '', b: { x: b.x, y: b.y, w: b.w, h: b.h } }; if (name) labs.push(l); else labs.unshift(l); return l; } // one made by hand goes on top, next to the picture
    function inOrder() { labs.sort(function (a, b) { return Math.round((a.b.y - b.b.y) / (size[1] * 0.04)) || a.b.x - b.b.x; }); }
    rows.addEventListener('input', function (e) { var r = e.target.closest('.lbrow'), l = r && lab(r.dataset.id); if (l) { l.front = e.target.value; l.typed = true; tell(); } });
    rows.addEventListener('focusin', function (e) { var r = e.target.closest('.lbrow'); if (r && e.target.matches('input')) pick(lab(r.dataset.id)); });
    rows.addEventListener('keydown', function (e) {
      if (e.key !== 'Enter' || !e.target.matches('input')) return; e.preventDefault(); e.stopPropagation();
      var all = Array.prototype.slice.call(rows.querySelectorAll('input')), i = all.indexOf(e.target), nx = all.slice(i + 1).concat(all.slice(0, i)).filter(function (n) { return !n.value.trim(); })[0]; if (nx) nx.focus(); else e.target.blur();
    });
    rows.addEventListener('click', function (e) {
      var b = e.target.closest('[data-off]'), r = e.target.closest('.lbrow'); if (!r) return; var l = lab(r.dataset.id); if (!l) return;
      if (!b) { pick(l); return; }
      E.haptic('tick'); var at = labs.indexOf(l), it = E.state().srs[X.key(cid, l.id)]; labs.splice(at, 1); if (X.find(cid, l.id)) gone.push(l.id); if (sel === l) sel = null; draw(); list();
      ui.actionToast('Label removed', 'Undo', function () {
        if (!alive) { // the page was left meanwhile: put the card itself back
          if (C()[cid] && !X.find(cid, l.id) && gone.indexOf(l.id) >= 0) { labs.splice(at, 0, l); gone.splice(gone.indexOf(l.id), 1); save(); if (it) { E.state().srs[X.key(cid, l.id)] = it; E.save(); } E.refresh(); } return;
        }
        labs.splice(at, 0, l); gone = gone.filter(function (x) { return x !== l.id; }); draw(); list();
      });
    });

    /* ----- finger and mouse ----- */
    var pts = {}, act = null;
    function at(e) { var m = svg.getBoundingClientRect(); return { x: view.x + (e.clientX - m.left) / m.width * view.w, y: view.y + (e.clientY - m.top) / m.height * view.h }; }
    function hit(p, room) { return labs.filter(function (l) { return p.x > l.b.x - room && p.x < l.b.x + l.b.w + room && p.y > l.b.y - room && p.y < l.b.y + l.b.h + room; }).sort(function (a, b) { return (b === sel) - (a === sel) || a.b.w * a.b.h - b.b.w * b.b.h; })[0]; }
    svg.addEventListener('pointerdown', function (e) {
      if (!size || reading || e.button) return; e.preventDefault(); if (document.activeElement && document.activeElement.matches('input')) document.activeElement.blur();
      try { svg.setPointerCapture(e.pointerId); } catch (x) {}
      pts[e.pointerId] = { x: e.clientX, y: e.clientY }; var ids = Object.keys(pts);
      if (ids.length === 2) { rough = null; if (act && act.l && act.was) act.l.b = act.was; var a = pts[ids[0]], b = pts[ids[1]]; act = { pinch: Math.max(20, Math.hypot(a.x - b.x, a.y - b.y)), v: view, mid: at({ clientX: (a.x + b.x) / 2, clientY: (a.y + b.y) / 2 }) }; draw(); return; }
      if (ids.length > 2) return;
      var p = at(e), u = view.w / svg.clientWidth, corner = sel && Math.hypot(p.x - sel.b.x - sel.b.w, p.y - sel.b.y - sel.b.h) < 20 * u, l = corner ? sel : hit(p, 5 * u);
      act = { p: p, sx: e.clientX, sy: e.clientY, l: l, was: l && Object.assign({}, l.b), corner: corner, u: u };
    });
    svg.addEventListener('pointermove', function (e) {
      if (!act || !pts[e.pointerId]) return; pts[e.pointerId] = { x: e.clientX, y: e.clientY };
      if (act.pinch) {
        var ids = Object.keys(pts); if (ids.length < 2) return; var a = pts[ids[0]], b = pts[ids[1]], m = svg.getBoundingClientRect(), w = act.v.w * act.pinch / Math.max(20, Math.hypot(a.x - b.x, a.y - b.y));
        w = Math.max(size[0] / 6, Math.min(size[0], w)); var h = w * size[1] / size[0], fx = ((a.x + b.x) / 2 - m.left) / m.width, fy = ((a.y + b.y) / 2 - m.top) / m.height;
        look(act.mid.x + (0.5 - fx) * w, act.mid.y + (0.5 - fy) * h, w); draw(); return;
      }
      if (!act.on && Math.hypot(e.clientX - act.sx, e.clientY - act.sy) < 8) return;
      act.on = true; var p = at(e), min = 8 * act.u;
      if (act.corner) { act.l.b = keep({ x: act.was.x, y: act.was.y, w: Math.max(min, p.x - act.was.x), h: Math.max(min, p.y - act.was.y) }); }
      else if (act.l && act.l === sel) { act.l.b = { x: Math.max(0, Math.min(size[0] - act.was.w, act.was.x + p.x - act.p.x)), y: Math.max(0, Math.min(size[1] - act.was.h, act.was.y + p.y - act.p.y)), w: act.was.w, h: act.was.h }; }
      else rough = keep({ x: Math.min(p.x, act.p.x), y: Math.min(p.y, act.p.y), w: Math.abs(p.x - act.p.x), h: Math.abs(p.y - act.p.y) });
      draw();
    });
    function keep(b) { var x = Math.max(0, b.x), y = Math.max(0, b.y); return { x: x, y: y, w: Math.min(size[0], b.x + b.w) - x, h: Math.min(size[1], b.y + b.h) - y }; }
    function up(e) {
      if (!pts[e.pointerId]) return; delete pts[e.pointerId]; var a = act; if (!a) return;
      if (a.pinch) { if (!Object.keys(pts).length) act = null; return; }
      act = null; var r = rough; rough = null;
      if (e.type === 'pointercancel') { if (a.l) a.l.b = a.was; draw(); return; }
      if (!a.on) { E.haptic('tick'); if (a.l) pick(a.l, true); else tapped(a.p); return; }
      if (r) { if (r.w > 10 * a.u && r.h > 6 * a.u) made(add(r)); else draw(); return; }
      if (a.l) { var row = rows.querySelector('[data-id="' + a.l.id + '"]'); draw(); if (row && !a.l.front.trim()) name(a.l); list(); pick(a.l); }
    }
    svg.addEventListener('pointerup', up); svg.addEventListener('pointercancel', up);
    svg.addEventListener('wheel', function (e) {
      if (!size || !(e.ctrlKey || view.w < size[0] - 1)) return; e.preventDefault(); var p = at(e), u = view.w / svg.clientWidth;
      if (e.ctrlKey) { var w = Math.max(size[0] / 6, Math.min(size[0], view.w * Math.exp(e.deltaY * 0.004))), f = w / view.w; look(p.x + (view.x + view.w / 2 - p.x) * f, p.y + (view.y + view.h / 2 - p.y) * f, w); }
      else look(view.x + view.w / 2 + (e.deltaX || (e.shiftKey ? e.deltaY : 0)) * u, view.y + view.h / 2 + (e.shiftKey ? 0 : e.deltaY) * u, view.w);
      draw();
    }, { passive: false });
    zoomB.onclick = function () { if (!size) return; E.haptic('tick'); var z = size[0] / view.w; look(sel ? sel.b.x + sel.b.w / 2 : view.x + view.w / 2, sel ? sel.b.y + sel.b.h / 2 : view.y + view.h / 2, z < 1.9 ? size[0] / 2 : z < 3.9 ? size[0] / 4 : size[0]); draw(); };

    /** A tap on a bare spot: the label there, or a box of a usual size to drag into place. */
    function tapped(p) {
      var f = gray && W.labelAt(gray, canvas.width, canvas.height, p.x * k, p.y * k);
      if (f) made(add({ x: f.x / k, y: f.y / k, w: f.w / k, h: f.h / k }));
      else { var w = Math.min(size[0] * 0.2, view.w * 0.3), h = Math.min(size[1] * 0.07, w * 0.35); made(add(keep({ x: p.x - w / 2, y: p.y - h / 2, w: w, h: h }))); }
    }
    function made(l) { E.haptic('tap'); list(); pick(l, true); name(l); }
    /** Reads the word in one box, unless a name is typed first. */
    function name(l) {
      if (!canvas || !E.Reader) return;
      readBox(l.b).then(function (t) {
        if (!alive || !t || l.typed || l.front || labs.indexOf(l) < 0) return;
        l.front = t; var i = rows.querySelector('[data-id="' + l.id + '"] input'); if (i) i.value = t; tell();
      }).catch(function () {});
    }
    function readBox(b) {
      var pad = b.h * 0.25, z = Math.max(1, Math.min(4, 60 / (b.h * k))), cv = document.createElement('canvas'), x = cv.getContext('2d'); // small words are read larger
      cv.width = Math.max(8, Math.round((b.w + 2 * pad) * k * z)); cv.height = Math.max(8, Math.round((b.h + 2 * pad) * k * z)); x.fillStyle = '#fff'; x.fillRect(0, 0, cv.width, cv.height);
      x.drawImage(canvas, (b.x - pad) * k, (b.y - pad) * k, (b.w + 2 * pad) * k, (b.h + 2 * pad) * k, 0, 0, cv.width, cv.height);
      return E.Reader.words(cv, 6).then(function (ws) {
        return W.tidy(ws.filter(function (a) { return a.sure > 50; }).map(function (a) { return a.text; }).join(' '));
      });
    }
    /** On a tilted photo the reader can lose the first letter, which would then stay visible beside the cover: the box is widened to it and read again.
        Kept only when the new word has the old one in it. */
    function whole(found) {
      var from = Date.now(), plain = function (t) { return t.toLowerCase().replace(/[^\p{L}\p{N}]/gu, ''); };
      return found.reduce(function (before, g) {
        return before.then(function () {
          var w = alive && gray && Date.now() - from < 8000 && W.grow(gray, canvas.width, canvas.height, g); if (!w) return;
          return readBox({ x: w.x / k, y: w.y / k, w: w.w / k, h: w.h / k }).then(function (t) { if (plain(t).length > plain(g.text).length && plain(t).indexOf(plain(g.text)) >= 0) { g.x = w.x; g.y = w.y; g.w = w.w; g.h = w.h; g.text = t; } });
        });
      }, Promise.resolve()).then(function () { return found; }, function () { return found; });
    }

    /* ----- reading the whole picture, once, when it is new ----- */
    function read() {
      reading = true; wait.hidden = false; tell();
      var got = [], ways = [0, 1, 2], from = Date.now();
      function next() {
        if (!alive || !ways.length || got.length && Date.now() - from > 12000) return Promise.resolve();
        return E.Reader.words(canvas, 11, ways.shift()).then(function (w) { got.push(w); return next(); });
      }
      next().catch(function (e) { if (!got.length) E.reportError(e); }).then(function () { return whole(W.group(W.merge(got), canvas.width, canvas.height).slice(0, 60)); }).then(function (found) {
        if (!alive) return; reading = false; wait.hidden = true;
        found.forEach(function (g) { add({ x: g.x / k, y: g.y / k, w: g.w / k, h: g.h / k }, g.text); });
        inOrder(); draw(); list(); if (labs.length) E.haptic('success');
        else how.textContent = 'No printed words found. Tap a label on the picture, or drag a box around it.';
      });
    }
    wait.onclick = function () { E.Reader.stop(); }; // tapping it skips the reading

    doneB.onclick = function () { E.haptic('success'); E.back(); };
    function hidden() { if (document.hidden) save(); }
    document.addEventListener('visibilitychange', hidden, true);
    function sized() { draw(); }
    addEventListener('resize', sized);
    E._cleanup.push(function () {
      if (!alive) return;
      var n = save(); alive = false; if (reading) E.Reader.stop();
      document.removeEventListener('visibilitychange', hidden, true); removeEventListener('resize', sized);
      if (n && !had) ui.toast(n + (n === 1 ? ' card added' : ' cards added'));
    });

    var mine = fresh && fresh.cid === cid && fresh.img === img ? fresh.canvas : null; fresh = null;
    var shown = new Image(); shown.onload = function () {
      if (!alive) return;
      size = size || [shown.naturalWidth, shown.naturalHeight]; view = { x: 0, y: 0, w: size[0], h: size[1] };
      v.querySelector('.lbstage').style.setProperty('--ar', (size[0] / size[1]).toFixed(4));
      draw(); list();
      (mine ? Promise.resolve(mine) : big(E.url(cid, img))).then(function (cv) { if (!alive) return; canvas = cv; k = cv.width / size[0]; gray = grey(cv); if (!had && mine && E.Reader) read(); }).catch(function (e) { E.reportError(e); });
    };
    shown.onerror = function () { how.textContent = 'This picture can\'t be opened.'; };
    shown.src = E.url(cid, img); tell();
  };
})();
