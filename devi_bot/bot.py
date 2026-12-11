# Бизнес-бот Марины Смит (DeviAcademy).
# Подключается к Телеграму Марины: Настройки → Telegram для бизнеса → Чат-боты.
# Человек из формы присылает «Здравствуйте! Хочу узнать про курс»
# (или «…про курс «Самоценность»») → бот от имени Марины шлёт приветствие
# этого курса с кнопкой «Сколько стоит курс?» →
# по кнопке — ответ про цену. Дальше пишет Лила сама.
import json, os, time, urllib.request, urllib.error

TOKEN = os.environ.get("BOT_TOKEN", "").strip()
API = f"https://api.telegram.org/bot{TOKEN}/"
# два курса: у каждого свой текст в ссылке, своё приветствие и свой ответ про цену
# (смайлики, знаки и большие буквы в тексте человека не важны)
COURSES = {
    "astro": {
        "triggers": ["Здравствуйте! Хочу узнать про курс", "Хочу узнать про курс",
                     "(Пожалуйста не меняйте это сообщение) Астрологический курс",
                     "Здравствуйте! (Пожалуйста не меняйте это сообщение) Астрологический курс",
                     "(Пожалуйста, не меняйте это сообщение) Здравствуйте! Астрологический курс",
                     "(Пожалуйста, не меняйте это сообщение, просто отправьте его) Здравствуйте! Астрологический курс"],
        "greeting": 'Здравствуйте! 🌸 Меня зовут Лила, я менеджер школы DeviAcademy.\n\nКурс ведической астрологии ведёт Марина Смит, основательница школы. Она в астрологии уже 11 лет 🔮\n\n<b>Марина говорит: гороскоп не приговор; его не просто можно, а нужно поменять. На курсе она учит, как это делается: как увидеть свою судьбу и как изменить её в лучшую сторону ✨</b>\n\nКурс идёт ступенями, и вы сами выбираете, докуда дойти:\n\n🌱 <b>Базовый, 4 месяца.</b> Вы поймёте себя и своих близких: посмотрите гороскоп мужа, детей, мамы, увидите в их жизни повторяющиеся сценарии и поймёте, как их преодолеть. Некоторые ученицы уже после базового курса помогают подругам и родным.\n\n🌳 <b>Полный, 11 месяцев.</b> Знания глубже и подробнее. С ними вы сможете консультировать других людей.\n\n💫 Начать можно с одного месяца и посмотреть, по душе ли вам. Учатся все в одной группе. В прошлой группе все, кто пришли на 4 месяца, остались учиться дальше, так как им очень понравилось.\n\nОтзывы о работе с Мариной можно почитать здесь 💬\nhttps://t.me/+aRnIA6fRqTthNDVi\n\nЧтобы узнать цену, нажмите кнопку ниже 👇',
        "button": "Сколько стоит курс?",
        "price": 'Курс стоит 45 $ в месяц. Это 2 занятия в неделю: один теоретический урок и одна практика. Практиковаться будете на своих же гороскопах.\n\n🌱 Базовый, 4 месяца — 180 $.\n🌳 Полный, 11 месяцев — 450 $.\n\nПлатить можно помесячно или сразу за весь курс. Если решите остановиться, просто не платите за следующий месяц.\n\nЧтобы закрепить место, достаточно предоплаты 10 $.\n\nСкоро пришлю вам более детальную информацию 🔮✨',
    },
    "sam": {
        "triggers": ["Здравствуйте! Хочу узнать про курс «Самоценность»",
                     "(Пожалуйста не меняйте это сообщение) Самоценность",
                     "Здравствуйте! (Пожалуйста не меняйте это сообщение) Самоценность",
                     "(Пожалуйста, не меняйте это сообщение) Здравствуйте! Самоценность",
                     "(Пожалуйста, не меняйте это сообщение, просто отправьте его) Здравствуйте! Самоценность",
                     "Хочу узнать про курс «Самоценность»"],
        "greeting": (
            "Здравствуйте! 🌸 Меня зовут Лила, я менеджер школы DeviAcademy.\n\n"
            "Курс «Самоценность личности» ведёт Марина Смит. Она ведический астролог и психолог 🔮\n\n"
            "Перед курсом Марина составляет гороскоп каждой участницы. По нему она видит, "
            "чего человек боится и что у него получается ✨\n\n"
            "<b>Марина сама прошла через очень тяжёлое время, когда опоры не было ни в ком и ни в чём. "
            "Она нашла формулу, по которой выбралась сама, и теперь помогает выбраться другим "
            "из сложных ситуаций 🤍</b>\n\n"
            "Эта формула — четыре этапа курса:\n\n"
            "👁 <b>Наблюдаем</b> — видите, как строите отношения с собой и с другими.\n\n"
            "🛡 <b>Я в роли тела</b> — замечаете, как защищаетесь, когда больно или страшно.\n\n"
            "🕊 <b>Выход из боли</b> — отделяете свою жизнь от чужих ожиданий.\n\n"
            "🌿 <b>Возвращение к себе</b> — находите свои ценности, таланты, радости и цели.\n\n"
            "Отзывы о работе с Мариной можно прочитать здесь 💬\n"
            "https://t.me/+aRnIA6fRqTthNDVi\n\n"
            "Группа будет небольшая. Чтобы узнать цену и записаться, нажмите кнопку ниже 👇"
        ),
        "button": "Сколько стоит курс?",
        "price": (
            "Курс идёт три месяца, это 13 недель. Встреча раз в неделю, от часа до двух. "
            "На каждой есть теория и практика.\n\n"
            "Весь курс стоит 150 $. Можно заплатить сразу, можно по 50 $ в месяц.\n\n"
            "В подарок Марина ответит на ваш вопрос по вашему гороскопу.\n\n"
            "Чтобы закрепить место, достаточно предоплаты 10 $.\n\n"
            "Скоро пришлю вам подробности 🔮✨"
        ),
    },
}
SEEN_FILE = os.environ.get("SEEN_FILE", "seen.json")

