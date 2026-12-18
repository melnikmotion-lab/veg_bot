const own=require('./own.js');
(async()=>{const SEED=+process.argv[2]||7; const REC=process.argv[3]==='rec'; const {b,c,p,stop}=await own(REC,SEED); const T0=Date.now()/1000; const M=[]; const mark=n=>{M.push([n,Date.now()/1000]);};
const w=ms=>p.waitForTimeout(ms); const tap=(x,y)=>p.touchscreen.tap(x*3,y*3);
const btn=async x=>{try{await p.getByRole('button',{name:x}).first().click({timeout:5000})}catch(e){await p.getByText(x).first().click({timeout:5000})}};
const imgs=async n=>{const r=await p.evaluate(()=>{const o=[];for(const e of document.querySelectorAll('#resBox *, #table *')){const q=e.getBoundingClientRect();if(q.width<30||q.bottom<0||q.top>2400)continue;const u=(e.src||'')+getComputedStyle(e).backgroundImage;const m=u.match(/\/s\/(\d\d)\./);if(m)o.push(m[1])}return [...new Set(o)]});console.log(n,JSON.stringify(r));};
const js=sel=>p.evaluate(s=>document.querySelector(s).click(),sel);
await p.goto('https://she-bot-production.up.railway.app/app?go=all',{waitUntil:'networkidle'}); await w(2500);
mark('main'); await w(1200); await p.getByText('Метафорические карты').first().click(); mark('decks'); await w(2500);
await tap(280,460); mark('sad_page'); await w(3000);
await btn('Открыть колоду'); await w(1200); await btn('Да, мне есть 18'); mark('topics'); await w(2500);
// 1: в закрытую
await tap(200,450); await w(1500); await btn('Понятно, начнём'); mark('closed'); await w(2500); await tap(200,215); await w(600);
await tap(60,330); mark("c1"); await w(700); await tap(335,250); await w(700); await tap(240,420); mark('c3'); await w(4000); mark('closed_res'); await imgs('closed_res');
await js('#finish'); await w(1500); await js('#toThemes'); await w(1500);
// 2: в открытую
await tap(200,310); await w(1500); try{await btn('Понятно, начнём')}catch(e){} await w(1500); await tap(200,215); await w(500);
await btn('В открытую'); mark('open'); await w(2000); await p.screenshot({path:'r_open.png'}); await imgs('open_grid');
await tap(65,450); mark('o1'); await w(800); await tap(330,330); mark("o3"); await w(4000); mark('open_res'); await imgs('open_res');
await js('#finish'); await w(1500); await js('#toThemes'); await w(1500);
// 3: ещё один, быстро
await tap(200,620); await w(1500); try{await btn('Понятно, начнём')}catch(e){} await w(1500); await tap(200,215); await w(500);
await tap(60,330); await w(600); await tap(200,500); await w(600); await tap(300,660); await w(3500);
await js('#finish'); await w(1500); await js('#toThemes'); await w(1500); mark('topics3');
await tap(200,164); mark('saved'); await w(3500); await p.screenshot({path:'r_saved.png'});
// цена: витрина покупателя не нужна тут
await stop(); console.log(JSON.stringify(M)); require('fs').writeFileSync('marks.json',JSON.stringify(M)); await c.close(); await b.close()})();
