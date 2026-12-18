const {chromium}=require('playwright');const fs=require('fs');
const L={
glow:`<div class=a style="left:90px;top:385px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95) 0,rgba(255,240,246,.7) 35%,rgba(252,246,241,0) 68%)"></div>`,
cl:`<div class=cw style="left:70px;top:585px;transform:rotate(-16deg)"><img src="38.jpg" style="height:460px;border-radius:21px"></div><i class=a style="left:120px;top:565px;width:170px;height:46px;background:rgba(243,223,166,.9);transform:rotate(-24deg)"></i>`,
cr:`<div class=cw style="left:700px;top:605px;transform:rotate(14deg)"><img src="37.jpg" style="height:440px;border-radius:20px"></div>`,
box:`<div class=a style="left:250px;top:395px"><img src="sad_box.webp" style="height:860px;filter:drop-shadow(0 40px 40px rgba(122,31,61,.4))"></div>`,
st:`<div class=a style="left:770px;top:465px;width:230px;height:230px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FBEBB5,#E8C25E);box-shadow:0 14px 26px -10px rgba(122,31,61,.45);transform:rotate(10deg);display:flex;align-items:center;justify-content:center;text-align:center;font:400 31px/1.15 K;color:#7A1F3D">40 карт,<br>нарисованных<br>от руки</div>`,
sp:`<div class=a style="left:110px;top:415px"><svg viewBox="-50 -50 100 100" width=70><path d="M0-48C4-12 12-4 48 0 12 4 4 12 0 48-4 12-12 4-48 0-12-4-4-12 0-48Z" fill="#EBCF7E"/></svg></div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const k in L){fs.writeFileSync('l.html',`<html><head><meta charset=utf-8><style>@font-face{font-family:K;src:url(kurale.woff2)}*{margin:0}body{background:transparent;width:1080px;height:1350px;position:relative;overflow:hidden}.a,.cw{position:absolute}.cw img{display:block;box-shadow:0 26px 44px -18px rgba(122,31,61,.45)}</style></head><body>${L[k]}</body></html>`);
await p.goto('file://'+process.cwd()+'/l.html');await p.waitForTimeout(300);await p.screenshot({path:'L_'+k+'.png',omitBackground:true});}
await b.close();})();
