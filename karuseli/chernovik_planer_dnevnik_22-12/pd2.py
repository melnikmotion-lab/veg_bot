import subprocess, re, sys
src = open('slides.py').read()
exec(src[:src.index("S={}")])

# ---------- cover from s1.html ----------
cov = open('s1.html').read()
def cover(name, h1, burst, group_imgs):
    c = cov
    c = re.sub(r'<h1>.*?</h1>', h1, c, flags=re.S)
    c = re.sub(r'<div class="burst"><b>.*?</b></div>', '<div class="burst"><b>%s</b></div>' % burst, c, flags=re.S)
    c = re.sub(r'<img class="box" src="box_yaz.webp"[^>]*>\s*<img class="box" src="box_sad.webp"[^>]*>', group_imgs, c, flags=re.S)
    open(name + '.html', 'w').write(c)

PHONE = ('<div style="position:absolute;left:650px;top:330px;width:380px;height:822px;border-radius:58px;background:#1a1014;padding:12px;'
 'box-shadow:0 30px 50px rgba(90,30,55,.4);z-index:5;transform:rotate(3deg)"><img src="%s" style="width:356px;height:798px;border-radius:46px;display:block;object-fit:cover;object-position:top"></div>')

def phone_slide(text, img):
    return ('<style>body{background:#fbe6ee}</style>'
     '<div class="h" style="left:80px;top:100px;font-size:90px;line-height:1.02">Прямо в вашем<br>телефоне!</div>'
     '<div class="h" style="left:60px;top:322px;width:560px;text-align:center;font-size:52px;color:#e4608f;transform:rotate(-2deg)">Как это?!</div>'
     '<div class="paper" style="left:60px;top:430px;width:560px;height:710px;transform:rotate(-2deg)"></div>'
     '<div class="tape" style="left:250px;top:410px;transform:rotate(-4deg)"></div>'
     '<div class="m" style="left:100px;top:480px;width:490px;font-size:31px;transform:rotate(-2deg)">' + text + '</div>'
     + PHONE % img +
     '<div class="star" style="left:960px;top:120px;font-size:34px">✦</div><div class="star" style="left:90px;top:1195px;font-size:34px">✦</div>'
     + TAG + ARROW)

def b(t): return '<b style="font:900 36px UB;color:#1a1014">%s</b>' % t

def how_slide(steps, mark, extra, top_imgs):
    return ('<style>body{background:#f7efe9}</style>'
     '<div class="h" style="left:90px;top:110px">Как это<br><em>работает</em></div>' + top_imgs +
     '<div class="gl" style="left:70px;top:390px;width:300px;height:90px;border-radius:30px 30px 0 0"></div>'
     '<div class="gl" style="left:70px;top:430px;width:940px;height:700px"></div>'
     '<div class="paper" style="left:110px;top:470px;width:860px;height:620px"></div>'
     '<div class="m" style="left:150px;top:500px;width:790px;font-size:27px;line-height:1.35">'
     + '<br><br>'.join('%s<br><span class="sl">//</span>%s' % (b(t), s) for t, s in steps)
     + '<br><br><span class="mk">%s</span></div>' % mark
     + '<div class="m" style="left:90px;top:1160px;width:800px;font-size:28px">%s</div>' % extra
     + '<div class="star" style="left:40px;top:300px">✦</div><div class="star" style="left:520px;top:300px;font-size:30px">✦</div>'
     + TAG.replace('bottom:40px', 'bottom:16px') + ARROW)

