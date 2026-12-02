# Сторис-прогрев перед каруселью «Тайный сад» (Лила 1.12). Колода только онлайн — всё нарисовано, без фото в руках.
# 1.12 Лила: без ИИ-оборотов, карты скруглённые, показывать рубашку, пачку и стопку.
# 1.12 Лила: сторис обрезались — холст 1080×2340 (экран iPhone), содержимое в средней части 1080×1920.
# 1080×1920; верх 250 и низ 300 px не заняты главным (там интерфейс Instagram); пустое место — под наклейку опроса/отсчёта.
# python3 make.py && node shot.js
import json
INK, ROSE, SOFT = "#7A1F3D", "#C2668A", "#7A6E80"
K = "../she/k/"
GRID = "linear-gradient(#EFD3DE 2px,transparent 2px),linear-gradient(90deg,#EFD3DE 2px,transparent 2px)"
css = f"""@font-face{{font-family:K;src:url(../kurale.woff2)}}@font-face{{font-family:I;src:url(../inter-cyr.woff2);unicode-range:U+0400-04FF}}@font-face{{font-family:I;src:url(../inter.woff2);unicode-range:U+0000-03FF,U+2000-206F}}
@font-face{{font-family:H;src:url(../cav5.woff2);unicode-range:U+0400-04FF}}@font-face{{font-family:H;src:url(../cav5l.woff2);unicode-range:U+0000-03FF,U+2000-206F}}
*{{margin:0;box-sizing:border-box}}
.s{{width:1080px;height:2340px;position:relative;overflow:hidden;background-color:#FCF6F1;background-image:{GRID};background-size:64px 64px;font-family:I;color:{SOFT}}}
.a{{position:absolute}}.in{{position:absolute;left:0;top:210px;width:1080px;height:1920px}}
.strip{{display:inline-block;font-family:K;line-height:1.15;padding:6px 34px 12px;box-shadow:0 6px 14px -8px rgba(122,31,61,.35)}}
.t{{left:0;width:1080px;text-align:center;font:400 78px/1.12 K;color:{INK}}}
.h{{font:400 64px/1.1 H;color:{ROSE}}}
.cw{{position:absolute}}.cw img{{display:block;box-shadow:0 26px 44px -18px rgba(122,31,61,.45)}}
.ly{{position:absolute;background:#F1D3DF;border:2px solid #D9A3B8}}
.tape{{position:absolute;width:160px;height:46px;background:rgba(244,195,211,.85);left:50%;top:-22px;transform:translateX(-50%) rotate(-4deg)}}
.note{{position:absolute;background:#FFFDF9;box-shadow:0 18px 30px -16px rgba(122,31,61,.35);padding:44px 56px 40px;text-align:left}}
.note p{{font:400 40px/1.45 I;color:{SOFT}}}.note b{{font-weight:400;color:{INK}}}
.logo{{position:absolute;left:0;width:1080px;bottom:280px;text-align:center}}.logo img{{height:64px}}
.num{{font:400 70px/86px K;width:100px;height:100px;text-align:center;border:6px solid;border-radius:50%;background:#FCF6F1}}
"""
HEART = '<svg viewBox="0 0 100 92" width={w}><path d="M50 88C20 65 0 45 12 25 22 8 42 12 50 28 58 12 78 8 88 25 100 45 80 65 50 88Z" fill="#E59AB4"/></svg>'
SPARK = '<svg viewBox="-50 -50 100 100" width={w}><path d="M0-48C4-12 12-4 48 0 12 4 4 12 0 48-4 12-12 4-48 0-12-4-4-12 0-48Z" fill="#EBCF7E"/></svg>'
FLOWER = '<svg viewBox="-50 -50 100 100" width={w}>' + "".join(f'<ellipse rx="15" ry="28" cy="-22" transform="rotate({a})" fill="#F3DFA6"/>' for a in range(0, 360, 72)) + '<circle r="11" fill="#D9A21B"/></svg>'
def stk(svg, w, x, y, r=0): return f'<div class=a style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{svg.replace("{w}", str(w))}</div>'
# 1.12 Лила: карты — как карты: скруглённые углы, без белой рамки и скотча
def card(src, x, y, h, r, tape=False):
    return f'<div class=cw style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><img src="{src}" style="height:{h}px;border-radius:{round(h*.045)}px"></div>'
