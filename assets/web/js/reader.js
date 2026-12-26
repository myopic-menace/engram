/* Reads the words on a picture, on the phone itself (Tesseract, in assets/sdk/read). Loaded only when a picture is labeled.
   Everything is fetched here and handed to the worker whole, because a worker's own requests don't reach the app's files on every phone. */
(function () {
  'use strict';
  var E = window.Engram, R = E.Reader = {}, worker = null, loading = null, rest = null, id = 0, wait = {};
  function code() {
    /* global self, TesseractCore */
    var api = null, M = null;
    self.onmessage = function (e) {
      var d = e.data;
      if (d.wasm) {
        TesseractCore({ wasmBinary: d.wasm, print: function () {}, printErr: function () {} }).then(function (m) {
          M = m; M.FS.writeFile('/eng.traineddata', new Uint8Array(d.eng)); api = new M.TessBaseAPI();
          if (api.Init('/', 'eng', 1)) throw new Error('Init');
          api.SetVariable('user_defined_dpi', '150'); self.postMessage({ ready: 1 });
        }).catch(function (x) { self.postMessage({ failed: String(x) }); });
        return;
      }
      try {
        M.FS.writeFile('/input', new Uint8Array(d.png));
        api.SetVariable('tessedit_pageseg_mode', String(d.mode)); api.SetVariable('thresholding_method', String(d.local || 0)); if (api.SetImageFile(1, 0) === 1) throw new Error('Image');
        api.Recognize(null); var t = api.GetTSVText(); api.Clear(); self.postMessage({ id: d.id, tsv: t });
      } catch (x) { self.postMessage({ id: d.id, tsv: '', error: String(x) }); }
    };
  }
  function file(name) { return fetch('/sdk/read/' + name).then(function (r) { if (!r.ok) throw new Error('Missing ' + name); return r; }); }
  function start() {
    if (loading) return loading;
    loading = Promise.all([file('core.js').then(function (r) { return r.text(); }), file('core.wasm').then(function (r) { return r.arrayBuffer(); }),
      file('eng.bin').then(function (r) { return new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); })]).then(function (f) {
      return new Promise(function (res, rej) {
        var url = URL.createObjectURL(new Blob([f[0], '\n;(', code.toString(), ')();'], { type: 'text/javascript' })), w = new Worker(url), late = setTimeout(function () { rej(new Error('Reader too slow to start')); }, 20000);
        w.onmessage = function (e) {
          var d = e.data; if (d.ready) { clearTimeout(late); URL.revokeObjectURL(url); worker = w; res(); return; }
          if (d.failed) { clearTimeout(late); rej(new Error(d.failed)); return; }
          var f2 = wait[d.id]; delete wait[d.id]; if (f2) f2(d.tsv);
        };
        w.onerror = function (e) { clearTimeout(late); rej(new Error(e.message || 'Reader stopped')); stop(); };
        w.postMessage({ wasm: f[1], eng: f[2] }, [f[1], f[2]]);
      });
    });
    loading.catch(function () { loading = null; });
    return loading;
  }
  function stop() { if (worker) worker.terminate(); worker = null; loading = null; Object.keys(wait).forEach(function (k) { wait[k](''); }); wait = {}; }
  /** The words on a canvas: [{ x, y, w, h, text, sure }]. mode: 11 = words anywhere, 7 = one line, 6 = one block. */
  R.words = function (canvas, mode, local) {
    clearTimeout(rest);
    return start().then(function () { return new Promise(function (res, rej) { canvas.toBlob(function (b) { if (b) b.arrayBuffer().then(res, rej); else rej(new Error('Picture')); }, 'image/png'); }); }).then(function (png) {
      return new Promise(function (res) { var n = ++id; wait[n] = res; worker.postMessage({ id: n, png: png, mode: mode || 11, local: local || 0 }, [png]); });
    }).then(function (tsv) {
      clearTimeout(rest); rest = setTimeout(function () { if (!Object.keys(wait).length) stop(); }, 60000); // gives its memory back
      return String(tsv).split('\n').map(function (l) { return l.split('\t'); }).filter(function (c) { return c[0] === '5' && (c[11] || '').trim(); }).map(function (c) { return { x: +c[6], y: +c[7], w: +c[8], h: +c[9], sure: +c[10], text: c[11].trim() }; });
    });
  };
  R.stop = stop;
})();
