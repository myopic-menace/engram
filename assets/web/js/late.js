/* Libraries that only some lessons need: the maths and chemistry typesetting and the handwriting. Reading them took a tenth
   of every start, so each is read the first time something asks for it (window.katex, window.HanziWriter). */
(function () {
  'use strict';
  function read(file) {
    var x = new XMLHttpRequest(); x.open('GET', file, false); x.send();
    if (x.status !== 200 || !x.responseText) throw new Error(file + ': ' + x.status);
    (0, eval)(x.responseText + '\n//# sourceURL=' + file);
  }
  function late(name, files) {
    Object.defineProperty(window, name, { configurable: true, enumerable: true, get: function () {
      delete window[name]; // from here on it is an ordinary value, which the library sets itself
      try { files.forEach(read); } catch (e) { console.error(e); if (!window[name]) late(name, files); return undefined; }
      return window[name];
    } });
  }
  late('katex', ['/sdk/katex/katex.min.js', '/sdk/katex/mhchem.min.js']);
  late('HanziWriter', ['js/vendor/hanzi-writer.min.js']);
})();
