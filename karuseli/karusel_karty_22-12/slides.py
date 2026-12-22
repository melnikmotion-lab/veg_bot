import subprocess
HEAD='''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:UB;src:url(ub9.woff2);font-weight:900}
@font-face{font-family:UB;src:url(ub9l.woff2);font-weight:900;unicode-range:U+0000-00FF}
@font-face{font-family:PM;src:url(ptm.woff2)}
@font-face{font-family:PM;src:url(ptml.woff2);unicode-range:U+0000-00FF}
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden}
.h{position:absolute;font:900 84px/1.05 UB;color:#1a1014;letter-spacing:-2px;z-index:5}
.h em{font-style:normal;color:#e4608f}
.m{position:absolute;font:31px/1.45 PM;color:#2e2328;z-index:5}
.mk{background:linear-gradient(transparent 12%,#f9b6cc 12%,#f9b6cc 88%,transparent 88%);padding:0 8px}
.sl{color:#c24b77}
.paper{position:absolute;background:#fbf8f5;box-shadow:0 14px 30px rgba(120,40,70,.22);border-radius:6px}
.tape{position:absolute;width:150px;height:44px;background:rgba(255,190,210,.75);box-shadow:0 2px 4px rgba(0,0,0,.08)}
.gl{position:absolute;border-radius:34px;background:linear-gradient(160deg,#ffc4d8,#f387ad 55%,#e0588b);
 box-shadow:inset 0 10px 18px rgba(255,255,255,.65),inset 0 -14px 24px rgba(160,30,80,.35),0 22px 40px rgba(150,40,80,.35)}
.star{position:absolute;color:#ec6c9a;font-size:44px;z-index:6}
.tag{position:absolute;left:0;right:0;bottom:40px;text-align:center;font:24px PM;color:#7a5a66;z-index:6}
.card{position:absolute;border-radius:14px;box-shadow:0 18px 30px rgba(90,30,55,.35);border:8px solid #fff}
.box{position:absolute;filter:drop-shadow(0 20px 24px rgba(90,30,55,.35))}
.price{position:absolute;width:190px;height:190px;z-index:6}
.price b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 50px UB;color:#1a1014}
</style></head><body>'''
ARROW=('<svg width="190" height="120" viewBox="0 0 190 120" style="position:absolute;right:20px;bottom:40px;z-index:9;'
 'filter:drop-shadow(0 5px 4px rgba(120,40,70,.35))"><path d="M10 45 H110 V15 L180 60 L110 105 V75 H10 Z" '
 'fill="#e4608f" stroke="#fff" stroke-width="9" stroke-linejoin="round" paint-order="stroke"/></svg>')
BURST='<svg viewBox="0 0 100 100" style="position:absolute;inset:0"><polygon fill="%s" points="50,0 57,30 78,8 67,36 98,30 72,48 100,62 68,62 82,92 58,72 50,100 42,72 18,92 32,62 0,62 28,48 2,30 33,36 22,8 43,30"/></svg>'
def price(x,y,t,col='#f17aa5',size=190,fs=50):
    return '<div class="price" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">%s<b style="font-size:%dpx">%s</b></div>'%(x,y,size,size,BURST%col,fs,t)
TAG='<div class="tag">@lilarisyet</div>'
S={}
# 2
S['s2']=('<style>body{background:#fdf0f4;background-image:linear-gradient(#f2c4d4 2px,transparent 2px),linear-gradient(90deg,#f2c4d4 2px,transparent 2px);background-size:60px 60px}</style>'
 '<div class="h" style="left:90px;top:120px">МАК — это<br>гадание?</div>'
 '<div class="h" style="left:90px;top:330px;font-size:92px"><span class="mk" style="color:#1a1014">Нет.</span></div>'
 '<div class="paper" style="left:70px;top:500px;width:560px;height:560px;transform:rotate(-2deg)"></div>'
 '<div class="tape" style="left:270px;top:478px;transform:rotate(-4deg)"></div>'
 '<div class="m" style="left:110px;top:545px;width:490px;transform:rotate(-2deg)">Карты ничего не предсказывают.<br><br>Вы берёте карту и рассказываете, что видите на картинке.<br><br>То, что вы увидели, и есть ваш ответ. Психологи называют это проекцией.</div>'
 '<img class="card" src="c03.jpg" style="left:660px;top:470px;width:350px;transform:rotate(6deg)">'
 '<div class="tape" style="left:770px;top:450px;transform:rotate(8deg)"></div>'
 '<div class="m" style="left:90px;top:1120px;width:700px;font-size:28px"><span class="sl">//</span>для тех, кто любит покопаться в себе и красивые картинки</div>'
 '<div class="star" style="left:950px;top:330px">✦</div><div class="star" style="left:600px;top:240px;font-size:30px">✦</div>'
 +TAG+ARROW)
