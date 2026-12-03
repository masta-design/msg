# -*- coding: utf-8 -*-
"""Библиотека секций прототипа МСГ. Каждая функция = одна секция; номера S01… присваиваются автоматически на странице библиотеки (design/library/page.py)."""
import re

PHONE = '+7 804 700-02-24'
PHONE_TEL = '+78047000224'
PARTNER_MAIL = 'service@msgrf.ru'  # партнёрам и исполнителям клиент просил указывать только её
WORK_HOURS = 'по будням с 9:00 до 18:00 по Москве'  # часы офиса от клиента; будни и часовой пояс демо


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
           'promo': 'promo'}


def L(name, anchor=''):
    """Ссылка на страницу дизайна: каждая страница лежит в своей папке design/<папка>/index.html."""
    if '#' in name:  # 'tires#tirefit' — страница и якорь одной строкой
        name, anchor = name.split('#')
    return '../%s/index.html' % FOLDERS[name] + (('#' + anchor) if anchor else '')


# какие дополнительные поля нужны в заявке на сервис (см. EXTRA_FIELDS)
SERVICE_FIELDS = {'Домовой сервис': ['city'], 'Чекап недвижимости': ['city'], 'Приёмка от застройщика': ['city', 'area', 'keys'],
                  'Оценка недвижимости': ['city', 'bank'], 'Техпомощь на дороге': ['city'], 'Рули с выгодой': ['city'],
                  'Гарантия на шины и диски': ['city'], 'Шиномонтаж': ['city']}


def M(tab='buy', service=None, tariff=None, fields=None, promo=None, who=None):
    """Кнопка открывает окно заявки. tab: buy, cert, partner или ask (форма вопроса). Заголовок окна берётся из текста кнопки.
    fields — дополнительные поля; по умолчанию для заявки на сервис берутся из SERVICE_FIELDS. promo — название акции, оно попадает в заявку.
    who — какая заявка открыта на вкладке «Партнёрство»: sales (продавать) или contractor (выполнять услуги)."""
    a = ' data-modal data-modal-tab="%s"' % tab
    if fields is None:
        fields = SERVICE_FIELDS.get(service, []) if tab == 'buy' else []
    if fields:
        a += ' data-modal-fields="%s"' % ' '.join(fields)
    if service:
        a += ' data-modal-service="%s"' % service
    if tariff:
        a += ' data-modal-tariff="%s"' % tariff
    if promo:
        a += ' data-modal-promo="%s"' % promo
    if who:
        a += ' data-modal-who="%s"' % who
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


def hero(variant='A', h1='', lead=None, bullets=None, buttons=None, img=None, price=None, video=None, under=None, offer=None):
    """under — строка под ценой (D) или под кнопками и текстом (остальные варианты); offer — строка об акции под ценой (D)."""
    l = '<p class="lead">%s</p>' % lead if lead else ''
    bl = check_list(bullets) if bullets else ''
    # вариант C — компактный, только заголовок и подзаголовок, без кнопок
    bt = '<div class="btns">%s</div>' % ''.join(buttons) if buttons and variant != 'C' else ''
    if variant == 'D':
        # вариант D — текст, стоимость и изображение; price = (подпись, значение), under — строка под ценой
        u = ''.join('<span class="hero-under">%s</span>' % x for x in (offer, under) if x)
        pr = ('<div class="hero-price"><span class="caption">%s</span>'
              '<div class="tariff-price">%s</div>%s</div>' % (price + (u,))) if price else ''
        note = '<p class="caption hero-note">%s</p>' % PRICE_NOTE if price else ''
        body = '<div class="hero-body"><h1>%s</h1>%s%s%s%s%s</div>' % (h1, l, bl, pr, bt, note)
        return '<section class="hero"><div class="wrap hero-a">%s%s</div></section>' % (body, hero_media(img, '4x3', video))
    u = '<p class="hero-under">%s</p>' % under if under else ''
    body = '<div class="hero-body"><h1>%s</h1>%s%s%s%s</div>' % (h1, l, bl, bt, u)
    if variant == 'A':
        return '<section class="hero"><div class="wrap hero-a">%s%s</div></section>' % (body, hero_media(img, '4x3', video))
    if variant == 'B':
        # изображение на всю ширину экрана, карточка с текстом — в рамках контента
        return ('<section class="hero hero-bleed"><div class="hero-b">%s<div class="wrap"><div class="hero-card">%s</div></div></div></section>'
                % (hero_media(img, None, video), body))
    return '<section class="hero hero-c"><div class="wrap">%s</div></section>' % body