BACK = "../she/back_sad.jpg"
def stack(x, y, h, n=14, d=3):  # стопка из 40 карт: края карт под рубашкой
    w, rr = round(h * 600 / 840), round(h * .045)
    return "".join(f'<div class=ly style="left:{x+i*d}px;top:{y+i*d}px;width:{w}px;height:{h}px;border-radius:{rr}px"></div>' for i in range(n, 0, -1)) + card(BACK, x, y, h, 0)
def strip(t, bg, c, r, size): return f'<span class=strip style="background:{bg};color:{c};transform:rotate({r}deg);font-size:{size}px">{t}</span>'
LOGO = '<div class=logo><img src=../she/she_logo.png></div>'

S = []
# 1 — вопрос + веер из трёх карт; место под наклейку опроса: 1380–1560 (1.12: композиция переделана)
S.append(f'<div class="a t" style="top:250px">Вы когда-нибудь<br>пользовались</div>'
  f'<div class="a" style="left:0;width:1080px;top:440px;text-align:center">{strip("метафорическими", "#F4C3D3", INK, -1.5, 88)}</div>'
  f'<div class="a t" style="top:570px">картами?</div>'
  + card(K+"03.jpg", 95, 800, 470, -13) + card(K+"26.jpg", 640, 800, 470, 13) + card(BACK, 350, 740, 540, 0)
  + stk(HEART, 76, 880, 260, 12) + stk(SPARK, 64, 120, 300, 0) + stk(FLOWER, 90, 880, 1260, 0))
# 2 — что такое МАК
S.append(card(K+"31.jpg", 340, 240, 580, -2)
  + f'<div class=note style="left:90px;width:900px;top:880px;transform:rotate(1deg)"><p><b>Метафорическая карта</b> — это изображение, которое вызывает у вас ассоциации. '
    'Человек смотрит на карту и рассказывает, что видит. В картинку он переносит свои чувства и мысли. Психологи называют это проекцией.</p>'
    '<p style="margin-top:22px">Так легче понять, что у вас на душе, и сказать об этом словами.</p></div>'
  + stk(FLOWER, 100, 840, 300, 0) + stk(SPARK, 70, 150, 780, 0))
# 3–5 — презентация колоды (1.12 Лила: «я не раз рассказывала… наконец закончила», презентация побольше).
# Порядок по залетевшим показам колод (vidIQ, 2026): коробка → колода веером → карты крупно по одной
# (instagram.com/reel/DgM4PD3x3Qa 17×, instagram.com/reel/DgKnseXOVOn 43×, instagram.com/reel/DfZvXwiNMP7 105×).
# 1.12 Лила: коробка стоит прямо к нам, как стопка; объём у обеих уходит вправо-вниз.
def box(x, y, h, D=56):  # 1.12 Лила: коробка — сплошные бока (правый и нижний), без полосок, как у стопки
    w = round(h * 620 / 860)
    return (f'<div class=a style="left:{x+w}px;top:{y}px;width:{D}px;height:{h}px;transform-origin:0 0;transform:skewY(45deg);background:#B85A80 url(../she/box_side.jpg) center/100% 100%;filter:brightness(.82)"></div>'
      f'<div class=a style="left:{x}px;top:{y+h}px;width:{w}px;height:{D}px;transform-origin:0 0;transform:skewX(45deg);background:#8E3A5E url(../she/box_top.jpg) center/100% 100%;filter:brightness(.7);box-shadow:0 30px 30px -14px rgba(122,31,61,.35)"></div>'
      f'<div class=cw style="left:{x}px;top:{y}px"><img src="../she/box_front.jpg" style="height:{h}px;box-shadow:none"></div>')
TXT = f'text-align:center;font:400 44px/1.45 I;color:{SOFT}'
S.append(f'<div class="a" style="left:110px;width:860px;top:250px;{TXT}">За последние 2 года я не раз рассказывала, что рисую колоду метафорических карт.</div>'
  f'<div class="a t" style="top:480px">И вот наконец</div>'
  f'<div class="a" style="left:0;width:1080px;top:580px;text-align:center">{strip("я её закончила", "#F4C3D3", INK, -1.5, 84)}</div>'
  + box(70, 800, 600) + stack(640, 860, 540)
  + stk(HEART, 80, 900, 380, 12) + stk(SPARK, 64, 110, 420, 0) + stk(FLOWER, 90, 70, 1440, 0))
