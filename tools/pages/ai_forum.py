# -*- coding: utf-8 -*-
"""Деловой форум по ИИ в Бишкеке — отдельный лендинг /ai-forum."""
import json
from html import escape

from shell import WA, TG, MAX, TG_CHANNEL, ICON_WA, ICON_TG, attr

SLUG = "ai-forum"
TITLE = "Форум по искусственному интеллекту в Бишкеке — 13 февраля 2027"
DESC = ("Деловой форум по ИИ в Бишкеке 13 февраля 2027: пять спикеров о внедрении, "
        "ИИ-агентах, инвестициях, управлении и влиянии технологий на прибыль. "
        "Очное участие и онлайн-трансляция.")
KEYWORDS = ("форум по искусственному интеллекту, форум по ИИ Бишкек, ИИ для бизнеса, "
            "ИИ-агенты, автоматизация компании, 13 февраля 2027")
NAME = "Форум по ИИ в Бишкеке"
BODY_CLASS = "ai-forum-page"
EXTRA_HEAD = """
<link rel="stylesheet" href="/assets/ai-forum.css">
<script src="/assets/ai-forum.js" defer></script>"""
IMG = "/assets/img/" + SLUG

SPEAKERS = [
    {
        "name": "Олег Баранов",
        "image": "sp-baranov.webp",
        "role": "Собственник международной компании «Путь дракона»",
        "bio": [
            "Предприниматель с 2008 года. В собственных проектах применяет ИИ "
            "в продажах, продвижении, финансах, рекрутинге и обучении команды.",
            "Автор книг для предпринимателей, спикер деловых форумов. Его статьи "
            "публиковали Harvard Business Review и «Генеральный директор»."
        ]
    },
    {
        "name": "Доктор Дарья Васильева",
        "image": "sp-vasilyeva.webp",
        "role": "Инвестор, основатель и CEO RaiseTalks, основатель GETVISION",
        "bio": [
            "PhD, MBA. Более 17 лет работает на рынках капитала. "
            "Сумма закрытых ею сделок превышает $3 млрд."
        ]
    },
    {
        "name": "Евгений Коваленко",
        "image": "sp-kovalenko.webp",
        "role": "Предприниматель, владелец производственных компаний",
        "bio": [
            "Развивает производства декора и отделочных материалов, "
            "а также IT- и рекрутинговый бизнес."
        ]
    },
    {
        "name": "Вячеслав Яхонтов",
        "image": "sp-yakhontov.webp",
        "role": "Основатель и главный методолог YES•GROUP",
        "bio": [
            "Специализируется на стратегии, управленческих системах и автоматизации. "
            "За три года его команда выполнила свыше 500 проектов в 8 странах "
            "и более чем 30 отраслях. Создаёт собственный AI-движок."
        ]
    },
    {
        "name": "Слава Понков",
        "image": "sp-ponkov.webp",
        "role": "Предприниматель",
        "bio": [
            "Запускал бизнес в Индонезии с использованием ИИ. Покажет кейс, "
            "в котором команда уменьшилась с 70 до 28 человек, "
            "а годовая прибыль выросла в два раза."
        ]
    }
]

