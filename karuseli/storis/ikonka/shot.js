const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [h,o] of [['ikonka.html','ikonka_karty.jpg'],['ikonka_box.html','ikonka_korobka.jpg']]){await p.goto('file://'+__dirname+'/'+h);await p.screenshot({path:__dirname+'/'+o,type:'jpeg',quality:92});}await b.close()})();
