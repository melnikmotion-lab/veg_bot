const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const n of ['K']){await p.goto('file://'+__dirname+'/ikonka_vopros.html');await p.waitForTimeout(400);await p.screenshot({path:__dirname+'/ikonka_vopros.jpg',type:'jpeg',quality:92});}await b.close()})();
