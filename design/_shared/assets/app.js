/* МСГ — прототип, интерактив. Без зависимостей. */
(function () {
  'use strict';
  var pages = document.querySelectorAll('.page[data-page]');
  var SPA = pages.length > 1;

  function activeRoot() {
    if (!SPA) return document;
    return document.querySelector('.page[data-page]:not([hidden])') || document;
  }

  /* ---------- Роутер (только в одностраничной сборке) ---------- */
  function route() {
    if (!SPA) return;
    var h = location.hash.replace(/^#\/?/, '');
    var name = h.split('/')[0] || 'services';
    var target = document.querySelector('.page[data-page="' + name + '"]') || document.querySelector('.page[data-page="services"]');
    pages.forEach(function (p) { p.hidden = (p !== target); });
    document.title = target.getAttribute('data-title') || document.title;
    window.scrollTo(0, 0);
    closeMenus();
    initSubnav();
  }
  if (SPA) { window.addEventListener('hashchange', route); }

  /* ---------- Якоря внутри страницы ---------- */
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a) return;
    var href = a.getAttribute('href');
    if (href === '#' ) { e.preventDefault(); return; }
    if (href.indexOf('#/') === 0) return; // переход между страницами
    var el = activeRoot().querySelector(href);
    if (el) {
      e.preventDefault();
      var root = activeRoot();
      var hdr = root.querySelector('.hx'), sn = root.querySelector('.subnav'), top = el.getBoundingClientRect().top;
      // шапка прячется при прокрутке вниз и появляется при прокрутке вверх: место под неё нужно только по пути вверх
      var y = top + window.pageYOffset - (hdr && top < 0 ? hdr.offsetHeight : 0) - (sn ? sn.offsetHeight : 0) - 8;
      window.scrollTo({ top: y, behavior: 'smooth' });
    }
  });

  /* ---------- Подсветка якорного подменю ---------- */
  var io;
  function initSubnav() {
    if (io) io.disconnect();
    var root = activeRoot();
    var links = root.querySelectorAll('.subnav a.sn');
    if (!links.length || !('IntersectionObserver' in window)) return;
    var map = {};
    links.forEach(function (l) { var t = root.querySelector(l.getAttribute('href')); if (t) map[t.id] = l; });
    io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && map[en.target.id]) {
          links.forEach(function (l) { l.classList.remove('is-active'); });
          map[en.target.id].classList.add('is-active');
          revealSubnavLink(map[en.target.id]);
        }
      });
    }, { rootMargin: '-200px 0px -60% 0px' });
    Object.keys(map).forEach(function (id) { io.observe(root.querySelector('#' + CSS.escape(id))); });
    initSubnavFade(root);
  }
  /* активный пункт всегда в зоне видимости ленты */
  function revealSubnavLink(link) {
    var strip = link.parentElement;
    if (strip.scrollWidth <= strip.clientWidth) return;
    var s = strip.getBoundingClientRect(), l = link.getBoundingClientRect();
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    strip.scrollBy({ left: l.left - s.left - (s.width - l.width) / 2, behavior: reduce ? 'auto' : 'smooth' });
  }
  /* затухание по краям ленты показывает, что пункты есть за пределами экрана */
  function initSubnavFade(root) {
    root.querySelectorAll('.subnav').forEach(function (nav) {
      var strip = nav.querySelector('.wrap');
      function sync() {
        nav.classList.toggle('more-l', strip.scrollLeft > 1);
        nav.classList.toggle('more-r', strip.scrollLeft + strip.clientWidth < strip.scrollWidth - 1);
      }
      if (!nav._fade) {
        nav._fade = true;
        strip.addEventListener('scroll', sync, { passive: true });
        window.addEventListener('resize', sync);
        /* стрелки для мыши: сдвигают ленту на две трети ширины; видны только при мыши (06-responsive.css) */
        ['l', 'r'].forEach(function (side) {
          var b = document.createElement('button');
          b.type = 'button';
          b.className = 'sn-arr ' + side;
          b.setAttribute('aria-label', side === 'l' ? 'Предыдущие разделы' : 'Следующие разделы');
          b.innerHTML = '<i class="ms" data-i="' + (side === 'l' ? 'chevron_left' : 'chevron_right') + '" aria-hidden="true"></i>';
          b.addEventListener('click', function () {
            var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
            strip.scrollBy({ left: (side === 'l' ? -1 : 1) * strip.clientWidth * 2 / 3, behavior: reduce ? 'auto' : 'smooth' });
          });
          nav.appendChild(b);
        });
      }
      sync();
    });
  }

  /* ---------- Модальное окно «Оставить заявку» ---------- */
  var modal = document.getElementById('modal');
  var opened = null; // чем открыли окно: вкладка, заголовок, сервис
  var MODAL_TEXT = {
    buy: ['Оставить заявку', 'Перезвоним, ответим на\u00a0вопросы и\u00a0поможем подобрать сервис'],
    cert: ['Получить помощь', 'Укажите номер сертификата, и\u00a0мы организуем помощь'],
    partner: ['Стать партнёром', 'Сервисный отдел МСГ свяжется с\u00a0вами и\u00a0обсудит условия'],
    ask: ['Задать вопрос', 'Ответим удобным для\u00a0вас способом']
  };
  function setMode(mode) {
    var box = modal.querySelector('.modal-box');
    box.classList.toggle('mode-cert', mode === 'cert');
    box.classList.toggle('mode-partner', mode === 'partner');
    // «Партнёрство»: вид заявки задаёт кнопка, которой открыли окно
    if (mode === 'partner' && opened && opened.who) {
      var r = modal.querySelector('input[name="who"][value="' + opened.who + '"]');
      r.checked = true;
      showParts(modal.querySelector('.fw-partner'), 'data-who', r.value);
    }
    box.classList.toggle('mode-ask', mode === 'ask');
    // заголовок окна — текст нажатой кнопки; после переключения вкладки — название действия
    modal.querySelector('#modal-t').textContent = (opened && opened.tab === mode && opened.title) || MODAL_TEXT[mode][0];
    modal.querySelector('#modal-s').textContent = mode === 'buy' && opened && opened.service
      ? 'Перезвоним, ответим на вопросы и назовём точную цену' : MODAL_TEXT[mode][1];
    modal.querySelectorAll('.mtabs button').forEach(function (b) {
      var on = b.getAttribute('data-mtab') === mode;
      b.classList.toggle('is-active', on);
      b.setAttribute('aria-selected', on ? 'true' : 'false');
    });
  }
  function openModal(opts) {
    opts = opts || {};
    modal.querySelectorAll('.form-wrap').forEach(function (w) { w.classList.remove('is-done'); });
    modal.querySelectorAll('.field.err').forEach(function (f) { f.classList.remove('err'); });
    opened = { tab: opts.tab || 'buy', title: opts.title, service: opts.service, who: opts.who };
    setMode(opened.tab);

    // выбранный сервис, тариф и акция
    var lines = { service: (opts.service || '') + (opts.tariff ? ', тариф «' + opts.tariff + '»' : ''), promo: opts.promo || '' };
    modal.querySelectorAll('.form-svc').forEach(function (p) {
      p.hidden = !lines.service && !lines.promo;
      p.querySelectorAll('[data-line]').forEach(function (s) {
        var text = lines[s.getAttribute('data-line')];
        s.hidden = !text;
        s.querySelector('b').textContent = text;
      });
    });
    // дополнительные поля, которые нужны этому сервису
    var need = (opts.fields || '').split(' ');
    modal.querySelectorAll('.extras').forEach(function (box) {
      box.hidden = !opts.fields;
      box.querySelectorAll('[data-extra]').forEach(function (x) { x.hidden = need.indexOf(x.getAttribute('data-extra')) < 0; });
    });
    if (opts.city) modal.querySelectorAll('input[name="city"]').forEach(function (x) { x.value = opts.city; });
    modal.classList.add('is-open');
    document.body.style.overflow = 'hidden';
    setTimeout(function () {
      var f = modal.querySelector(opened.tab === 'ask' ? '.fw-ask input[name="name"]' : opened.tab === 'partner' ? 'input[name="who"]:checked' : '.fw-main input[name="name"]');
      if (f) f.focus();
    }, 30);
  }
  function closeModal() { modal.classList.remove('is-open'); document.body.style.overflow = ''; }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-modal]');
    if (t) {
      e.preventDefault();
      openModal({ tab: t.getAttribute('data-modal-tab'), service: t.getAttribute('data-modal-service'), tariff: t.getAttribute('data-modal-tariff'),
        fields: t.getAttribute('data-modal-fields'), title: t.textContent.trim(), city: t.getAttribute('data-modal-city'),
        promo: t.getAttribute('data-modal-promo'), who: t.getAttribute('data-modal-who') });
      return;
    }
    if (e.target === modal || e.target.closest('.modal-x') || e.target.closest('[data-close]')) closeModal();
    var mt = e.target.closest('.mtabs button');
    if (mt) setMode(mt.getAttribute('data-mtab'));
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeModal(); });

  /* ---------- Формы: проверка и состояние успеха ---------- */
  document.addEventListener('submit', function (e) {
    var f = e.target.closest('form.form');
    if (!f) return;
    e.preventDefault();
    var ok = true;
    f.querySelectorAll('[required]').forEach(function (inp) {
      if (!inp.offsetParent) return; // поле скрыто (другая вкладка окна)
      var field = inp.closest('.field');
      var bad = inp.type === 'checkbox' ? !inp.checked : !inp.value.trim();
      if (field) field.classList.toggle('err', bad);
      if (bad) ok = false;
    });
    if (!ok) { var first = f.querySelector('.err input, .err textarea, .err select, input[type=checkbox][required]:not(:checked)'); if (first) first.focus(); return; }
    // заявление на возврат: номер и дата, чтобы у клиента осталось подтверждение (в прототипе номер условный)
    var ref = f.parentElement.querySelector('[data-ref]');
    if (ref) ref.textContent = 'Заявление №\u00a0' + String(Date.now()).slice(-6) + ' от\u00a0' + new Date().toLocaleDateString('ru-RU') + '. ';
    f.parentElement.classList.add('is-done');
  });
  document.addEventListener('click', function (e) {
    var r = e.target.closest('[data-reset]');
    if (r) { var w = r.closest('.form-wrap'); if (w) w.classList.remove('is-done'); }
  });

  /* ---------- Форма вопроса: контактное поле зависит от способа ответа ---------- */
  function showParts(root, attr, value) {
    root.querySelectorAll('[' + attr + ']').forEach(function (x) { x.hidden = x.getAttribute(attr).split(' ').indexOf(value) < 0; });
  }
  document.addEventListener('change', function (e) {
    var t = e.target;
    if (t.name === 'reply') showParts(t.closest('form'), 'data-reply', t.value);
    if (t.name === 'who') showParts(t.closest('.fw-partner'), 'data-who', t.value); // окно «Партнёрство»: продавать или выполнять
    // возврат: «Не помню номер» отключает поле номера
    if (t.matches('[data-nocert]')) {
      var inp = t.closest('form').querySelector('input[name="cert"]');
      inp.disabled = t.checked;
      inp.required = !t.checked;
      if (t.checked) { inp.value = ''; inp.closest('.field').classList.remove('err'); }
    }
  });

  /* ---------- Кнопка подставляет вариант в список формы: data-pick="имя поля=вариант" ---------- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-pick]');
    if (!b) return;
    var p = b.getAttribute('data-pick').split('=');
    activeRoot().querySelector('main select[name="' + p[0] + '"]').value = p[1];
  });

  /* ---------- Hero с видео: запуск по клику (в прототипе — только смена состояния кнопки) ---------- */
  document.addEventListener('click', function (e) {
    var p = e.target.closest('.hero-video .ph-play');
    if (!p) return;
    var box = p.closest('.hero-video');
    var on = box.classList.toggle('is-playing');
    p.innerHTML = on ? '<i class="ms ms-fill" data-i="pause" aria-hidden="true"></i>' : '<i class="ms ms-fill" data-i="play_arrow" aria-hidden="true"></i>';
    p.setAttribute('aria-label', on ? 'Пауза' : 'Смотреть видео');
  });
  /* ---------- Мобильное меню: открыт один раздел ---------- */
  document.addEventListener('toggle', function (e) {
    var d = e.target;
    if (d.tagName !== 'DETAILS' || !d.open) return;
    var grp = d.closest('.acc[data-single]');
    if (!grp) return;
    grp.querySelectorAll(':scope > details').forEach(function (x) { if (x !== d) x.open = false; });
  }, true);

  /* ---------- Аккордеон: «Раскрыть все» и «Закрыть все» ---------- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-acc-all]');
    if (!b) return;
    var box = b.closest('.acc-box'), sec = b.closest('section'), open = b.getAttribute('data-acc-all') === 'open';
    box.querySelectorAll('.acc details').forEach(function (d) { d.open = open; });
    // после закрытия секция короче: возвращаем к её началу, если оно выше экрана
    if (!open && sec.getBoundingClientRect().top < 0) sec.scrollIntoView({ behavior: 'instant' });
  });
  // кнопка неактивна, если делать ей нечего: всё уже раскрыто или закрыто
  document.addEventListener('toggle', function (e) {
    var box = e.target.closest('.acc-box');
    if (!box) return;
    var all = box.querySelectorAll('.acc details').length, on = box.querySelectorAll('.acc details[open]').length;
    box.querySelectorAll('[data-acc-all]').forEach(function (b) { b.disabled = on === (b.getAttribute('data-acc-all') === 'open' ? all : 0); });
  }, true);

  /* ---------- География: «Показать все города» ---------- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-more]');
    if (!b) return;
    var l = b.closest('.geo-wrap').querySelector('.cities');
    l.classList.remove('more'); b.remove();
  });

  /* ---------- География: поле «Ваш город» показывает, какие услуги там есть ---------- */
  // exact — клик по городу в списке: только этот город, без похожих
  function geoShow(sec, value, exact) {
    var res = sec.querySelector('.geo-res'), pick = sec.querySelector('.geo-pick');
    var norm = function (s) { return s.toLowerCase().replace(/ё/g, 'е').replace(/\u00a0/g, ' ').trim(); };
    var q = norm(value);
    res.textContent = '';
    if (q.length < 2) return;
    var names = Array.prototype.map.call(sec.querySelectorAll('[data-tab]'), function (b) { return b.firstChild.textContent.trim(); });
    if (!names.length) names = ['Услуга доступна'];
    var hits = {};
    sec.querySelectorAll('.geo-wrap').forEach(function (p, i) {
      p.querySelectorAll('.cities li').forEach(function (li) {
        var n = norm(li.textContent);
        if (exact ? n === q : n.indexOf(q) === 0) (hits[li.textContent] = hits[li.textContent] || {})[i] = true;
      });
    });
    var list = Object.keys(hits).sort(function (a, b) { return a.localeCompare(b, 'ru'); }).slice(0, 4);
    list.forEach(function (city) {
      var box = document.createElement('div'), b = document.createElement('b'), ul = document.createElement('ul');
      box.className = 'geo-hit';
      b.textContent = city;
      names.forEach(function (n, i) {
        var li = document.createElement('li');
        li.textContent = n;
        if (!hits[city][i]) li.className = 'off';
        ul.appendChild(li);
      });
      box.appendChild(b); box.appendChild(ul);
      if (pick) {
        var act = pick.content.firstElementChild.cloneNode(true);
        act.setAttribute('data-modal-city', city.replace(/ /g, ' '));
        box.appendChild(act);
      }
      res.appendChild(box);
    });
    if (!list.length) {
      var none = document.createElement('div'), p = document.createElement('p'), act = sec.querySelector('.geo-btn .btn');
      none.className = 'geo-hit geo-none';
      p.textContent = 'В\u00a0этом городе услуги нет';
      none.appendChild(p);
      if (act) none.appendChild(act.cloneNode(true));
      res.appendChild(none);
    }
  }
  document.addEventListener('input', function (e) {
    if (e.target.matches('[data-geo-find]')) geoShow(e.target.closest('section'), e.target.value);
  });
  document.addEventListener('click', function (e) {
    var c = e.target.closest('[data-city]');
    if (!c) return;
    var sec = c.closest('section'), name = c.textContent.replace(/ /g, ' ');
    sec.querySelector('[data-geo-find]').value = name;
    geoShow(sec, name, true);
    sec.querySelector('.geo-res .btn').focus({ preventScroll: true });
    // карточка города выше списка: если она не видна, прокручиваем к заголовку секции
    var head = sec.querySelector('.sec-head');
    if (head.getBoundingClientRect().top < parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop)) head.scrollIntoView({ behavior: 'smooth' });
  });

  /* ---------- Вкладки страницы: ссылка с якорем открывает нужную ---------- */
  function openPageTab() {
    var b = location.hash && document.querySelector('.page-tabs [data-tab-id="' + location.hash.slice(1) + '"]');
    if (b) b.click();
  }
  window.addEventListener('hashchange', openPageTab);
  setTimeout(openPageTab, 0);

  /* ---------- Вкладки-чипы ---------- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-tabs] [data-tab]');
    if (!b) return;
    var box = b.closest('[data-tabs]'), k = b.getAttribute('data-tab');
    // только свои вкладки и панели: вложенные [data-tabs] (вкладки внутри панели) не трогаем
    var own = function (x) { return x.closest('[data-tabs]') === box; };
    box.querySelectorAll('[data-tab]').forEach(function (x) {
      if (!own(x)) return;
      var on = x === b;
      x.classList.toggle('is-active', on);
      x.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    box.querySelectorAll('[data-panel]').forEach(function (p) { if (own(p)) p.hidden = p.getAttribute('data-panel') !== k; });
  });

  /* ---------- Вкладки тарифов на телефоне: выбранная вкладка прокручивается в середину ленты вкладок.
     Страница остаётся на месте: подписи строк не меняются, меняются только значения ---------- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.tf-tabs [data-tab]');
    if (!b) return;
    var bar = b.parentNode;
    bar.scrollTo({ left: b.offsetLeft - (bar.clientWidth - b.offsetWidth) / 2, behavior: 'smooth' });
  });

  /* ---------- Реквизиты: копирование ---------- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-copy]');
    if (!b || !navigator.clipboard) return;
    var label = b.dataset.label || (b.dataset.label = b.textContent);
    var text = Array.prototype.map.call(b.closest('section').querySelectorAll('.dt-line'), function (r) {
      var c = Array.prototype.map.call(r.children, function (x) { return x.textContent.trim(); });
      return c[0] + ': ' + c.slice(1).join(', ');
    }).join('\n');
    navigator.clipboard.writeText(text).then(function () {
      b.textContent = 'Скопировано';
      setTimeout(function () { b.textContent = label; }, 2000);
    });
  });

  /* ---------- Слайдеры ---------- */
  function initSlider(s) {
    var track = s.querySelector('.slider-track');
    var prev = s.querySelector('.slider-prev'), next = s.querySelector('.slider-next');
    var dotsBox = s.querySelector('.dots');
    var items = track.children;
    function per() { return Math.max(1, Math.round(track.clientWidth / (items[0] ? items[0].getBoundingClientRect().width : 1))); }
    function pagesCount() { return Math.max(1, items.length - per() + 1); }
    function idx() { var w = items[0] ? items[0].getBoundingClientRect().width + 24 : 1; return Math.round(track.scrollLeft / w); }
    function go(i) {
      var w = items[0].getBoundingClientRect().width + 24;
      track.scrollTo({ left: Math.max(0, Math.min(i, pagesCount() - 1)) * w, behavior: 'smooth' });
    }
    function build() {
      if (!dotsBox) return;
      dotsBox.innerHTML = '';
      var n = pagesCount();
      for (var i = 0; i < n; i++) { var d = document.createElement('button'); d.className = 'dot'; d.setAttribute('aria-label', 'Слайд ' + (i + 1)); (function (k) { d.onclick = function () { go(k); }; })(i); dotsBox.appendChild(d); }
      sync();
    }
    function sync() {
      var i = idx(), n = pagesCount();
      if (prev) prev.disabled = i <= 0;
      if (next) next.disabled = i >= n - 1;
      if (dotsBox) Array.prototype.forEach.call(dotsBox.children, function (d, k) { d.classList.toggle('is-active', k === i); });
      var nav = s.querySelector('.slider-nav');
      if (nav) nav.style.display = n <= 1 ? 'none' : '';
      var thumbs = s.parentElement.querySelectorAll('.gal-thumbs button');
      thumbs.forEach(function (t, k) { t.classList.toggle('is-active', k === i); });
    }
    if (prev) prev.onclick = function () { go(idx() - 1); };
    if (next) next.onclick = function () { go(idx() + 1); };
    track.addEventListener('scroll', function () { window.requestAnimationFrame(sync); }, { passive: true });
    s.parentElement.querySelectorAll('.gal-thumbs button').forEach(function (t, k) { t.onclick = function () { go(k); }; });
    s._build = build;
    build();
  }
  var sliders = document.querySelectorAll('.slider');
  sliders.forEach(initSlider);
  window.addEventListener('resize', function () { sliders.forEach(function (s) { s._build && s._build(); }); });
  if (SPA) { window.addEventListener('hashchange', function () { setTimeout(function () { sliders.forEach(function (s) { s._build && s._build(); }); }, 0); }); }

  /* ---------- Библиотека секций: ярлыки-пометки вместо карточек в потоке ---------- */
  function closeAnnPops(except) {
    document.querySelectorAll('.ann-pop.is-open').forEach(function (p) {
      if (p === except) return;
      p.classList.remove('is-open');
      if (p._btn) p._btn.setAttribute('aria-expanded', 'false');
    });
  }
  function makeBtn(text) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'ann-tag';
    // значок настроек: ярлык не просто подпись, он открывает окно «Настройки»
    b.innerHTML = '<i class="ms" data-i="settings" aria-hidden="true"></i>';
    b.appendChild(document.createTextNode(text));
    b.setAttribute('aria-expanded', 'false');
    return b;
  }
  function bindPop(btn, pop) {
    pop._btn = btn;
    btn.onclick = function (e) {
      e.stopPropagation();
      closeAnnPops(pop);
      var open = pop.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    };
  }
  // условие проверяется по цепочке: настройка, от которой зависит эта, тоже должна быть видна
  function cfgOn(g, s) {
    if (!s.when) return true;
    var up = g.conf.settings.filter(function (x) { return x.key === s.when[0]; })[0];
    return cfgOn(g, up) && s.when[1].indexOf(g.state[s.when[0]]) >= 0;
  }
  function cfgCode(g) {
    // настройка, скрытая условием, в сочетании всегда со значением по умолчанию (как при сборке)
    return g.conf.settings.map(function (s) { return s.key + '=' + (cfgOn(g, s) ? g.state[s.key] : s.default); }).join('|');
  }
  function segRow(label, options, value, pick) {
    var row = document.createElement('div');
    row.className = 'set-row';
    var l = document.createElement('span');
    l.textContent = label;
    var seg = document.createElement('div');
    seg.className = 'set-seg';
    seg.setAttribute('role', 'group');
    seg.setAttribute('aria-label', label);
    options.forEach(function (o) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = o[1];
      b.className = o[0] === value ? 'is-active' : '';
      b.setAttribute('aria-pressed', o[0] === value ? 'true' : 'false');
      b.onclick = function (e) { e.stopPropagation(); pick(o[0]); };
      seg.appendChild(b);
    });
    row.appendChild(l);
    row.appendChild(seg);
    return row;
  }
  // окно «Настройки» у каждого сочетания одно и то же: перерисовываем все по общему состоянию группы
  function drawSettings(g) {
    g.els.forEach(function (el) {
      if (!el._set) return;
      var box = document.createElement('div');
      box.className = 'ann-set';
      var h = document.createElement('p');
      h.className = 'set-title';
      h.textContent = g.title;
      box.appendChild(h);
      g.conf.settings.forEach(function (s) {
        if (!cfgOn(g, s)) return;
        box.appendChild(segRow(s.label, s.options, g.state[s.key], function (v) { g.state[s.key] = v; applyCfg(g); }));
      });
      if (g.bg) box.appendChild(segRow('Фон', [['', 'белый'], ['alt', 'серый']], g.alt ? 'alt' : '', function (v) { g.alt = v === 'alt'; applyCfg(g); }));
      if (box.children.length === 1) {
        var none = document.createElement('p');
        none.className = 'set-none';
        none.textContent = 'Настроек нет';
        box.appendChild(none);
      }
      el._set.pop.replaceChildren(box);
    });
  }
  function applyCfg(g) {
    var code = cfgCode(g), shown = null, wasOpen = g.els.some(function (el) { return el._set && el._set.pop.classList.contains('is-open'); });
    g.els.forEach(function (el) {
      if (el.matches('section.sec')) el.classList.toggle('alt', g.alt);
      if (!el.hasAttribute('data-cfg')) return;
      var on = el.getAttribute('data-cfg') === code;
      el.hidden = !on;
      if (on) shown = el;
    });
    drawSettings(g);
    closeAnnPops();
    // окно остаётся открытым на показанном сочетании
    if (wasOpen && shown && shown._set) { shown._set.pop.classList.add('is-open'); shown._set.btn.setAttribute('aria-expanded', 'true'); }
    joinSections(g.els[0].parentNode);
    window.dispatchEvent(new Event('resize')); // слайдеры в бывших скрытых сочетаниях пересчитывают ширину
  }
  /* Секция собрана во всех сочетаниях настроек (атрибут data-cfg="ключ=значение|…"), видно одно.
     Окно «Настройки» меняет сочетание и фон; настройки описаны в data-settings у пометки .ann (library/page.py, функция opt). */
  function initAnnotations() {
    var anns = document.querySelectorAll('.ann');
    if (!anns.length) return;
    anns.forEach(function (ann) {
      var idEl = ann.querySelector('.id');
      var conf = JSON.parse(ann.getAttribute('data-settings') || '{"settings":[],"bg":false}');
      var g = { els: [], state: {}, conf: conf, alt: false };
      conf.settings.forEach(function (s) { g.state[s.key] = s.default; });
      for (var el = ann.nextElementSibling; el && !el.matches('.ann, .ann-stop'); el = el.nextElementSibling) { // .ann-stop — вариант на демо-странице, не часть секции
        if (!el.classList.contains('grp')) g.els.push(el);
      }
      g.bg = conf.bg && g.els.some(function (el) { return el.matches('section.sec'); });
      ann._grp = g;
      g.title = (idEl ? idEl.textContent + ' ' : '') + ann.querySelector('.ann-box b').textContent;
      // одна кнопка на секцию с названием; окно — название и настройки
      g.els.forEach(function (el) {
        var b = makeBtn(g.title), p = document.createElement('div');
        b.className = 'ann-tag ann-btn';
        p.className = 'ann-pop set';
        bindPop(b, p);
        el._set = { btn: b, pop: p };
        if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
        el.appendChild(b);
        el.appendChild(p);
      });
      drawSettings(g);
    });
    document.documentElement.classList.add('ann-ready');
    document.addEventListener('click', function (e) {
      if (!e.target.closest('.ann-pop')) closeAnnPops();
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAnnPops(); });
  }
  initAnnotations();

  /* ---------- Библиотека секций: схлопывание отступов соседей с одним фоном ----------
     На обычных страницах это делает CSS (селектор соседей). В библиотеке между секциями стоят
     служебные элементы (пометки, подписи вариантов), поэтому класс sec-join ставим здесь. */
  function joinSections(main) {
    var prev = null;
    Array.prototype.forEach.call(main.children, function (el) {
      if (el.matches('.ann')) { prev = null; return; } // полоса-разделитель между секциями: отступы не схлопываем
      if (el.hidden || el.matches('.grp')) return;
      var isSec = el.matches('section.sec');
      el.classList.remove('sec-join');
      var alt = el.classList.contains('alt');
      if (isSec && prev && prev.alt === alt) el.classList.add('sec-join');
      prev = isSec ? { alt: alt } : null; // hero, подменю и прочее разрывают цепочку
    });
  }
  document.querySelectorAll('main').forEach(function (m) {
    if (!m.querySelector(':scope > .ann')) return;
    // в библиотеке фон секций чередуется: белый, серый, белый, серый…
    var n = 0;
    m.querySelectorAll(':scope > .ann').forEach(function (a) {
      var g = a._grp;
      if (!g || !g.bg) return;
      g.alt = n % 2 === 1;
      g.els.forEach(function (el) { if (el.matches('section.sec')) el.classList.toggle('alt', g.alt); });
      drawSettings(g);
      n++;
    });
    joinSections(m);
  });

  /* ---------- Старт ---------- */
  if (SPA) route(); else initSubnav();
})();

