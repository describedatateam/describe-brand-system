const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of ['s1','g1','g2','m1','y1','a1','a2','e1','e2','a3','a4']){await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:n+'.png',clip:{x:0,y:0,width:1080,height:1350}});}
await b.close();})();
