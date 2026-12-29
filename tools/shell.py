# -*- coding: utf-8 -*-
"""Общая оболочка страниц услуг: шапка, подвал, модалки, плавающие кнопки.

Зачем. Шапка и подвал одинаковы на всех страницах. Пока их было две, правка
руками была дешевле сборщика. Со страницами услуг их больше двадцати, и
«поправил в одном месте, забыл в девяти» становится вопросом времени.
Этот модуль — единственное место, где они описаны.

Результат сборки — обычные статические .html, их и выкладываем.
Сборщик нужен только разработчику, в заливку не попадает.
"""

WA  = "https://wa.me/79606430816"
TG  = "https://t.me/consultant_pd_bot?start=main"
MAX = "https://max.ru/u/f9LHodD0cOIBwNx83hbpvZpSLdPtDsxFAkGDUrPYBkX1c6kwoDPMb2eTlP0"
TG_CHANNEL = "https://t.me/+F19dYGrpG6RkMjBi"

ARROW = ('<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true">'
         '<path d="M2 8h11M9 4l4 4-4 4" fill="none" stroke="currentColor" '
         'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def attr(value):
    """Экранирование для значения HTML-атрибута. Нужно с тех пор, как появился
    адрес с амперсандом (/china-interior-&-furniture-tour): сырой & в href или
    content — ошибка разметки, браузеры и валидаторы читают его как начало
    сущности. Уже готовые сущности (&amp;, &#169;) не трогаем."""
    import re as _re
    return _re.sub(r'&(?!#?\w+;)', '&amp;', value).replace('"', '&quot;')


ICON_WA = ('<svg class="btn__ico" width="19" height="19" viewBox="0 0 24 24" aria-hidden="true">'
           '<path d="M20 11.8a8 8 0 0 1-11.9 7L4 20l1.3-3.9A8 8 0 1 1 20 11.8z" fill="none" '
           'stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>'
           '<path d="M9 8.6c.3-.1.6 0 .8.3l.7 1.2c.1.3.1.6-.1.8l-.4.5c.4.8 1 1.4 1.8 1.8l.5-.4c.2-.2.5-.2.8-.1'
           'l1.2.7c.3.2.4.5.3.8-.2.7-.9 1.2-1.7 1.1-2.4-.3-4.3-2.2-4.6-4.6-.1-.8.4-1.5 1.1-1.7z" '
           'fill="currentColor"/></svg>')

ICON_TG = ('<svg class="btn__ico" width="19" height="19" viewBox="0 0 24 24" aria-hidden="true">'
           '<path d="M21 4L3 11l5 2 2 6 3-4 5 4 3-15z" fill="none" stroke="currentColor" '
           'stroke-width="1.7" stroke-linejoin="round"/></svg>')

ICON_MAX = '<span class="btn__max" aria-hidden="true">max</span>'


def messengers(size=""):
    """Три кнопки связи. Правило: где есть одна — там все три.

    В каждой кнопке значок и подпись. На узком экране подпись прячется
    стилями, остаётся только значок — чтобы весь набор с кнопкой заявки
    умещался в одну строку. Поэтому у ссылок есть aria-label: без видимой
    подписи экранному диктору больше нечего прочитать."""
    cls = "btn btn--ghost" + (" btn--sm" if size == "sm" else "")
    label = (lambda n: n) if size == "sm" else (lambda n: "Написать в " + n)
    icons = {"WhatsApp": ICON_WA, "Telegram": ICON_TG, "Max": ICON_MAX}
    return "\n".join(
        '        <a class="%s" href="%s" target="_blank" rel="noopener" '
        'aria-label="Написать в %s">%s<span class="btn__label">%s</span></a>'
        % (cls, url, name, icons[name], label(name))
        for name, url in (("WhatsApp", WA), ("Telegram", TG), ("Max", MAX)))


def actions(lead_title):
    """Кнопка заявки плюс три мессенджера — стандартный набор на странице услуги."""
    return ('      <div class="svc__actions svc__actions--block reveal">\n'
            '        <button class="btn btn--primary" type="button" data-modal="modal-lead" '
            'data-title="%s">Оставить заявку</button>\n%s\n      </div>' % (lead_title, messengers()))


def head(title, desc, slug, keywords="", image="", image_alt="", modified="", body_class="", extra_head=""):
    kw = '\n<meta name="keywords" content="%s">' % attr(keywords) if keywords else ""
    og_type = "website"
    og_image = "https://wayofadragon.com/icon-512.png"
    article_meta = ""
    twitter_image = ""
    if image:
        og_type = "article"
        og_image = ("https://wayofadragon.com" + image
                    if image.startswith("/") else image)
        escaped_alt = attr(image_alt)
        article_meta = ("\n<meta property=\"og:image:type\" content=\"image/jpeg\">"
                        "\n<meta property=\"og:image:width\" content=\"1200\">"
                        "\n<meta property=\"og:image:height\" content=\"630\">"
                        "\n<meta property=\"og:image:alt\" content=\"%s\">" % escaped_alt)
        if modified:
            article_meta += '\n<meta property="article:modified_time" content="%s">' % attr(modified)
        twitter_image = ("\n<meta name=\"twitter:image\" content=\"%s\">"
                         "\n<meta name=\"twitter:image:alt\" content=\"%s\">"
                         % (og_image, escaped_alt))
    return """<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">%(kw)s
<link rel="canonical" href="https://wayofadragon.com/%(slug)s">

<meta property="og:type" content="%(og_type)s">
<meta property="og:site_name" content="Путь дракона">
<meta property="og:locale" content="ru_RU">
<meta property="og:url" content="https://wayofadragon.com/%(slug)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="%(og_image)s">%(article_meta)s
<meta name="twitter:card" content="summary_large_image">%(twitter_image)s

<meta name="theme-color" content="#08090d">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/assets/styles.css">%(extra_head)s
</head>
<body%(body_class)s>

<a class="sr-only" href="#main">Перейти к содержанию</a>

<div class="topbar">
  <div class="wrap topbar__in">
    <span>🌍 Международный отдел: <b><a href="tel:+996555741754">+996 555 741 754</a></b></span>
    <span>🇷🇺 Для клиентов из России:
      <b><a href="tel:+79092293891">+7 909 229 38 91</a></b>,
      <b><a href="tel:+79092293889">+7 909 229 38 89</a></b></span>
  </div>
</div>

<header class="header">
  <div class="wrap header__in">
    <a class="logo" href="/" aria-label="Путь дракона — на главную">
      <img class="logo__mark" src="/logo.webp" width="38" height="38" alt="" decoding="async">
      <span class="logo__text">Путь<span>дракона</span></span>
    </a>
    <nav class="nav" aria-label="Основная навигация">
      <a href="/">Главная</a>
      <a href="/#uslugi">Услуги</a>
      <a href="/#otz">Отзывы</a>
      <a href="/#cont">Контакты</a>
    </nav>
    <button class="btn btn--primary btn--sm header__cta" type="button" data-modal="modal-price">
      Скачать прайс-лист
    </button>
    <button class="burger" type="button" aria-label="Меню" aria-expanded="false" aria-controls="drawer">
      <span></span>
    </button>
  </div>
</header>

<div class="drawer" id="drawer">
  <div class="wrap">
    <a class="drawer__link" href="/">Главная</a>
    <a class="drawer__link" href="/#uslugi">Услуги</a>
    <a class="drawer__link" href="/#otz">Отзывы</a>
    <a class="drawer__link" href="/#cont">Контакты</a>
    <div class="drawer__phones">
      <span>🌍 Международный отдел:
        <b><a href="tel:+996555741754">+996 555 741 754</a></b></span>
      <span>🇷🇺 Для клиентов из России:
        <b><a href="tel:+79092293891">+7 909 229 38 91</a></b>
        <b><a href="tel:+79092293889">+7 909 229 38 89</a></b></span>
    </div>
    <button class="btn btn--primary btn--block" type="button" data-modal="modal-price">Скачать прайс-лист</button>
  </div>
</div>

<main id="main">
""" % {"title": attr(title), "desc": attr(desc), "slug": attr(slug), "kw": kw,
          "og_type": og_type, "og_image": attr(og_image),
          "body_class": (' class="' + attr(body_class) + '"') if body_class else "",
          "extra_head": extra_head,
          "article_meta": article_meta, "twitter_image": twitter_image}


def hero(h1, sub, crumb, meta="", photo="", meta_break=0,
         cta_label="", cta_title="", sub_compact=False):
    """meta — строка «где и когда» под заголовком. Нужна там, где у поездки
    есть конкретные город и даты: их ищут первым делом, и в обычном абзаце
    они теряются. meta_break — номер плашки, после которой на десктопе
    начинается новая строка.

    photo — имя оформления с фотографией на фоне, например "beauty". Сам
    снимок подключается в `styles.css` правилом `.hero--shot-<имя>`:
    inline-стили запрещены CSP, поэтому адрес картинки живёт в стилях,
    а сюда передаётся только имя. Пустая строка — обычный первый экран
    с градиентными пятнами и сеткой."""
    sub_items = sub if isinstance(sub, (list, tuple)) else [sub]
    sub_class = "hero__sub hero__sub--compact" if sub_compact else "hero__sub"
    sub_html = ("\n".join('    <p class="%s">%s</p>' % (sub_class, item)
                         for item in sub_items) + '\n') if sub else ""
    meta_parts = []
    for index, item in enumerate(meta, start=1):
        if meta_break and index == meta_break + 1:
            meta_parts.append('<span class="hero__meta-break" aria-hidden="true"></span>')
        meta_parts.append('<span>%s</span>' % item)
    meta_html = ('    <p class="hero__meta">%s</p>\n'
                 % " ".join(meta_parts)) if meta else ""
    # Поверх фотографии сетка превращается в рябь, поэтому вместо неё
    # затемняющая шторка — та же, что на первом экране главной.
    shot_cls = (" hero--shot hero--shot-%s" % photo) if photo else ""
    bg_html = ('<div class="hero__shade"></div>' if photo
               else '<div class="hero__grid"></div>')
    primary_html = ('      <button class="btn btn--primary" type="button" '
                    'data-modal="modal-price">Скачать прайс-лист</button>')
    if cta_label:
        primary_html = ('      <button class="btn btn--primary" type="button" '
                        'data-modal="modal-lead" data-title="%s">%s</button>'
                        % (attr(cta_title or cta_label), cta_label))
    return """
<section class="hero hero--inner%(shot)s">
  <div class="hero__bg" aria-hidden="true">%(bg)s</div>
  <div class="wrap hero__in">
    <nav class="crumbs" aria-label="Навигационная цепочка">
      <a href="/">Главная</a>
      <span aria-hidden="true">/</span>
      <a href="/#uslugi">Услуги</a>
      <span aria-hidden="true">/</span>
      <span aria-current="page">%(crumb)s</span>
    </nav>

    <h1 class="hero__title hero__title--inner">%(h1)s</h1>
%(meta)s%(sub)s
    <div class="hero__actions">
%(primary)s
      <a class="btn btn--ghost" href="%(wa)s" target="_blank" rel="noopener" aria-label="Написать в WhatsApp">%(iwa)s<span class="lbl-long">Написать в WhatsApp</span><span class="lbl-short">WhatsApp</span></a>
      <a class="btn btn--ghost" href="%(tg)s" target="_blank" rel="noopener" aria-label="Написать в Telegram">%(itg)s<span class="lbl-long">Написать в Telegram</span><span class="lbl-short">Telegram</span></a>
      <a class="btn btn--ghost" href="%(mx)s" target="_blank" rel="noopener" aria-label="Написать в Max">%(imx)s<span class="lbl-long">Написать в Max</span><span class="lbl-short">Max</span></a>
    </div>
  </div>
</section>
""" % {"h1": h1, "sub": sub_html, "meta": meta_html, "crumb": crumb,
       "shot": shot_cls, "bg": bg_html, "primary": primary_html,
       "wa": WA, "tg": TG, "mx": MAX,
       "iwa": ICON_WA, "itg": ICON_TG, "imx": ICON_MAX}


def intro(photo, alt):
    """Блок «о компании» — одинаковый текст на всех страницах услуг."""
    return """
<section class="section section--alt">
  <div class="wrap">
    <div class="split reveal">
      <div class="prose">
        <p>Компания «Путь Дракона» — ваш надежный партнер для эффективного ведения бизнеса в Китае.</p>
        <p>Мы специализируемся на предоставлении широкого спектра услуг для предпринимателей и компаний, заинтересованных в выходе на китайский рынок.</p>
        <p>Мы работаем официально, по договору и принимаем оплату за услуги из любой страны.</p>
      </div>
      <figure class="shot">
        <img src="%s" width="1037" height="749" loading="lazy" decoding="async" alt="%s">
      </figure>
    </div>
  </div>
</section>
""" % (photo, alt)


def organizer(alt_section=False):
    """Организатор туров Олег Баранов: контакты, ресурсы и опыт."""
    section_class = "section section--alt" if alt_section else "section"
    return """
<section class="%s organizer" id="organizer">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Кто организует поездку</span>
      <h2 class="h-section">Организатор тура</h2>
    </div>
    <div class="split split--portrait reveal">
      <figure class="shot shot--portrait">
        <img src="/assets/img/oleg-baranov-organizer.jpg" width="755" height="853" loading="lazy" decoding="async"
             alt="Олег Баранов, организатор обучающих бизнес-туров в Китай">
      </figure>
      <div class="organizer__profile">
        <h3 class="organizer__name">Олег Баранов</h3>
        <p class="organizer__role">Эксперт по работе с Китаем «в белую»</p>
        <ul class="organizer__links">
          <li><span>E-mail</span><a href="mailto:info@olegbaranov.com">info@olegbaranov.com</a></li>
          <li><span>Сайт</span><a href="/">wayofadragon.com</a></li>
          <li><span>YouTube</span><a href="https://www.youtube.com/@Olegchina" target="_blank" rel="noopener">Олег Баранов | Бизнес с Китаем</a></li>
          <li><span>Telegram</span><a href="https://t.me/oleg_o_china" target="_blank" rel="noopener">Олег Баранов | Всё о белом бизнесе с Китаем</a></li>
          <li><span>Instagram</span><a href="https://www.instagram.com/olegochina_?igsh=N3hteTd3ZmJhOTV0" target="_blank" rel="noopener">Олег Баранов | Бизнес с Китаем</a></li>
          <li><span>VK</span><a href="https://vk.ru/biz.olegbaranov" target="_blank" rel="noopener">Олег Баранов | Бизнес с Китаем</a></li>
        </ul>
      </div>
    </div>
    <ul class="checks organizer__facts reveal">
      <li><span class="mark mark--yes" aria-hidden="true">✅</span><span>Более 15 лет работы с китайскими производителями, партнёрами и выставками</span></li>
      <li><span class="mark mark--yes" aria-hidden="true">✅</span><span>Основатель международной логистической компании <a class="text-gold" href="https://chinahelp.biz/" target="_blank" rel="noopener">«Китайские Технологии»</a></span></li>
      <li><span class="mark mark--yes" aria-hidden="true">✅</span><span>Автор книг: «Миллион на Китае без вложений», «О чем не говорят на мастер-классах»</span></li>
      <li><span class="mark mark--yes" aria-hidden="true">✅</span><span>Колумнист и эксперт издательств Promdelevelop и «Промышленные страницы Сибири»</span></li>
      <li><span class="mark mark--yes" aria-hidden="true">✅</span><span>Многократный организатор обучающих бизнес-туров в Китай и Бахрейн для предпринимателей и начинающих бизнесменов</span></li>
      <li><span class="mark mark--yes" aria-hidden="true">✅</span><span>Основатель производственной компании ООО «Экран»</span></li>
      <li><span class="mark mark--yes" aria-hidden="true">✅</span><span>Основатель сервиса бизнес-туризма в Китае <a class="text-gold" href="/">«Путь Дракона»</a></span></li>
      <li><span class="mark mark--yes" aria-hidden="true">✅</span><span>Многократный участник радио- и телепередач, меценат, является спонсором детских домов и приютов</span></li>
      <li><span class="mark mark--yes" aria-hidden="true">✅</span><span>Бизнес-тренер в «Эволиум» и «Импактум»</span></li>
      <li><span class="mark mark--yes" aria-hidden="true">✅</span><span>Многократный автор публикаций в бизнес-изданиях на тему бизнеса с Китаем (Psychologies, E-xecutive, Бизнес.Ру, Генеральный директор, Стройиздат, Промышленные страницы Сибири)</span></li>
    </ul>
  </div>
</section>
""" % section_class


def telegram(alt_section=True, channel=None, heading=None, lead=None,
             items=None, button="Подписаться!", qr=True, qr_alt=None,
             qr_src="/assets/img/tg-qr.png", compact=False, show_icon=False):
    """Блок подписки на Telegram.

    По умолчанию — общий канал «Пути дракона». У отдельных услуг бывает свой
    канал (например, дайв-ретрит ведёт @dive_philippines) — тогда передаём
    channel и свои тексты. QR отключается параметром qr=False, а путь и подпись
    изображения меняются через qr_src и qr_alt."""
    channel = channel or TG_CHANNEL
    heading = heading or ("Хотите получать проверенную информацию из Китая "
                          "без фейков и рекламного шума?")
    lead = lead or "Подпишитесь на наш Telegram-канал:"
    lead_items = lead if isinstance(lead, (list, tuple)) else [lead]
    lead_html = "\n".join('        <p class="lead">%s</p>' % item for item in lead_items)
    heading_html = "<h2>%s</h2>" % heading
    if show_icon:
        heading_html = '''<div class="tg__title">
          <span class="tg__brand" aria-hidden="true"><svg viewBox="0 0 24 24" focusable="false"><path fill="#2AABEE" d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/></svg></span>
          <h2>%s</h2>
        </div>''' % heading
    if items is None:
        items = ["свежие новости,", "советы,", "визовые обновления,",
                 "обзоры выставок,", "практические кейсы и инсайды из первых рук"]
    list_html = ""
    if items:
        list_html = ('        <ul class="tg__list">\n'
                     + "\n".join("          <li>%s</li>" % i for i in items)
                     + '\n        </ul>')
    qr_html = ('        <figure class="tg__qr">\n'
               '          <img src="%s" width="220" height="220" '
               'loading="lazy" decoding="async"\n'
               '               alt="%s">\n'
               '          <figcaption>Наведите камеру телефона</figcaption>\n'
               '        </figure>\n'
               % (qr_src, qr_alt or "QR-код со ссылкой на Telegram-канал «Путь дракона»")) if qr else ""
    return """
<section class="section%(alt)s">
  <div class="wrap">
    <div class="tg reveal%(compact)s">
      <div>
        %(heading)s
%(lead)s
%(items)s
      </div>
      <div class="tg__cta">
%(qr)s        <a class="btn btn--primary" href="%(channel)s" target="_blank" rel="noopener">%(button)s</a>
      </div>
    </div>
  </div>
</section>
""" % {"alt": " section--alt" if alt_section else "", "heading": heading_html, "lead": lead_html,
       "compact": " tg--compact" if compact else "",
       "items": list_html, "qr": qr_html, "channel": channel, "button": button}


def form(slug, source_name, heading, lead, alt_section=False):
    return """
<section class="section%(alt)s" id="zayavka">
  <div class="wrap">
    <div class="contacts">
      <div class="contact-block reveal">
        <div class="section__head">
          <span class="eyebrow">Связаться</span>
          <h2 class="h-section">%(heading)s</h2>
          <p class="lead">%(lead)s</p>
        </div>

        <div class="contact-card">
          <h3>Россия и СНГ</h3>
          <a class="contact-card__phone" href="tel:+79092293889">+7 (909) 229-38-89</a>
          <a class="contact-card__phone" href="tel:+79606430816">+7 (960) 643-08-16</a>
          <p><a href="mailto:info@wayofadragon.com">info@wayofadragon.com</a></p>
        </div>

        <div class="contact-card">
          <h3>Написать нам</h3>
          <div class="svc__actions">
%(msgr)s
          </div>
        </div>
      </div>

      <div class="form-panel reveal">
        <h2>Оставьте заявку</h2>
        <p>Свяжемся в рабочее время и предложим решение.</p>

        <form class="form" method="post" data-lead data-source="%(slug)s" data-source-name="%(source)s" novalidate>
          <div class="field">
            <label for="f-name">Имя <span class="req">*</span></label>
            <input class="input" id="f-name" name="name" type="text" required minlength="2" maxlength="60" autocomplete="name" placeholder="Как к вам обращаться" pattern="[^0-9&lt;&gt;\{\}\[\]@]{2,60}" title="Имя без цифр и символов &lt; &gt; { } [ ] @">
          </div>

          <div class="field">
            <label for="f-phone">Телефон <span class="req">*</span></label>
            <div class="phone-row">
              <input class="input" id="f-code" name="country_code" type="text" required pattern="\\+[0-9]{1,4}" value="+7" aria-label="Код страны">
              <input class="input" id="f-phone" name="phone" type="tel" required minlength="5" maxlength="25" autocomplete="tel" placeholder="900 000 00 00" pattern="[0-9 \(\)\-]{5,25}" title="Только цифры, пробелы, скобки и тире">
            </div>
          </div>

          <div class="field">
            <label for="f-channel">Удобный способ связи <span class="req">*</span></label>
            <select class="select input" id="f-channel" name="channel" required>
              <option value="" selected disabled>Выберите способ связи</option>
              <option value="WhatsApp">WhatsApp</option>
              <option value="Telegram">Telegram</option>
              <option value="MAX">MAX</option>
              <option value="Phone">Позвонить</option>
            </select>
          </div>

          <div class="field">
            <label for="f-comment">Сообщение</label>
            <textarea class="textarea" id="f-comment" name="comment" maxlength="2000"></textarea>
          </div>

          <div class="field" data-captcha></div>

          <div class="hp" aria-hidden="true">
            <label for="f-website">Не заполняйте это поле</label>
            <input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off">
          </div>

          <label class="check">
            <input type="checkbox" name="agree" value="1" required>
            <span>Даю согласие на обработку персональных данных и принимаю
              <a href="/privacy-policy">политику конфиденциальности</a></span>
          </label>

          <button class="btn btn--primary btn--block" type="submit">Отправить</button>
          <p class="form__msg" role="status" aria-live="polite"></p>
        </form>
      </div>
    </div>
  </div>
</section>
""" % {"alt": " section--alt" if alt_section else "", "slug": attr(slug), "source": attr(source_name),
       "heading": heading, "lead": lead, "msgr": messengers("sm")}


QUOTES = [
    (["Благодаря Вам знакомство с Китаем прошло гладко, легко, без заморочек и головных болей! Приобретенная информация обязательно пригодится в будущем! Вы прирожденный учитель, все предельно просто и понятно!",
      "До новых встреч!"], "Марина"),
    (["Выбор вас и вашей компании в качестве проводника полностью оправдал все ожидания! Очень рады с женой от этой поездки! Желаем вам дальнейшего роста и процветания! Спасибо вам большое!"], "Владимир"),
    (["Все было организованно, чувствовалась забота и внимание всей вашей команды. Это ценно!!!"], "Антон"),
    (["Выражаю благодарность всей команде “Путь дракона”, особенно ребятам кто был на передовой, кто активно помогал нам - Валерии, Сяо, Никите и конечно же суперэнергичному профессионалу Олегу.",
      "Идея тура классная и невероятно полезная. Она позволяет не только познакомиться с основами ведения бизнеса с Китаем, но и погрузиться в его непростую культуру и жизнь. После недельного тура уже складывается общая картина и понимание. Отдельное спасибо за инструкции и помощь в установке основных приложений по общению и оплате, знакомству с основными интернет ресурсами.",
      "По итогу все было круто - и обучение, и выставка, и экскурсия, и шоппинг, и конечно же знакомство с блюдами Китая.",
      "Путь Дракона - вы молодцы! Продолжайте в том же темпе, процветания и развития бизнеса Вам и всем участникам этого этапа!"], None),
    (["Эта неделя в огромном Гуанчжоу под покровительством организации \"Путь Дракона\" была волшебной!"], "Akim"),
    (["Благодарю Олега и его команду за организацию этой поездки.",
      "Новые знакомства, нетворкинг и самое главное - это понимание, что в Китай приехать оказывается не страшно и теперь все понятно!"], "Марат"),
]


def reviews_unused(heading="Отзывы наших клиентов", alt_section=False):
    cards = []
    for paras, name in QUOTES:
        body = "\n".join("        <p>%s</p>" % p for p in paras)
        foot = "\n        <footer>%s</footer>" % name if name else ""
        cards.append('      <blockquote class="quote">\n%s%s\n      </blockquote>' % (body, foot))
    return """
<section class="section%(alt)s" id="otz">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Обратная связь</span>
      <h2 class="h-section">%(heading)s</h2>
    </div>

    <div class="slider reveal">
      <div class="quotes" id="quotes" tabindex="0" role="group" aria-label="Отзывы клиентов, прокрутка по горизонтали">
%(cards)s
      </div>

      <div class="slider__bar">
        <button class="slider__btn" type="button" data-slide="prev" aria-controls="quotes" aria-label="Предыдущий отзыв">
          <svg width="18" height="18" viewBox="0 0 16 16" aria-hidden="true"><path d="M14 8H3M7 4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </button>
        <span class="slider__count" aria-live="polite"><b data-slide-current>1</b> / <span data-slide-total>6</span></span>
        <button class="slider__btn" type="button" data-slide="next" aria-controls="quotes" aria-label="Следующий отзыв">
          <svg width="18" height="18" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </button>
      </div>
    </div>
  </div>
</section>
""" % {"alt": " section--alt" if alt_section else "", "heading": heading, "cards": "\n".join(cards)}


def banner(img, alt, alt_section=True):
    """Широкий снимок сразу под первым экраном — там, где он стоит на исходной странице."""
    return """
<section class="section section--tight%s">
  <div class="wrap">
    <figure class="shot shot--wide reveal">
      <img src="%s" loading="lazy" decoding="async" alt="%s">
    </figure>
  </div>
</section>
""" % (" section--alt" if alt_section else "", img, alt)
