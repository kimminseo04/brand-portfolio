// Writes the responsive banners as JPGs per topic and ratio: exports/banners_web/<topic>/<ratio>/<banner>.jpg
// usage: node tools/export_web_banners.js   (run python3 generators/web/build.py first)
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const R = [['1x1_square_1080', '11', 1080, 1080, 1], ['1.91x1_landscape_1200x628@2x', '191', 1200, 628, 2], ['9x16_story_1080x1920', '916', 1080, 1920, 1]];
const C = {nocturne: ['gin', 'fizz', 'feliz', 'snow', 'glow', 'stac'], muon: ['still', 'supper', 'afterglow'], ranok: ['ranok']};
const TOPIC = {nocturne: '1_주류_NOCTURNE', muon: '2_홈리빙_MUON', ranok: '3_숙소_RANOK'};
(async () => {
  const b = await chromium.launch();
  for (const [br, ids] of Object.entries(C)) for (const [dir, r, w, h, d] of R) {
    const p = await b.newPage({viewport: {width: w, height: h}, deviceScaleFactor: d});
    const out = path.join('exports', 'banners_web', TOPIC[br], dir); fs.mkdirSync(out, {recursive: true});
    for (const [i, id] of ids.entries()) {
      await p.goto('file://' + path.resolve('web/banners/' + br + '.html') + `?b=${id}&r=${r}`);
      await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
      await p.screenshot({path: path.join(out, `${String(i + 1).padStart(2, '0')}_${id}.jpg`), type: 'jpeg', quality: 92});
    }
    await p.close();
  }
  await b.close(); console.log('exports/banners_web written');
})();
