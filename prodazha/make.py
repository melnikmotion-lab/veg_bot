# Список продаж. Правим ITEMS и запускаем: python3 make.py && node pdf.js
# статус: 'net' — есть, ещё не выставили (красный); 'vyst' — выставлен (жёлтый); 'prodano' — продано (зелёный)
ITEMS = [
    ('planshet_mini.jpg', 'Экранник Huion Kamvas Pro 16 (2.5K), GT1602 — в Батуми', [
        ('Threads', '$300', 'vyst'),
        ('Telegram, чат «Барахолка Батуми»', '$300', 'vyst'),
    ]),
    ('gitara_mini.jpg', 'Электрогитара Cort KX507MS (модель и серийный номер IE241101652 — на голове грифа), сделана в Индонезии; 7 струн, веерные лады (multi-scale), активные звукосниматели Fishman, цвет Star Dust Green; с чехлом Cort. Почти новая, играли пару раз — в Батуми', [('Threads — надо выставить', '$800', 'net'), ('Telegram, чат «Барахолка Батуми» — надо выставить', '$800', 'net')]),
    ('parblo_mini.jpg', 'Графический планшет Parblo A610 Plus V2 (без экрана), рабочее поле 10×6 дюймов, 10 кнопок; перо без батарейки с подставкой и запасными наконечниками. Поверхность в царапинах — в Батуми', [('—', '$20', 'net')]),
    ('zakladka_mini.jpg', 'Закладка «Шлем Саурона» («Властелин колец»), напечатана на 3D-принтере — в Батуми', [('—', '$5', 'net')]),
    ('bredberi_mini.jpg', 'Книга: Рэй Брэдбери, «451° по Фаренгейту», Эксмо, серия Pocket book, мягкая обложка — в Батуми', [('—', '$4', 'net')]),
    ('shantaram_mini.jpg', 'Книга: Грегори Дэвид Робертс, «Шантарам», Азбука, The Big Book, твёрдая обложка, 864 стр. — в Батуми', [('—', '$8', 'net')]),
    ('elka_mini.jpg', 'Ёлка искусственная, с подставкой', [
        ('—', '1 000 ₴', 'net'),
    ]),
    ('puhovik_mini.jpg', 'Пуховик женский Termit, размер M (165/92A), мембрана 3000/3000', [
        ('—', '1 200 ₴', 'net'),
    ]),
    ('kolonki_mini.jpg', 'Колонки SVEN, пара, с проводами. Похрипывают', [
        ('—', '150 ₴', 'net'),
    ]),
    ('samsung_mini.jpg', 'Планшет Samsung, старый, работает очень плохо (модель не проверял)', [('—', '500 ₴', 'net')]),
    ('printer_mini.jpg', 'МФУ HP psc 1315: сканер работает, принтер надо чинить', [('—', '200 ₴', 'net')]),
    ('blender_mini.jpg', 'Блендер NutriBullet (Magic Bullet): мотор, стакан, нож', [('—', '900 ₴', 'net')]),
    ('kofemolka_mini.jpg', 'Кофемолка Bosch TSM6A011W, 180 Вт, белая', [('—', '600 ₴', 'net')]),
    ('valyaeva_mini.jpg', 'Книги: Ольга Валяева «Исцеление женской души», том 1 и том 2', [('—', '1 300 ₴', 'net')]),
    ('andelin_mini.jpg', 'Книга: Хелен Анделин «Очаровательная девушка»', [('—', '200 ₴', 'net')]),
    ('igrushki_mini.jpg', 'Ёлочные игрушки: 7 расписных шаров в коробке, звезда на макушку, санки, олень в шарфе, снежинка, олень, стрекоза, стеклянные шары', [('—', '450 ₴', 'net')]),
    ('drel_mini.jpg', 'Дрель ударная Agojama с ручкой, в кейсе; набор свёрл и держатель бит', [('—', '600 ₴', 'net')]),
    ('shurupovert_mini.jpg', 'Шуруповёрт аккумуляторный JVG-Technik, 12 В, в кейсе: аккумулятор, зарядка, биты', [('—', '450 ₴', 'net')]),
    ('mridanga_mini.jpg', 'Мриданга в чехле, с ремнём. Немного подбита, поиграна', [('—', '3 000 ₴', 'net')]),
    ('utyug_mini.jpg', 'Утюг Tefal Virtuo FV1710, 1740–2070 Вт (по наклейке)', [('—', '450 ₴', 'net')]),
    ('animator_mini.jpg', 'Книга: Ричард Уильямс «Аниматор: набор для выживания»', [('—', '500 ₴', 'net')]),
    ('toster_mini.jpg', 'Тостер Philips, белый (модель не проверял)', [('—', '450 ₴', 'net')]),
    ('uvlazhnitel_mini.jpg', 'Увлажнитель воздуха Lullaby, мини, белый', [('—', '300 ₴', 'net')]),
    ('chasy_mini.jpg', 'Часы adidas Originals Aberdeen, настоящие: синие, трилистник в горошек, силиконовый ремешок, 5 ATM', [('—', '800 ₴', 'net')]),
    ('morozhenitsa_mini.jpg', 'Мороженица VinIS, белая (модель не проверял)', [('—', '600 ₴', 'net')]),
    ('sokovyzhimalka_mini.jpg', 'Соковыжималка Bosch, 700 Вт, широкая горловина XXL, с кувшином (модель не проверял)', [('—', '2 800 ₴', 'net')]),
    ('bespereboynik_mini.jpg', 'Бесперебойник (ИБП) Eaton 5E 1100i USB: 1100 ВА / 660 Вт, выпущен в мае 2022. Работает, почти не пользовались', [('—', '3 500 ₴', 'net')]),
    ('svadebnoe_mini.jpg', 'Свадебное платье: белое, длинное, с прозрачными рукавами-фонариками на манжетах с пуговицами, со шлейфом. Размер — спросить; есть ли фата — уточнить', [('—', '3 500 ₴', 'net')]),
]
NEW = {
    'planshet': '$399 (Klarna), $436–489 (eBay)',
    'gitara': '£499 по скидке (было £899, Великобритания); $920 (США); в Украине в магазинах не нашли',
    'parblo': 'около $45–50 (Amazon, магазины США); на Amazon сейчас нет в наличии; б/у на eBay — $15–35',
    'zakladka': 'готовой такой в магазинах не нашёл; файл для печати — $3; другие вещи с Сауроном на Etsy — от $50',
    'bredberi': '213–390 ₽ (Эксмо, Чакона) — около $3–5',
    'shantaram': '1 449 ₽ по скидке, было 1 768 ₽ (Буквоед) — около $18',
    'elka': 'простая 180 см — 899–1 390 ₴; литая — 4 299–5 094 ₴',
    'puhovik': 'Termit — бренд «Спортмастера», он есть только в России и Беларуси; там такая куртка с мембраной 3000 — 6 499 ₽, пуховики Termit — 4 899–10 999 ₽',
    'kolonki': 'модель не видна на фото; похожие деревянные SVEN 2.0 — нужна наклейка с модели',
    'samsung': 'снят с продажи; новый Galaxy Tab S10 FE — от 21 799 ₴',
    'printer': 'снят с продажи; новый HP DeskJet 2320 — 2 599 ₴',
    'blender': 'NutriBullet 600 Вт — 2 499 ₴',
    'kofemolka': '1 299–1 399 ₴',
    'valyaeva': 'оба тома: 1 899 ₴ (Prom.ua); 3 970 ₽ в магазине Валяевых',
    'andelin': 'в Украине в магазинах нет; в России 929–1 115 ₽ (Читай-город)',
    'igrushki': 'не проверял',
    'drel': 'Agojama в Украине нет; похожая Sthor 600 Вт — 1 650 ₴',
    'shurupovert': 'JVG в Украине нет; похожий Intertool 12 В — 782–1 206 ₴',
    'mridanga': 'в Индии ₹3 180–3 980 (≈1 500–1 900 ₴) без доставки; в Европе около €400; в Украине не нашли',
    'utyug': '999–1 068 ₴',
    'animator': 'на русском не продаётся; украинское издание — 663–1 052 ₴',
    'toster': '1 499 ₴, если это HD2581',
    'uvlazhnitel': 'марки Lullaby в магазинах нет; такой же мини на 500 мл — от 349 ₴ (Rozetka)',
    'chasy': 'серия Aberdeen; в Украине не продаётся, на eBay — около $69',
    'morozhenitsa': '1 190–1 307 ₴, если это VIC-1500',
    'sokovyzhimalka': '7 599 ₴, если это MES25G0',
    'bespereboynik': '6 669 ₴ (Rozetka), 7 803 ₴ (Vencon); в обоих сейчас нет в наличии',
    'svadebnoe': 'мы купили за 8 000 ₴',
}
PAGE = '''
<div style="page-break-before:always"></div>
<h1>Куда выложить в Киеве</h1><div class="d">проверено 4 декабря 2026; где написано «не проверял», источника нет</div>
<h2>Для всех вещей</h2><ul>
<li><b>OLX</b> — olx.ua/kiev. Бесплатно, но в каждой рубрике есть лимит бесплатных объявлений. Лучше продавать через «OLX Доставку»: деньги приходят, когда покупатель осмотрел и забрал вещь. Вещь до 30 кг и стоимостью до 24 799 ₴.</li>
<li><b>monoбазар</b> — в приложении monobank, раздел «Маркет». Деньги приходят после того, как покупатель получил посылку. Комиссия обещана 1,9%; сколько сейчас, не проверял.</li>
<li><b>Kidstaff</b> — kidstaff.com.ua. Есть разделы для взрослых: «Женский гардероб», «Мелкая бытовая техника», книги, «Новогодние елки», «Новогодние игрушки». Бесплатно ли, не проверял.</li>
<li><b>Telegram</b> — чат «БАРАХОЛКА КИЕВ», t.me/baraholka_kyiv (сколько людей, не проверял). Есть ещё «Барахолка Київ Буча Ірпінь», около 10 тыс. человек, но ссылку на него не нашли.</li>
<li><b>Facebook Marketplace</b> и группы «Барахолка Київ» — есть, но ссылки и число людей не проверял.</li>
</ul>
<h2>Пуховик, часы</h2><ul>
<li><b>Shafa</b> — shafa.ua. Одежда, аксессуары. Комиссия около 7% (по статье, официально не проверял).</li>
<li>Kidstaff («Женский гардероб»), OLX, monoбазар.</li>
</ul>
<h2>Техника и инструмент</h2><ul>
<li>OLX (разделы «Электроника», «Дом и сад»), monoбазар, Kidstaff («Мелкая бытовая техника»), Shafa, Telegram-барахолка.</li>
</ul>
<h2>Ёлка и игрушки</h2><ul>
<li>Kidstaff («Новогодние елки», «Новогодние игрушки»), OLX, Telegram-барахолка. Декабрь — лучшее время, выставлять сразу.</li>
</ul>
<h2>Мриданга</h2><ul>
<li><b>OLX</b> — «Хобби → Музыкальные инструменты → Ударные», Киев. Других мриданг там сейчас нет.</li>
<li><b>Кришнаитская община Киева</b> — iskcon.org.ua, по воскресеньям в храме праздники с киртанами. Отдельного чата для продажи не нашли.</li>
</ul>
<h2>Книги</h2><ul>
<li><b>OLX</b>, раздел «Букинистика», Киев; <b>Shafa</b>, раздел «Книги»; <b>Kebuk</b> — kebuk.com.ua; Telegram «Книжковий Базар» — t.me/bookbazarua.</li>
<li><b>Важно.</b> В Украине запрещено распространять книги российских издательств (закон № 2309-IX). Объявления с такими книгами на OLX и Shafa снимают. Касается ли это разовой продажи своих книг, разъяснения не нашли. Перед продажей посмотрите в конце каждой книги, где она издана. Если в России, надёжнее продать из рук в руки.</li>
</ul>
<h2>Чтобы не обманули</h2><ul>
<li>Продавать через OLX Доставку или monoбазар. Незнакомым людям из Telegram и Facebook предоплату не отправлять и данные карты, кроме номера, не давать.</li>
</ul>
'''
NAMES = {'net': 'не выставлен', 'vyst': 'выставлен', 'prodano': 'продано'}

