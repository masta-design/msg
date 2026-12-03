# -*- coding: utf-8 -*-
"""Библиотека секций прототипа МСГ. Каждая функция = одна секция; номера S01… присваиваются автоматически на странице библиотеки (design/library/page.py)."""
import re

PHONE = '+7 804 700-02-24'
PHONE_TEL = '+78047000224'


# внутреннее имя страницы → папка в design/
FOLDERS = {'home': 'home', 'services': 'our-services', 'realty': 'real-estate', 'home-service': 'home-service', 'checkup': 'checkup',
           'acceptance': 'acceptance', 'appraisal': 'appraisal', 'blocks': 'library', 'consent': 'consent',
           'privacy': 'privacy', 'stub': 'stub',
           # сервисы для авто и для жизни
           'auto': 'auto', 'roadside': 'roadside', 'drive': 'drive-benefit', 'tires': 'tires-wheels',
           'life': 'life', 'fin': 'financial-defender', 'multi': 'multi-protection', 'expert': 'personal-expert', 'legal': 'legal',
           # клиентам, партнёрам, информация, акции
           'howto': 'how-to-get', 'refund': 'refund', 'faq': 'faq', 'sales': 'sales-partner', 'contractor': 'contractor',
           'contacts': 'contacts', 'docs': 'legal-info', 'about': 'about', 'news': 'news', 'article': 'news-article',
           'promo': 'promo', 'promo-clients': 'promo-clients', 'promo-partners': 'promo-partners'}


def L(name, anchor=''):
    """Ссылка на страницу дизайна: каждая страница лежит в своей папке design/<папка>/index.html."""
    if '#' in name:  # 'auto#tirefit' — страница и якорь одной строкой
        name, anchor = name.split('#')
    return '../%s/index.html' % FOLDERS[name] + (('#' + anchor) if anchor else '')


# какие дополнительные поля нужны в заявке на сервис (см. EXTRA_FIELDS)
SERVICE_FIELDS = {'Домовой сервис': ['city'], 'Чекап недвижимости': ['city'], 'Приёмка от застройщика': ['city', 'area', 'keys'],
                  'Оценка недвижимости': ['city', 'bank'], 'Техпомощь на дороге': ['city'], 'Рули с выгодой': ['city'],
                  'Гарантия на шины и диски': ['city'], 'Шиномонтаж': ['city']}


def M(tab='buy', service=None, tariff=None, fields=None):
    """Кнопка открывает окно заявки. tab: buy, cert, partner или ask (форма вопроса). Заголовок окна берётся из текста кнопки.
    fields — дополнительные поля; по умолчанию для заявки на сервис берутся из SERVICE_FIELDS."""
    a = ' data-modal data-modal-tab="%s"' % tab
    if fields is None:
        fields = SERVICE_FIELDS.get(service, []) if tab == 'buy' else []
    if fields:
        a += ' data-modal-fields="%s"' % ' '.join(fields)
    if service:
        a += ' data-modal-service="%s"' % service
    if tariff:
        a += ' data-modal-tariff="%s"' % tariff
    return a


_SUB_RE = re.compile(r'(<p class="(?:lead|muted)[^"]*"[^>]*>|</h[1-6]>\s*<p(?: [^>]*)?>)(.*?)(</p>)', re.S)


def no_dot(html):
    """Правило: подзаголовок из одного предложения — без точки в конце. Подзаголовок — это p.lead, p.muted
    и любой абзац сразу после заголовка (h1–h6). Применяется при сборке ко всему HTML;
    если в тексте несколько предложений, точки остаются."""
    def fix(m):
        inner = m.group(2).rstrip()
        text = re.sub(r'<[^>]+>', '', inner)
        if inner.endswith('.') and not inner.endswith('..') and not re.search(r'[.!?…]\s+\S', text[:-1]):
            inner = inner[:-1]
        return m.group(1) + inner + m.group(3)
    return _SUB_RE.sub(fix, html)


def ph(label, ratio='16x9', cls='', kind='Изображение'):
    r = (' r-' + ratio) if ratio else ''
    return '<div class="ph%s %s"><span>%s: %s</span></div>' % (r, cls, kind, label)


def head(title, lead=None, kicker=None, right=None, tag='h2'):
    k = '<p class="kicker">%s</p>' % kicker if kicker else ''
    l = '<p class="lead">%s</p>' % lead if lead else ''
    r = right or ''
    return '<div class="sec-head"><div>%s<%s>%s</%s>%s</div>%s</div>' % (k, tag, title, tag, l, r)


def sec(inner, id=None, alt=False, h=None):
    cls = 'sec' + (' alt' if alt else '')
    i = ' id="%s"' % id if id else ''
    return '<section class="%s"%s><div class="wrap">%s%s</div></section>' % (cls, i, h or '', inner)


def btn(text, href='#', kind='primary', attrs='', sm=False):
    s = ' btn-sm' if sm else ''
    return '<a class="btn btn-%s%s" href="%s"%s>%s</a>' % (kind, s, href, attrs, text)


def check_list(items, cls='check'):
    return '<ul class="%s">%s</ul>' % (cls, ''.join('<li>%s</li>' % i for i in items))


def slider_nav():
    # пагинация слева, стрелки справа
    return ('<div class="slider-nav"><div class="dots"></div><div class="slider-arrows">'
            '<button class="slider-btn slider-prev" aria-label="Назад">←</button>'
            '<button class="slider-btn slider-next" aria-label="Вперёд">→</button></div></div>')


# ------------------------------------------------------------------ Hero
def hero_media(label, ratio, video=None):
    """Медиа hero: изображение-заглушка или видео. video = 'click' (запуск по кнопке play) или 'auto' (автовоспроизведение без звука)."""
    if not video:
        return ph(label, ratio)
    r = (' r-' + ratio) if ratio else ''
    if video == 'auto':
        inner = '<span>Видео: %s — автовоспроизведение без звука, по кругу</span>' % label
    else:
        inner = '<div><div class="ph-play" role="button" tabindex="0" aria-label="Смотреть видео">▶</div><span>Видео: %s — запуск по клику</span></div>' % label
    return '<div class="ph%s hero-video" data-video="%s">%s</div>' % (r, video, inner)


def hero(variant='A', h1='', lead=None, bullets=None, buttons=None, img=None, price=None, video=None, under=None):
    l = '<p class="lead">%s</p>' % lead if lead else ''
    bl = check_list(bullets) if bullets else ''
    # вариант C — компактный, только заголовок и подзаголовок, без кнопок
    bt = '<div class="btns">%s</div>' % ''.join(buttons) if buttons and variant != 'C' else ''
    if variant == 'D':
        # вариант D — текст, стоимость и изображение; price = (подпись, значение), under — строка под ценой
        u = '<span class="hero-under">%s</span>' % under if under else ''
        pr = ('<div class="hero-price"><span class="caption">%s</span>'
              '<div class="tariff-price">%s</div>%s</div>' % (price + (u,))) if price else ''
        note = '<p class="caption hero-note">%s</p>' % PRICE_NOTE if price else ''
        body = '<div class="hero-body"><h1>%s</h1>%s%s%s%s%s</div>' % (h1, l, bl, pr, bt, note)
        return '<section class="hero"><div class="wrap hero-a">%s%s</div></section>' % (body, hero_media(img, '4x3', video))
    body = '<div class="hero-body"><h1>%s</h1>%s%s%s</div>' % (h1, l, bl, bt)
    if variant == 'A':
        return '<section class="hero"><div class="wrap hero-a">%s%s</div></section>' % (body, hero_media(img, '4x3', video))
    if variant == 'B':
        # изображение на всю ширину экрана, карточка с текстом — в рамках контента
        return ('<section class="hero hero-bleed"><div class="hero-b">%s<div class="wrap"><div class="hero-card">%s</div></div></div></section>'
                % (hero_media(img, None, video), body))
    return '<section class="hero hero-c"><div class="wrap">%s</div></section>' % body


