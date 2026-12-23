// 포트폴리오 최종본용 화면 캡처와 PDF 출력.
// 사용:
//   node tools/portfolio_capture.js shots   → portfolio/_src/ 에 웹 화면·STILL 상세 캡처 (python3 tools/portfolio.py 전에)
//   node tools/portfolio_capture.js pdf     → portfolio/portfolio.pdf (python3 tools/portfolio.py 뒤에)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..');
const src = path.join(root, 'portfolio', '_src');

async function settle(p) {
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(1200);
}

async function shots(b) {
  fs.mkdirSync(src, { recursive: true });
  // STILL 상세 (보드 전체, 860 폭)
  {
    const p = await b.newPage({ viewport: { width: 860, height: 1400 }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.join(root, 'preview/muon/Detail_Still.html'), { waitUntil: 'networkidle' });
    await settle(p);
    await p.screenshot({ path: path.join(src, 'muon_Detail_Still.png'), fullPage: true });
    await p.close();
  }
  // MUON 반응형 웹 (WARM WEEK 없는 버전): 홈페이지·SLOW SUPPER 상세, PC 1440 전체
  for (const [file, name] of [['web/muon/index.html', 'muon_web_home'], ['web/muon/slow-supper.html', 'muon_web_supper']]) {
    const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
    await p.goto('file://' + path.join(root, file), { waitUntil: 'networkidle' });
    await settle(p);
    // 아래로 한 번 훑어 지연 로딩·등장 효과를 모두 끝낸 뒤 맨 위에서 전체를 찍음
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 700) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } scrollTo(0, 0); });
    await p.waitForTimeout(800);
    await p.evaluate(() => { for (const el of document.querySelectorAll('body *')) {
      const pos = getComputedStyle(el).position; if (pos === 'fixed' || pos === 'sticky') el.style.position = 'absolute'; } });
    await p.screenshot({ path: path.join(src, name + '.png'), fullPage: true });
    await p.close();
  }
  // RANOK 홈페이지: 서비스 기획 해결 화면 (PC 1440, 모바일 390)
  const sections = ['compare', 'faq', 'reserve'];  // 첫 화면은 아래에서 화면 크기 그대로 찍음
  for (const [w, tag] of [[1440, 'pc'], [390, 'm']]) {
    const p = await b.newPage({ viewport: { width: w, height: w === 390 ? 844 : 900 }, deviceScaleFactor: w === 390 ? 2 : 1 });
    await p.goto('file://' + path.join(root, 'web/ranok/index.html'), { waitUntil: 'networkidle' });
    await settle(p);
    // 스크롤로 나타나는 요소를 모두 보이게
    await p.addStyleTag({ content: '*{transition:none!important;animation:none!important} .rv,.reveal,[data-reveal]{opacity:1!important;transform:none!important}' });
    await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(400);
    await p.screenshot({ path: path.join(src, `ranok_${tag}_hero.png`) });
    // 구역 캡처에는 고정 메뉴·떠 있는 상담 버튼이 겹치지 않게 숨김 (첫 화면 캡처에는 남김)
    await p.evaluate(() => { for (const el of document.querySelectorAll('body *')) {
      const pos = getComputedStyle(el).position; if (pos === 'fixed' || pos === 'sticky') el.style.visibility = 'hidden'; } });
    for (const id of sections) {
      const el = await p.$('#' + id);
      if (!el) { console.log('missing #' + id); continue; }
      await el.scrollIntoViewIfNeeded();
      await p.waitForTimeout(400);
      await el.screenshot({ path: path.join(src, `ranok_${tag}_${id}.png`) });
    }
    await p.close();
  }
  console.log('shots ->', path.relative(root, src));
}

async function pdf(b) {
  const p = await b.newPage();
  await p.goto('file://' + path.join(root, 'portfolio/index.html'), { waitUntil: 'networkidle' });
  await settle(p);
  await p.emulateMedia({ media: 'print' });
  const out = path.join(root, 'portfolio', 'portfolio.pdf');
  await p.pdf({ path: out, format: 'A4', printBackground: true, margin: { top: '0', bottom: '0', left: '0', right: '0' } });
  console.log('pdf ->', path.relative(root, out), (fs.statSync(out).size / 1e6).toFixed(1) + 'MB');
}

(async () => {
  const mode = process.argv[2];
  const b = await chromium.launch();
  if (mode === 'shots') await shots(b);
  else if (mode === 'pdf') await pdf(b);
  else console.log('usage: node tools/portfolio_capture.js shots|pdf');
  await b.close();
})();
