global.BUYER=1; const own=require('./ownc.js');
(async()=>{const {b,c,p,stop}=await own(true,7); const M=[];const mark=n=>M.push([n,Date.now()/1000]);const w=ms=>p.waitForTimeout(ms);
await p.goto('https://she-bot-production.up.railway.app/app?go=all',{waitUntil:'networkidle'});await w(2500);
await p.getByText('Метафорические карты').first().click(); await w(2500); mark('decks');
await p.addStyleTag({content:'#free [data-free=yaz]{display:none!important} #free [data-free=sad]{grid-column:1/-1;justify-self:center;margin:0 auto;max-width:50%}'}); await p.evaluate(()=>document.querySelector('#freeBtn').click()); mark('free'); await w(3000); await p.screenshot({path:'c1.jpg',type:'jpeg'});
await p.evaluate(()=>document.querySelector('#freeClose').click()); await w(1200);
await p.touchscreen.tap(840,1380); mark('sad'); await w(1300); mark('drag'); await p.mouse.move(585,1000); await p.mouse.down(); for(let i=1;i<=72;i++){const x=585+260*Math.sin(i/72*2*Math.PI); await p.mouse.move(x,1000); await w(40)} await p.mouse.up(); mark('dragend'); await w(1200); await p.mouse.wheel(0,500); mark('scroll'); await w(3000); await p.screenshot({path:'c2.jpg',type:'jpeg'});
await stop(); require('fs').rmSync('frb',{recursive:true,force:true}); await new Promise(r=>setTimeout(r,800)); require('fs').renameSync('fr','frb'); require('fs').writeFileSync('marksc.json',JSON.stringify(M)); await b.close()})();
