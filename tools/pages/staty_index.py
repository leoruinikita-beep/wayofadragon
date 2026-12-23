# -*- coding: utf-8 -*-
"""Страница раздела /staty/ — список всех статей.

Ничего не хранит у себя: берёт перечень из tools/articles.py и читает
у каждой статьи её собственные SLUG, NAME и LEAD. Поэтому новая статья
появляется здесь сама, как только её имя дописано в список.
"""
import importlib

from shell import actions, telegram, form
from articles import ARTICLES

SLUG = "staty/index"
# Файл называется index.html, а адрес у раздела — со слешем на конце.
# Без этого canonical указывал бы на /staty/index, которого в сети нет.
CANONICAL = "staty/"
TITLE = "Статьи о Китае: поступление, учёба и работа — «Путь дракона»"
DESC = ("Практические материалы о поступлении и обучении в Китае, деловых "
        "поездках, выставках и работе с китайскими партнёрами. Опыт компании "
        "«Путь дракона» без общих слов.")
KEYWORDS = ("статьи о Китае, поступление в Китай, учёба в Китае, работа с "
            "Китаем, документы для поступления в Китай")
NAME = "Статьи о Китае: поступление, учёба и работа"


def _collect():
    out = []
    for mod_name in ARTICLES:
        m = importlib.import_module(mod_name)
        # SLUG у статьи вида staty/<имя> — адрес получается добавлением слеша
        out.append(("/" + m.SLUG, m.NAME, m.LEAD))
    return out


def page():
    cards = "\n".join("""      <article class="post post--card">
        <h2 class="post__title"><a href="%s">%s</a></h2>
        <p class="post__lead">%s</p>
        <a class="link-arrow" href="%s">Читать статью
          <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
      </article>""" % (href, name, lead, href) for href, name, lead in _collect())

    return """
<section class="hero hero--inner hero--article">
  <div class="hero__bg" aria-hidden="true"><div class="hero__grid"></div></div>
  <div class="wrap hero__in">
    <nav class="crumbs" aria-label="Навигационная цепочка">
      <a href="/">Главная</a>
      <span aria-hidden="true">/</span>
      <span aria-current="page">Статьи</span>
    </nav>

    <h1 class="hero__title hero__title--inner">Статьи о Китае: поступление, учёба и работа</h1>
    <p class="hero__sub">Разбираем документы для поступления, учёбу, деловые поездки и работу с китайскими партнёрами. Пишем из своей практики, а не пересказываем общие места.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="posts posts--list reveal">
%(cards)s
    </div>

%(cta)s
  </div>
</section>
""" % {"cards": cards, "cta": actions("Вопрос по работе с Китаем")} \
        + telegram(alt_section=True) \
        + form(SLUG, NAME + " — форма в разделе статей",
               "Остались вопросы?",
               "Напишите, что именно нужно решить по Китаю — подскажем "
               "и предложим подходящую услугу.", alt_section=False)
