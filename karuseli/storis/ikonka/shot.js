const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/ikonka.html');await p.screenshot({path:__dirname+'/ikonka_karty.jpg',type:'jpeg',quality:92});await b.close()})();