# ------------------------------------------------------------------ Первый экран с двумя входами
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
def img_text(title, paras, img, bullets=None, kicker=None, button=None, id=None, alt=False, side='left', sub=None, video=False):
    """Изображение 4:3 или видео 16:9 и текст, колонки 50 на 50. side — где медиа: 'left' или 'right'.
    Порядок: надзаголовок, заголовок, абзацы, подзаголовок 3-го уровня (sub), список, кнопка. Обязательны заголовок, абзацы и медиа.
    Пункт списка с заголовком: '<h3>…</h3><p>…</p>', галочки у такого нет.
    Соседние секции ставить с картинкой на разных сторонах. video=True — img описывает ролик."""
    k = '<p class="kicker">%s</p>' % kicker if kicker else ''
    p = ''.join('<p>%s</p>' % x for x in paras)
    h3 = '<h3>%s</h3>' % sub if sub else ''
    bl = check_list(bullets) if bullets else ''
    pic = ('<div class="video"><div class="ph r-16x9"><div><div class="ph-play">▶</div><span>Видео: %s</span></div></div></div>' % img
           if video else ph(img, '4x3'))
    media = '<div class="it-media">%s</div>' % pic
    body = '<div class="it-body">%s<h2>%s</h2>%s%s%s%s</div>' % (k, title, p, h3, bl, button or '')
    return sec('<div class="it">%s</div>' % (media + body if side == 'left' else body + media), id=id, alt=alt)


# ------------------------------------------------------------------ Карточки со значком
def icon_cards(items, cols=3, h=None, note=None, id=None, alt=False, img=None, frame=True):
    """Состав, ситуации, преимущества. items = [(значок, заголовок[, описание или [пункты]]), ...].
    frame=False — без рамок; img — широкая картинка 21:9 над сеткой."""
    out = ''
    for it in items:
        desc = it[2] if len(it) > 2 else None
        if isinstance(desc, (list, tuple)):
            body = '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in desc)
        else:
            body = '<p>%s</p>' % desc if desc else ''
        out += '<div class="%s"><span class="ico">%s</span><h4>%s</h4>%s</div>' % ('card inc' if frame else 'adv', it[0], it[1], body)
    n = '<p class="note-foot">%s</p>' % note if note else ''
    grid = '<div class="grid g%d">%s</div>' % (cols, out)
    if img:
        grid = '<div class="inc-wide">%s%s</div>' % (ph(img, '21x9'), grid)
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
def acc_box(rows):
    """Аккордеон с кнопками «Раскрыть все» и «Закрыть все» справа над списком. Открыть можно сколько угодно пунктов."""
    ctl = ('<div class="acc-all"><button type="button" data-acc-all="open">Раскрыть все</button>'
           '<button type="button" data-acc-all="close">Закрыть все</button></div>')
    return '<div class="acc-box">%s<div class="acc">%s</div></div>' % (ctl, rows)