fan = ["03", "26", "36", "14", "13", "38", "34", "40", "37"]
# 4 — «Она называется «Тайный сад»» + о чём колода (описание из she-bot: 18+, 40 карт, о чувствах, теле, корнях и внутренней женской силе)
S.append(f'<div class="a t" style="top:240px">Она называется</div>'
  + f'<div class="a" style="left:0;width:1080px;top:345px;text-align:center">{strip("«Тайный сад»", INK, "#FFF6EE", -1.5, 92)}</div>'
  + "".join(f'<div class=cw style="left:397px;top:560px;transform-origin:143px 700px;transform:rotate({(i-4)*8}deg);z-index:{10-abs(i-4)}"><img src="{K+c}.jpg" style="height:400px;border-radius:18px;box-shadow:0 20px 34px -16px rgba(122,31,61,.45)"></div>' for i, c in enumerate(fan))
  + f'<div class="a" style="left:110px;width:860px;top:1180px;{TXT}">В колоде 40 карт. Они о чувствах, о теле, о корнях и о внутренней женской силе. Колода для взрослых, 18+.</div>'
  + stk(SPARK, 70, 120, 300, 0) + stk(HEART, 76, 900, 280, 10))
# 5 — много разных карт, внизу «Каждая карта нарисована от руки» (1.12 Лила: надпись довольно низко)
grid = [("03",60,240,-6),("26",300,260,4),("36",540,230,-3),("14",780,255,6),
        ("13",80,600,5),("38",320,585,-4),("34",560,610,3),("40",800,590,-5),
        ("37",190,950,-3),("31",430,965,4),("32",670,945,-6)]
S.append("".join(card(K+c+".jpg", x, y, 330, r) for c, x, y, r in grid)
  + f'<div class="a" style="left:0;width:1080px;top:1400px;text-align:center">{strip("Каждая карта нарисована от руки", "#F3DFA6", INK, -1.5, 62)}</div>'
  + stk(FLOWER, 90, 950, 1300, 0))
# 6 — как колода работает онлайн: три настоящих снимка приложения she-bot (app/1_koloda, 2_rasklady, 3_karta). Только для слайдов: на снимках
# скрыты верх и низ новогоднего оформления и снежинки (стиль вставлялся при съёмке), в приложении ничего не менялось (1.12 Лила)
def phone(src, x, y, w, r):
    return (f'<div class=a style="left:{x}px;top:{y}px;transform:rotate({r}deg);padding:12px;border-radius:52px;background:{INK};box-shadow:0 26px 44px -18px rgba(122,31,61,.5)">'
            f'<img src="{src}" style="display:block;width:{w}px;border-radius:42px"></div>')
CAP = f'font:400 34px/1.3 I;color:{SOFT};text-align:center'
S.append(f'<div class="a" style="left:0;width:1080px;top:230px;text-align:center">{strip("Как работает колода", "#F4C3D3", INK, -1.5, 72)}</div>'
  + f'<div class="a" style="left:100px;width:880px;top:350px;{TXT}">Недавно в Telegram появились <nobr>мини-приложения</nobr>. Я создала такое приложение, чтобы вы могли пользоваться моей колодой.</div>'
  + phone("app/1_koloda.jpg", 45, 640, 290, -3) + phone("app/2_rasklady.jpg", 381, 620, 290, 0) + phone("app/3_karta.jpg", 717, 640, 290, 3)
  + "".join(f'<div class=a style="left:{25+i*336}px;width:350px;top:1340px;{CAP}"><b style="font:400 46px/1.2 K;color:{ROSE};display:block">{i+1}</b>{t}</div>'
      for i, t in enumerate(["Откройте колоду", "Выберите расклад", "Вытяните карты<br>и запишите мысли"])))
# 6б — расклады сохраняются (1.12 Лила); снимки: итог расклада и «Мои расклады» (кнопка добавлена в she-bot 931092d)
S.append(f'<div class="a t" style="top:240px">Все расклады</div>'
  + f'<div class="a" style="left:0;width:1080px;top:340px;text-align:center">{strip("сохраняются", "#F4C3D3", INK, -1.5, 84)}</div>'
  + f'<div class="a" style="left:100px;width:880px;top:480px;{TXT}">Их можно потом пересмотреть в «Моих раскладах».</div>'
  + phone("app/4_itog.jpg", 140, 610, 340, -3) + phone("app/5_moi_raskl.jpg", 590, 610, 340, 3)
  + "".join(f'<div class=a style="left:{100+i*460}px;width:420px;top:1385px;{CAP}"><b style="font:400 46px/1.2 K;color:{ROSE};display:block">{n}</b>{t}</div>'
      for i, (n, t) in enumerate([(4, "Нажмите «Подытожить»"), (5, "Откройте «Мои расклады»")])))