TALKS = [
    {
        "speaker": 0,
        "time": "11:00–12:00",
        "title": "Как внедрить ИИ в компании",
        "points": [
            "С чего начать",
            "Безопасность, память, боты и агенты",
            "Сервисы для работы с ИИ",
            "Как построить контент-завод"
        ]
    },
    {
        "speaker": 1,
        "time": "12:30–13:15",
        "title": "Капитал 2027: как AI переписывает правила венчурной сделки",
        "points": [
            "Почему каждый второй венчурный доллар сегодня уходит в AI",
            "Как инвесторы с помощью AI находят, оценивают и проверяют стартапы",
            "Семь правил венчурной сделки, которые AI уже переписал: от поиска стартапов до отчётности после раунда",
            "В 2027 году данные побеждают красивую историю, но решение по-прежнему принимает человек"
        ]
    },
    {
        "speaker": 2,
        "time": "13:15–14:00",
        "title": "Автоматизация бизнеса с помощью ИИ-агентов и ИИ-ERP",
        "points": [
            "Автоматизация бизнес-процессов с помощью ИИ-агентов и ИИ-ERP",
            "Как собственнику передать ИИ-агентам рутинные задачи и контроль бизнес-процессов",
            "Практический кейс внедрения ИИ в действующей компании"
        ]
    },
    {
        "speaker": 3,
        "time": "15:00–16:00",
        "title": "Собственник в эпоху AI: из управленца — в архитектора системы",
        "points": [
            "Как встроить AI в основу компании: от отдельных инструментов к AI-агентам, которые ведут функции",
            "Какую рутину агенты забирают целиком, а какую работу выгоднее оставить людям",
            "Как меняются мышление, привычки и правила работы, когда рядом с людьми работают агенты",
            "Что собственник оставляет за собой: переход от управления к архитектуре системы"
        ]
    },
    {
        "speaker": 4,
        "time": "16:00–17:00",
        "title": "ИИ в реальном бизнесе: масштабирование, эффективность и ограничения",
        "points": [
            "Запуск бизнеса в Индонезии с помощью искусственного интеллекта",
            "Критический взгляд на применение ИИ и измерение его влияния на прибыль",
            "Практический опыт попытки создания масштабной платформы",
            "Реальный кейс: команда сократилась с 70 до 28 человек, прибыль за год выросла вдвое"
        ]
    }
]

QUESTIONS = [
    (0, "С чего начать внедрение ИИ в компании?"),
    (1, "Почему каждый второй венчурный доллар сегодня уходит в AI?"),
    (2, "Как передать ИИ-агентам рутину и контроль процессов?"),
    (3, "Что отдать агентам, а что выгоднее оставить людям?"),
    (4, "Как измерить, влияет ли ИИ на прибыль?"),
    (0, "Как построить контент-завод?")
]

AUDIENCE = [
    ("Владельцам бизнеса",
     "Определить, какие направления поручить ИИ, как перераспределить обязанности "
     "и на чём сосредоточиться, когда рутину выполняют агенты."),
    ("Руководителям направлений",
     "На практических примерах разобрать автоматизацию через ИИ-агентов и ИИ-ERP, "
     "а также понять, как изменится работа сотрудников."),
    ("Инвесторам и основателям стартапов",
     "Увидеть, как AI влияет на поиск и проверку проектов и какие аргументы "
     "будут убедительны для инвестора в 2027 году."),
    ("Тем, кто делает первые шаги",
     "Составить понятный маршрут запуска: выбрать сервисы, определить первую задачу "
     "и заранее закрыть вопросы безопасности.")
]

TARIFFS = [
    ("Онлайн", "Трансляция", "muted", "",
     ["Прямая трансляция всех выступлений"],
     "Посещение площадки и материалы форума в этот формат не входят."),
    ("Стандарт", "Место в зале", "muted", "",
     ["Все доклады с 11:00 до 17:00", "Место на стандартных рядах",
      "Кофе-брейк", "Материалы по программе"], ""),
    ("Бизнес", "20 мест", "", "Все возможности «Стандарта», плюс:",
     ["Размещение в первых рядах"], ""),
    ("Gold", "7 мест", "gold", "Все возможности «Бизнеса», плюс:",
     ["Обед со спикером и обсуждение задач вашей компании",
      "Месяц поддержки при внедрении ИИ в вашем бизнесе"], "")
]

WIRES = [
    "M50.00 12.00 Q57.00 31.00 50 50",
    "M86.14 38.26 Q70.23 50.79 50 50",
    "M72.34 80.74 Q55.50 69.49 50 50",
    "M27.66 80.74 Q33.17 61.26 50 50",
    "M13.86 38.26 Q34.09 37.47 50 50"
]


def image(speaker):
    return IMG + "/" + SPEAKERS[speaker]["image"]


def cta(label, title, secondary=False):
    class_name = "af-btn" if secondary else "af-btn af-btn-main"
    return ('<button class="%s" type="button" data-modal="modal-lead" '
            'data-title="%s">%s</button>'
            % (class_name, attr(title), escape(label)))