/* Калькулятор выплаты: процент от суммы, но не больше лимита тарифа */
document.querySelectorAll('[data-payout]').forEach(function (box) {
  var pct = +box.dataset.payout, input = box.querySelector('input');
  function rub(n) { return String(n).replace(/\B(?=(\d{3})+$)/g, '\u00a0') + '\u00a0₽'; }
  function draw() {
    var base = Math.round(input.value * pct / 100);
    var debt = (input.value === input.max ? 'от ' : '') + rub(+input.value); // правый край — эта сумма и больше
    box.querySelector('output').textContent = debt;
    input.setAttribute('aria-valuetext', debt);
    box.querySelectorAll('[data-limit]').forEach(function (el) {
      var lim = +el.dataset.limit;
      el.querySelector('b').textContent = rub(Math.min(base, lim));
      el.querySelector('small').textContent = base >= lim ? 'Максимум тарифа' : pct + '% ' + box.dataset.of;
    });
  }
  input.addEventListener('input', draw);
  draw();
});

/* ---------- Список городов: выбранный город в списке ---------- */
(function () {
  function clearPicked(sec) {
    sec.querySelectorAll('[data-city].is-picked').forEach(function (b) { b.classList.remove('is-picked'); b.setAttribute('aria-pressed', 'false'); });
  }
  // фаза перехвата: срабатывает раньше общего обработчика [data-city]; повторный клик по выбранному городу закрывает карточку города
  document.addEventListener('click', function (e) {
    var c = e.target.closest('.geo [data-city]');
    if (!c) return;
    var sec = c.closest('section');
    if (c.classList.contains('is-picked')) {
      e.stopImmediatePropagation();
      clearPicked(sec);
      sec.querySelector('[data-geo-find]').value = '';
      sec.querySelector('.geo-res').textContent = '';
      return;
    }
    clearPicked(sec);
    c.classList.add('is-picked'); c.setAttribute('aria-pressed', 'true');
  }, true);
  document.addEventListener('input', function (e) {
    if (e.target.matches('.geo [data-geo-find]')) clearPicked(e.target.closest('section'));
  });
})();