# 8 — приложение по ссылке в шапке профиля (1.12 Лила: не «купить», а «зайти в приложение»); на телефоне — первая страница «Все продукты» (?go=all)
ARROW = f'<svg viewBox="0 0 60 120" width=70><path d="M30 115V12M8 36 30 8 52 36" stroke="{ROSE}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
S.append(f'<div class=a style="left:505px;top:220px">{ARROW}</div>'
  + f'<div class="a t" style="top:370px">В приложение<br>можно зайти по ссылке</div>'
  + f'<div class="a" style="left:0;width:1080px;top:565px;text-align:center">{strip("в шапке профиля", "#F4C3D3", INK, -1.5, 84)}</div>'
  + phone("app/0_glavnyi.jpg", 368, 720, 320, 0)
  + stk(HEART, 80, 880, 300, 12) + stk(SPARK, 64, 130, 420, 0) + stk(FLOWER, 90, 820, 1420, 0))
# 9 — выберите 1, 2 или 3 карту; внизу — про пост (1.12 Лила); место под наклейку отсчёта
COL = ("#7A1F3D", "#C2668A", "#D9A21B")
backs = "".join(card(BACK, 75 + i * 330, 560 + (i % 2) * 40, 400, (-5, 2, 6)[i])
  + f'<div class="a num" style="left:{75 + i*330 + 95}px;top:{480 + (i % 2)*40}px;color:{COL[i]};border-color:{COL[i]}">{i+1}</div>' for i in range(3))
S.append(f'<div class="a" style="left:0;width:1080px;top:300px;text-align:center">{strip("Выберите 1, 2 или 3 карту", "#F3DFA6", INK, -1.5, 70)}</div>'
  + backs
  + f'<div class="a" style="left:110px;width:860px;top:1100px;text-align:center;font:400 44px/1.45 I;color:{SOFT}">Скоро я выложу пост, и вы увидите расклад на вопрос «Что резко изменит вашу жизнь на этой неделе?»</div>'
  + stk(HEART, 90, 495, 1280, 0) + stk(SPARK, 60, 930, 260, 0) + stk(FLOWER, 80, 90, 1500, 0))

for i, body in enumerate(S, 1):
    open(f"storis_{i}.html", "w").write(f'<html><head><meta charset="utf-8"><style>{css}</style></head><body><div class=s><div class=in>{body}{LOGO}</div></div></body></html>')
json.dump(len(S), open("n.json", "w"))

# ---- Закреплённый пост о картах (1.12 Лила): на холодную аудиторию — что такое наши метафорические карты, от первого до последнего слайда.
# 8 слайдов 1080×1350: по Socialinsider (22 млн постов) карусели с 8+ слайдами и с призывом «листайте» вовлекают сильнее.
# Слайды 2, 4–7 — тела сторис 2, 4–7; координаты внутри .in, видно y 175…1525. «Карты, которые помогают понять себя» — фраза Лилы (ITOGI, свиток подарка).
# 1.12 Лила: обложка «вау» — объёмная коробка (she-bot static/ny/sad_box.webp), свечение, карты за коробкой, наклейка «40 карт»
BADGE = (f'<div class=a style="left:770px;top:640px;width:230px;height:230px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FBEBB5,#E8C25E);'
  f'box-shadow:0 14px 26px -10px rgba(122,31,61,.45);transform:rotate(10deg);display:flex;align-items:center;justify-content:center;text-align:center;'
  f'font:400 31px/1.15 K;color:{INK};z-index:5">40 карт,<br>нарисованных<br>от руки</div>')