# 3
S['s3']=('<style>body{background:conic-gradient(#f9cfdc 25%,#fdeef3 0 50%,#f9cfdc 0 75%,#fdeef3 0) 0 0/120px 120px}</style>'
 '<div class="h" style="left:90px;top:100px">Итак, у меня<br><em>две колоды</em>.</div>'
 '<div class="paper" style="left:70px;top:340px;width:450px;height:720px;transform:rotate(-1.5deg)"></div>'
 '<div class="paper" style="left:560px;top:340px;width:450px;height:720px;transform:rotate(1.5deg)"></div>'
 '<img class="box" src="box_sad.webp" style="left:155px;top:380px;width:270px">'
 '<img class="box" src="box_yaz.webp" style="left:645px;top:380px;width:270px">'
 +price(370,360,'$15')+price(860,360,'$12')+
 '<div class="m" style="left:105px;top:800px;width:390px;font-size:26px;line-height:1.4"><b style="font:900 36px UB;color:#1a1014">«Тайный сад»</b><br>40 карт, каждую я нарисовала от руки. <span class="mk">18+</span></div>'
 '<div class="m" style="left:600px;top:800px;width:390px;font-size:26px;line-height:1.4"><b style="font:900 36px UB;color:#1a1014">«Язык эмоций»</b><br>60 карт про чувства, с поддерживающими фразами и вопросами.</div>'
 '<div class="gl" style="left:90px;top:1090px;width:900px;height:150px"></div>'
 '<div class="m" style="left:130px;top:1110px;width:840px;font-size:28px;color:#fff"><b style="font:900 38px UB">Обе — $23, скидка 15%</b><br>Покупаете один раз, и колода ваша навсегда.</div>'
 +TAG.replace('bottom:40px','bottom:22px')+ARROW.replace('bottom:40px','bottom:8px'))
# 4
S['s4']=('<style>body{background:#f7efe9}</style>'
 '<div class="h" style="left:90px;top:110px">Как это<br><em>работает</em></div>'
 '<img class="card" src="c10.jpg" style="left:660px;top:90px;width:170px;transform:rotate(-10deg)">'
 '<img class="card" src="c20.jpg" style="left:750px;top:70px;width:170px;transform:rotate(2deg)">'
 '<img class="card" src="c37.jpg" style="left:840px;top:100px;width:170px;transform:rotate(13deg)">'
 '<div class="gl" style="left:70px;top:390px;width:300px;height:90px;border-radius:30px 30px 0 0"></div>'
 '<div class="gl" style="left:70px;top:430px;width:940px;height:700px"></div>'
 '<div class="paper" style="left:110px;top:470px;width:860px;height:620px"></div>'
 '<div class="m" style="left:150px;top:500px;width:790px;font-size:27px;line-height:1.35">'
 '<b style="font:900 36px UB;color:#1a1014">01. Откройте колоду</b><br><span class="sl">//</span>прямо в Телеграме, скачивать ничего не надо<br><br>'
 '<b style="font:900 36px UB;color:#1a1014">02. Выберите расклад</b><br><span class="sl">//</span>про отношения, работу, себя или свой вопрос<br><br>'
 '<b style="font:900 36px UB;color:#1a1014">03. Вытяните карты и ответьте на вопросы, которые даст вам приложение</b><br><span class="sl">//</span>запишите то, что чувствуете<br><br><span class="mk">Далее приложение подытожит ваши карты, и вы увидите ответ на свой вопрос.</span></div>'
 '<div class="m" style="left:90px;top:1160px;width:800px;font-size:28px"><span class="mk">моя любимая часть</span> — то, что расклад можно сделать в любой момент, так как колоды находятся в телефоне</div>'
 '<div class="star" style="left:40px;top:300px">✦</div><div class="star" style="left:520px;top:300px;font-size:30px">✦</div>'
 +TAG.replace('bottom:40px','bottom:16px')+ARROW)
