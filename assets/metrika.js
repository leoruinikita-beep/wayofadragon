(function (m, e, t, r, i, k, a) {
  'use strict';

  var config = window.SITE_CONFIG || {};
  var ids = config.metrikaId ? [config.metrikaId] : [];
  if (config.metrikaAdditionalIds) {
    ids = ids.concat(config.metrikaAdditionalIds);
  }
  if (!ids.length) { return; }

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

  for (var n = 0; n < ids.length; n++) {
    m[i](ids[n], 'init', {
      webvisor: true,
      clickmap: true,
      referrer: document.referrer,
      url: location.href,
      accurateTrackBounce: true,
      trackLinks: true
    });
  }
}(window, document, 'script', 'https://mc.yandex.ru/metrika/tag.js', 'ym'));
