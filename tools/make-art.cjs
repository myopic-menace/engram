#!/usr/bin/env node
/* Draws Today's art (Duskfall 2.0 "Fan") to assets/web/art/*.webp, using the drawing code in Ev's standard file.
     node tools/make-art.cjs path/to/Duskfall-Standard-2.0.html      (needs Playwright with Chromium)
   fan.webp       phone widths: 412 units across at 1080 px, 620 units tall so narrower screens still reach the fade
   fan-wide.webp  536 px and wider (landscape, tablets): 1100 CSS px across at 1.5x, the art held at 1.3 scale and centred */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const src = fs.readFileSync(process.argv[2], 'utf8');
const code = src.slice(src.indexOf('  var FRAG=`'), src.indexOf('  function art(cv){'));
const out = path.join(__dirname, '..', 'assets', 'web', 'art');
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage();
  for (const [name, w, h, k] of [['fan', 1080, Math.ceil(1080 * 620 / 412), 1080 / 412], ['fan-wide', 1650, 780, 1.95]]) {
    const url = await p.evaluate(([code, w, h, k]) => {
      const draw = new Function(code + ';return draw;')(), c = document.createElement('canvas');
      return draw(c, w, h, k) ? c.toDataURL('image/webp', 0.9) : null;
    }, [code, w, h, k]);
    if (!url) throw new Error('WebGL2 is not available');
    fs.writeFileSync(path.join(out, name + '.webp'), Buffer.from(url.split(',')[1], 'base64'));
  }
  await b.close();
})();
