# -*- coding: utf-8 -*-
"""Подвал, модалки, плавающие кнопки и cookie — вторая половина оболочки."""
from shell import WA, TG, MAX, TG_CHANNEL, attr

def foot(page_name, jsonld=""):
    ld = ("\n<script type=\"application/ld+json\">\n%s\n</script>\n" % jsonld) if jsonld else ""
    return """
</main>

<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <div>
        <h3>Путь дракона</h3>
        <p>Бизнес с Китаем — от идеи до реализации. Сервис для предпринимателей, работающих с Китаем.</p>
        <p><a href="mailto:info@wayofadragon.com">info@wayofadragon.com</a><br>
           <a href="tel:+79092293889">+7 (909) 229-38-89</a><br>
           <a href="tel:+79606430816">+7 (960) 643-08-16</a></p>
        <p>🌍 Для клиентов из других стран:<br>
           <a href="mailto:infoglobal@wayofadragon.com">infoglobal@wayofadragon.com</a></p>
        <div class="socials">
          <a href="%(tgch)s" target="_blank" rel="noopener" aria-label="Telegram-канал «Путь дракона»">
            <svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 4L3 11l5 2 2 6 3-4 5 4 3-15z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>
          </a>
          <a href="https://vk.com/dragonway24" target="_blank" rel="noopener" aria-label="Сообщество во ВКонтакте">
            <svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h3c.4 3.4 2 6 4 6V8h3v4c1.6-.4 2.8-2 3.2-4H20c-.5 2.6-2 4.6-3.6 5.6 1.8.9 3.1 2.6 3.6 4.4h-3c-.6-1.8-2-3.2-3-3.4V18h-1.2C8.7 18 5 14.6 4 8z" fill="currentColor"/></svg>
          </a>
          <a href="https://www.instagram.com/dragonway?igsh=b3drdGRjcjkyZzJm" target="_blank" rel="noopener" aria-label="Instagram «Путь дракона»">
            <svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="5" fill="none" stroke="currentColor" stroke-width="1.7"/><circle cx="12" cy="12" r="3.6" fill="none" stroke="currentColor" stroke-width="1.7"/><circle cx="17" cy="7" r="1.2" fill="currentColor"/></svg><span class="socials__mark" aria-hidden="true">*</span>
          </a>
          <a href="https://m.youtube.com/@olegchina" target="_blank" rel="noopener" aria-label="Канал на YouTube">
            <svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="4" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M11 9.5l4 2.5-4 2.5z" fill="currentColor"/></svg>
          </a>
        </div>
        <p class="social-note">* Суд признал экстремистской и запретил в России деятельность корпорации по реализации социальных сетей</p>
      </div>

      <div>
        <h3>Реквизиты</h3>
        <p><strong>Общество с ограниченной ответственностью «Путь дракона»</strong><br>
          ИНН 7708428170<br>
          ОГРН 1237700901261</p>
        <p>Россия, г. Улан-Удэ, ул. Коммунистическая, д. 22 , офис 28А</p>
        <p>ООО "Путь Дракона" — туроператор, включённый в Единый федеральный реестр туроператоров (выездной туризм), реестровый номер В031-00161-00/05531183</p>
      </div>

      <div>
        <h3>Официальные партнёры по организации мероприятий</h3>
        <p><strong>Кыргызстан, г. Бишкек</strong><br>
          125/1 Toktogul Street<br>
          ОсОО "Путь дракона КГ"<br>
          Регистрационный номер 325661-3301-ООО | ИНН 01702202610190 | ОКПО 34672484</p>
        <p><strong>Hong Kong, China</strong><br>
          Commercial Centre, 458–468, Hennessy Road, Causeway Bay<br>
          BESTOUR LIMITED<br>
          <a href="tel:+8613418977845">+86 13418977845</a></p>
      </div>
    </div>

    <div class="legal">
      <div class="legal__row">
        <a href="/privacy-policy">Политика конфиденциальности</a>
        <a href="/#uslugi">Услуги</a>
        <a href="/#cont">Контакты</a>
      </div>
      <div class="legal__row">
        <span>© 2026 «Путь дракона». Все права защищены.</span>
      </div>
    </div>
  </div>
</footer>

<div class="float">
  <a class="float__wa" href="%(wa)s" target="_blank" rel="noopener" aria-label="Написать в WhatsApp">
    <svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 11.8a8 8 0 0 1-11.9 7L4 20l1.3-3.9A8 8 0 1 1 20 11.8z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M9 8.6c.3-.1.6 0 .8.3l.7 1.2c.1.3.1.6-.1.8l-.4.5c.4.8 1 1.4 1.8 1.8l.5-.4c.2-.2.5-.2.8-.1l1.2.7c.3.2.4.5.3.8-.2.7-.9 1.2-1.7 1.1-2.4-.3-4.3-2.2-4.6-4.6-.1-.8.4-1.5 1.1-1.7z" fill="currentColor"/></svg>
  </a>
  <a class="float__tg" href="%(tg)s" target="_blank" rel="noopener" aria-label="Написать в Telegram">
    <svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 4L3 11l5 2 2 6 3-4 5 4 3-15z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>
  </a>
  <a class="float__max" href="%(mx)s" target="_blank" rel="noopener" aria-label="Написать в Max">MAX</a>
</div>

<div class="modal" id="modal-price" role="dialog" aria-modal="true" aria-labelledby="modal-price-t" aria-hidden="true">
  <div class="modal__box">
    <div class="modal__head">
      <h2 id="modal-price-t">Скачать прайс-лист услуг компании</h2>
      <button class="modal__close" type="button" aria-label="Закрыть">×</button>
    </div>
    <p class="modal__note">Пришлём прайс-лист и ответим на вопросы по услугам.</p>

    <form class="form" method="post" data-lead data-source="price_list" data-source-name="Скачать прайс-лист — %(page)s" novalidate>
      <div class="field">
        <label for="p-name">Имя <span class="req">*</span></label>
        <input class="input" id="p-name" name="name" type="text" required minlength="2" maxlength="60" autocomplete="name" pattern="[^0-9&lt;&gt;\{\}\[\]@]{2,60}" title="Имя без цифр и символов &lt; &gt; { } [ ] @">
      </div>
      <div class="field">
        <label for="p-phone">Телефон <span class="req">*</span></label>
        <div class="phone-row">
          <input class="input" id="p-code" name="country_code" type="text" required pattern="\\+[0-9]{1,4}" value="+7" aria-label="Код страны">
          <input class="input" id="p-phone" name="phone" type="tel" required minlength="5" maxlength="25" autocomplete="tel" pattern="[0-9 \(\)\-]{5,25}" title="Только цифры, пробелы, скобки и тире">
        </div>
      </div>
      <div class="field">
        <label for="p-channel">Куда прислать прайс-лист <span class="req">*</span></label>
        <select class="select input" id="p-channel" name="channel" required>
          <option value="" selected disabled>Выберите способ связи</option>
          <option value="WhatsApp">WhatsApp</option>
          <option value="Telegram">Telegram</option>
          <option value="MAX">MAX</option>
          <option value="Phone">Позвонить</option>
        </select>
      </div>
      <div class="field" data-captcha></div>
      <div class="hp" aria-hidden="true">
        <label for="p-website">Не заполняйте это поле</label>
        <input id="p-website" name="website" type="text" tabindex="-1" autocomplete="off">
      </div>
      <label class="check">
        <input type="checkbox" name="agree" value="1" required>
        <span>Даю согласие на обработку персональных данных и принимаю
          <a href="/privacy-policy">политику конфиденциальности</a></span>
      </label>
      <button class="btn btn--primary btn--block" type="submit">Получить прайс-лист</button>
      <p class="form__msg" role="status" aria-live="polite"></p>
    </form>
  </div>
</div>

<div class="modal" id="modal-lead" role="dialog" aria-modal="true" aria-labelledby="modal-lead-t" aria-hidden="true">
  <div class="modal__box">
    <div class="modal__head">
      <h2 id="modal-lead-t">Оставить заявку</h2>
      <button class="modal__close" type="button" aria-label="Закрыть">×</button>
    </div>
    <p class="modal__note">Оставьте контакты — специалист свяжется с вами в рабочее время.</p>

    <form class="form" method="post" data-lead data-source="service_form" data-source-name="Заявка по услуге" novalidate>
      <div class="field">
        <label for="l-name">Имя <span class="req">*</span></label>
        <input class="input" id="l-name" name="name" type="text" required minlength="2" maxlength="60" autocomplete="name" pattern="[^0-9&lt;&gt;\{\}\[\]@]{2,60}" title="Имя без цифр и символов &lt; &gt; { } [ ] @">
      </div>
      <div class="field">
        <label for="l-phone">Телефон <span class="req">*</span></label>
        <div class="phone-row">
          <input class="input" id="l-code" name="country_code" type="text" required pattern="\\+[0-9]{1,4}" value="+7" aria-label="Код страны">
          <input class="input" id="l-phone" name="phone" type="tel" required minlength="5" maxlength="25" autocomplete="tel" pattern="[0-9 \(\)\-]{5,25}" title="Только цифры, пробелы, скобки и тире">
        </div>
      </div>
      <div class="field">
        <label for="l-channel">Удобный способ связи <span class="req">*</span></label>
        <select class="select input" id="l-channel" name="channel" required>
          <option value="" selected disabled>Выберите способ связи</option>
          <option value="WhatsApp">WhatsApp</option>
          <option value="Telegram">Telegram</option>
          <option value="MAX">MAX</option>
          <option value="Phone">Позвонить</option>
        </select>
      </div>
      <div class="field">
        <label for="l-comment">Сообщение</label>
        <textarea class="textarea" id="l-comment" name="comment" maxlength="2000"></textarea>
      </div>
      <div class="field" data-captcha></div>
      <div class="hp" aria-hidden="true">
        <label for="l-website">Не заполняйте это поле</label>
        <input id="l-website" name="website" type="text" tabindex="-1" autocomplete="off">
      </div>
      <label class="check">
        <input type="checkbox" name="agree" value="1" required>
        <span>Даю согласие на обработку персональных данных и принимаю
          <a href="/privacy-policy">политику конфиденциальности</a></span>
      </label>
      <button class="btn btn--primary btn--block" type="submit">Отправить!</button>
      <p class="form__msg" role="status" aria-live="polite"></p>
    </form>
  </div>
</div>

<div class="cookie" role="region" aria-label="Уведомление об использовании cookie">
  <p>Данный сайт использует Cookie. Используя наш сайт, вы даёте согласие на обработку файлов cookie и пользовательских данных.
    <a href="/privacy-policy">Больше информации</a></p>
  <div class="cookie__actions">
    <button class="btn btn--sm btn--ghost" type="button" data-cookie="essential">Только необходимые</button>
    <button class="btn btn--sm btn--primary" type="button" data-cookie="all">Принять</button>
  </div>
</div>
%(ld)s
<script src="/assets/config.js"></script>
<script src="/assets/metrika.js" defer></script>
<script src="/assets/app.js" defer></script>
<script src="/assets/chat.js" defer></script>
<noscript><div><img src="https://mc.yandex.ru/watch/94556308" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<noscript><div><img src="https://mc.yandex.ru/watch/93124591" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
</body>
</html>
""" % {"page": attr(page_name), "wa": WA, "tg": TG, "mx": MAX, "tgch": TG_CHANNEL, "ld": ld}
