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
const kto=`<text x="440" y="510" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="320" fill="${D}">кто</text>
<text x="440" y="670" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="140" fill="${D}">такие</text>
<text x="790" y="650" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="440" fill="${D}">?</text>`;
const svg=(icon)=>`<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080"><rect width="1080" height="1080" fill="${BG}"/>${sparks}${icon.startsWith('<text')?icon:`<g transform="translate(540 540) scale(1.35) translate(-540 -530)">${icon}</g>`}</svg>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
for(const [n,i] of [['lotos',lotus],['flejta',flute],['kto',kto]]){await p.setContent(`<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&display=block" rel="stylesheet"><body style="margin:0">${svg(i)}</body>`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);await p.screenshot({path:`krishnaity_${n}.png`});}
await b.close();})();
