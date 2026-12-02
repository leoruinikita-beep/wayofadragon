(function (m, e, t, r, i, k, a) {
  'use strict';

  var id = window.SITE_CONFIG && window.SITE_CONFIG.metrikaId;
  if (!id) { return; }

  m[i] = m[i] || function () { (m[i].a = m[i].a || []).push(arguments); };
  m[i].l = 1 * new Date();
  for (var j = 0; j < document.scripts.length; j++) {
    if (document.scripts[j].src === r) { return; }
  }
  k = e.createElement(t);
  a = e.getElementsByTagName(t)[0];
  k.async = 1;
  k.src = r;
  a.parentNode.insertBefore(k, a);

  m[i](id, 'init', {
    webvisor: true,
    clickmap: true,
    referrer: document.referrer,
    url: location.href,
    accurateTrackBounce: true,
    trackLinks: true
  });
}(window, document, 'script', 'https://mc.yandex.ru/metrika/tag.js', 'ym'));