def navigation():
    links = [("program", "Программа"), ("speakers", "Спикеры"),
             ("audience", "Для кого"), ("tariffs", "Тарифы"),
             ("contacts", "Контакты")]
    return """
<nav class="af-nav" aria-label="Навигация по форуму">
  <div class="af-wrap af-nav-in">
    <a href="/" class="af-nav-name">Way of a Dragon</a>
    <a href="/" class="af-btn af-btn-sm af-nav-home">← На главную</a>
    <button class="af-nav-btn" type="button" aria-label="Открыть меню" aria-expanded="false" aria-controls="af-menu">
      <span></span><span></span><span></span>
    </button>
    <div class="af-nav-links" id="af-menu">
%s
    </div>
    %s
  </div>
</nav>""" % ("\n".join('      <a href="#%s">%s</a>' % item for item in links),
             cta("Оставить заявку", "Форум по ИИ — заявка из меню").replace(
                 'class="af-btn af-btn-main"', 'class="af-btn af-btn-main af-btn-sm af-nav-cta"'))


def hero():
    lines = ['<circle class="af-ring" vector-effect="non-scaling-stroke" cx="50" cy="50" r="38"/>']
    for index, path in enumerate(WIRES):
        active = " is-active" if index == 0 else ""
        lines.append('<path class="af-wire%s" vector-effect="non-scaling-stroke" d="%s"/>' % (active, path))
        lines.append('<path class="af-pulse%s" vector-effect="non-scaling-stroke" pathLength="100" d="%s"/>' % (active, path))
    nodes = []
    captions = []
    for index, talk in enumerate(TALKS):
        speaker = SPEAKERS[talk["speaker"]]
        active = " is-active" if index == 0 else ""
        nodes.append(
            '<a class="af-node%s" href="#talk-%d" aria-label="%s: %s">'
            '<img src="%s" width="480" height="480" alt="" decoding="async"></a>'
            % (active, index + 1, attr(speaker["name"]), attr(talk["title"]), image(talk["speaker"])))
        captions.append(
            '<a class="%s" href="#talk-%d"><small>%s · %s</small><b>%s</b></a>'
            % (active.strip(), index + 1, talk["time"], escape(speaker["name"]), escape(talk["title"])))
    return """
<header class="af-hero">
  <picture class="af-hero-bg" aria-hidden="true">
    <source media="(min-width: 1000px)" srcset="%(img)s/bg-board-wide.webp">
    <img src="%(img)s/bg-board-tall.webp" alt="" width="900" height="1350" fetchpriority="high">
  </picture>
  <div class="af-hero-top">
    <span class="af-eyebrow">Деловой форум · 5 спикеров · Бишкек</span>
    <h1><span>Форум</span><span>по <em class="af-grad">ИИ</em></span></h1>
    <p class="af-hero-lead">Как внедрить ИИ в компании, что доверить агентам и когда это приносит прибыль.</p>
    <p class="af-hero-sub">Собственники, инвестор и методолог разберут ИИ с пяти сторон: внедрение, капитал, автоматизация, управление и реальные цифры.</p>
  </div>
  <div class="af-net">
    <div class="af-network" id="af-network">
      <svg class="af-net-lines" viewBox="0 0 100 100" aria-hidden="true">%(lines)s</svg>
      <div class="af-net-core"><img src="%(img)s/bg-brain.webp" width="760" height="760" alt="" fetchpriority="high"><b>Ваша компания</b></div>
      %(nodes)s
    </div>
    <div class="af-net-cap" id="af-net-cap">%(captions)s</div>
  </div>
  <div class="af-hero-bottom">
    <div class="af-facts">
      <div class="af-fact"><small>Город</small><b>Бишкек</b></div>
      <div class="af-fact"><small>Дата</small><b>13 февраля 2027</b></div>
      <div class="af-fact"><small>День</small><b>Суббота</b></div>
      <div class="af-fact"><small>Время</small><b>11:00–17:00</b></div>
    </div>
    <div class="af-btns">
      %(cta)s
      <a class="af-btn af-btn-wa" href="%(wa)s" target="_blank" rel="noopener">%(wa_icon)s Написать в WhatsApp</a>
      <a class="af-btn af-btn-tg" href="%(tg)s" target="_blank" rel="noopener">%(tg_icon)s Задать вопрос в Telegram</a>
      <a class="af-btn" href="%(max)s" target="_blank" rel="noopener"><span aria-hidden="true">max</span> Написать в Max</a>
    </div>
  </div>
</header>
<div class="af-nums" aria-label="Опыт спикеров в цифрах">
  <div class="reveal"><b class="af-grad">70 → 28</b><p>столько сотрудников осталось в команде после внедрения ИИ, а прибыль удвоилась. Опыт Славы Понкова</p></div>
  <div class="reveal"><b class="af-grad">500+</b><p>проектов команда Вячеслава Яхонтова реализовала за три года в восьми странах</p></div>
  <div class="reveal"><b class="af-grad">$3 млрд+</b><p>составляет общий объём сделок, закрытых Дарьей Васильевой на рынках капитала</p></div>
</div>""" % {
        "img": IMG, "lines": "".join(lines), "nodes": "".join(nodes), "captions": "".join(captions),
        "cta": cta("Узнать условия участия", "Форум по ИИ — стоимость участия"),
        "wa": WA, "tg": TG, "max": MAX, "wa_icon": ICON_WA, "tg_icon": ICON_TG
    }