def call(method, **params):
    req = urllib.request.Request(API + method, data=json.dumps(params).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=70) as r:
            return json.load(r).get("result")
    except urllib.error.HTTPError as e:
        print(method, e.code, e.read()[:300], flush=True)
    except Exception as e:
        print(method, "error", e, flush=True)


# приписка в рекламных ссылках, чтобы человек не менял текст
NOTE = "Пожалуйста, не меняйте это сообщение, просто отправьте его 🌸"


def norm(t):
    # сравниваем без учёта больших букв, знаков и пробелов
    return "".join(ch for ch in (t or "").lower().replace("ё", "е") if ch.isalnum())


def load_seen():
    try:
        return json.load(open(SEEN_FILE))
    except Exception:
        return {"greeted": [], "priced": []}


seen = load_seen()
owners = {}  # business_connection_id -> id владельца (Марины)


def save():
    json.dump(seen, open(SEEN_FILE, "w"))


def owner_of(conn_id):
    if conn_id not in owners:
        c = call("getBusinessConnection", business_connection_id=conn_id)
        owners[conn_id] = c["user"]["id"] if c else None
    return owners[conn_id]


def mark_of(key, chat):
    # астрокурс — просто номер чата (как было), «Самоценность» — с приставкой
    return chat if key == "astro" else f"{key}:{chat}"


def on_business_message(m):
    conn = m.get("business_connection_id")
    chat = m["chat"]["id"]
    if not conn or m.get("from", {}).get("id") == owner_of(conn):
        return  # пишет сама Марина/Лила — молчим
    text = norm(m.get("text"))
    if text.endswith(norm(NOTE)):  # новые ссылки: просьба не менять текст
        text = text[:-len(norm(NOTE))]
    for key, c in COURSES.items():
        if text in [norm(t) for t in c["triggers"]]:
            break
    else:
        return
    mark = mark_of(key, chat)
    if mark in seen["greeted"]:
        return
    r = call("sendMessage", business_connection_id=conn, chat_id=chat, text=c["greeting"],
             link_preview_options={"is_disabled": True},
             parse_mode="HTML",
             reply_markup={"inline_keyboard": [[{"text": c["button"], "callback_data": "price:" + key}]]})
    if r:
        seen["greeted"].append(mark)
        save()


def on_callback(q):
    call("answerCallbackQuery", callback_query_id=q["id"])
    m = q.get("message") or {}
    conn = m.get("business_connection_id")
    chat = (m.get("chat") or {}).get("id")
    data = q.get("data") or ""
    key = "astro" if data == "price" else data.split(":", 1)[-1]  # "price" — кнопки, отправленные раньше
    if data.startswith("zapis:") and key in COURSES and conn and chat:
        return on_zapis(conn, chat, key)
    if not data.startswith("price") or key not in COURSES or not conn or not chat:
        return
    mark = mark_of(key, chat)
    if mark in seen["priced"]:
        return
    if call("sendMessage", business_connection_id=conn, chat_id=chat, text=COURSES[key]["price"],
            reply_markup={"inline_keyboard": [[{"text": "Записаться за 10 $", "callback_data": "zapis:" + key}]]}):
        seen["priced"].append(mark)
        save()


def on_zapis(conn, chat, key):
    # реквизиты лежат в переменной REKVIZITY на Railway (репозиторий публичный)
    text = os.environ.get("REKVIZITY", "").strip()
    mark = mark_of(key, chat)
    zap = seen.setdefault("zapis", [])
    if not text or mark in zap:
        return
    if call("sendMessage", business_connection_id=conn, chat_id=chat, text=text,
            parse_mode="HTML", link_preview_options={"is_disabled": True}):
        zap.append(mark)
        save()


def main():
    if ":" not in TOKEN:
        print("Нет BOT_TOKEN — впишите токен в Variables на Railway", flush=True)
        while True:
            time.sleep(3600)
    me = call("getMe")
    print("Бот запущен:", me and me.get("username"), flush=True)
    offset = None
    while True:
        ups = call("getUpdates", offset=offset, timeout=50,
                   allowed_updates=["business_connection", "business_message", "callback_query"])
        for u in ups or []:
            offset = u["update_id"] + 1
            try:
                if "business_connection" in u:
                    c = u["business_connection"]
                    owners[c["id"]] = c["user"]["id"]
                    print("Подключение:", c["user"].get("username"), "включено" if c.get("is_enabled") else "выключено", flush=True)
                elif "business_message" in u:
                    on_business_message(u["business_message"])
                elif "callback_query" in u:
                    on_callback(u["callback_query"])
            except Exception as e:
                print("ошибка", e, flush=True)
        if ups is None:
            time.sleep(5)


if __name__ == "__main__":
    main()
