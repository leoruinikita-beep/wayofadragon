# -*- coding: utf-8 -*-
from shell import actions, hero, telegram, form

SLUG = "inspekciya-tovara-v-kitae"
TITLE = "Инспекция и проверка товара в Китае: контроль качества перед поставкой"
DESC = ("Проверка товаров в Китае под ключ. Мы предлагаем услуги инспекции на всех этапах производства, "
        "чтобы гарантировать качество и соответствие вашим требованиям.")
KEYWORDS = "проверка товара в китае, инспекция товара, контроль товара"
NAME = "Инспекция (приёмка) товара"
IMG = "/assets/img/" + SLUG

WHY_NEEDED = [
    "Гарантия соответствия товара вашим требованиям",
    "Проверка работоспособности товара или оборудования",
    "Проверка комплектности и количества товара",
    "Контроль качества и соответствия упаковки",
    "Защита от дефектов и брака",
    "Снижение рисков отказа товара у конечного покупателя",
]

RISKS = [
    "Поставщик может отправить товар, не соответствующий образцам.",
    "Повреждения или дефекты товара",
    "Неполная комплектация заказанной партии",
    "Нарушения упаковки и маркировки",
    "Упущенные сроки поставки из-за необходимости доработок",
    "Риски отказа партии на таможне из-за несоответствия стандартам.",
]

KINDS = [
    ("Инспекция во время производства",
     "Проверка качества продукции на разных этапах производства.",
     ["Контроль качества материалов и сырья",
      "Мониторинг соблюдения технологического процесса",
      "Проверка промежуточных партий продукции"],
     "300 долларов один день + стоимость командировочных расходов специалиста"),
    ("Предотгрузочная инспекция",
     "Проверка партии товара перед отгрузкой на заводе.",
     ["Проверка количества, качества и упаковки",
      "Осмотр на соответствие утвержденным образцам и техническому заданию",
      "Контроль маркировки и документов",
      "Контроль работоспособности оборудования или товара"],
     None),
    ("Инспекция при загрузке контейнера",
     "Контроль процесса загрузки товара в контейнер.",
     ["Проверка целостности упаковки и соответствия документов",
      "Контроль загрузки и правильности размещения товара",
      "Устранение рисков повреждения товара при транспортировке"],
     "300 долларов один день, как правило совмещается с предотгрузочной инспекцией"),
]

WHY_US = [
    "Опытные специалисты: Более 17 лет работы в Китае",
    "Точное соблюдение стандартов: Проверка продукции по международным стандартам",
    "Отчет с доказательствами: Предоставляем полный отчет с фото- и видеоматериалами",
    "Возможность онлайн трансляции инспекции",
    "Быстрая обратная связь: Результаты инспекции уже через 24 часа",
]

STATS = [
    ("112", "Проведено инспекций на производстве"),
    ("21", "Выявлено дефектных партий"),
    ("136", "Проведено предотгрузочных инспекций"),
    ("32", "Выявлено несоответствий заказам"),
    ("67", "Инспекций при загрузке контейнера"),
]

ADVANTAGES = [
    "Уменьшение риска брака — до 98% случаев после наших проверок поставка проходит успешно.",
    "Экономия времени и ресурсов — минимизация задержек.",
    "Гарантия качества, подтвержденная нашими клиентами",
    "Наша ответственность за пропущенный брак (за исключением скрытых дефектов)",
]


