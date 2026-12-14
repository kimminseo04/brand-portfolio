// B export: each preview at its board size with all text hidden (photos and drawn scenes only).
// Usage: node tools/export_b.js . exports/B
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const root=path.resolve(process.argv[2]||'.'),out=path.resolve(process.argv[3]||'exports/B');const b=await chromium.launch();
const css='[style*="background-clip:text"],[style*="background-clip: text"]{background:none!important} *{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;caret-color:transparent!important} input,button,select{border-color:transparent!important;background:transparent!important}';
for(const brand of ['nocturne','muon','ranok']){fs.mkdirSync(path.join(out,brand),{recursive:true});
 for(const f of fs.readdirSync(path.join(root,'preview',brand)).filter(f=>f.endsWith('.html')&&f!=='index.html')){
  const cj=JSON.parse(fs.readFileSync(path.join(root,'canvases',brand,'canvas.json'),'utf8')).boards[f.replace('.html','.dc.html')];
  const p=await b.newPage({viewport:{width:cj.w,height:Math.min(cj.h,1400)}}); // same viewport as screenshot.js: RANOK hero height follows vh
  await p.goto('file://'+path.join(root,'preview',brand,f),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);await p.addStyleTag({content:css});await p.waitForTimeout(300);
  const o=path.join(out,brand,f.replace('.html','.jpg'));
  const ph=await p.evaluate(()=>document.documentElement.scrollHeight);if(Math.abs(ph-cj.h)>2)console.warn('HEIGHT',brand,f,'page',ph,'board',cj.h);
  await p.screenshot({path:o,fullPage:true,type:'jpeg',quality:85,clip:{x:0,y:0,width:cj.w,height:Math.min(ph,cj.h)}});await p.close();
  const sz=await (async()=>{return cj.w+'x'+cj.h})();console.log(brand,f,sz);
 }}
await b.close();})();