# ------------------------------------------------------------------ Первый экран с двумя входами
def hero_entry(h1, lead, buttons, img, help_title, help_text, foot=None):
    """Главная: большая карточка «выбрать сервис» и меньшая «уже есть сертификат» с телефоном.
    foot — 1–2 короткие строки под карточками."""
    main = ('<div class="he-main"><div class="hero-body"><h1>%s</h1><p class="lead">%s</p><div class="btns">%s</div></div>%s</div>'
            % (h1, lead, ''.join(buttons), ph(img, None)))
    side = ('<aside class="he-help"><h2 class="h3">%s</h2><a class="phone-big" href="tel:%s">%s</a>'
            '<span class="caption">Круглосуточно, бесплатно по России</span><p class="muted">%s</p>%s</aside>'
            % (help_title, PHONE_TEL, PHONE, help_text, btn('Оставить заявку', '#', 'secondary', M('cert'))))
    f = '<div class="wrap"><div class="he-foot">%s</div></div>' % ''.join('<p>%s</p>' % x for x in foot) if foot else ''
    return '<section class="hero"><div class="wrap he">%s%s</div>%s</section>' % (main, side, f)


def _he_bar(help_title, partner):
    """Строка под первым экраном: телефон и заявка по сертификату, справа ссылка партнёрам."""
    p = '<p class="he-bar-p">%s</p>' % partner if partner else ''
    return ('<div class="wrap"><div class="he-bar"><div class="he-bar-h"><b>%s</b><a class="he-bar-tel" href="tel:%s">%s</a>'
            '<a class="link-more" href="#"%s>Оставить заявку</a></div>%s</div></div>' % (help_title, PHONE_TEL, PHONE, M('cert'), p))


def hero_photo(h1, lead, buttons, img=None, help_title=None, caption=None, partner=None):
    """Главная: фото на всю ширину экрана, текст поверх затемнения слева. img — подпись заглушки, без неё фон пустой.
    С help_title под фото строка для владельцев сертификата и ссылка партнёрам, без него ссылка партнёрам стоит под кнопкой."""
    cap = [x for x in (caption, None if help_title else partner) if x]
    c = '<div class="he-cap">%s</div>' % ''.join('<p>%s</p>' % x for x in cap) if cap else ''
    pic = ph(img, None) if img else '<div class="ph"></div>'
    return ('<section class="hero he-photo%s"><div class="he-photo-box">%s<div class="wrap"><div class="hero-body"><h1>%s</h1>'
            '<p class="lead">%s</p><div class="btns">%s</div>%s</div></div></div>%s</section>'
            % ('' if help_title else ' no-bar', pic, h1, lead, ''.join(buttons), c, _he_bar(help_title, partner) if help_title else ''))


def hero_panels(h1, lead, panels, help_title, partner=None):
    """Главная: заголовок в одну строку с подзаголовком, под ним три фотопанели-ссылки.
    panels = [dict(img, title, text, href), ...]."""
    ps = ''.join('<a class="he-panel" href="%s">%s<span class="he-panel-t"><b class="h3">%s <span aria-hidden="true">→</span></b>'
                 '<span>%s</span></span></a>' % (p['href'], ph(p['img'], None), p['title'], p['text']) for p in panels)
    return ('<section class="hero he-tri"><div class="wrap"><div class="he-tri-head"><h1>%s</h1><p class="lead">%s</p></div>'
            '<div class="he-panels">%s</div></div>%s</section>' % (h1, lead, ps, _he_bar(help_title, partner)))


def hero_split(h1, lead, buttons, img, help_title, caption=None, partner=None):
    """Главная: текст слева, крупное фото до правого края экрана, карточка для владельцев сертификата поверх фото."""
    c = '<p class="caption">%s</p>' % caption if caption else ''
    p = '<p class="caption">%s</p>' % partner if partner else ''
    return ('<section class="hero he-split"><div class="he-split-box"><div class="hero-body"><h1>%s</h1><p class="lead">%s</p>'
            '<div class="btns">%s</div><div>%s%s</div></div><div class="he-split-pic">%s<aside class="he-float"><h2 class="h4">%s</h2>'
            '<a class="phone-big" href="tel:%s">%s</a><a class="link-more" href="#"%s>Оставить заявку</a></aside></div></div></section>'
            % (h1, lead, ''.join(buttons), c, p, ph(img, None), help_title, PHONE_TEL, PHONE, M('cert')))


# ------------------------------------------------------------------ Переключатель вариантов (служебный, на время согласования)
def try_variants(items, key='hero', label='Первый экран', active=1):
    """Показывает один из вариантов секции; снизу экрана служебный переключатель. Вариант открывается и по адресу ?<key>=<номер>.
    items = [(подпись, короткая подпись для телефона, html секции), ...]."""
    bar = ''.join('<button type="button" data-try-set="%d" aria-pressed="%s"><span class="tv-l">%s</span><span class="tv-s">%s</span></button>'
                  % (i, 'true' if i == active else 'false', x[0], x[1]) for i, x in enumerate(items))
    body = ''.join('<div class="tv-item" data-try-item="%d"%s>%s</div>' % (i, '' if i == active else ' hidden', x[2]) for i, x in enumerate(items))
    return '<div class="tv" data-try="%s">%s<div class="tv-bar" role="group" aria-label="Варианты: %s">%s</div></div>' % (key, body, label, bar)


