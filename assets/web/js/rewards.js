/* Engram 2.9: rewards.
   One kind of chest, a big catalog of things to collect (skies, map trails, lesson bubbles, combo flames,
   celebrations, sound sets, app icons, titles), sets that give a bonus chest, shards from duplicates to buy
   exactly what you want, and two useful items: streak shields and double points. */
(function () {
  'use strict';
  var E = window.Engram, L = window.EngramLogic, MD = window.EngramMD, IC = window.ICON, F = E.Fun;
  var esc = MD.esc, ui = E.ui, VIEWS = E.VIEWS, BIND = E.BIND, ACTIONS = E.ACTIONS, PAL = F.PAL, ic = F.ic;
  function st() { return E.state(); }
  function fun() { var S = st(); if (!S.fun) S.fun = {}; return S.fun; }
  function C() { return E.courses(); }
  function motionOff() { return E.motionOff ? E.motionOff() : false; }

  /* ================= Catalog ================= */
  var SKY = { // [top, middle, bottom, glow A, glow B, stars, band]
    noct: null,
    starfield: ['#1B2440', '#121A2E', '#241F3E', 'rgba(134,220,203,.08)', 'rgba(179,164,232,.12)', 1, 0.05],
    ocean: ['#173A4A', '#10263A', '#17304A', 'rgba(168,228,242,.16)', 'rgba(134,220,203,.12)', 0, 0.07],
    aurora: ['#1E3A44', '#152036', '#2E2A50', 'rgba(134,220,203,.22)', 'rgba(179,164,232,.22)', 0, 0.2],
    dusk: ['#2E2C52', '#1E2340', '#3A2F5A', 'rgba(196,187,232,.16)', 'rgba(191,210,255,.12)', 0, 0.1],
    nebula: ['#261F44', '#161A33', '#33264F', 'rgba(179,164,232,.2)', 'rgba(239,168,200,.08)', 1, 0.08],
    mist: ['#2B3A4E', '#1E2A3E', '#2A3348', 'rgba(211,239,247,.10)', 'rgba(163,170,181,.10)', 0, 0.04],
    glacier: ['#23465A', '#182E44', '#1F3550', 'rgba(211,239,247,.16)', 'rgba(168,228,242,.12)', 0, 0.08],
    forest: ['#1B3A38', '#13252E', '#1F2D3A', 'rgba(134,220,203,.14)', 'rgba(154,191,219,.08)', 0, 0.05],
    midnight: ['#121828', '#0C111E', '#171A2E', 'rgba(191,210,255,.06)', 'rgba(179,164,232,.08)', 1, 0.03]
  };
  var FLAMES = {
    aurora: ['#EFA8C8', '#B3A4E8', '#A8E4F2'], aqua: ['#9ABFDB', '#A8E4F2', '#D3EFF7'], teal: ['#5FBFAE', '#86DCCB', '#D3EFF7'],
    violet: ['#8E80C8', '#B3A4E8', '#C4BBE8'], ice: ['#A8E4F2', '#D3EFF7', '#FFFFFF'], peri: ['#9ABFDB', '#BFD2FF', '#F0F4FA'], prism: ['#86DCCB', '#BFD2FF', '#B3A4E8']
  };
  var ICONS = { aurora: ['#86DCCB', '#BFD2FF', '#B3A4E8', '#2A3E56', '#172136'], ocean: ['#A8E4F2', '#86DCCB', '#9ABFDB', '#1E4256', '#10263A'], violet: ['#C4BBE8', '#B3A4E8', '#BFD2FF', '#2E2A50', '#1A1834'],
    ice: ['#D3EFF7', '#F0F4FA', '#A8E4F2', '#2B4458', '#182E44'], mint: ['#86DCCB', '#A8E4F2', '#86DCCB', '#1B3A38', '#13252E'], dusk: ['#BFD2FF', '#C4BBE8', '#B3A4E8', '#3A3560', '#221F40'] };
  function names(o) { var r = {}; Object.keys(o).forEach(function (k) { r[k] = o[k].name; }); return r; }
  var CATS = [
    { id: 'sky', slot: 'sky', name: 'Skies', what: 'The background behind every screen', def: 'noct',
      items: { noct: 'Noctilucent', starfield: 'Starfield', ocean: 'Deep Ocean', aurora: 'Aurora Night', dusk: 'Lavender Dusk', nebula: 'Nebula', mist: 'Moonlit Mist', glacier: 'Glacier', forest: 'Pine Forest', midnight: 'Midnight' } },
    { id: 'trail', slot: 'trail', name: 'Map trails', what: 'The path between lessons on a course map', def: 'dots',
      items: { dots: 'Dotted', comet: 'Comet', lanterns: 'Lanterns', pearls: 'Pearls', constellation: 'Constellation', ribbon: 'Ribbon', stitch: 'Stitches' } },
    { id: 'shape', slot: 'shape', name: 'Lesson bubbles', what: 'The shape of the lesson stops on the map', def: 'circle',
      items: { circle: 'Circle', squircle: 'Squircle', petal: 'Petal', leaf: 'Leaf', pebble: 'Pebble', tile: 'Tile', shield: 'Shield' } },
    { id: 'flame', slot: 'flame', name: 'Combo flames', what: 'The flame next to your run of right answers', def: 'aurora',
      items: { aurora: 'Aurora', aqua: 'Aqua', teal: 'Teal', violet: 'Violet', ice: 'Ice', peri: 'Periwinkle', prism: 'Prism' } },
    { id: 'confetti', slot: 'confetti', name: 'Celebrations', what: 'What falls when you finish a lesson', def: 'classic', items: names(F.CONFETTI) },
    { id: 'sound', slot: 'sound', name: 'Sound sets', what: 'The voice of every chime', def: 'glass', items: names(F.SOUNDSETS) },
    { id: 'icon', slot: 'icon', name: 'App icons', what: 'Engram\'s icon on your home screen', def: 'aurora',
      items: { aurora: 'Aurora', ocean: 'Ocean', violet: 'Violet Night', ice: 'Ice', mint: 'Mint', dusk: 'Dusk' } },
    { id: 'title', slot: 'title', name: 'Titles · spirit', what: 'Shown under your greeting on Today', def: 'curious',
      items: { curious: 'Curious Mind', owl: 'Night Owl', bird: 'Early Bird', unbroken: 'Unbroken', spark: 'Spark', comet: 'Comet', lighthouse: 'Lighthouse', onward: 'Ever Onward', diver: 'Deep Diver', quiet: 'Quiet Genius', lifelong: 'Lifelong Learner', stargazer: 'Stargazer' } },
    { id: 'title2', slot: 'title', name: 'Titles · craft', what: 'Shown under your greeting on Today', def: null,
      items: { scholar: 'Scholar', sage: 'Sage', polymath: 'Polymath', wordsmith: 'Wordsmith', navigator: 'Navigator', alchemist: 'Alchemist', cartographer: 'Cartographer', tinkerer: 'Tinkerer', philosopher: 'Philosopher', pathfinder: 'Pathfinder', lorekeeper: 'Lorekeeper', mapmaker: 'Mapmaker' } }
  ];
  var CAT = {}; CATS.forEach(function (c) { CAT[c.id] = c; });
  var ITEMS = [];
  CATS.forEach(function (c) { Object.keys(c.items).forEach(function (k) { ITEMS.push({ id: c.id + ':' + k, cat: c.id, key: k, name: c.items[k], def: k === c.def }); }); });
  function item(id) { for (var i = 0; i < ITEMS.length; i++) if (ITEMS[i].id === id) return ITEMS[i]; return null; }
  var PRICE = 40, DUPE = 10, MAXSHIELD = 3;
  F.CATALOG = ITEMS; F.CATS = CATS;

  /* ================= Owned / equipped ================= */
  function owned() {
    var f = fun(); if (!f.owned) f.owned = {};
    CATS.forEach(function (c) { if (c.def) f.owned[c.id + ':' + c.def] = 1; });
    return f.owned;
  }
  function equip() {
    var f = fun();
    if (!f.equip) { f.equip = {}; if (f.confetti) f.equip.confetti = 'confetti:' + f.confetti; if (f.soundset) f.equip.sound = 'sound:' + f.soundset; } // 2.8 picks carry over
    return f.equip;
  }
  /** The key equipped in a slot (e.g. 'stardust' for confetti), or that slot's default. */
  F.equipped = function (slot) {
    var id = equip()[slot]; if (id && owned()[id]) return id.split(':')[1];
    var c = CATS.filter(function (x) { return x.slot === slot && x.def; })[0]; return c ? c.def : null;
  };
  function equippedId(slot) { var id = equip()[slot]; if (id && owned()[id]) return id; var c = CATS.filter(function (x) { return x.slot === slot && x.def; })[0]; return c ? c.id + ':' + c.def : null; }
  function setEquip(id) {
    var it = item(id); if (!it || !owned()[id]) return;
    var slot = CAT[it.cat].slot; equip()[slot] = id; E.save(); applyLook();
    if (slot === 'icon') E.Bridge.call('setIcon', { name: it.key });
  }

  /* ================= Applying the look ================= */
  function applyLook() {
    if (!st()) return;
    var root = document.documentElement, bg = document.getElementById('bg');
    ['shape', 'flame'].forEach(function (slot) {
      root.className = root.className.replace(new RegExp('\\b' + slot + '-\\S+', 'g'), '').trim();
      root.classList.add(slot + '-' + F.equipped(slot));
    });
    if (bg) {
      var sk = SKY[F.equipped('sky')];
      if (!sk) { bg.removeAttribute('style'); bg.classList.remove('stars'); }
      else {
        bg.style.background = 'radial-gradient(120% 60% at 0% 0%, ' + sk[3] + ', transparent 60%), radial-gradient(110% 60% at 100% 100%, ' + sk[4] + ', transparent 62%), linear-gradient(172deg, ' + sk[0] + ' 0%, ' + sk[1] + ' 38%, ' + sk[1] + ' 66%, ' + sk[2] + ' 100%)';
        bg.style.setProperty('--band', sk[6]); bg.classList.toggle('stars', !!sk[5]);
      }
    }
  }
  F.applyLook = applyLook;
  F.flameSvg = function () {
    var c = FLAMES[F.equipped('flame')] || FLAMES.aurora;
    return '<svg viewBox="0 0 64 64"><defs><linearGradient id="fgx" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="' + c[0] + '"/><stop offset=".55" stop-color="' + c[1] + '"/><stop offset="1" stop-color="' + c[2] + '"/></linearGradient></defs><path fill="url(#fgx)" d="M32 4c2 9 13 15 13 30a13 13 0 0 1-26 0c0-7 3-11 7-15 0 5 2 8 5 9-1-9 1-17 1-24z"/><path fill="#F0F4FA" opacity=".55" d="M32 34c1 4 6 6 6 12a6 6 0 0 1-12 0c0-4 3-7 6-12z"/></svg>';
  };

  /* ================= Previews ================= */
  function preview(it) {
    var k = it.key;
    if (it.cat === 'sky') { var s = SKY[k] || ['#24354A', '#172136', '#302D4E', 'rgba(134,220,203,.13)', 'rgba(179,164,232,.16)', 0]; return '<span class="pv sky' + (s[5] ? ' stars' : '') + '" style="background:radial-gradient(120% 70% at 0 0,' + s[3].replace(/[\d.]+\)$/, '.5)') + ',transparent 60%),radial-gradient(110% 70% at 100% 100%,' + s[4].replace(/[\d.]+\)$/, '.5)') + ',transparent 62%),linear-gradient(172deg,' + s[0] + ',' + s[1] + ' 50%,' + s[2] + ')"></span>'; }
    if (it.cat === 'trail') return '<span class="pv trailpv"><svg viewBox="0 0 60 40" class="trail t-' + k + '"><path class="dots" d="M8 34 C8 20 52 20 52 6"/><path class="lit" d="M8 34 C8 26 22 22 30 20"/></svg></span>';
    if (it.cat === 'shape') return '<span class="pv shapepv shape-' + k + '"><i></i></span>';
    if (it.cat === 'flame') { var c = FLAMES[k]; return '<span class="pv flamepv' + (k === 'prism' ? ' prism' : '') + '"><svg viewBox="0 0 64 64"><defs><linearGradient id="fp' + k + '" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="' + c[0] + '"/><stop offset=".55" stop-color="' + c[1] + '"/><stop offset="1" stop-color="' + c[2] + '"/></linearGradient></defs><path fill="url(#fp' + k + ')" d="M32 4c2 9 13 15 13 30a13 13 0 0 1-26 0c0-7 3-11 7-15 0 5 2 8 5 9-1-9 1-17 1-24z"/></svg></span>'; }
    if (it.cat === 'confetti') { var cols = { petals: [PAL.rose, PAL.lav, PAL.violet], aurora: [PAL.teal, PAL.aqua, PAL.violet], snow: [PAL.ice, '#fff', PAL.aqua], fireflies: ['#F6E7B0', PAL.ice, '#fff'], bubbles: [PAL.aqua, PAL.peri, PAL.ice] }[k] || [PAL.teal, PAL.peri, PAL.violet];
      return '<span class="pv confpv">' + [0, 1, 2, 3, 4, 5].map(function (i) { return '<i style="background:' + cols[i % 3] + ';left:' + (10 + i * 14) + '%;top:' + (18 + (i * 37) % 55) + '%;transform:rotate(' + i * 40 + 'deg)' + (k === 'bubbles' || k === 'snow' || k === 'fireflies' || k === 'stardust' ? ';border-radius:50%' : '') + '"></i>'; }).join('') + '</span>'; }
    if (it.cat === 'sound') return '<span class="pv soundpv">' + ic('play', 18) + '</span>';
    if (it.cat === 'icon') { var q = ICONS[k]; return '<span class="pv iconpv" style="background:linear-gradient(150deg,' + q[3] + ',' + q[4] + ')"><svg viewBox="0 0 108 108"><circle cx="54" cy="54" r="31" fill="rgba(240,244,250,.08)" stroke="rgba(211,239,247,.25)"/><defs><linearGradient id="ip' + k + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="' + q[0] + '"/><stop offset=".5" stop-color="' + q[1] + '"/><stop offset="1" stop-color="' + q[2] + '"/></linearGradient></defs><path stroke="url(#ip' + k + ')" stroke-width="3" stroke-linecap="round" fill="none" d="M54 54L37 39M54 54L71 35M54 54L77 62M54 54L58 79M54 54L33 68"/><g fill="url(#ip' + k + ')"><circle cx="37" cy="39" r="4"/><circle cx="71" cy="35" r="4"/><circle cx="77" cy="62" r="4"/><circle cx="58" cy="79" r="4"/><circle cx="33" cy="68" r="4"/><circle cx="54" cy="54" r="6"/></g></svg></span>'; }
    return '<span class="pv titlepv">' + ic('star', 16) + '</span>';
  }
  F.preview = function (id) { var it = item(id); return it ? preview(it) : ''; };

  /* ================= Earning chests ================= */
  function chests() { var f = fun(); if (!f.chests) f.chests = { got: {}, pending: 0 }; return f.chests; }
  F.earn = function (k, quiet) {
    var c = chests(); if (c.got[k]) return false;
    c.got[k] = E.today(); c.pending++; E.save();
    if (!quiet) F.toast({ icon: 'gift', title: 'Reward chest earned', sub: 'Open it on the Today screen.' });
    return true;
  };
  function chestKeys() {
    var S = st(), out = [], lessons = 0, cs = C(), f = fun();
    Object.keys(S.days).forEach(function (k) { lessons += S.days[k].lessons || 0; });
    for (var n = 10; n <= lessons; n += 10) out.push('lessons:' + n);
    var sk = L.streak(S.days, E.today(), S.pauses); for (var s = 7; s <= sk; s += 7) out.push('streak:' + s);
    Object.keys(cs).forEach(function (cid) {
      var p = S.progress[cid] || {};
      (cs[cid].units || []).forEach(function (u) { if (u.lessons.length && u.lessons.every(function (l) { return p[l.id] && p[l.id].done; })) out.push('crown:' + cid + ':' + u.id); });
    });
    for (var q = 5; q <= (f.flawless || 0); q += 5) out.push('flawless:' + q);
    var o = owned();
    CATS.forEach(function (c) { if (Object.keys(c.items).every(function (k) { return o[c.id + ':' + k]; })) out.push('set:' + c.id); });
    return out;
  }
  function checkChests(quiet) {
    var c = chests(), f = fun();
    if (!f.chestInit) { chestKeys().forEach(function (k) { c.got[k] = c.got[k] || E.today(); }); c.got.welcome = E.today(); c.pending++; f.chestInit = 1; E.save(); return 0; }
    if (!f.chestInit29) { f.chestInit29 = 1; if (F.earn('update29', true)) {} } // one more to open on the 2.9 update
    var fresh = chestKeys().filter(function (k) { return !c.got[k]; });
    fresh.forEach(function (k) { F.earn(k, true); });
    if (fresh.length && !quiet) {
      var set = fresh.filter(function (k) { return /^set:/.test(k); })[0], crown = fresh.filter(function (k) { return /^crown/.test(k); })[0];
      F.toast({ icon: crown ? 'crown' : 'gift', title: set ? 'Set complete: ' + CAT[set.slice(4)].name : crown ? 'Unit crown earned' : fresh.length > 1 ? fresh.length + ' reward chests earned' : 'Reward chest earned', sub: (set ? 'A bonus chest for finishing the set. ' : '') + 'Open ' + (fresh.length > 1 ? 'them' : 'it') + ' on the Today screen.' });
    }
    return fresh.length;
  }
  F.checkChests = checkChests;

  /* ================= Useful items ================= */
  F.boostLeft = function () { var u = fun().boostUntil || 0; return Math.max(0, u - Date.now()); };
  function useBoost() {
    var f = fun(); if (!(f.boosts > 0)) return;
    f.boosts--; f.boostUntil = Math.max(Date.now(), f.boostUntil || 0) + 15 * 60000; E.save();
    E.haptic('success'); F.sound('promo'); ui.toast('Double points for 15 minutes'); E.refresh();
  }
  ACTIONS.boost = useBoost;
  /** Streak shields cover missed days automatically, when there are enough of them to save the streak. */
  function applyShields() {
    var f = fun(); if (!(f.shields > 0)) return;
    var S = st(), d = F.parseDay(E.today()), miss = [], saved = false;
    for (var i = 1; i <= 8; i++) {
      d.setDate(d.getDate() - 1); var k = F.dayKey(d), r = S.days[k];
      if ((r && (r.lessons || r.reviews || r.answered)) || S.pauses[k]) { saved = true; break; }
      miss.push(k);
    }
    if (!saved || !miss.length || miss.length > f.shields) return;
    if (!L.streak(S.days, F.dayKey(d), S.pauses)) return; // there was no streak to protect
    miss.forEach(function (k) { S.pauses[k] = 1; }); f.shields -= miss.length; E.save();
    setTimeout(function () { F.toast({ icon: 'flame', title: 'Streak shield used', sub: (miss.length > 1 ? miss.length + ' shields covered ' + miss.length + ' missed days' : 'It covered yesterday') + '. Your streak is safe.' }); }, 900);
  }
  F.applyShields = applyShields;
  // double points: right answers and finished lessons count twice while a boost runs
  var answered = F.answered;
  F.answered = function (correct, cur) {
    answered.apply(this, arguments);
    if (cur && F.boostLeft() && cur.kind !== 'practice') { var d = E.day(); d.bonus = (d.bonus || 0) + (correct ? 2 : 0) + (cur.kind === 'review' ? 1 : 0); }
  };
  var finished = F.finished;
  F.finished = function (cur, info) {
    var boosted = F.boostLeft() > 0;
    if (boosted && cur.kind === 'lesson') { var d = E.day(); d.bonus = (d.bonus || 0) + 20; }
    finished.apply(this, arguments);
    if (boosted) document.querySelectorAll('#player .dchip').forEach(function (c) { var m = /\+(\d+) league pts/.exec(c.textContent); if (m) c.lastChild.textContent = '+' + (2 * m[1]) + ' league pts · 2×'; });
  };

  /* ================= Opening a chest ================= */
  function draw() {
    var f = fun(), r = Math.random();
    if (r < 0.13) return (f.shields || 0) < MAXSHIELD ? { kind: 'shield' } : { kind: 'boost' };
    if (r < 0.26) return { kind: 'boost' };
    var pool = ITEMS.filter(function (x) { return !x.def; }), pick = pool[Math.floor(Math.random() * pool.length)];
    return owned()[pick.id] ? { kind: 'dupe', item: pick } : { kind: 'item', item: pick };
  }
  function grant(rw) {
    var f = fun();
    if (rw.kind === 'shield') f.shields = Math.min(MAXSHIELD, (f.shields || 0) + 1);
    else if (rw.kind === 'boost') f.boosts = (f.boosts || 0) + 1;
    else if (rw.kind === 'dupe') f.shards = (f.shards || 0) + DUPE;
    else owned()[rw.item.id] = 1;
    var c = chests(); (c.log = c.log || []).push({ day: E.today(), k: rw.kind, id: rw.item ? rw.item.id : '' }); if (c.log.length > 80) c.log = c.log.slice(-80);
    E.save();
  }
  function rewardHtml(rw) {
    if (rw.kind === 'shield') return { pv: '<span class="pv bigpv shieldpv">' + IC.flame + '</span>', kicker: 'Useful', name: 'Streak shield', desc: 'Covers a missed day automatically, so your streak survives. You have ' + fun().shields + ' of ' + MAXSHIELD + '.' };
    if (rw.kind === 'boost') return { pv: '<span class="pv bigpv boostpv"><b>2×</b></span>', kicker: 'Useful', name: 'Double points', desc: '15 minutes of double league points. Use it whenever you like from Today or the Collection.' };
    var it = rw.item, cat = CAT[it.cat];
    if (rw.kind === 'dupe') return { pv: preview(it).replace('class="pv', 'class="pv bigpv'), kicker: cat.name + ' · already yours', name: it.name, desc: 'Turned into ' + DUPE + ' shards. You have ' + (fun().shards || 0) + '; ' + PRICE + ' buy anything in the Collection.' };
    return { pv: preview(it).replace('class="pv', 'class="pv bigpv'), kicker: 'New · ' + cat.name, name: it.name, desc: cat.what + '.' };
  }
  function chestSvg() {
    return '<svg class="chestsvg" viewBox="0 0 160 140" aria-hidden="true"><defs>' +
      '<linearGradient id="cbody" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#BFD2FF"/><stop offset=".55" stop-color="#B3A4E8"/><stop offset="1" stop-color="#8E80C8"/></linearGradient>' +
      '<linearGradient id="clid" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D3EFF7"/><stop offset=".6" stop-color="#BFD2FF"/><stop offset="1" stop-color="#B3A4E8"/></linearGradient>' +
      '<linearGradient id="cband" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#86DCCB"/><stop offset=".5" stop-color="#A8E4F2"/><stop offset="1" stop-color="#86DCCB"/></linearGradient>' +
      '<radialGradient id="cglow"><stop offset="0" stop-color="#F0F4FA" stop-opacity=".95"/><stop offset=".4" stop-color="#A8E4F2" stop-opacity=".55"/><stop offset="1" stop-color="#B3A4E8" stop-opacity="0"/></radialGradient></defs>' +
      '<g class="rays">' + [0, 30, 60, 90, 120, 150].map(function (a) { return '<rect x="78" y="-14" width="4" height="76" rx="2" fill="#D3EFF7" opacity=".5" transform="rotate(' + (a - 75) + ' 80 62)"/>'; }).join('') + '</g>' +
      '<circle class="glow" cx="80" cy="62" r="58" fill="url(#cglow)"/>' +
      '<ellipse class="shadow" cx="80" cy="126" rx="48" ry="6" fill="#0A1020" opacity=".35"/>' +
      '<g class="body"><rect x="28" y="62" width="104" height="58" rx="10" fill="url(#cbody)"/><rect x="28" y="80" width="104" height="8" fill="url(#cband)" opacity=".75"/><rect x="72" y="72" width="16" height="22" rx="4" fill="#F0F4FA"/><circle cx="80" cy="83" r="3" fill="#17263E" opacity=".6"/></g>' +
      '<g class="lid"><path d="M28 64 V52 a20 20 0 0 1 20-20 H112 a20 20 0 0 1 20 20 V64 Z" fill="url(#clid)"/><rect x="28" y="57" width="104" height="7" fill="url(#cband)" opacity=".7"/></g>' +
      '<g class="sparks">' + [[34, 40], [126, 44], [24, 92], [138, 96], [58, 22], [104, 20]].map(function (p, i) { return '<path d="M' + p[0] + ' ' + (p[1] - 5) + 'l1.6 3.4 3.4 1.6-3.4 1.6-1.6 3.4-1.6-3.4-3.4-1.6 3.4-1.6z" fill="#F0F4FA" style="animation-delay:' + (i * 0.35) + 's"/>'; }).join('') + '</g></svg>';
  }
  F.chestSvg = chestSvg;
  ACTIONS.chest = function () {
    var c = chests(); if (!c.pending) { ui.toast('No chests to open yet'); return; }
    var opened = false;
    ui.sheet('<div class="chestwrap"><div class="chestbox drop">' + chestSvg() + '</div><div class="chestmsg"><h3>Reward chest</h3><p class="muted small">' + (c.pending > 1 ? c.pending + ' waiting. ' : '') + 'Tap the chest to open it.</p></div><div class="btnrow"><button class="btn primary" data-a="open">' + ic('gift', 18) + 'Open</button></div></div>', function (el) {
      var box = el.querySelector('.chestbox'), msg = el.querySelector('.chestmsg'), row = el.querySelector('.btnrow');
      function open() {
        if (opened) return; opened = true; E.haptic('tick');
        box.classList.remove('drop'); box.classList.add('charge');
        var t1 = setTimeout(function () { E.haptic('tick'); }, 260), t2 = setTimeout(function () { E.haptic('tick'); }, 520);
        setTimeout(function () {
          box.classList.remove('charge'); box.classList.add('open'); E.haptic('success'); F.sound('chest');
          var rw = draw(); grant(rw); var cc = chests(); cc.pending = Math.max(0, cc.pending - 1); E.save();
          F.confetti('stardust', 0.7);
          var r = rewardHtml(rw);
          msg.innerHTML = '<div class="rewardcard">' + r.pv + '<div class="kicker" style="margin:10px 0 2px">' + esc(r.kicker) + '</div><h3>' + esc(r.name) + '</h3><p class="muted small">' + esc(r.desc) + '</p></div>';
          msg.classList.add('reveal');
          var btns = '';
          if (rw.kind === 'item') btns = (/^(confetti|sound)$/.test(rw.item.cat) ? '<button class="btn" data-a="try">' + ic('play', 16) + 'Preview</button>' : '') + '<button class="btn primary" data-a="use">Use it</button>';
          else if (rw.kind === 'boost') btns = '<button class="btn" data-a="keep">Save it</button><button class="btn primary" data-a="boost">Use now</button>';
          else btns = '<button class="btn primary" data-a="done">Nice</button>';
          row.innerHTML = btns;
          if (cc.pending) row.insertAdjacentHTML('afterend', '<button class="btn ghost block small" data-a="next" style="margin-top:10px">Open the next one · ' + cc.pending + ' left</button>');
          row.insertAdjacentHTML('afterend', '<button class="btn ghost block small" data-a="book" style="margin-top:6px">See your collection</button>');
          el.onclick = function (e) {
            var b = e.target.closest('[data-a]'); if (!b) return; E.haptic('tap'); var a = b.dataset.a;
            if (a === 'try') { if (rw.item.cat === 'confetti') F.confetti(rw.item.key); else F.sound('complete', 0, rw.item.key); return; }
            if (a === 'use') { setEquip(rw.item.id); ui.closeSheet(); ui.toast(rw.item.name + ' is on'); E.refresh(); return; }
            if (a === 'boost') { ui.closeSheet(); useBoost(); return; }
            if (a === 'next') { ui.closeSheet(); setTimeout(ACTIONS.chest, 380); return; }
            if (a === 'book') { ui.closeSheet(); setTimeout(function () { E.go('collection'); }, 200); return; }
            ui.closeSheet(); E.refresh();
          };
          checkChests(false); // a finished set gives a bonus chest
        }, motionOff() ? 0 : 780);
        void t1; void t2;
      }
      box.onclick = open;
      row.onclick = function (e) { if (e.target.closest('[data-a=open]')) open(); };
    });
  };

  /* ================= Collection book ================= */
  VIEWS.collection = function () {
    var f = fun(), o = owned(), total = ITEMS.length, have = ITEMS.filter(function (x) { return o[x.id]; }).length, eq = equip();
    var html = '<div class="hdr"><button class="iconbtn" data-back aria-label="Back">' + IC.back + '</button><h1>Collection</h1></div>';
    html += '<div class="glass card collsum"><div class="row" style="gap:14px"><div class="chestmini">' + chestSvg() + '</div><div class="grow"><div style="font-weight:750;font-size:18px">' + have + ' of ' + total + ' collected</div><div class="bar" style="margin:8px 0 6px"><i style="width:' + (have / total * 100).toFixed(1) + '%"></i></div><div class="muted small">Every chest holds one thing. Finish a set for a bonus chest.</div></div></div>' +
      '<div class="inv"><div><b>' + (f.shards || 0) + '</b><span>shards</span></div><div><b>' + (f.shields || 0) + '/' + MAXSHIELD + '</b><span>streak shields</span></div><div><b>' + (f.boosts || 0) + '</b><span>double points</span></div></div>' +
      ((f.boosts > 0) ? '<button class="btn primary block small" data-act="boost" style="margin-top:12px">' + (F.boostLeft() ? 'Add 15 more minutes of double points' : 'Use double points · 15 min') + '</button>' : '') +
      (chests().pending ? '<button class="btn block small" data-act="chest" style="margin-top:8px">' + ic('gift', 16) + 'Open ' + chests().pending + ' chest' + (chests().pending > 1 ? 's' : '') + '</button>' : '') + '</div>';
    CATS.forEach(function (c) {
      var its = ITEMS.filter(function (x) { return x.cat === c.id; }), got = its.filter(function (x) { return o[x.id]; }).length, done = got === its.length;
      html += '<div class="kicker row" style="justify-content:space-between"><span>' + esc(c.name) + '</span><span class="setprog' + (done ? ' done' : '') + '">' + (done ? ic('check', 13) + 'Set complete' : got + ' / ' + its.length) + '</span></div><div class="glass card collcard"><div class="muted small" style="margin-bottom:10px">' + esc(c.what) + (done ? '' : ' · complete the set for a bonus chest') + '</div><div class="collgrid">' +
        its.map(function (it) {
          var mine = o[it.id], on = mine && (eq[c.slot] ? eq[c.slot] === it.id : it.def);
          return '<button class="citem' + (mine ? '' : ' locked') + (on ? ' on' : '') + '" data-item="' + esc(it.id) + '">' + preview(it) + '<span class="cname">' + esc(it.name) + '</span>' + (on ? '<span class="cbadge">' + ic('check', 11) + '</span>' : mine ? '' : '<span class="cbadge lock">' + ic('lock', 11) + '</span>') + '</button>';
        }).join('') + '</div></div>';
    });
    html += '<div class="muted small" style="margin:14px 4px 0">Chests come from every 10 lessons, each unit crown, every 7-day streak, every 5 flawless lessons, league promotions, daily quests, mastery levels, welcome-back sessions and finished sets. A duplicate becomes ' + DUPE + ' shards; ' + PRICE + ' shards buy any locked item.</div>';
    return html;
  };
  BIND.collection = function (v) {
    v.addEventListener('click', function (e) {
      var b = e.target.closest('[data-item]'); if (!b) return;
      var id = b.dataset.item, it = item(id), f = fun();
      if (owned()[id]) {
        E.haptic('tick'); setEquip(id);
        if (it.cat === 'confetti') F.confetti(it.key, 0.7); else if (it.cat === 'sound') F.sound('complete', 0, it.key);
        if (it.cat === 'icon') ui.toast('App icon changed · your launcher may take a moment');
        E.refresh(); return;
      }
      E.haptic('tap');
      ui.sheet('<div class="center">' + preview(it).replace('class="pv', 'class="pv bigpv') + '<h3 style="margin-top:12px">' + esc(it.name) + '</h3><p class="muted small">' + esc(CAT[it.cat].name) + ' · ' + esc(CAT[it.cat].what) + '</p>' +
        '<p class="small" style="margin:10px 0 0">' + ((f.shards || 0) >= PRICE ? 'Buy it now for ' + PRICE + ' shards (you have ' + f.shards + ').' : 'Locked. Win it from a chest, or collect ' + PRICE + ' shards (you have ' + (f.shards || 0) + ').') + '</p>' +
        '<div class="btnrow"><button class="btn" data-a="x">Close</button>' + ((f.shards || 0) >= PRICE ? '<button class="btn primary" data-a="buy">Buy · ' + PRICE + ' shards</button>' : '') + '</div></div>', function (el) {
        el.addEventListener('click', function (ev) {
          var a = ev.target.closest('[data-a]'); if (!a) return; ui.closeSheet();
          if (a.dataset.a === 'buy') { f.shards -= PRICE; owned()[id] = 1; E.save(); E.haptic('success'); F.sound('chest'); setEquip(id); checkChests(false); ui.toast(it.name + ' is yours'); E.refresh(); }
        });
      });
    });
  };

  /* ================= Today cards + title ================= */
  F.todayCards = function () {
    if (!fun().chestInit || !fun().chestInit29) checkChests(true);
    applyShields();
    var c = chests(), f = fun(), html = '', left = F.boostLeft();
    if (c.pending) html += '<div class="glass card tap chestcard" data-act="chest"><div class="chestmini">' + chestSvg() + '</div><div class="grow"><div style="font-weight:700">' + (c.pending > 1 ? c.pending + ' reward chests' : 'Reward chest') + ' ready</div><div class="muted small">Tap to open · ' + (ITEMS.length - ITEMS.filter(function (x) { return owned()[x.id]; }).length) + ' things left to collect</div></div>' + ic('chev', 18).replace('<svg', '<svg class="chevr"') + '</div>';
    if (left) html += '<div class="glass card boostcard"><span class="pv boostpv"><b>2×</b></span><div class="grow"><div style="font-weight:700">Double points</div><div class="muted small">' + Math.ceil(left / 60000) + ' min left · right answers and lessons count twice</div></div></div>';
    return html;
  };
  var todayView = VIEWS.today;
  VIEWS.today = function () {
    var html = todayView.apply(this, arguments);
    var tid = equippedId('title'), t = tid && item(tid);
    if (t && Object.keys(C()).length) html = html.replace('</h1>', '</h1><button class="titlechip" data-go="collection">' + ic('star', 12) + esc(t.name) + '</button>');
    return html;
  };

  /* ================= Settings: sound & celebration ================= */
  var settingsView = VIEWS.settings;
  VIEWS.settings = function () {
    var html = settingsView.apply(this, arguments), s = st().settings, f = fun();
    var card = '<div class="kicker">Sound & celebration</div><div class="glass card">' +
      '<div class="set"><div class="t"><div>Sounds</div><div>Soft chimes for answers and finished lessons</div></div><button class="toggle' + (s.sounds ? ' on' : '') + '" role="switch" aria-checked="' + !!s.sounds + '" data-tog="sounds" aria-label="Sounds"></button></div>' +
      (s.sounds ? '<div class="set"><div class="t"><div>Volume</div></div><div class="seg">' + [[0.5, 'Soft'], [1, 'Normal']].map(function (v) { return '<button data-set="soundLevel" data-v="' + v[0] + '" class="' + ((s.soundLevel || 0.5) === v[0] ? 'on' : '') + '">' + v[1] + '</button>'; }).join('') + '</div></div>' : '') +
      '<button class="set" style="width:100%;text-align:left" data-go="collection">' + ic('gift', 22).replace('flex:none', 'flex:none;color:var(--text2)') + '<div class="t"><div>Collection</div><div>Skies, map trails, bubbles, flames, celebrations, sounds, icons and titles · ' + ITEMS.filter(function (x) { return owned()[x.id]; }).length + ' of ' + ITEMS.length + '</div></div></button></div>';
    var at = html.indexOf('<div class="kicker">Goals');
    return at < 0 ? html + card : html.slice(0, at) + card + html.slice(at);
  };

  applyLook();
  var refresh = E.refresh;
  if (refresh) E.refresh = function () { var r = refresh.apply(this, arguments); applyLook(); return r; };
})();
