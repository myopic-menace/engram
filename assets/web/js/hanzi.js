/* Engram handwriting: write Chinese characters with stroke-order checking (Hanzi Writer, MIT;
   stroke data from Make Me a Hanzi, shipped inside each course as strokes/<character>.json). */
(function () {
  'use strict';
  var E = window.Engram, MD = window.EngramMD, IC = window.ICON;
  var esc = MD.esc;
  var H = E.Hanzi = {};
  var HAN = /[㐀-鿿豈-﫿]/;
  H.chars = function (str) { return Array.from(String(str || '')).filter(function (c) { return HAN.test(c); }); };
  function loader(cid) {
    return function (ch, onLoad, onError) {
      fetch(E.url(cid, 'strokes/' + ch + '.json')).then(function (r) { if (!r.ok) throw new Error('missing'); return r.json(); }).then(onLoad).catch(function () { onError('No stroke data for ' + ch); });
    };
  }
  function grid() {
    return '<svg class="hzgrid" viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M0 0L100 100M100 0L0 100M50 0V100M0 50H100" /></svg>';
  }
  /**
   * step: { chars or char, mode: "trace" | "recall", prompt? }
   * trace: the faint outline is shown (learning); recall: blank square, a hint after 2 wrong strokes (practice).
   */
  H.render = function (s, el, entry, c, footer, record, showFeedback) {
    var cur = E.Player._cur, chars = H.chars(s.chars || s.char), mode = s.mode === 'recall' ? 'recall' : 'trace';
    var v = s._vocab || (E.Vocab.list(entry.cid).filter(function (x) { return x.word === chars.join(''); })[0]);
    if (!window.HanziWriter || !chars.length) { el.innerHTML = '<div class="err">Handwriting is not available for this step.</div>'; c.graded = false; return c; }
    c.custom = true;
    var size = Math.min(280, Math.max(200, (el.clientWidth || 340) - 40));
    el.innerHTML = (v && !s.prompt ? '<div class="hzinfo"><b>' + esc(v.meaning) + '</b>' + (v.reading ? ' · <span class="vr" style="display:inline">' + esc(v.reading) + '</span>' : '') + '</div>' : '') +
      '<div class="hzrow">' + chars.map(function (ch, i) { return '<span class="hzdot' + (i ? '' : ' on') + '"></span>'; }).join('') + '</div>' +
      '<div class="hzbox glass" style="width:' + size + 'px;height:' + size + 'px">' + grid() + '<div class="hzw"></div></div>' +
      '<div class="hzbar"><button class="btn small ghost" data-watch>' + IC.play + 'Watch</button>' + (E.Vocab.audioOf(entry.cid, v) ? E.Audio.html(E.Vocab.audioOf(entry.cid, v), entry.cid, { slow: false }) : '') + '<span class="muted small hzmsg">' + (mode === 'trace' ? 'Trace each stroke in order.' : 'Write it from memory. A hint appears after two misses.') + '</span></div>';
    var k = 0, mistakes = 0, watched = false, writer = null, cs = getComputedStyle(document.getElementById('player'));
    var acc = (cs.getPropertyValue('--cacc') || '#C3D4FF').trim();
    footer('Write the character' + (chars.length > 1 ? 's' : ''), false);
    function start() {
      if (!el.isConnected) return; // left this screen meanwhile
      var host = el.querySelector('.hzw'); host.innerHTML = '';
      writer = window.HanziWriter.create(host, chars[k], {
        width: size, height: size, padding: 14, showCharacter: false, showOutline: mode === 'trace',
        strokeColor: '#F4F6FA', outlineColor: 'rgba(255,255,255,.16)', drawingColor: acc, highlightColor: '#9FFFE6',
        drawingWidth: 22, strokeAnimationSpeed: 1.2, delayBetweenStrokes: 180, showHintAfterMisses: mode === 'recall' ? 2 : 1,
        charDataLoader: loader(entry.cid), onLoadCharDataError: function () { el.querySelector('.hzmsg').textContent = 'Stroke data for ' + chars[k] + ' is missing from this course.'; footer('Skip', true, function () { done(true); }); }
      });
      writer.quiz({
        onMistake: function () { E.haptic('error'); },
        onCorrectStroke: function () { E.haptic('tick'); if (cur()) cur().lastTouch = Date.now(); },
        onComplete: function (r) {
          mistakes += r.totalMistakes; E.haptic('success');
          k++;
          var dots = el.querySelectorAll('.hzdot'); if (dots[k - 1]) { dots[k - 1].classList.remove('on'); dots[k - 1].classList.add('done'); } if (dots[k]) dots[k].classList.add('on');
          if (k < chars.length) setTimeout(start, 650); else setTimeout(function () { done(false); }, 500);
        }
      });
    }
    function done(skipped) {
      var p = cur(); if (!p || p.checking || !el.isConnected) return;
      var ok = skipped || mistakes <= chars.length, grade = skipped ? 3 : mistakes === 0 ? 3 : ok ? 2 : 1;
      if (watched && mode === 'recall' && grade > 2) grade = 2; // watching the answer first counts like a hint
      p.checking = true;
      record(entry, ok, grade);
      showFeedback(entry, { correct: ok, answer: ok ? null : esc(chars.join('')), note: ok ? null : mistakes + ' strokes needed another try. Tap Watch next time to see the order first.' });
    }
    el.querySelector('[data-watch]').onclick = function () {
      E.haptic('tap'); if (!writer) return;
      watched = true;
      writer.cancelQuiz(); writer.showCharacter();
      writer.animateCharacter({ onComplete: function () { setTimeout(function () { if (!cur() || cur().checking || !el.isConnected) return; writer.hideCharacter(); start(); }, 500); } });
    };
    setTimeout(start, 50);
    c.destroy = function () { try { if (writer) writer.cancelQuiz(); } catch (e) {} };
    return c;
  };
})();