def buy_slide(free, burst, s2, s3):
    return ('<style>body{background:repeating-linear-gradient(90deg,#f7c6d6 0 34px,#fdeef3 34px 68px)}</style>'
     '<div class="paper" style="left:70px;top:80px;width:940px;height:260px;transform:rotate(-1deg)"></div>'
     '<div class="h" style="left:120px;top:120px;font-size:96px">Как <em>купить</em></div>'
     '<div class="m" style="left:120px;top:250px;font-size:32px"><span class="mk">%s</span></div>' % free
     + price(800, 150, burst, '#f17aa5', 220, 64) +
     '<div class="paper" style="left:130px;top:400px;width:820px;height:760px;transform:rotate(1deg)"></div>'
     '<div class="m" style="left:180px;top:440px;width:730px;font-size:27px;line-height:1.35;transform:rotate(1deg)">'
     '<b style="font:900 35px UB;color:#1a1014">01. Напишите «ХОЧУ ССЫЛКУ» в комментариях</b><br><span class="sl">//</span>я пришлю ссылку<br><br>'
     '<b style="font:900 35px UB;color:#1a1014">02. %s</b><br><br>' % s2 +
     '<b style="font:900 35px UB;color:#1a1014">03. Оплатите удобным способом и пришлите скриншот</b><br><span class="sl">//</span>%s</div>' % s3 +
     src[src.index("'<svg width=\"940\""):src.index("'<div class=\"star\" style=\"left:40px;top:420px\">")].replace("'\n '", "").strip("'")
     .replace("\\'", "'") +
     '<div class="star" style="left:40px;top:420px">✦</div><div class="star" style="left:980px;top:700px;font-size:34px">✦</div>'
     + TAG.replace('color:#7a5a66', 'color:#fff').replace('bottom:40px', 'bottom:36px').replace('z-index:6', 'z-index:9'))

D7 = '<span style="display:flex;flex-direction:column;align-items:center;line-height:.95">%s<i style="font:26px PM;font-style:normal">%s</i></span>'
S = {}
# ================= ПЛАНЕР =================
cover('p1', '<h1>ИДЕАЛЬНЫЙ<span>ПЛАНЕР</span></h1>', '2027<i>год</i>',
      '<img class="box" src="ch_cal.webp" style="left:150px;top:600px;width:720px;transform:rotate(-4deg)">')
S['p2'] = phone_slide('Планер лежит в нашем мини-приложении — прямо внутри Телеграма. Скачивать ничего не надо.<br><br>'
                      'Открываете планер и видите свой день, неделю или месяц.<br><br>Всё сохраняется само.', 'z2_12.png')
S['p3'] = ('<style>body{background:#fdf0f4;background-image:linear-gradient(#f2c4d4 2px,transparent 2px),linear-gradient(90deg,#f2c4d4 2px,transparent 2px);background-size:60px 60px}</style>'
 '<div class="h" style="left:90px;top:120px">Бросите через<br>неделю?</div>'
 '<div class="h" style="left:90px;top:330px;font-size:92px"><span class="mk" style="color:#1a1014">Не бросите.</span></div>'
 '<div class="paper" style="left:70px;top:500px;width:560px;height:600px;transform:rotate(-2deg)"></div>'
 '<div class="tape" style="left:270px;top:478px;transform:rotate(-4deg)"></div>'
 '<div class="m" style="left:110px;top:545px;width:490px;font-size:29px;transform:rotate(-2deg)">Внутри планера есть розыгрыш.<br><br>'
 'Отметили привычку или сделанное дело — открывается карточка дня.<br><br>'
 'Соберите 200 карточек за год, и вы получите 20 ресурсных карт к «Тайному саду».</div>'
 '<img class="card" src="kart_chastaya.webp" style="left:680px;top:500px;width:180px;border-width:0;transform:rotate(-8deg)">'
 '<img class="card" src="kart_redkaya.webp" style="left:830px;top:530px;width:180px;border-width:0;transform:rotate(7deg)">'
 '<img class="card" src="kart_unik.webp" style="left:700px;top:790px;width:180px;border-width:0;transform:rotate(5deg)">'
 '<img class="card" src="kart_resurs.webp" style="left:840px;top:820px;width:180px;border-width:0;transform:rotate(-6deg)">'
 '<div class="m" style="left:90px;top:1150px;width:800px;font-size:28px"><span class="sl">//</span>их невозможно купить, только выиграть</div>'
 '<div class="star" style="left:950px;top:330px">✦</div><div class="star" style="left:640px;top:240px;font-size:30px">✦</div>'
 + TAG + ARROW)