/* ---------- Шапка: выпадающие окна, окно контактов, мобильное меню, поиск, клавиатура ---------- */
(function () {
  function items(h) { return [].slice.call(h.querySelectorAll('[data-hx]')); }
  function fit(h) {
    var drop = h.querySelector('.hx-drop'), on = drop.querySelector('.hx-pane.is-on');
    if (on) drop.style.height = on.offsetHeight + 'px';
  }
  /* широкое окно (сервисы) — по центру строки, узкое (data-w) — под своим пунктом меню, не выходя за края; не шире строки */
  function place(h, pane, key) {
    var bar = h.querySelector('.hx-bar'), drop = h.querySelector('.hx-drop'), btn = h.querySelector('[data-hx="' + key + '"]');
    var bw = bar.clientWidth, w = Math.min(+pane.getAttribute('data-w') || 1160, bw), left;
    if (pane.getAttribute('data-w')) {
      var r = btn.getBoundingClientRect(), br = bar.getBoundingClientRect();
      left = Math.max(0, Math.min(r.left - br.left - 8, bw - w));
    } else left = (bw - w) / 2;
    pane.style.width = w + 'px';
    drop.style.width = w + 'px';
    drop.style.left = left + 'px';
  }
  function show(h, key) {
    clearTimeout(h._t);
    var prev = h.getAttribute('data-open');
    if (prev === key) return;
    var drop = h.querySelector('.hx-drop'), pane = drop.querySelector('[data-pane="' + key + '"]'), list = items(h);
    var panes = [].slice.call(drop.querySelectorAll('.hx-pane'));
    if (!prev) {
      /* открытие «с нуля»: содержимое, место и высота окна меняются мгновенно, без следов прошлого окна */
      panes.concat(drop).forEach(function (el) { el.style.transition = 'none'; });
      panes.forEach(function (p) { p.classList.remove('is-on', 'from-l', 'from-r'); });
      pane.classList.add('is-on');
      place(h, pane, key);
      fit(h);
      void drop.offsetWidth;
      panes.concat(drop).forEach(function (el) { el.style.transition = ''; });
    } else {
      var dir = list.indexOf(h.querySelector('[data-hx="' + key + '"]')) > list.indexOf(h.querySelector('[data-hx="' + prev + '"]')) ? 1 : -1;
      panes.forEach(function (p) {
        if (p === pane) return;
        var was = p.classList.contains('is-on');
        p.classList.remove('is-on', 'from-l', 'from-r');
        if (was) p.classList.add(dir > 0 ? 'from-l' : 'from-r');
      });
      pane.classList.remove('from-l', 'from-r');
      pane.classList.add(dir > 0 ? 'from-r' : 'from-l'); void pane.offsetWidth; pane.classList.remove('from-l', 'from-r');
      pane.classList.add('is-on');
      place(h, pane, key);
      fit(h);
    }
    list.forEach(function (b) { b.setAttribute('aria-expanded', b.getAttribute('data-hx') === key ? 'true' : 'false'); });
    h.setAttribute('data-open', key);
    h.classList.add('is-open');
    document.documentElement.classList.add('hx-dimmed');
  }
  function hide(h) {
    clearTimeout(h._t);
    if (!h.classList.contains('is-open')) return;
    h.removeAttribute('data-open');
    h.classList.remove('is-open');
    if (!document.querySelector('.hx-cont:not([hidden])')) document.documentElement.classList.remove('hx-dimmed');
    items(h).forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
  }
  document.addEventListener('mouseover', function (e) {
    var h = e.target.closest('.hx');
    if (!h) return;
    clearTimeout(h._t);
    var b = e.target.closest('[data-hx]');
    if (b) show(h, b.getAttribute('data-hx'));
    else if (e.target.closest('.hx-bar .hx-item, .hx-bar .hx-logo, .hx-right')) h._t = setTimeout(function () { hide(h); }, 120);
  });
  document.addEventListener('mouseout', function (e) {
    var h = e.target.closest('.hx');
    if (h && !(e.relatedTarget && h.contains(e.relatedTarget))) h._t = setTimeout(function () { hide(h); }, 200);
  });
  /* окно контактов по клику на телефон */
  function contClose() {
    document.querySelectorAll('.hx-cont:not([hidden])').forEach(function (c) {
      c.hidden = true;
      var b = c.parentNode.querySelector('[data-hx-cont]');
      if (b) b.setAttribute('aria-expanded', 'false');
    });
  }
  document.addEventListener('mouseover', function (e) {
    if (e.target.closest('.hx [data-hx]')) contClose();
  });
  /* мобильное меню (до 959px): окно на весь экран, разделы — аккордеон (details), при открытии все закрыты */
  function menuClose() {
    document.querySelectorAll('.hx-mnav:not([hidden])').forEach(function (m) {
      m.hidden = true;
      var b = m.closest('.hx').querySelector('[data-hx-menu]');
      if (b) { b.setAttribute('aria-expanded', 'false'); b.focus(); }
    });
    document.documentElement.classList.remove('hx-lock');
  }
  window.matchMedia('(min-width:960px)').addEventListener('change', function (e) { if (e.matches) menuClose(); });
  document.addEventListener('click', function (e) {
    var mb = e.target.closest('[data-hx-menu]');
    if (mb) {
      contClose();
      var mn = mb.closest('.hx').querySelector('.hx-mnav');
      mn.querySelectorAll('.hx-acc').forEach(function (d) { d.open = false; });  // при открытии меню все разделы закрыты
      mn.scrollTop = 0;
      mn.hidden = false;
      mb.setAttribute('aria-expanded', 'true');
      document.documentElement.classList.add('hx-lock');
      mn.querySelector('[data-hx-menu-close]').focus();
      return;
    }
    if (e.target.closest('[data-hx-menu-close]')) menuClose();
    else if (e.target.closest('.hx-mnav a')) menuClose();  // переход по ссылке или открытие заявки закрывают меню
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') menuClose(); });
  document.addEventListener('click', function (e) {
    var cb = e.target.closest('[data-hx-cont]');
    if (cb) {
      var c = cb.parentNode.querySelector('.hx-cont'), open = c.hidden;
      contClose();
      document.querySelectorAll('.hx.is-open').forEach(hide);
      if (open) {
        c.hidden = false; cb.setAttribute('aria-expanded', 'true');
        /* затемнение и размытие страницы, как у меню; на телефоне у шторки своё затемнение */
        if (matchMedia('(min-width:768px)').matches) document.documentElement.classList.add('hx-dimmed');
      }
      return;
    }
    if (e.target.closest('[data-hx-cont-close]') || !e.target.closest('.hx-cont')) contClose();
  });
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.hx [data-hx]');
    if (b) { var h = b.closest('.hx'); if (h.getAttribute('data-open') === b.getAttribute('data-hx')) hide(h); else show(h, b.getAttribute('data-hx')); return; }
    if (e.target.closest('.hx-dim')) { document.querySelectorAll('.hx.is-open').forEach(hide); document.documentElement.classList.remove('hx-dimmed'); return; }
    var s = document.querySelector('.hx-search');
    if (!s) return;
    if (e.target.closest('[data-hx-search]')) {
      document.querySelectorAll('.hx.is-open').forEach(hide);
      s._from = e.target.closest('[data-hx-search]');
      s.hidden = false; s.querySelector('input').focus(); return;
    }
    if (!s.hidden && (e.target === s || e.target.closest('[data-hx-close]'))) s.hidden = true;
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    /* Esc закрывает всё и возвращает фокус на кнопку, которая открыла окно */
    var back = null, oc = document.querySelector('.hx-cont:not([hidden])'), s = document.querySelector('.hx-search');
    if (oc) back = oc.parentNode.querySelector('[data-hx-cont]');
    document.querySelectorAll('.hx.is-open').forEach(function (h) {
      if (h.contains(document.activeElement)) back = h.querySelector('[data-hx="' + h.getAttribute('data-open') + '"]');
    });
    if (s && !s.hidden) back = s._from;
    contClose();
    document.querySelectorAll('.hx.is-open').forEach(hide);
    if (s) s.hidden = true;
    if (back) back.focus();
  });
  /* клавиатура: стрелка вниз на пункте открывает окно и переводит фокус на первую ссылку; стрелки ходят по ссылкам окна,
     вверх с первой — назад на пункт; фокус на другом пункте меню переключает окно, фокус вне шапки — закрывает */
  function links(h) { return [].slice.call(h.querySelectorAll('.hx-pane.is-on a')); }
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
    var h = e.target.closest('.hx');
    if (!h) return;
    var b = e.target.closest('.hx-pill [data-hx]');
    if (b && e.key === 'ArrowDown') {
      e.preventDefault();
      show(h, b.getAttribute('data-hx'));
      setTimeout(function () { var l = links(h); if (l[0]) l[0].focus(); }, 30);  // окно становится видимым не сразу
      return;
    }
    if (!e.target.closest('.hx-drop')) return;
    e.preventDefault();
    var list = links(h), i = list.indexOf(e.target);
    if (e.key === 'ArrowDown' && i < list.length - 1) list[i + 1].focus();
    else if (e.key === 'ArrowUp') {
      if (i > 0) list[i - 1].focus();
      else h.querySelector('[data-hx="' + h.getAttribute('data-open') + '"]').focus();
    }
  });
  document.addEventListener('focusin', function (e) {
    var h = e.target.closest('.hx');
    document.querySelectorAll('.hx.is-open').forEach(function (x) { if (x !== h) hide(x); });
    if (!h || !h.classList.contains('is-open') || e.target.closest('.hx-drop')) return;
    var b = e.target.closest('.hx-pill [data-hx]');
    if (b) show(h, b.getAttribute('data-hx')); else hide(h);
  });
})();

