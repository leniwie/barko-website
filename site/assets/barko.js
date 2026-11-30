(function () {
  // Mobile menu toggle
  var hdr = document.querySelector('.hdr');
  var tg = document.querySelector('.toggle');
  if (hdr && tg) tg.addEventListener('click', function () {
    var open = hdr.classList.toggle('open');
    tg.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // Product gallery (slider with arrows + thumbnails)
  var gal = document.querySelector('.gal');
  if (gal) {
    var track = gal.querySelector('.track');
    var n = gal.querySelectorAll('.slide').length;
    var prev = gal.querySelector('.prev'), next = gal.querySelector('.next');
    var thumbs = document.querySelectorAll('.thumbs button');
    var i = 0;
    var go = function (k) {
      i = Math.max(0, Math.min(n - 1, k));
      track.style.transform = 'translateX(' + (-100 * i) + '%)';
      if (prev) prev.disabled = i === 0;
      if (next) next.disabled = i === n - 1;
      thumbs.forEach(function (t, j) { t.classList.toggle('on', j === i); });
    };
    if (prev) prev.addEventListener('click', function () { go(i - 1); });
    if (next) next.addEventListener('click', function () { go(i + 1); });
    thumbs.forEach(function (t, j) { t.addEventListener('click', function () { go(j); }); });
    go(0);
  }

  // Contact form: opens the visitor's email program (no data stored on the server)
  var form = document.querySelector('.cform');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var name = form.querySelector('[name=name]').value.trim();
    var mail = form.querySelector('[name=email]').value.trim();
    var msg = form.querySelector('[name=message]').value.trim();
    var body = msg + '\n\n' + name + (mail ? '\n' + mail : '');
    var subj = form.getAttribute('data-subject') || 'barko.at';
    form.querySelector('.msg').classList.add('show');
    window.location.href = 'mailto:office@barko.at?subject=' + encodeURIComponent(subj + (name ? ' – ' + name : '')) + '&body=' + encodeURIComponent(body);
  });
})();

/* Lokale Vorschau (Datei direkt geöffnet): Ordner-Links auf index.html umbiegen */
if (location.protocol === 'file:') {
  document.querySelectorAll('a[href]').forEach(function (a) {
    var h = a.getAttribute('href');
    if (!/^[a-z]+:/i.test(h) && !h.startsWith('#') && h.endsWith('/')) a.setAttribute('href', h + 'index.html');
  });
}

/* Shop: Produkte bei jedem Laden zufällig anordnen */
(function () {
  var g = document.querySelector('.shop .grid');
  if (!g) return;
  var items = Array.prototype.slice.call(g.children);
  for (var i = items.length - 1; i > 0; i--) {
    var j = Math.floor(Math.random() * (i + 1));
    var t = items[i]; items[i] = items[j]; items[j] = t;
  }
  items.forEach(function (el) { g.appendChild(el); });
})();

/* About: Daumenkino (schnell) bzw. Überblenden (langsam) für Kapitel mit mehreren Bildern */
(function () {
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('.ch-pic[data-anim]').forEach(function (box) {
    var imgs = box.querySelectorAll('img'), i = 0;
    if (imgs.length < 2 || still) return;
    var fade = box.getAttribute('data-anim') === 'fade';
    setInterval(function () {
      imgs[i].classList.remove('on');
      i = (i + 1) % imgs.length;
      imgs[i].classList.add('on');
    }, fade ? 2600 : 450);
  });
})();

/* Besucherstatistik ohne Cookies (GoatCounter) – zählt nur auf der echten Seite barko.at, nicht in der Vorschau */
(function () {
  if (!/(^|\.)barko\.at$/.test(location.hostname)) return;
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://barko.goatcounter.com/count');
  document.body.appendChild(s);
})();
