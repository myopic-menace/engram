/* Engram 2.10: Library layouts.
   classic (folders + rows), cards (2-column covers), shelf (continue hero + rows per folder),
   compact (dense list with search and sort), journey (unit-by-unit progress per course). */
(function () {
  'use strict';
  var E = window.Engram, MD = window.EngramMD, IC = window.ICON;
  var esc = MD.esc, ui = E.ui, VIEWS = E.VIEWS, BIND = E.BIND, h = E.h;
  var VIEWSET = [['classic', 'List', 'Folders with a row per course'], ['cards', 'Cards', 'Two big covers per row'], ['shelf', 'Shelf', 'Continue up top, a shelf per folder'],
    ['compact', 'Compact', 'Dense list with search and sort'], ['journey', 'Journey', 'Every unit of every course at a glance']];
  function st() { return E.state(); }
  function set() { return st().settings; }
  function C() { return E.courses(); }
  function ic(name, px) { return IC[name].replace('<svg', '<svg style="width:' + px + 'px;height:' + px + 'px;flex:none"'); }
  function mode() { var m = set().libView; return VIEWSET.some(function (v) { return v[0] === m; }) ? m : 'classic'; }
  function acc(m) { return E.safeAccent ? E.safeAccent(m.accent || '#BFD2FF') : (m.accent || '#BFD2FF'); }

  /* ---------- per-course facts ---------- */
  function lastStudied(cid) {
    var p = st().progress[cid] || {}, t = 0;
    Object.keys(p).forEach(function (k) { var d = p[k] && (p[k].last || p[k].done); if (typeof d === 'number' && d > t) t = d; });
    return t || ((st().meta[cid] || {}).added || 0) / 1000;
  }
  function info(cid) {
    var m = C()[cid], pr = h.courseProgress(cid), nx = E.nextLesson(cid), p = st().progress[cid] || {};
    var units = (m.units || []).map(function (u) { var d = u.lessons.filter(function (l) { return p[l.id] && p[l.id].done; }).length; return { id: u.id, title: u.title, done: d, total: u.lessons.length }; });
    var ui2 = nx ? units.map(function (u) { return u.id; }).indexOf(nx.unit.id) : units.length - 1;
    return { cid: cid, m: m, pr: pr, nx: nx, due: E.dueCount(cid), units: units, unitAt: ui2 + 1, last: lastStudied(cid), folder: (st().meta[cid] || {}).folder, mastery: E.Fun && E.Fun.masteryLevel ? E.Fun.masteryLevel(cid) : 0 };
  }
  function ring(pct, px, color) {
    return '<span class="lring" style="--p:' + Math.round(pct * 100) + ';--rc:' + color + ';width:' + px + 'px;height:' + px + 'px"><b>' + Math.round(pct * 100) + '<small>%</small></b></span>';
  }
  function cover(x, big) {
    var a = acc(x.m);
    return '<div class="lcover' + (big ? ' big' : '') + '" style="--ca:' + a + '"><span class="lglyph">' + h.courseIcon(x.m) + '</span></div>';
  }
  function folderName(fid) { var f = st().folders.filter(function (x) { return x.id === fid; })[0]; return f ? f.name : ''; }
  function liveIds() { return Object.keys(C()).filter(function (id) { return E.isLive(id) && !C()[id].deck; }); }
  function archivedIds() { return Object.keys(C()).filter(function (id) { return !E.isLive(id) && !C()[id].deck; }); }
  /** The chosen filter, or everything when its folder is gone or its group is empty (its chip isn't shown then). */
  function filter() {
    var f = set().libFolder || 'all';
    if (f === '_arch') return archivedIds().length ? f : 'all';
    if (f === '_') return st().folders.length && liveIds().some(function (id) { return !folderName((st().meta[id] || {}).folder); }) ? f : 'all';
    return folderName(f) ? f : 'all';
  }
  function filtered() {
    var f = filter();
    if (f === '_arch') return archivedIds();
    return liveIds().filter(function (id) { var fo = (st().meta[id] || {}).folder; if (f === 'all') return true; if (f === '_') return !fo || !folderName(fo); return fo === f; });
  }
  function header() {
    return '<div class="hdr"><h1>Library</h1><button class="iconbtn" data-libview aria-label="Change layout">' + IC.grid + '</button><button class="iconbtn" data-act="newfolder" aria-label="New folder">' + IC.folderPlus + '</button><button class="iconbtn" data-act="import" aria-label="Import course" style="background:var(--acc);color:var(--ink);border:0">' + IC.plus + '</button></div>';
  }
  function chips() {
    var f = filter(), S = st(), has_ = liveIds().some(function (id) { var fo = (S.meta[id] || {}).folder; return !fo || !folderName(fo); });
    var list = [['all', 'All', liveIds().length]].concat(S.folders.map(function (x) { return [x.id, x.name, liveIds().filter(function (id) { return (S.meta[id] || {}).folder === x.id; }).length]; }));
    if (has_ && S.folders.length) list.push(['_', 'Unfiled', liveIds().filter(function (id) { var fo = (S.meta[id] || {}).folder; return !fo || !folderName(fo); }).length]);
    if (archivedIds().length) list.push(['_arch', 'Archived', archivedIds().length]);
    return '<div class="lchips">' + list.map(function (c) { return '<button class="chip' + (f === c[0] ? ' on' : '') + '" data-libf="' + esc(c[0]) + '">' + esc(c[1]) + '<span>' + c[2] + '</span></button>'; }).join('') + '</div>';
  }
  function dueChip(x) { return x.due ? '<button class="ldue" data-review="' + esc(x.cid) + '">' + ic('review', 12) + x.due + ' due</button>' : ''; }
  function menuBtn(cid) { return '<button class="lmore" data-cmenu="' + esc(cid) + '" aria-label="Course options">' + IC.more + '</button>'; }
  function empty() { return '<div class="glass card empty">' + IC.library + '<div style="font-weight:650;color:var(--text);margin-bottom:6px">Nothing here</div><div class="small">Move a course here from its ⋯ menu, or tap + to import one.</div></div>'; }
  function byRecent(a, b) { return b.last - a.last; }

  /* ---------- Cards ---------- */
  function cards() {
    var xs = filtered().map(info).sort(byRecent);
    var html = header() + chips();
    if (!xs.length) return html + empty();
    return html + '<div class="lgrid">' + xs.map(function (x) {
      var done = x.pr.total && x.pr.done === x.pr.total;
      return '<div class="glass lcard tap" data-course="' + esc(x.cid) + '" style="--ca:' + acc(x.m) + '">' + cover(x) + '<div class="lring-at">' + ring(x.pr.pct, 40, acc(x.m)) + '</div>' + menuBtn(x.cid) +
        '<div class="lbody"><div class="ltitle">' + esc(x.m.title) + '</div><div class="muted small">' + (done ? 'Complete' + (x.mastery ? ' · mastery ' + ['', 'I', 'II', 'III'][x.mastery] : '') : x.units.length > 1 ? 'Unit ' + x.unitAt + ' of ' + x.units.length : x.pr.done + ' of ' + x.pr.total + ' lessons') + '</div>' + dueChip(x) + '</div></div>';
    }).join('') + '</div>';
  }

  /* ---------- Shelf ---------- */
  function shelf() {
    var S = st(), xs = liveIds().map(info), html = header();
    if (!xs.length && !archivedIds().length) return html + empty();
    var lead = xs.filter(function (x) { return x.cid === S.lastCourse && x.nx; })[0] || xs.filter(function (x) { return x.nx; }).sort(byRecent)[0];
    if (lead) {
      html += '<div class="glass lhero" style="--ca:' + acc(lead.m) + '" data-course="' + esc(lead.cid) + '">' + cover(lead, true) +
        '<div class="lhero-b"><div class="kicker" style="margin:0 0 4px">Pick up where you left off</div><div class="muted small ellipsis">' + esc(lead.m.title) + ' · ' + esc(lead.nx.unit.title) + '</div><div class="lhero-t">' + esc(lead.nx.lesson.title) + '</div>' +
        '<div class="bar" style="margin:10px 0 12px"><i style="width:' + Math.round(lead.pr.pct * 100) + '%"></i></div><button class="btn primary block" data-play="' + esc(lead.cid + '|' + lead.nx.lesson.id) + '">' + ic('play', 16) + 'Continue' + (lead.nx.lesson.minutes ? ' · ' + lead.nx.lesson.minutes + ' min' : '') + '</button></div></div>';
    }
    var due = xs.filter(function (x) { return x.due; }).sort(function (a, b) { return b.due - a.due; });
    if (due.length) html += '<div class="kicker">Due for review</div><div class="lduerow">' + due.map(function (x) { return '<button class="glass ldueitem" data-review="' + esc(x.cid) + '" style="--ca:' + acc(x.m) + '"><span class="lmini">' + h.courseIcon(x.m) + '</span><span><b>' + x.due + '</b><small>' + esc(x.m.title) + '</small></span></button>'; }).join('') + '</div>';
    function row(name, list) {
      if (!list.length) return '';
      return '<div class="kicker">' + esc(name) + '<span class="kcount">' + list.length + '</span></div><div class="lshelf">' + list.sort(byRecent).map(function (x) {
        return '<div class="glass lspine tap" data-course="' + esc(x.cid) + '" style="--ca:' + acc(x.m) + '">' + cover(x) + menuBtn(x.cid) + '<div class="lbody"><div class="ltitle">' + esc(x.m.title) + '</div><div class="muted small">' + Math.round(x.pr.pct * 100) + '% · ' + x.pr.done + '/' + x.pr.total + '</div><div class="bar"><i style="width:' + Math.round(x.pr.pct * 100) + '%"></i></div></div></div>';
      }).join('') + '</div>';
    }
    S.folders.forEach(function (f) { html += row(f.name, xs.filter(function (x) { return x.folder === f.id; })); });
    html += row(S.folders.length ? 'Unfiled' : 'All courses', xs.filter(function (x) { return !x.folder || !folderName(x.folder); }));
    html += row('Archived', archivedIds().map(info));
    return html;
  }

  /* ---------- Compact ---------- */
  function compact() {
    var sort = set().libSort || 'recent', xs = filtered().map(info), html = header();
    xs.sort(sort === 'az' ? function (a, b) { return a.m.title.localeCompare(b.m.title); } : sort === 'progress' ? function (a, b) { return b.pr.pct - a.pr.pct; } : sort === 'due' ? function (a, b) { return b.due - a.due; } : byRecent);
    html += '<div class="lsearch glass">' + ic('search', 18) + '<input type="search" placeholder="Search your courses" data-lsearch></div>' + chips() +
      '<div class="seg lsort">' + [['recent', 'Recent'], ['due', 'Due'], ['progress', 'Progress'], ['az', 'A–Z']].map(function (s) { return '<button data-lsort="' + s[0] + '" class="' + (sort === s[0] ? 'on' : '') + '">' + s[1] + '</button>'; }).join('') + '</div>';
    if (!xs.length) return html + empty();
    return html + '<div class="glass card llist">' + xs.map(function (x) {
      var done = x.pr.total && x.pr.done === x.pr.total;
      return '<div class="lrow tap" data-course="' + esc(x.cid) + '" data-name="' + esc(x.m.title.toLowerCase()) + '">' + ring(x.pr.pct, 44, acc(x.m)) + '<div class="grow" style="min-width:0"><div class="ltitle ellipsis">' + esc(x.m.title) + '</div><div class="muted small ellipsis">' +
        (done ? 'Complete' : x.nx ? 'Next: ' + esc(x.nx.lesson.title) + (x.nx.lesson.minutes ? ' · ' + x.nx.lesson.minutes + ' min' : '') : '') + (x.folder && folderName(x.folder) && filter() === 'all' ? ' · ' + esc(folderName(x.folder)) : '') + '</div></div>' + dueChip(x) + menuBtn(x.cid) + '</div>';
    }).join('') + '</div><div class="muted small lnone" hidden style="text-align:center;margin-top:12px">No course matches</div>';
  }

  /* ---------- Journey ---------- */
  function journey() {
    var xs = filtered().map(info).sort(byRecent), html = header() + chips();
    if (!xs.length) return html + empty();
    return html + xs.map(function (x) {
      var a = acc(x.m), done = x.pr.total && x.pr.done === x.pr.total;
      return '<div class="glass ljour" style="--ca:' + a + '"><div class="row tap" data-course="' + esc(x.cid) + '" style="gap:12px"><div class="cicon">' + h.courseIcon(x.m) + '</div><div class="grow" style="min-width:0"><div class="ltitle ellipsis">' + esc(x.m.title) + '</div><div class="muted small">' +
        x.units.filter(function (u) { return u.total && u.done === u.total; }).length + ' of ' + x.units.length + ' crowns · ' + Math.round(x.pr.pct * 100) + '%' + (x.mastery ? ' · mastery ' + ['', 'I', 'II', 'III'][x.mastery] : '') + '</div></div>' + dueChip(x) + menuBtn(x.cid) + '</div>' +
        '<div class="lunits">' + x.units.map(function (u, i) {
          var full = u.total && u.done === u.total, here = x.nx && i + 1 === x.unitAt;
          return '<div class="lunit' + (full ? ' full' : '') + (here ? ' here' : '') + '" title="' + esc(u.title) + '"><i style="height:' + (u.total ? u.done / u.total * 100 : 0).toFixed(0) + '%"></i>' + (full ? ic('crown', 11) : '') + '</div>';
        }).join('') + '</div>' +
        (x.nx ? '<div class="ljnext"><div class="grow" style="min-width:0"><div class="muted small ellipsis">Next · ' + esc(x.nx.unit.title) + '</div><div class="ellipsis" style="font-weight:650">' + esc(x.nx.lesson.title) + '</div></div><button class="btn primary small" data-play="' + esc(x.cid + '|' + x.nx.lesson.id) + '">' + ic('play', 14) + 'Start</button></div>' :
          '<div class="ljnext"><div class="grow muted small">' + (done ? 'Every lesson done' + (x.mastery < 3 ? ' · mastery runs are open on the course page' : '') : '') + '</div></div>') + '</div>';
    }).join('');
  }

  /* ---------- wiring ---------- */
  var classic = VIEWS.library;
  VIEWS.library = function () {
    var m = mode();
    if (!Object.keys(C()).length || m === 'classic') return classic.apply(this, arguments).replace('<button class="iconbtn" data-act="newfolder"', '<button class="iconbtn" data-libview aria-label="Change layout">' + IC.grid + '</button><button class="iconbtn" data-act="newfolder"');
    return m === 'cards' ? cards() : m === 'shelf' ? shelf() : m === 'compact' ? compact() : journey();
  };
  var bind = BIND.library;
  BIND.library = function (v) {
    var r = bind.apply(this, arguments);
    v.addEventListener('click', function (e) {
      var t;
      if ((t = e.target.closest('[data-libview]'))) {
        e.stopPropagation(); E.haptic('tap');
        ui.menu('Library layout', VIEWSET.map(function (x) { return { label: x[1] + ' · ' + x[2], icon: x[0] === 'classic' ? 'library' : 'grid', sel: mode() === x[0], go: function () { set().libView = x[0]; E.save(); E.refresh(); } }; }));
        return;
      }
      if ((t = e.target.closest('[data-play]'))) { e.stopPropagation(); E.haptic('tap'); var pp = t.dataset.play.split('|'); E.Player.startLesson(pp[0], pp[1]); return; }
      if ((t = e.target.closest('[data-review]'))) { e.stopPropagation(); E.haptic('tap'); E.Player.startReview(t.dataset.review || null); return; }
      if ((t = e.target.closest('[data-libf]'))) { e.stopPropagation(); E.haptic('tick'); set().libFolder = t.dataset.libf; E.save(); E.refresh(); return; }
      if ((t = e.target.closest('[data-lsort]'))) { e.stopPropagation(); E.haptic('tick'); set().libSort = t.dataset.lsort; E.save(); E.refresh(); return; }
    }, true);
    var inp = v.querySelector('[data-lsearch]');
    if (inp) inp.addEventListener('input', function () {
      var q = inp.value.trim().toLowerCase(), any = false;
      v.querySelectorAll('.lrow').forEach(function (r) { var hit = !q || r.dataset.name.indexOf(q) >= 0; r.hidden = !hit; if (hit) any = true; });
      var none = v.querySelector('.lnone'); if (none) none.hidden = any;
    });
    return r;
  };
})();
