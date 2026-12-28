# -*- coding: utf-8 -*-
from shell import actions, hero, telegram, form

SLUG = "tour-mebel"
TITLE = "Мебельный тур в Китай"
DESC = ("Мебельный тур в Китай на рынки Гуанчжоу, Фошань, Гучжэнь с полным сопровождением "
        "на каждом шаге: от выбора фабрик до белой доставки в вашу страну. Покупайте "
        "у производителей напрямую.")
KEYWORDS = "мебельный тур, тур в Китай"
NAME = "Мебельный тур в Китай"
IMG = "/assets/img/" + SLUG

FOR_WHOM = [
    ("Владельцы домов, апартаментов, ресторанов и отелей", "хотят обставить объект стильно и выгодно"),
    ("Девелоперы и инвесторы", "закупка больших партий мебели и света для проектов"),
    ("Дизайнеры и архитекторы", "кастомизация под проект, фабричные цены, прямой контроль качества."),
    ("Частные клиенты", "всё «под ключ»: подбор, заказ, доставка, растаможка."),
]

WHY_CHINA = [
    "Крупнейший мировой производитель мебели и освещения",
    "Те же фабрики, что производят для мировых брендов (но без наценки за бренд).",
    "Экономия до 60% при том же качестве.",
    "Быстрые сроки производства (10–30 дней) и доставки.",
    "Возможность кастомизации — вы получаете мебель именно в нужном стиле, размере и материале.",
]

BENEFITS = [
    "Огромный выбор — от эконом до люкс",
    "Прямые фабричные цены без посредников",
    "Кастомизация: материалы, цвет, размеры",
    "Контроль качества (по желанию: инспекция, фото/видео отчёт)",
    "Белая растаможка и доставка под ключ",
]

PROGRAM = [
    ("День 1", "Встреча в аэропорту, трансфер в отель, заселение, отдых."),
    ("День 2–4", "Работа с переводчиком: посещение рынков и фабрик, переговоры, фиксация артикулов, фото/видео."),
    ("День 5", "Финализация заказов, трансфер в аэропорт (или продление тура по желанию)."),
]

HOW = [
    "Вы оставляете заявку",
    "Мы уточняем потребности и подбираем маршрут",
    "Подписываем договор и бронируем тур",
    "Поездка в Китай и закупка мебели",
    "Приёмка и консолидация товара на складе",
    "Доставка и растаможка в вашу страну",
]

WHY_US = [
    "15+ лет опыта работы с Китаем",
    "Собственная команда в Гуанчжоу и Фошане",
    "Работаем официально по договору",
    "Проверенные фабрики и рынки",
    "Сопровождение клиента до и после тура",
]


def body():
    whom = "\n".join("""      <article class="card">
        <span class="card__num">%02d</span>
        <h3 class="card__title">%s</h3>
        <p class="card__note">%s</p>
      </article>""" % (i, t, d) for i, (t, d) in enumerate(FOR_WHOM, 1))
    why_china = "\n".join("        <li>%s</li>" % t for t in WHY_CHINA)
    benefits = "\n".join(
        '        <li><span class="mark mark--yes" aria-hidden="true">✅</span>%s</li>' % t
        for t in BENEFITS)
    program = "\n".join("""      <article class="card">
        <h3 class="card__title">%s</h3>
        <p class="card__note">%s</p>
      </article>""" % (t, d) for t, d in PROGRAM)
    how = "\n".join("""      <li>
        <h3>%s</h3>
      </li>""" % t for t in HOW)
    why_us = "\n".join(
        '        <li><span class="mark mark--yes" aria-hidden="true">✅</span>%s</li>' % t
        for t in WHY_US)
    gallery = "\n".join("""      <figure class="shot"><img src="%s/mebel-%d.jpg" loading="lazy" decoding="async" alt="Мебель и предметы интерьера на фабриках и рынках Китая"></figure>""" % (IMG, i)
                        for i in range(1, 7))

    return """
<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Кому подойдёт</span>
      <h2 class="h-section">Для кого данный тур</h2>
    </div>
    <div class="cards cards--four reveal">
%(whom)s
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Рынок</span>
      <h2 class="h-section">Почему Китай и почему сейчас</h2>
    </div>
    <ul class="svc__steps svc__steps--one reveal">
%(why_china)s
    </ul>

%(cta1)s
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Что вы получаете</span>
      <h2 class="h-section">Преимущества мебельного тура</h2>
    </div>
    <ul class="checks reveal">
%(benefits)s
    </ul>

    <div class="photos photos--three reveal">
%(gallery)s
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Расписание</span>
      <h2 class="h-section">Программа тура (5 дней)</h2>
    </div>
    <div class="cards reveal">
%(program)s
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Порядок работы</span>
      <h2 class="h-section">Как мы работаем</h2>
    </div>
    <ol class="steps steps--plain reveal">
%(how)s
    </ol>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Преимущества</span>
      <h2 class="h-section">Почему выбирают «Путь Дракона»</h2>
    </div>
    <ul class="checks reveal">
%(why_us)s
    </ul>

%(cta2)s
  </div>
</section>
""" % {"whom": whom, "why_china": why_china, "benefits": benefits, "program": program,
       "how": how, "why_us": why_us, "gallery": gallery, "img": IMG,
       "cta1": actions("Узнать стоимость мебельного тура"),
       "cta2": actions("Заявка на мебельный тур в Китай")}


def page():
    return (hero("Мебель, свет и сантехника напрямую с фабрик без переплаты",
                 "Гуанчжоу — Фошань — Гучжэнь. Выбирайте мебель и интерьер напрямую "
                 "у производителей, без посредников и переплат. Мы сопровождаем вас на каждом "
                 "шаге: от выбора фабрик до белой доставки в вашу страну",
                 "Мебельный тур в Китай", photo="direct-furniture")
            + body()
            + telegram(alt_section=False)
            + form(SLUG, NAME + " — форма на странице",
                   "Узнать стоимость мебельного тура",
                   "Напишите, что планируете закупать и на какие даты — "
                   "подберём рынки и фабрики, рассчитаем стоимость.", alt_section=True))