S['p4'] = how_slide([
    ('01. Выберите виджеты', 'вода, сон, спорт, женский цикл, джапа — оставьте только то, что нужно вам'),
    ('02. Запишите дела', 'повторяющиеся дела ставятся сами, перенести дело можно одной кнопкой'),
    ('03. Вечером отметьте, что сделали', 'и откройте карточку дня')],
    'В конце месяца планер покажет, что вы успели.', '',
    '<img class="box" src="ch_cal.webp" style="left:650px;top:120px;width:370px;transform:rotate(6deg)">')
S['p5'] = ('<style>body{background:conic-gradient(#f9cfdc 25%,#fdeef3 0 50%,#f9cfdc 0 75%,#fdeef3 0) 0 0/120px 120px}</style>'
 '<div class="h" style="left:90px;top:100px">Сколько<br><em>стоит</em></div>'
 '<div class="paper" style="left:70px;top:340px;width:940px;height:720px;transform:rotate(-1deg)"></div>'
 '<img class="box" src="ch_cal.webp" style="left:150px;top:390px;width:560px;transform:rotate(-3deg)">'
 + price(740, 370, '$20', '#f17aa5', 230, 64) +
 '<div class="m" style="left:130px;top:830px;width:820px;font-size:27px;line-height:1.4;transform:rotate(-1deg)"><b style="font:900 36px UB;color:#1a1014">«Идеальный планер 2027»</b><br>'
 'Покупаете один раз, и планер ваш до 1 января 2028 года.</div>'
 '<div class="gl" style="left:90px;top:1090px;width:900px;height:150px"></div>'
 '<div class="m" style="left:130px;top:1110px;width:840px;font-size:28px;color:#fff"><b style="font:900 38px UB">Первая неделя бесплатно</b><br>Попробуйте, а потом решите.</div>'
 + TAG.replace('bottom:40px', 'bottom:22px') + ARROW.replace('bottom:40px', 'bottom:8px'))
S['p6'] = buy_slide('первая неделя бесплатно', D7 % ('7', 'дней'),
                    'Откройте планер и нажмите «Купить планер на год»', 'планер откроется до 1 января 2028 года')
# ================= ДНЕВНИК =================
cover('d1', '<h1>ЛИЧНЫЙ<span>ДНЕВНИК</span></h1>', '<i style="font:900 34px UB;margin:0">с вашим</i><i style="font:900 34px UB;margin:0">именем</i>',
      '<img class="box" src="dnev_box.webp" style="left:270px;top:500px;width:480px;transform:rotate(-5deg)">')
S['d2'] = phone_slide('Дневник лежит в нашем мини-приложении — прямо внутри Телеграма. Скачивать ничего не надо.<br><br>'
                      'Открываете и пишете. Дата ставится сама.<br><br>Всё сохраняется само, записи не потеряются.', 'z5_204.png')
S['d3'] = ('<style>body{background:#fdf0f4;background-image:linear-gradient(#f2c4d4 2px,transparent 2px),linear-gradient(90deg,#f2c4d4 2px,transparent 2px);background-size:60px 60px}</style>'
 '<div class="h" style="left:90px;top:120px">А если страницы<br>закончатся?</div>'
 '<div class="h" style="left:90px;top:330px;font-size:92px"><span class="mk" style="color:#1a1014">Не закончатся.</span></div>'
 '<div class="paper" style="left:70px;top:500px;width:560px;height:560px;transform:rotate(-2deg)"></div>'
 '<div class="tape" style="left:270px;top:478px;transform:rotate(-4deg)"></div>'
 '<div class="m" style="left:110px;top:545px;width:490px;transform:rotate(-2deg)">В дневнике сколько угодно страниц. Весь ваш год собран в одной книжке.<br><br>'
 'В конце года вы скачиваете его в PDF, и записи навсегда остаются с вами.</div>'
 '<img class="box" src="dnev_box.webp" style="left:670px;top:500px;width:330px;transform:rotate(6deg)">'
 '<div class="tape" style="left:770px;top:480px;transform:rotate(8deg)"></div>'
 '<div class="m" style="left:90px;top:1120px;width:800px;font-size:28px"><span class="sl">//</span>для тех, кто любит вести дневник</div>'
 '<div class="star" style="left:950px;top:330px">✦</div><div class="star" style="left:600px;top:240px;font-size:30px">✦</div>'
 + TAG + ARROW)
