# -*- coding: utf-8 -*-
from shell import actions, hero, telegram, form

SLUG = "apec"
TITLE = "Оформление карты APEC (АТЭС)"
DESC = ("Оформление и выдача карты APEC (АТЭС) сроком на 5 лет для деловых путешествий по 18 странам "
        "мира без визы с пребыванием от 2 до 3 месяцев в любой стране участнице")
KEYWORDS = "карта APEC"
NAME = "Оформление карт АТЭС"
IMG = "/assets/img/" + SLUG

COUNTRIES = [
    ("🇦🇺", "Австралия*"), ("🇧🇳", "Бруней-Даруссалам"), ("🇻🇳", "Вьетнам"),
    ("🇮🇩", "Индонезия"), ("🇨🇳", "Китай"), ("🇰🇷", "Корея"),
    ("🇲🇾", "Малайзия"), ("🇲🇽", "Мексика"), ("🇳🇿", "Новая Зеландия"),
    ("🇵🇬", "Папуа-Новая Гвинея"), ("🇵🇪", "Перу"), ("🇸🇬", "Сингапур"),
    ("🇹🇼", "Тайвань"), ("🇹🇭", "Таиланд"), ("🇵🇭", "Филиппины"),
    ("🇨🇱", "Чили"), ("🇯🇵", "Япония"), ("🇭🇰", "Гонконг"),
]

CONDITIONS = [
    "Наличие гражданства РФ",
    "Вы — владелец или топ-менеджер любой российской компании, сотрудничающей с зарубежными странами",
]

WHY = [
    "Гарантия возврата денег при отказе",
    "Официальное оформление по договору",
    "Оформление карты «под ключ» без сложностей",
]


def body():
    countries = "\n".join(
        '        <li><span class="flag" aria-hidden="true">%s</span>%s</li>' % (f, n)
        for f, n in COUNTRIES)
    conditions = "\n".join("""      <li>
        <h3>%s</h3>
      </li>""" % c for c in CONDITIONS)
    why = "\n".join("""      <article class="card">
        <span class="card__num">%02d</span>
        <h3 class="card__title">%s</h3>
      </article>""" % (i, t) for i, t in enumerate(WHY, 1))

    return """
<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">География</span>
      <h2 class="h-section">Какие страны можно посещать с картой АТЭС?</h2>
      <p class="lead">Карта APEC (АТЭС) — аналог дипломатического паспорта для предпринимателей и топ-менеджеров компаний</p>
      <p class="lead lead--mt">Владельцы карт АТЭС получают право многократного безвизового посещения таких стран-участниц организации, как:</p>
    </div>

    <ul class="countries reveal">
%(countries)s
    </ul>
    <p class="note reveal">* временно приостановлена выдача карт для граждан РФ</p>

    <div class="facts facts--row reveal">
      <div class="fact">
        <b>5 лет</b>
        <span>срок действия карты</span>
      </div>
      <div class="fact">
        <b>от 2 до 3 месяцев</b>
        <span>пребывание в любой стране-участнице</span>
      </div>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Условия</span>
      <h2 class="h-section">Что нужно, чтобы оформить карту?</h2>
      <p class="lead">Два условия, чтобы оформить карту в нашей компании:</p>
    </div>

    <ol class="steps steps--plain reveal">
%(conditions)s
    </ol>

%(cta1)s
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Преимущества</span>
      <h2 class="h-section">Почему карту стоит оформить именно у нас?</h2>
    </div>
    <div class="cards reveal">
%(why)s
    </div>
  </div>
</section>
""" % {"countries": countries, "conditions": conditions, "why": why,
       "cta1": actions("Узнать стоимость карты АТЭС")}


def page():
    return (hero("Оформите карту АТЕС и посещайте Китай и еще 18 стран без визы",
                 "Карта APEC (АТЭС) — аналог дипломатического паспорта для предпринимателей "
                 "и топ-менеджеров компаний.",
                 "Оформление карт АТЭС")
            + body()
            + telegram(alt_section=False)
            + form(SLUG, NAME + " — форма на странице",
                   "Узнать стоимость карты АТЭС",
                   "Оставьте контакты — расскажем об условиях, сроках и стоимости оформления.",
                   alt_section=True))
