/* Engram language support: audio (course files or text-to-speech), the vocabulary engine, and tap-to-gloss. */
(function () {
  'use strict';
  var E = window.Engram, L = window.EngramLogic, MD = window.EngramMD, IC = window.ICON;
  var esc = MD.esc;

  /* ================= Audio =================
   * spec: "audio/ni3hao3.mp3" (a file in the course) or { "text": "你好", "lang": "zh-CN" } (text-to-speech)
   */
  var A = E.Audio = {}, player = null, warned = {};
  A.resolve = function (spec, cid) {
    if (!spec) return null;
    if (typeof spec === 'string') return { file: spec, cid: cid };
    if (spec.text) return { text: String(spec.text), lang: spec.lang || (E.courses()[cid] || {}).language || '', cid: cid };
    if (spec.file) return { file: spec.file, cid: cid };
    return null;
  };
  A.play = function (spec, cid, slow) {
    var r = A.resolve(spec, cid); if (!r) return;
    A.stop();
    if (r.file) {
      player = new Audio(E.url(cid, r.file));
      player.playbackRate = slow ? 0.7 : 1;
      if ('preservesPitch' in player) player.preservesPitch = true;
      player.play().catch(function () { E.ui.toast('Could not play this audio file'); });
      return;
    }
    if (E.Bridge.native) {
      var args = { text: r.text, lang: r.lang, rate: slow ? 0.6 : 0.95 }, res = E.Bridge.call('speak', args) || {};
      // the voice apps are still waking up: the word is said as soon as one that has the language is ready
      if (res.starting || res.reason === 'starting') { awaitVoice(r.lang); return; }
      if (!res.ok) missing(r.lang);
      return;
    }
    if (window.speechSynthesis) {
      var u = new SpeechSynthesisUtterance(r.text); u.lang = r.lang; u.rate = slow ? 0.6 : 0.95;
      window.speechSynthesis.cancel(); window.speechSynthesis.speak(u);
    }
  };
  /** Waits until every voice app has answered, up to 20 seconds. If none has the language, says so instead of staying silent. */
  var waiting = null;
  function awaitVoice(lang) {
    var left = 20; clearTimeout(waiting);
    (function look() {
      waiting = setTimeout(function () {
        var i = A.voiceInfo(lang);
        if (i.ready) return;
        if (i.starting && --left > 0) return look();
        missing(lang);
      }, 1000);
    })();
  }
  /* ---------- No voice for a language: show how to get one (once per session, then a short reminder) ---------- */
  var VOICE_APPS = [
    { pkg: 'org.woheller69.ttsengine', name: 'SherpaTTS', badge: 'Recommended · no Google',
      what: 'Free and open source. Downloads one voice once, then speaks fully offline.',
      steps: ['Install it from F-Droid.', 'Open it and pick a voice for {lang}.', 'Come back here and tap <b>Check again</b>.'],
      store: 'Get it from F-Droid', web: 'https://f-droid.org/packages/org.woheller69.ttsengine/' },
    { pkg: 'com.google.android.tts', name: 'Speech Recognition & Synthesis', badge: 'Most natural voice · Google',
      what: 'Google\'s speech app. Needs the Play Store (sandboxed Google Play on GrapheneOS).',
      steps: ['Install it from the Play Store.', 'Open its settings → Install voice data → {lang}.', 'Come back here and tap <b>Check again</b>.'],
      store: 'Get it from the Play Store', web: 'https://play.google.com/store/apps/details?id=com.google.android.tts' }
  ];
  A.langName = function (tag) {
    try { var n = new Intl.DisplayNames(['en'], { type: 'language' }).of(tag); if (n && n !== tag) return n.replace('Chinese (China)', 'Mandarin Chinese'); } catch (e) {}
    return tag || 'this language';
  };
  /** { ready, starting, engines[] } for a language; ready = some installed voice app can speak it. */
  A.voiceInfo = function (lang) { return E.Bridge.native ? (E.Bridge.call('ttsInfo', { lang: lang }) || {}) : { ready: !!window.speechSynthesis, engines: [] }; };
  var shown = {};
  function missing(lang) {
    if (shown[lang]) { if (!warned[lang]) { warned[lang] = 1; E.ui.toast('No ' + A.langName(lang) + ' voice yet · Settings → Voices shows how to add one', 4000); } return; }
    shown[lang] = 1; A.voiceHelp(lang);
  }
  A.voiceHelp = function (lang) {
    var info = A.voiceInfo(lang), name = A.langName(lang), have = {};
    (info.engines || []).forEach(function (e) { have[e.pkg] = e.label || e.pkg; });
    var html = '<h3>' + (info.ready ? esc(name) + ' voice is ready' : 'Add a ' + esc(name) + ' voice') + '</h3>' +
      '<p class="muted small" style="margin:0 0 12px">' + (info.ready ? 'Words in this course will be read aloud.' :
        'Your phone has no voice that speaks ' + esc(name) + ', so this course can\'t read words aloud yet. Install one of these (you only do this once per language). Engram finds it by itself; you don\'t need to change your phone\'s default voice.') + '</p>' +
      VOICE_APPS.map(function (v) {
        var inst = !!have[v.pkg];
        return '<div class="glass card voiceopt"><div class="row" style="gap:10px;align-items:baseline"><b class="grow">' + esc(v.name) + '</b><span class="chip sm">' + esc(v.badge) + '</span></div>' +
          '<p class="small" style="margin:6px 0 8px;color:var(--text2)">' + esc(v.what) + '</p>' +
          '<ol class="small">' + v.steps.map(function (st) { return '<li>' + st.replace('{lang}', esc(name)) + '</li>'; }).join('') + '</ol>' +
          (inst ? '<div class="row" style="gap:8px"><span class="small" style="color:var(--teal)">' + IC.check + ' Installed</span><button class="btn small" data-open="' + v.pkg + '">Open it to add the voice</button></div>'
                : '<button class="btn small primary" data-store="' + v.pkg + '" data-web="' + esc(v.web) + '">' + esc(v.store) + '</button>') + '</div>';
      }).join('') +
      '<p class="muted small" style="margin:12px 0 6px">Still silent after installing? In Android Settings → Text-to-speech output, tap the app once under Preferred engine to switch it on, then come back.</p>' +
      '<div class="btnrow"><button class="btn" data-a="settings">Speech settings</button><button class="btn primary" data-a="again">Check again</button></div>';
    E.ui.sheet(html, function (el) {
      el.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return;
        E.haptic('tap');
        if (b.dataset.store) { E.Bridge.call('openStore', { pkg: b.dataset.store, web: b.dataset.web }); return; }
        if (b.dataset.open) { var r = E.Bridge.call('openApp', { pkg: b.dataset.open }) || {}; if (!r.ok) E.Bridge.call('ttsSettings'); return; }
        if (b.dataset.a === 'settings') { E.Bridge.call('ttsSettings'); return; }
        if (b.dataset.a === 'again') {
          E.Bridge.call('ttsRefresh'); b.disabled = true; b.textContent = 'Checking…';
          setTimeout(function () {
            var i2 = A.voiceInfo(lang);
            if (i2.ready) { E.ui.closeSheet(); E.haptic('success'); E.ui.toast(name + ' voice found. You\'re set.'); warned[lang] = 0; shown[lang] = 0; E.refresh(); }
            else { E.ui.closeSheet(); setTimeout(function () { A.voiceHelp(lang); E.ui.toast(i2.starting ? 'Still starting up; try again in a moment' : 'No ' + name + ' voice found yet'); }, 300); }
          }, 2500);
        }
      });
    });
  };
  // when Engram comes back to the front (after installing a voice app), look again
  document.addEventListener('visibilitychange', function () { if (!document.hidden && E.Bridge.native && Object.keys(shown).length) E.Bridge.call('ttsRefresh'); });

  A.stop = function () {
    clearTimeout(waiting);
    if (player) { try { player.pause(); } catch (e) {} player = null; }
    if (E.Bridge.native) E.Bridge.call('stopSpeech');
    else if (window.speechSynthesis) window.speechSynthesis.cancel();
  };
  var specs = [], specAt = {}; // every different sound once, so a button keeps its own however many are drawn
  /** HTML for a play button (+ slow button). Clicks are handled by A.bind on any container. */
  A.html = function (spec, cid, opts) {
    if (!spec) return '';
    opts = opts || {};
    var id = JSON.stringify([spec, cid]), i = specAt[id];
    if (i == null) i = specAt[id] = specs.push({ spec: spec, cid: cid }) - 1;
    return '<span class="aud' + (opts.big ? ' big' : '') + '"><button class="audbtn" data-aud="' + i + '" aria-label="Play">' + IC.speaker + '</button>' +
      (opts.slow === false ? '' : '<button class="audbtn slow" data-aud="' + i + '" data-slow="1" aria-label="Play slowly">' + IC.turtle + '</button>') + '</span>';
  };
  A.bind = function (el) {
    el.addEventListener('click', function (e) {
      var b = e.target.closest('[data-aud]'); if (!b) return;
      e.stopPropagation();
      var s = specs[+b.dataset.aud]; if (!s) return;
      E.haptic('tick'); A.play(s.spec, s.cid, !!b.dataset.slow);
      b.classList.add('playing'); setTimeout(function () { b.classList.remove('playing'); }, 900);
    });
  };
  A.bind(document.body);

  /* ================= Vocabulary =================
   * course.vocab: [{ id, word, reading?, meaning, accept?: [], audio?, example?, exampleMeaning?, lesson? }]
   * course.language: BCP-47 tag for text-to-speech ("zh-CN", "es-ES", …)
   * course.vocabTyped: true → "how do you say…" is typed (alphabetic languages); otherwise chosen from 4
   * Every word is reviewed on its own, in up to three directions:
   *   r  recognise: see the word → pick the meaning
   *   p  produce:   see the meaning → produce the word
   *   l  listen:    hear the word → pick the meaning (needs audio: a file or course.language)
   */
  var VO = E.Vocab = {};
  VO.list = function (cid) { var m = E.courses()[cid]; return (m && m.vocab) || []; };
  VO.get = function (cid, id) { return VO.list(cid).filter(function (v) { return v.id === id; })[0] || null; };
  VO.audioOf = function (cid, v) {
    if (!v) return null;
    if (v.audio) return v.audio;
    var m = E.courses()[cid];
    return m && m.language ? { text: v.word, lang: m.language } : null;
  };
  VO.dirs = function (cid, v) {
    var d = VO.audioOf(cid, v) ? ['r', 'l', 'p'] : ['r', 'p'], m = E.courses()[cid];
    if (m && m.vocabWrite && /[\u3400-\u9FFF]/.test(v.word)) d.push('w'); // write it by hand
    return d;
  };
  /** Words a lesson teaches: entries with "lesson": id, plus ids listed in the lesson's "words" steps. */
  VO.forLesson = function (cid, lesson) {
    var ids = {};
    VO.list(cid).forEach(function (v) { if (v.lesson === lesson.id) ids[v.id] = 1; });
    (lesson.steps || []).forEach(function (s) { if (s && s.type === 'words') (s.ids || []).forEach(function (i) { ids[i] = 1; }); });
    return Object.keys(ids);
  };
  function pickOthers(cid, v, n, field) {
    var all = VO.list(cid).filter(function (x) { return x.id !== v.id && L.norm(x[field]) !== L.norm(v[field]); });
    var same = all.filter(function (x) { return x.lesson && x.lesson === v.lesson; });
    var rest = all.filter(function (x) { return same.indexOf(x) < 0; });
    return L.shuffle(same).concat(L.shuffle(rest)).slice(0, n);
  }
  function wordHtml(v, showReading) {
    return '<span class="vw">' + esc(v.word) + '</span>' + (showReading && v.reading ? '<span class="vr">' + esc(v.reading) + '</span>' : '');
  }
  /** A generated question for one word and direction (a normal step object the player can show). */
  VO.step = function (cid, v, dir) {
    var m = E.courses()[cid] || {}, audio = VO.audioOf(cid, v), others;
    var explain = '**' + v.word + '**' + (v.reading ? ' · ' + v.reading : '') + ' — ' + v.meaning +
      (v.example ? '\n\n> ' + v.example + (v.exampleMeaning ? '\n> *' + v.exampleMeaning + '*' : '') : '');
    var base = { id: 'vocab:' + v.id + ':' + dir, _key: 'vocab:' + v.id + ':' + dir, explain: explain, gloss: false, review: true, _vocab: v, _audioAfter: audio };
    if (dir === 'w') return Object.assign(base, { type: 'write', label: 'Write it', mode: 'recall', chars: v.word, prompt: 'Write **' + v.meaning + '**' + (v.reading ? ' (' + v.reading + ')' : '') + '.' });
    if (dir === 'p' && m.vocabTyped) {
      return Object.assign(base, { type: 'input', label: 'Say it', prompt: 'How do you say **' + v.meaning + '**?', answer: v.word, accept: (v.accept || []).concat(v.reading ? [v.reading] : []) });
    }
    if (dir === 'p') {
      others = pickOthers(cid, v, 3, 'word');
      if (!others.length) return null;
      var opts = [v].concat(others);
      return Object.assign(base, { type: 'choice', label: 'Say it', prompt: 'How do you say **' + v.meaning + '**?', options: opts.map(function (x) { return x.word + (x.reading ? ' · ' + x.reading : ''); }), answer: 0, _optionAudio: opts.map(function (x) { return VO.audioOf(cid, x); }) });
    }
    others = pickOthers(cid, v, 3, 'meaning');
    if (!others.length) return null;
    var mopts = [v].concat(others).map(function (x) { return x.meaning; });
    if (dir === 'l') return Object.assign(base, { type: 'choice', label: 'Listen', prompt: 'What does this mean?', audio: audio, autoplay: true, options: mopts, answer: 0, _audioAfter: null });
    return Object.assign(base, { type: 'choice', label: 'What does it mean?', prompt: '', _wordPrompt: wordHtml(v, !!m.vocabShowReading), options: mopts, answer: 0 });
  };
  /** Bring a lesson's words into review (called when the lesson is finished). */
  VO.introduce = function (cid, lesson, introduce) {
    VO.forLesson(cid, lesson).forEach(function (id) {
      var v = VO.get(cid, id); if (!v) return;
      VO.dirs(cid, v).forEach(function (d, i) { introduce(cid + '|vocab|' + id + '|' + d, i === 0 ? 1 : 2); });
    });
  };
  /** Words unlocked so far, with how well each is known (0–1: the weakest direction's recall chance today). */
  VO.progress = function (cid) {
    var S = E.state(), today = E.today();
    return VO.list(cid).map(function (v) {
      var ks = VO.dirs(cid, v).map(function (d) { return cid + '|vocab|' + v.id + '|' + d; }).filter(function (k) { return S.srs[k]; });
      if (!ks.length) return { v: v, known: null };
      var r = Math.min.apply(null, ks.map(function (k) { return L.isNew(S.srs[k]) ? 0 : L.retrievability(S.srs[k], today); }));
      return { v: v, known: r };
    });
  };

  /* ---------- "words" teaching step ---------- */
  VO.renderWords = function (s, el, entry) {
    var cid = entry.cid, items = (s.ids || []).map(function (id) { return VO.get(cid, id); }).filter(Boolean);
    el.innerHTML = (s.md ? '<div class="md">' + MD.render(s.md, entry.base) + '</div>' : '') + '<div class="words">' + items.map(function (v) {
      return '<div class="wcard glass"><div class="row"><div class="grow">' + wordHtml(v, true) + '<div class="vm">' + esc(v.meaning) + '</div></div>' + A.html(VO.audioOf(cid, v), cid) + '</div>' +
        (v.example ? '<div class="vex"><div>' + esc(v.example) + '</div>' + (v.exampleMeaning ? '<div class="muted">' + esc(v.exampleMeaning) + '</div>' : '') + '</div>' : '') + '</div>';
    }).join('') + '</div>';
    if (s.autoplay !== false && items[0]) setTimeout(function () { if (el.isConnected && E.Player.isOpen()) A.play(VO.audioOf(cid, items[0]), cid); }, 400);
  };

  /* ---------- Tap-to-gloss ---------- */
  var reCache = {};
  function glossRe(cid) {
    var m = E.courses()[cid]; if (!m || !m.vocab || !m.vocab.length || m.gloss === false) return null;
    var key = cid + '|' + (m.version || '') + '|' + m.vocab.length;
    if (reCache[key]) return reCache[key];
    var words = m.vocab.map(function (v) { return v.word; }).filter(Boolean).sort(function (a, b) { return b.length - a.length; });
    var parts = words.map(function (w) {
      var e = w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      return /[A-Za-zÀ-ÿĀ-žЀ-ӿ]/.test(w) ? '(?<![\\p{L}\\p{M}])' + e + '(?![\\p{L}\\p{M}])' : e; // whole words for alphabetic scripts
    });
    try { reCache[key] = new RegExp(parts.join('|'), 'gu'); } catch (e) { reCache[key] = null; }
    return reCache[key];
  }
  /** Make course vocabulary inside `root` tappable (skips math, code, buttons and anything marked .nogloss). */
  VO.gloss = function (root, cid) {
    var re = glossRe(cid); if (!re || !root) return;
    var m = E.courses()[cid], byWord = {};
    m.vocab.forEach(function (v) { if (!byWord[v.word]) byWord[v.word] = v; });
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) { return n.parentNode.closest('.katex, code, pre, button, .gl, .nogloss, .vw, input, textarea') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; }
    });
    var nodes = [], n;
    while ((n = walker.nextNode())) { re.lastIndex = 0; if (re.test(n.nodeValue)) nodes.push(n); }
    nodes.forEach(function (t) {
      var frag = document.createDocumentFragment(), s = t.nodeValue, last = 0, mm;
      re.lastIndex = 0;
      while ((mm = re.exec(s))) {
        if (mm.index > last) frag.appendChild(document.createTextNode(s.slice(last, mm.index)));
        var sp = document.createElement('span'); sp.className = 'gl'; sp.textContent = mm[0]; sp.dataset.gid = byWord[mm[0]] ? byWord[mm[0]].id : '';
        sp.dataset.gcid = cid; frag.appendChild(sp); last = mm.index + mm[0].length;
      }
      if (last < s.length) frag.appendChild(document.createTextNode(s.slice(last)));
      t.parentNode.replaceChild(frag, t);
    });
  };
  var pop = null;
  function closePop() { if (pop) { pop.remove(); pop = null; } }
  document.addEventListener('click', function (e) {
    var g = e.target.closest('.gl');
    if (!g) { if (pop && !e.target.closest('.glpop')) closePop(); return; }
    e.stopPropagation();
    var cid = g.dataset.gcid, v = VO.get(cid, g.dataset.gid); if (!v) return;
    closePop(); E.haptic('tick');
    pop = document.createElement('div'); pop.className = 'glpop glass';
    pop.innerHTML = '<div class="row"><div class="grow">' + wordHtml(v, true) + '<div class="vm">' + esc(v.meaning) + '</div></div>' + A.html(VO.audioOf(cid, v), cid, { slow: false }) + '</div>';
    document.body.appendChild(pop);
    var r = g.getBoundingClientRect(), w = Math.min(300, window.innerWidth - 24);
    pop.style.width = w + 'px';
    pop.style.left = Math.max(12, Math.min(window.innerWidth - w - 12, r.left + r.width / 2 - w / 2)) + 'px';
    var top = r.bottom + 8; if (top + 120 > window.innerHeight) top = r.top - 8 - pop.offsetHeight;
    pop.style.top = top + 'px';
    var au = VO.audioOf(cid, v); if (au) A.play(au, cid);
  }, true);
  window.addEventListener('scroll', closePop, true);
  E.closeGloss = closePop;
})();