# ------------------------------------------------------------------ Выбор по ситуации
def situation_tabs(groups, h=None, id=None, alt=False, cols=3):
    """Вкладки с ситуациями клиента; карточка целиком ведёт на подходящий сервис.
    groups = [(вкладка, [(значок, ситуация, сервис, ссылка), ...]), ...]. Одна группа — карточки без вкладок, cols колонок."""
    grid = lambda items, n: '<div class="grid g%d">%s</div>' % (n, ''.join(
        '<a class="card st-card" href="%s"><span class="ico">%s</span><span class="st-body"><b>%s</b>'
        '<span class="caption">%s</span></span></a>' % (href, ico, t, svc) for ico, t, svc, href in items))
    if len(groups) == 1:
        return sec(grid(groups[0][1], cols), id=id, alt=alt, h=h)
    tabs, panels = '', ''
    for i, (name, items) in enumerate(groups):
        tabs += ('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s</button>'
                 % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, name))
        panels += '<div role="tabpanel" data-panel="%d"%s>%s</div>' % (i, '' if i == 0 else ' hidden', grid(items, cols))
    return sec('<div data-tabs><div class="tab-chips" role="tablist">%s</div>%s</div>' % (tabs, panels), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Направления
def directions(items, h=None, id=None, alt=False, note=None):
    """Крупные карточки направлений со списком сервисов.
    items = [dict(img, title, text, href, links=[(название, ссылка[, цена]), ...])]."""
    cards = ''
    for d in items:
        cards += ('<article class="card dir">%s<div class="dir-body"><h3><a href="%s">%s<span class="arrow" aria-hidden="true"> →</span></a></h3>'
                  '<p class="muted">%s</p><ul class="plain">%s</ul></div></article>'
                  % (ph(d['img'], '3x2'), d['href'], d['title'], d['text'],
                     ''.join('<li><a href="%s">%s</a>%s</li>' % (x[1], x[0], '<span class="caption">%s</span>' % x[2] if len(x) > 2 else '')
                             for x in d['links'])))
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="grid g3">%s</div>%s' % (cards, n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Подменю
def subnav(items, service=None):
    links = ''.join('<a class="sn" href="#%s">%s</a>' % (a, t) for a, t in items)
    return '<nav class="subnav" aria-label="Разделы страницы"><div class="wrap">%s</div></nav>' % links


# ------------------------------------------------------------------ Карточки услуг
def svc_card(c, cat_attr=False):
    cat = '<div class="svc-top"><span class="caption">%s</span></div>' % c['cat'] if c.get('cat') else ''

    price = '<div class="svc-foot"><span class="price">%s</span></div>' % c['price'] if c.get('price') else ''
    img = ph(c['img'], '3x2') if c.get('img') else ''
    da = ' data-cat="%s"' % c['catkey'] if cat_attr else ''
    return ('<a class="card svc" href="%s"%s>%s<div class="svc-body">%s<h3>%s</h3><p class="muted">%s</p>%s</div></a>'
            % (c['href'], da, img, cat, c['title'], c['desc'], price))


def services_grid(items, cols=3, variant='grid', h=None, id=None, alt=False, note=None):
    cols = min(cols, 3)  # сетка в 4 колонки не используется
    cards = ''.join(svc_card(c) for c in items)
    n = '<p class="note-foot">%s</p>' % note if note else ''
    if variant == 'slider':
        inner = '<div class="slider"><div class="slider-track">%s</div>%s</div>%s' % (cards, slider_nav(), n)
    else:
        inner = '<div class="grid g%d">%s</div>%s' % (cols, cards, n)
    return sec(inner, id=id, alt=alt, h=h)


def svc_card_h(c):
    """Горизонтальная карточка сервиса: слева изображение 3:2, справа информация."""
    img = ph(c['img'], '3x2') if c.get('img') else ''
    price = '<div class="svc-foot"><span class="price">%s</span></div>' % c['price'] if c.get('price') else ''
    term = '<span class="caption">%s</span>' % c['term'] if c.get('term') else ''  # «разовая услуга» или «на 1 год»
    return ('<a class="card svc svc-h" href="%s">%s<div class="svc-body">%s<h3>%s</h3><p class="muted">%s</p>%s</div></a>'
            % (c['href'], img, term, c['title'], c['desc'], price))


def _svc_group(title, lead, items, href='#', more=None):
    cards = ''.join(svc_card_h(c) for c in items)
    # href=None — заголовок без ссылки (когда группа показана на странице самого направления)
    h2 = ('<h2><a href="%s">%s<span class="arrow" aria-hidden="true"> →</span></a></h2>' % (href, title)) if href is not None else ('<h2>%s</h2>' % title if title else '')
    # заголовок и подзаголовок необязательны: без них секция состоит только из карточек
    # more = (текст, ссылка) — ссылка справа от заголовка группы
    m = '<a class="link-more" href="%s">%s →</a>' % (more[1], more[0]) if more else ''
    head = ('<div class="svc-group-head"><div>%s%s</div>%s</div>'
            % (h2 if title else '', '<p class="lead">%s</p>' % lead if lead else '', m)) if (title or lead) else ''
    return '<div class="svc-group">%s<div class="svc-stack">%s</div></div>' % (head, cards)


def services_groups(groups, id=None, alt=False, note=None):
    """Одна секция с несколькими группами. Группа: заголовок направления и подзаголовок сверху,
    под ними горизонтальные карточки сервисов в две колонки. groups = [(title, lead, items, href[, (текст, ссылка) справа]), ...]."""
    n = '<p class="note-foot center">%s</p>' % note if note else ''
    return sec(''.join(_svc_group(*g) for g in groups) + n, id=id, alt=alt)


def services_group(title, lead, items, href='#', id=None, alt=False, note=None):
    """Одна группа сервисов в отдельной секции."""
    return services_groups([(title, lead, items, href)], id=id, alt=alt, note=note)


# ------------------------------------------------------------------ Изображение + текст
def img_text(title, paras, img, bullets=None, kicker=None, button=None, id=None, alt=False):
    k = '<p class="kicker">%s</p>' % kicker if kicker else ''
    p = ''.join('<p>%s</p>' % x for x in paras)
    bl = check_list(bullets) if bullets else ''
    b = button or ''
    inner = ('<div class="it"><div class="it-media">%s</div><div class="it-body">%s<h2>%s</h2>%s%s%s</div></div>'
             % (ph(img, '4x3'), k, title, p, bl, b))
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ Что входит
def includes(items, cols=4, h=None, note=None, id=None, alt=False, img=None):
    out = ''
    for it in items:
        icon, title = it[0], it[1]
        desc = it[2] if len(it) > 2 else None
        if isinstance(desc, (list, tuple)):  # перечень пунктов в карточке
            body = '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in desc)
        else:
            body = '<p>%s</p>' % desc if desc else ''
        out += '<div class="card inc"><span class="ico">%s</span><h4>%s</h4>%s</div>' % (icon, title, body)
    n = '<p class="note-foot">%s</p>' % note if note else ''
    # img — широкая картинка 21:9 над сеткой
    top = ph(img, '21x9') if img else ''
    grid = '<div class="grid g%d">%s</div>' % (cols, out)
    if img:
        grid = '<div class="inc-wide">%s%s</div>' % (top, grid)
    return sec('%s%s' % (grid, n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Сноска о ценах (обязательна везде, где показана цена)
PRICE_NOTE = ('* Цены указаны ориентировочно. Стоимость может отличаться в зависимости от региона и канала продажи, '
              'уточняйте у менеджера.')


# ------------------------------------------------------------------ Таблица сравнения
def _table_tabs(cols, rows, totals, buttons):
    """Таблица на узком экране: переключатель столбцов и строки выбранного столбца."""
    tabs, panels = '', ''
    for i, name in enumerate(cols):
        tabs += ('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s</button>'
                 % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, re.sub('<[^>]+>', '', name)))
        out, span, left, val = '', [], 0, ''
        for r in rows:
            if isinstance(r, str):
                out += '<p class="tt-grp">%s</p>' % r
                continue
            c = r[i + 1]
            if isinstance(c, dict):  # объединённая ячейка: значение один раз, под ним список услуг
                span, left, val = [r[0]], c['span'] - 1, c['t'].replace('<br>', ' ')
            elif c is None and left:
                span.append(r[0])
                left -= 1
            else:
                v = '<b class="y">✓</b>' if c is True else '<span class="n">—</span>' if c is False else '<b>%s</b>' % c
                out += '<div class="tt-row"><span>%s</span>%s</div>' % (r[0], v)
            if span and not left:
                out += '<div class="tt-span"><b>%s</b><ul>%s</ul></div>' % (val, ''.join('<li>%s</li>' % x for x in span))
                span = []
        for t in totals:
            out += '<div class="tt-row tt-total"><span>%s</span><b>%s</b></div>' % (t[0], t[i + 1])
        out += '<div class="tt-act">%s</div>' % buttons[i] if buttons else ''
        panels += '<div class="card tt" role="tabpanel" data-panel="%d"%s>%s</div>' % (i, '' if i == 0 else ' hidden', out)
    return '<div class="tbl-tabs" data-tabs><div class="tab-chips" role="tablist">%s</div>%s</div>' % (tabs, panels)


def compare_table(cols, rows, total=None, h=None, note=None, id=None, alt=False, buttons=None, first='Услуга', mobile=False, after=''):
    """total — строка итога или список строк. mobile=True — до 768px вместо таблицы переключатель столбцов,
    mobile='rows' — каждая строка становится блоком «столбец: значение».
    after — готовый HTML под сноской (например, карточки «Как выбрать тариф»)."""
    totals = [] if not total else total if isinstance(total, list) else [total]
    th = '<th>%s</th>' % first + ''.join('<th>%s</th>' % c for c in cols)
    body = ''
    for r in rows:
        if isinstance(r, str):
            body += '<tr class="grp"><td colspan="%d">%s</td></tr>' % (len(cols) + 1, r)
            continue
        cells = '<td>%s</td>' % r[0]
        for c in r[1:]:
            if c is None:
                continue
            if isinstance(c, dict):
                cells += '<td rowspan="%d">%s</td>' % (c['span'], c['t'])
            elif c is True:
                cells += '<td class="y">✓</td>'
            elif c is False:
                cells += '<td class="n">—</td>'
            else:
                cells += '<td data-l="%s">%s</td>' % (re.sub('<[^>]+>', '', cols[len(re.findall('<td', cells)) - 1]), c) if mobile == 'rows' else '<td>%s</td>' % c
        body += '<tr>%s</tr>' % cells
    for t in totals:
        body += '<tr class="total"><td>%s</td>%s</tr>' % (t[0], ''.join('<td>%s</td>' % x for x in t[1:]))
    if buttons:
        body += '<tr class="act"><td></td>%s</tr>' % ''.join('<td>%s</td>' % x for x in buttons)
    n = '<p class="note-foot">%s</p>' % note if note else ''
    inner = ('<div class="tbl-wrap%s"><table class="tbl cols-%d"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>%s%s%s'
             % (' has-tabs' if mobile is True else ' as-rows' if mobile else '', len(cols), th, body,
                _table_tabs(cols, rows, totals, buttons) if mobile is True else '', n, after))
    return sec(inner, id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Детальное описание
def details_list(items, h=None, single=True, note=None, id=None, alt=False, variant='A'):
    """items = [(значок, название, резюме, html), ...]; строка вместо кортежа — заголовок группы."""
    if variant == 'B':
        rows = ''
        for it in items:
            if isinstance(it, str):
                rows += '<p class="dl-grp">%s</p>' % it
                continue
            icon, title, summ, body = it
            rows += ('<div class="dl-row"><div class="dl-head">%s<h4>%s</h4>%s</div><div class="dl-body">%s</div></div>'
                     % (('<span class="ico">%s</span>' % icon) if icon else '', title,
                        '<span class="sum">%s</span>' % summ if summ else '', body))
        n = '<p class="note-foot">%s</p>' % note if note else ''
        return sec('<div class="dlist">%s</div>%s' % (rows, n), id=id, alt=alt, h=h)
    out = ''
    for it in items:
        if isinstance(it, str):
            out += '<p class="dl-grp">%s</p>' % it
            continue
        icon, title, summ, body = it
        o = '' if '<details' in out else ' open'
        out += ('<details%s><summary>%s<span>%s</span>%s</summary><div class="acc-body">%s</div></details>'
                % (o, ('<span class="ico" style="font-size:22px">%s</span>' % icon) if icon else '', title,
                   '<span class="sum">%s</span>' % summ if summ else '', body))
    s = ' data-single' if single else ''
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="acc"%s>%s</div>%s' % (s, out, n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Ситуации
def situations(items, cols=3, h=None, id=None, alt=False, note=None):
    out = ''
    for icon, title, lst in items:
        out += ('<div class="card sit"><div class="sit-head"><span class="ico">%s</span><h4>%s</h4></div>%s</div>'
                % (icon, title, check_list(lst)))
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="grid g%d">%s</div>%s' % (cols, out, n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ О компании
def about_company(title, paras, img, id=None, alt=False):
    """Текст слева, одно изображение 3:2 справа: заголовок и описание."""
    p = ''.join('<p>%s</p>' % x for x in paras)
    inner = ('<div class="about"><div class="it-body"><h2>%s</h2>%s</div><div class="about-media">%s</div></div>'
             % (title, p, ph(img, '3x2')))
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ Заголовок + текст + карточки
def intro_cards(title, paras, cards, button=None, link=None, cols=2, id=None, alt=False):
    """Вверху заголовок слева и текст с кнопкой и ссылкой справа, ниже карточки (иконка, заголовок, описание)."""
    p = ''.join('<p>%s</p>' % x for x in paras)
    acts = '<div class="btns">%s%s</div>' % (button or '', link or '') if (button or link) else ''
    top = '<div class="ic-top"><h2>%s</h2><div class="ic-text">%s%s</div></div>' % (title, p, acts)
    cs = ''.join('<div class="card ic-card"><span class="ico">%s</span><div><h3>%s</h3><p>%s</p></div></div>' % c for c in cards)
    return sec('%s<div class="grid g%d">%s</div>' % (top, cols, cs), id=id, alt=alt)


# ------------------------------------------------------------------ Шаги с картинками
def steps_image(title, lead, items, id=None, alt=False):
    """Вертикальный пошаговый список: линия по центру, картинка и текст чередуются слева и справа. items = [(заголовок, описание, картинка)]."""
    rows = ''
    for i, (t, d, img) in enumerate(items, 1):
        media = '<div class="tl-media">%s</div>' % ph(img, '3x2')
        text = '<div class="tl-text"><h3>%s</h3><p>%s</p></div>' % (t, d)
        left, right = (media, text) if i % 2 else (text, media)
        rows += '<div class="tl-row">%s<span class="step-n">%02d</span>%s</div>' % (left, i, right)
    head_ = ('<div class="sec-head sh-center"><div><h2>%s</h2>%s</div></div>'
             % (title, '<p class="lead">%s</p>' % lead if lead else ''))
    return sec('<div class="tl">%s</div>' % rows, id=id, alt=alt, h=head_)


# ------------------------------------------------------------------ Шаги
def steps(items, h=None, vertical=False, id=None, alt=False):
    out = ''
    for i, (t, d) in enumerate(items, 1):
        if vertical:
            out += '<div class="step"><span class="step-n">%d</span><div><h4>%s</h4><p>%s</p></div></div>' % (i, t, d)
        else:
            out += '<div class="step"><span class="step-n">%d</span><h4>%s</h4><p>%s</p></div>' % (i, t, d)
    return sec('<div class="steps%s">%s</div>' % (' vert' if vertical else '', out), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Преимущества
def advantages(items, h=None, id=None, alt=False):
    cards = ''.join('<div class="adv"><span class="ico">%s</span><h4>%s</h4><p>%s</p></div>' % i for i in items)
    return sec('<div class="grid g%d">%s</div>' % (min(len(items), 4), cards), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Почему МСГ
def why_block(items, figures, title='Почему МСГ', lead=None, id='why', alt=False):
    """Преимущества, цифры компании и ссылка «О компании» в одной секции. items — как в advantages, figures — как в stats."""
    cards = ''.join('<div class="adv"><span class="ico">%s</span><h4>%s</h4><p>%s</p></div>' % i for i in items)
    nums = ''.join('<div class="stat"><b>%s</b><span>%s</span></div>' % i for i in figures)
    return sec('<div class="grid g%d">%s</div><div class="why-nums"><div class="grid g%d">%s</div></div>' % (min(len(items), 4), cards, len(figures), nums),
               id=id, alt=alt, h=head(title, lead, right='<a class="link-more" href="%s">О компании →</a>' % L('about')))


# ------------------------------------------------------------------ Расчёт
def calc(title, paras, rows, total, note=None, button=None, id=None, alt=False):
    """Расчёт по строкам: слева заголовок и пояснение, справа карточка со строками и итогом.
    rows = [(название, пояснение или None, значение)], total = [(название, значение), ...], последняя строка крупнее."""
    r = ''.join('<div class="calc-row"><span>%s%s</span><b>%s</b></div>' % (n, '<small>%s</small>' % d if d else '', v) for n, d, v in rows)
    t = ''.join('<div class="calc-row calc-total%s"><span>%s</span><b>%s</b></div>' % (' last' if i == len(total) - 1 else '', n, v)
                for i, (n, v) in enumerate(total))
    nt = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="calc"><div class="it-body"><h2>%s</h2>%s%s</div><div><div class="card calc-card">%s%s</div>%s</div></div>'
               % (title, ''.join('<p>%s</p>' % p for p in paras), button or '', r, t, nt), id=id, alt=alt)


# ------------------------------------------------------------------ Входит и не входит
def yes_no(yes, no, titles=('Входит', 'Не входит'), h=None, note=None, id=None, alt=False):
    """Две карточки рядом: входит и не входит, подходит и не подходит."""
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="grid g2"><div class="card yn"><h3>%s</h3>%s</div><div class="card yn"><h3>%s</h3>%s</div></div>%s'
               % (titles[0], check_list(yes), titles[1], check_list(no, 'check dash'), n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Карточки с подробностями
def detail_cards(items, h=None, note=None, id=None, alt=False, cols=3):
    """Карточка с проблемами раскрывается в описание услуги. items = [(значок, заголовок, лимит, [пункты], html подробностей)]."""
    cards = ''.join('<details class="card dc"><summary><span class="dc-head"><span class="ico">%s</span><span><b>%s</b><span class="caption">%s</span></span></span>'
                    '<span class="dc-list">%s</span><span class="dc-more">Подробнее</span></summary><div class="dc-body">%s</div></details>'
                    % (i, t, lim, ''.join('<span>%s</span>' % x for x in pts), body) for i, t, lim, pts, body in items)
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="grid g%d">%s</div>%s' % (cols, cards, n), id=id, alt=alt, h=h)


def work_cards(items, h=None, note=None, id=None, alt=False, cols=3):
    """Карточка услуги: заголовок, список работ, кнопка «Подробнее». Кнопка открывает окошко рядом, поверх страницы, без затемнения.
    items = [(значок, заголовок, [работы], html окошка или [html, html] для окошка в две колонки), ...]."""
    cards = ''
    for k, (i, t, pts, more) in enumerate(items, 1):
        wide = isinstance(more, (list, tuple))
        body = ''.join('<div>%s</div>' % x for x in (more if wide else [more]))
        pid = '%s-pop-%d' % (id or 'wc', k)
        cards += ('<article class="card wc"><h3 class="dc-head"><span class="ico">%s</span><b>%s</b></h3><div class="dc-list">%s</div>'
                  '<div class="pop"><button type="button" class="dc-more" data-pop aria-expanded="false" aria-controls="%s">Подробнее</button>'
                  '<div class="pop-box%s" id="%s" role="group" aria-label="%s" hidden><button type="button" class="pop-x" data-pop-close aria-label="Закрыть">×</button>%s</div></div></article>'
                  % (i, t, ''.join('<span>%s</span>' % x for x in pts), pid, ' wide' if wide else '', pid, t, body))
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="grid g%d">%s</div>%s' % (cols, cards, n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Строка-ссылка
def strip(text, link, icon=None, id=None, alt=False):
    """Узкая строка с одной ссылкой, например вход для партнёров на страницах физлиц. link = (текст, ссылка)."""
    i = '<span class="ico">%s</span>' % icon if icon else ''
    return sec('<div class="strip">%s<p>%s</p><a class="link-more" href="%s">%s →</a></div>' % (i, text, link[1], link[0]), id=id, alt=alt)


# ------------------------------------------------------------------ Путь в одну строку
def flow(items, h=None, id=None, alt=False):
    """Короткий процесс одной строкой со стрелками: только названия этапов."""
    return sec('<ol class="flow">%s</ol>' % ''.join('<li>%s</li>' % x for x in items), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Цифры
def stats(items, h=None, id=None, alt=True, note=None):
    out = ''.join('<div class="stat"><b>%s</b><span>%s</span></div>' % i for i in items)
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="stats g%d" style="display:grid">%s</div>%s' % (len(items), out, n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Кейс-карточки
def case_card(c):
    """Карточка находки: изображение 3:2, заголовок, стоимость работ, затем рекомендация и риски."""
    cost = ('<p class="case-cost"><span>Стоимость работ</span><b>%s</b></p>' % c['cost']) if c.get('cost') else ''
    return ('<article class="card case">%s<div class="case-body"><h4>%s</h4>%s'
            '<div><h5>Рекомендация</h5><p>%s</p></div><div><h5>Риски</h5><p>%s</p></div></div></article>'
            % (ph(c['img'], '3x2'), c['title'], cost, c['rec'], c['risk']))


def cases(items, h=None, id=None, alt=False):
    """До трёх карточек — сеткой, больше — слайдером с тремя карточками в ряду."""
    cards = ''.join(case_card(c) for c in items)
    if len(items) > 3:
        inner = ('<div class="slider"><div class="slider-track">%s</div>%s</div>'
                 % (cards, slider_nav()))
    else:
        inner = '<div class="grid g%d">%s</div>' % (len(items), cards)
    return sec(inner, id=id, alt=alt, h=h)

# ------------------------------------------------------------------ География
def geography(cities, title, lead, note=None, id=None, alt=False, button=None):
    """Список городов на всю ширину; больше 40 городов — кнопка «Показать все»."""
    many = len(cities) > 40
    lis = ''.join('<li>%s</li>' % c for c in cities)
    more = ('<button class="btn btn-secondary btn-sm" data-more style="margin-top:24px">Показать все города (%d)</button>' % len(cities)
            if many else '')
    n = '<p class="note-foot">%s</p>' % note if note else ''
    b = '<div class="btns" style="margin-top:24px">%s</div>' % button if button else ''
    return sec('<div class="geo-wrap"><ul class="plain cities cities-lg%s">%s</ul>%s%s%s</div>' % (' more' if many else '', lis, more, n, b),
               id=id, alt=alt, h=head(title, lead))


# ------------------------------------------------------------------ География по услугам
def geo_tabs(groups, title, lead=None, note=None, id=None, alt=False, search=False):
    """Несколько списков городов в одной секции: вкладки-чипы с числом городов. groups = [(название, [города]), ...].
    search=True — поле «Ваш город»: показывает, какие из услуг там есть (данные берутся из этих же списков)."""
    find = ('<div class="geo-find"><div class="field"><label for="geo-city">Ваш город</label><input id="geo-city" type="search" autocomplete="off" '
            'placeholder="Начните вводить название" data-geo-find></div><div class="geo-res" aria-live="polite"></div></div>') if search else ''
    tabs, panels = '', ''
    for i, (name, cities) in enumerate(groups):
        tabs += ('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s <span class="count">%d</span></button>'
                 % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, name, len(cities)))
        many = len(cities) > 40
        more = ('<button type="button" class="btn btn-secondary btn-sm" data-more style="margin-top:24px">Показать все города (%d)</button>' % len(cities)
                if many else '')
        panels += ('<div class="geo-wrap" role="tabpanel" data-panel="%d"%s><ul class="plain cities cities-lg%s">%s</ul>%s</div>'
                   % (i, '' if i == 0 else ' hidden', ' more' if many else '', ''.join('<li>%s</li>' % c for c in cities), more))
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('%s<div data-tabs><div class="tab-chips" role="tablist">%s</div>%s</div>%s' % (find, tabs, panels, n), id=id, alt=alt, h=head(title, lead))


# ------------------------------------------------------------------ Контакты
def contact_cards(items, h=None, id=None, alt=False):
    """Способы связи: значок, назначение, крупная ссылка или значение, пояснение. items = [(ico, title, value_html, desc), ...]."""
    cards = ''.join('<div class="card contact"><span class="ico">%s</span><h4>%s</h4><div class="contact-v">%s</div><p class="muted small">%s</p></div>' % i
                    for i in items)
    return sec('<div class="grid g3">%s</div>' % cards, id=id, alt=alt, h=h)


def offices(items, h=None, id=None, alt=False):
    """Офисы: карта 16:9, город, адрес и пояснения. items = [(город, адрес, [строки])]."""
    cards = ''.join('<article class="card office">%s<div class="office-body"><h3>%s</h3><p>%s</p>%s</div></article>'
                    % (ph('офис на карте, %s' % c, '16x9', kind='Карта'), c, a, ''.join('<p class="muted small">%s</p>' % x for x in lines))
                    for c, a, lines in items)
    return sec('<div class="grid g%d">%s</div>' % (max(2, min(len(items), 3)), cards), id=id, alt=alt, h=h)


def requisites(rows, h=None, note=None, id=None, alt=False):
    """Реквизиты: пары «название — значение» и кнопка копирования всего списка."""
    dl = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % r for r in rows)
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="reqs"><dl>%s</dl><button type="button" class="btn btn-secondary" data-copy>Скопировать реквизиты</button></div>%s' % (dl, n),
               id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Карточки акций
def offer_cards(items, h=None, note=None, id=None, alt=False, demo=True):
    """Акции: изображение 3:2, срок, заголовок, описание, условия списком и кнопка.
    items = [dict(img, until, title, text, terms=[...], button)]."""
    cards = ''
    for c in items:
        terms = '<div><h5>Условия</h5><ul>%s</ul></div>' % ''.join('<li>%s</li>' % t for t in c['terms']) if c.get('terms') else ''
        cards += ('<article class="card offer">%s<div class="offer-body"><span class="caption">%s%s</span><h3>%s</h3><p class="muted">%s</p>%s'
                  '<div class="offer-foot">%s</div></div></article>'
                  % (ph(c['img'], '3x2'), c['until'], ', демо' if demo else '', c['title'], c['text'], terms, c['button']))
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="grid g3">%s</div>%s' % (cards, n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Карточки новостей
def news_cards(items, h=None, id=None, alt=False, demo=True):
    """Новости: изображение 3:2, дата и рубрика, заголовок, анонс. Карточка целиком — ссылка.
    items = [dict(img, date, tag, title, text, href)]."""
    cards = ''.join('<a class="card svc" href="%s">%s<div class="svc-body"><span class="caption">%s, %s%s</span><h3>%s</h3><p class="muted">%s</p></div></a>'
                    % (c['href'], ph(c['img'], '3x2'), c['date'], c['tag'], ', демо' if demo else '', c['title'], c['text']) for c in items)
    return sec('<div class="grid g3">%s</div>' % cards, id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Галерея
def gallery(items, variant='B', h=None, id=None, alt=False, cols=4):
    if variant == 'A':
        slides = ''.join('<figure class="gal-item">%s<figcaption>%s</figcaption></figure>' % (ph(i, '21x9'), c) for i, c in items)
        thumbs = ''.join('<button aria-label="Слайд %d">%s</button>' % (k + 1, ph(i, '4x3')) for k, (i, c) in enumerate(items))
        inner = ('<div><div class="slider one"><div class="slider-track">%s</div>%s</div><div class="gal-thumbs">%s</div></div>'
                 % (slides, slider_nav(), thumbs))
    else:
        inner = '<div class="grid g%d">%s</div>' % (cols, ''.join(
            '<figure class="gal-item">%s<figcaption>%s</figcaption></figure>' % (ph(i, '4x3'), c) for i, c in items))
    return sec(inner, id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Видео
def video(label, title, desc=None, points=None, variant='split', id=None, alt=False):
    v = ('<div class="video"><div class="ph r-16x9"><div><div class="ph-play">▶</div><span>Видео: %s</span></div></div></div>' % label)
    d = '<p class="muted">%s</p>' % desc if desc else ''
    p = check_list(points) if points else ''
    if variant == 'wide':
        return sec(v, id=id, alt=alt, h=head(title, desc))
    inner = '<div class="video-split">%s<div class="it-body"><h2>%s</h2>%s%s</div></div>' % (v, title, d, p)
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ Отзывы
def reviews(items, h=None, csi=None, id=None, alt=False, demo=True):
    out = ''
    for r in items:
        name, city, svc, text, date = r
        ini = ''.join(x[0] for x in name.split()[:2])
        out += ('<article class="card rev"><div class="rev-who"><span class="ava">%s</span><div><b>%s</b><div class="caption">%s</div></div></div>'
                '<div class="stars">★★★★★</div><p>%s</p><div class="caption">%s, %s%s</div></article>'
                % (ini, name, city, text, svc, date, ', демо' if demo else ''))
    return sec('<div class="slider"><div class="slider-track">%s</div>%s</div>' % (out, slider_nav()), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ FAQ
def faq(items, h=None, id=None, alt=False, service=None, ask=True):
    """ask=False — без плашки «Не нашли ответ?» (когда на странице несколько групп вопросов)."""
    out = ''.join('<details%s><summary><span>%s</span></summary><div class="acc-body"><p>%s</p></div></details>'
                  % (' open' if i == 0 else '', q, a) for i, (q, a) in enumerate(items))
    if not ask:
        return sec('<div class="acc" data-single>%s</div>' % out, id=id, alt=alt, h=h)
    ask = ('<aside class="ask"><span class="ico">💬</span><h4>Не нашли ответ?</h4><p class="muted">Задайте вопрос, и специалист ответит '
           'по телефону, в мессенджере или на почту.</p>%s</aside>' % btn('Задать вопрос', '#', 'primary', M('ask', service)))
    return sec('<div class="faq-grid"><div class="acc" data-single>%s</div>%s</div>' % (out, ask), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Документы
def documents(items, h=None, id=None, alt=False):
    """Компактные карточки-ссылки в 3 колонки: значок, название, формат и редакция, «Скачать»."""
    # третий элемент — ссылка на файл (необязательно)
    cards = ''.join('<a class="card doc" href="%s"%s><span class="ico">📄</span><b>%s</b><span class="meta">%s</span>'
                    '<span class="doc-dl">Скачать</span></a>'
                    % ((d[2], ' target="_blank" rel="noopener"', d[0], d[1]) if len(d) > 2 else ('#', '', d[0], d[1])) for d in items)
    return sec('<div class="grid g3 docs">%s</div>' % cards, id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Файлы и документы
def file_list(items, h=None, id=None, alt=False):
    """Документы разных форматов (1–5 шт.). Карточка целиком — ссылка, файл открывается в новой вкладке.
    items = [dict(title, caption, type, size, date, href='#')], дата в формате дд.мм.гггг."""
    cards = ''
    for f in items:
        cards += ('<a class="card file" href="%s" target="_blank" rel="noopener">'
                  '<span class="file-type">%s</span>'
                  '<span class="file-body"><span class="file-title">%s</span><p class="muted small">%s</p>'
                  '<span class="file-meta">%s, %s</span></span></a>'
                  % (f.get('href', '#'), f['type'], f['title'], f['caption'], f['size'], f['date']))
    return sec('<div class="grid g2">%s</div>' % cards, id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Форма (G04)
SERVICE_NAMES = ['Домовой сервис', 'Чекап недвижимости', 'Приёмка от застройщика', 'Оценка недвижимости', 'Техпомощь на дороге', 'Рули с выгодой',
                 'Гарантия на шины и диски', 'Шиномонтаж', 'Финансовый защитник', 'МультиЗащита', 'Личный эксперт для самозанятых', 'Юридическая помощь']


def field(label, name, req=False, kind='text', hint='', cls=''):
    r = ' <i>*</i>' if req else ''
    q = ' required' if req else ''
    if kind == 'area':
        inp = '<textarea name="%s" placeholder="%s"%s></textarea>' % (name, hint, q)
    elif kind == 'service':
        inp = '<select name="%s"%s><option value="">Выберите сервис</option>%s</select>' % (name, q, ''.join('<option>%s</option>' % x for x in SERVICE_NAMES))
    else:
        inp = '<input name="%s" type="%s" placeholder="%s"%s>' % (name, kind, hint, q)
    return '<div class="field%s"><label>%s%s</label>%s</div>' % ((' ' + cls) if cls else '', label, r, inp)


_PHONE_F = lambda: field('Телефон', 'phone', True, 'tel', '+7 ___ ___-__-__')
_MAIL_F = lambda req=False: field('E-mail', 'email', req, 'email', 'name@mail.ru')
_ROW = lambda a, b: '<div class="row2">%s%s</div>' % (a, b)

# Дополнительные поля заявки: показываются у тех сервисов, где от них зависит ответ (SERVICE_FIELDS).
EXTRA_FIELDS = {'city': field('Город', 'city', True, hint='Например, Казань'), 'area': field('Площадь, м²', 'area', kind='number', hint='Например, 54'),
                'keys': field('Дата передачи ключей', 'keys', kind='date'), 'bank': field('Банк', 'bank', hint='Куда нужен отчёт')}


def extras(names=None):
    """names=None — все поля скрыты, нужные показывает окно заявки; иначе только перечисленные."""
    hide = ' hidden' if names is None else ''
    return '<div class="extras"%s>%s</div>' % (hide, ''.join(
        '<div data-extra="%s"%s>%s</div>' % (k, hide, EXTRA_FIELDS[k]) for k in (EXTRA_FIELDS if names is None else names)))


def svc_line(service=None):
    """Строка «Сервис: …» в форме. Без сервиса скрыта, её заполняет окно заявки."""
    return '<p class="form-svc"%s>Сервис: <b>%s</b></p>' % ('' if service else ' hidden', service or '')


def ask_fields(extra=''):
    """Форма вопроса: вопрос, имя и способ ответа; контактное поле зависит от способа."""
    seg = ''.join('<label><input type="radio" name="reply" value="%s"%s><span>%s</span></label>' % (v, ' checked' if v == 'call' else '', t)
                  for v, t in (('call', 'Звонок'), ('chat', 'Мессенджер'), ('mail', 'E-mail')))
    return (field('Ваш вопрос', 'question', True, 'area', 'Опишите ситуацию или спросите об условиях') + extra + field('Имя', 'name', True)
            + '<div class="field"><span class="field-l">Как ответить</span><div class="seg" role="radiogroup" aria-label="Как ответить">%s</div></div>' % seg
            + '<div data-reply="call">%s</div>' % _PHONE_F()
            + '<div data-reply="chat" hidden>%s</div>' % _ROW(
                '<div class="field"><label>Мессенджер</label><select name="messenger"><option>Telegram</option><option>MAX</option></select></div>',
                field('Телефон в мессенджере', 'chat', True, 'tel', '+7 ___ ___-__-__'))
            + '<div data-reply="mail" hidden>%s</div>' % _MAIL_F(True))


# Виды форм: обычная заявка, партнёр по продажам, исполнитель услуг, заявление на возврат, вопрос.
# Поля партнёра, исполнителя и возврата — по ответам клиента от 02.12.2026.
FORM_KINDS = {
    'sales': (lambda: (_ROW(field('Юридическое наименование', 'company', True), field('ИНН', 'inn', True))
                       + _ROW(field('Контактное лицо', 'name', True), _PHONE_F()) + _MAIL_F(True)
                       + field('Интересующий продукт', 'product', kind='service')),
              'Отправить заявку', 'Сервисный отдел МСГ свяжется с вами и обсудит условия.'),
    'contractor': (lambda: (_ROW(field('Юридическое наименование', 'company', True), field('ИНН', 'inn', True))
                            + _ROW(field('Контактное лицо', 'name', True), _PHONE_F()) + _MAIL_F(True)
                            + field('Какие услуги выполняете', 'works', True, 'area', 'Перечислите услуги и города')),
                   'Отправить заявку', 'Сервисный отдел МСГ свяжется с вами и обсудит условия.'),
    'refund': (lambda: (field('ФИО', 'name', True) + _ROW(_PHONE_F(), field('Номер сертификата', 'cert', True, hint='Например, ДС-000123'))
                        + field('Причина расторжения', 'reason', True, 'area', 'Опишите причину в свободной форме')),
               'Отправить заявление', 'Оператор свяжется с вами, проверит данные и расскажет о следующих шагах.'),
    'ask': (ask_fields, 'Отправить вопрос', 'Ответим выбранным способом в течение 30 минут в рабочее время.'),
}
OK_TITLES = {'refund': 'Заявление принято', 'ask': 'Вопрос отправлен'}


def _agree():
    # согласие и политика — разные документы; открываются в новой вкладке, чтобы не терять заполненную форму
    doc = lambda text, page: '<a href="%s" target="_blank" rel="noopener">%s</a>' % (L(page), text)
    return ('<label class="agree"><input type="checkbox" required> <span>Даю %s в соответствии с %s</span></label>'
            % (doc('согласие на обработку персональных данных', 'consent'), doc('Политикой обработки персональных данных', 'privacy')))


def form_fields(service=None, modal=False, kind=None, fields=None):
    need = SERVICE_FIELDS.get(service, []) if fields is None else fields
    ex = extras() if modal else extras(need) if need else ''
    if kind:
        fields, send, ok = FORM_KINDS[kind]
        body = svc_line(service) + ask_fields(ex) if kind == 'ask' else fields()
        return ('<form class="form" novalidate>%s%s<button class="btn btn-primary btn-block" type="submit">%s</button></form>'
                '<div class="success"><span class="ok">✓</span><h3>%s</h3><p class="muted">%s</p>'
                '<button class="btn btn-secondary" type="button" data-reset>Отправить ещё одну</button></div>'
                % (body, _agree(), send, OK_TITLES.get(kind, 'Заявка принята'), ok))
    cert = ('<div class="field only-cert"><label>Номер сертификата</label><input name="cert" placeholder="Например, ДС-000123"></div>'
            if modal else '')
    # поля вкладки «Партнёрство» — те же, что на странице «Стать партнёром по продажам»
    partner = (('<div class="only-partner">%s</div>' % _ROW(field('Юридическое наименование', 'company', True), field('ИНН', 'inn', True)),
                field('Интересующий продукт', 'product', kind='service', cls='only-partner')) if modal else ('', ''))
    return ('<form class="form" novalidate>%s%s'
            '<div class="row2"><div class="field"><label>Имя <i>*</i></label><input name="name" required autocomplete="name"></div>'
            '<div class="field"><label>Телефон <i>*</i></label><input name="phone" type="tel" placeholder="+7 ___ ___-__-__" required></div></div>'
            '<div class="field"><label>E-mail</label><input name="email" type="email" placeholder="name@mail.ru"></div>%s%s%s'
            '<div class="field"><label>Комментарий</label><textarea name="comment" placeholder="Опишите ситуацию или вопрос"></textarea></div>'
            '%s<button class="btn btn-primary btn-block" type="submit">Отправить заявку</button>%s</form>'
            '<div class="success"><span class="ok">✓</span><h3>Заявка принята</h3><p class="muted">Свяжемся с вами в течение 30 минут в рабочее время.</p>'
            '<button class="btn btn-secondary" type="button" %s>%s</button></div>'
            % (svc_line(service), partner[0], ex, partner[1], cert, _agree(),
               ('<p class="form-hint">Срочная помощь по сертификату: <a href="tel:%s">%s</a>, круглосуточно</p>' % (PHONE_TEL, PHONE)) if modal else '',
               'data-close' if modal else 'data-reset', 'Закрыть' if modal else 'Отправить ещё одну'))


def modal_html():
    return ('<div class="modal" id="modal" role="dialog" aria-modal="true" aria-labelledby="modal-t"><div class="modal-box">'
            '<button class="modal-x" aria-label="Закрыть">×</button><h3 id="modal-t">Оставить заявку</h3>'
            '<p class="muted" id="modal-s" style="margin-top:6px">Перезвоним, ответим на вопросы и поможем подобрать сервис</p>'
            '<div class="mtabs" role="tablist"><button data-mtab="buy" class="is-active">Хочу подключить сервис</button>'
            '<button data-mtab="cert">Уже есть сертификат</button><button data-mtab="partner">Партнёрство</button></div>'
            '<div class="form-wrap fw-main" style="margin-top:20px">%s</div><div class="form-wrap fw-ask" style="margin-top:20px">%s</div></div></div>'
            % (form_fields(modal=True), form_fields(modal=True, kind='ask')))


def lead_form(title, text, bullets=None, service=None, id='form', alt=True, kind=None, email=None, fields=None):
    """kind — вид формы из FORM_KINDS; email = (адрес, подпись) показывается вместо телефона;
    fields — дополнительные поля, по умолчанию из SERVICE_FIELDS."""
    b = check_list(bullets) if bullets else ''
    contact = ('<a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span>' % (PHONE_TEL, PHONE)
               if not email else '<a class="phone-big" href="mailto:%s">%s</a><span class="caption">%s</span>' % (email[0], email[0], email[1]))
    inner = ('<div class="lead-sec"><div class="it-body"><h2>%s</h2><p class="lead">%s</p>%s'
             '<div class="phone-box">%s</div></div>'
             '<div class="card form-card form-wrap">%s</div></div>' % (title, text, b, contact, form_fields(service, kind=kind, fields=fields)))
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ CTA
def cta(title, sub=None, button=None, phone=True, icon=None, id=None, alt=False):
    i = '<span class="ico">%s</span>' % icon if icon else ''
    s = '<p class="muted">%s</p>' % sub if sub else ''
    p = '<a class="tel" href="tel:%s">%s</a>' % (PHONE_TEL, PHONE) if phone else ''
    inner = ('<div class="cta">%s<div class="cta-body"><h3>%s</h3>%s</div>%s%s</div>'
             % (i, title, s, p, button or ''))
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ Сертификат
def cert_block(service=None, id='cert', alt=False):
    st = [('Позвоните или оставьте заявку', 'Колл-центр работает круглосуточно, без выходных.'),
          ('Назовите данные сертификата', 'Подготовьте номер сертификата, ФИО и телефон. Номер указан в письме, которое пришло после покупки.'),
          ('Специалист решит вопрос', 'Он позвонит, согласует время и организует помощь.')]
    s = ''.join('<div><span class="step-n">%d</span><div><h4>%s</h4><p class="muted small">%s</p></div></div>' % (i, a, b)
                for i, (a, b) in enumerate(st, 1))
    inner = ('<div class="cert"><div class="it-body"><h2>Уже есть сертификат МСГ?</h2>'
             '<a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span>'
             '<div class="btns">%s</div></div>'
             '<div class="cert-steps">%s</div></div>'
             % (PHONE_TEL, PHONE, btn('Оставить заявку', '#', 'primary', M('cert', service)), s))
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ Как подключить и как пользоваться
BUY_STEPS = [('Оставьте заявку', 'Перезвоним в течение 30 минут в рабочее время.'),
             ('Обсудите условия', 'Расскажем, что входит, и назовём точную цену.'),
             ('Оплатите', 'Картой или через СБП, ссылку пришлёт менеджер.'),
             ('Получите сертификат', 'Он придёт на e-mail: номер, состав услуг и срок.')]
USE_STEPS = [('Позвоните или оставьте заявку', 'Колл-центр принимает обращения круглосуточно.'),
             ('Назовите данные', 'Номер сертификата, ФИО и телефон. Номер указан в письме, которое пришло после покупки.'),
             ('Получите помощь', 'Специалист позвонит, согласует время и решит вопрос.')]


def connect(service=None, buy=None, use=None, buy_btn='Оформить сервис', titles=('Подключить', 'Воспользоваться'), id='connect', alt=False, fields=None):
    """Две колонки: как купить и как получить помощь по сертификату. Заменяет «Как получить помощь» и «Уже есть сертификат?»."""
    col = lambda t, sub, st, foot: (
        '<div class="card cn"><div><h3>%s</h3><p class="muted">%s</p></div><div class="cert-steps">%s</div><div class="cn-foot">%s</div></div>'
        % (t, sub, ''.join('<div><span class="step-n">%d</span><div><h4>%s</h4><p class="muted small">%s</p></div></div>' % (i, a, b)
                           for i, (a, b) in enumerate(st, 1)), foot))
    tel = ('<div class="phone-box"><a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span></div>'
           % (PHONE_TEL, PHONE))
    return sec('<div class="grid g2">%s%s</div>' % (
        col(titles[0], 'Если сертификата ещё нет', buy or BUY_STEPS, btn(buy_btn, '#', 'primary', M('buy', service, fields=fields))),
        col(titles[1], 'Если сертификат уже есть', use or USE_STEPS, tel + btn('Получить помощь', '#', 'secondary', M('cert', service)))),
        id=id, alt=alt, h=head('Как подключить и как пользоваться'))


# ------------------------------------------------------------------ Партнёрам
def partner_block(title, lead, points, id=None, alt=False, kicker='Для бизнеса', button=None, card=False):
    """Кнопка ведёт на «Стать партнёром по продажам»: там условия и форма. button — другая кнопка.
    card=True — блок в серой карточке, для белой секции."""
    pts = ''.join('<div class="pt"><span class="ico">%s</span><div><h4>%s</h4><p>%s</p></div></div>' % p for p in points)
    inner = ('<div class="partner%s"><div class="it-body"><p class="kicker">%s</p><h2>%s</h2><p class="lead">%s</p>'
             '<div class="btns">%s</div></div><div class="grid">%s</div></div>'
             % (' partner-card' if card else '', kicker, title, lead, button or btn('Стать партнёром', L('sales')), pts))
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ Два входа для партнёров
def partner_entries(items, h=None, id=None, alt=False):
    """Два равных входа: продавать сервисы и выполнять услуги. items = [(значок, заголовок, текст, [пункты], кнопка), ...]."""
    cards = ''.join('<article class="card pe"><span class="ico">%s</span><h3>%s</h3><p class="muted">%s</p>%s<div class="pe-foot">%s</div></article>'
                    % (i, t, d, check_list(p), b) for i, t, d, p, b in items)
    return sec('<div class="grid g2">%s</div>' % cards, id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Промо-слайдер
def promo(banners, id=None, alt=False, h=None, demo=False):
    tag = 'h3' if h else 'h2'
    out = ''
    for b in banners:
        out += ('<div class="promo"><div class="promo-body">%s<%s>%s</%s><p class="lead">%s</p>%s</div>%s</div>'
                % ('<span class="caption">Демо</span>' if demo else '', tag, b['title'], tag, b['text'], b['button'], ph(b['img'], '4x3')))
    return sec('<div class="slider one"><div class="slider-track">%s</div>%s</div>' % (out, slider_nav()), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Наши партнёры
def partners_slider(title, lead, logos, id=None, alt=False):
    """Автопрокручивающаяся лента логотипов партнёров. logos — подписи заглушек; лента дублируется для бесшовного цикла."""
    def group(hidden=False):
        items = ''.join('<div class="p-logo">%s</div>' % ph(l, None, '', kind='Лого') for l in logos)
        return '<div class="logos-group"%s>%s</div>' % (' aria-hidden="true"' if hidden else '', items)
    inner = '<div class="logos" aria-label="Логотипы партнёров"><div class="logos-track">%s%s</div></div>' % (group(), group(True))
    return sec(inner, id=id, alt=alt, h=head(title, lead))


# ------------------------------------------------------------------ Текст
def rich_text(html, id=None, alt=False):
    return sec('<div class="rich">%s</div>' % html, id=id, alt=alt)


# ------------------------------------------------------------------ Текст с изображением
def rich_media(html, img, side='left', id=None, alt=False):
    """Форматированный текст и изображение 50 на 50. side: 'left' — картинка слева, 'right' — картинка справа."""
    media = '<div class="rm-media">%s</div>' % ph(img, '4x3')
    text = '<div class="rich rm-text">%s</div>' % html
    cells = media + text if side == 'left' else text + media
    return sec('<div class="rm">%s</div>' % cells, id=id, alt=alt)


# ------------------------------------------------------------------ Примечание (внутри текстовой секции)
def note_block(text, variant='info', link=None):
    i = 'ℹ︎' if variant == 'info' else '⚠︎'
    lk = ' <a href="%s">%s</a>' % link if link else ''
    return '<div class="note%s"><span class="ico">%s</span><span>%s%s</span></div>' % (' warn' if variant == 'warn' else '', i, text, lk)


# ------------------------------------------------------------------ Аннотация для P7
def ann(bid, name, purpose, variants, settings, used, anchor):
    return ('<div class="ann" id="%s"><div class="wrap"><div class="ann-box"><div><span class="id">%s</span><b>%s</b><span>%s</span></div>'
            '<div><b>Варианты</b><span>%s</span></div><div><b>Настройки</b><span>%s</span></div>'
            '<div><b>Где используется</b><span>%s</span></div></div></div></div>'
            % (anchor, bid, name, purpose, variants, settings, used))
