/* Engram 2.8: the pleasant bits.
   Sounds (soft, synthesized, no files), combo meter, small answer touches, confetti in the palette,
   a weekly league against your own past weeks, reward chests with cosmetic unlocks, and the course map trail. */
(function () {
  'use strict';
  var E = window.Engram, L = window.EngramLogic, MD = window.EngramMD, IC = window.ICON;
  var esc = MD.esc, ui = E.ui, h = E.h, VIEWS = E.VIEWS, BIND = E.BIND, ACTIONS = E.ACTIONS;
  var F = E.Fun = {};
  function st() { return E.state(); }
  function C() { return E.courses(); }
  function fun() { var S = st(); if (!S.fun) S.fun = {}; return S.fun; }
  function set() { return st().settings; }
  function motionOff() { return E.motionOff ? E.motionOff() : false; }
  function ic(name, px) { return IC[name].replace('<svg', '<svg style="width:' + px + 'px;height:' + px + 'px;flex:none"'); }
  var PAL = { teal: '#86DCCB', aqua: '#A8E4F2', peri: '#BFD2FF', lav: '#C4BBE8', violet: '#B3A4E8', rose: '#EFA8C8', sky: '#9ABFDB', ice: '#D3EFF7', mist: '#A3AAB5' };

  /* ================= Sound ================= */
  // Every sound is made on the spot with Web Audio: short, soft sine/triangle notes on a pentatonic scale,
  // so nothing ever clashes. "Soft" is the default level.
  var SCALE = [523.25, 587.33, 659.25, 783.99, 880, 1046.5, 1174.66, 1318.51, 1567.98, 1760];
  var SOUNDSETS = {
    glass:    { name: 'Glass',      wave: 'sine',     decay: 0.32, partial: [3, 0.10], oct: 1 },
    chime:    { name: 'Wind chime', wave: 'sine',     decay: 0.9,  partial: [2.76, 0.22], oct: 1 },
    musicbox: { name: 'Music box',  wave: 'triangle', decay: 0.45, partial: [4, 0.08], oct: 2 },
    kalimba:  { name: 'Kalimba',    wave: 'sine',     decay: 0.55, partial: [5.4, 0.18], oct: 0.5 },
    bells:    { name: 'Temple bells', wave: 'sine',   decay: 1.4,  partial: [2.4, 0.3], oct: 0.5 },
    marimba:  { name: 'Marimba',    wave: 'sine',     decay: 0.22, partial: [4, 0.25], oct: 0.5 },
    crystal:  { name: 'Crystal',    wave: 'sine',     decay: 0.7,  partial: [5.04, 0.14], oct: 2 }
  };
  var ctx = null;
  function ac() {
    if (!ctx) { var A = window.AudioContext || window.webkitAudioContext; if (!A) return null; try { ctx = new A(); } catch (e) { return null; } }
    if (ctx.state === 'suspended') { try { ctx.resume(); } catch (e) {} }
    return ctx;
  }
  function note(c, set, freq, at, vol, len) {
    var t = c.currentTime + at, d = (len || 1) * set.decay;
    [[1, 1], set.partial].forEach(function (pp, i) {
      var o = c.createOscillator(), g = c.createGain();
      o.type = i ? 'sine' : set.wave; o.frequency.value = freq * set.oct * pp[0];
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(Math.max(0.0002, vol * pp[1]), t + 0.008);
      g.gain.exponentialRampToValueAtTime(0.0001, t + (i ? d * 0.5 : d));
      o.connect(g); g.connect(c.destination); o.start(t); o.stop(t + d + 0.05);
    });
  }
  /** kind: 'correct' | 'wrong' | 'combo' | 'complete' | 'chest' | 'promo'; n: combo length */
  F.sound = function (kind, n, setName) {
    var s = set(); if (!s.sounds && !setName) return;
    var c = ac(); if (!c) return;
    var sset = SOUNDSETS[setName || F.equipped('sound')] || SOUNDSETS.glass, v = 0.11 * (s.soundLevel || 0.5);
    if (kind === 'correct') { var i = Math.min(Math.max((n || 1) - 1, 0), 4); note(c, sset, SCALE[i + 2], 0, v * 0.8); note(c, sset, SCALE[i + 4], 0.07, v); }
    else if (kind === 'combo') { var j = Math.min(Math.floor((n || 5) / 5), 4); note(c, sset, SCALE[j + 3], 0, v * 0.7); note(c, sset, SCALE[j + 5], 0.06, v * 0.8); note(c, sset, SCALE[j + 7] || SCALE[9], 0.12, v * 0.6, 1.4); }
    else if (kind === 'wrong') { var w = { wave: 'sine', decay: 0.28, partial: [2, 0.05], oct: 1 }; note(c, w, 329.63, 0, v * 0.55); note(c, w, 261.63, 0.11, v * 0.5, 1.3); }
    else if (kind === 'complete') { [0, 2, 3, 5, 7].forEach(function (k, x) { note(c, sset, SCALE[k], x * 0.09, v * (0.65 + x * 0.06), x === 4 ? 2.2 : 1); }); }
    else if (kind === 'chest') { [3, 4, 5, 6, 7, 8, 9].forEach(function (k, x) { note(c, sset, SCALE[k], x * 0.045, v * 0.5, 0.8); }); note(c, sset, SCALE[5], 0.4, v * 0.8, 2.4); }
    else if (kind === 'promo') { [0, 3, 5, 7, 5, 7].forEach(function (k, x) { note(c, sset, SCALE[k], x * 0.11, v * 0.7, x === 5 ? 2.4 : 1); }); }
  };

  /* ================= Combo meter + answer touches ================= */
  F.answered = function (correct, cur) {
    if (!cur) return;
    cur.combo = correct ? (cur.combo || 0) + 1 : 0;
    if (cur.combo > (cur.bestCombo || 0)) cur.bestCombo = cur.combo;
    var milestone = correct && cur.combo >= 5 && cur.combo % 5 === 0;
    F.sound(correct ? (milestone ? 'combo' : 'correct') : 'wrong', cur.combo);
    var top = document.querySelector('#player .ptop');
    if (top) {
      var el = top.querySelector('.combo');
      if (!el) { el = document.createElement('span'); el.className = 'combo'; top.appendChild(el); }
      var bar = top.querySelector('.bar'); // floats just under the right end of the bar, so it never takes room from it
      if (bar) { el.style.right = (top.clientWidth - bar.offsetLeft - bar.offsetWidth) + 'px'; el.style.top = (bar.offsetTop + bar.offsetHeight + 6) + 'px'; }
      if (correct && cur.combo >= 3) {
        el.innerHTML = (F.flameSvg ? F.flameSvg() : IC.flame) + '<b>' + cur.combo + '</b>';
        el.className = 'combo on' + (cur.combo >= 10 ? ' hot' : '');
        if (milestone) { void el.offsetWidth; el.classList.add('pop'); }
        el.setAttribute('aria-label', cur.combo + ' in a row');
      } else if (!correct && el.classList.contains('on')) { el.className = 'combo broke'; }
    }
    // touches: a soft shine on a right answer, a small shake on a wrong one (after the feedback panel is set up)
    setTimeout(function () {
      var fb = document.querySelector('#player .fb');
      if (correct && fb) { fb.classList.remove('shine'); void fb.offsetWidth; fb.classList.add('shine'); }
      var stp = document.querySelector('#player .pbody .step') || document.querySelector('#player .pbody');
      if (!correct && stp) { stp.classList.remove('shake'); void stp.offsetWidth; stp.classList.add('shake'); }
    }, 0);
  };

  /* ================= Confetti ================= */
  var CONFETTI = {
    classic:  { name: 'Ribbons',  desc: 'Paper ribbons in your colours' },
    stardust: { name: 'Stardust', desc: 'Tiny twinkling sparks' },
    petals:   { name: 'Petals',   desc: 'Rose and lavender petals drifting down' },
    aurora:   { name: 'Aurora',   desc: 'Glowing teal and violet streamers' },
    snow:     { name: 'Snowfall', desc: 'A slow, quiet ice-blue snow' },
    fireflies:{ name: 'Fireflies', desc: 'Warm glowing motes that drift up and fade' },
    bubbles:  { name: 'Bubbles',  desc: 'Glassy bubbles rising from the bottom' },
    starburst:{ name: 'Starburst', desc: 'Little four-point stars flung from the centre' }
  };
  F.confetti = function (style, amount) {
    if (motionOff()) return;
    style = style || F.equipped('confetti') || 'classic'; amount = amount || 1;
    var cv = document.createElement('canvas'); cv.className = 'confetti';
    document.body.appendChild(cv);
    var dpr = Math.min(window.devicePixelRatio || 1, 2), W = window.innerWidth, H = window.innerHeight;
    cv.width = W * dpr; cv.height = H * dpr; var g = cv.getContext('2d'); g.scale(dpr, dpr);
    var cols = style === 'fireflies' ? ['#F6E7B0', PAL.ice, PAL.aqua, '#FFFFFF'] : style === 'bubbles' ? [PAL.aqua, PAL.peri, PAL.ice, PAL.lav] : style === 'petals' ? [PAL.rose, PAL.lav, PAL.violet, '#F6C9DC'] : style === 'aurora' ? [PAL.teal, PAL.aqua, PAL.violet, PAL.peri] : style === 'snow' ? [PAL.ice, '#FFFFFF', PAL.aqua] : [PAL.teal, PAL.aqua, PAL.peri, PAL.violet, PAL.rose, PAL.lav];
    var P = [], n = Math.round((style === 'snow' ? 70 : style === 'stardust' ? 110 : 80) * amount), i;
    function rnd(a, b) { return a + Math.random() * (b - a); }
    for (i = 0; i < n; i++) {
      var p = { c: cols[i % cols.length], rot: rnd(0, 6.28), vr: rnd(-0.2, 0.2), ph: rnd(0, 6.28), life: 0 };
      if (style === 'fireflies' || style === 'bubbles') { // rising from the bottom
        p.x = rnd(0, W); p.y = H + rnd(0, H * 0.4); p.vx = rnd(-0.4, 0.4); p.vy = style === 'bubbles' ? rnd(-3.6, -2) : rnd(-1.6, -0.7);
        p.w = style === 'bubbles' ? rnd(8, 20) : rnd(2, 4); p.h = p.w; p.grav = 0; p.drag = 1;
      } else if (style === 'starburst') {
        var ang = rnd(0, 6.28), spd = rnd(3, 11); p.x = W / 2; p.y = H * 0.36; p.vx = Math.cos(ang) * spd; p.vy = Math.sin(ang) * spd; p.w = rnd(7, 13); p.h = p.w; p.grav = 0.1; p.drag = 0.97;
      } else if (style === 'classic' || style === 'stardust') { // one soft burst from just above the middle
        p.x = W / 2 + rnd(-40, 40); p.y = H * 0.38; p.vx = rnd(-8, 8); p.vy = rnd(-15, -6) * (style === 'stardust' ? 0.8 : 1);
        p.w = style === 'stardust' ? rnd(1.5, 3) : rnd(6, 10); p.h = style === 'stardust' ? p.w : rnd(3, 6); p.grav = style === 'stardust' ? 0.16 : 0.32; p.drag = 0.985;
      } else { // falling from the top
        p.x = rnd(0, W); p.y = rnd(-H * 0.6, -10); p.vx = rnd(-0.6, 0.6);
        p.vy = style === 'snow' ? rnd(1, 2.2) : style === 'aurora' ? rnd(2.5, 4.5) : rnd(1.8, 3.4);
        p.w = style === 'petals' ? rnd(7, 11) : style === 'aurora' ? rnd(2, 3) : rnd(2, 4.5); p.h = style === 'petals' ? rnd(4, 6) : style === 'aurora' ? rnd(18, 34) : p.w;
        p.grav = 0.012; p.drag = 1;
      }
      P.push(p);
    }
    var t0 = performance.now(), DUR = style === 'snow' || style === 'fireflies' ? 3600 : 2800;
    function frame(now) {
      var t = now - t0; g.clearRect(0, 0, W, H);
      var fade = t > DUR - 700 ? Math.max(0, (DUR - t) / 700) : 1;
      P.forEach(function (p) {
        p.vy += p.grav; p.vx *= p.drag; p.vy *= p.drag; p.x += p.vx + Math.sin(p.ph + t / 380) * (style === 'petals' || style === 'snow' ? 0.9 : 0.2); p.y += p.vy; p.rot += p.vr;
        g.save(); g.globalAlpha = fade * (style === 'stardust' ? 0.55 + 0.45 * Math.sin(p.ph + t / 90) : 0.92); g.translate(p.x, p.y); g.rotate(p.rot); g.fillStyle = p.c;
        if (style === 'bubbles') { g.globalAlpha *= 0.7; g.strokeStyle = p.c; g.lineWidth = 1.5; g.beginPath(); g.arc(0, 0, p.w / 2, 0, 6.29); g.stroke(); g.globalAlpha *= 0.5; g.beginPath(); g.arc(-p.w / 6, -p.w / 6, p.w / 7, 0, 6.29); g.fill(); }
        else if (style === 'fireflies') { g.globalAlpha *= 0.5 + 0.5 * Math.sin(p.ph + t / 240); g.shadowColor = p.c; g.shadowBlur = 12; g.beginPath(); g.arc(0, 0, p.w / 2, 0, 6.29); g.fill(); }
        else if (style === 'starburst') { var r = p.w / 2, q = r * 0.28; g.beginPath(); g.moveTo(0, -r); g.lineTo(q, -q); g.lineTo(r, 0); g.lineTo(q, q); g.lineTo(0, r); g.lineTo(-q, q); g.lineTo(-r, 0); g.lineTo(-q, -q); g.closePath(); g.shadowColor = p.c; g.shadowBlur = 6; g.fill(); }
        else if (style === 'aurora') { g.shadowColor = p.c; g.shadowBlur = 10; g.fillRect(-p.w / 2, -p.h / 2, p.w, p.h); }
        else if (style === 'petals') { g.beginPath(); g.ellipse(0, 0, p.w / 2, p.h / 2, 0, 0, 6.29); g.fill(); }
        else if (style === 'snow' || style === 'stardust') { if (style === 'stardust') { g.shadowColor = p.c; g.shadowBlur = 6; } g.beginPath(); g.arc(0, 0, p.w / 2 + (style === 'snow' ? 1 : 0), 0, 6.29); g.fill(); }
        else { g.scale(1, Math.cos(p.ph + t / 160)); g.fillRect(-p.w / 2, -p.h / 2, p.w, p.h); }
        g.restore();
      });
      if (t < DUR) requestAnimationFrame(frame); else cv.remove();
    }
    requestAnimationFrame(frame);
  };

  /* ================= League against your past weeks ================= */
  var DIVS = [['Mist', PAL.mist], ['Sky', PAL.sky], ['Aqua', PAL.aqua], ['Teal', PAL.teal], ['Periwinkle', PAL.peri], ['Lavender', PAL.lav], ['Violet', PAL.violet], ['Rose', PAL.rose], ['Aurora', 'aurora']];
  /** Points for one day: 20 a lesson, 2 a right answer, 1 a review. */
  function pointsOf(d) { return d ? (d.lessons || 0) * 20 + (d.correct || 0) * 2 + (d.reviews || 0) + (d.bonus || 0) : 0; } // bonus = double-points boosts
  function parse(k) { var a = k.split('-'); return new Date(+a[0], +a[1] - 1, +a[2]); }
  function key(dt) { return dt.getFullYear() + '-' + ('0' + (dt.getMonth() + 1)).slice(-2) + '-' + ('0' + dt.getDate()).slice(-2); }
  function weekOf(k) { var d = parse(k); d.setDate(d.getDate() - (d.getDay() + 6) % 7); return key(d); } // Monday
  function dow(k) { return (parse(k).getDay() + 6) % 7; }
  /** Pure: days {key: dayRecord}, pauses {key:1}, today key → the whole league picture. */
  F.league = function (days, pauses, today) {
    var weeks = {}, cum = {};
    Object.keys(days || {}).forEach(function (k) {
      var w = weekOf(k), p = pointsOf(days[k]); if (!p) return;
      weeks[w] = (weeks[w] || 0) + p;
      var c = cum[w] = cum[w] || [0, 0, 0, 0, 0, 0, 0]; c[dow(k)] += p;
    });
    Object.keys(cum).forEach(function (w) { for (var i = 1; i < 7; i++) cum[w][i] += cum[w][i - 1]; });
    var cw = weekOf(today), keys = Object.keys(weeks).filter(function (w) { return w < cw; }).sort();
    var div = 0, prev = null, hist = [];
    if (keys.length) { // walk every week from the first active one, including empty weeks
      var w = parse(keys[0]), end = parse(cw);
      while (w < end) {
        var wk = key(w), t = weeks[wk] || 0, rest = 0, change = 0;
        for (var j = 0; j < 7; j++) { var dd = new Date(w); dd.setDate(dd.getDate() + j); if (pauses && pauses[key(dd)]) rest++; }
        if (prev !== null) {
          if (t > prev && t >= 50) change = 1;
          else if (t < prev * 0.6 && rest < 4) change = -1; // a mostly-rest week never demotes
        } else if (t >= 50) change = 1;
        div = Math.max(0, Math.min(DIVS.length - 1, div + change));
        hist.push({ wk: wk, total: t, div: div, change: change, rest: rest });
        prev = t; w.setDate(w.getDate() + 7);
      }
    }
    var last = hist.length ? hist[hist.length - 1] : null, d0 = dow(today), best = null;
    hist.forEach(function (x) { if (x.total && (!best || x.total > best.total)) best = x; });
    function pace(wk) { return wk && cum[wk] ? cum[wk][d0] : 0; }
    return {
      div: div, divName: DIVS[div][0], divColor: DIVS[div][1], next: DIVS[div + 1] ? DIVS[div + 1][0] : null,
      week: cw, now: weeks[cw] || 0, day: d0,
      last: last ? { total: last.total, pace: pace(last.wk) } : null,
      best: best ? { total: best.total, pace: pace(best.wk), wk: best.wk } : null,
      target: last ? Math.max(50, last.total + 1) : 50,
      hist: hist.slice(-8)
    };
  };
  F.DIVS = DIVS; F.pointsOf = pointsOf;
  function lg() { var S = st(); return F.league(S.days, S.pauses, E.today()); }
  function gem(color, px) {
    var bg = color === 'aurora' ? 'linear-gradient(135deg,' + PAL.teal + ',' + PAL.peri + ' 45%,' + PAL.violet + ' 70%,' + PAL.rose + ')' : 'linear-gradient(150deg,' + color + ', color-mix(in srgb,' + color + ' 55%, #364564))';
    return '<span class="gem" style="width:' + px + 'px;height:' + px + 'px;background:' + bg + '">' + ic('trophy', Math.round(px * 0.5)) + '</span>';
  }
  function leagueCard(compact) {
    var x = lg(), DAYN = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'][x.day];
    if (compact) {
      var need = Math.max(0, x.target - x.now);
      return '<div class="glass card tap leaguemini" data-go="stats">' + gem(x.divColor, 40) + '<div class="grow"><div style="font-weight:700">' + esc(x.divName) + ' division · ' + x.now + ' pts</div><div class="muted small">' +
        (x.next ? (need ? need + ' more to beat last week and reach ' + esc(x.next) : 'Ahead of last week · on track for ' + esc(x.next)) : (need ? need + ' more to stay at the top' : 'Holding the top division')) + '</div></div>' + ic('chev', 18).replace('<svg', '<svg class="chevr"') + '</div>';
    }
    var rows = [['You · this week', x.now, 'me']];
    if (x.last) rows.push(['Last week by ' + DAYN, x.last.pace, 'ghost', x.last.total]);
    if (x.best && (!x.last || x.best.total !== x.last.total)) rows.push(['Best week by ' + DAYN, x.best.pace, 'ghost best', x.best.total]);
    var max = Math.max.apply(null, rows.map(function (r) { return Math.max(r[1], r[3] || 0); }).concat([x.target, 1]));
    var html = '<div class="kicker">Your league</div><div class="glass card league"><div class="row" style="gap:14px">' + gem(x.divColor, 52) + '<div class="grow"><div style="font-weight:750;font-size:18px">' + esc(x.divName) + ' division</div><div class="muted small">' +
      (x.next ? 'Beat last week (' + (x.last ? x.last.total : 0) + ' pts) to move up to ' + esc(x.next) : 'The top. Beat last week to stay here.') + '</div></div></div>';
    html += '<div class="race">' + rows.map(function (r) {
      return '<div class="lane ' + r[2] + '"><div class="row small"><span class="grow">' + r[0] + '</span><b>' + r[1] + '</b>' + (r[3] != null ? '<span class="muted"> / ' + r[3] + '</span>' : '') + '</div><div class="track">' +
        (r[3] != null ? '<i class="full" style="width:' + (r[3] / max * 100).toFixed(1) + '%"></i>' : '') + '<i style="width:' + (r[1] / max * 100).toFixed(1) + '%"></i>' +
        (r[2] === 'me' ? '<span class="tgt" style="left:' + (x.target / max * 100).toFixed(1) + '%" title="Target"></span>' : '') + '</div></div>';
    }).join('') + '</div>';
    html += '<div class="ladder">' + DIVS.map(function (d, i) { return '<span class="' + (i === x.div ? 'on' : i < x.div ? 'past' : '') + '" style="--c:' + (d[1] === 'aurora' ? PAL.violet : d[1]) + '" title="' + d[0] + '"></span>'; }).join('') + '</div>';
    if (x.hist.length) html += '<div class="lhist">' + x.hist.slice(-6).map(function (w) {
      return '<div><b>' + w.total + '</b><span class="' + (w.change > 0 ? 'up' : w.change < 0 ? 'down' : '') + '">' + (w.change > 0 ? '▲' : w.change < 0 ? '▼' : '–') + '</span><small>' + w.wk.slice(5).replace('-', '/') + '</small></div>';
    }).join('') + '</div>';
    html += '<div class="muted small" style="margin-top:10px">Only you are in this league. 20 points a lesson, 2 a right answer, 1 a review. Each Monday you move up if you beat the week before; a week far below it moves you down, unless it was mostly rest days.</div></div>';
    return html;
  }
  /** On a new week: announce a promotion (and give a chest for it). */
  function checkLeague() {
    var f = fun(), x = lg();
    if (!f.league) { f.league = { wk: x.week, div: x.div }; E.save(); return; }
    if (f.league.wk === x.week) return;
    var up = x.div > f.league.div, down = x.div < f.league.div;
    f.league = { wk: x.week, div: x.div };
    if (up) { earn('promo:' + x.week, true); setTimeout(function () { F.sound('promo'); toast({ icon: 'trophy', title: 'Promoted to ' + x.divName, sub: 'You beat the week before. A chest is waiting on Today.' }); }, 1200); }
    else if (down) toast({ icon: 'trophy', title: 'Back to ' + x.divName, sub: 'A lighter week. Beat it this week to climb again.' });
    E.save();
  }

  /* Reward chests live in rewards.js; these bridges keep older callers working. */
  function earn(k, quiet) { return F.earn ? F.earn(k, quiet) : false; }
  function toast(x) { if (E.Milestones && E.Milestones.toast) E.Milestones.toast(x); else ui.toast(x.title); }
  F.toast = toast;
  function checkChests(quiet) { return F.checkChests ? F.checkChests(quiet) : 0; }

  /* ================= Lesson finished ================= */
  F.finished = function (cur, info) {
    var f = fun(), chips = [];
    F.sound('complete');
    var lesson = cur.kind === 'lesson', flawless = lesson && cur.answered >= 3 && cur.correct === cur.answered;
    if (flawless) { f.flawless = (f.flawless || 0) + 1; chips.push(['star', 'Flawless']); }
    if (lesson && info.prev && info.prev.done && info.acc > info.prev.best + 0.001) chips.push(['target', 'Personal best']);
    if ((cur.bestCombo || 0) >= 5) {
      var rec = cur.bestCombo > (f.bestCombo || 0); if (rec) f.bestCombo = cur.bestCombo;
      chips.push(['flame', (rec && f.bestCombo > 5 ? 'New record · ' : 'Best run · ') + cur.bestCombo + ' in a row']);
    }
    var pts = (lesson ? 20 : 0) + (cur.correct || 0) * 2 + (cur.kind === 'review' ? cur.answered || 0 : 0);
    if (pts) chips.push(['trophy', '+' + pts + ' league pts']);
    var h2 = document.querySelector('#player .done-wrap h2 + p') || document.querySelector('#player .done-wrap h2');
    if (h2 && chips.length) h2.insertAdjacentHTML('afterend', '<div class="donechips">' + chips.map(function (c, i) { return '<span class="dchip" style="animation-delay:' + (0.45 + i * 0.12).toFixed(2) + 's">' + ic(c[0], 15) + esc(c[1]) + '</span>'; }).join('') + '</div>');
    setTimeout(function () { F.confetti(null, lesson ? (flawless ? 1.25 : 1) : 0.55); }, 180);
    E.save();
    setTimeout(function () { checkChests(false); }, 2200); // after any milestone toasts
  };

  /* ================= Unit crown sheet ================= */
  F.crownSheet = function (cid, uid) {
    var m = C()[cid], u = (m.units || []).filter(function (x) { return x.id === uid; })[0]; if (!u) return;
    var p = st().progress[cid] || {}, done = u.lessons.filter(function (l) { return p[l.id] && p[l.id].done; }).length, won = done === u.lessons.length, perfect = u.lessons.filter(function (l) { return p[l.id] && (p[l.id].best || 0) >= 1; }).length;
    var next = u.lessons.filter(function (l) { return !(p[l.id] && p[l.id].done); })[0];
    var html = '<div' + h.accentStyle(m) + ' class="crownsheet"><div class="bigcrown' + (won ? ' won' : '') + '">' + ic('crown', 40) + '</div><h3>' + (won ? 'Crown earned' : 'Unit crown') + '</h3><p class="muted small" style="margin:0 0 12px">' + esc(u.title) + ' · ' + done + ' of ' + u.lessons.length + ' lessons' + (perfect ? ' · ' + perfect + ' flawless' : '') + '</p>' +
      '<div class="crownlist">' + u.lessons.map(function (l) { var d = p[l.id] && p[l.id].done, pf = d && (p[l.id].best || 0) >= 1; return '<div class="' + (d ? 'd' : '') + (pf ? ' pf' : '') + '">' + ic(d ? 'check' : 'star', 15) + '<span class="grow">' + esc(l.title) + '</span>' + (pf ? '<small>flawless</small>' : '') + '</div>'; }).join('') + '</div>' +
      '<p class="muted small" style="margin:12px 0 0">' + (won ? 'This unit earned you a reward chest.' : 'Finish every lesson in this unit to earn the crown and a reward chest.') + '</p>' +
      '<div class="btnrow">' + '<button class="btn" data-a="x">Close</button>' + (next ? '<button class="btn primary" data-a="go">' + ic('play', 16) + 'Next: ' + esc(next.title) + '</button>' : '') + '</div></div>';
    ui.sheet(html, function (el) {
      el.addEventListener('click', function (e) {
        var b = e.target.closest('[data-a]'); if (!b) return; E.haptic('tap'); ui.closeSheet();
        if (b.dataset.a === 'go') setTimeout(function () { E.Player.startLesson(cid, next.id); }, 120);
      });
    });
  };

  /* ================= Course map trail ================= */
  function drawTrail(v) {
    v.querySelectorAll('.path').forEach(function (path) {
      var old = path.querySelector('svg.trail'); if (old) old.remove();
      var pr = path.getBoundingClientRect(); if (!pr.width) return;
      // each link runs from under a lesson's name to just above the next bubble, so it never crosses text
      var pts = [].map.call(path.querySelectorAll('.pnode .node'), function (n) {
        var r = n.getBoundingClientRect(), d = n.querySelector('.disc').getBoundingClientRect(), tag = n.querySelector('.start');
        return { x: d.left - pr.left + d.width / 2, top: (tag ? tag.getBoundingClientRect().top : d.top) - pr.top - 6, bot: r.bottom - pr.top + 4, done: n.classList.contains('done') };
      });
      if (pts.length < 2) return;
      var all = '', lit = '';
      for (var i = 1; i < pts.length; i++) {
        var a = { x: pts[i - 1].x, y: pts[i - 1].bot, done: pts[i - 1].done }, b = { x: pts[i].x, y: pts[i].top }; if (b.y - a.y < 8) continue;
        var dy = (b.y - a.y) / 2, seg = 'M' + a.x.toFixed(1) + ' ' + a.y.toFixed(1) + ' C' + a.x.toFixed(1) + ' ' + (a.y + dy).toFixed(1) + ' ' + b.x.toFixed(1) + ' ' + (b.y - dy).toFixed(1) + ' ' + b.x.toFixed(1) + ' ' + b.y.toFixed(1);
        all += seg; if (a.done) lit += seg;
      }
      var gid = 'tg' + Math.random().toString(36).slice(2, 7);
      path.insertAdjacentHTML('afterbegin', '<svg class="trail t-' + (F.equipped ? F.equipped('trail') : 'dots') + '" width="' + pr.width + '" height="' + path.scrollHeight + '" aria-hidden="true"><defs><linearGradient id="' + gid + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--cacc)"/><stop offset="1" stop-color="#B3A4E8"/></linearGradient></defs>' +
        '<path d="' + all + '" class="dots"/>' + (lit ? '<path d="' + lit + '" class="glowline" stroke="url(#' + gid + ')"/><path d="' + lit + '" class="lit" stroke="url(#' + gid + ')"/>' : '') + '</svg>');
    });
  }
  var bindCourse = BIND.course;
  BIND.course = function (v, cid) {
    bindCourse.apply(this, arguments);
    requestAnimationFrame(function () { drawTrail(v); });
    setTimeout(function () { if (v.isConnected) drawTrail(v); }, 600);
  };
  window.addEventListener('resize', function () { var v = document.querySelector('.view:not(.leave)'); if (v && v.querySelector('.path')) drawTrail(v); });

  /* ================= Today: chest + league row ================= */
  var todayView = VIEWS.today;
  VIEWS.today = function () {
    var html = todayView.apply(this, arguments);
    if (!Object.keys(C()).length) return html;
    var add = (F.todayCards ? F.todayCards() : '') + leagueCard(true);
    var at = html.indexOf('<div class="kicker">This week');
    return at < 0 ? html + add : html.slice(0, at) + add + html.slice(at);
  };
  var todayBind = BIND.today;
  BIND.today = function () { var r = todayBind.apply(this, arguments); checkLeague(); return r; };

  /* ================= Stats: league card ================= */
  var statsView = VIEWS.stats;
  VIEWS.stats = function () {
    var html = statsView.apply(this, arguments), card = leagueCard(false), at = html.indexOf('<div class="kicker">');
    return at < 0 ? html + card : html.slice(0, at) + card + html.slice(at);
  };

  F.SOUNDSETS = SOUNDSETS; F.CONFETTI = CONFETTI; F.weekOf = weekOf; F.dayKey = key; F.parseDay = parse; F.leagueCard = leagueCard; F.ic = ic; F.PAL = PAL; F.gem = gem;
})();
