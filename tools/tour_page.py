# -*- coding: utf-8 -*-
"""Общая сборка страниц коротких туров.

Гонконг, Макао и горы Аватара на источнике свёрстаны по одной схеме:
факты — «почему стоит» — точки маршрута — программа — что входит —
для кого — почему с нами — вопросы и ответы. Чтобы не копировать одну
и ту же разметку трижды, она описана здесь, а в модулях страниц остаются
только тексты.
"""
from shell import actions


def _cards(items, four=False):
    cls = "cards cards--four" if four else "cards"
    inner = "\n".join("""      <article class="card">
        <span class="card__num">%02d</span>
        <h3 class="card__title">%s</h3>
        <p class="card__note">%s</p>
      </article>""" % (i, t, d) for i, (t, d) in enumerate(items, 1))
    return '    <div class="%s reveal">\n%s\n    </div>' % (cls, inner)


def _facts(items, four=False):
    inner = "\n".join("""      <div class="fact">
        <b>%s</b>
        <span>%s</span>
      </div>""" % (b, s) for b, s in items)
    cls = "facts facts--grid facts--four" if four else "facts facts--grid"
    return '    <div class="%s reveal">\n%s\n    </div>' % (cls, inner)


def _steps(items):
    inner = "\n".join("""      <li>
        <h3>%s</h3>
        <p>%s</p>
      </li>""" % (t, d) for t, d in items)
    return '    <ol class="steps reveal">\n%s\n    </ol>' % inner


def _checks(items):
    """Пункт «что входит». extra=True — то, что оплачивается отдельно:
    другой значок, чтобы это не читалось как включённое в цену."""
    rows = []
    for t, d, extra in items:
        cls, mark = ("no", "➕") if extra else ("yes", "✅")
        rows.append('        <li><span class="mark mark--%s" aria-hidden="true">%s</span>'
                    '<span><b>%s</b> %s</span></li>' % (cls, mark, t, d))
    return '    <ul class="checks checks--one reveal">\n%s\n    </ul>' % "\n".join(rows)


def _plain(items):
    inner = "\n".join('        <li><span class="mark mark--yes" aria-hidden="true">✅</span>%s</li>'
                      % t for t in items)
    return '    <ul class="checks reveal">\n%s\n    </ul>' % inner


def _numbered(items, compact=False):
    rows = []
    for index, text in enumerate(items, 1):
        rows.append('        <li><span class="checks__num" aria-hidden="true">%02d</span>'
                    '<span>%s</span></li>' % (index, text))
    cls = "checks checks--premium checks--compact" if compact else "checks checks--premium"
    return '    <ol class="%s reveal">\n%s\n    </ol>' % (cls, "\n".join(rows))


def _faq(items):
    """Вопросы и ответы на <details>. Без скриптов: раскрытие — силами
    браузера, значит работает и при отключённом JS, и не требует правок CSP.
    Значок «плюс» вынесен в отдельный span: через псевдоэлемент summary
    его нельзя было погасить наполовину при раскрытии."""
    inner = "\n".join("""      <details class="faq__item">
        <summary>
          <span>%s</span>
          <span class="faq__sign" aria-hidden="true"></span>
        </summary>
        <div class="faq__answer">%s</div>
      </details>""" % (q, a) for q, a in items)
    return ('    <p class="faq__hint reveal">Нажмите на вопрос, чтобы увидеть ответ</p>\n'
            '    <div class="faq reveal">\n%s\n    </div>' % inner)


def section(eyebrow, title, lead, content, alt=False, cta=None, class_name=""):
    lead_html = '      <p class="lead">%s</p>\n' % lead if lead else ""
    cta_html = "\n%s\n" % cta if cta else ""
    return """
<section class="section%(alt)s%(class_name)s">
  <div class="wrap">
    <div class="section__head reveal">
      <span class="eyebrow">%(eyebrow)s</span>
      <h2 class="h-section">%(title)s</h2>
%(lead)s    </div>
%(content)s
%(cta)s  </div>
</section>
""" % {"alt": " section--alt" if alt else "", "eyebrow": eyebrow, "title": title,
       "lead": lead_html, "content": content, "cta": cta_html,
       "class_name": (" " + class_name) if class_name else ""}


def build(c):
    """c — словарь с текстами страницы. Разделы необязательные: чего нет,
    то не выводится."""
    out = []

    out.append(section("Коротко", c["facts_title"], c.get("facts_lead"),
                       _facts(c["facts"]) + (
                           '\n\n    <figure class="shot shot--wide reveal">\n'
                           '      <img src="%s" loading="lazy" decoding="async" alt="%s">\n'
                           '    </figure>' % (c["photo"], c["photo_alt"])
                           if c.get("photo") else ""),
                       cta=actions(c["cta1"])))

    out.append(section(c["why_eyebrow"], c["why_title"], c["why_lead"],
                       _cards(c["why"]), alt=True))

    out.append(section("Что увидите", c["spots_title"], c["spots_lead"],
                       _cards(c["spots"]), cta=actions(c["cta2"])))

    out.append(section("Программа", c["program_title"], c["program_lead"],
                       _steps(c["program"]), alt=True))

    out.append(section("Что входит", c["incl_title"], c["incl_lead"],
                       _checks(c["included"]), cta=actions(c["cta3"])))

    out.append(section("Кому подходит", c["whom_title"], c["whom_lead"],
                       _cards(c["whom"], four=True), alt=True))

    out.append(section("Почему с нами", c["us_title"], c["us_lead"],
                       _plain(c["us"])))

    out.append(section("Вопросы и ответы", "Частые вопросы", c["faq_lead"],
                       _faq(c["faq"]), alt=True))

    return "".join(out)


# ── Свободная сборка ────────────────────────────────────────────────────
# build() выше рассчитан на страницы туров с жёстким набором разделов.
# Для услуг порядок и состав блоков другой, поэтому есть compose():
# на вход — список разделов, каждый со своим типом содержимого.

RENDER = {
    "cards": lambda v: _cards(v),
    "cards4": lambda v: _cards(v, four=True),
    "facts": _facts,
    "facts4": lambda v: _facts(v, four=True),
    "steps": _steps,
    "checks": _checks,
    "plain": _plain,
    "numbered": _numbered,
    "numbered-compact": lambda v: _numbered(v, compact=True),
    "faq": _faq,
    "html": lambda v: v,
}


def compose(sections):
    """sections — список словарей:
    {kind, eyebrow, title, lead, items, alt, cta, after}
    kind — ключ из RENDER; after — произвольная разметка после блока.
    kind=raw — готовая секция из поля html."""
    out = []
    for i, sec in enumerate(sections):
        if sec["kind"] == "raw":
            out.append(sec["html"])
            continue
        content = RENDER[sec["kind"]](sec["items"])
        if sec.get("after"):
            content += "\n" + sec["after"]
        out.append(section(sec.get("eyebrow", ""), sec["title"], sec.get("lead"),
                           content, alt=sec.get("alt", i % 2 == 1),
                           cta=sec.get("cta"), class_name=sec.get("class_name", "")))
    return "".join(out)
