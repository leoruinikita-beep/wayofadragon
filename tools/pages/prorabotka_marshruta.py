# -*- coding: utf-8 -*-
from shell import actions, hero, intro, telegram, form, ARROW

SLUG = "prorabotka-marshruta"
TITLE = "Проработка маршрута поездки в Китай — Путь Дракона"
DESC = ("Планируете деловую поездку в Китай? Мы поможем вам организовать маршрут, учитывая все нюансы. "
        "Подберём оптимальные транспортные пути, забронируем отели и проведём встречи с партнёрами. "
        "Доверьте нам планирование вашей поездки и сосредоточьтесь на бизнесе!")
KEYWORDS = "поездка в китай, бизнес поездка"
NAME = "Проработка маршрута поездки в Китай"
IMG = "/assets/img/" + SLUG

STEPS = [
    ("Подбор фабрик", "Анализ запросов клиента, согласование списка"),
    ("Проверка репутации", "Отзывы, лицензии, проверка данных"),
    ("Согласование встреч", "Контакты, время, переводчики"),
    ("Разработка маршрута", "Оптимизация логистики, расчет времени"),
    ("Составление графика", "Адреса, контакты, маршруты"),
    ("Поддержка клиента", "Рекомендации, сопровождение в течение всей поездки"),
]

DAY = [
    ("08:30–10:00", "Завтрак и дорога до фабрики №1"),
    ("10:00–12:00", "Визит на фабрику №1"),
    ("12:00–14:00", "Обед, дорога до фабрики №2"),
    ("14:00–15:00", "Визит на фабрику №2"),
    ("15:00–15:30", "Дорога до фабрики №3"),
    ("15:30–16:30", "Визит на фабрику №3"),
    ("16:30–17:30", "Возвращение в отель"),
]

WHY = [
    ("Глубокое знание рынка", "работаем с Китаем с 2008 года"),
    ("Проверка поставщиков до поездки", "исключение рисков работы с недобросовестными поставщиками"),
    ("Экономия времени", "благодаря эффективности планирования, мы знаем как оптимизировать маршрут "
                         "в мегаполисах и сэкономить ваше время и нервы"),
    ("Организация до мельчайших деталей", "составление графика посещения, заказ транспорта, "
                                          "гида- переводчики по вашей теме"),
]

VISITS = [
    ("vizit-1", "Деловая встреча на китайской фабрике"),
    ("vizit-2", "Участники поездки на производстве в Китае"),
    ("vizit-3", "Осмотр оборудования на заводе"),
    ("vizit-4", "Переговоры с представителем фабрики"),
    ("vizit-5", "Знакомство с образцами продукции"),
    ("vizit-6", "Рабочий визит на производство"),
]


