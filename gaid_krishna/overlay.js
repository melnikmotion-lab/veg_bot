// Накладка нового текста на страницы гайда (раздел «Храмы в разных странах»).
// node overlay.js telefon|kompyuter  ->  overlay_<v>.pdf + overlay_<v>.json (низ текста на каждой странице)
const { chromium } = require('playwright');
const fs = require('fs');
const v = process.argv[2];

const S = {
  telefon:   { w: 540, h: 960, left: 46, width: 448, fs: 16.5, lh: 1.6, label: 16.5, bulletIndent: 22,
               // куда класть: [top, bottom] в px на каждой странице накладки
               segs: [[507, 886], [54, 886]] },
  kompyuter: { w: 794, h: 1123, left: 86, width: 622, fs: 14.3, lh: 1.6, label: 14.3, bulletIndent: 22,
               segs: [[660, 1014], [75, 1014]] },
}[v];

const items = `
<p class="intro">Храмы и общины преданных есть во многих городах. Чтобы найти адрес, наберите в Google: <b>«храм Харе Кришна»</b> или <b>«храм ИСККОН»</b> и название города.</p>
<div class="lab">Украина</div>
<ul><li>Киев, Харьков, Днепр, Одесса, Николаев, Тернополь, Запорожье, Винница, Львов и другие города.</li>
<li>Новый Маяпур — община и ферма преданных недалеко от Днепра.</li></ul>
<div class="lab">Беларусь</div>
<ul><li>Минск, Гродно, Гомель, Витебск.</li></ul>
<div class="lab">Грузия</div>
<ul><li>Тбилиси, Батуми.</li></ul>
<div class="lab">Россия</div>
<ul><li>Москва, Санкт-Петербург, Владивосток, Улан-Удэ, Нижний Новгород, Новосибирск, Омск, Пермь, Ростов-на-Дону, Самара, Саратов, Сочи, Тюмень, Уфа, Челябинск, Ярославль, Казань и другие города.</li></ul>
<div class="lab">Казахстан</div>
<ul><li>Алматы, Астана, Караганда, Павлодар, Усть-Каменогорск, Семей, Костанай, Актобе.</li></ul>
`;

const html = `<!doctype html><html lang="ru"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&display=block" rel="stylesheet">
<style>
@page { size: ${S.w}px ${S.h}px; margin: 0 }
html,body { margin:0; background: transparent }
.page { position: relative; width:${S.w}px; height:${S.h}px; overflow:hidden; page-break-after: always }
.seg { position:absolute; left:${S.left}px; width:${S.width}px; font-family: Montserrat; font-size:${S.fs}px;
       line-height:${S.lh}; color: rgb(4,8,38); text-align: justify; hyphens: auto; -webkit-hyphens: auto }
b { font-weight:700; color: rgb(3,17,80) }
p { margin: 0 0 9px }
.lab { font-weight:700; color: rgb(3,17,80); font-size:${S.label}px; margin: 11px 0 9px }
.seg > .lab:first-child { margin-top: 0 }
ul { list-style:none; margin:0; padding:0 0 0 ${S.bulletIndent}px }
li { position:relative; margin: 0 0 5px }
li::before { content:''; position:absolute; left:-13.5px; top:calc(${S.fs * S.lh / 2}px - 2.5px); width:0; height:0; border:2.5px solid rgb(3,17,80); border-radius:50% }
</style></head><body>
${S.segs.map((s, i) => `<div class="page"><div class="seg" id="s${i}" style="top:${s[0]}px"></div></div>`).join('')}
<div id="src" style="display:none">${items}</div>
</body></html>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: S.w, height: S.h } });
  await p.setContent(html, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate((segs) => {
    // раскладываем блоки по страницам: что не влезло — на следующую
    const blocks = [...document.getElementById('src').children];
    const out = [];
    let i = 0;
    segs.forEach((s, k) => {
      const seg = document.getElementById('s' + k);
      while (i < blocks.length) {
        const el = blocks[i];
        seg.appendChild(el);
        const r = el.getBoundingClientRect();
        const pageTop = seg.parentElement.getBoundingClientRect().top;
        if (r.bottom - pageTop > s[1] && seg.children.length > 1) { seg.removeChild(el); break; }
        // подпись страны не оставляем внизу страницы без городов
        i++;
      }
      const last = seg.lastElementChild;
      if (last && last.classList.contains('lab') && i < blocks.length) { seg.removeChild(last); i--; }
      const pageTop = seg.parentElement.getBoundingClientRect().top;
      out.push(seg.lastElementChild ? seg.lastElementChild.getBoundingClientRect().bottom - pageTop : s[0]);
    });
    return { bottoms: out, left: blocks.length - i };
  }, S.segs);
  console.log(v, JSON.stringify(res));
  if (res.left) throw new Error('не влезло');
  fs.writeFileSync(`overlay_${v}.json`, JSON.stringify(res));
  await p.pdf({ path: `overlay_${v}.pdf`, width: S.w + 'px', height: S.h + 'px', printBackground: false });
  await b.close();
})();