/* ---------- Шапка при прокрутке ----------
   У верха страницы шапка уезжает вместе со страницей и не меняет вид. Когда она целиком за краем экрана (y > её высоты),
   становится компактной (is-stuck) — этого не видно. Прокрутка вверх на UP px подряд — выезжает (is-shown), вниз — уезжает обратно
   (пока открыто её окно или меню — остаётся). У самого верха (y <= 4) снова полная.
   html.hx-pinned — шапка выехала и видна: подменю страницы встаёт под неё (--hdr-vis) */
(function () {
  var UP = 400;                                     // столько надо прокрутить вверх, чтобы шапка выехала
  var last = window.scrollY, prev = last, peak = last;  // peak — где началась прокрутка вверх
  function busy(h) {
    return h.classList.contains('is-open') || h.querySelector('.hx-cont:not([hidden]), .hx-mnav:not([hidden])') || h.contains(document.activeElement) && document.activeElement !== document.body;
  }
  function onScroll(show) {
    var y = window.scrollY, d = y - last;
    if (y > prev) peak = y;
    prev = y;
    document.querySelectorAll('.hx').forEach(function (h) {
      var H = parseFloat(getComputedStyle(h).getPropertyValue('--hdr-h')) || 96;  // высота полной шапки
      var shown = h.classList.contains('is-shown');
      if (y <= 4) shown = false;
      else if (show === true || peak - y >= UP && y > H) shown = true;  // вверх на UP px (или фокус с клавиатуры) — выезжает
      else if (d > 4 && y > H && !busy(h)) shown = false;                // вниз за пределами верхней части — уезжает
      h.classList.toggle('is-shown', shown);
      h.classList.toggle('is-stuck', shown || y > H);
      document.documentElement.classList.toggle('hx-pinned', shown);
    });
    if (Math.abs(d) > 4) last = y;
  }
  window.addEventListener('scroll', function () { onScroll(); }, { passive: true });
  /* фокус с клавиатуры на спрятанной шапке — показать её */
  document.addEventListener('focusin', function (e) { if (e.target.closest('.hx')) onScroll(true); });
  onScroll();
})();

