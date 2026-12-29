(function () {
  'use strict';

  var nav = document.querySelector('.af-nav');
  var menuButton = document.querySelector('.af-nav-btn');
  if (nav && menuButton) {
    var closeMenu = function () {
      nav.classList.remove('is-open');
      menuButton.setAttribute('aria-expanded', 'false');
    };
    menuButton.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      menuButton.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.querySelectorAll('.af-nav-links a').forEach(function (link) {
      link.addEventListener('click', closeMenu);
    });
    document.addEventListener('click', function (event) {
      if (!nav.contains(event.target)) closeMenu();
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') {
        closeMenu();
        menuButton.focus();
      }
    });
  }

  var net = document.getElementById('af-network');
  var cap = document.getElementById('af-net-cap');
  if (net && cap) {
    var nodes = net.querySelectorAll('.af-node');
    var wires = net.querySelectorAll('.af-wire');
    var pulses = net.querySelectorAll('.af-pulse');
    var captions = cap.children;
    var current = 0;
    var paused = false;
    var show = function (index) {
      current = index;
      [nodes, wires, pulses, captions].forEach(function (items) {
        Array.prototype.forEach.call(items, function (item, itemIndex) {
          item.classList.toggle('is-active', itemIndex === index);
        });
      });
    };
    Array.prototype.forEach.call(nodes, function (node, index) {
      node.addEventListener('mouseenter', function () { paused = true; show(index); });
      node.addEventListener('focus', function () { paused = true; show(index); });
      node.addEventListener('mouseleave', function () { paused = false; });
      node.addEventListener('blur', function () { paused = false; });
    });
    cap.addEventListener('mouseenter', function () { paused = true; });
    cap.addEventListener('mouseleave', function () { paused = false; });
    if (!window.matchMedia || !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      window.setInterval(function () {
        if (!paused && !document.hidden) show((current + 1) % nodes.length);
      }, 3800);
    }
  }

  if ('IntersectionObserver' in window) {
    var links = {};
    document.querySelectorAll('.af-nav-links a').forEach(function (link) {
      links[link.getAttribute('href').slice(1)] = link;
    });
    var sectionObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var link = links[entry.target.id];
        if (!link || !entry.isIntersecting) return;
        Object.keys(links).forEach(function (key) { links[key].classList.remove('is-active'); });
        link.classList.add('is-active');
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    document.querySelectorAll('.af-section[id]').forEach(function (section) {
      sectionObserver.observe(section);
    });
  }
})();