S['d4'] = how_slide([
    ('01. Напишите имя на обложке', 'дневник станет именным'),
    ('02. Пишите сколько хотите', 'дата ставится сама, когда начинаете новую запись'),
    ('03. Ищите записи по словам и датам', 'легко найти любой день')],
    'В настройках можно выбрать шрифт и размер букв.', '',
    '<img class="box" src="dnev_box.webp" style="left:760px;top:70px;width:240px;transform:rotate(8deg)">')
S['d5'] = ('<style>body{background:conic-gradient(#f9cfdc 25%,#fdeef3 0 50%,#f9cfdc 0 75%,#fdeef3 0) 0 0/120px 120px}</style>'
 '<div class="h" style="left:90px;top:100px">Сколько<br><em>стоит</em></div>'
 '<div class="paper" style="left:70px;top:340px;width:940px;height:720px;transform:rotate(-1deg)"></div>'
 '<img class="box" src="dnev_box.webp" style="left:200px;top:370px;width:340px;transform:rotate(-4deg)">'
 + price(640, 420, '$15', '#f17aa5', 230, 64) +
 '<div class="m" style="left:130px;top:830px;width:820px;font-size:27px;line-height:1.4;transform:rotate(-1deg)"><b style="font:900 36px UB;color:#1a1014">«Мой личный дневник»</b><br>'
 'Покупаете один раз, и дневник ваш на год.</div>'
 '<div class="gl" style="left:90px;top:1090px;width:900px;height:150px"></div>'
 '<div class="m" style="left:130px;top:1110px;width:840px;font-size:28px;color:#fff"><b style="font:900 38px UB">Попробовать можно бесплатно</b><br>Нажмите «Попробовать бесплатно» в приложении.</div>'
 + TAG.replace('bottom:40px', 'bottom:22px') + ARROW.replace('bottom:40px', 'bottom:8px'))
S['d6'] = buy_slide('попробовать можно бесплатно', D7 % ('$15', 'на год'),
                    'Откройте дневник и нажмите «Купить за $15»', 'дневник откроется на год')


TRY = open('s5p.html').read()
TRY = TRY[TRY.index('<body>')+6:TRY.index('</body>')]
def try_slide(burst, s2, s2sub):
    t = TRY.replace(D7 % ('7','дней'), burst)
    t = t.replace('02. Откройте любую колоду и сделайте расклад', s2).replace('первая неделя бесплатно', s2sub)
    return t
def nopl(x, shift):
    x = x[:x.index('<div class="gl" style="left:90px;top:1090px')] + x[x.index('</div>', x.index('font:900 38px UB">'))+6:]
    x = x.replace('height:720px;transform:rotate(-1deg)', 'height:%dpx;transform:rotate(-1deg)' % (720+shift))
    import re
    for a in ('top:390px','top:370px','top:420px','top:830px'):
        x = x.replace(a, 'top:%dpx' % (int(a[4:-2])+shift))
    return x
T = {}
T['p2'] = S['p3']; T['p4'] = nopl(S['p5'], 70)
T['p5'] = try_slide(D7 % ('7','дней'), '02. Откройте планер и запишите свои дела', 'первая неделя бесплатно')
T['d2'] = S['d3']; T['d4'] = nopl(S['d5'], 70)
T['d5'] = try_slide(D7 % ('1','раз'), '02. Откройте дневник и нажмите «Попробовать бесплатно»', 'попробовать можно один раз')
for k, v in T.items():
    open('n' + k + '.html', 'w').write(HEAD + v + '</body></html>')
subprocess.run(['node', 'shot.js'] + ['n'+k for k in T])
