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


def hero(h1, lead, crumb, modified="", author="Команда «Пути дракона»"):
    """Первый экран статьи. Отличается от услуг: вместо кнопок прайс-листа
    и мессенджеров — хлебные крошки с разделом и подводка к тексту."""
    meta = ""
    if modified:
        meta = ('    <p class="article__meta"><span>%s</span>'
                '<span aria-hidden="true">·</span><span>Обновлено '
                '<time datetime="%s">%s</time></span></p>'
                % (author, attr(modified), date_label(modified)))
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


def body(blocks, cta_title, image="", image_alt="", image_caption=""):
    """blocks — список кусков статьи:
       ('p', 'текст')            — абзац;
       ('h2'/'h3', 'заголовок')  — подзаголовок внутри статьи;
       ('list', [(термин, текст), …]) — нумерованный разбор по пунктам;
       ('ul', ['пункт', …])      — маркированный список;
       ('table', {headers, rows, caption}) — таблица с прокруткой на телефоне;
       ('cta', (заголовок, текст, кнопка)) — тематическая заявка внутри текста;
       ('faq', [(вопрос, ответ), …]) — раскрывающиеся вопросы и ответы;
       ('note', 'текст')         — выделенный абзац в конце (о компании)."""
    out = []
    for kind, value in blocks:
        if kind == "p":
            out.append('      <p>%s</p>' % value)
        elif kind == "h2":
            out.append('      <h2 class="article__h2">%s</h2>' % value)
        elif kind == "h3":
            out.append('      <h3 class="article__h3">%s</h3>' % value)
        elif kind == "list":
            items = "\n".join(
                '        <li><b>%s</b> %s</li>' % (t, d) for t, d in value)
            out.append('      <ol class="article__list">\n%s\n      </ol>' % items)
        elif kind == "ul":
            items = "\n".join('        <li>%s</li>' % item for item in value)
            out.append('      <ul class="article__bullets">\n%s\n      </ul>' % items)
        elif kind == "table":
            caption = ('      <caption>%s</caption>' % value["caption"]
                       if value.get("caption") else "")
            headers = "".join('<th scope="col">%s</th>' % h for h in value["headers"])
            rows = []
            for row in value["rows"]:
                cells = '<th scope="row">%s</th>' % row[0]
                cells += "".join('<td>%s</td>' % cell for cell in row[1:])
                rows.append('        <tr>%s</tr>' % cells)
            out.append('      <div class="table-wrap article__table-wrap">\n'
                       '      <table class="schedule article__table">%s\n'
                       '        <thead><tr>%s</tr></thead>\n'
                       '        <tbody>\n%s\n        </tbody>\n'
                       '      </table>\n      </div>'
                       % (caption, headers, "\n".join(rows)))
        elif kind == "cta":
            title, text, button = value
            out.append('      <aside class="article__cta">\n'
                       '        <h2>%s</h2>\n'
                       '        <p>%s</p>\n'
                       '        <button class="btn btn--primary" type="button" '
                       'data-modal="modal-lead" data-title="%s">%s</button>\n'
                       '      </aside>' % (title, text, attr(button), button))
        elif kind == "faq":
            items = []
            for question, answer in value:
                items.append('        <details class="faq__item">\n'
                             '          <summary>%s<span class="faq__sign" aria-hidden="true"></span></summary>\n'
                             '          <div class="faq__answer"><p>%s</p></div>\n'
                             '        </details>' % (question, answer))
            out.append('      <div class="faq">\n%s\n      </div>' % "\n".join(items))
        elif kind == "note":
            out.append('      <p class="article__note">%s</p>' % value)

    content = "\n".join(out)
    if image:
        caption = ('        <figcaption>%s</figcaption>\n' % image_caption
                   if image_caption else "")
        cover = ('      <figure class="article__cover">\n'
                 '        <img src="%s" width="1200" height="630" decoding="async" '
                 'fetchpriority="high"\n'
                 '             alt="%s">\n%s'
                 '      </figure>' % (attr(image), attr(image_alt), caption))
        content = cover + "\n" + content

    return """
<section class="section">
  <div class="wrap wrap--narrow">
    <article class="article">
%s
    </article>

%s
  </div>
</section>
""" % (content, actions(cta_title))


def page(h1, lead, crumb, blocks, cta_title, slug, name, form_heading, form_lead,
         image="", image_alt="", modified="", image_caption="",
         author="Команда «Пути дракона»"):
    return (hero(h1, lead, crumb, modified, author)
            + body(blocks, cta_title, image, image_alt, image_caption)
            + telegram(alt_section=True)
            + form(slug, name + " — форма под статьёй",
                   form_heading, form_lead, alt_section=False))