/* ---------- Шапка: пункты меню уходят в «Ещё» по одному, когда строке не хватает ширины;
   до 959px (капсулы нет) так же скрывается «Оставить заявку» — она остаётся в меню ---------- */
(function () {
  var ORDER = ['promo', 'company', 'partners', 'clients'];  // кто уходит первым
  function el(h, k) { return h.querySelector('.hx-pill [data-hx="' + k + '"], .hx-pill [data-k="' + k + '"]'); }
  function fitMore(h) {
    var bar = h.querySelector('.hx-bar'), pill = h.querySelector('.hx-pill');
    ORDER.forEach(function (k) { el(h, k).classList.remove('is-out'); });
    h.classList.remove('has-more', 'no-lead');
    var out = [];
    var cs = getComputedStyle(bar), gap = parseFloat(cs.columnGap) || 0;
    var avail = bar.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    var right = h.querySelector('.hx-right');
    if (getComputedStyle(pill).display === 'none') {
      if (h.querySelector('.hx-logo').offsetWidth + gap + right.scrollWidth > avail) h.classList.add('no-lead');
    } else {
      var need = function () {
        return h.querySelector('.hx-logo').offsetWidth + right.offsetWidth + pill.offsetWidth + 2 * gap;
      };
      for (var i = 0; i < ORDER.length && need() > avail; i++) {
        h.classList.add('has-more');
        el(h, ORDER[i]).classList.add('is-out');
        out.push(ORDER[i]);
      }
    }
    h.querySelectorAll('.hx-more-sec').forEach(function (s) { s.hidden = out.indexOf(s.getAttribute('data-sec')) < 0; });
  }
  function all() { document.querySelectorAll('.hx').forEach(fitMore); }
  // сразу, без задержки: подгонка дешёвая, а с задержкой шапка на миг вылезала за край при повороте экрана
  window.addEventListener('resize', all);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(all);
  all();
})();