def body():
    needed = "\n".join("""      <article class="card">
        <span class="card__num">%02d</span>
        <h3 class="card__title">%s</h3>
      </article>""" % (i, t) for i, t in enumerate(WHY_NEEDED, 1))

    risks = "\n".join(
        '        <li><span class="mark mark--no" aria-hidden="true">❌</span>%s</li>' % t for t in RISKS)

    kinds = []
    for n, (t, d, items, price) in enumerate(KINDS, 1):
        price_html = ('        <p class="price">Стоимость: <b>%s</b></p>\n' % price) if price else ""
        kinds.append("""      <article class="price-card">
        <img class="price-card__img" src="%s/kind-%d.jpg" loading="lazy" decoding="async" alt="">
        <h3 class="card__title">%s</h3>
        <p class="card__note">%s</p>
        <p class="price-card__sub">Что включает:</p>
        <ul class="dots">
%s
        </ul>
%s      </article>""" % (IMG, n, t, d, "\n".join("          <li>%s</li>" % i for i in items), price_html))

    why = "\n".join(
        '        <li><span class="mark mark--yes" aria-hidden="true">✅</span>%s</li>' % t for t in WHY_US)

    stats = "\n".join("""      <div class="stat">
        <b>%s</b>
        <span>%s</span>
      </div>""" % (n, c) for n, c in STATS)

    adv = "\n".join(
        '        <li><span class="mark mark--yes" aria-hidden="true">✅</span>%s</li>' % t for t in ADVANTAGES)

    return """
<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Инспекция (приёмка) товара в Китае</span>
      <h2 class="h-section">Для чего нужна инспекция товара?</h2>
    </div>

    <div class="cards reveal">
%(needed)s
    </div>

    <p class="pull reveal">Основная цель инспекции — защитить ваш бизнес, гарантировать высокое качество товара и исключить потери, связанные с браком или несоответствием товара.</p>

%(cta1)s
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Без проверки</span>
      <h2 class="h-section">Какие риски заказа товара без инспекции?</h2>
    </div>
    <ul class="checks reveal">
%(risks)s
    </ul>

%(cta2)s
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Форматы</span>
      <h2 class="h-section">Виды инспекций товара</h2>
    </div>
    <div class="cards reveal">
%(kinds)s
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Преимущества</span>
      <h2 class="h-section">Почему выбирают нас для инспекции?</h2>
    </div>
    <ul class="checks reveal">
%(why)s
    </ul>

    <div class="section__head reveal section__head--mt">
      <h2 class="h-section">Статистика проведения инспекций за 2026 год:</h2>
    </div>
    <div class="stats reveal">
%(stats)s
    </div>

    <div class="photos photos--three reveal">
      <figure class="shot"><img src="%(img)s/work-1.jpg" loading="lazy" decoding="async" alt="Инспектор проверяет партию товара на складе"></figure>
      <figure class="shot"><img src="%(img)s/work-2.jpg" loading="lazy" decoding="async" alt="Контроль упаковки перед отгрузкой"></figure>
      <figure class="shot"><img src="%(img)s/work-3.jpg" loading="lazy" decoding="async" alt="Проверка маркировки и документов на производстве"></figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Что вы получаете</span>
      <h2 class="h-section">Преимущества сотрудничества с нами:</h2>
    </div>
    <ul class="checks reveal">
%(adv)s
    </ul>

    <div class="cta reveal">
      <p>Посмотреть все услуги компании</p>
      <div class="svc__actions">
        <a class="btn btn--gold" href="/#uslugi">Посмотреть все услуги компании</a>
      </div>
    </div>
  </div>
</section>
""" % {"needed": needed, "risks": risks, "kinds": "\n".join(kinds), "why": why,
       "stats": stats, "adv": adv, "img": IMG,
       "cta1": actions("Инспекция (приёмка) товара в Китае"),
       "cta2": actions("Заявка на инспекцию товара в Китае")}


def page():
    return (hero("Инспекция (приёмка) товара в китае",
                 "Ваш контроль качества на расстоянии",
                 "Инспекция товара", photo="inspection")
            + body()
            + telegram(alt_section=False)
            + form(SLUG, NAME + " — форма на странице",
                   "Заявка на инспекцию товара в Китае",
                   "Напишите, какой товар и на какой фабрике нужно проверить — "
                   "подберём формат инспекции и сроки.", alt_section=True))