def telegram():
    return """
<section class="af-section" id="af-telegram" aria-labelledby="af-tg-title">
  <div class="af-tgc reveal">
    <div>
      <div class="af-tgc-eyebrow">%(icon)s Telegram-канал «Путь дракона»</div>
      <h2 id="af-tg-title">Продолжаем разговор после форума</h2>
      <p>В канале публикуем практику работы с Китаем, заметки о новых технологиях, анонсы встреч и разборы предпринимательских задач. Только материалы команды, без рекламной ленты.</p>
      <a class="af-btn af-btn-tg" href="%(url)s" target="_blank" rel="noopener">%(icon)s Читать канал</a>
    </div>
    <div class="af-tgc-qr">
      <img src="/assets/img/tg-qr.png" width="220" height="220" loading="lazy" decoding="async" alt="QR-код Telegram-канала «Путь дракона»">
      <small>Отсканируйте код камерой телефона, чтобы открыть канал</small>
    </div>
  </div>
</section>""" % {"icon": ICON_TG, "url": TG_CHANNEL}


def questions():
    items = []
    for talk_index, question in QUESTIONS:
        talk = TALKS[talk_index]
        speaker = SPEAKERS[talk["speaker"]]
        items.append(
            '<li class="reveal"><a href="#talk-%d"><img src="%s" width="56" height="56" alt="" '
            'decoding="async" loading="lazy"><b>%s</b><small>%s · %s</small></a></li>'
            % (talk_index + 1, image(talk["speaker"]), escape(question),
               escape(speaker["name"]), talk["time"].split("–")[0]))
    return """
<section class="af-section" id="questions">
  <div class="af-sec-head reveal">
    <h2>Спросите об этом <span class="af-grad">у практиков</span></h2>
    <p>Шесть вопросов, на которые ответят со сцены. Нажмите на вопрос, чтобы открыть доклад.</p>
  </div>
  <ul class="af-asks">%s</ul>
</section>""" % "".join(items)


def program():
    entries = []
    for index, talk in enumerate(TALKS):
        speaker = SPEAKERS[talk["speaker"]]
        entries.append(
            '<article class="af-talk reveal" id="talk-%d"><time>%s</time><div>'
            '<h3>%s</h3><div class="af-talk-who"><img src="%s" width="44" height="44" alt="" '
            'decoding="async" loading="lazy">%s</div><ul>%s</ul></div></article>'
            % (index + 1, talk["time"], escape(talk["title"]), image(talk["speaker"]),
               escape(speaker["name"]), "".join("<li>%s</li>" % escape(point) for point in talk["points"])))
        if index == 0:
            entries.append('<div class="af-pause reveal"><time>12:00–12:30</time><span>Кофе-брейк и знакомства</span></div>')
        if index == 2:
            entries.append('<div class="af-pause reveal"><time>14:00–15:00</time><span>Перерыв на обед</span></div>')
    return """
<section class="af-section" id="program">
  <div class="af-sec-head reveal">
    <h2>Программа <span class="af-grad">форума</span></h2>
    <p>13 февраля 2027, суббота. Время указано по Бишкеку.</p>
  </div>
  <div class="af-timeline">%s</div>
  <div class="af-cta-row reveal"><div class="af-btns">%s</div></div>
</section>""" % ("".join(entries), cta("Получить программу и стоимость", "Форум по ИИ — программа и стоимость"))


