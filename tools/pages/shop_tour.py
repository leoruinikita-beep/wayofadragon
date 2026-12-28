# -*- coding: utf-8 -*-
from shell import actions, hero, telegram, form

SLUG = "shop-tour"
TITLE = "Шоп-туры в Гуанчжоу. 5-ти дневная программа «все включено»!"
DESC = ("Тур в Гуанчжоу на 5 дней: шоппинг, оформление визы, трансфер, проживание в отеле, "
        "сопровождение гидов и переводчиков.")
KEYWORDS = "шоп туры китай, шоп-тур гуанчжоу"
NAME = "Шоп-туры в Гуанчжоу"
IMG = "/assets/img/" + SLUG

WHY = [
    "В Гуанчжоу огромное количество аутлетов, где можно купить оригинальные европейские и американские бренды со скидками до 90%",
    "Более 30 специализированных рынков: от одежды до электроники и мебели",
    "Дешевле, чем в Европе и ОАЭ: вы покупаете по цене фабрик",
    "Возможность купить от 1 единицы почти на любом рынке",
    "Миллионы товаров на любой вкус и бюджет",
    "Возможность заказать под себя: брендировать, изменить дизайн, упаковку",
    "Идеально как для личных покупок, так и для малого бизнеса",
    "Лучший выбор для индивидуального шоп-тура: можно найти абсолютно всё — от сумочек и украшений до чехлов и косметики",
]

GOODS = [
    ("👜", "Сумки и кожгалантерея", "брендовые модели, люксовые копии, фабричное производство"),
    ("👗", "Женская и мужская одежда", "от повседневной до дизайнерской, включая plus-size и модные коллекции"),
    ("👟", "Обувь", "спортивная, повседневная, офисная и вечерняя"),
    ("💍", "Бижутерия и украшения", "золочёные изделия, трендовые украшения, fashion-аксессуары"),
    ("💄", "Косметика и уход", "азиатская, европейская, оптовая и розничная"),
    ("📱", "Аксессуары для телефонов", "чехлы, кабели, наушники, зарядки, стекла"),
    ("🎒", "Чемоданы и рюкзаки", "дорожные, повседневные, брендовые"),
    ("🕶", "Очки и часы", "модные модели, люксовые копии, smart-гаджеты"),
    ("🎁", "Сувениры и подарки", "фарфор, чай, текстиль, изделия ручной работы"),
    ("🧴", "Товары для дома и интерьера", "текстиль, декор, освещение"),
    ("🛋", "Мебель", "корпусная, мягкая, дизайнерская, оптом и в розницу"),
    ("🔌", "Электроника и гаджеты", "мелкая техника, колонки, умные устройства, аксессуары"),
]

MARKETS = [
    "Sharik Market — самый популярный у туристов: одежда, сумки, косметика",
    "Baiyun Leather Center — люксовые копии сумок, чемоданов, кошельков",
    "Shahe Market — дешёвая повседневная одежда",
    "Baima Market — модная одежда, бутики, премиум-сегмент",
    "Zhanxi Market — мужская классическая и деловая одежда",
    "Xindadi Leather City — кожа, сумки, ремни, обувь",
    "Jinma Shoes Market — огромный выбор обуви",
    "Guangzhou Watch Market — часы, копии, smart-гаджеты",
    "Sanyuanli Leather Market — кожа, галантерея, дорожные сумки",
    "Wanling Plaza — электроника, игрушки, товары для дома",
    "Yide Lu Wholesale Market — чай, упаковка, декор",
    "Beauty Exchange Center — косметика, парфюмерия",
    "Texhong Home Textiles Market — текстиль, шторы, ткани",
    "Luggage Market — чемоданы, рюкзаки, сумки",
    "Electronics Market — гаджеты, техника, мелкая электроника",
    "Lighting Market — светильники, LED-декор",
    "Daxin Accessories Market — чехлы, зарядки, кабели",
    "Zhanxi Accessories Market — фурнитура, бижутерия",
    "Shunde Furniture Market — мебель от опта до дизайнерских решений",
    "Liwan Art & Decoration Market — декор, сувениры, картины",
]

OUTLETS = [
    "Florentia Village Guangzhou — крупнейший европейский аутлет с брендами до -80%",
    "OneLink Walk Luxury Outlets — Gucci, Prada, Louis Vuitton по сниженным ценам",
    "Sky One Plaza — масс-маркет бренды и сезонные скидки",
    "Metropolitan Plaza — одежда среднего сегмента, обувь и аксессуары",
    "Victory Plaza — молодёжная одежда, спорт и lifestyle категории",
]

PROGRAM = [
    ("День 1", ["Прилет в Гуанчжоу", "Встреча в аэропорту, трансфер",
                "Заселение в отель Merlinhod 3*", "Свободное время / прогулка"]),
    ("День 2-4", ["Завтрак", "10:00–18:00 — шопинг в сопровождении гида-переводчика",
                  "Консультации, помощь в подборе и упаковке",
                  "Вечером — свободное время (по желанию: массаж, ужин, прогулка)"]),
    ("День 5", ["Трансфер в аэропорт", "Вылет"]),
]

INCLUDED = [
    "Виза в Китай",
    "Встреча и трансфер: аэропорт → отель → аэропорт",
    "Проживание 4 ночи в отеле Merlinhod 3* с завтраками",
    "Гид-переводчик на 3 дня",
    "Помощь в установке всех нужных приложений (WeChat, Alipay и др.)",
]