def details_list(items, h=None, note=None, id=None, alt=False, variant='A'):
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
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec(acc_box(out) + n, id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Аккордеон с заголовком слева
def acc_side(title, lead, items, id=None, alt=False):
    """Слева заголовок и подзаголовок, они закреплены при прокрутке; справа аккордеон: при загрузке открыт первый пункт, открыть можно сколько угодно.
    items = [(название, html), ...]."""
    rows = ''.join('<details%s><summary><span>%s</span></summary><div class="acc-body">%s</div></details>'
                   % (' open' if i == 0 else '', t, body) for i, (t, body) in enumerate(items))
    left = '<div class="acc-side-h"><h2>%s</h2>%s</div>' % (title, '<p class="lead">%s</p>' % lead if lead else '')
    return sec('<div class="acc-side">%s%s</div>' % (left, acc_box(rows)), id=id, alt=alt)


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
    """items = [(название, описание), ...]; строка вместо пары — шаг без описания."""
    out = ''
    for i, it in enumerate(items, 1):
        t, d = (it, None) if isinstance(it, str) else it
        p = '<p>%s</p>' % d if d else ''
        out += ('<div class="step"><span class="step-n">%d</span><div><h4>%s</h4>%s</div></div>' if vertical
                else '<div class="step"><span class="step-n">%d</span><h4>%s</h4>%s</div>') % (i, t, p)
    return sec('<div class="steps%s">%s</div>' % (' vert' if vertical else '', out), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Почему МСГ
def why_block(items, figures, title='Почему МСГ', lead=None, id='why', alt=False):
    """Преимущества, цифры компании и ссылка «О компании» в одной секции. items — как в advantages, figures — как в stats."""
    cards = ''.join('<div class="adv"><span class="ico">%s</span><h4>%s</h4><p>%s</p></div>' % i for i in items)
    nums = ''.join('<div class="stat"><b>%s</b><span>%s</span></div>' % i for i in figures)
    return sec('<div class="grid g%d">%s</div><div class="why-nums"><div class="grid g%d">%s</div></div>' % (min(len(items), 4), cards, len(figures), nums),
               id=id, alt=alt, h=head(title, lead, right='<a class="link-more" href="%s">О компании →</a>' % L('about')))


# ------------------------------------------------------------------ Расчёт
def savings(title, paras, rows, compare, gain, note=None, id=None, alt=False):
    """Расчёт выгоды: цена до и после скидки. rows = [(услуга, скидка, обычная цена, цена со скидкой)],
    compare = [(название, [(слагаемое, сумма), ...], сумма)] — два блока рядом, второй (выгодный) выделен тёмным; gain = (название, сумма)."""
    r = ''.join('<li><span>%s<small>%s</small></span><span class="sv-price"><s>%s</s><b>%s</b></span></li>' % x for x in rows)
    c = ''.join('<div><h4>%s</h4>%s<b>%s</b></div>' % (t, ''.join('<p><span>%s</span><span>%s</span></p>' % p for p in parts), v) for t, parts, v in compare)
    nt = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="calc"><div class="it-body"><h2>%s</h2>%s</div><div><div class="card sv-card"><ul class="sv-rows">%s</ul>'
               '<div class="sv-sum">%s</div><p class="sv-gain"><span>%s</span><b>%s</b></p></div>%s</div></div>'
               % (title, ''.join('<p>%s</p>' % p for p in paras), r, c, gain[0], gain[1], nt), id=id, alt=alt)


# ------------------------------------------------------------------ Условия и калькулятор выплаты
def payout(title, lead, when, steps_, then, how, tariffs, debt, rng, pct=10, what=('Сумма долга', 'от долга'), note=None, id=None, alt=False):
    """Условия выплаты и калькулятор: слева шаги «когда», справа ползунок с суммой долга и выплата по каждому тарифу.
    steps_ = [(условие, пояснение), ...], tariffs = [(название, лимит), ...], debt — сумма при загрузке, rng = (от, до, шаг); «до» — долг, при котором достигнут самый высокий лимит, дальше выплата не растёт. what — подпись суммы и «от чего» процент. Счёт — в app.js, [data-payout]."""
    rub = lambda n: format(n, ',').replace(',', '\u00a0') + '\u00a0₽'
    st = ''.join('<div><span class="step-n">%d</span><div><h4>%s</h4><p class="muted">%s</p></div></div>' % (i, a, b) for i, (a, b) in enumerate(steps_, 1))
    base = debt * pct // 100
    tr = ''.join('<div data-limit="%d"><h4>%s</h4><b>%s</b><small>%s</small></div>'
                 % (lim, t, rub(min(base, lim)), 'Максимум тарифа' if base >= lim else '%d%% %s' % (pct, what[1])) for t, lim in tariffs)
    card = ('<div class="card po-card" data-payout="%d" data-of="%s"><h3>%s</h3>'
            '<label class="po-debt"><span>%s</span><output>%s</output><input type="range" min="%d" max="%d" step="%d" value="%d"></label>'
            '<div class="po-ends"><span>%s</span><span>%s</span></div>'
            '<div class="po-res" aria-live="polite">%s</div></div>'
            % (pct, what[1], how, what[0], rub(debt), rng[0], rng[1], rng[2], debt, rub(rng[0]), rub(rng[1]) + ' и больше', tr))
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="calc"><div class="po-when"><h3>%s</h3><div class="cert-steps">%s</div><p class="po-then">%s</p></div><div>%s%s</div></div>'
               % (when, st, then, card, n), id=id, alt=alt, h=head(title, lead))


