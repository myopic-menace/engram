/* Engram markdown subset → safe HTML, with $math$ via KaTeX and Obsidian-style callouts. */
(function (root) {
  'use strict';
  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }
  function math(tex, display) {
    var k = root.katex;
    if (!k) return '<code>' + esc(tex) + '</code>';
    try { return k.renderToString(tex, { displayMode: !!display, throwOnError: false, output: 'html', strict: 'ignore' }); }
    catch (e) { return '<code>' + esc(tex) + '</code>'; }
  }
  function safeUrl(u, base) {
    u = String(u || '').trim();
    if (/^(https?:|javascript:|file:|\/\/)/i.test(u)) return null; // offline-only, course-relative assets
    if (/^data:image\//i.test(u)) return u;
    u = u.replace(/^\.?\//, '');
    if (u.split('/').indexOf('..') >= 0) return null;
    return (base || '') + u.split('/').map(encodeURIComponent).join('/');
  }

  // Inline: protect math and code first, then emphasis.
  function inline(src, base) {
    var slots = [];
    function hold(html) { slots.push(html); return '\u0000' + (slots.length - 1) + '\u0000'; }
    var s = String(src);
    s = s.replace(/`([^`]+)`/g, function (_, c) { return hold('<code>' + esc(c) + '</code>'); });
    s = s.replace(/\$\$([^$]+)\$\$/g, function (_, t) { return hold(math(t, true)); });
    s = s.replace(/\\\$/g, function () { return hold('$'); });
    // opening $ not followed by a space, closing $ not preceded by a space or followed by a digit
    s = s.replace(/\$(?!\s)([^$\n]+?)(?<!\s)\$(?!\d)/g, function (_, t) { return hold(math(t, false)); });
    s = s.replace(/!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)/g, function (_, alt, url) {
      var u = safeUrl(url, base);
      return u ? hold('<img class="md-img" alt="' + esc(alt) + '" src="' + esc(u) + '">') : '';
    });
    s = esc(s);
    s = s.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<span class="md-link">$1</span>');
    s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    s = s.replace(/__([^_]+)__/g, '<strong>$1</strong>');
    s = s.replace(/(^|[^*])\*([^*\s][^*]*?)\*/g, '$1<em>$2</em>');
    s = s.replace(/(^|[\s(])_([^_\s][^_]*?)_(?=[\s).,!?:;]|$)/g, '$1<em>$2</em>');
    s = s.replace(/==([^=]+)==/g, '<mark>$1</mark>');
    s = s.replace(/~~([^~]+)~~/g, '<del>$1</del>');
    // a formula keeps the punctuation after it on its own line: "x⁵." never leaves the full stop behind (one-piece formulas only: long ones must still wrap)
    s = s.replace(/\u0000(\d+)\u0000([.,;:!?)]+)/g, function (m, i, p) { return /^<span class="katex"/.test(slots[+i]) && slots[+i].split('class="katex-base"').length === 2 ? '<span class="nb-m">' + slots[+i] + p + '</span>' : m; });
    s = s.replace(/\u0000(\d+)\u0000/g, function (_, i) { return slots[+i]; });
    return s;
  }

  var CALLOUTS = { note: 'Note', tip: 'Tip', info: 'Info', warning: 'Careful', example: 'Example', question: 'Think', key: 'Key idea', success: 'Nice', danger: 'Watch out', quote: 'Quote', summary: 'Summary' };

  function render(src, base) {
    var lines = String(src == null ? '' : src).replace(/\r\n?/g, '\n').split('\n');
    var out = [], i = 0;
    function para(buf) { if (buf.length) out.push('<p>' + inline(buf.join(' '), base) + '</p>'); }
    var buf = [];
    while (i < lines.length) {
      var l = lines[i];
      if (/^```/.test(l)) {
        para(buf); buf = [];
        var code = []; i++;
        while (i < lines.length && !/^```/.test(lines[i])) code.push(lines[i++]);
        i++; out.push('<pre><code>' + esc(code.join('\n')) + '</code></pre>'); continue;
      }
      if (/^\$\$\s*$/.test(l)) {
        para(buf); buf = [];
        var tex = []; i++;
        while (i < lines.length && !/^\$\$\s*$/.test(lines[i])) tex.push(lines[i++]);
        i++; out.push('<div class="md-math">' + math(tex.join('\n'), true) + '</div>'); continue;
      }
      var h = /^(#{1,4})\s+(.*)$/.exec(l);
      if (h) { para(buf); buf = []; var n = Math.min(4, h[1].length + 1); out.push('<h' + n + '>' + inline(h[2], base) + '</h' + n + '>'); i++; continue; }
      if (/^\s*(?:(?:-\s*){3,}|(?:\*\s*){3,}|(?:_\s*){3,})$/.test(l)) { para(buf); buf = []; out.push('<hr>'); i++; continue; }
      if (/^>/.test(l)) {
        para(buf); buf = [];
        var q = [];
        while (i < lines.length && /^>/.test(lines[i])) q.push(lines[i++].replace(/^>\s?/, ''));
        var co = /^\[!(\w+)\]\s*(.*)$/.exec(q[0] || '');
        if (co) {
          var kind = co[1].toLowerCase(), title = co[2] || CALLOUTS[kind] || kind;
          out.push('<div class="callout callout-' + esc(kind) + '"><div class="callout-title">' + inline(title, base) + '</div>' + render(q.slice(1).join('\n'), base) + '</div>');
        } else out.push('<blockquote>' + render(q.join('\n'), base) + '</blockquote>');
        continue;
      }
      if (/^\s*([-*+]|\d+[.)])\s+/.test(l)) {
        para(buf); buf = [];
        var ordered = /^\s*(\d+)/.exec(l), items = []; // a list broken up by other text carries on counting
        while (i < lines.length && /^\s*([-*+]|\d+[.)])\s+/.test(lines[i])) {
          var item = lines[i].replace(/^\s*([-*+]|\d+[.)])\s+/, ''); i++;
          while (i < lines.length && /^\s{2,}\S/.test(lines[i]) && !/^\s*([-*+]|\d+[.)])\s+/.test(lines[i])) item += ' ' + lines[i++].trim();
          var task = /^\[( |x)\]\s+(.*)$/i.exec(item);
          items.push(task ? '<li class="task' + (task[1] !== ' ' ? ' done' : '') + '">' + inline(task[2], base) + '</li>' : '<li>' + inline(item, base) + '</li>');
        }
        out.push((ordered ? '<ol' + (+ordered[1] !== 1 ? ' start="' + +ordered[1] + '"' : '') + '>' : '<ul>') + items.join('') + (ordered ? '</ol>' : '</ul>')); continue;
      }
      if (/^\|.*\|\s*$/.test(l) && i + 1 < lines.length && /^\|?\s*:?-{2,}/.test(lines[i + 1])) {
        para(buf); buf = [];
        function cells(r) { return r.trim().replace(/^\||\|$/g, '').split('|').map(function (c) { return c.trim(); }); }
        var head = cells(l); i += 2;
        var rows = [];
        while (i < lines.length && /^\|.*\|\s*$/.test(lines[i])) rows.push(cells(lines[i++]));
        out.push('<div class="md-table"><table><thead><tr>' + head.map(function (c) { return '<th>' + inline(c, base) + '</th>'; }).join('') + '</tr></thead><tbody>' +
          rows.map(function (r) { return '<tr>' + r.map(function (c) { return '<td>' + inline(c, base) + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table></div>');
        continue;
      }
      if (/^\s*$/.test(l)) { para(buf); buf = []; i++; continue; }
      buf.push(l.trim()); i++;
    }
    para(buf);
    return out.join('');
  }

  var api = { render: render, inline: inline, esc: esc, safeUrl: safeUrl };
  root.EngramMD = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
