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
      var hdr = root.querySelector('.hdr'), sn = root.querySelector('.subnav');
      var y = el.getBoundingClientRect().top + window.pageYOffset - (hdr && getComputedStyle(hdr).position === 'sticky' ? hdr.offsetHeight : 0) - (sn ? sn.offsetHeight : 0) - 8;
      window.scrollTo({ top: y, behavior: 'smooth' });
    }
  });

  /* ---------- Тень хедера ---------- */
  function onScroll() {
    document.querySelectorAll('.hdr').forEach(function (h) { h.classList.toggle('is-scrolled', window.pageYOffset > 4); });
  }
  window.addEventListener('scroll', onScroll, { passive: true });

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
      }
      sync();
    });
  }

  /* ---------- Меню бургера ---------- */
  function setMenu(hdr, open) {
    var menu = hdr.querySelector('.mnav'), b = hdr.querySelector('.burger');
    if (!menu || !b) return;
    menu.hidden = !open;
    b.textContent = open ? '✕' : '☰';
    b.setAttribute('aria-expanded', open ? 'true' : 'false');
    b.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню');
    document.documentElement.classList.toggle('mnav-open', open);
  }
  function closeMenus() {
    document.querySelectorAll('.hdr').forEach(function (h) { setMenu(h, false); });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.burger');
    if (b) { var h = b.closest('.hdr'); setMenu(h, h.querySelector('.mnav').hidden); return; }
    // переход по ссылке меню или открытие формы закрывают меню
    if (e.target.closest('.mnav a, .hdr [data-modal]')) closeMenus();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var open = document.querySelector('.mnav:not([hidden])');
    if (!open) return;
    var hdr = open.closest('.hdr');
    setMenu(hdr, false);
    hdr.querySelector('.burger').focus();
  });
  window.matchMedia('(min-width: 1025px)').addEventListener('change', function (e) { if (e.matches) closeMenus(); });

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
      var f = modal.querySelector(opened.tab === 'ask' ? 'textarea[name="question"]' : opened.tab === 'partner' ? 'input[name="who"]:checked' : '.fw-main input[name="name"]');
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
    if (t.name === 'status') showParts(t.closest('form'), 'data-status', t.value); // исполнитель: компания, ИП или самозанятый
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
    p.textContent = on ? '❚❚' : '▶';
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
    box.querySelectorAll('[data-tab]').forEach(function (x) {
      var on = x === b;
      x.classList.toggle('is-active', on);
      x.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    box.querySelectorAll('[data-panel]').forEach(function (p) { p.hidden = p.getAttribute('data-panel') !== k; });
  });

  /* ---------- Окошко «Подробнее» рядом с кнопкой ---------- */
  function closePops(except) {
    document.querySelectorAll('[data-pop][aria-expanded="true"]').forEach(function (b) {
      if (b === except) return;
      b.setAttribute('aria-expanded', 'false');
      document.getElementById(b.getAttribute('aria-controls')).hidden = true;
    });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-pop]');
    if (!b) {
      if (e.target.closest('[data-pop-close]') || !e.target.closest('.pop-box')) closePops();
      return;
    }
    closePops(b);
    var box = document.getElementById(b.getAttribute('aria-controls')), open = b.getAttribute('aria-expanded') !== 'true';
    b.setAttribute('aria-expanded', open ? 'true' : 'false');
    box.hidden = !open;
    if (!open) return;
    // снизу не помещается, а сверху (под закреплённым подменю) места хватает — открыть вверх
    box.classList.remove('up');
    var r = b.getBoundingClientRect(), h = box.offsetHeight + 16;
    if (r.bottom + h > window.innerHeight && r.top - h > 64) box.classList.add('up');
  });
  document.addEventListener('keydown', function (e) {
    var b = e.key === 'Escape' && document.querySelector('[data-pop][aria-expanded="true"]');
    if (b) { closePops(); b.focus(); }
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
    document.querySelectorAll('.ann-pop.is-open').forEach(function (p) { if (p !== except) p.classList.remove('is-open'); });
  }
  function makeBgSwitch(sec) {
    var bg = document.createElement('div');
    bg.className = 'ann-bg';
    bg.setAttribute('role', 'group');
    bg.setAttribute('aria-label', 'Фон секции');
    function sync() {
      var isAlt = sec.classList.contains('alt');
      Array.prototype.forEach.call(bg.children, function (b) {
        b.classList.toggle('is-active', (b.getAttribute('data-bg') === 'alt') === isAlt);
      });
    }
    [['', 'Белый'], ['alt', 'Серый']].forEach(function (o) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = o[1];
      b.setAttribute('data-bg', o[0]);
      b.onclick = function (e) {
        e.stopPropagation();
        sec.classList.toggle('alt', o[0] === 'alt');
        sync();
        joinSections(sec.parentNode);
      };
      bg.appendChild(b);
    });
    sync();
    bg._sync = sync;
    return bg;
  }
  function initAnnotations() {
    var anns = document.querySelectorAll('.ann');
    if (!anns.length) return;
    anns.forEach(function (ann) {
      var box = ann.querySelector('.ann-box');
      var code = ann.querySelector('.id').textContent;
      var label = null;
      // секции этой пометки — все соседи до следующей пометки; подпись варианта относится к следующей секции
      for (var el = ann.nextElementSibling; el && !el.classList.contains('ann'); el = el.nextElementSibling) {
        if (el.classList.contains('grp')) continue;
        var vl = el.querySelector(':scope > .var-label');
        if (vl) { label = vl.textContent; el.classList.add('var-src'); continue; }
        var tag = document.createElement('button');
        tag.type = 'button';
        tag.className = 'ann-tag';
        tag.textContent = code + (label ? ' · ' + label : '');
        var pop = document.createElement('div');
        pop.className = 'ann-pop';
        pop.appendChild(box.cloneNode(true));
        tag.onclick = (function (p) { return function (e) { e.stopPropagation(); closeAnnPops(p); p.classList.toggle('is-open'); }; })(pop);
        if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
        el.appendChild(tag);
        el.appendChild(pop);
        // переключатель фона секции (кроме hero)
        if (el.matches('section.sec') && el.querySelector(':scope > .wrap')) el.appendChild(makeBgSwitch(el));
        label = null;
      }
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
      if (el.matches('.ann, .grp') || el.querySelector(':scope > .var-label')) return;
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
    Array.prototype.forEach.call(m.querySelectorAll(':scope > section.sec'), function (s) {
      var bg = s.querySelector(':scope > .ann-bg');
      if (!bg) return;
      s.classList.toggle('alt', n % 2 === 1);
      if (bg._sync) bg._sync();
      n++;
    });
    joinSections(m);
  });

  /* ---------- Старт ---------- */
  if (SPA) route(); else initSubnav();
  onScroll();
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