# 5
S['s5']=('<style>body{background:repeating-linear-gradient(90deg,#f7c6d6 0 34px,#fdeef3 34px 68px)}</style>'
 '<div class="paper" style="left:70px;top:80px;width:940px;height:260px;transform:rotate(-1deg)"></div>'
 '<div class="h" style="left:120px;top:120px;font-size:96px">Как <em>купить</em></div>'
 '<div class="m" style="left:120px;top:250px;font-size:32px"><span class="mk">первая неделя бесплатно</span></div>'
 +price(800,150,'<span style="display:flex;flex-direction:column;align-items:center;line-height:.95">7<i style="font:26px PM;font-style:normal">дней</i></span>','#f17aa5',220,64)+
 '<div class="paper" style="left:130px;top:400px;width:820px;height:760px;transform:rotate(1deg)"></div>'
 '<div class="m" style="left:180px;top:440px;width:730px;font-size:27px;line-height:1.35;transform:rotate(1deg)">'
 '<b style="font:900 38px UB;color:#1a1014">01. Напишите «ХОЧУ ССЫЛКУ» в комментариях</b><br><span class="sl">//</span>я пришлю ссылку<br><br>'
 '<b style="font:900 38px UB;color:#1a1014">02. Откройте колоду и нажмите «Купить»</b><br><br>'
 '<b style="font:900 38px UB;color:#1a1014">03. Оплатите удобным способом и пришлите скриншот</b><br><span class="sl">//</span>колода откроется навсегда</div>'
 '<svg width="940" height="420" viewBox="0 0 940 420" style="position:absolute;left:70px;top:860px;z-index:7;filter:drop-shadow(0 20px 30px rgba(150,40,80,.35))">'
 '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc4d8"/><stop offset=".6" stop-color="#f387ad"/><stop offset="1" stop-color="#e0588b"/></linearGradient></defs>'
 '<path d="M20 60 L470 250 L920 60 V380 Q920 400 900 400 H40 Q20 400 20 380 Z" fill="url(#g)"/>'
 '<clipPath id="cp"><path d="M20 60 L470 250 L920 60 V380 Q920 400 900 400 H40 Q20 400 20 380 Z"/></clipPath><path clip-path="url(#cp)" d="M20 380 L400 200 M920 380 L540 200" stroke="#d9507f" stroke-width="5" fill="none"/>'
 '<path d="M60 60 L470 250 L880 60" stroke="rgba(255,255,255,.7)" stroke-width="6" fill="none"/></svg>'
 '<div class="m" style="left:0;right:0;top:1180px;text-align:center;z-index:8;color:#fff;font:900 34px UB">сохраните, чтобы не потерять</div>'
 '<div class="star" style="left:40px;top:420px">✦</div><div class="star" style="left:980px;top:700px;font-size:34px">✦</div>'
 +TAG.replace('color:#7a5a66','color:#fff').replace('bottom:40px','bottom:36px').replace('z-index:6','z-index:9'))

import math
def burstp(cx,cy,r1,r2,n,col,rot=0):
    p=[]
    for i in range(2*n):
        a=math.pi*i/n+rot; r=r1 if i%2==0 else r2
        p.append('%.1f,%.1f'%(cx+r*math.cos(a),cy+r*math.sin(a)))
    return '<svg width="1080" height="1350" style="position:absolute;left:0;top:0;filter:drop-shadow(0 5px 4px rgba(120,40,70,.28))"><polygon points="%s" fill="%s"/></svg>'%(' '.join(p),col)
S['s1b']=('<style>body{background:#fbe6ee}</style>'
 '<div class="h" style="left:80px;top:100px;font-size:90px;line-height:1.02">Прямо в вашем<br>телефоне!</div>'
 '<div class="h" style="left:60px;top:322px;width:560px;text-align:center;font-size:52px;color:#e4608f;transform:rotate(-2deg)">Как это?!</div>'
 '<div class="paper" style="left:60px;top:430px;width:560px;height:710px;transform:rotate(-2deg)"></div>'
 '<div class="tape" style="left:250px;top:410px;transform:rotate(-4deg)"></div>'
 '<div class="m" style="left:100px;top:480px;width:490px;font-size:31px;transform:rotate(-2deg)">'
 'В нашем боте, в мини-приложении — прямо внутри Телеграма. Скачивать ничего не надо.<br><br>'
 'Внутри приложения нажимаете на колоду, выбираете расклад и тянете карты.<br><br>'
 'Все ваши расклады сохраняются, к ним можно вернуться.</div>'
 '<div style="position:absolute;left:650px;top:330px;width:380px;height:822px;border-radius:58px;background:#1a1014;padding:12px;'
 'box-shadow:0 30px 50px rgba(90,30,55,.4);z-index:5;transform:rotate(3deg)"><img src="ph_main.png" style="width:356px;height:798px;border-radius:46px;display:block;object-fit:cover"></div>'
 '<div class="star" style="left:960px;top:120px;font-size:34px">✦</div><div class="star" style="left:90px;top:1195px;font-size:34px">✦</div>'
 +TAG+ARROW)
for k,v in S.items():
    open(k+'.html','w').write(HEAD+v+'</body></html>'); subprocess.run(['node','shot.js',k])
