const {chromium}=require('playwright');const n=require('./n.json');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=1;i<=n;i++){await p.goto('file://'+__dirname+'/storis_'+i+'.html');await p.waitForTimeout(600);
 await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>{}))));
 await p.screenshot({path:`${__dirname}/storis_${i}.jpg`,quality:90,type:'jpeg',clip:{x:0,y:0,width:1080,height:1920}});}
await b.close()})();
