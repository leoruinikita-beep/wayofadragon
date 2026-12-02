# -*- coding: utf-8 -*-
from shell import actions, hero, telegram, form

SLUG = "visa"
TITLE = "Оформление визы в Китай"
DESC = ("Выдача бизнес, рабочих, туристических и других типов виз в Китай удаленно. "
        "Быстро и точно в срок. Стоимость и документы на сайте")
KEYWORDS = "виза китай"
NAME = "Изготовление виз"
IMG = "/assets/img/" + SLUG

STEPS = [
    "Определиться с датами посещения страны",
    "Отправить заявку менеджеру",
    "Получить инструкцию и стоимость",
    "Заполнить анкету и отправить паспорт на оформление визы",
    "Получить визу и готовиться к поездке",
]

COUNTRIES = [
    ("🇨🇳", "Китай"),
    ("🇪🇺", "Страны Шенгена (Италия, Франция, Венгрия, Испания и другие)"),
    ("🇬🇧", "Великобритания и Ирландия"),
    ("🇺🇸", "США"),
    ("🇯🇵", "Япония"),
    ("🇸🇬", "Сингапур"),
    ("🇰🇷", "Южная Корея"),
    ("🇦🇺", "Австралия"),
    ("🇳🇿", "Новая Зеландия"),
    ("🇮🇳", "Индия"),
]

APEC = ["Австралия*", "Бруней-Даруссалам", "Вьетнам", "Индонезия", "Китай", "Корея", "Малайзия",
        "Мексика", "Новая Зеландия", "Папуа-Новая Гвинея", "Перу", "Сингапур", "Тайвань",
        "Таиланд", "Филиппины", "Чили", "Япония", "Гонконг"]


def body():
    steps = "\n".join("""      <li>
        <h3>%s</h3>
      </li>""" % s for s in STEPS)

    countries = "\n".join(
        '        <li><span class="flag" aria-hidden="true">%s</span>%s</li>' % (f, n)
        for f, n in COUNTRIES)

    apec = "\n".join('          <li>%s</li>' % c for c in APEC)

    return """
<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Порядок работы</span>
      <h2 class="h-section">Как за 5 шагов удаленно получить визу?</h2>
    </div>

    <ol class="steps steps--plain reveal">
%(steps)s
    </ol>

%(cta1)s
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">География</span>
      <h2 class="h-section">Визы, которые мы делаем удаленно:</h2>
    </div>

    <ul class="countries reveal">
%(countries)s
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Дополнительно</span>
      <h2 class="h-section">Кроме того, мы готовы предложить карту АТЕС</h2>
      <p class="lead">Карта APEC (АТЭС) - аналог дипломатического паспорта для предпринимателей и топ-менеджеров компаний.</p>
    </div>

    <div class="split reveal">
      <div>
        <h3 class="h-card">Какие возможности дает карта владельцам?</h3>
        <p class="lead lead--mt">Многократное посещение 18 стран, среди которых:</p>
        <ol class="apec-list">
%(apec)s
        </ol>
        <p class="note">* временно приостановлена выдача карт для граждан РФ</p>
      </div>
      <div class="facts">
        <div class="fact">
          <b>5 лет</b>
          <span>Срок действия карты</span>
        </div>
        <div class="fact">
          <b>2–3 месяца</b>
          <span>В каждой стране-участнице организации можно находиться от 2 до 3 месяцев.</span>
        </div>
        <a class="btn btn--gold" href="/apec">Узнать подробнее</a>
      </div>
    </div>

%(cta2)s
  </div>
</section>
""" % {"steps": steps, "countries": countries, "apec": apec,
       "cta1": actions("Заявка на визу"),
       "cta2": actions("Оформление карты АТЭС")}


def page():
    return (hero("Срочное и обычное изготовление всех типов виз удаленно",
                 "Быстро, недорого, удаленно оформляем любой тип виз «под ключ» в страны: "
                 "Китай, США, Великобританию, страны Евросоюза, Японию, Индию, Сингапур",
                 "Изготовление виз",
                 photo="visa")
            + body()
            + telegram(alt_section=False)
            + form(SLUG, NAME + " — форма на странице",
                   "Оставьте заявку на визу",
                   "Напишите, в какую страну и на какие даты нужна виза. "
                   "Пришлём список документов и стоимость.", alt_section=True))