P1 = (f'<div class="a t" style="top:215px;font-size:74px">Метафорические карты,<br>которые помогут вам</div>'
  + f'<div class="a" style="left:0;width:1080px;top:400px;text-align:center">{strip("понять себя лучше", "#F4C3D3", INK, -1.5, 86)}</div>'
  + '<div class=a style="left:90px;top:560px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95) 0,rgba(255,240,246,.7) 35%,rgba(252,246,241,0) 68%)"></div>'
  + card(K+"13.jpg", 70, 760, 460, -16) + card(K+"37.jpg", 700, 780, 440, 14)
  + '<i class=a style="left:120px;top:740px;width:170px;height:46px;background:rgba(243,223,166,.9);transform:rotate(-24deg);z-index:2"></i>'
  + '<div class=a style="left:250px;top:570px;z-index:3"><img src="app/sad_box.webp" style="height:860px;filter:drop-shadow(0 40px 40px rgba(122,31,61,.4))"></div>'
  + BADGE
  + f'<div class="a" style="left:0;width:1080px;top:1450px;text-align:center;font:400 38px I;color:{SOFT}">листайте →</div>'
  + stk(SPARK, 70, 110, 590, 0) + stk(SPARK, 44, 960, 1250, 0) + stk(HEART, 70, 150, 1330, -10))
# 3б — подробный пример (1.12 Лила). Шаги «Смотрю / Чувствую / Понимаю / Действую» — как в приложении; ответы — пример, карта 14.
EX = [("Смотрю", "Девушка свернулась клубочком в гнезде из зелёных лиан с розовыми цветами. Вокруг холодные скалы."),
      ("Чувствую", "Ей тепло и спокойно, но выбраться оттуда трудно."),
      ("Понимаю", "Рядом с ним мне уютно, и при этом я забываю о себе."),
      ("Действую", "Выберу один вечер в неделю только для себя.")]
P3b = (f'<div class="a t" style="top:225px">Вот как это бывает</div>'
  + f'<div class="a" style="left:0;width:1080px;top:330px;text-align:center">{strip("Как я отношусь к этому человеку?", "#F3DFA6", INK, -1.5, 52)}</div>'
  + card(K+"14.jpg", 70, 470, 420, -4)
  + f'<div class=a style="left:420px;width:600px;top:470px;display:flex;flex-direction:column;gap:22px">'
  + "".join(f'<div><b style="display:block;font:400 40px/1.2 K;color:{ROSE}">{h}</b><span style="font:400 34px/1.35 I;color:{SOFT}">{t}</span></div>' for h, t in EX) + '</div>'
  + f'<div class="a" style="left:100px;width:880px;top:1330px;text-align:center;font:400 36px/1.4 I;color:{SOFT}">Это пример. У каждого карта отзовётся <nobr>по-своему</nobr>.</div>'
  + stk(SPARK, 60, 960, 240, 0))
P4 = (f'<div class="a t" style="top:240px">Наша колода</div>'
  + f'<div class="a" style="left:0;width:1080px;top:345px;text-align:center">{strip("«Тайный сад»", INK, "#FFF6EE", -1.5, 92)}</div>'
  + "".join(f'<div class=cw style="left:397px;top:560px;transform-origin:143px 700px;transform:rotate({(i-4)*8}deg);z-index:{10-abs(i-4)}"><img src="{K+c}.jpg" style="height:400px;border-radius:18px;box-shadow:0 20px 34px -16px rgba(122,31,61,.45)"></div>' for i, c in enumerate(fan))
  + f'<div class="a" style="left:110px;width:860px;top:1180px;{TXT}">В колоде 40 карт. Они о чувствах, о теле, о корнях и о внутренней женской силе. Колода для взрослых, 18+.</div>'
  + stk(SPARK, 70, 120, 300, 0) + stk(HEART, 76, 900, 280, 10))
P3 = (f'<div class="a t" style="top:235px;font-size:66px">Как услышать себя за 4 шага</div>'
  + card(K+"14.jpg", 382, 350, 440, -3)
  + f'<div class=a style="left:110px;width:860px;top:830px;display:flex;flex-direction:column;gap:26px">'
  + "".join(f'<div style="display:flex;gap:26px"><b style="font:400 56px/1 K;color:{ROSE};min-width:40px">{i+1}</b><span style="font:400 42px/1.35 I;color:{SOFT}">{t}</span></div>' for i, t in enumerate([
      "Задайте вопрос. Например: <b style=\"font-weight:400;color:#7A1F3D\">«Как я отношусь к этому человеку?»</b>",
      "Вытяните карту.",
      "Посмотрите на неё и запишите, что вы видите и что чувствуете.",
      "В том, что вы увидели, и будет ответ."])) + '</div>'
  + stk(FLOWER, 90, 820, 400, 0) + stk(SPARK, 60, 230, 520, 0))
