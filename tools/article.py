# -*- coding: utf-8 -*-
"""Сборка страницы статьи.

Со старого сайта берётся только текст самой статьи. Первый экран, шапка,
подвал и блок подписки — наши, как на остальных страницах.

Адреса статей живут в разделе: /staty/<имя>. Старые адреса лежали в корне,
поэтому в `_redirects` добавлены постоянные перенаправления — иначе
накопленные позиции и внешние ссылки пропали бы.
"""
from shell import WA, TG, MAX, actions, telegram, form, attr


def date_label(value):
    months = ["января", "февраля", "марта", "апреля", "мая", "июня",
              "июля", "августа", "сентября", "октября", "ноября", "декабря"]
    year, month, day = (int(part) for part in value.split("-"))
    return "%d %s %d" % (day, months[month - 1], year)


def hero(h1, lead, crumb, modified=""):
    """Первый экран статьи. Отличается от услуг: вместо кнопок прайс-листа
    и мессенджеров — хлебные крошки с разделом и подводка к тексту."""
    meta = ""
    if modified:
        meta = ('    <p class="article__meta"><span>Команда «Пути дракона»</span>'
                '<span aria-hidden="true">·</span><span>Обновлено '
                '<time datetime="%s">%s</time></span></p>'
                % (attr(modified), date_label(modified)))
    return """
<section class="hero hero--inner hero--article">
  <div class="hero__bg" aria-hidden="true"><div class="hero__grid"></div></div>
  <div class="wrap hero__in">
    <nav class="crumbs" aria-label="Навигационная цепочка">
      <a href="/">Главная</a>
      <span aria-hidden="true">/</span>
      <a href="/staty/">Статьи</a>
      <span aria-hidden="true">/</span>
      <span aria-current="page">%(crumb)s</span>
    </nav>

    <h1 class="hero__title hero__title--inner">%(h1)s</h1>
    <p class="hero__sub">%(lead)s</p>
%(meta)s
  </div>
</section>
""" % {"h1": h1, "lead": lead, "crumb": crumb, "meta": meta}


def body(blocks, cta_title, image="", image_alt=""):
    """blocks — список кусков статьи:
       ('p', 'текст')            — абзац;
       ('h2', 'заголовок')       — подзаголовок внутри статьи;
       ('list', [(термин, текст), …]) — нумерованный разбор по пунктам;
       ('note', 'текст')         — выделенный абзац в конце (о компании)."""
    out = []
    for kind, value in blocks:
        if kind == "p":
            out.append('      <p>%s</p>' % value)
        elif kind == "h2":
            out.append('      <h2 class="article__h2">%s</h2>' % value)
        elif kind == "list":
            items = "\n".join(
                '        <li><b>%s</b> %s</li>' % (t, d) for t, d in value)
            out.append('      <ol class="article__list">\n%s\n      </ol>' % items)
        elif kind == "note":
            out.append('      <p class="article__note">%s</p>' % value)

    content = "\n".join(out)
    if image:
        cover = ('      <figure class="article__cover">\n'
                 '        <img src="%s" width="1200" height="630" decoding="async" '
                 'fetchpriority="high"\n'
                 '             alt="%s">\n'
                 '      </figure>' % (attr(image), attr(image_alt)))
        content = cover + "\n" + content

    return """
<section class="section">
  <div class="wrap wrap--narrow">
    <article class="article reveal">
%s
    </article>

%s
  </div>
</section>
""" % (content, actions(cta_title))


def page(h1, lead, crumb, blocks, cta_title, slug, name, form_heading, form_lead,
         image="", image_alt="", modified=""):
    return (hero(h1, lead, crumb, modified)
            + body(blocks, cta_title, image, image_alt)
            + telegram(alt_section=True)
            + form(slug, name + " — форма под статьёй",
                   form_heading, form_lead, alt_section=False))
