# Список продаж. Правим ITEMS и запускаем: python3 make.py && node pdf.js
# статус: 'net' — есть, ещё не выставили (красный); 'vyst' — выставлен (жёлтый); 'prodano' — продано (зелёный)
ITEMS = [
    ('planshet_mini.jpg', 'Экранник Huion Kamvas Pro 16 (2.5K), GT1602 — в Батуми', [
        ('Threads', '$300', 'vyst'),
        ('Telegram, чат «Барахолка Батуми»', '$300', 'vyst'),
    ]),
    ('elka_mini.jpg', 'Ёлка искусственная, с подставкой', [
        ('—', '1 000 ₴', 'net'),
    ]),
    ('puhovik_mini.jpg', 'Пуховик женский Termit, размер M (165/92A), мембрана 3000/3000', [
        ('—', '1 200 ₴', 'net'),
    ]),
    ('kolonki_mini.jpg', 'Колонки SVEN, пара, с проводами', [
        ('—', '250 ₴', 'net'),
    ]),
    ('samsung_mini.jpg', 'Планшет Samsung (модель не проверял)', [('—', '1 700 ₴', 'net')]),
    ('printer_mini.jpg', 'МФУ HP psc 1315: принтер, сканер, копир', [('—', '400 ₴', 'net')]),
    ('blender_mini.jpg', 'Блендер NutriBullet (Magic Bullet): мотор, стакан, нож', [('—', '900 ₴', 'net')]),
    ('kofemolka_mini.jpg', 'Кофемолка Bosch TSM6A011W, 180 Вт, белая', [('—', '600 ₴', 'net')]),
    ('valyaeva_mini.jpg', 'Книги: Ольга Валяева «Исцеление женской души», том 1 и том 2', [('—', '1 300 ₴', 'net')]),
    ('andelin_mini.jpg', 'Книга: Хелен Анделин «Очаровательная девушка»', [('—', '200 ₴', 'net')]),
    ('igrushki_mini.jpg', 'Ёлочные игрушки: 7 расписных шаров в коробке, звезда на макушку, санки, олень в шарфе, снежинка, олень, стрекоза, стеклянные шары', [('—', '450 ₴', 'net')]),
    ('drel_mini.jpg', 'Дрель ударная Agojama с ручкой, в кейсе; набор свёрл и держатель бит', [('—', '600 ₴', 'net')]),
    ('shurupovert_mini.jpg', 'Шуруповёрт аккумуляторный JVG-Technik, 12 В, в кейсе: аккумулятор, зарядка, биты', [('—', '450 ₴', 'net')]),
    ('mridanga_mini.jpg', 'Мриданга в чехле, с ремнём', [('—', '7 000 ₴', 'net')]),
    ('utyug_mini.jpg', 'Утюг Tefal Virtuo FV1710, 1740–2070 Вт (по наклейке)', [('—', '450 ₴', 'net')]),
    ('animator_mini.jpg', 'Книга: Ричард Уильямс «Аниматор: набор для выживания»', [('—', '1 800 ₴', 'net')]),
    ('toster_mini.jpg', 'Тостер Philips, белый (модель не проверял)', [('—', '450 ₴', 'net')]),
    ('uvlazhnitel_mini.jpg', 'Увлажнитель воздуха Lullaby, мини, белый', [('—', '300 ₴', 'net')]),
    ('chasy_mini.jpg', 'Часы adidas Originals, синие, силиконовый ремешок', [('—', '800 ₴', 'net')]),
    ('morozhenitsa_mini.jpg', 'Мороженица VinIS, белая (модель не проверял)', [('—', '600 ₴', 'net')]),
    ('sokovyzhimalka_mini.jpg', 'Соковыжималка Bosch, 700 Вт, широкая горловина XXL, с кувшином (модель не проверял)', [('—', '2 800 ₴', 'net')]),
]
NEW = {
    'planshet': '$399 (Klarna), $436–489 (eBay)',
    'elka': 'простая 180 см — 899–1 390 ₴; литая — 4 299–5 094 ₴',
    'puhovik': 'в Украине не продаётся; в России 12 999 ₽',
    'kolonki': 'не проверял',
    'samsung': 'снят с продажи; новый Galaxy Tab S10 FE — от 21 799 ₴',
    'printer': 'снят с продажи; новый HP DeskJet 2320 — 2 599 ₴',
    'blender': 'NutriBullet 600 Вт — 2 499 ₴',
    'kofemolka': '1 299–1 399 ₴',
    'valyaeva': 'не проверял (в магазинах Украины не нашли)',
    'andelin': 'не проверял (в магазинах Украины не нашли)',
    'igrushki': 'не проверял',
    'drel': 'Agojama в Украине нет; похожая Sthor 600 Вт — 1 650 ₴',
    'shurupovert': 'JVG в Украине нет; похожий Intertool 12 В — 782–1 206 ₴',
    'mridanga': 'в Европе около €400 (≈19 700 ₴); в Украине не нашли',
    'utyug': '999–1 068 ₴',
    'animator': 'на русском не продаётся; украинское издание — 663–1 052 ₴',
    'toster': '1 499 ₴, если это HD2581',
    'uvlazhnitel': 'в магазинах не нашли; новый у частника — 550 ₴',
    'chasy': 'модель не знаем; синие adidas Originals — 3 320–4 554 ₴',
    'morozhenitsa': '1 190–1 307 ₴, если это VIC-1500',
    'sokovyzhimalka': '7 599 ₴, если это MES25G0',
}
NAMES = {'net': 'не выставлен', 'vyst': 'выставлен', 'prodano': 'продано'}

