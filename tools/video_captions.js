// Renders the subtitle / title overlays of the ad films as transparent PNGs:
// exports/video/caps/<ID>_16x9.png and <ID>_9x16.png  (run after generators/video/storyboard.py)
const {chromium} = require('playwright'); const fs = require('fs'), path = require('path');
const films = JSON.parse(fs.readFileSync('docs/video/storyboard.json', 'utf8'));
const TITLES = new Set(['NOCTURNE & CO.', 'RANOK', 'SIDE B', 'SIX MOODS']);
const FONT = {nocturne: "'Playfair Display',serif", muon: "'Cormorant Garamond',serif", ranok: "Marcellus,serif"};
const LINK = 'https://fonts.googleapis.com/css2?family=Playfair+Display:ital@0;1&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Marcellus&family=Noto+Sans+KR:wght@400;500&display=swap';
const esc = s => (s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;');
(async () => {
  const b = await chromium.launch(); const out = 'exports/video/caps'; fs.mkdirSync(out, {recursive: true});
  for (const f of films) for (const s of f.shots) {
    if (s.frame === 'END' || (!s.en && !s.ko)) continue;
    for (const [tag, w, h] of [['16x9', 1920, 1080], ['9x16', 1080, 1920]]) {
      const title = TITLES.has(s.en);
      const bar = f.key === 'muon' ? 0 : Math.round((1080 - 1920 / 2.39) / 2);
      let pos, en = '', ko = '';
      const ff = FONT[f.key];
      if (title) {
        pos = `top:0;bottom:0;left:0;right:0;display:grid;place-content:center;text-align:center`;
        en = `<div style="font:${tag === '16x9' ? 84 : 64}px/1 ${ff};white-space:nowrap;letter-spacing:${tag === '16x9' ? '.28em' : '.16em'};padding-left:.28em;color:#F3EEE4;text-shadow:0 2px 24px rgba(0,0,0,.6)">${esc(s.en)}</div>`;
        ko = s.ko ? `<div style="font:500 ${tag === '16x9' ? 26 : 34}px 'Noto Sans KR';letter-spacing:.2em;margin-top:22px;color:#F3EEE4;opacity:.85;text-shadow:0 2px 14px rgba(0,0,0,.6)">${esc(s.ko)}</div>` : '';
      } else if (tag === '16x9' && f.key !== 'muon') {
        pos = `left:0;right:0;bottom:0;height:${bar}px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center`;
        en = s.en ? `<div style="font:italic 34px/1.2 ${ff};color:#EFE9DE">${esc(s.en)}</div>` : '';
        ko = s.ko ? `<div style="font:400 22px/1.4 'Noto Sans KR';color:#CFC8BC;margin-top:6px">${esc(s.ko)}</div>` : '';
      } else if (tag === '16x9') {
        pos = `left:96px;bottom:72px;text-align:left`;
        en = s.en ? `<div style="font:400 30px/1.1 ${ff};letter-spacing:.32em;color:#FBF7F0;text-shadow:0 1px 12px rgba(0,0,0,.45)">${esc(s.en)}</div>` : '';
        ko = s.ko ? `<div style="font:400 22px/1.4 'Noto Sans KR';color:#FBF7F0;margin-top:8px;text-shadow:0 1px 10px rgba(0,0,0,.5)">${esc(s.ko)}</div>` : '';
      } else {
        pos = `left:0;right:0;bottom:0;padding:260px 72px 300px;text-align:center;background:linear-gradient(0deg,rgba(0,0,0,.62),rgba(0,0,0,.35) 60%,rgba(0,0,0,0))`;
        en = s.en ? `<div style="font:italic 52px/1.2 ${ff};color:#F6F1E8;text-shadow:0 2px 18px rgba(0,0,0,.65)">${esc(s.en)}</div>` : '';
        ko = s.ko ? `<div style="font:500 34px/1.45 'Noto Sans KR';color:#F6F1E8;margin-top:12px;text-shadow:0 2px 14px rgba(0,0,0,.7)">${esc(s.ko)}</div>` : '';
      }
      const html = `<!doctype html><meta charset=utf-8><link href="${LINK}" rel=stylesheet><style>html,body{margin:0;background:transparent;width:${w}px;height:${h}px;word-break:keep-all}</style><div style="position:absolute;${pos}">${en}${ko}</div>`;
      const p = await b.newPage({viewport: {width: w, height: h}});
      await p.setContent(html); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
      await p.screenshot({path: path.join(out, `${s.id}_${tag}.png`), omitBackground: true}); await p.close();
    }
  }
  await b.close(); console.log('captions written');
})();
