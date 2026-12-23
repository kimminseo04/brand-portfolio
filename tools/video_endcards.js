// Renders the end cards for the three ad films: exports/video/cards/<key>_end_16x9.png and _9x16.png
const {chromium} = require('playwright'); const fs = require('fs'), path = require('path');
const films = JSON.parse(fs.readFileSync('docs/video/storyboard.json', 'utf8'));
const STY = {
  nocturne: {bg: '#0B0B0C', fg: '#EDE6DA', ac: '#B08D57', head: "'Playfair Display',serif", sub: 'Every mood has its own song.', subko: '모든 기분에는 저마다의 노래가 있어요.'},
  muon: {bg: '#E7E3DB', fg: '#2A2825', ac: '#8C4F2C', head: "'Cormorant Garamond',serif", sub: '無溫 · HOME LIVING', subko: '무온 · 홈리빙'},
  ranok: {bg: '#0E1A26', fg: '#ECE8DF', ac: '#D8C3A0', head: "Marcellus,serif", sub: '제주 서귀포 · 프라이빗 풀빌라 · 독채 3동'},
};
const FONTS = 'https://fonts.googleapis.com/css2?family=Playfair+Display:ital@0;1&family=Cormorant+Garamond:ital,wght@0,300;1,300&family=Marcellus&family=Noto+Sans+KR:wght@400;500&display=swap';
(async () => {
  const b = await chromium.launch();
  for (const f of films) {
    const end = f.shots.find(s => s.frame === 'END'); const s = STY[f.key];
    const name = f.name.replace('&', '&amp;');
    for (const [tag, w, h] of [['16x9', 1920, 1080], ['9x16', 1080, 1920]]) {
      const u = Math.min(w, h) / 100;
      const html = `<!doctype html><meta charset=utf-8><link href="${FONTS}" rel=stylesheet><style>
      body{margin:0;width:${w}px;height:${h}px;text-wrap:balance;background:${s.bg};color:${s.fg};display:grid;place-content:center;text-align:center;font-family:'Noto Sans KR',sans-serif;word-break:keep-all}
      .n{font:${u*2.2}px/1 ${s.head};letter-spacing:.3em;color:${s.ac};margin-bottom:${u*4}px}
      .e{font:italic ${u*(tag==='16x9'?6.4:7.4)}px/1.15 ${s.head};max-width:${w*0.84}px;margin:0 auto}
      .k{font-size:${u*2.6}px;margin-top:${u*2.4}px;opacity:.9}
      .s{font-size:${u*1.7}px;margin-top:${u*5}px;letter-spacing:.12em;opacity:.7}
      .sk{font-size:${u*1.6}px;margin-top:${u*.9}px;opacity:.7}
      .w{position:absolute;left:${u*6}px;right:${u*6}px;bottom:${u*4}px;font-size:${u*1.35}px;opacity:.75;line-height:1.5}
      </style><div class=n>${name}</div><div class=e>${end.en}</div><div class=k>${end.ko}</div><div class=s>${s.sub}</div>${s.subko ? `<div class=sk>${s.subko}</div>` : ''}<div class=w>${f.notice}</div>`;
      const p = await b.newPage({viewport: {width: w, height: h}});
      await p.setContent(html); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
      await p.screenshot({path: path.join('exports/video/cards', `${f.key}_end_${tag}.png`)}); await p.close();
    }
  }
  await b.close(); console.log('end cards written');
})();