# Курс НБУ на 9.12.2026: $1 = 45,03 ₴, 1 ₾ = 17,39 ₴, значит $1 ≈ 2,59 ₾
UAH_PER_USD = 45.03
GEL_PER_USD = 2.59

def num(x):
    return f'{round(x):,}'.replace(',', ' ')

def two_currencies(price):
    """'$20' -> '$20 ≈ 52 ₾'; '1 000 ₴' -> '1 000 ₴ ≈ $22'."""
    if price.startswith('$'):
        return f'{price}<br>≈ {num(float(price[1:].replace(" ", "")) * GEL_PER_USD)} ₾'
    if price.endswith('₴'):
        return f'{price}<br>≈ ${num(float(price[:-1].replace(" ", "")) / UAH_PER_USD)}'
    return price

rows = []
for photo, name, places in ITEMS:
    n = len(places)
    for i, (where, price, st) in enumerate(places):
        head = f'<td rowspan="{n}"><img src="{photo}"></td><td rowspan="{n}">{name}</td><td rowspan="{n}" class="new">{NEW[photo[:-9]]}</td>' if i == 0 else ''
        rows.append(f'<tr class="{st}">{head}<td>{where}</td><td class="p">{two_currencies(price)}</td><td>{NAMES[st]}</td></tr>')

