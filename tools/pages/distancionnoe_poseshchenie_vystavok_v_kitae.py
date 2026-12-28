# -*- coding: utf-8 -*-
from shell import actions, hero, telegram, form

SLUG = "distancionnoe-poseshchenie-vystavok-v-kitae"
TITLE = "Дистанционное посещение выставок в Китае"
DESC = ("Online посещение выставок в Китае. Вы получаете отчёт, контакты поставщиков "
        "и информацию о новинках без поездки в Китай")
KEYWORDS = "выставки китай, онлайн, кантонская"
NAME = "Дистанционное посещение выставок в Китае"
IMG = "/assets/img/" + SLUG

WHY = [
    "Китай — крупнейший производственный рынок мира. Выставки — главный канал доступа к проверенным фабрикам и новинкам.",
    "Здесь вы находите надёжных поставщиков напрямую, без посредников",
    "Только на выставках можно увидеть новые товары до выхода в продажу",
    "Это место, где формируются тренды, заключаются контракты и обсуждаются условия поставок",
    "Но не всегда есть возможность приехать лично…",
]

BENEFITS = [
    "Посещение любой выставки в Китае, включая Кантонскую",
    "Экономия от 1500 $ — не нужны билеты, визы, отели",
    "Сохраните 5–7 дней личного времени",
    "Фото- и видеоотчёт с места",
    "Визитки, каталоги, актуальные цены и тренды",
    "Официальный договор и оплата на расчётный счёт",
    "Работаем по всей территории Китая",
    "Более 15 лет опыта работы с Китаем",
]

HOW = [
    ("Заявка", "вы оставляете запрос и описываете задачу"),
    ("Подбор выставки", "мы находим подходящее мероприятие"),
    ("Договор", "подписываем официальные документы"),
    ("Выставка", "наш специалист посещает нужные стенды"),
    ("Сбор информации", "фото, видео, контакты, каталоги, новинки"),
    ("Отчёт", "вы получаете полный отчёт в течение 1–2 рабочих дней"),
]

CHOOSE = [
    "Более 15 лет опыта в бизнесе с Китаем",
    "Посещаем все выставки по всей территории Китая",
    "Участвуем в Кантонской ярмарке каждый сезон",
    "Своя команда в Гуанчжоу, Шэньчжэне, Шанхае, Иу, Пекине",
    "Говорим на русском, китайском и английском",
    "Не просто собираем каталоги — вникаем в ваши цели",
]


def body():
    why = "\n".join("        <li>%s</li>" % t for t in WHY)
    benefits = "\n".join("""      <article class="card">
        <span class="card__num">%02d</span>
        <h3 class="card__title">%s</h3>
      </article>""" % (i, t) for i, t in enumerate(BENEFITS, 1))
    how = "\n".join("""      <li>
        <h3>%s</h3>
        <p>%s</p>
      </li>""" % (t, d) for t, d in HOW)
    choose = "\n".join(
        '        <li><span class="mark mark--yes" aria-hidden="true">✅</span>%s</li>' % t for t in CHOOSE)

    return """
<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Зачем это нужно</span>
      <h2 class="h-section">Выставки в Китае — источник реального роста для вашего бизнеса</h2>
    </div>

    <div class="split reveal">
      <ul class="svc__steps svc__steps--one">
%(why)s
      </ul>
      <figure class="shot">
        <img src="%(img)s/vystavka.jpg" loading="lazy" decoding="async"
             alt="Павильон выставки в Китае со стендами производителей">
      </figure>
    </div>

    <p class="pull reveal">Мы решаем эту задачу за вас — профессионально, официально, по договору.</p>

%(cta1)s
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Что вы получаете</span>
      <h2 class="h-section">Все преимущества участия — без перелётов и виз</h2>
    </div>
    <div class="cards reveal">
%(benefits)s
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Порядок работы</span>
      <h2 class="h-section">Как проходит дистанционное посещение выставки</h2>
    </div>
    <ol class="steps reveal">
%(how)s
    </ol>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Преимущества</span>
      <h2 class="h-section">Нас выбирают те, кто нацелен на результат</h2>
    </div>
    <ul class="checks reveal">
%(choose)s
    </ul>

%(cta2)s
  </div>
</section>
""" % {"why": why, "benefits": benefits, "how": how, "choose": choose, "img": IMG,
       "cta1": actions("Дистанционное посещение выставок в Китае"),
       "cta2": actions("Заявка на дистанционное посещение выставки")}


def page():
    return (hero("Дистанционное посещение выставок в Китае",
                 "Мы посещаем выставки за вас — от Кантонской ярмарки до узкопрофильных экспо. "
                 "Вы получаете отчёт, контакты поставщиков и информацию о новинках без поездки в Китай.",
                 "Дистанционное посещение выставок", photo="expo")
            + body()
            + telegram(alt_section=False)
            + form(SLUG, NAME + " — форма на странице",
                   "Заявка на дистанционное посещение выставки",
                   "Напишите, какая выставка и какие товары вас интересуют — "
                   "подберём мероприятие и рассчитаем стоимость.", alt_section=True))