def speakers():
    cards = []
    for index, speaker in enumerate(SPEAKERS):
        talk_index = next(i for i, talk in enumerate(TALKS) if talk["speaker"] == index)
        talk = TALKS[talk_index]
        extra_link = ""
        if index == 0:
            extra_link = '<a class="af-to-talk" href="https://olegochina.global/ru/" target="_blank" rel="noopener">Об Олеге Баранове</a>'
        cards.append(
            '<article class="af-person%s reveal"><img src="%s" width="200" height="200" alt="%s" '
            'decoding="async" loading="lazy"><div><h3>%s</h3><div class="af-role">%s</div>%s'
            '<a class="af-to-talk" href="#talk-%d">Выступление в %s</a>%s</div></article>'
            % (" af-person-lead" if index == 0 else "", image(index), attr(speaker["name"]),
               escape(speaker["name"]), escape(speaker["role"]),
               "".join("<p>%s</p>" % escape(text) for text in speaker["bio"]),
               talk_index + 1, talk["time"].split("–")[0], extra_link))
    return """
<section class="af-section" id="speakers">
  <div class="af-sec-head reveal">
    <span class="af-label">Спикеры</span>
    <h2>Люди, которые говорят <span class="af-grad">из собственного опыта</span></h2>
  </div>
  <div class="af-people">%s</div>
</section>""" % "".join(cards)


def audience():
    cards = "".join('<article class="af-card reveal"><h3>%s</h3><p>%s</p></article>'
                    % (escape(title), escape(text)) for title, text in AUDIENCE)
    return """
<section class="af-section" id="audience">
  <figure class="af-sec-img reveal"><img src="%(img)s/mk-03-owners-1600.webp" srcset="%(img)s/mk-03-owners-800.webp 800w, %(img)s/mk-03-owners-1600.webp 1600w" sizes="(max-width: 1240px) 100vw, 1160px" width="1600" height="1067" alt="Предприниматели обсуждают использование искусственного интеллекта" loading="lazy" decoding="async"></figure>
  <div class="af-sec-head reveal"><h2>Для тех, кто хочет <span class="af-grad">применить, а не просто послушать</span></h2></div>
  <div class="af-grid af-grid-two">%(cards)s</div>
  <div class="af-cta-row reveal"><div class="af-btns">%(cta)s</div></div>
</section>""" % {"img": IMG, "cards": cards,
                  "cta": cta("Выбрать участие", "Форум по ИИ — выбор формата участия")}


def tariffs():
    cards = []
    for name, seats, style, intro, items, note in TARIFFS:
        classes = "af-tariff"
        if style == "gold":
            classes += " af-tariff-gold"
        if name == "Бизнес":
            classes += " af-tariff-biz"
        seat_class = "af-seats af-seats-muted" if style == "muted" else "af-seats"
        note_html = '<p class="af-plus">%s</p>' % escape(note) if note else ""
        cards.append(
            '<article class="%s reveal"><h3>%s</h3><span class="%s">%s</span>%s%s<ul>%s</ul>%s%s</article>'
            % (classes, escape(name), seat_class, escape(seats),
               '<p class="af-plus">%s</p>' % escape(intro) if intro else "",
               note_html, "".join("<li>%s</li>" % escape(item) for item in items), "",
               cta("Узнать стоимость", "Форум по ИИ — тариф «%s»" % name, secondary=name in ("Онлайн", "Стандарт"))))
    return """
<section class="af-section" id="tariffs">
  <figure class="af-sec-img reveal"><img src="%(img)s/mk-07-tariffs-1600.webp" srcset="%(img)s/mk-07-tariffs-800.webp 800w, %(img)s/mk-07-tariffs-1600.webp 1600w" sizes="(max-width: 1240px) 100vw, 1160px" width="1600" height="1067" alt="Участники делового мероприятия в конференц-зале" loading="lazy" decoding="async"></figure>
  <div class="af-sec-head reveal">
    <span class="af-label">Форматы участия</span>
    <h2>Присоединяйтесь в зале <span class="af-grad">или онлайн</span></h2>
  </div>
  <div class="af-tariffs">%(cards)s</div>
</section>""" % {"img": IMG, "cards": "".join(cards)}


