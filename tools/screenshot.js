// 렌더링 점검: preview/의 모든 아트보드를 스크린샷으로 찍고 넘침을 보고한다.
// 사용: python3 tools/preview.py && node tools/screenshot.js . shots/

const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.resolve(process.argv[2] || '.'), out = path.resolve(process.argv[3] || 'shots'); fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const report = [];
  for (const brand of ['nocturne','muon','ranok']) {
    const canvas = JSON.parse(fs.readFileSync(path.join(root,'canvases',brand,'canvas.json')));
    for (const [f, bd] of Object.entries(canvas.boards)) {
      const name = f.replace('.dc.html','');
      const p = await b.newPage({ viewport: { width: bd.w, height: Math.min(bd.h, 1400) }, deviceScaleFactor: 1 });
      await p.goto('file://' + path.join(root,'preview',brand,name+'.html'));
      await p.waitForTimeout(1500);
      const info = await p.evaluate((W) => {
        const sh = document.documentElement.scrollHeight, sw = document.documentElement.scrollWidth;
        // text overflowing its box
        const of = [];
        for (const el of document.querySelectorAll('body *')) {
          if (!el.childNodes.length) continue;
          const hasText = [...el.childNodes].some(n => n.nodeType===3 && n.textContent.trim());
          if (!hasText) continue;
          if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflow !== 'visible') of.push(el.textContent.trim().slice(0,40));
          const r = el.getBoundingClientRect();
          if (r.right > W + 2 || r.left < -2) of.push('OUT:' + el.textContent.trim().slice(0,40));
        }
        return { sh, sw, of: of.slice(0,8) };
      }, bd.w);
      report.push(`${brand}/${name} board=${bd.w}x${bd.h} page=${info.sw}x${info.sh} ${info.of.length? 'ISSUES '+JSON.stringify(info.of):''}`);
      await p.screenshot({ path: path.join(out, `${brand}_${name}.png`), fullPage: true });
      await p.close();
    }
  }
  console.log(report.join('\n'));
  await b.close();
})();