html = '''<!doctype html><html><head><meta charset="utf-8"><style>
@page{size:A4 landscape;margin:16mm}
body{font-family:"DejaVu Sans",sans-serif;color:#222}
h1{font-size:24px;margin:0 0 4px}
h2{font-size:16px;margin:14px 0 4px}
ul{margin:0;padding-left:20px;font-size:13px;line-height:1.45}
li{margin-bottom:4px}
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
<h1>Что продаём</h1><div class="loc">Экранник Huion, гитара Cort, планшет Parblo, закладка и книги Брэдбери и «Шантарам» — в Батуми. Остальные вещи — в Киеве, Украина</div><div class="d">обновлено 9 декабря 2026 · курс НБУ на 9 декабря: $1 = 45 ₴, $1 ≈ 2,59 ₾</div>
<div class="leg"><span style="background:#f7c2c2">есть, ещё не выставили</span><span style="background:#fff1a8">выставлен</span><span style="background:#c8efc4">продано</span></div>
<table><tr><th>Фото</th><th>Вещь</th><th>Новая стоит</th><th>Где выставили</th><th>Продаём за</th><th>Статус</th></tr>
''' + '\n'.join(rows) + '\n</table>'+PAGE+'</body></html>\n'
open('prodazha.html', 'w').write(html)