P8 = (f'<div class="a t" style="top:240px">Попробуйте сами</div>'
  + f'<div class="a" style="left:0;width:1080px;top:350px;text-align:center">{strip("карта дня — бесплатно", "#F3DFA6", INK, -1.5, 70)}</div>'
  + phone("app/0_glavnyi.jpg", 380, 500, 300, 0)
  + f'<div class="a" style="left:90px;width:900px;top:1200px;text-align:center;font:400 46px/1.4 K;color:{INK}">Напишите «ХОЧУ ССЫЛКУ» в комментариях, и я пришлю её вам</div>'
  + f'<div class="a" style="left:90px;width:900px;top:1350px;{TXT}">или ссылка в шапке профиля</div>'
  + stk(HEART, 80, 880, 560, 12) + stk(SPARK, 64, 150, 620, 0))
# 1.12 Лила: в посте «Каждая карта нарисована от руки» — ровно, без наклона, выше от края; на «Все расклады сохраняются» подписи не у самого края
grid5 = [("03",60,470,-5),("26",300,485,4),("36",540,465,-3),("14",780,480,5),
         ("13",80,800,4),("38",320,790,-4),("34",560,810,3),("40",800,795,-5),
         ("37",190,1120,-3),("31",430,1130,4),("32",670,1115,-5)]
P5 = (f'<div class="a t" style="top:230px">Каждая карта</div>'
  + f'<div class="a" style="left:0;width:1080px;top:335px;text-align:center">{strip("нарисована от руки", "#F3DFA6", INK, 0, 72)}</div>'
  + "".join(card(K+c+".jpg", x, y, 300, r) for c, x, y, r in grid5))
P7 = (S[6].replace('phone("app/4_itog.jpg", 140, 610, 340, -3)', 'X').replace(phone("app/4_itog.jpg", 140, 610, 340, -3), phone("app/4_itog.jpg", 180, 610, 280, -3))
      .replace(phone("app/5_moi_raskl.jpg", 590, 610, 340, 3), phone("app/5_moi_raskl.jpg", 620, 610, 280, 3)).replace("top:1385px", "top:1305px"))
POST = [P1, S[1], P3, P3b, P4, P5, S[5], P7, P8]
# 1.12 Лила: пост на «вы» («помогут вам понять себя лучше»); на слайде 6 общий текст «Наша колода… Вы можете пользоваться»
TY = [("Недавно в Telegram появились <nobr>мини-приложения</nobr>. Я создала такое приложение, чтобы вы могли пользоваться моей колодой.", "Наша колода открывается в <nobr>мини-приложении</nobr> прямо в Telegram. Вы можете пользоваться ею со своего телефона.")]
def ty(b):
    for x, y in TY: b = b.replace(x, y)
    return b
POST = [ty(b) for b in POST]
PCSS = css.replace("height:2340px", "height:1350px") + ".in{top:-175px!important}.logo,.plogo{display:none}"
import os; os.makedirs("../post_karty", exist_ok=True)
for i, body in enumerate(POST, 1):
    open(f"../post_karty/post_{i}.html", "w").write(f'<html><head><meta charset="utf-8"><style>{PCSS}</style></head><body><div class=s><div class=in>{body.replace('src="app/', 'src="../storis/app/')}</div><div class=plogo><img src=../she/she_logo.png></div></div></body></html>')
json.dump(len(POST), open("../post_karty/n.json", "w"))

# ---- Пост про планер и дневник (1.12 Лила): тот же стиль, что пост о картах, на «вы», на холодную аудиторию. 8 слайдов 1080×1350.
# Тексты — из самого приложения (she-bot index.html: «Собирайте подарки», «Что внутри» у дневника, подсказка «Соберите свой планер»), цены на снимках скрыты.
def ph2(a, b, top=640, w=330):
    return phone(a, 150, top, w, -3) + phone(b, 600, top, w, 3)
def cap2(t1, t2, top=1400):
    return (f'<div class=a style="left:100px;width:420px;top:{top}px;{CAP}">{t1}</div>' + f'<div class=a style="left:560px;width:420px;top:{top}px;{CAP}">{t2}</div>')
# 1.12 Лила: «меньше вырезок из телефона, больше читабельных иллюстраций» — крупные вырезки экранов приложения (app/cr_*.jpg) вместо телефонов
def ill(src, x, y, w, r=0):
    return f'<div class=a style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><img src="{src}" style="display:block;width:{w}px;border-radius:26px;box-shadow:0 24px 44px -18px rgba(122,31,61,.45)"></div>'
