/* ==========================================================================
   Онлайн-консультант «Лиза»
   Тот же сервис, что на wayofadragon.global: POST /chat, GET /history,
   POST /new. Ключей и паролей здесь нет. Cookie сервиса живёт на домене
   wayofadragon.global и сюда не доходит, поэтому сервис отдаёт номер
   разговора (session_token), а виджет хранит его в localStorage и шлёт
   заголовком X-Liza-Session — так Лиза помнит разговор между сообщениями
   (как на olegochina.global). Правка 04.12.2026.

   Пока в assets/config.js не задан chatEndpoint, виджет не появляется вовсе.
   ========================================================================== */
(function () {
  'use strict';

  var CFG = window.SITE_CONFIG || {};
  var API = CFG.chatEndpoint || '';
  if (!API) { return; }

  var ПАУЗА = 12000;          /* когда показать приглашение, мс */
  var МОЛЧАТЬ_ДНЕЙ = 3;       /* как долго не звать снова, если закрыли */
  var НАШИ = /^https:\/\/(www\.)?(wayofadragon\.(com|global)|t\.me)\//;
  var АДРЕС = /https?:\/\/[^\s<>"'\])]+/g;

  /* Демонстрация: chatEndpoint === 'demo'. Виджет отвечает заготовками,
     наружу ничего не уходит. Нужен, чтобы показать вид и поведение до того,
     как домен добавят в белый список сервиса. В панели висит заметная плашка,
     так что незаметно в бой такой режим не уедет. */
  var ДЕМО = API === 'demo';

  /* Номер разговора для сайтов вне домена wayofadragon.global */
  var КЛЮЧ_СЕССИИ = 'wodLizaSession';

  function заголовки(доп) {
    var h = { 'X-Liza-Widget': '1' };
    var t = память(КЛЮЧ_СЕССИИ);
    if (t) { h['X-Liza-Session'] = t; }
    if (доп) { for (var k in доп) { h[k] = доп[k]; } }
    return h;
  }

  function запомнитьСессию(j) {
    if (j && typeof j.session_token === 'string' && j.session_token) {
      память(КЛЮЧ_СЕССИИ, j.session_token);
    }
  }

  var ждём = false, историяЗагружена = false, подсказкаДана = false;

  /* ------------------------------------------------------------ разметка */

  var wrap = document.createElement('div');
  wrap.innerHTML =
    '<button class="chat-fab" type="button" aria-label="Открыть чат с консультантом" aria-expanded="false">' +
      '<span class="chat-fab__ava" aria-hidden="true">Л</span>' +
      '<svg class="chat-fab__x" width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">' +
        '<path d="M5 5l10 10M15 5L5 15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>' +
    '</button>' +
    '<div class="chat-hint" hidden>' +
      '<button class="chat-hint__x" type="button" aria-label="Скрыть приглашение">×</button>' +
      '<p class="chat-hint__text"></p>' +
    '</div>' +
    '<section class="chat-panel" role="dialog" aria-modal="false" aria-label="Чат с консультантом" hidden>' +
      '<header class="chat-head">' +
        '<span class="chat-head__ava" aria-hidden="true">Л</span>' +
        '<span class="chat-head__who">' +
          '<b>Лиза</b>' +
          '<i><span class="chat-head__dot" aria-hidden="true"></span>ИИ-консультант · на связи</i>' +
        '</span>' +
        '<button class="chat-head__btn chat-restart" type="button" aria-label="Начать разговор заново" title="Начать заново">' +
          '<svg width="17" height="17" viewBox="0 0 20 20" aria-hidden="true"><path d="M16 10a6 6 0 1 1-1.8-4.3M16 3v3h-3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>' +
        '</button>' +
        '<button class="chat-head__btn chat-close" type="button" aria-label="Закрыть чат">' +
          '<svg width="17" height="17" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></svg>' +
        '</button>' +
      '</header>' +
      '<p class="chat-demo" hidden>Демонстрационный режим: ответы заготовлены, сервис ещё не подключён.</p>' +
      '<div class="chat-body" role="log" aria-live="polite"></div>' +
      '<div class="chat-chips" hidden></div>' +
      '<form class="chat-form">' +
        '<label class="sr-only" for="chatInput">Сообщение</label>' +
        '<textarea class="chat-input" id="chatInput" rows="1" maxlength="2000" placeholder="Напишите вопрос…"></textarea>' +
        '<input class="chat-hp" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">' +
        '<button class="chat-send" type="submit" aria-label="Отправить">' +
          '<svg width="19" height="19" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 21l21-9L2 3v7l15 2-15 2z" fill="currentColor"/></svg>' +
        '</button>' +
      '</form>' +
      '<p class="chat-disc">Лиза — ИИ-консультант. Отвечает автоматически, менеджер подключается отдельно по вашему контакту.</p>' +
    '</section>';
  document.body.appendChild(wrap);
  document.body.classList.add('has-chat');

  var fab     = wrap.querySelector('.chat-fab');
  var panel   = wrap.querySelector('.chat-panel');
  var body    = wrap.querySelector('.chat-body');
  var form    = wrap.querySelector('.chat-form');
  var input   = wrap.querySelector('.chat-input');
  var send    = wrap.querySelector('.chat-send');
  var hp      = wrap.querySelector('.chat-hp');
  var chips   = wrap.querySelector('.chat-chips');
  var demoBar = wrap.querySelector('.chat-demo');
  if (ДЕМО && demoBar) { demoBar.hidden = false; }
  var hint    = wrap.querySelector('.chat-hint');
  var hintTxt = wrap.querySelector('.chat-hint__text');

  /* ------------------------------------------------------------ мелочи */

  function память(k, v) {
    try { return v === undefined ? localStorage.getItem(k) : localStorage.setItem(k, v); }
    catch (e) { return null; }
  }

  function вниз() { body.scrollTop = body.scrollHeight; }

  /* Текст кладём кусками: обычное — текстом, наши адреса — ссылками.
     Разметку из ответа не вставляем никогда. */
  function вставить(el, текст) {
    var i = 0, m;
    АДРЕС.lastIndex = 0;
    while ((m = АДРЕС.exec(текст))) {
      if (m.index > i) { el.appendChild(document.createTextNode(текст.slice(i, m.index))); }
      if (НАШИ.test(m[0])) {
        var a = document.createElement('a');
        a.href = m[0]; a.textContent = m[0];
        a.target = '_blank'; a.rel = 'noopener';
        el.appendChild(a);
      } else {
        el.appendChild(document.createTextNode(m[0]));
      }
      i = m.index + m[0].length;
    }
    if (i < текст.length) { el.appendChild(document.createTextNode(текст.slice(i))); }
  }

  function пузырь(кто, текст) {
    var d = document.createElement('div');
    d.className = 'chat-msg chat-msg--' + кто;
    вставить(d, текст);
    body.appendChild(d);
    вниз();
    return d;
  }

  function ошибка(текст) {
    var d = пузырь('system', текст);
    d.setAttribute('role', 'alert');
  }

  function печатает(вкл) {
    var t = body.querySelector('.chat-typing');
    if (вкл && !t) {
      t = document.createElement('div');
      t.className = 'chat-typing';
      t.innerHTML = '<span></span><span></span><span></span>';
      body.appendChild(t); вниз();
    } else if (!вкл && t) {
      t.remove();
    }
  }

  function материалы(список) {
    if (!список || !список.length) { return; }
    var box = document.createElement('div');
    box.className = 'chat-mats';
    список.forEach(function (m) {
      if (!m || !m.page || !НАШИ.test(m.page)) { return; }   /* чужие адреса не показываем */
      var a = document.createElement('a');
      a.href = m.page; a.target = '_blank'; a.rel = 'noopener';
      a.textContent = m.title || m.page;
      box.appendChild(a);
    });
    if (box.children.length) { body.appendChild(box); вниз(); }
  }

  function метки() {
    var o = {}, q = new URLSearchParams(location.search);
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid'].forEach(function (k) {
      var c = '';
      try {
        var m = document.cookie.match('(^|;)\\s*wod_' + k + '\\s*=\\s*([^;]+)');
        c = m ? decodeURIComponent(m[2]) : '';
      } catch (e) {}
      o[k] = c || q.get(k) || '';
    });
    return o;
  }

  function событие(имя) {
    try {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({ event: имя });
    } catch (e) {}
  }

  /* ------------------------------------------------------------ подсказки */

  var ПОДСКАЗКИ = [
    'Сколько стоит тур на Кантонскую выставку?',
    'Нужен гид-переводчик в Гуанчжоу',
    'Как открыть компанию в Китае?'
  ];

  function показатьЧипы() {
    if (chips.children.length) { chips.hidden = false; return; }
    ПОДСКАЗКИ.forEach(function (t) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = t;
      b.addEventListener('click', function () { chips.hidden = true; отправить(t); });
      chips.appendChild(b);
    });
    chips.hidden = false;
  }

  function приветствие() {
    if (подсказкаДана) { return; }
    подсказкаДана = true;
    пузырь('bot', 'Меня зовут Лиза, 24/7 отвечу на вопросы по услугам и турам в Китай, Корею и на Филиппины.');
    показатьЧипы();
  }

  /* ------------------------------------------------------------ сеть */

  function историю() {
    if (историяЗагружена) { return; }
    историяЗагружена = true;
    if (ДЕМО) { приветствие(); return; }
    fetch(API + '/history', { credentials: 'include', headers: заголовки() })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        запомнитьСессию(j);
        if (j && j.ok && j.messages && j.messages.length) {
          подсказкаДана = true;                       /* разговор уже шёл */
          j.messages.forEach(function (m) {
            пузырь(m.role === 'user' ? 'me' : 'bot', m.text);
          });
          return;
        }
        приветствие();
      })
      .catch(function () { приветствие(); });
  }

  function отправить(текст) {
    if (ждём || !текст.trim()) { return; }

    /* ловушка для ботов: поле скрыто и табом недоступно */
    if (hp.value.trim() !== '') { return; }

    пузырь('me', текст);
    chips.hidden = true;
    ждём = true; send.disabled = true; печатает(true);

    if (ДЕМО) {
      setTimeout(function () {
        печатает(false); ждём = false; send.disabled = false;
        пузырь('bot', демоОтвет(текст));
        материалы([
          { title: 'Тур на Кантонскую выставку', page: 'https://wayofadragon.com/tur-na-kantonskuyu-vystavku' },
          { title: 'Гиды-переводчики в Китае', page: 'https://wayofadragon.com/gidy-i-perevodchiki-v-kitae' }
        ]);
        input.focus();
      }, 900);
      return;
    }

    var тело = Object.assign({
      message: текст,
      client_message_id: String(Date.now()) + Math.random().toString(36).slice(2, 8),
      page_url: location.origin + location.pathname,
      service_id: '',
      button: 'widget_fab',
      lang: 'ru',
      website: hp.value
    }, метки());

    fetch(API + '/chat', {
      method: 'POST',
      credentials: 'include',
      headers: заголовки({ 'Content-Type': 'application/json' }),
      body: JSON.stringify(тело)
    })
      .then(function (r) {
        return r.json()
          .then(function (j) { запомнитьСессию(j); return { код: r.status, тело: j }; })
          .catch(function () { return { код: r.status, тело: null }; });
      })
      .then(function (res) {
        var j = res.тело || {};
        if (res.код === 200 && j.ok) {
          if (j.duplicate) { return; }
          if (j.reply) { пузырь('bot', j.reply); }
          материалы(j.materials);
          return;
        }
        if (res.код === 429) {
          ошибка('Слишком много сообщений, подождите минуту.');
          return;
        }
        if (res.код === 400 && j.error === 'too_long') {
          ошибка('Сообщение слишком длинное — сократите, пожалуйста.');
          return;
        }
        ошибка(j.reply || 'Не получилось отправить. Напишите нам в Telegram — так быстрее.');
      })
      .catch(function () {
        ошибка('Сеть не отвечает. Напишите нам в Telegram — так быстрее.');
      })
      .then(function () {
        печатает(false); ждём = false; send.disabled = false; input.focus();
      });
  }

  function демоОтвет(вопрос) {
    var q = (вопрос || '').toLowerCase();
    if (q.indexOf('кантон') >= 0 || q.indexOf('стоит') >= 0 || q.indexOf('цена') >= 0) {
      return 'Тур на Кантонскую выставку идёт тремя потоками с 13 октября по 4 ноября 2026. '
           + 'В стоимость входит отель Sheraton с завтраками, обучение, гиды на выставке '
           + 'и трансферы. Точную цену пришлёт менеджер — оставьте телефон, и мы свяжемся.';
    }
    if (q.indexOf('гид') >= 0 || q.indexOf('перевод') >= 0) {
      return 'Да, подберём штатного гида-переводчика в Гуанчжоу или другом городе. '
           + 'Напишите даты и тему переговоров — предложим специалиста под вашу нишу.';
    }
    if (q.indexOf('компан') >= 0 || q.indexOf('гонконг') >= 0 || q.indexOf('регистрац') >= 0) {
      return 'Открываем компании в Китае и Гонконге под ключ: подбираем структуру, '
           + 'регистрируем, помогаем с банковским счётом и ведём бухгалтерию дальше.';
    }
    return 'Принято. Это демонстрационный ответ — настоящий консультант подключится, '
         + 'когда сервис разрешит работу с этого домена. Пока можно посмотреть, '
         + 'как выглядит переписка.';
  }

  /* ------------------------------------------------------------ открытие */

  function открыть() {
    panel.hidden = false;
    fab.setAttribute('aria-expanded', 'true');
    document.body.classList.add('chat-open');
    спрятатьПриглашение(false);
    историю();
    setTimeout(function () { input.focus(); }, 60);
    событие('chat_open');
  }

  function закрыть() {
    panel.hidden = true;
    fab.setAttribute('aria-expanded', 'false');
    document.body.classList.remove('chat-open');
  }

  function спрятатьПриглашение(запомнить) {
    hint.hidden = true;
    if (запомнить) { память('wodChatHintMuted', String(Date.now())); }
  }

  function пригласить() {
    if (!panel.hidden) { return; }
    var было = parseInt(память('wodChatHintMuted') || '0', 10);
    if (было && Date.now() - было < МОЛЧАТЬ_ДНЕЙ * 864e5) { return; }
    hintTxt.textContent = 'Здравствуйте! Подскажу по турам и услугам в Китае — спрашивайте.';
    hint.hidden = false;
  }

  /* ------------------------------------------------------------ события */

  fab.addEventListener('click', function () {
    if (panel.hidden) { открыть(); } else { закрыть(); }
  });
  wrap.querySelector('.chat-close').addEventListener('click', закрыть);

  wrap.querySelector('.chat-restart').addEventListener('click', function () {
    if (ждём) { return; }
    fetch(API + '/new', {
      method: 'POST', credentials: 'include',
      headers: заголовки({ 'Content-Type': 'application/json' }),
      body: '{}'
    })
      .then(function (r) { return r.json().catch(function () { return null; }); })
      .then(function (j) {
        запомнитьСессию(j);
        body.innerHTML = '';
        подсказкаДана = false;
        приветствие();
      })
      .catch(function () { ошибка('Не получилось начать заново.'); });
  });

  hint.addEventListener('click', function (e) {
    if (e.target.closest('.chat-hint__x')) { спрятатьПриглашение(true); return; }
    открыть();
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var t = input.value;
    input.value = '';
    input.style.height = 'auto';
    отправить(t);
  });

  input.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); form.requestSubmit(); }
  });

  input.addEventListener('input', function () {
    input.style.height = 'auto';
    input.style.height = Math.min(input.scrollHeight, 120) + 'px';
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !panel.hidden) { закрыть(); }
  });

  setTimeout(пригласить, ПАУЗА);
}());
