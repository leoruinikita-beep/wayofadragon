(function () {
  'use strict';

  var modal = document.getElementById('modal-ua-quiz');
  if (!modal) { return; }

  var CFG = window.SITE_CONFIG || {};
  var form = document.getElementById('ua-quiz-form');
  var stepHost = modal.querySelector('[data-quiz-step]');
  var errorBox = modal.querySelector('[data-quiz-error]');
  var backButton = modal.querySelector('[data-quiz-back]');
  var nextButton = modal.querySelector('[data-quiz-next]');
  var progressText = modal.querySelector('[data-quiz-progress]');
  var progressBar = modal.querySelector('[data-quiz-bar]');
  var progressTrack = modal.querySelector('[data-quiz-track]');
  var topBar = modal.querySelector('[data-quiz-top]');
  var successBox = modal.querySelector('[data-quiz-success]');
  var successClose = modal.querySelector('.ua-quiz__success-close');
  var current = 0;
  var sending = false;
  var submitted = false;
  var codeTouched = false;
  var answers = {};

  var COMMON = ['Азербайджан', 'Армения', 'Беларусь', 'Грузия', 'Казахстан',
    'Кыргызстан', 'Молдова', 'Монголия', 'Россия', 'Таджикистан',
    'Туркменистан', 'Узбекистан', 'Украина'];
  var COUNTRIES = [
    ['Азербайджан', '+994'], ['Армения', '+374'], ['Беларусь', '+375'],
    ['Грузия', '+995'], ['Казахстан', '+7'], ['Кыргызстан', '+996'],
    ['Молдова', '+373'], ['Монголия', '+976'], ['Россия', '+7'],
    ['Таджикистан', '+992'], ['Туркменистан', '+993'], ['Узбекистан', '+998'],
    ['Украина', '+380'], ['Австралия', '+61'], ['Австрия', '+43'],
    ['Албания', '+355'], ['Алжир', '+213'], ['Ангола', '+244'],
    ['Андорра', '+376'], ['Аргентина', '+54'], ['Афганистан', '+93'],
    ['Багамы', '+1242'], ['Бангладеш', '+880'], ['Барбадос', '+1246'],
    ['Бахрейн', '+973'], ['Белиз', '+501'], ['Бельгия', '+32'],
    ['Бенин', '+229'], ['Болгария', '+359'], ['Боливия', '+591'],
    ['Босния и Герцеговина', '+387'], ['Ботсвана', '+267'], ['Бразилия', '+55'],
    ['Бруней', '+673'], ['Буркина-Фасо', '+226'], ['Бурунди', '+257'],
    ['Бутан', '+975'], ['Вануату', '+678'], ['Ватикан', '+39'],
    ['Великобритания', '+44'], ['Венгрия', '+36'], ['Венесуэла', '+58'],
    ['Вьетнам', '+84'], ['Габон', '+241'], ['Гаити', '+509'],
    ['Гайана', '+592'], ['Гамбия', '+220'], ['Гана', '+233'],
    ['Гватемала', '+502'], ['Гвинея', '+224'], ['Гвинея-Бисау', '+245'],
    ['Германия', '+49'], ['Гондурас', '+504'], ['Гренада', '+1473'],
    ['Греция', '+30'], ['Дания', '+45'], ['Джибути', '+253'],
    ['Доминика', '+1767'], ['Доминиканская Республика', '+1809'], ['Египет', '+20'],
    ['Замбия', '+260'], ['Зимбабве', '+263'], ['Израиль', '+972'],
    ['Индия', '+91'], ['Индонезия', '+62'], ['Иордания', '+962'],
    ['Ирак', '+964'], ['Иран', '+98'], ['Ирландия', '+353'],
    ['Исландия', '+354'], ['Испания', '+34'], ['Италия', '+39'],
    ['Йемен', '+967'], ['Кабо-Верде', '+238'], ['Камбоджа', '+855'],
    ['Камерун', '+237'], ['Канада', '+1'], ['Катар', '+974'],
    ['Кения', '+254'], ['Кипр', '+357'], ['Китай', '+86'],
    ['Колумбия', '+57'], ['Коморы', '+269'], ['Конго', '+242'],
    ['Демократическая Республика Конго', '+243'], ['Косово', '+383'],
    ['Коста-Рика', '+506'], ['Кот-д’Ивуар', '+225'], ['Куба', '+53'],
    ['Кувейт', '+965'], ['Лаос', '+856'], ['Латвия', '+371'],
    ['Лесото', '+266'], ['Либерия', '+231'], ['Ливан', '+961'],
    ['Ливия', '+218'], ['Литва', '+370'], ['Лихтенштейн', '+423'],
    ['Люксембург', '+352'], ['Маврикий', '+230'], ['Мавритания', '+222'],
    ['Мадагаскар', '+261'], ['Малави', '+265'], ['Малайзия', '+60'],
    ['Мали', '+223'], ['Мальдивы', '+960'], ['Мальта', '+356'],
    ['Марокко', '+212'], ['Маршалловы Острова', '+692'], ['Мексика', '+52'],
    ['Мозамбик', '+258'], ['Мьянма', '+95'], ['Намибия', '+264'],
    ['Науру', '+674'], ['Непал', '+977'], ['Нигер', '+227'],
    ['Нигерия', '+234'], ['Нидерланды', '+31'], ['Никарагуа', '+505'],
    ['Новая Зеландия', '+64'], ['Норвегия', '+47'],
    ['Объединённые Арабские Эмираты', '+971'], ['Оман', '+968'],
    ['Пакистан', '+92'], ['Палау', '+680'], ['Палестина', '+970'],
    ['Панама', '+507'], ['Папуа — Новая Гвинея', '+675'], ['Парагвай', '+595'],
    ['Перу', '+51'], ['Польша', '+48'], ['Португалия', '+351'],
    ['Руанда', '+250'], ['Румыния', '+40'], ['Сальвадор', '+503'],
    ['Самоа', '+685'], ['Сан-Марино', '+378'], ['Сан-Томе и Принсипи', '+239'],
    ['Саудовская Аравия', '+966'], ['Северная Македония', '+389'],
    ['Сейшельские Острова', '+248'], ['Сенегал', '+221'],
    ['Сент-Винсент и Гренадины', '+1784'], ['Сент-Китс и Невис', '+1869'],
    ['Сент-Люсия', '+1758'], ['Сербия', '+381'], ['Сингапур', '+65'],
    ['Сирия', '+963'], ['Словакия', '+421'], ['Словения', '+386'],
    ['Соединённые Штаты Америки', '+1'], ['Соломоновы Острова', '+677'],
    ['Сомали', '+252'], ['Судан', '+249'], ['Суринам', '+597'],
    ['Сьерра-Леоне', '+232'], ['Таиланд', '+66'], ['Танзания', '+255'],
    ['Тимор-Лесте', '+670'], ['Того', '+228'], ['Тонга', '+676'],
    ['Тринидад и Тобаго', '+1868'], ['Тувалу', '+688'], ['Тунис', '+216'],
    ['Турция', '+90'], ['Уганда', '+256'], ['Уругвай', '+598'],
    ['Фиджи', '+679'], ['Филиппины', '+63'], ['Финляндия', '+358'],
    ['Франция', '+33'], ['Хорватия', '+385'], ['Центральноафриканская Республика', '+236'],
    ['Чад', '+235'], ['Черногория', '+382'], ['Чехия', '+420'],
    ['Чили', '+56'], ['Швейцария', '+41'], ['Швеция', '+46'],
    ['Шри-Ланка', '+94'], ['Эквадор', '+593'], ['Экваториальная Гвинея', '+240'],
    ['Эритрея', '+291'], ['Эсватини', '+268'], ['Эстония', '+372'],
    ['Эфиопия', '+251'], ['Южно-Африканская Республика', '+27'],
    ['Южная Корея', '+82'], ['Южный Судан', '+211'], ['Ямайка', '+1876'],
    ['Япония', '+81']
  ];

  var QUESTIONS = [
    { key: 'institution', title: 'Какое учебное заведение вас интересует?', required: true,
      type: 'choice', options: ['Вуз — бакалавриат', 'Вуз — магистратура', 'Колледж', 'Школа'], two: true },
    { key: 'age', title: 'Полных лет на момент поступления', required: true,
      type: 'text', placeholder: 'Например, 17', inputmode: 'numeric', pattern: '^[0-9]{1,3}$',
      patternMessage: 'Введите только цифры', maxlength: 3 },
    { key: 'education', title: 'Уровень образования на момент поступления', required: true,
      type: 'text', placeholder: 'Например, 11 классов, колледж, бакалавриат', maxlength: 120 },
    { key: 'graduation_year', title: 'Год окончания школы или университета', required: true,
      type: 'text', placeholder: 'Например, 2028', inputmode: 'numeric', pattern: '^[0-9]{4}$',
      patternMessage: 'Укажите год четырьмя цифрами', maxlength: 4 },
    { key: 'knows_grade', title: 'Знаете ли вы точно, какой у вас средний балл аттестата или диплома?',
      type: 'choice', options: ['Да', 'Нет'], two: true },
    { key: 'has_hsk', title: 'Есть ли у вас HSK (официальный уровень знания китайского языка)?',
      required: true, type: 'choice', options: ['Да', 'Нет'], two: true },
    { key: 'english_certificate', title: 'Есть ли у вас сертификат английского языка?',
      required: true, type: 'choice', options: ['Да', 'Нет'], two: true },
    { key: 'specialty', title: 'Желаемая специальность', required: true,
      type: 'text', placeholder: 'Например, международная торговля', maxlength: 200 },
    { key: 'cities', title: 'Предпочтительный город (можно несколько)',
      type: 'text', placeholder: 'Например, Пекин, Шанхай', maxlength: 200 },
    { key: 'study_language', title: 'Язык обучения', required: true,
      type: 'choice', options: ['Китайский', 'Английский'], two: true },
    { key: 'budget', title: 'Бюджет на обучение и проживание в год', required: true,
      type: 'choice', options: ['до 25 000 юаней', 'до 40 000 юаней', 'до 60 000 юаней',
        'до 100 000 юаней', 'Не имеет значения'] },
    { key: 'funding', title: 'Коммерческое обучение или грант?', required: true,
      type: 'choice', options: ['Коммерческое обучение', 'Грант', 'И то и другое'] },
    { key: 'preparatory_year', title: 'Нужен ли подготовительный год изучения китайского языка?',
      type: 'choice', options: ['Да', 'Нет'], two: true },
    { key: 'guardian', title: 'Нужен ли опекун?', required: true,
      type: 'choice', options: ['Да', 'Нет'], two: true },
    { key: 'citizenship', title: 'Гражданство', required: true, type: 'country' },
    { key: 'name', title: 'Как к вам обращаться?', required: true,
      type: 'text', placeholder: 'Ваше имя', autocomplete: 'name', maxlength: 60,
      pattern: '^[^0-9<>{}\\[\\]@]{2,60}$', patternMessage: 'Введите имя без цифр и специальных символов' },
    { key: 'phone', title: 'Номер телефона', required: true, type: 'phone' },
    { key: 'channel', title: 'Удобный способ связи', required: true, type: 'contact' }
  ];

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) { node.className = className; }
    if (text !== undefined) { node.textContent = text; }
    return node;
  }

  function clearError() {
    errorBox.textContent = '';
  }

  function showError(text, target) {
    errorBox.textContent = text;
    if (target) { target.focus(); }
  }

  function questionTitle(q) {
    var title = el('h3', 'ua-quiz__question');
    title.id = 'ua-quiz-question';
    if (q.required) {
      var words = q.title.split(' ');
      var lastWord = words.pop();
      title.appendChild(document.createTextNode(words.join(' ') + ' '));
      var required = el('span', 'ua-quiz__required', lastWord);
      required.appendChild(el('span', 'req', '*'));
      title.appendChild(required);
    } else {
      title.textContent = q.title;
    }
    stepHost.appendChild(title);
  }

  function textInput(key, options) {
    options = options || {};
    var input = el('input', 'input');
    input.type = 'text';
    input.name = key;
    input.value = answers[key] || '';
    input.setAttribute('aria-labelledby', options.labelledby || 'ua-quiz-question');
    if (options.placeholder) { input.placeholder = options.placeholder; }
    if (options.inputmode) { input.inputMode = options.inputmode; }
    if (options.autocomplete) { input.autocomplete = options.autocomplete; }
    if (options.maxlength) { input.maxLength = options.maxlength; }
    input.addEventListener('input', function () {
      answers[key] = input.value;
      clearError();
    });
    return input;
  }

  function choiceGroup(key, options, two, onChange) {
    var group = el('div', 'ua-quiz__options' + (two ? ' ua-quiz__options--two' : ''));
    group.setAttribute('role', 'radiogroup');
    group.setAttribute('aria-labelledby', 'ua-quiz-question');
    options.forEach(function (option, index) {
      var label = el('label', 'ua-quiz__choice');
      var input = document.createElement('input');
      input.type = 'radio';
      input.name = key;
      input.value = option;
      input.checked = answers[key] === option;
      input.addEventListener('change', function () {
        answers[key] = option;
        clearError();
        if (onChange) { onChange(option); }
      });
      label.appendChild(input);
      label.appendChild(el('span', '', option));
      group.appendChild(label);
      if (index === 0) { group.dataset.first = 'true'; }
    });
    return group;
  }

  function autoNext(q, option) {
    if (q.key === 'knows_grade' && option === 'Да') { return false; }
    if (q.key === 'has_hsk' && option === 'Да') { return false; }
    return true;
  }

  function delayedNext(q, option) {
    window.setTimeout(function () {
      if (!sending && QUESTIONS[current] === q && answers[q.key] === option) { next(); }
    }, 180);
  }

  function renderChoice(q) {
    stepHost.appendChild(choiceGroup(q.key, q.options, q.two, function (option) {
      if (q.key === 'knows_grade' && option !== 'Да') { answers.grade = ''; }
      if (q.key === 'has_hsk' && option !== 'Да') { answers.hsk_level = ''; }
      if (autoNext(q, option)) {
        delayedNext(q, option);
      } else {
        render();
      }
    }));

    if (q.key === 'knows_grade' && answers.knows_grade === 'Да') {
      var gradeLabel = el('label', 'ua-quiz__subfield', 'Какой у вас средний балл аттестата или диплома?');
      var grade = textInput('grade', { placeholder: 'Например, 4,6', maxlength: 30, labelledby: 'ua-quiz-grade-label' });
      gradeLabel.id = 'ua-quiz-grade-label';
      gradeLabel.appendChild(grade);
      stepHost.appendChild(gradeLabel);
    }
    if (q.key === 'has_hsk' && answers.has_hsk === 'Да') {
      var hskTitle = el('p', 'ua-quiz__subtitle', 'Уровень HSK');
      stepHost.appendChild(hskTitle);
      stepHost.appendChild(choiceGroup('hsk_level',
        ['HSK 1', 'HSK 2', 'HSK 3', 'HSK 4', 'HSK 5', 'HSK 6', 'HSK 7–9'], true));
    }
    if (q.key === 'english_certificate') {
      var englishLabel = el('label', 'ua-quiz__subfield', 'Уровень английского языка');
      var english = textInput('english_level', {
        placeholder: 'Например, IELTS 6.5 или разговорный', maxlength: 120,
        labelledby: 'ua-quiz-english-label'
      });
      englishLabel.id = 'ua-quiz-english-label';
      englishLabel.appendChild(english);
      stepHost.appendChild(englishLabel);
    }
  }

  function countryCode(country) {
    var match = COUNTRIES.filter(function (item) { return item[0] === country; })[0];
    return match ? match[1] : '';
  }

  function renderCountry() {
    var select = el('select', 'select input');
    select.name = 'citizenship';
    select.setAttribute('aria-labelledby', 'ua-quiz-question');
    select.appendChild(el('option', '', 'Выберите страну'));
    select.options[0].value = '';
    select.options[0].disabled = true;
    select.options[0].selected = !answers.citizenship;

    function group(label, countries) {
      var optgroup = el('optgroup', '');
      optgroup.label = label;
      countries.forEach(function (country) {
        var option = el('option', '', country);
        option.value = country;
        option.selected = answers.citizenship === country;
        optgroup.appendChild(option);
      });
      select.appendChild(optgroup);
    }

    group('Часто выбирают', COMMON);
    group('Все остальные страны', COUNTRIES.map(function (item) { return item[0]; })
      .filter(function (country) { return COMMON.indexOf(country) === -1; })
      .sort(function (a, b) { return a.localeCompare(b, 'ru'); }));
    select.addEventListener('change', function () {
      answers.citizenship = select.value;
      if (!codeTouched) { answers.country_code = countryCode(select.value); }
      clearError();
      delayedNext(QUESTIONS[current], select.value);
    });
    stepHost.appendChild(select);
  }

  function renderPhone() {
    if (!codeTouched && !answers.country_code) {
      answers.country_code = countryCode(answers.citizenship) || '+7';
    }
    var row = el('div', 'phone-row ua-quiz__phone');
    var codeLabel = el('label', 'ua-quiz__phone-code');
    var codeCaption = el('span', 'sr-only', 'Код страны');
    var code = textInput('country_code', { autocomplete: 'tel-country-code', maxlength: 5 });
    code.setAttribute('aria-label', 'Код страны');
    code.value = answers.country_code || '';
    code.addEventListener('input', function () { codeTouched = true; });
    var phone = textInput('phone', { autocomplete: 'tel', maxlength: 25 });
    phone.type = 'tel';
    phone.inputMode = 'tel';
    phone.placeholder = 'Например, +7 (999) 765-23-22';
    phone.setAttribute('aria-label', 'Номер телефона');
    codeLabel.appendChild(codeCaption);
    codeLabel.appendChild(code);
    row.appendChild(codeLabel);
    row.appendChild(phone);
    stepHost.appendChild(row);
  }

  function renderContact(q) {
    var values = ['WhatsApp', 'Telegram', 'MAX', 'Phone', 'Other'];
    var labels = ['WhatsApp', 'Telegram', 'MAX', 'Звонок', 'Другое'];
    var group = el('div', 'ua-quiz__options ua-quiz__options--two');
    group.setAttribute('role', 'radiogroup');
    group.setAttribute('aria-labelledby', 'ua-quiz-question');
    values.forEach(function (value, index) {
      var label = el('label', 'ua-quiz__choice');
      var input = document.createElement('input');
      input.type = 'radio';
      input.name = 'channel';
      input.value = value;
      input.checked = answers.channel === value;
      input.addEventListener('change', function () {
        answers.channel = value;
        if (value !== 'Other') { answers.channel_other = ''; }
        clearError();
        render();
      });
      label.appendChild(input);
      label.appendChild(el('span', '', labels[index]));
      group.appendChild(label);
    });
    stepHost.appendChild(group);

    if (answers.channel === 'Other') {
      var otherLabel = el('label', 'ua-quiz__subfield', 'Напишите, как с вами связаться');
      var other = textInput('channel_other', {
        placeholder: 'Например, Viber', maxlength: 120, labelledby: 'ua-quiz-other-label'
      });
      otherLabel.id = 'ua-quiz-other-label';
      otherLabel.appendChild(other);
      stepHost.appendChild(otherLabel);
    }

    var consent = el('label', 'check ua-quiz__consent');
    var checkbox = document.createElement('input');
    checkbox.type = 'checkbox';
    checkbox.name = 'agree';
    checkbox.checked = answers.agree === true;
    checkbox.addEventListener('change', function () {
      answers.agree = checkbox.checked;
      clearError();
    });
    var consentText = el('span', '', 'Я даю согласие на обработку персональных данных и соглашаюсь с ');
    var policy = el('a', '', 'политикой конфиденциальности');
    policy.href = '/privacy-policy';
    policy.target = '_blank';
    policy.rel = 'noopener';
    consentText.appendChild(policy);
    consentText.appendChild(document.createTextNode(' '));
    consentText.appendChild(el('span', 'req', '*'));
    consent.appendChild(checkbox);
    consent.appendChild(consentText);
    stepHost.appendChild(consent);
  }

  function focusField() {
    var target = stepHost.querySelector('input:not([type="radio"]):not([type="checkbox"]), select');
    if (!target) { target = stepHost.querySelector('input:checked') || stepHost.querySelector('input'); }
    if (target) { target.focus(); }
  }

  function render() {
    var q = QUESTIONS[current];
    stepHost.innerHTML = '';
    clearError();
    questionTitle(q);
    if (q.type === 'choice') { renderChoice(q); }
    if (q.type === 'text') {
      stepHost.appendChild(textInput(q.key, q));
    }
    if (q.type === 'country') { renderCountry(); }
    if (q.type === 'phone') { renderPhone(); }
    if (q.type === 'contact') { renderContact(q); }
    progressText.textContent = (current + 1) + ' / ' + QUESTIONS.length;
    progressBar.style.width = ((current + 1) / QUESTIONS.length * 100) + '%';
    progressTrack.setAttribute('aria-valuenow', String(current + 1));
    backButton.hidden = current === 0;
    nextButton.textContent = current === QUESTIONS.length - 1 ? 'Отправить анкету' : 'Далее →';
  }

  function validate() {
    var q = QUESTIONS[current];
    var value = (answers[q.key] || '').toString().trim();
    if (q.required && !value) {
      showError(q.type === 'choice' || q.type === 'country' || q.type === 'contact'
        ? 'Выберите вариант ответа' : 'Заполните это поле');
      return false;
    }
    if (q.pattern && value && !(new RegExp(q.pattern).test(value))) {
      showError(q.patternMessage || 'Проверьте значение поля');
      return false;
    }
    if (q.key === 'knows_grade' && value === 'Да' && !(answers.grade || '').trim()) {
      showError('Заполните это поле', stepHost.querySelector('[name="grade"]'));
      return false;
    }
    if (q.key === 'has_hsk' && value === 'Да' && !answers.hsk_level) {
      showError('Выберите вариант ответа');
      return false;
    }
    if (q.type === 'phone') {
      if (!/^\+[0-9]{1,4}$/.test((answers.country_code || '').trim())) {
        showError('Укажите код страны, например +7', stepHost.querySelector('[name="country_code"]'));
        return false;
      }
      if (!/^\+?[0-9\s()\-]{5,25}$/.test((answers.phone || '').trim())) {
        showError('Введите телефон цифрами; можно использовать +, пробелы, скобки и дефисы',
          stepHost.querySelector('[name="phone"]'));
        return false;
      }
    }
    if (q.type === 'contact') {
      if (answers.channel === 'Other' && !(answers.channel_other || '').trim()) {
        showError('Заполните это поле', stepHost.querySelector('[name="channel_other"]'));
        return false;
      }
      if (!answers.agree) {
        showError('Подтвердите согласие на обработку персональных данных',
          stepHost.querySelector('[name="agree"]'));
        return false;
      }
    }
    return true;
  }

  function next() {
    if (sending || submitted || !validate()) { return; }
    if (current < QUESTIONS.length - 1) {
      current += 1;
      render();
    } else {
      submitQuiz();
    }
  }

  function optional(value) {
    return value && value.trim() ? value.trim() : '—';
  }

  function channelLabel() {
    var labels = { WhatsApp: 'WhatsApp', Telegram: 'Telegram', MAX: 'MAX', Phone: 'Звонок' };
    return answers.channel === 'Other' ? answers.channel_other.trim() : labels[answers.channel];
  }

  function quizComment() {
    var grade = answers.knows_grade === 'Да' ? 'Да — ' + answers.grade.trim()
      : (answers.knows_grade === 'Нет' ? 'Нет' : '—');
    var hsk = answers.has_hsk === 'Да' ? 'Да — ' + answers.hsk_level : answers.has_hsk;
    return [
      'Анкета подбора учебного заведения:',
      '• Учебное заведение: ' + optional(answers.institution),
      '• Полных лет на момент поступления: ' + optional(answers.age),
      '• Уровень образования на момент поступления: ' + optional(answers.education),
      '• Год окончания школы или университета: ' + optional(answers.graduation_year),
      '• Знает точный средний балл: ' + grade,
      '• HSK: ' + hsk,
      '• Сертификат английского языка: ' + optional(answers.english_certificate),
      '• Уровень английского языка: ' + optional(answers.english_level),
      '• Желаемая специальность: ' + optional(answers.specialty),
      '• Предпочтительный город: ' + optional(answers.cities),
      '• Язык обучения: ' + optional(answers.study_language),
      '• Бюджет на обучение и проживание в год: ' + optional(answers.budget),
      '• Коммерческое обучение или грант: ' + optional(answers.funding),
      '• Подготовительный год китайского: ' + optional(answers.preparatory_year),
      '• Нужен опекун: ' + optional(answers.guardian),
      '• Гражданство: ' + optional(answers.citizenship),
      '• Удобный способ связи: ' + channelLabel()
    ].join('\n');
  }

  function getCookie(name) {
    try {
      var match = document.cookie.match('(^|;)\\s*' + name + '\\s*=\\s*([^;]+)');
      return match ? decodeURIComponent(match[2]) : '';
    } catch (error) { return ''; }
  }

  function attribution() {
    var out = {};
    ['gclid', 'gbraid', 'wbraid', 'utm_source', 'utm_medium', 'utm_campaign',
      'utm_content', 'utm_term'].forEach(function (key) {
      var value = getCookie('wod_' + key);
      if (value) { out[key] = value; }
    });
    return out;
  }

  function trackLead() {
    var goal = (CFG.metrikaGoals && CFG.metrikaGoals.lead) || 'zayavka';
    try {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({ event: goal, form: 'ua_quiz' });
      var ids = CFG.metrikaId ? [CFG.metrikaId] : [];
      if (CFG.metrikaAdditionalIds) { ids = ids.concat(CFG.metrikaAdditionalIds); }
      if (typeof window.ym === 'function') {
        ids.forEach(function (id) { window.ym(id, 'reachGoal', goal, { form: 'ua_quiz' }); });
      }
    } catch (error) { /* Аналитика не влияет на отправку анкеты. */ }
  }

  function showSuccess() {
    submitted = true;
    form.hidden = true;
    topBar.hidden = true;
    successBox.hidden = false;
    successClose.hidden = false;
    successBox.textContent = 'Спасибо, ' + answers.name.trim() +
      '! Анкета получена. Менеджер подберёт подходящие учебные заведения и свяжется с вами удобным способом.';
    successBox.focus();
  }

  function submitQuiz() {
    var payload = {
      name: answers.name.trim(),
      channel: answers.channel,
      channel_other: answers.channel === 'Other' ? answers.channel_other.trim() : '',
      country_code: answers.country_code.trim(),
      phone: answers.phone.trim(),
      comment: quizComment(),
      agree: true,
      source: 'ua_quiz',
      source_name: 'Поступление в вузы Китая → Анкета подбора учебного заведения',
      page_url: location.origin + location.pathname,
      lang: 'ru',
      website: form.elements.website.value.trim()
    };
    Object.assign(payload, attribution());

    if (payload.website) {
      showSuccess();
      return;
    }
    if (!CFG.leadEndpoint) {
      showError('Не получилось отправить. Напишите нам в Telegram — так быстрее.');
      return;
    }

    sending = true;
    nextButton.disabled = true;
    backButton.disabled = true;
    nextButton.textContent = 'Отправляем…';
    clearError();

    fetch(CFG.leadEndpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    })
      .then(function (response) { return response.json().catch(function () { return {}; }); })
      .then(function (data) {
        if (data && data.ok) {
          showSuccess();
          trackLead();
        } else {
          showError('Не получилось отправить. Напишите нам в Telegram — так быстрее.');
        }
      })
      .catch(function () {
        showError('Сеть не отвечает. Напишите нам в Telegram — так быстрее.');
      })
      .then(function () {
        sending = false;
        nextButton.disabled = false;
        backButton.disabled = false;
        if (!submitted) { nextButton.textContent = 'Отправить анкету'; }
      });
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    next();
  });
  form.addEventListener('keydown', function (event) {
    if (event.key === 'Enter' && event.target.tagName === 'INPUT' &&
        event.target.type !== 'radio' && event.target.type !== 'checkbox') {
      event.preventDefault();
      next();
    }
  });
  backButton.addEventListener('click', function () {
    if (current > 0 && !sending) {
      current -= 1;
      render();
    }
  });
  document.querySelectorAll('[data-modal="modal-ua-quiz"]').forEach(function (button) {
    button.addEventListener('click', function () {
      if (submitted) {
        answers = {};
        current = 0;
        codeTouched = false;
        submitted = false;
        form.hidden = false;
        topBar.hidden = false;
        successBox.hidden = true;
        successClose.hidden = true;
        form.reset();
      }
      render();
      window.setTimeout(focusField, 0);
    });
  });
}());