Q = [
 (f'<div class="a t" style="top:230px">Планер и личный дневник</div>'
  + f'<div class="a" style="left:0;width:1080px;top:345px;text-align:center">{strip("в вашем телефоне", "#F4C3D3", INK, -1.5, 84)}</div>'
  + ill("app/cr_cov.jpg", 60, 520, 640, -4) + ill("app/cr_book.jpg", 390, 900, 640, 3)
  + f'<div class="a" style="left:0;width:1080px;top:1430px;text-align:center;font:400 38px I;color:{SOFT}">листайте →</div>'
  + stk(SPARK, 64, 930, 560, 0) + stk(HEART, 76, 120, 1250, 10)),
 (f'<div class="a t" style="top:230px">Мой идеальный планер</div>'
  + f'<div class="a" style="left:100px;width:880px;top:340px;{TXT}">Планируйте день, неделю и месяц. Всё в одном месте, прямо в Telegram.</div>'
  + ill("app/cr_week.jpg", 130, 520, 820, -1.5)),
 (f'<div class="a t" style="top:230px">Привычки и эмоции</div>'
  + f'<div class="a" style="left:100px;width:880px;top:340px;{TXT}">Отмечайте привычки и то, что чувствуете. В конце месяца видно, каким он был.</div>'
  + ill("app/cr_trk.jpg", 70, 590, 600, -3) + ill("app/cr_month.jpg", 470, 800, 560, 3)),
 (f'<div class="a t" style="top:230px">Соберите свой планер</div>'
  + f'<div class="a" style="left:100px;width:880px;top:340px;{TXT}">В настройках выберите, что вам нужно: вода, спорт, сон, садхана, цикл… Лишнее можно убрать.</div>'
  + ill("app/cr_day.jpg", 250, 560, 580, -1.5) + stk(HEART, 76, 880, 600, 10) + stk(SPARK, 60, 150, 1100, 0)),
 (f'<div class="a t" style="top:230px">Собирайте подарки</div>'
  + f'<div class="a" style="left:100px;width:880px;top:340px;{TXT}">Отмечайте дела и привычки — за это каждый день открывается карточка дня.</div>'
  + ill("app/cr_gift.jpg", 240, 580, 600, -1.5)),
 (f'<div class="a t" style="top:230px">Мой личный дневник</div>'
  + f'<div class="a" style="left:100px;width:880px;top:340px;{TXT}">Сколько угодно страниц в одной книжке: весь ваш год собран в одном дневнике. Листается, как настоящая книга.</div>'
  + ill("app/cr_book.jpg", 60, 640, 960, -1.5) + stk(SPARK, 60, 900, 1260, 0)),
 (f'<div class="a t" style="top:230px">Что внутри дневника</div>'
  + ill("app/cr_dnin.jpg", 230, 360, 620, -1.5) + stk(HEART, 76, 890, 420, 10)),
 (f'<div class="a t" style="top:230px">Попробуйте сами</div>'
  + f'<div class="a" style="left:0;width:1080px;top:340px;text-align:center">{strip("первая неделя планера — бесплатно", "#F3DFA6", INK, -1.5, 54)}</div>'
  + f'<div class="a" style="left:100px;width:880px;top:440px;{TXT}">А дневник можно один раз попробовать бесплатно.</div>'
  + ill("app/cr_all.jpg", 310, 580, 460, 0)
  + f'<div class="a" style="left:90px;width:900px;top:1240px;text-align:center;font:400 44px/1.4 K;color:{INK}">Напишите «ХОЧУ ССЫЛКУ» в комментариях, и я пришлю её вам</div>'
  + f'<div class="a" style="left:90px;width:900px;top:1385px;{TXT}">или ссылка в шапке профиля</div>'
  + stk(HEART, 80, 880, 600, 12) + stk(SPARK, 64, 160, 640, 0)),
]
os.makedirs("../post_planer", exist_ok=True)
for i, body in enumerate(Q, 1):
    open(f"../post_planer/post_{i}.html", "w").write(f'<html><head><meta charset="utf-8"><style>{PCSS}</style></head><body><div class=s><div class=in>{body.replace(chr(34)+"app/", chr(34)+"../storis/app/")}</div></div></body></html>')
json.dump(len(Q), open("../post_planer/n.json", "w"))
