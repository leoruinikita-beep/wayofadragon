#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Сборка статических страниц услуг из общей оболочки.

Запуск:  python3 tools/make-pages.py
Результат — обычные .html в корне сайта. Их и выкладываем;
сама папка tools в заливку не идёт.
"""
import os, sys, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "pages"))

from shell import head
from shell_foot import foot

PAGES = ["prorabotka_marshruta", "visa", "apec", "yuridicheskie_uslugi_v_kitae",
         "inspekciya_tovara_v_kitae", "audit_kompanij_v_kitae",
         "distancionnoe_poseshchenie_vystavok_v_kitae", "otkritie_kompanii_v_kitae",
         "tour_mebel", "shop_tour", "postupi_v_kitaj",
         "otkritie_kompanii_v_gonkonge", "tur_na_kantonskuyu_vystavku",
         "mezhdunarodnyy_obuchayushchiy_tur_v_kitay",
         "biznes_tur_v_kitaj_pod_klyuch", "biznes_tur_v_yuzhnuyu_koreyu",
         "business_tour_kyrgyzstan",
         "china_interior_furniture_tour", "tekhnologicheskii_biznes_tur",
         "china_future_camp", "beauty_business_tour_china",
         "design_china", "najm_sotrudnikov_v_kitae",
         "hongkong_one_day_tour",
         "macao_one_day_tour",
         "avatar_mountains_tour_china",
         "dive_retreat_bohol",
         "ai_forum",
         "trademark_registration_china",
         "online_consultation_china",
         "staty_poezdka", "staty_korporativ",
         "staty_perevodchik", "staty_vystavki", "staty_dokumenty",
         "staty_bez_yazyka", "staty_obrazovanie", "staty_medicina", "staty_tehnicheskie",
         "staty_vybor", "staty_index"]

SERVICE_LD = """{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "%(name)s",
  "description": "%(desc)s",
  "areaServed": "CN",
  "url": "https://wayofadragon.com/%(slug)s",
  "provider": {
    "@type": "TravelAgency",
    "name": "Путь дракона",
    "legalName": "Общество с ограниченной ответственностью «Путь дракона»",
    "url": "https://wayofadragon.com/",
    "taxID": "7708428170",
    "email": "info@wayofadragon.com",
    "telephone": "+7 909 229 38 89"
  }
}"""

ARTICLE_LD = """{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "%(name)s",
  "description": "%(desc)s",
  "url": "https://wayofadragon.com/%(slug)s",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://wayofadragon.com/%(slug)s"
  },
  "image": {
    "@type": "ImageObject",
    "url": "%(image)s",
    "width": 1200,
    "height": 630
  },
  "dateModified": "%(modified)s",
  "inLanguage": "ru-RU",
  "author": {
    "@type": "Organization",
    "name": "Путь дракона",
    "url": "https://wayofadragon.com/"
  },
  "publisher": {
    "@type": "TravelAgency",
    "name": "Путь дракона",
    "legalName": "Общество с ограниченной ответственностью «Путь дракона»",
    "url": "https://wayofadragon.com/",
    "taxID": "7708428170",
    "email": "info@wayofadragon.com",
    "telephone": "+7 909 229 38 89",
    "logo": {
      "@type": "ImageObject",
      "url": "https://wayofadragon.com/icon-512.png",
      "width": 512,
      "height": 512
    }
  }
}"""

made = []
for mod_name in PAGES:
    try:
        m = importlib.import_module(mod_name)
    except ModuleNotFoundError:
        print("  пропущена (нет файла): %s" % mod_name)
        continue
    # Адрес страницы в сети может отличаться от имени файла: у раздела
    # статей файл staty/index.html, а адрес — /staty/. Модуль может
    # переопределить его через CANONICAL, иначе берётся SLUG.
    url = getattr(m, "CANONICAL", m.SLUG)
    values = {"name": m.NAME, "desc": m.DESC.replace('"', "'"), "slug": url}
    image = getattr(m, "IMAGE", "")
    modified = getattr(m, "MODIFIED", "")
    if image:
        values.update(image="https://wayofadragon.com" + image,
                      modified=modified)
        ld = ARTICLE_LD % values
    else:
        ld = SERVICE_LD % values
    ld = getattr(m, "LD", ld)
    html = (head(m.TITLE, m.DESC, url, getattr(m, "KEYWORDS", ""),
                 image=image, image_alt=getattr(m, "IMAGE_ALT", ""),
                 modified=modified,
                 body_class=getattr(m, "BODY_CLASS", ""),
                 extra_head=getattr(m, "EXTRA_HEAD", ""))
            + m.page()
            + foot(m.NAME, ld))
    out = os.path.join(ROOT, m.SLUG + ".html")
    # у статей в адресе есть раздел (staty/...), папку создаём сами
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    made.append((m.SLUG, len(html)))
    print("  %-34s %7d байт" % (m.SLUG + ".html", len(html)))

print("\nсобрано страниц: %d" % len(made))
