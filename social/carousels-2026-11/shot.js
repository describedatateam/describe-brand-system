const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const dir=path.join(__dirname,process.argv[2]||'out');for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.html')).sort()){
await p.goto('file://'+path.join(dir,f));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
await p.screenshot({path:path.join(dir,f.replace('.html','.png'))});}await b.close();})();
