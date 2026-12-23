/* ==========================================================================
   Путь дракона — поведение сайта.
   Ванильный JS, без зависимостей и без внешних загрузок.
   ========================================================================== */
(function () {
  'use strict';

  var CFG = window.SITE_CONFIG || {};
  var $  = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ------------------------------------------------------------------ шапка */

  var header = $('.header');
  if (header) {
    var onScroll = function () {
      header.classList.toggle('is-stuck', window.scrollY > 8);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------------------------------------------------------- мобильное меню */

  var burger = $('.burger');
  var drawer = $('.drawer');
  if (burger && drawer) {
    var setDrawer = function (open) {
      drawer.classList.toggle('is-open', open);
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.style.overflow = open ? 'hidden' : '';
    };
    var close = document.createElement('button');
    close.type = 'button';
    close.className = 'drawer__close';
    close.setAttribute('aria-label', 'Закрыть меню');
    close.innerHTML = '<span aria-hidden="true">×</span>';
    close.addEventListener('click', function () {
      setDrawer(false);
      burger.focus();
    });
    drawer.appendChild(close);
    burger.addEventListener('click', function () {
      setDrawer(!drawer.classList.contains('is-open'));
    });
    $$('a', drawer).forEach(function (a) {
      a.addEventListener('click', function () { setDrawer(false); });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { setDrawer(false); }
    });
  }

  /* ------------------------------------------------------- модальные окна */

  var lastFocused = null;

  function openModal(id) {
    var m = document.getElementById(id);
    if (!m) { return; }
    lastFocused = document.activeElement;
    m.classList.add('is-open');
    m.removeAttribute('aria-hidden');
    document.body.style.overflow = 'hidden';
    var focusable = $('input, button, textarea, a[href]', m);
    if (focusable) { focusable.focus(); }
  }

  function closeModal(m) {
    m.classList.remove('is-open');
    m.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    if (lastFocused && lastFocused.focus) { lastFocused.focus(); }
  }

  $$('[data-modal]').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      var id = btn.getAttribute('data-modal');
      var title = btn.getAttribute('data-title');
      if (title) {
        /* одна модалка на все услуги: подставляем название услуги
           в заголовок и в source_name, чтобы в CRM было видно, откуда заявка */
        var m = document.getElementById(id);
        var h = m && $('.modal__head h2', m);
        if (h) { h.textContent = title; }
        var f = m && $('form[data-lead]', m);
        if (f) { f.setAttribute('data-source-name', title); }
      }
      openModal(id);
    });
  });

  $$('.modal').forEach(function (m) {
    m.addEventListener('click', function (e) {
      if (e.target === m || e.target.closest('.modal__close')) { closeModal(m); }
    });
  });

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') { return; }
    var open = $('.modal.is-open');
    if (open) { closeModal(open); }
  });

  /* --------------------------------------------- появление при прокрутке */

  var reveals = $$('.reveal');
  if (reveals.length && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('is-in');
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* --------------------------------------------------- рекламные метки
     gclid / gbraid / wbraid / utm_* запоминаем в cookie на 90 дней
     и подставляем в скрытые поля формы (требования, п. 4.4).
     Персональные данные в адресную строку не попадают никогда. */

  var MARKS = ['gclid', 'gbraid', 'wbraid', 'utm_source', 'utm_medium',
               'utm_campaign', 'utm_content', 'utm_term'];

  function setCookie(name, value, days) {
    try {
      var d = new Date();
      d.setTime(d.getTime() + days * 864e5);
      document.cookie = name + '=' + encodeURIComponent(value) +
        ';expires=' + d.toUTCString() + ';path=/;SameSite=Lax' +
        (location.protocol === 'https:' ? ';Secure' : '');
    } catch (e) { /* cookie могут быть запрещены — не падаем */ }
  }

  function getCookie(name) {
    try {
      var m = document.cookie.match('(^|;)\\s*' + name + '\\s*=\\s*([^;]+)');
      return m ? decodeURIComponent(m[2]) : '';
    } catch (e) { return ''; }
  }

  (function captureMarks() {
    var q = new URLSearchParams(location.search);
    MARKS.forEach(function (k) {
      var v = q.get(k);
      if (v) { setCookie('wod_' + k, v, CFG.attributionDays || 90); }
    });
  }());

  function attribution() {
    var out = {};
    MARKS.forEach(function (k) {
      var v = getCookie('wod_' + k);
      if (v) { out[k] = v; }
    });
    return out;
  }

  /* ------------------------------------------------------------- события */

  var GOALS = (CFG && CFG.metrikaGoals) || {};

  /* Отправка события. Уходит в два места сразу:
     — dataLayer: для Google Tag Manager и GA4;
     — reachGoal Яндекс.Метрики во все подключённые счётчики.

     Если ни один счётчик не задан или код Метрики ещё не загрузился,
     вызов просто пропускается. Ничего не ломается и в консоль не сыплется. */
  function track(name, params) {
    try {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push(Object.assign({ event: name }, params || {}));
    } catch (e) { /* аналитика не должна ломать сайт */ }

    try {
      var ids = CFG.metrikaId ? [CFG.metrikaId] : [];
      if (CFG.metrikaAdditionalIds) {
        ids = ids.concat(CFG.metrikaAdditionalIds);
      }
      if (typeof window.ym === 'function') {
        ids.forEach(function (id) {
          window.ym(id, 'reachGoal', name, params || {});
        });
      }
    } catch (e) { /* то же самое: счётчик не повод ронять страницу */ }
  }

  /* Кнопки связи. Телеграм-канал отделён от переписки с менеджером:
     это разные намерения, и в отчётах их смешивать незачем. */
  $$('a[href*="t.me"]').forEach(function (a) {
    var href = a.getAttribute('href') || '';
    var channel = CFG && CFG.tgChannel;
    var isChannel = channel && href.indexOf(channel) === 0;
    a.addEventListener('click', function () {
      track(isChannel ? (GOALS.tgChannel || 'click_tg_channel')
                      : (GOALS.telegram || 'click_telegram'));
    });
  });
  $$('a[href*="wa.me"], a[href*="whatsapp"]').forEach(function (a) {
    a.addEventListener('click', function () { track(GOALS.whatsapp || 'click_whatsapp'); });
  });
  $$('a[href*="max.ru"]').forEach(function (a) {
    a.addEventListener('click', function () { track(GOALS.max || 'click_max'); });
  });
  /* Прайс-лист: засчитываем намерение в момент открытия формы, потому что
     дальше человек либо отправит заявку (это уже отдельная цель), либо уйдёт. */
  $$('[data-modal="modal-price"]').forEach(function (b) {
    b.addEventListener('click', function () { track(GOALS.pricelist || 'click_pricelist'); });
  });

  /* ------------------------------------------- плавающие кнопки и первый экран

     На телефоне колонка плавающих кнопок стоит в правом нижнем углу и
     накрывает ровно то место, где в первом экране лежат кнопки мессенджеров.
     Пока первый экран на виду, прятать её не жалко: те же три мессенджера
     есть прямо в нём. Как только человек прокрутил ниже — колонка
     возвращается. На широком экране ничего не трогаем: там они не пересекаются. */
  (function () {
    var float_ = $('.float');
    var hero = $('.hero');
    if (!float_ || !hero || !('IntersectionObserver' in window)) { return; }

    var mq = window.matchMedia('(max-width: 639px)');
    var heroVisible = true;

    function apply() {
      float_.classList.toggle('float--off', mq.matches && heroVisible);
    }

    new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        /* «на виду» считаем щедро: даже край первого экрана — повод убрать
           колонку, иначе она мигает при малейшей прокрутке */
        heroVisible = e.isIntersecting && e.intersectionRatio > 0.12;
      });
      apply();
    }, { threshold: [0, 0.12, 0.3] }).observe(hero);

    if (mq.addEventListener) { mq.addEventListener('change', apply); }
    apply();
  }());

  /* --------------------------------------------------------------- формы */

  /* Простая капча-пример — второй барьер против ботов
     (требования, п. 1.4.2). Считается на клиенте и дублируется
     проверкой на сервере-приёмнике. */
  function mountCaptcha(form) {
    var host = $('[data-captcha]', form);
    if (!host) { return null; }
    var a = 2 + Math.floor(Math.random() * 8);
    var b = 2 + Math.floor(Math.random() * 8);
    var id = 'cap-' + Math.random().toString(36).slice(2, 8);
    host.innerHTML =
      '<label for="' + id + '">Проверка: сколько будет ' + a + ' + ' + b +
      '? <span class="req">*</span></label>' +
      '<input class="input" id="' + id + '" type="text" inputmode="numeric" ' +
      'autocomplete="off" required aria-describedby="' + id + '-h">' +
      '<span class="sr-only" id="' + id + '-h">Простой пример, чтобы отличить человека от робота</span>';
    return { answer: a + b, input: $('#' + id, host) };
  }

  function say(form, text, ok) {
    var box = $('.form__msg', form);
    if (!box) { return; }
    box.textContent = text;
    box.className = 'form__msg ' + (ok ? 'form__msg--ok' : 'form__msg--err');
  }

  $$('form[data-lead]').forEach(function (form) {
    var cap = mountCaptcha(form);
    var btn = $('button[type="submit"]', form);
    var sending = false;
    var submitted = false;

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (sending || submitted) { return; }

      /* 1. Honeypot. Поле видит только бот. Делаем вид, что всё хорошо. */
      var hp = form.elements.website;
      if (hp && hp.value.trim() !== '') {
        say(form, 'Спасибо, заявка принята.', true);
        form.reset();
        return;
      }

      /* 2. Капча-пример */
      if (cap && parseInt(cap.input.value, 10) !== cap.answer) {
        say(form, 'Проверьте ответ в примере — похоже, посчиталось неверно.', false);
        cap.input.focus();
        return;
      }

      /* 3. Согласие на обработку персональных данных.
            Галочка не предзаполнена, ставит её человек (требования, п. 2.1). */
      var agree = form.elements.agree;
      if (!agree || !agree.checked) {
        say(form, 'Без согласия на обработку персональных данных отправить заявку нельзя.', false);
        return;
      }

      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }

      /* 4. Тело запроса. Всё уходит методом POST, в теле.
            Ни имя, ни телефон, ни почта не попадают в адресную строку. */
      var fd = new FormData(form);
      var payload = {
        name:         (fd.get('name')    || '').toString().trim(),
        country_code: (fd.get('country_code') || '').toString().trim(),
        phone:        (fd.get('phone')   || '').toString().trim(),
        channel:      (fd.get('channel') || 'Other').toString(),
        comment:      (fd.get('comment') || '').toString().trim(),
        agree:        true,
        source:       form.getAttribute('data-source') || 'site',
        source_name:  form.getAttribute('data-source-name') || 'Сайт wayofadragon.com',
        page_url:     location.origin + location.pathname,
        lang:         'ru'
      };
      Object.assign(payload, attribution());

      if (!CFG.leadEndpoint) {
        say(form, 'Отправка заявок с сайта ещё не подключена. Напишите нам в Telegram ' +
                  'или позвоните по телефону из раздела «Контакты» — ответим сразу.', false);
        return;
      }

      sending = true;
      if (btn) { btn.disabled = true; }
      say(form, 'Отправляем…', true);

      fetch(CFG.leadEndpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
        .then(function (r) { return r.json().catch(function () { return {}; }); })
        .then(function (data) {
          if (data && data.ok) {
            submitted = true;
            say(form, payload.source === 'price_list'
              ? 'Спасибо! Менеджер пришлёт прайс-лист в рабочее время туда, куда вы выбрали.'
              : 'Заявка принята. Мы свяжемся с вами в рабочее время.', true);
            form.reset();
            if (cap) { cap = mountCaptcha(form); }
            if (btn) { btn.hidden = true; }
            if (document.body.classList.contains('page-admission')) {
              var successBox = $('.form__msg', form);
              if (successBox) {
                successBox.classList.add('form__msg--success');
                form.insertBefore(successBox, form.firstChild);
                successBox.setAttribute('tabindex', '-1');
                successBox.focus();
              }
            }
            /* Цель засчитывается только когда приёмник подтвердил приём
               заявки, а не по факту нажатия кнопки. Иначе в отчёт попадут
               неудачные отправки. */
            track(GOALS.lead || 'zayavka', { form: payload.source });
          } else {
            say(form, 'Не получилось отправить. Напишите нам в Telegram — так быстрее.', false);
          }
        })
        .catch(function () {
          say(form, 'Сеть не отвечает. Напишите нам в Telegram — так быстрее.', false);
        })
        .then(function () {
          sending = false;
          if (btn && !submitted) { btn.disabled = false; }
        });
    });
  });

  /* Если файл QR почему-то не выложен, прячем рамку целиком:
     лучше одна кнопка, чем значок битой картинки. */

  $$('.tg__qr img').forEach(function (img) {
    img.addEventListener('error', function () {
      var fig = img.closest('.tg__qr');
      if (fig) { fig.hidden = true; }
    });
  });

  /* ------------------------------------------------------- уведомление cookie */

  var cookieBar = $('.cookie');
  if (cookieBar) {
    if (!getCookie('wod_cookie_choice')) {
      cookieBar.classList.add('is-open');
    }
    $$('[data-cookie]', cookieBar).forEach(function (b) {
      b.addEventListener('click', function () {
        setCookie('wod_cookie_choice', b.getAttribute('data-cookie'), 365);
        cookieBar.classList.remove('is-open');
      });
    });
  }

  /* ------------------------------------------------- лента отзывов
     Один отзыв на экран. Стрелки листают, счётчик показывает позицию.
     Прокрутка пальцем и колесом работает сама — это обычный overflow. */

  $$('.slider').forEach(function (slider) {
    var rail = $('.quotes', slider);
    if (!rail) { return; }

    var slides  = $$(':scope > *', rail);
    var prev    = $('[data-slide="prev"]', slider);
    var next    = $('[data-slide="next"]', slider);
    var current = $('[data-slide-current]', slider);
    var total   = $('[data-slide-total]', slider);
    if (total) { total.textContent = slides.length; }

    var smooth = !window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    function indexOfNearest() {
      var mid = rail.scrollLeft + rail.clientWidth / 2;
      var best = 0, bestDist = Infinity;
      slides.forEach(function (el, i) {
        var c = el.offsetLeft + el.offsetWidth / 2 - rail.offsetLeft;
        var d = Math.abs(c - mid);
        if (d < bestDist) { bestDist = d; best = i; }
      });
      return best;
    }

    function sync() {
      var i = indexOfNearest();
      if (current) { current.textContent = i + 1; }
      if (prev) { prev.disabled = rail.scrollLeft <= 2; }
      if (next) { next.disabled = rail.scrollLeft >= rail.scrollWidth - rail.clientWidth - 2; }
    }

    function go(step) {
      var i = Math.min(slides.length - 1, Math.max(0, indexOfNearest() + step));
      slides[i].scrollIntoView({
        behavior: smooth ? 'smooth' : 'auto',
        inline: 'center',
        block: 'nearest'
      });
      /* счётчик не ждём от события scroll: оно может прийти с задержкой */
      setTimeout(sync, 500);
    }

    if (prev) { prev.addEventListener('click', function () { go(-1); }); }
    if (next) { next.addEventListener('click', function () { go(1); }); }

    rail.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
      if (e.key === 'ArrowLeft')  { e.preventDefault(); go(-1); }
    });

    /* Счётчик обновляем по таймеру, а не через requestAnimationFrame:
       в фоновой вкладке кадры не выдаются и цифра зависала бы. */
    var tick = null;
    rail.addEventListener('scroll', function () {
      if (tick) { return; }
      tick = setTimeout(function () { tick = null; sync(); }, 80);
    }, { passive: true });

    window.addEventListener('resize', sync);
    sync();
  });

  /* ------------------------------------------- подсветка активного раздела */

  var navLinks = $$('.nav a[href^="#"]');
  var sections = navLinks.map(function (a) {
    return document.getElementById(a.getAttribute('href').slice(1));
  }).filter(Boolean);

  if (sections.length && 'IntersectionObserver' in window) {
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) { return; }
        navLinks.forEach(function (a) {
          a.setAttribute('aria-current',
            a.getAttribute('href') === '#' + en.target.id ? 'true' : 'false');
        });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach(function (s) { so.observe(s); });
  }
}());