# ------------------------------------------------------------------ Входит и не входит
def yes_no(yes, no, titles=('Входит', 'Не входит'), h=None, note=None, id=None, alt=False):
    """Две карточки рядом: входит и не входит, подходит и не подходит."""
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="grid g2"><div class="card yn"><h3>%s</h3>%s</div><div class="card yn"><h3>%s</h3>%s</div></div>%s'
               % (titles[0], check_list(yes), titles[1], check_list(no, 'check dash'), n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Карточки с подробностями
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
def geography(groups, title, lead=None, note=None, id=None, alt=False, button=None, search=False, pick=None):
    """Где доступна услуга. groups — список городов или [(название, [города]), ...]: тогда вкладки-чипы с числом городов.
    Больше 40 городов — ссылка «Показать все города». search=True (для длинных списков) — поле «Ваш город» справа от заголовка, ответ полосой под заголовком.
    button — кнопка под списком; если города нет, поиск показывает её и в ответе.
    pick (нужен search=True) — кнопка заявки для карточки города: города в списке становятся кликабельными, клик открывает ту же карточку, что и поиск."""
    li = '<li><button type="button" data-city>%s</button></li>' if pick else '<li>%s</li>'

    def cities(items):
        many = len(items) > 40
        more = ('<button type="button" class="link-more" data-more style="margin-top:24px">Показать все города (%d)</button>' % len(items)
                if many else '')
        return '<ul class="plain cities cities-lg%s">%s</ul>%s' % (' more' if many else '', ''.join(li % c for c in items), more)
    n = '<p class="note-foot">%s</p>' % note if note else ''
    b = '<div class="btns geo-btn" style="margin-top:24px">%s</div>' % button if button else ''
    find = ('<div class="field geo-find"><label for="geo-city">Ваш город</label><input id="geo-city" type="search" autocomplete="off" '
            'placeholder="Начните вводить название" data-geo-find></div>') if search else None
    res = '<div class="geo-res" aria-live="polite"></div>' if search else ''
    res += '<template class="geo-pick">%s</template>' % pick if pick else ''
    h = head(title, lead, right=find)
    if isinstance(groups[0], str):
        return sec('%s<div class="geo-wrap">%s</div>%s%s' % (res, cities(groups), n, b), id=id, alt=alt, h=h)
    tabs, panels = '', ''
    for i, (name, items) in enumerate(groups):
        tabs += ('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s <span class="count">%d</span></button>'
                 % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, name, len(items)))
        panels += '<div class="geo-wrap" role="tabpanel" data-panel="%d"%s>%s</div>' % (i, '' if i == 0 else ' hidden', cities(items))
    return sec('%s<div data-tabs><div class="tab-chips" role="tablist">%s</div>%s</div>%s%s' % (res, tabs, panels, n, b), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Контакты
def contact_cards(items, h=None, id=None, alt=False, main=None):
    """Способы связи: значок, назначение, крупная ссылка или значение, пояснение. items = [(ico, title, value_html, desc), ...].
    main=(ico, title, текст, крупное значение, подсказка, кнопка) — вариант B: главный способ связи крупным блоком, остальные карточками рядом и ниже;
    desc в нём — <span> с пояснением и ссылки, каждая с новой строки."""
    if main:
        big = ('<div class="card ct-main"><div class="it-body"><span class="ico">%s</span><h2>%s</h2><p>%s</p>%s</div>'
               '<div class="it-body"><p>%s</p>%s</div></div>' % main)
        return sec('<div class="ct-grid">%s%s</div>' % (big, ''.join(
            '<div class="card contact"><span class="ico">%s</span><h4>%s</h4><div class="contact-v">%s</div><div class="muted small ct-links">%s</div></div>' % i
            for i in items)), id=id, alt=alt, h=h)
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


# ------------------------------------------------------------------ Карточки акций и новостей
def post_cards(items, h=None, note=None, id=None, alt=False, demo=True):
    """Изображение 3:2, подпись, заголовок, текст. Новость: date, tag, href — карточка целиком ссылка.
    Акция: until, price (необязательно; (подпись или None, цена до, цена после)), terms (условия, необязательно), button. items = [dict(img, title, text, ...)]."""
    cards = ''
    for c in items:
        cap = c['until'] if c.get('until') else '%s, %s' % (c['date'], c['tag'])
        terms = '<div><h5>Условия</h5><ul>%s</ul></div>' % ''.join('<li>%s</li>' % t for t in c['terms']) if c.get('terms') else ''
        if c.get('price'):
            lb, old, new = c['price']
            terms = '<p class="offer-price">%s<s>%s</s><b>%s</b></p>' % ('<span>%s</span>' % lb if lb else '', old, new) + terms
        foot = '<div class="offer-foot">%s</div>' % c['button'] if c.get('button') else ''
        tag, attr = ('a', ' href="%s"' % c['href']) if c.get('href') else ('article', '')
        cards += ('<%s class="card offer"%s>%s<div class="offer-body"><span class="caption">%s%s</span><h3>%s</h3><p class="muted">%s</p>%s%s</div></%s>'
                  % (tag, attr, ph(c['img'], '3x2'), cap, ', демо' if demo else '', c['title'], c['text'], terms, foot, tag))
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="grid g3">%s</div>%s' % (cards, n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Галерея
def page_tabs(items):
    """Вкладки на всю страницу: переключают все секции под ними. items = [(якорь, название, секции), ...]; ссылка с якорем открывает свою вкладку."""
    chips, panels = '', ''
    for i, (key, name, html) in enumerate(items):
        chips += ('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d" data-tab-id="%s">%s</button>'
                  % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, key, name))
        panels += '<div role="tabpanel" data-panel="%d"%s>%s</div>' % (i, '' if i == 0 else ' hidden', html)
    return '<div class="page-tabs" data-tabs><div class="wrap"><div class="tab-chips" role="tablist">%s</div></div>%s</div>' % (chips, panels)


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
    """ask=False — без плашки «Не нашли ответ?» (когда на странице несколько групп вопросов);
    ask='partner' — для партнёрских страниц: почта сервисного отдела и кнопка к форме заявки внизу."""
    out = ''.join('<details%s><summary><span>%s</span></summary><div class="acc-body"><p>%s</p></div></details>'
                  % (' open' if i == 0 else '', q, a) for i, (q, a) in enumerate(items))
    if not ask:
        return sec(acc_box(out), id=id, alt=alt, h=h)
    text, b = ('Задайте вопрос, и специалист ответит по телефону, в мессенджере или на почту.', btn('Задать вопрос', '#', 'primary', M('ask', service)))
    if ask == 'partner':
        text, b = ('Напишите в сервисный отдел на <a href="mailto:%s">%s</a> или оставьте заявку.' % (PARTNER_MAIL, PARTNER_MAIL),
                   btn('Оставить заявку', '#form', 'primary'))
    ask = '<aside class="ask"><span class="ico">💬</span><h4>Не нашли ответ?</h4><p class="muted">%s</p>%s</aside>' % (text, b)
    return sec('<div class="faq-grid">%s%s</div>' % (acc_box(out), ask), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Документы
def documents(items, h=None, id=None, alt=False):
    """Карточки документов в две колонки: тип файла, название, подпись (необязательно), размер и дата. Карточка целиком — ссылка.
    items = [(название, 'PDF, 320 КБ, от 01.09.2026'[, ссылка]), ...] или [dict(title, caption, type, size, date, href)]."""
    cards = ''
    for f in items:
        if isinstance(f, dict):
            kind, meta = f['type'], '%s, %s' % (f['size'], f['date'])
            title, cap, href = f['title'], f.get('caption'), f.get('href')
        else:
            kind, meta = f[1].split(', ', 1)
            title, cap, href = f[0], None, f[2] if len(f) > 2 else None
        cards += ('<a class="card file" href="%s"%s><span class="file-type">%s</span>'
                  '<span class="file-body"><span class="file-title">%s</span>%s<span class="file-meta">%s</span></span></a>'
                  % (href or '#', ' target="_blank" rel="noopener"' if href else '', kind, title,
                     '<span class="muted small">%s</span>' % cap if cap else '', meta))
    return sec('<div class="grid g2">%s</div>' % cards, id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Форма (G04)
SERVICE_NAMES = ['Домовой сервис', 'Чекап недвижимости', 'Приёмка от застройщика', 'Оценка недвижимости', 'Техпомощь на дороге', 'Рули с выгодой',
                 'Гарантия на шины и диски', 'Шиномонтаж', 'Финансовый защитник', 'МультиЗащита', 'Личный эксперт для самозанятых', 'Юридическая помощь']


def field(label, name, req=False, kind='text', hint='', cls='', tip=None):
    """kind: тип поля ввода, 'area', 'service' (список сервисов) или список вариантов; hint — подсказка внутри поля, tip — строка под ним."""
    r = ' <i>*</i>' if req else ''
    q = ' required' if req else ''
    if kind == 'service':
        kind, hint = SERVICE_NAMES, hint or 'Выберите сервис'
    if isinstance(kind, (list, tuple)):
        inp = '<select name="%s"%s><option value="">%s</option>%s</select>' % (name, q, hint or 'Выберите', ''.join('<option value="%s">%s</option>' % (x, x) for x in kind))
    elif kind == 'area':
        inp = '<textarea name="%s" placeholder="%s"%s></textarea>' % (name, hint, q)
    else:
        inp = '<input name="%s" type="%s" placeholder="%s"%s>' % (name, kind, hint, q)
    t = '<p class="form-hint">%s</p>' % tip if tip else ''
    return '<div class="field%s"><label>%s%s</label>%s%s</div>' % ((' ' + cls) if cls else '', label, r, inp, t)


def seg(label, name, options, cls=''):
    """Переключатель: options = [(значение, подпись), ...], выбран первый."""
    o = ''.join('<label><input type="radio" name="%s" value="%s"%s><span>%s</span></label>' % (name, v, ' checked' if i == 0 else '', t)
                for i, (v, t) in enumerate(options))
    return ('<div class="field"><span class="field-l">%s</span><div class="seg%s" role="radiogroup" aria-label="%s">%s</div></div>'
            % (label, (' ' + cls) if cls else '', label, o))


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
    """Строки «Сервис: …» и «Акция: …» в форме. Пустые скрыты, их заполняет окно заявки."""
    h = '' if service else ' hidden'
    return ('<p class="form-svc"%s><span data-line="service"%s>Сервис: <b>%s</b></span><span data-line="promo" hidden>Акция: <b></b></span></p>'
            % (h, h, service or ''))


def ask_fields(extra=''):
    """Форма вопроса: вопрос, имя и способ ответа; контактное поле зависит от способа."""
    return (field('Ваш вопрос', 'question', True, 'area', 'Опишите ситуацию или спросите об условиях') + extra + field('Имя', 'name', True)
            + seg('Как ответить', 'reply', [('call', 'Звонок'), ('chat', 'Мессенджер'), ('mail', 'E-mail')])
            + '<div data-reply="call">%s</div>' % _PHONE_F()
            + '<div data-reply="chat" hidden>%s</div>' % _ROW(
                '<div class="field"><label>Мессенджер</label><select name="messenger"><option>Telegram</option><option>MAX</option></select></div>',
                field('Телефон в мессенджере', 'chat', True, 'tel', '+7 ___ ___-__-__'))
            + '<div data-reply="mail" hidden>%s</div>' % _MAIL_F(True))


# Виды форм: обычная заявка, партнёр по продажам, исполнитель услуг, заявление на возврат, вопрос.
# Поля партнёра, исполнителя и возврата — по ответам клиента от 02.12.2026. Добавлено по решению пользователя 2026-12-03 (аудит, часть 2):
# статус и города у исполнителя; e-mail, сервис, место покупки и «Не помню номер» у возврата.
# Функция полей получает extra — готовый HTML дополнительных полей (в заявке партнёра он заменяет «Интересующий продукт»).
_PARTNER_OK = 'Сервисный отдел МСГ свяжется с вами в течение 1 рабочего дня и обсудит условия.'


def _contractor(extra=''):
    inn = field('ИНН', 'inn', True)
    org = _ROW(field('Юридическое наименование', 'company', True), inn) + _ROW(field('Контактное лицо', 'name', True), _PHONE_F()) + _MAIL_F(True)
    person = _ROW(field('ФИО', 'name', True), inn) + _ROW(_PHONE_F(), _MAIL_F(True))
    return (seg('Кто вы', 'status', [('org', 'Компания'), ('ip', 'ИП'), ('self', 'Самозанятый')])
            + '<div class="form-part" data-status="org ip">%s</div><div class="form-part" data-status="self" hidden>%s</div>' % (org, person)
            + field('Города', 'cities', True, hint='Например, Казань и Набережные Челны')
            + field('Какие услуги выполняете', 'works', True, 'area', 'Перечислите услуги') + extra)


def _refund(extra=''):
    cert = (field('Номер сертификата', 'cert', True, hint='Например, ДС-000123', tip='Указан в письме, которое пришло после покупки')
            + '<label class="agree"><input type="checkbox" name="nocert" data-nocert> <span>Не помню номер, найдите по ФИО и телефону</span></label>')
    return (field('ФИО', 'name', True, tip='Владельца сертификата')
            + _ROW(field('Телефон', 'phone', True, 'tel', '+7 ___ ___-__-__', tip='Чтобы подтвердить заявление'),
                   field('E-mail для подтверждения', 'email', True, 'email', 'name@mail.ru', tip='Пришлём копию заявления'))
            + _ROW(field('Сервис', 'service', True, SERVICE_NAMES + ['Не помню'], 'Выберите сервис'),
                   field('Где оформляли', 'place', True, ['В МСГ', 'У партнёра']))
            + '<div class="form-part">%s</div>' % cert
            + field('Причина расторжения', 'reason', True, 'area', 'Опишите в свободной форме') + extra)


FORM_KINDS = {
    'sales': (lambda extra='': (_ROW(field('Юридическое наименование', 'company', True), field('ИНН', 'inn', True))
                       + _ROW(field('Контактное лицо', 'name', True), _PHONE_F()) + _MAIL_F(True)
                       + (extra or field('Интересующий продукт', 'product', kind='service'))),
              'Отправить заявку', _PARTNER_OK),
    'contractor': (_contractor, 'Отправить заявку', _PARTNER_OK),
    # номер и дату в data-ref подставляет app.js
    'refund': (_refund, 'Отправить заявление', '<b data-ref></b>Копию пришлём на e-mail. Оператор свяжется с вами, проверит данные и расскажет о следующих шагах.'),
    'ask': (ask_fields, 'Отправить вопрос', 'Ответим выбранным способом в течение 30 минут в рабочее время: %s.' % WORK_HOURS),
}
OK_TITLES = {'refund': 'Заявление принято', 'ask': 'Вопрос отправлен'}


def _agree():
    # согласие и политика — разные документы; открываются в новой вкладке, чтобы не терять заполненную форму
    doc = lambda text, page: '<a href="%s" target="_blank" rel="noopener">%s</a>' % (L(page), text)
    return ('<label class="agree"><input type="checkbox" required> <span>Даю %s в соответствии с %s</span></label>'
            % (doc('согласие на обработку персональных данных', 'consent'), doc('Политикой обработки персональных данных', 'privacy')))


def form_fields(service=None, modal=False, kind=None, fields=None, extra=''):
    """extra — готовый HTML дополнительных полей: список акций, сервис в вопросе, программа для партнёра."""
    need = SERVICE_FIELDS.get(service, []) if fields is None else fields
    ex = extras() if modal else extras(need) if need else ''
    if kind:
        fields, send, ok = FORM_KINDS[kind]
        body = svc_line(service) + ask_fields(ex + extra) if kind == 'ask' else fields(extra)
        return ('<form class="form" novalidate>%s%s<button class="btn btn-primary btn-block" type="submit">%s</button></form>'
                '<div class="success"><span class="ok">✓</span><h3>%s</h3><p class="muted">%s</p>'
                '<button class="btn btn-secondary" type="button" data-reset>Отправить ещё одну</button></div>'
                % (body, _agree(), send, OK_TITLES.get(kind, 'Заявка принята'), ok))
    cert = ('<div class="field only-cert"><label>Номер сертификата</label><input name="cert" placeholder="Например, ДС-000123"></div>'
            if modal else '')
    hours = 'Свяжемся с вами в течение 30 минут в рабочее время: %s.' % WORK_HOURS
    # владельцу сертификата рабочие часы не показываем: колл-центр принимает обращения круглосуточно
    ok = ('<p class="muted not-cert">%s</p><p class="muted only-cert">Оператор свяжется с вами. Если помощь нужна срочно, позвоните: '
          '<a href="tel:%s">%s</a>, круглосуточно.</p>' % (hours, PHONE_TEL, PHONE) if modal else '<p class="muted">%s</p>' % hours)
    return ('<form class="form" novalidate>%s'
            '<div class="row2"><div class="field"><label>Имя <i>*</i></label><input name="name" required autocomplete="name"></div>'
            '<div class="field"><label>Телефон <i>*</i></label><input name="phone" type="tel" placeholder="+7 ___ ___-__-__" required></div></div>'
            '<div class="field"><label>E-mail</label><input name="email" type="email" placeholder="name@mail.ru"></div>%s%s'
            '<div class="field"><label>Комментарий</label><textarea name="comment" placeholder="Опишите ситуацию или вопрос"></textarea></div>'
            '%s<button class="btn btn-primary btn-block" type="submit">Отправить заявку</button>%s</form>'
            '<div class="success"><span class="ok">✓</span><h3>Заявка принята</h3>%s'
            '<button class="btn btn-secondary" type="button" %s>%s</button></div>'
            % (svc_line(service), ex + extra, cert, _agree(),
               ('<p class="form-hint"><span class="not-cert">Перезваниваем %s. </span>Срочная помощь по сертификату: <a href="tel:%s">%s</a>, круглосуточно</p>'
                % (WORK_HOURS, PHONE_TEL, PHONE)) if modal else '', ok,
               'data-close' if modal else 'data-reset', 'Закрыть' if modal else 'Отправить ещё одну'))


def modal_html():
    return ('<div class="modal" id="modal" role="dialog" aria-modal="true" aria-labelledby="modal-t"><div class="modal-box">'
            '<button class="modal-x" aria-label="Закрыть">×</button><h3 id="modal-t">Оставить заявку</h3>'
            '<p class="muted" id="modal-s" style="margin-top:6px">Перезвоним, ответим на вопросы и поможем подобрать сервис</p>'
            '<div class="mtabs" role="tablist"><button data-mtab="buy" class="is-active">Хочу подключить сервис</button>'
            '<button data-mtab="cert">Уже есть сертификат</button><button data-mtab="partner">Партнёрство</button></div>'
            '<div class="form-wrap fw-main" style="margin-top:20px">%s</div><div class="form-wrap fw-ask" style="margin-top:20px">%s</div>'
            '<div class="fw-partner" style="margin-top:20px">%s<div class="form-wrap" data-who="sales">%s</div>'
            '<div class="form-wrap" data-who="contractor" hidden>%s</div></div></div></div>'
            % (form_fields(modal=True), form_fields(modal=True, kind='ask'),
               # вкладка «Партнёрство»: те же формы, что на партнёрских страницах
               seg('Что вы хотите', 'who', [('sales', 'Продавать сервисы'), ('contractor', 'Выполнять услуги')], 'seg-2'),
               form_fields(kind='sales'), form_fields(kind='contractor')))


def lead_form(title, text, bullets=None, service=None, id='form', alt=True, kind=None, email=None, fields=None, extra=''):
    """kind — вид формы из FORM_KINDS; email = (адрес, подпись) показывается вместо телефона;
    fields — дополнительные поля, по умолчанию из SERVICE_FIELDS; extra — готовый HTML ещё одного поля."""
    b = check_list(bullets) if bullets else ''
    contact = ('<a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span>' % (PHONE_TEL, PHONE)
               if not email else '<a class="phone-big" href="mailto:%s">%s</a><span class="caption">%s</span>' % (email[0], email[0], email[1]))
    inner = ('<div class="lead-sec"><div class="it-body"><h2>%s</h2><p class="lead">%s</p>%s'
             '<div class="phone-box">%s</div></div>'
             '<div class="card form-card form-wrap">%s</div></div>' % (title, text, b, contact, form_fields(service, kind=kind, fields=fields, extra=extra)))
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ CTA
def cta(title, sub=None, button=None, phone=True, icon=None, id=None, alt=False):
    """phone='big' — крупный телефон."""
    i = '<span class="ico">%s</span>' % icon if icon else ''
    s = '<p class="muted">%s</p>' % sub if sub else ''
    p = '<a class="%s" href="tel:%s">%s</a>' % ('phone-big' if phone == 'big' else 'tel', PHONE_TEL, PHONE) if phone else ''
    inner = ('<div class="cta">%s<div class="cta-body"><h3>%s</h3>%s</div>%s%s</div>'
             % (i, title, s, p, button or ''))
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