/* ---------- «Контакты» (contact_rows): копирование почты и реквизитов ---------- */
document.addEventListener('click', function (e) {
  var b = e.target.closest('[data-copy-text],[data-copy-req]');
  if (!b || !navigator.clipboard) return;
  var text = b.dataset.copyText || Array.prototype.map.call(b.closest('.ct-row').querySelectorAll('.ct-req'), function (r) {
    return r.querySelector('dt').textContent.trim() + ': ' + r.querySelector('dd').textContent.trim();
  }).join('\n');
  var t = b.querySelector('span') || b, label = t.dataset.label || (t.dataset.label = t.textContent);
  navigator.clipboard.writeText(text).then(function () {
    t.textContent = 'Скопировано';
    setTimeout(function () { t.textContent = label; }, 2000);
  });
});

/* ---------- Пагинация (по гайду Контура): номера, «Дальше», Ctrl + ← / → (на Mac ⌥), стрелки двигают фокус по номерам ---------- */
(function () {
  function items(cur, total) { /* тот же расчёт, что pager_items в blocks.py */
    var r = [], i, lo, hi;
    if (total <= 7 || (total === 8 && (cur === 4 || cur === 5))) { for (i = 1; i <= total; i++) r.push(i); return r; }
    lo = Math.max(1, cur - 2); hi = Math.min(total, cur + 2);
    if (cur <= 3) { lo = 1; hi = 5; } else if (cur >= total - 2) { lo = total - 4; hi = total; }
    if (lo >= 3) r.push(1, null); else if (lo === 2) r.push(1);
    for (i = lo; i <= hi; i++) r.push(i);
    if (hi <= total - 2) r.push(null, total); else if (hi === total - 1) r.push(total);
    return r;
  }
  function ico(n) { return '<i class="ms" data-i="' + n + '" aria-hidden="true"></i>'; }
  function render(nav, cur) {
    var total = +nav.dataset.total;
    nav.dataset.cur = cur;
    var keys = '<span class="pg-keys" aria-hidden="true">' + (cur > 1 ? ico('arrow_back') : '') + 'Ctrl' + (cur < total ? ico('arrow_forward') : '') + '</span>';
    nav.querySelector('ul').innerHTML = items(cur, total).map(function (p) {
      if (p === null) return '<li class="pg-gap" aria-hidden="true">…</li>';
      if (p === cur) return '<li><span class="pg-cur" aria-current="page">' + p + '</span>' + keys + '</li>';
      return '<li><a class="pg-num" href="#" data-page="' + p + '">' + p + '</a></li>';
    }).join('');
    var nx = nav.querySelector('.pg-next');
    nx.outerHTML = cur < total ? '<a class="pg-next" href="#" data-page="' + (cur + 1) + '">Дальше' + ico('chevron_right') + '</a>'
                               : '<span class="pg-next is-off">Дальше' + ico('chevron_right') + '</span>';
  }
  function go(nav, cur) {
    var total = +nav.dataset.total;
    cur = Math.max(1, Math.min(total, cur));
    if (cur === +nav.dataset.cur) return;
    render(nav, cur);
    /* демо: карточки не меняются, страница возвращается к началу списка */
    var sec = nav.closest('section');
    if (sec) sec.scrollIntoView({ behavior: 'smooth' });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('.pager [data-page]');
    if (!a) return;
    e.preventDefault();
    go(a.closest('.pager'), +a.dataset.page);
  });
  document.addEventListener('keydown', function (e) {
    var mac = /Mac/.test(navigator.platform), mod = mac ? e.altKey : e.ctrlKey;
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    var t = e.target;
    if (mod) { /* на странице одна видимая пагинация (на «Акциях» — на открытой вкладке) */
      if (t.closest && t.closest('input,textarea,select,[contenteditable]')) return;
      var nav = Array.prototype.filter.call(document.querySelectorAll('.pager'), function (n) { return n.offsetParent; })[0];
      if (!nav) return;
      e.preventDefault();
      go(nav, +nav.dataset.cur + (e.key === 'ArrowRight' ? 1 : -1));
      return;
    }
    if (!t.closest || !t.closest('.pager')) return;
    var links = Array.prototype.slice.call(t.closest('.pager').querySelectorAll('.pg-num,.pg-cur'));
    var i = links.indexOf(t.closest('.pg-num,.pg-cur'));
    if (i < 0) return;
    e.preventDefault();
    var n = links[Math.max(0, Math.min(links.length - 1, i + (e.key === 'ArrowRight' ? 1 : -1)))];
    if (n.classList.contains('pg-cur')) n.tabIndex = -1;
    n.focus();
  });
})();

/* ---------- Статья: «Содержание» подсвечивает раздел, который сейчас читают ---------- */
(function () {
  var toc = document.querySelector('.art-toc');
  if (toc) {
    var links = Array.prototype.slice.call(toc.querySelectorAll('a'));
    var heads = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
    var mark = function () {
      var line = window.innerHeight * 0.3, on = 0;
      heads.forEach(function (h, i) { if (h && h.getBoundingClientRect().top <= line) on = i; });
      links.forEach(function (a, i) { a.classList.toggle('is-on', i === on); });
    };
    window.addEventListener('scroll', mark, { passive: true });
    mark();
  }
})();