def body():
    steps = "\n".join("""      <li>
        <img src="%s/step-%d.png" width="256" height="256" loading="lazy" decoding="async" alt="">
        <h3>%s</h3>
        <p>%s</p>
      </li>""" % (IMG, i, t, d) for i, (t, d) in enumerate(STEPS, 1))

    day = "\n".join('        <tr><th scope="row">%s</th><td>%s</td></tr>' % (t, w) for t, w in DAY)

    why = "\n".join("""      <article class="card">
        <span class="card__num">%02d</span>
        <h3 class="card__title">%s</h3>
        <p class="card__note">%s</p>
      </article>""" % (i, t, d) for i, (t, d) in enumerate(WHY, 1))

    visits = "\n".join("""      <figure class="shot">
        <img src="%s/%s.jpg" loading="lazy" decoding="async" alt="%s">
      </figure>""" % (IMG, f, a) for f, a in VISITS)

    return """
<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Задача</span>
      <h2 class="h-section">Как мы помогаем бизнесу в Китае?</h2>
      <p class="lead">Путешествие по Китаю для поиска поставщиков — это сложная задача: огромные расстояния, языковой барьер и отсутствие проверенной информации о фабриках.</p>
    </div>

    <div class="cards cards--four reveal">
      <article class="card card--photo">
        <img src="%(img)s/tezis-1.jpg" loading="lazy" decoding="async" alt="Подбор фабрик под товар клиента">
        <h3 class="card__title">Подбор фабрик</h3>
      </article>
      <article class="card card--photo">
        <img src="%(img)s/tezis-2.jpg" loading="lazy" decoding="async" alt="Проверка репутации китайской фабрики">
        <h3 class="card__title">Проверка их репутации</h3>
      </article>
      <article class="card card--photo">
        <img src="%(img)s/tezis-3.jpg" loading="lazy" decoding="async" alt="Построение оптимального маршрута между фабриками">
        <h3 class="card__title">Оптимизация логистики</h3>
      </article>
      <article class="card card--photo">
        <img src="%(img)s/tezis-4.jpg" loading="lazy" decoding="async" alt="Сопровождение клиента на протяжении всей поездки">
        <h3 class="card__title">Полное сопровождение поездки</h3>
      </article>
    </div>

%(cta1)s
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Порядок работы</span>
      <h2 class="h-section">Как мы это делаем?</h2>
    </div>
    <ol class="steps steps--icons reveal">
%(steps)s
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Пример графика</span>
      <h2 class="h-section">Как выглядит ваш день?</h2>
      <p class="lead">Пример графика:</p>
    </div>

    <div class="table-wrap reveal">
      <table class="schedule">
        <caption class="sr-only">Пример графика одного дня поездки</caption>
        <tbody>
%(day)s
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="split reveal">
      <div>
        <div class="section__head">
          <span class="eyebrow">Отбор фабрик</span>
          <h2 class="h-section">Мы выбираем только лучших</h2>
        </div>
        <ul class="svc__bullets svc__bullets--one">
          <li>Проверяем регистрацию фабрик</li>
          <li>Изучаем их репутацию через локальные базы данных</li>
          <li>Анализируем отзывы и сертификаты</li>
        </ul>
      </div>
      <div class="photos photos--pair">
        <figure class="shot"><img src="%(img)s/luchshie-1.jpg" loading="lazy" decoding="async" alt="Проверка документов китайской фабрики"></figure>
        <figure class="shot"><img src="%(img)s/luchshie-2.jpg" loading="lazy" decoding="async" alt="Сертификаты и лицензии производителя"></figure>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Преимущества</span>
      <h2 class="h-section">Почему выбирают нас?</h2>
    </div>
    <div class="cards reveal">
%(why)s
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Как это было</span>
      <h2 class="h-section">Фотографии успешных бизнес-визитов</h2>
    </div>
    <div class="photos photos--three reveal">
%(visits)s
    </div>

    <div class="section__head reveal section__head--mt">
      <h2 class="h-section">Пример проработки маршрута двухдневной программы поездки</h2>
    </div>
    <figure class="shot shot--doc reveal">
      <img src="%(img)s/primer-marshruta.jpg" loading="lazy" decoding="async"
           alt="Таблица маршрута: названия фабрик на китайском и английском, города, адреса для такси, телефоны менеджеров, ссылки на сайты и время визитов по дням">
      <figcaption>Таблица со списком фабрик, адресами, контактами и временем визитов по дням</figcaption>
    </figure>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cta reveal">
      <h2 class="h-section">Готовы организовать поездку в Китай?</h2>
      <p>Мы берем на себя всю организацию, чтобы вы сосредоточились на развитии вашего бизнеса</p>
%(cta2)s
    </div>
  </div>
</section>
""" % {"img": IMG, "steps": steps, "day": day, "why": why, "visits": visits,
       "cta1": actions("Проработка маршрута поездки в Китай"),
       "cta2": actions("Получить консультацию по проработке маршрута в Китай")}


def page():
    return (hero(NAME, "Комплексная организация посещения фабрик: от подбора до личной проверки", NAME,
                 photo="route")
            + intro("/assets/img/guides-intro.jpg",
                    "Группа предпринимателей с флагом «Путь дракона» на лестнице у статуи Гуаньинь в Китае")
            + body()
            + telegram(alt_section=False)
            + form(SLUG, NAME + " — форма на странице",
                   "Готовы организовать поездку в Китай?",
                   "Расскажите, какой товар ищете и в какие даты планируете поездку. "
                   "Подберём фабрики и соберём маршрут.", alt_section=True))
