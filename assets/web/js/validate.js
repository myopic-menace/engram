/* Engram course validator. Works in the app, the desktop preview, and Node:
 *   node validate.js path/to/course-folder-or-course.zip
 */
(function (root) {
  'use strict';
  function isNum(v) { return typeof v === 'number' && isFinite(v); }
  var TYPES = ['text', 'choice', 'truefalse', 'input', 'match', 'order', 'build', 'cloze', 'explain', 'graph', 'page', 'words', 'label', 'balance', 'element', 'write', 'scene'];
  var GRADED = ['choice', 'truefalse', 'input', 'match', 'order', 'build', 'cloze', 'explain', 'label', 'balance', 'element'];
  var ID_RE = /^[a-z0-9][a-z0-9._-]{1,79}$/;
  function graded(s) { return !!s && GRADED.indexOf(s.type) >= 0 && !(s.type === 'element' && s.answer == null); }

  function isStr(v) { return typeof v === 'string' && v.trim().length > 0; }

  /* Checks a step in every form it can take: the base, each hand-written variant, and sampled random numbers. */
  function checkStep(s, where, errs, warns, ctx) {
    if (!s || typeof s !== 'object') { errs.push(where + ': step must be an object'); return; }
    var Lg = root.EngramLogic || (typeof require !== 'undefined' ? require('./logic.js') : null);
    var n = 1;
    if (s.variants != null) {
      if (!Array.isArray(s.variants) || s.variants.some(function (v) { return !v || typeof v !== 'object' || Array.isArray(v); })) { errs.push(where + ': "variants" must be an array of objects'); return; }
      if (GRADED.indexOf(s.type) < 0) warns.push(where + ': "variants" only make sense on questions');
      n += s.variants.length;
    }
    for (var vi = 0; vi < n; vi++) {
      var w = where + (vi ? ' (variant ' + vi + ')' : '');
      var merged = Object.assign({}, s); if (vi) Object.assign(merged, s.variants[vi - 1]); delete merged.variants;
      if (merged.vars == null) { checkOne(merged, w, errs, warns, ctx); continue; }
      var vars = merged.vars, okShape = vars && typeof vars === 'object' && !Array.isArray(vars) && Object.keys(vars).length > 0;
      if (okShape) Object.keys(vars).forEach(function (k) {
        var v = vars[k];
        if (!/^[A-Za-z_][A-Za-z0-9_]*$/.test(k)) okShape = false;
        if (Array.isArray(v)) { if (!v.length || v.some(function (x) { return typeof x !== 'number'; })) okShape = false; }
        else if (!v || typeof v.min !== 'number' || typeof v.max !== 'number' || v.min > v.max || (v.step != null && !(v.step > 0))) okShape = false;
      });
      if (!okShape) { errs.push(w + ': "vars" must map names to a list of numbers or {"min", "max", "step"}'); continue; }
      for (var i = 0; i < 16; i++) {
        var r, e2 = [], w2 = [];
        try { r = Lg.resolveStep(Object.assign({}, merged), 0, Lg.seeded(i * 7919 + 13)); }
        catch (err) { errs.push(w + ': ' + err.message); break; }
        var at = ' (with ' + JSON.stringify(r._vals) + ')';
        checkOne(r, w, e2, w2, i ? { files: [], errs: [], lessonSteps: ctx.lessonSteps } : ctx);
        if (!i) w2.forEach(function (m) { warns.push(m); });
        if (e2.length) { errs.push(e2[0] + at); break; }
        if (/\{=/.test(JSON.stringify(r))) { errs.push(w + ': a {=…} placeholder was left unresolved'); break; }
        if (r.type === 'input' && typeof r.answer === 'number' && !isFinite(r.answer)) { errs.push(w + ': the answer is not a number' + at); break; }
        if (r.type === 'choice' && Array.isArray(r.options) && r.options.some(function (o, a) { return r.options.indexOf(o) !== a; })) { errs.push(w + ': two options come out identical' + at + ' — add "require" or change the wrong options'); break; }
      }
    }
  }
  function checkOne(s, where, errs, warns, ctx) {
    function E(m) { errs.push(where + ': ' + m); }
    function W(m) { warns.push(where + ': ' + m); }
    if (!s || typeof s !== 'object') return E('step must be an object');
    if (TYPES.indexOf(s.type) < 0) return E('unknown type "' + s.type + '" (use one of ' + TYPES.join(', ') + ')');
    if (s.id != null && !isStr(s.id)) E('"id" must be a string');
    if (s.checkpoint != null && typeof s.checkpoint !== 'boolean') E('"checkpoint" must be true or false');
    if (s.checkpoint === true) W('"checkpoint": true adds a pause screen; the built-in courses leave these out');
    if (s.type === 'explain') W('Ev doesn\'t use "in your own words" (explain) steps; use a question that checks the same idea instead');
    if (GRADED.indexOf(s.type) >= 0 && s.id == null) W('add an "id" so review progress survives course updates');
    switch (s.type) {
      case 'text': if (!isStr(s.md)) E('text step needs "md"'); break;
      case 'choice':
        if (!isStr(s.prompt)) E('needs "prompt"');
        if (!Array.isArray(s.options) || s.options.length < 2) E('needs at least 2 "options"');
        else {
          var ans = Array.isArray(s.answer) ? s.answer : [s.answer];
          if (!ans.length) E('needs "answer"');
          ans.forEach(function (a) { if (typeof a !== 'number' || a < 0 || a >= s.options.length || a % 1) E('"answer" must be option index 0–' + (s.options.length - 1)); });
        }
        break;
      case 'truefalse':
        if (!isStr(s.prompt)) E('needs "prompt"');
        if (typeof s.answer !== 'boolean') E('"answer" must be true or false'); break;
      case 'input':
        if (!isStr(s.prompt)) E('needs "prompt"');
        if (typeof s.answer !== 'number' && !isStr(s.answer)) E('"answer" must be a number or string');
        if (s.math) {
          var XX = root.EngramExpr || (typeof require !== 'undefined' ? require('./expr.js') : null), LL = root.EngramLogic || (typeof require !== 'undefined' ? require('./logic.js') : null);
          [s.answer].concat(s.accept || []).forEach(function (a) {
            if (typeof a === 'number') return;
            try { String(a).split(/<=|>=|=|<|>/).forEach(function (side) { XX.compileMath(side); }); if (!LL.mathEqual(String(a), String(a))) E('math answer "' + a + '" cannot be evaluated (check for division by zero or undefined functions)'); }
            catch (e) { E('math answer "' + a + '" cannot be read: ' + e.message); }
          });
        }
        if (s.accept != null && !Array.isArray(s.accept)) E('"accept" must be an array'); break;
      case 'match':
        if (!Array.isArray(s.pairs) || s.pairs.length < 2) E('needs at least 2 "pairs"');
        else s.pairs.forEach(function (p, i) { if (!Array.isArray(p) || p.length !== 2 || !isStr(p[0]) || !isStr(p[1])) E('pair ' + i + ' must be ["left", "right"]'); });
        if (s.pairs && s.pairs.length > 6) W('more than 6 pairs is crowded on a phone');
        break;
      case 'order':
        if (!Array.isArray(s.items) || s.items.length < 2) E('needs at least 2 "items" (in the correct order)'); break;
      case 'build':
        if (!Array.isArray(s.answer) || !s.answer.length) E('"answer" must be an array of tiles in order');
        if (s.distractors != null && !Array.isArray(s.distractors)) E('"distractors" must be an array'); break;
      case 'cloze':
        if (!isStr(s.text) || !/\{\{[^}]+\}\}/.test(s.text)) E('"text" needs at least one {{blank}}');
        if (s.distractors != null && !Array.isArray(s.distractors)) E('"distractors" must be an array'); break;
      case 'explain':
        if (!isStr(s.prompt)) E('needs "prompt"');
        if (!isStr(s.model)) E('explain step needs a "model" answer');
        if (s.points != null && (!Array.isArray(s.points) || s.points.some(function (p) { return !isStr(p); }))) E('"points" must be an array of strings');
        if (Array.isArray(s.points) && s.points.length > 5) W('more than 5 points is a lot to self-check; keep the 2–4 that matter');
        break;
      case 'graph': checkGraph(s, E, W); break;
      case 'scene': checkScene(s, E, W); break;
      case 'words':
        if (!Array.isArray(s.ids) || !s.ids.length) E('words step needs "ids" (vocabulary ids)');
        else s.ids.forEach(function (id) { if (!ctx.vocab[id]) E('word "' + id + '" is not in the course "vocab"'); });
        if (s.ids && s.ids.length > 6) W('more than 6 new words at once is a lot; split them over two words steps');
        break;
      case 'label':
        if (!isStr(s.image)) E('label step needs "image"'); else ctx.files.push({ path: s.image, where: where });
        if (s.mode != null && s.mode !== 'tap' && s.mode !== 'name') E('"mode" must be "tap" or "name"');
        if (!Array.isArray(s.targets) || s.targets.length < 2) E('needs at least 2 "targets"');
        else s.targets.forEach(function (t, i) {
          if (!t || !isStr(t.label)) E('target ' + i + ' needs a "label"');
          var shapes = ['circle', 'rect', 'poly'].filter(function (k) { return t && t[k] != null; });
          if (shapes.length > 1) E('target ' + i + ': give one region shape ("circle", "rect" or "poly"), not several');
          if (t && t.circle != null && !(Array.isArray(t.circle) && t.circle.length === 3 && t.circle.every(isNum))) E('target ' + i + ': "circle" is [centre x, centre y, radius] in % (radius in % of the width)');
          if (t && t.rect != null && !(Array.isArray(t.rect) && t.rect.length === 4 && t.rect.every(isNum))) E('target ' + i + ': "rect" is [x, y, width, height] in %');
          if (t && t.poly != null && !(Array.isArray(t.poly) && t.poly.length >= 3 && t.poly.every(function (p) { return Array.isArray(p) && p.length === 2 && p.every(isNum); }))) E('target ' + i + ': "poly" is a list of at least 3 [x, y] corners in %');
          var hasXY = t && typeof t.x === 'number' && typeof t.y === 'number';
          if (t && !shapes.length && !hasXY) E('target ' + i + ' needs "x" and "y" (percentages of the image), or a region ("circle", "rect" or "poly")');
          if (hasXY && (t.x < 0 || t.x > 100 || t.y < 0 || t.y > 100)) E('target ' + i + ': "x" and "y" are percentages (0–100) of the image');
        });
        if (Array.isArray(s.targets)) {
          var pts = s.targets.filter(function (t) { return t && !t.circle && !t.rect && !t.poly && isNum(t.x) && isNum(t.y); });
          for (var a1 = 0; a1 < pts.length; a1++) for (var b1 = a1 + 1; b1 < pts.length; b1++)
            if (Math.hypot(pts[a1].x - pts[b1].x, pts[a1].y - pts[b1].y) < 12) { W('"' + pts[a1].label + '" and "' + pts[b1].label + '" are very close; taps between them are ambiguous — give each a region ("rect", "poly" or "circle") instead of a point'); a1 = pts.length; break; }
        }
        if (s.ask != null && (typeof s.ask !== 'number' || s.ask < 1)) E('"ask" must be a number of targets');
        if (Array.isArray(s.targets) && s.targets.length > 8) W('more than 8 targets is crowded on a phone');
        break;
      case 'write': {
        var hz = Array.from(String(s.chars || s.char || '')).filter(function (ch) { return /[\u3400-\u9FFF\uF900-\uFAFF]/.test(ch); });
        if (!hz.length) { E('write step needs "chars" (one or more Chinese characters)'); break; }
        if (hz.length !== Array.from(String(s.chars || s.char)).length) W('only Chinese characters can be written; other characters in "chars" are skipped');
        if (s.mode != null && s.mode !== 'trace' && s.mode !== 'recall') E('"mode" must be "trace" or "recall"');
        if (hz.length > 4) W('more than 4 characters is a long writing drill; split it');
        hz.forEach(function (ch) { ctx.files.push({ path: 'strokes/' + ch + '.json', where: where + ' (stroke data — run tools/add-strokes.py)' }); });
        break;
      }
      case 'balance': {
        var CHM = root.EngramChem || (typeof require !== 'undefined' ? require('./chem.js') : null), okF = true;
        if (!Array.isArray(s.reactants) || !s.reactants.length || !Array.isArray(s.products) || !s.products.length) { E('needs "reactants" and "products" (arrays of formulas)'); break; }
        s.reactants.concat(s.products).forEach(function (f) { try { CHM.parseFormula(f); } catch (e) { okF = false; E(e.message); } });
        if (!okF) break;
        var n = s.reactants.length + s.products.length;
        if (s.answer != null) {
          if (!Array.isArray(s.answer) || s.answer.length !== n) E('"answer" needs one coefficient per formula (' + n + ')');
          else { var cb = CHM.checkBalance(s.reactants, s.products, s.answer); if (!cb.balanced) E('"answer" does not balance (' + cb.unbalanced.join(', ') + ')'); else if (!cb.lowest) E('"answer" is not in lowest terms'); }
        } else if (!CHM.solveBalance(s.reactants, s.products, s.max || 12)) E('cannot be balanced with coefficients up to ' + (s.max || 12) + ' — check the formulas, or raise "max"');
        break;
      }
      case 'element': {
        var CH2 = root.EngramChem || (typeof require !== 'undefined' ? require('./chem.js') : null);
        if (s.answer != null) [].concat(s.answer).forEach(function (a) { if (!CH2.element(a)) E('"' + a + '" is not an element'); });
        else if (!s.prompt && !s.md) W('an element step without an answer is a free explore; add a "prompt" telling him what to look for');
        break;
      }
      case 'page':
        if (!isStr(s.src)) E('page step needs "src"');
        else {
          if (!/\.html?$/i.test(s.src)) W('"src" should be an .html file');
          ctx.files.push({ path: s.src, where: where });
        }
        if (s.height != null && s.height !== 'full' && typeof s.height !== 'number') E('"height" must be a number or "full"');
        break;
    }
    if (graded(s)) {
      if (s.type !== 'explain' && !isStr(s.explain)) W('add an "explain" so the answer teaches, right or wrong');
      if (s.predict != null && typeof s.predict !== 'boolean') E('"predict" must be true or false');
      if (typeof s.answer === 'string' && s.answer.charAt(0) === '=' && s.answer.length > 1 && s.type === 'input') E('"answer": "=…" needs "vars"');
      if (s.feedback != null) {
        if (s.type !== 'choice') E('"feedback" (per option) only works on choice steps; use "mistakes" on input steps');
        else if (!Array.isArray(s.feedback) || !Array.isArray(s.options) || s.feedback.length !== s.options.length) E('"feedback" must be an array with one entry per option (use null for the right answer)');
      }
      if (s.mistakes != null) {
        if (s.type !== 'input') E('"mistakes" only works on input steps');
        else if (!Array.isArray(s.mistakes) || s.mistakes.some(function (m) { return !m || m.answer == null || !isStr(m.feedback); })) E('"mistakes" must be an array of { "answer", "feedback" }');
      }
      if (s.type === 'choice' && Array.isArray(s.options) && s.options.length < 3) W('use 3–4 options; with 2, use truefalse or add plausible wrong answers');
      if (s.figure != null) { if (typeof s.figure !== 'object') E('"figure" must be a graph object'); else checkGraph(s.figure, function (m) { E('figure: ' + m); }, W); }
      if (s.pic != null) {
        var ps = s.pic.items ? s.pic : (ctx.lessonSteps || []).filter(function (x) { return x && x.id === s.pic.scene; })[0];
        if (!ps || !Array.isArray(ps.items)) E('"pic" must name a scene step in this lesson ({ "scene": "id", "frame": 1 }) or carry its own "items"');
        else {
          if (s.pic.items) checkItems(s.pic, E);
          checkSet(s.pic.set, ps, E, 'pic'); checkSet(s.after, ps, E, 'after');
          Object.keys(s.shows || {}).forEach(function (k) { if (!isStr(s.shows[k].note)) E('"shows" ' + k + ' needs a "note"'); checkSet(s.shows[k].set, ps, E, 'shows ' + k); });
        }
      } else if (s.shows || s.after) E('"shows" and "after" need a "pic" to act on');
      if (s.ref != null) {
        var target = (ctx.lessonSteps || []).filter(function (x) { return x && x.id === s.ref; })[0];
        if (!target) E('"ref" points to "' + s.ref + '", which is not a step in this lesson');
        else if (target.type !== 'graph' && target.type !== 'text') E('"ref" must point to a graph or text step');
      }
      var p = String(s.prompt || s.text || '');
      if (!s.ref && !s.figure && !s.pic && /\b(above|previous|earlier|as you saw|last (graph|step)|the (graph|chart|plot|diagram|slider|readout))\b/i.test(p))
        W('the question seems to rely on something shown earlier — add "ref" (or "figure") so it makes sense on its own, including in reviews');
    }
    checkAudio(s.audio, where, ctx, E, W);
    if (s.type === 'text' || s.type === 'graph' || s.type === 'words') scanImages(s.md, where, ctx);
    ['prompt', 'explain', 'hint'].forEach(function (k) { if (s[k] != null) scanImages(s[k], where, ctx); });
  }
  function checkAudio(a, where, ctx, E, W) {
    if (a == null) return;
    if (typeof a === 'string') { if (!/\.(mp3|ogg|oga|m4a|wav|webm|opus)$/i.test(a)) W('audio "' + a + '" should be mp3, ogg, m4a or wav'); ctx.files.push({ path: a, where: where + ' audio' }); return; }
    if (typeof a !== 'object' || !isStr(a.text) && !isStr(a.file)) { E('"audio" must be a file path or { "text": "…", "lang": "zh-CN" }'); return; }
    if (a.file) ctx.files.push({ path: a.file, where: where + ' audio' });
    if (a.text && !a.lang && !ctx.language) W('spoken audio needs a language: add "lang" here or "language" to course.json');
  }
  function scanImages(md, where, ctx) {
    if (typeof md !== 'string') return;
    var re = /!\[[^\]]*\]\(([^)\s]+)/g, m;
    while ((m = re.exec(md))) {
      if (/^(https?:|\/\/)/i.test(m[1])) ctx.errs.push(where + ': image "' + m[1] + '" is online — put the file inside the zip');
      else if (!/^data:/.test(m[1])) ctx.files.push({ path: m[1].replace(/^\.?\//, ''), where: where });
    }
  }
  /* A moving picture: "items" are the things in it, "frames" the steps. Each frame says a little and changes a little. */
  var SHAPES = ['ball', 'drop', 'cell', 'path', 'dots', 'text', 'arrow', 'flow', 'mol', 'gas'], COLORS = ['mint', 'lav', 'white', 'sky', 'deep', 'sand', 'amber', 'coral', 'leaf', 'slate', 'pink', 'ink'], PROPS = ['x', 'y', 's', 'o', 'r', 'wr', 'n', 'rot', 'text', 'v', 'bw', 'bh'];
  function checkItems(s, E) {
    var ids = {};
    if (!Array.isArray(s.items) || !s.items.length) return E('scene needs "items"');
    if (!isStr(s.alt)) E('scene needs "alt": one sentence saying what the picture shows');
    s.items.forEach(function (it, i) {
      if (!it || !isStr(it.id)) return E('scene item ' + i + ' needs "id"');
      if (ids[it.id]) E('scene item "' + it.id + '" is there twice'); ids[it.id] = 1;
      if (SHAPES.indexOf(it.shape) < 0) E('scene item "' + it.id + '": unknown shape "' + it.shape + '" (use one of ' + SHAPES.join(', ') + ')');
      if (it.color != null && COLORS.indexOf(it.color) < 0) E('scene item "' + it.id + '": unknown colour "' + it.color + '" (use one of ' + COLORS.join(', ') + ')');
      if (it.shape === 'mol' || it.unit) {
        var mo = it.shape === 'mol' ? it : it.unit, na = Array.isArray(mo.atoms) ? mo.atoms.length : 0;
        if (!na || !mo.atoms.every(function (a) { return Array.isArray(a) && typeof a[0] === 'string' && isNum(a[1]) && isNum(a[2]) && (a[3] == null || COLORS.indexOf(a[3]) >= 0); })) E('scene item "' + it.id + '" needs "atoms": [[symbol, x, y], …]');
        if (!(mo.bonds || []).every(function (b) { return Array.isArray(b) && b[0] >= 0 && b[1] >= 0 && b[0] < na && b[1] < na && b[0] !== b[1]; })) E('scene item "' + it.id + '": a bond joins an atom that isn\'t there');
      }
      if (it.shape === 'path' && !isStr(it.d)) E('scene item "' + it.id + '" needs a path "d"');
      if ((it.shape === 'arrow' || it.shape === 'flow') && !(Array.isArray(it.to) && it.to.length === 2 && it.to.every(isNum))) E('scene item "' + it.id + '" needs "to": [dx, dy]');
    });
  }
  function checkSet(set, scene, E, at) {
    Object.keys(set || {}).forEach(function (id) {
      if (!scene.items.some(function (it) { return it.id === id; })) return E(at + ' changes "' + id + '", which is not in the picture');
      Object.keys(set[id]).forEach(function (p) { if (PROPS.indexOf(p) < 0) E(at + ': "' + p + '" can\'t change (use ' + PROPS.join(', ') + ')'); });
    });
  }
  function checkScene(s, E, W) {
    checkItems(s, E);
    if (!Array.isArray(s.items) || !Array.isArray(s.frames) || !s.frames.length) return E('scene needs "frames"');
    s.frames.forEach(function (f, i) {
      if (!f || !isStr(f.md)) return E('frame ' + (i + 1) + ' needs "md"');
      checkSet(f.set, s, E, 'frame ' + (i + 1));
      var words = f.md.split(/\s+/).filter(Boolean).length;
      if (words > 45) W('frame ' + (i + 1) + ' has ' + words + ' words; keep it under 45 and put the rest in "more"');
    });
    if (s.frames.length > 6) W('more than 6 frames in one picture; split it with a question');
  }
  function checkGraph(s, E, W) {
    var X = root.EngramExpr || (typeof require !== 'undefined' ? require('./expr.js') : null);
    if (!Array.isArray(s.plots) || !s.plots.length) return E('graph needs "plots"');
    var defs = {}, vars = { x: 0 };
    (s.params || []).forEach(function (p, i) {
      if (!isStr(p.name)) E('param ' + i + ' needs "name"');
      if (typeof p.min !== 'number' || typeof p.max !== 'number' || p.min >= p.max) E('param "' + p.name + '" needs numeric min < max');
      vars[p.name] = p.value != null ? p.value : p.min;
    });
    s.plots.forEach(function (p) { if (p.name) defs[p.name] = p.expr; });
    try {
      var sc = new X.Scope(defs);
      var all = [];
      s.plots.forEach(function (p) { all.push(p.expr); });
      (s.points || []).forEach(function (p) { all.push(p.x, p.y); });
      (s.readouts || []).forEach(function (r) { all.push(r.expr); });
      (s.shade || []).forEach(function (r) { all.push(r.from, r.to); });
      (s.riemann || []).forEach(function (r) { all.push(r.from, r.to, r.n); });
      if (s.goal) all.push(s.goal.expr);
      all.forEach(function (e) {
        if (e == null) return;
        try { sc.compile(String(e))(vars); } catch (err) { E('expression "' + e + '": ' + err.message); }
      });
    } catch (err) { E('plot definitions: ' + err.message); }
    if (s.goal && s.goal.below == null && s.goal.above == null && s.goal.equals == null) E('"goal" needs "below", "above" or "equals"');
  }

  /* Learning-design checks (warnings only). See "How to design for learning" in the guide. */
  function lintLesson(steps, lw, warns, cards, lid) {
    steps = steps.filter(function (s) { return s && !s.pool; }); // extra questions are only asked when needed
    var qs = steps.filter(graded);
    var active = steps.filter(function (s) { return GRADED.indexOf(s.type) >= 0 || s.type === 'graph' || s.type === 'page' || s.type === 'scene'; });
    if (!qs.length) warns.push(lw + ': no questions — every lesson needs retrieval practice');
    if (steps.length > 18) warns.push(lw + ': ' + steps.length + ' steps — split it into two lessons (aim for 10–14)');
    if (active.length * 2 < steps.length) warns.push(lw + ': more reading than doing — at least half the steps should be questions or interactives');
    var run = 0, flagged = false;
    steps.forEach(function (s, i) {
      if (s.type === 'text') {
        run++;
        if (run >= 3 && !flagged) { flagged = true; warns.push(lw + ': three explanation cards in a row — put a question or interactive between them'); }
        var words = String(s.md || '').replace(/\$\$[^$]*\$\$|\$[^$\n]*\$/g, ' x ').split(/\s+/).filter(Boolean).length;
        if (words > 210) warns.push(lw + ' › step ' + (s.id || i + 1) + ': ' + words + ' words — too much for one card; split it (aim for under 190)');
      } else run = 0;
    });
    if (qs.length >= 3 && qs.every(function (s) { return s.type === 'choice' || s.type === 'truefalse'; }))
      warns.push(lw + ': only multiple choice / true-false — add questions that make him produce the answer (input, cloze, build, order)');
    var rev = qs.filter(function (s) { return s.review !== false && !s.predict; }).length + (cards || []).filter(function (c) { return c && c.lesson === lid; }).length;
    if (rev > 8) warns.push(lw + ': ' + rev + ' review items — keep what is worth remembering for years and set "review": false on the rest (aim for 3–8)');
  }

  /**
   * @param manifest parsed course.json
   * @param io { readJson(path) → Promise<object|null>, exists(path) → Promise<bool> }
   */
  function validate(manifest, io) {
    var errs = [], warns = [], ctx = { files: [], errs: errs, vocab: {}, language: (manifest || {}).language };
    var m = manifest || {};
    if (m.language != null && !/^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$/.test(m.language)) errs.push('course.json: "language" must be a language tag like "zh-CN" or "es-ES"');
    if (m.vocab != null) {
      if (!Array.isArray(m.vocab)) errs.push('course.json: "vocab" must be an array');
      else m.vocab.forEach(function (v, i) {
        var vw = 'vocab ' + (v && v.id || i);
        if (!v || !isStr(v.id)) { errs.push(vw + ': needs "id"'); return; }
        if (ctx.vocab[v.id]) errs.push(vw + ': duplicate id');
        ctx.vocab[v.id] = v;
        if (!isStr(v.word)) errs.push(vw + ': needs "word"');
        if (!isStr(v.meaning)) errs.push(vw + ': needs "meaning"');
        if (v.accept != null && !Array.isArray(v.accept)) errs.push(vw + ': "accept" must be an array');
        checkAudio(v.audio, vw, ctx, function (msg) { errs.push(vw + ': ' + msg); }, function (msg) { warns.push(vw + ': ' + msg); });
      });
      if (Array.isArray(m.vocab) && m.vocab.length && m.vocab.length < 4) warns.push('course.json: with fewer than 4 words, vocabulary reviews fall back to flashcards (they need wrong options to choose from)');
      if (Array.isArray(m.vocab) && m.vocab.length && !m.language && m.vocab.every(function (v) { return !v || !v.audio; })) warns.push('course.json: add "language" (e.g. "zh-CN") so words can be spoken and listening reviews are possible');
    }
    if (m.format !== 1) errs.push('course.json: "format" must be 1');
    if (m.credits != null && (typeof m.credits !== 'number' || m.credits <= 0 || m.credits > 60)) errs.push('course.json: "credits" must be a number of college credit hours (e.g. 3)');
    if (m.subject != null && !isStr(m.subject)) errs.push('course.json: "subject" must be a string like "Biology"');
    if (m.vocabWrite != null && typeof m.vocabWrite !== 'boolean') errs.push('course.json: "vocabWrite" must be true or false');
    if (m.vocabWrite === true && Array.isArray(m.vocab)) m.vocab.forEach(function (v) {
      Array.from(String(v && v.word || '')).forEach(function (ch) { if (/[\u3400-\u9FFF\uF900-\uFAFF]/.test(ch) && !ctx.files.some(function (f) { return f.path === 'strokes/' + ch + '.json'; })) ctx.files.push({ path: 'strokes/' + ch + '.json', where: 'vocab ' + v.id + ' (vocabWrite stroke data — run tools/add-strokes.py)' }); });
    });
    if (m.equivalents != null) {
      if (!Array.isArray(m.equivalents)) errs.push('course.json: "equivalents" must be an array of { "at": 0–100, "text": "…" }');
      else m.equivalents.forEach(function (q, i) { if (!q || typeof q.at !== 'number' || q.at <= 0 || q.at > 100 || !isStr(q.text)) errs.push('course.json: equivalents ' + i + ' needs "at" (percent, 1–100) and "text"'); });
    }
    if (!isStr(m.id) || !ID_RE.test(m.id)) errs.push('course.json: "id" must be lowercase letters, digits, dots, dashes (e.g. "ev.calculus-intro")');
    if (!isStr(m.title)) errs.push('course.json: needs "title"');
    if (!isStr(m.version) && m.deck !== true) warns.push('course.json: add a "version" like "1.0.0"');
    if (m.accent != null && !/^#[0-9a-fA-F]{6}$/.test(m.accent)) errs.push('course.json: "accent" must be a #RRGGBB color');
    else if (m.accent) { // red and rose mean "wrong" in Engram; the app shows such accents as violet
      var an = parseInt(m.accent.slice(1), 16), ar = (an >> 16) / 255, ag = (an >> 8 & 255) / 255, ab = (an & 255) / 255, amx = Math.max(ar, ag, ab), ad = amx - Math.min(ar, ag, ab), ah = 0;
      if (ad) ah = amx === ar ? ((ag - ab) / ad + 6) % 6 * 60 : amx === ag ? ((ab - ar) / ad + 2) * 60 : ((ar - ag) / ad + 4) * 60;
      if (amx && ad / amx > 0.18 && (ah >= 315 || ah <= 35)) warns.push('course.json: "accent" ' + m.accent + ' is red/rose, which Engram keeps for wrong answers. Pick teal, aqua, periwinkle, lavender, violet or sky (the app shows it as violet)');
    }
    if (m.icon != null && /\.(png|jpe?g|webp|svg)$/i.test(m.icon)) ctx.files.push({ path: m.icon, where: 'course.json icon' });
    if (m.deck === true) { if (!Array.isArray(m.cards) || !m.cards.length) errs.push('course.json: a deck needs "cards"'); } else if (!Array.isArray(m.units) || !m.units.length) errs.push('course.json: needs at least one unit in "units"');
    var seenL = {}, seenU = {}, jobs = [];
    (m.units || []).forEach(function (u, ui) {
      var uw = 'unit ' + (u && u.id || ui);
      if (!u || !isStr(u.id)) errs.push(uw + ': needs "id"'); else if (seenU[u.id]) errs.push(uw + ': duplicate unit id'); else seenU[u.id] = 1;
      if (!u || !isStr(u.title)) errs.push(uw + ': needs "title"');
      if (!u || !Array.isArray(u.lessons) || !u.lessons.length) { errs.push(uw + ': needs "lessons"'); return; }
      u.lessons.forEach(function (l, li) {
        var lw = uw + ' › lesson ' + (l && l.id || li);
        if (!l || !isStr(l.id)) errs.push(lw + ': needs "id"'); else if (seenL[l.id]) errs.push(lw + ': duplicate lesson id (must be unique in the course)'); else seenL[l.id] = 1;
        if (!l || !isStr(l.title)) errs.push(lw + ': needs "title"');
        jobs.push(Promise.resolve(l && l.src ? io.readJson(l.src) : l).then(function (body) {
          if (!body) { errs.push(lw + ': cannot read "' + l.src + '"'); return; }
          var steps = body.steps;
          if (!Array.isArray(steps) || !steps.length) { errs.push(lw + ': needs "steps"'); return; }
          var ids = {};
          ctx.lessonSteps = steps;
          steps.forEach(function (s, si) {
            var sw = lw + ' › step ' + (s && s.id || si + 1);
            if (s && s.id) { if (ids[s.id]) errs.push(sw + ': duplicate step id'); ids[s.id] = 1; }
            checkStep(s, sw, errs, warns, ctx);
          });
          if (steps.some(function (s) { return s && s.pool; }) && !(body.finish && body.finish.inARow > 0)) errs.push(lw + ': questions with "pool": true need "finish": { "inARow": 3 } on the lesson');
          lintLesson(steps, lw, warns, m.cards, l.id);
        }));
      });
    });
    (Array.isArray(m.vocab) ? m.vocab : []).forEach(function (v) {
      if (v && v.lesson) jobs.push(Promise.resolve().then(function () { if (!seenL[v.lesson]) errs.push('vocab ' + v.id + ': lesson "' + v.lesson + '" does not exist'); }));
    });
    (m.cards || []).forEach(function (c, i) {
      var cw = 'card ' + (c && c.id || i);
      if (c) { checkAudio(c.audio, cw, ctx, function (msg) { errs.push(cw + ': ' + msg); }, function (msg) { warns.push(cw + ': ' + msg); }); checkAudio(c.frontAudio, cw, ctx, function (msg) { errs.push(cw + ': ' + msg); }, function (msg) { warns.push(cw + ': ' + msg); }); }
      if (m.deck === true) {
        if (!c || [c.img, c.front, c.back].filter(isStr).length < 2) errs.push(cw + ': needs at least two of "front", "back" and "img"');
        if (c && c.img && !/^img\/[A-Za-z0-9][A-Za-z0-9._-]*\.(webp|png|jpe?g|gif)$/.test(c.img)) errs.push(cw + ': "img" must look like "img/trilobite.jpg"');
        else if (c && c.img) ctx.files.push({ path: c.img, where: cw });
        if (c && c.box && !([c.box, c.size].every(Array.isArray) && c.box.length === 4 && c.size.length === 2 && c.box.concat(c.size).every(function (v) { return typeof v === 'number' && v >= 0; }) && c.box[0] + c.box[2] <= 1.001 && c.box[1] + c.box[3] <= 1.001 && c.size[0] > 0 && c.size[1] > 0 && isStr(c.img))) errs.push(cw + ': a label needs "img", "box": [x, y, width, height] as parts of the picture from 0 to 1, and "size": [width, height] in pixels');
        return;
      }
      if (!c || !isStr(c.id)) errs.push(cw + ': needs "id"');
      if (!c || !isStr(c.front) || !isStr(c.back)) errs.push(cw + ': needs "front" and "back"');
      if (c && c.lesson && !seenL[c.lesson]) jobs.push(Promise.resolve().then(function () { if (!seenL[c.lesson]) errs.push(cw + ': lesson "' + c.lesson + '" does not exist'); }));
    });
    return Promise.all(jobs).then(function () {
      return Promise.all(ctx.files.map(function (f) {
        return io.exists(f.path).then(function (ok) { if (!ok) errs.push(f.where + ': missing file "' + f.path + '"'); });
      }));
    }).then(function () {
      var lessons = 0; (m.units || []).forEach(function (u) { lessons += (u.lessons || []).length; });
      return { ok: errs.length === 0, errors: errs, warnings: warns, units: (m.units || []).length, lessons: lessons };
    });
  }

  var api = { validate: validate, TYPES: TYPES, GRADED: GRADED, ID_RE: ID_RE };
  root.EngramValidate = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;

  // ---- Node CLI ----
  if (typeof require !== 'undefined' && typeof module !== 'undefined' && require.main === module) {
    var fs = require('fs'), path = require('path');
    root.EngramExpr = require('./expr.js');
    var target = process.argv[2];
    if (!target) { console.log('usage: node validate.js <course-folder | course.zip>'); process.exit(2); }
    var dir = target, tmp = null;
    if (/\.zip$/i.test(target)) {
      tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'engram-'));
      require('child_process').execFileSync('unzip', ['-q', target, '-d', tmp]);
      dir = tmp;
      if (!fs.existsSync(path.join(dir, 'course.json'))) {
        var subs = fs.readdirSync(dir).filter(function (n) { return fs.statSync(path.join(dir, n)).isDirectory(); });
        if (subs.length === 1 && fs.existsSync(path.join(dir, subs[0], 'course.json'))) dir = path.join(dir, subs[0]);
      }
    }
    var mf = path.join(dir, 'course.json');
    var manifest;
    try { manifest = JSON.parse(fs.readFileSync(mf, 'utf8')); }
    catch (e) { console.log('✗ course.json: ' + e.message); process.exit(1); }
    validate(manifest, {
      readJson: function (p) { try { return Promise.resolve(JSON.parse(fs.readFileSync(path.join(dir, p), 'utf8'))); } catch (e) { return Promise.resolve(null); } },
      exists: function (p) { return Promise.resolve(fs.existsSync(path.join(dir, p))); }
    }).then(function (r) {
      r.warnings.forEach(function (w) { console.log('⚠ ' + w); });
      r.errors.forEach(function (e) { console.log('✗ ' + e); });
      console.log((r.ok ? '✓ Valid' : '✗ Invalid') + ' — ' + r.units + ' units, ' + r.lessons + ' lessons, ' + r.errors.length + ' errors, ' + r.warnings.length + ' warnings');
      process.exit(r.ok ? 0 : 1);
    });
  }
})(typeof window !== 'undefined' ? window : globalThis);
