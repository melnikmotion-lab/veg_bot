const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+__dirname+'/prodazha.html');await p.pdf({path:__dirname+'/Prodazha.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})()
