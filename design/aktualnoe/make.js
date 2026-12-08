const {chromium}=require('playwright');
const BG='#E9CED4',D='#74273E';
const spark=(x,y,s,c)=>`<path d="M${x} ${y-s} Q${x} ${y} ${x+s} ${y} Q${x} ${y} ${x} ${y+s} Q${x} ${y} ${x-s} ${y} Q${x} ${y} ${x} ${y-s}Z" fill="${c}"/>`;
const sparks=spark(300,330,34,'#fff')+spark(880,250,24,D)+spark(800,760,36,'#fff')+spark(270,770,22,'#fff')+spark(840,520,16,'#fff');
const lotus=`<g fill="${D}">
<path d="M540 330 C600 420 610 560 540 680 C470 560 480 420 540 330Z"/>
<path d="M540 680 C560 560 630 470 720 440 C730 560 660 650 540 680Z"/>
<path d="M540 680 C520 560 450 470 360 440 C350 560 420 650 540 680Z"/>
<path d="M540 690 C640 640 740 620 820 640 C770 700 660 720 540 690Z"/>
<path d="M540 690 C440 640 340 620 260 640 C310 700 420 720 540 690Z"/>
<rect x="330" y="720" width="420" height="22" rx="11"/></g>
<path d="M540 380 C570 450 572 560 540 640" stroke="${BG}" stroke-width="10" fill="none" stroke-linecap="round"/>`;
const flute=`<g transform="translate(0 60)"><g transform="rotate(28 640 400)">
<path d="M640 600 C560 520 560 300 640 230 C720 300 720 520 640 600Z" fill="${D}" stroke="${BG}" stroke-width="14"/>
<ellipse cx="640" cy="340" rx="44" ry="60" fill="${BG}"/><ellipse cx="640" cy="342" rx="24" ry="34" fill="${D}"/>
<path d="M640 410 L640 600" stroke="${BG}" stroke-width="7"/></g>
<g transform="rotate(-30 540 560)">
<rect x="250" y="530" width="580" height="56" rx="28" fill="${D}" stroke="${BG}" stroke-width="14"/>
${[430,500,570,640,710].map(x=>`<circle cx="${x}" cy="558" r="11" fill="${BG}"/>`).join('')}
<rect x="330" y="530" width="16" height="56" fill="${BG}"/></g></g>`;
const kto=`<g id="fit"><text id="k" x="0" y="0" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="300" fill="${D}">кто</text>
<text id="t" x="0" y="0" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="100" fill="${D}">такие</text>
<text id="q" x="0" y="0" text-anchor="start" font-family="Liberation Serif" font-weight="bold" font-size="100" fill="${D}">?</text></g>`;
const svg=(icon)=>`<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080"><rect width="1080" height="1080" fill="${BG}"/>${icon.startsWith('<g id')?spark(420,190,26,'#fff')+spark(700,900,30,'#fff')+spark(330,880,16,D):sparks}${icon.startsWith('<g id')?icon:`<g transform="translate(540 540) scale(1.35) translate(-540 -530)">${icon}</g>`}</svg>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
for(const [n,i] of [['lotos',lotus],['flejta',flute],['kto',kto]]){await p.setContent(`<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&display=block" rel="stylesheet"><body style="margin:0">${svg(i)}</body>`);await p.evaluate(()=>document.fonts.ready);if(n==='kto')await p.evaluate(()=>{const k=document.getElementById('k'),t=document.getElementById('t'),q=document.getElementById('q'),g=document.getElementById('fit');
t.setAttribute('font-size',300);k.setAttribute('font-size',300);
let tb=t.getBBox(),kb=k.getBBox();
const gap=20;k.setAttribute('y',tb.y-gap-(kb.y+kb.height)+0);kb=k.getBBox();
const H=tb.y+tb.height-kb.y;q.setAttribute('font-size',100);const q0=q.getBBox();q.setAttribute('font-size',125*H/q0.height);let qb=q.getBBox();
const SX=0.62;q.setAttribute('y',kb.y+H/2-(qb.y+qb.height/2));qb=q.getBBox();const qx=tb.x+tb.width+20;q.setAttribute('transform',`translate(${qx} 0) scale(${SX} 1) translate(${-qb.x} 0)`);
const QB={x:qx,y:qb.y,width:qb.width*SX,height:qb.height};
const kx=tb.x+tb.width/2;k.setAttribute('x',kx);kb=k.getBBox();
const els=[k.getBBox(),t.getBBox(),QB];const xs=els.flatMap(b=>[b.x,b.x+b.width]),ys=els.flatMap(b=>[b.y,b.y+b.height]);
const cx=(Math.min(...xs)+Math.max(...xs))/2,cy=(Math.min(...ys)+Math.max(...ys))/2;
let d=0;for(const b of els)for(const [x,y] of [[b.x,b.y],[b.x+b.width,b.y],[b.x,b.y+b.height],[b.x+b.width,b.y+b.height]])d=Math.max(d,Math.hypot(x-cx,y-cy));
const sc=565/d;g.setAttribute('transform',`translate(540 540) scale(${sc}) translate(${-cx} ${-cy})`);});await p.waitForTimeout(800);await p.screenshot({path:`krishnaity_${n}.png`});}
await b.close();})();