NOT_INCLUDED = ["Трансферы по рынкам (оплачиваются отдельно либо можно включить в тариф)"]

TRUST = [
    "Более 15 лет опыта работы с Китаем",
    "Собственный офис и команда в Китае",
    "Только штатные гиды и сотрудники без кэшбэков",
    "Полностью официальная оплата и договор",
    "Работаем со всеми странами мира",
    "Прозрачные условия и честная экспертиза",
    "Все схемы взаимодействия — «в белую»",
    "Проверенные поставщики и реальные кейсы",
    "Поддержка на каждом этапе: от визы до контракта",
    "Гибкий подход под задачи клиента",
]


def body():
    why = "\n".join("        <li>%s</li>" % t for t in WHY)
    goods = "\n".join("""      <article class="card">
        <span class="card__icon" aria-hidden="true">%s</span>
        <h3 class="card__title">%s</h3>
        <p class="card__note">%s</p>
      </article>""" % (e, t, d) for e, t, d in GOODS)
    markets = "\n".join("""      <li>
        <h3>%s</h3>
      </li>""" % t for t in MARKETS)
    outlets = "\n".join(
        '        <li><span class="mark mark--yes" aria-hidden="true">✅</span>%s</li>' % t
        for t in OUTLETS)
    program = "\n".join("""      <article class="card">
        <h3 class="card__title">%s</h3>
        <ul class="dots">
%s
        </ul>
      </article>""" % (d, "\n".join("          <li>%s</li>" % i for i in items))
        for d, items in PROGRAM)
    included = "\n".join(
        '        <li><span class="mark mark--yes" aria-hidden="true">✅</span>%s</li>' % t
        for t in INCLUDED)
    not_included = "\n".join(
        '        <li><span class="mark mark--no" aria-hidden="true">🚕</span>%s</li>' % t
        for t in NOT_INCLUDED)
    trust = "\n".join(
        '        <li><span class="mark mark--yes" aria-hidden="true">✅</span>%s</li>' % t
        for t in TRUST)

    return """
<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Город</span>
      <h2 class="h-section">Почему Гуанчжоу — столица шопинга в Азии</h2>
    </div>
    <ul class="svc__steps svc__steps--one reveal">
%(why)s
    </ul>

    <div class="photos photos--pair reveal">
      <figure class="shot"><img src="%(img)s/guangzhou-1.jpg" loading="lazy" decoding="async" alt="Торговые ряды на рынке Гуанчжоу"></figure>
      <figure class="shot"><img src="%(img)s/guangzhou-2.jpg" loading="lazy" decoding="async" alt="Покупки на оптовом рынке в Гуанчжоу"></figure>
    </div>

%(cta1)s
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Ассортимент</span>
      <h2 class="h-section">Что можно купить в Гуанчжоу</h2>
    </div>
    <div class="cards reveal">
%(goods)s
    </div>

%(cta2)s
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Куда едем</span>
      <h2 class="h-section">ТОП-20 рынков Гуанчжоу</h2>
    </div>
    <ol class="steps steps--plain steps--compact reveal">
%(markets)s
    </ol>

    <div class="section__head reveal section__head--mt">
      <h2 class="h-section">ТОП-5 аутлетов Гуанчжоу</h2>
    </div>
    <ul class="checks reveal">
%(outlets)s
    </ul>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Расписание</span>
      <h2 class="h-section">Программа шоп-тура в Гуанчжоу</h2>
    </div>
    <div class="cards reveal">
%(program)s
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split reveal">
      <div>
        <div class="section__head">
          <span class="eyebrow">Условия</span>
          <h2 class="h-section">Что включено</h2>
        </div>
        <ul class="checks checks--one">
%(included)s
        </ul>
      </div>
      <div>
        <div class="section__head">
          <span class="eyebrow">Отдельно</span>
          <h2 class="h-section">Что не включено</h2>
        </div>
        <ul class="checks checks--one">
%(not_included)s
        </ul>
      </div>
    </div>

%(cta3)s
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Принципы работы</span>
      <h2 class="h-section">Почему нам доверяют</h2>
    </div>
    <ul class="checks reveal">
%(trust)s
    </ul>
  </div>
</section>
""" % {"why": why, "goods": goods, "markets": markets, "outlets": outlets, "program": program,
       "included": included, "not_included": not_included, "trust": trust, "img": IMG,
       "cta1": actions("Заявка на шоп-тур в Гуанчжоу"),
       "cta2": actions("Уточнить о своем товаре шоп-тура"),
       "cta3": actions("Узнать стоимость шоп-тура")}


def page():
    return (hero("Шоп-туры в Гуанчжоу",
                 "Индивидуально и в удобное для вас время. Незабываемые выходные в Гуанчжоу — "
                 "всё включено! 5 дней в Гуанчжоу, которые окупят весь год",
                 "Шоп-туры в Гуанчжоу", photo="shopping")
            + body()
            + telegram(alt_section=False)
            + form(SLUG, NAME + " — форма на странице",
                   "Узнать стоимость шоп-тура",
                   "Напишите, что хотите купить и на какие даты планируете поездку — "
                   "соберём программу и назовём стоимость.", alt_section=True))
