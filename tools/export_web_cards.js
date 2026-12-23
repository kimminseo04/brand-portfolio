// Writes the responsive card news as PNGs per topic and ratio: exports/cards_web/<topic>/<ratio>/<card>.png
// usage: node tools/export_web_cards.js   (run python3 generators/web/build.py first)
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const R = [['4x5_feed', '45', 1080, 1350], ['1x1_square', '11', 1080, 1080], ['9x16_story', '916', 1080, 1920], ['16x9_web', '169', 1920, 1080]];
const C = {nocturne: ['n1', 'n2', 'n3', 'n4'], muon: ['m1', 'm2', 'm3', 'm4', 'm5'], ranok: ['r1', 'r2', 'r3']};
const TOPIC = {nocturne: '1_주류_NOCTURNE', muon: '2_홈리빙_MUON', ranok: '3_숙소_RANOK'};
(async () => {
  const b = await chromium.launch();
  for (const [br, ids] of Object.entries(C)) for (const [dir, r, w, h] of R) {
    const p = await b.newPage({viewport: {width: w, height: h}});
    const out = path.join('exports', 'cards_web', TOPIC[br], dir); fs.mkdirSync(out, {recursive: true});
    for (const [i, id] of ids.entries()) {
      await p.goto('file://' + path.resolve('web/cards/' + br + '.html') + `?card=${id}&r=${r}`);
      await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
      await p.screenshot({path: path.join(out, `${String(i + 1).padStart(2, '0')}_${id}.jpg`), type: 'jpeg', quality: 92});
    }
    await p.close();
  }
  await b.close(); console.log('exports/cards_web written');
})();