def contacts():
    return """
<section class="af-section" id="contacts">
  <div class="af-sec-head reveal">
    <span class="af-label">Площадка и связь</span>
    <h2>Как найти нас <span class="af-grad">и задать вопрос</span></h2>
  </div>
  <div class="af-contacts">
    <div class="af-box reveal">
      <figure class="af-sec-img"><img src="%(img)s/mk-08-bishkek-1600.webp" srcset="%(img)s/mk-08-bishkek-800.webp 800w, %(img)s/mk-08-bishkek-1600.webp 1600w" sizes="(max-width: 1240px) 100vw, 580px" width="1600" height="1067" alt="Вечерний Бишкек на фоне гор Ала-Тоо" loading="lazy" decoding="async"></figure>
      <h3>Место встречи</h3>
      <p>Бишкек, ул. Анкара, 223<br>IT-хаб «Технопарк», первый этаж<br>Конференц-зал «Flutter»</p>
      <p><a href="https://www.google.com/maps/search/?api=1&amp;query=%%D0%%91%%D0%%B8%%D1%%88%%D0%%BA%%D0%%B5%%D0%%BA+%%D0%%90%%D0%%BD%%D0%%BA%%D0%%B0%%D1%%80%%D0%%B0+223" target="_blank" rel="noopener">Открыть площадку на карте</a></p>
    </div>
    <div class="af-box reveal">
      <h3>Связаться с организаторами</h3>
      <ul>
        <li>Международный отдел: <a href="tel:+996555741754">+996 555 741 754</a></li>
        <li>Россия и СНГ: <a href="tel:+79092293889">+7 909 229 38 89</a></li>
        <li>WhatsApp: <a href="%(wa)s" target="_blank" rel="noopener">+7 960 643 08 16</a></li>
        <li><a href="mailto:info@wayofadragon.com">info@wayofadragon.com</a></li>
      </ul>
    </div>
  </div>
</section>
<section class="af-section" id="register">
  <div class="af-final reveal">
    <h2>Переведите ИИ из планов <span class="af-grad">в работу</span></h2>
    <p>Выберите место в зале или подключайтесь к трансляции 13 февраля. Расскажем об условиях и ответим на вопросы перед регистрацией.</p>
    <div class="af-btns">%(apply)s %(price)s</div>
  </div>
</section>""" % {"img": IMG, "wa": WA,
                  "apply": cta("Оставить заявку", "Форум по ИИ — регистрация"),
                  "price": cta("Узнать стоимость", "Форум по ИИ — стоимость из финального блока", True)}


def page():
    return (navigation() + '<div class="af-wrap" id="top">' + hero() + telegram()
            + questions() + program() + speakers() + audience() + tariffs()
            + contacts() + '</div>')


def event_time(value, end=False):
    return "2027-02-13T%s:00+06:00" % value.split("–")[1 if end else 0]


LD = json.dumps({
    "@context": "https://schema.org",
    "@type": "Event",
    "name": "Форум по ИИ в Бишкеке",
    "description": DESC,
    "startDate": "2027-02-13T11:00:00+06:00",
    "endDate": "2027-02-13T17:00:00+06:00",
    "eventAttendanceMode": "https://schema.org/MixedEventAttendanceMode",
    "eventStatus": "https://schema.org/EventScheduled",
    "inLanguage": "ru",
    "image": "https://wayofadragon.com" + IMG + "/bg-board-wide.webp",
    "url": "https://wayofadragon.com/" + SLUG,
    "location": [
        {
            "@type": "Place",
            "name": "IT-хаб «Технопарк», конференц-зал «Flutter»",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "ул. Анкара, 223",
                "addressLocality": "Бишкек",
                "addressCountry": "KG"
            }
        },
        {
            "@type": "VirtualLocation",
            "url": "https://wayofadragon.com/" + SLUG
        }
    ],
    "performer": [{"@type": "Person", "name": speaker["name"]} for speaker in SPEAKERS],
    "organizer": {
        "@type": "Organization",
        "name": "Путь дракона",
        "url": "https://wayofadragon.com/"
    },
    "subEvent": [
        {
            "@type": "Event",
            "name": talk["title"],
            "startDate": event_time(talk["time"]),
            "endDate": event_time(talk["time"], True),
            "performer": {"@type": "Person", "name": SPEAKERS[talk["speaker"]]["name"]}
        } for talk in TALKS
    ]
}, ensure_ascii=False, indent=2)