rows = []
for photo, name, places in ITEMS:
    n = len(places)
    for i, (where, price, st) in enumerate(places):
        head = f'<td rowspan="{n}"><img src="{photo}"></td><td rowspan="{n}">{name}</td><td rowspan="{n}" class="new">{NEW[photo[:-9]]}</td>' if i == 0 else ''
        rows.append(f'<tr class="{st}">{head}<td>{where}</td><td class="p">{price}</td><td>{NAMES[st]}</td></tr>')

html = '''<!doctype html><html><head><meta charset="utf-8"><style>
@page{size:A4 landscape;margin:16mm}
body{font-family:"DejaVu Sans",sans-serif;color:#222}
h1{font-size:24px;margin:0 0 4px}
.loc{font-size:15px;margin:0 0 4px}
.d{color:#666;font-size:12px;margin-bottom:16px}
table{width:100%;border-collapse:collapse;font-size:13px}
th{background:#3a3a3a;color:#fff;text-align:left;padding:8px}
td{border-bottom:1px solid #999;padding:8px;vertical-align:middle}
tr{page-break-inside:avoid}
td.new{font-size:12px;color:#444;width:190px}
td.p{font-weight:bold;white-space:nowrap}
img{width:110px;border-radius:6px}
tr.vyst td{background:#fff1a8}
tr.prodano td{background:#c8efc4}
tr.net td{background:#f7c2c2}
.leg{font-size:12px;margin:0 0 12px}.leg span{display:inline-block;padding:3px 10px;border-radius:4px;margin-right:8px}
</style></head><body>
<h1>Что продаём</h1><div class="loc">Экранник Huion — в Батуми. Остальные вещи — в Киеве, Украина</div><div class="d">обновлено 4 декабря 2026</div>
<div class="leg"><span style="background:#f7c2c2">есть, ещё не выставили</span><span style="background:#fff1a8">выставлен</span><span style="background:#c8efc4">продано</span></div>
<table><tr><th>Фото</th><th>Вещь</th><th>Новая стоит</th><th>Где выставили</th><th>Продаём за</th><th>Статус</th></tr>
''' + '\n'.join(rows) + '\n</table></body></html>\n'
open('prodazha.html', 'w').write(html)
