# -*- coding: utf-8 -*-
"""Библиотека секций прототипа МСГ. Каждая функция = одна секция; номера S01… присваиваются автоматически на странице библиотеки (design/library/page.py)."""
import re


def I(name):
    """Иконка Bootstrap Icons (шрифт подключён в build.py): I('wrench') → <i class="bi bi-wrench">. Имена — icons.getbootstrap.com."""
    return '<i class="bi bi-%s" aria-hidden="true"></i>' % name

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
           'promo': 'promo', 'offer': 'promo-article', 'lab': 'lab'}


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
    """Заглушка изображения: только фон, без подписи. Что изображено — в aria-label (для разработчиков и экранных дикторов)."""
    r = (' r-' + ratio) if ratio else ''
    return '<div class="ph%s %s" role="img" aria-label="%s: %s"></div>' % (r, cls, kind, label.replace('"', '&quot;'))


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
            '<button class="slider-btn slider-prev" aria-label="Назад">%s</button>'
            '<button class="slider-btn slider-next" aria-label="Вперёд">%s</button></div></div>') % (I('chevron-left'), I('chevron-right'))


# ------------------------------------------------------------------ Hero
def hero_media(label, ratio, video=None):
    """Медиа hero: изображение-заглушка или видео. video = 'click' (запуск по кнопке play) или 'auto' (автовоспроизведение без звука)."""
    if not video:
        return ph(label, ratio)
    r = (' r-' + ratio) if ratio else ''
    # подписи нет, как у фото; что в ролике — в aria-label
    inner = '' if video == 'auto' else '<div class="ph-play" role="button" tabindex="0" aria-label="Смотреть видео"><i class="bi bi-play-fill" aria-hidden="true"></i></div>'
    return ('<div class="ph%s hero-video" data-video="%s" role="img" aria-label="Видео: %s">%s</div>'
            % (r, video, label.replace('"', '&quot;'), inner))


def hero(variant='A', h1='', lead=None, bullets=None, buttons=None, img=None, price=None, video=None, under=None, offer=None, caption=None,
         bar_buttons=None, price_note=None):
    """A — заголовок и подзаголовок слева, список, кнопки и строка under справа, ниже фото по ширине контента;
    C — компактный, без кнопок;
    D — фото на всю ширину экрана, на нём заголовок, подзаголовок, список, кнопки (buttons) и строки caption (строка или список, можно со ссылками).
    У D включаемая полоса покупки под фото: цена (price), условия (under, offer) и свои кнопки (bar_buttons); со стоимостью — сноска о ценах.
    Кнопки на фото и на полосе не зависят друг от друга: без полосы кнопки на фото остаются на месте.
    В img пропорция в конце подписи («…, 4:3») не нужна: у A и D она задаётся вариантом."""
    l = '<p class="lead">%s</p>' % lead if lead else ''
    bl = check_list(bullets) if bullets else ''
    # вариант C — компактный, только заголовок и подзаголовок, без кнопок
    bt = '<div class="btns">%s</div>' % ''.join(buttons) if buttons and variant != 'C' else ''
    pic = re.sub(r',\s*\d+:\d+\s*$', '', img or '')
    if variant == 'D':
        cap = [caption] if isinstance(caption, str) else (caption or [])
        c = '<div class="hd-cap">%s</div>' % ''.join('<p>%s</p>' % x for x in cap) if cap else ''
        photo = ('<div class="hd-photo">%s<div class="wrap"><div class="hd-text"><h1>%s</h1>%s%s%s%s</div></div></div>'
                 % (hero_media(pic + ', на всю ширину экрана, главное справа', None, video), h1, l, bl, bt, c))
        if not (price or under or offer or bar_buttons):
            return '<section class="hero hero-d no-bar">%s</section>' % photo
        pr = ('<div class="hd-price"><span class="caption">%s</span><div class="tariff-price">%s</div></div>' % price) if price else ''
        terms = ''.join('<span class="hero-under">%s</span>' % x for x in (under, offer) if x)
        t = '<div class="hd-terms">%s</div>' % terms if terms else ''
        bb = '<div class="btns">%s</div>' % ''.join(bar_buttons) if bar_buttons else ''
        note = '<p class="caption hero-note">%s</p>' % (price_note or PRICE_NOTE) if price else ''  # price_note — своя сноска вместо PRICE_NOTE
        return '<section class="hero hero-d">%s<div class="wrap"><div class="hd-bar">%s%s%s</div>%s</div></section>' % (photo, pr, t, bb, note)
    u = '<p class="hero-under">%s</p>' % under if under else ''
    body = '<div class="hero-body"><h1>%s</h1>%s%s%s%s</div>' % (h1, l, bl, bt, u)
    if variant == 'A':
        side = bl + bt + u
        return ('<section class="hero hero-a"><div class="wrap"><div class="ha-top"><div class="ha-titles"><h1>%s</h1>%s</div>%s</div></div>'
                '<div class="wrap ha-media">%s</div></section>'  # фото или видео — по ширине контента
                % (h1, l, '<div class="ha-side">%s</div>' % side if side else '', hero_media(pic + ', 21:9', '21x9', video)))
    return '<section class="hero hero-c"><div class="wrap">%s</div></section>' % body


# ------------------------------------------------------------------ Подменю
def subnav(items, service=None):
    links = ''.join('<a class="sn" href="#%s">%s</a>' % (a, t) for a, t in items)
    return '<nav class="subnav" aria-label="Разделы страницы"><div class="wrap">%s</div></nav>' % links


# ------------------------------------------------------------------ Карточки с изображением
def img_card(c, demo=False, horizontal=False):
    """Карточка с изображением. c — dict; обязательны img и title, остальное по желанию:
    подпись сверху — cat (направление), until (срок акции) или date (дата новости; только дата, без рубрики); demo — к подписи направления «, демо»;
    desc или text — описание; cost — стоимость работ (над заголовком);
    notes = [(заголовок, абзац), ...] — пункты «заголовок и абзац» (условия акции; рекомендация и риски кейса);
    price — строка (цена внизу; на страницах — только у горизонтальной карточки); button — кнопка внизу (у акций и новостей кнопок нет: карточка целиком ссылка на свою страницу);
    href — карточка целиком ссылка; изображение всегда 3:2;
    links = [(название, ссылка[, цена]), ...] — список ссылок под описанием (направление): тогда ссылка href только у заголовка, со стрелкой;
    term — срок сервиса («Разовая услуга», «На 1 год»): подпись горизонтальной карточки, вместо направления.
    horizontal=True — горизонтальная карточка: изображение слева, текст справа, описание до двух строк.
    Вертикальная карточка (вариант I2, утверждён 2026-12-04): без рамки и заливки, фото 3:2 со скруглением,
    подпись (направление, срок акции, дата и рубрика) — на белой плашке в левом верхнем углу фото, текст под фото с отступами слева и справа."""
    links = c.get('links')
    dated = not (horizontal and c.get('term')) and not c.get('cat') and (c.get('until') or c.get('date'))
    cap = (horizontal and c.get('term')) or c.get('cat') or c.get('until') or c.get('date') or ''
    cap = '%s%s' % (cap, ', демо' if demo and not dated else '') if cap else ''  # у акции и новости на фото только дата
    tag_on_img = not horizontal and c.get('img')  # у вертикальной карточки подпись на плашке поверх фото
    o = '<span class="caption">%s</span>' % cap if cap and not tag_on_img else ''
    o += '<p class="case-cost"><b>%s</b><span>Стоимость работ</span></p>' % c['cost'] if c.get('cost') else ''  # над заголовком
    o += ('<h3><a href="%s">%s<span class="arrow"> <i class="bi bi-chevron-right" aria-hidden="true"></i></span></a></h3>' % (c['href'], c['title'])
          if links and c.get('href') else '<h3>%s</h3>' % c['title'])
    t = c.get('desc') or c.get('text')
    o += '<p class="muted">%s</p>' % t if t else ''
    o += '<ul class="plain svc-links">%s</ul>' % ''.join(
        '<li><a href="%s">%s</a>%s</li>' % (x[1], x[0], '<span class="caption">%s</span>' % x[2] if len(x) > 2 else '') for x in links) if links else ''
    o += ''.join('<div><h5>%s</h5><p>%s</p></div>' % x for x in c.get('notes', []))
    price = c.get('price')
    foot = ('<span class="price">%s</span>' % price if price else '') + (c.get('button') or '')
    o += '<div class="svc-foot">%s</div>' % foot if foot else ''
    img = ph(c['img'], '3x2') if c.get('img') else ''
    if tag_on_img:
        img = '<div class="svc-media">%s%s</div>' % (img, '<span class="svc-tag">%s</span>' % cap if cap else '')
    tag, attr = ('a', ' href="%s"' % c['href']) if c.get('href') and not links else ('article', '')
    return '<%s class="%s"%s>%s<div class="svc-body">%s</div></%s>' % (tag, 'card svc svc-h' if horizontal else 'svc svc-v', attr, img, o, tag)


def img_cards(items, variant='grid', cols=3, h=None, id=None, alt=False, note=None, demo=False, card='v'):
    """Две секции библиотеки: «Карточки с фото» (вертикальные: направления, акции, новости, кейсы)
    и card='h' — «Горизонтальные карточки с фото» в две колонки (каталоги: несколько таких секций подряд — группы сервисов; «Связанные сервисы»). Состав карточки — в img_card.
    variant='slider' — слайдер, три карточки в ряду (для 4 и больше); demo=True — пометка «демо» в подписи, пока материал вымышленный."""
    cards = ''.join(img_card(c, demo, card == 'h') for c in items)
    n = '<p class="note-foot">%s</p>' % note if note else ''
    if card == 'h':
        inner = '<div class="svc-stack">%s</div>%s' % (cards, n)
    elif variant == 'slider':
        inner = '<div class="slider"><div class="slider-track">%s</div>%s</div>%s' % (cards, slider_nav(), n)
    else:
        inner = '<div class="grid g%d">%s</div>%s' % (cols, cards, n)
    return sec(inner, id=id, alt=alt, h=h)


def offices(items, h=None, id='offices', alt=True):
    """Уникальная секция страницы «Контакты»: офисы в две колонки. items = [(город, адрес, [строки мелким текстом]), ...].
    Карточка: заглушка карты 3:2, город, адрес, строки (вид офиса, режим работы). В библиотеку не входит."""
    card = lambda city, addr, lines: ('<article class="svc svc-v">%s<div class="svc-body"><h3>%s</h3><p class="muted">%s</p>%s</div></article>'
                                      % (ph('офис на карте, ' + city, '3x2', kind='Карта'), city, addr, ''.join('<p class="muted small">%s</p>' % x for x in lines)))
    return sec('<div class="grid g2">%s</div>' % ''.join(card(*x) for x in items), id=id, alt=alt, h=h)


def title_link(title, href):
    """Заголовок секции — ссылка со стрелкой (группы сервисов в каталоге)."""
    return '<a href="%s">%s<span class="arrow"> <i class="bi bi-chevron-right" aria-hidden="true"></i></span></a>' % (href, title)


# ------------------------------------------------------------------ Изображение + текст
def img_text(title, paras, img, bullets=None, kicker=None, button=None, id=None, alt=False, side='left', sub=None, video=False):
    """Изображение или видео 4:3 и текст, колонки 50 на 50. side — где медиа: 'left' или 'right'.
    Порядок: надзаголовок, заголовок, абзацы, подзаголовок 3-го уровня (sub), список, кнопка. Обязательны заголовок, абзацы и медиа.
    Пункт списка с заголовком: '<h3>…</h3><p>…</p>', галочки у такого нет.
    Соседние секции ставить с картинкой на разных сторонах. video=True — img описывает ролик."""
    k = '<p class="kicker">%s</p>' % kicker if kicker else ''
    p = ''.join('<p>%s</p>' % x for x in paras)
    h3 = '<h3>%s</h3>' % sub if sub else ''
    bl = check_list(bullets) if bullets else ''
    pic = ('<div class="video"><div class="ph r-4x3" role="img" aria-label="Видео: %s"><div class="ph-play"><i class="bi bi-play-fill" aria-hidden="true"></i></div></div></div>' % img
           if video else ph(img, '4x3'))
    media = '<div class="it-media">%s</div>' % pic
    body = '<div class="it-body">%s<h2>%s</h2>%s%s%s%s</div>' % (k, title, p, h3, bl, button or '')
    return sec('<div class="it">%s</div>' % (media + body if side == 'left' else body + media), id=id, alt=alt)


# ------------------------------------------------------------------ Карточки со значком
def icon_card(it, k=1, frame=True, id=None):
    """Карточка со значком (состав — в icon_cards)."""
    if not isinstance(it, dict):
        d = it[2] if len(it) > 2 else None
        it = dict(ico=it[0], title=it[1], **({'list': d} if isinstance(d, (list, tuple)) else {'text': d}))
    body = '<div class="contact-v">%s</div>' % it['value'] if it.get('value') else ''
    body += '<p>%s</p>' % it['text'] if it.get('text') else ''
    body += '<div class="ct-links">%s</div>' % ''.join('<a href="%s">%s</a>' % (u, t) for t, u in it['links']) if it.get('links') else ''
    body += '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in it['list']) if it.get('list') else ''
    if it.get('more'):
        m = it['more']
        wide = isinstance(m, (list, tuple))
        pid = '%s-pop-%d' % (id or 'ic', k)
        body += ('<div class="pop"><button type="button" class="dc-more" data-pop aria-expanded="false" aria-controls="%s">Подробнее</button>'
                 '<div class="pop-box%s" id="%s" role="group" aria-label="%s" hidden><button type="button" class="pop-x" data-pop-close aria-label="Закрыть"><i class="bi bi-x-lg" aria-hidden="true"></i></button>%s</div></div>'
                 % (pid, ' wide' if wide else '', pid, it['title'], ''.join('<div>%s</div>' % x for x in (m if wide else [m]))))
    body += '<div class="inc-foot">%s</div>' % it['button'] if it.get('button') else ''
    tag, attr = ('a', ' href="%s"' % it['href']) if it.get('href') else ('div', '')
    return '<%s class="%s"%s><span class="ico">%s</span><h4>%s</h4>%s</%s>' % (tag, 'card inc' if frame else 'adv', attr, it['ico'], it['title'], body, tag)


def icon_cards(items, cols=3, h=None, note=None, id=None, alt=False, img=None, frame=True, intro=None):
    """Состав, ситуации, преимущества, входы для партнёров, способы связи. Значок сверху, под ним заголовок и содержимое.
    items = [(значок, заголовок[, описание или [пункты]]) или dict(ico, title, value, text, links, list, button, more, href), ...]:
    value — крупное значение под заголовком (телефон, почта), text — описание, links = [(текст, ссылка), ...] — ссылки столбиком,
    list — пункты, button — кнопка внизу карточки, href — карточка целиком ссылка (ситуация клиента ведёт на сервис),
    more — html окошка или [html, html] для окошка в две колонки: кнопка «Подробнее» внизу карточки открывает окошко рядом, поверх страницы.
    frame=False — без рамок; img — широкая картинка 21:9 над сеткой;
    intro = (заголовок, [абзацы], кнопка или None, ссылка или None) — заголовок слева, текст с кнопкой и ссылкой справа (вместо h)."""
    n = '<p class="note-foot">%s</p>' % note if note else ''
    g = '<div class="grid g%d">%s</div>' % (cols, ''.join(icon_card(it, k, frame, id) for k, it in enumerate(items, 1)))
    if img:
        g = '<div class="inc-wide">%s%s</div>' % (ph(img, '21x9'), g)
    if intro:
        t, paras, b, link = (list(intro) + [None, None])[:4]
        acts = '<div class="btns">%s%s</div>' % (b or '', link or '') if (b or link) else ''
        g = ('<div class="ic-top"><h2>%s</h2><div class="ic-text">%s%s</div></div>' % (t, ''.join('<p>%s</p>' % x for x in paras), acts)) + g
    return sec('%s%s' % (g, n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Сноска о ценах (обязательна везде, где показана цена)
PRICE_NOTE = ('* Цены указаны ориентировочно. Стоимость может отличаться в зависимости от региона и канала продажи, '
              'уточняйте у менеджера.')


# ------------------------------------------------------------------ Таблицы
def _cell(c):
    if c is True:
        return '<span class="t-y" role="img" aria-label="Входит">%s</span>' % I('check-lg')  # check-lg — толще, под жирное «входит»
    if c is False:
        return '<span class="t-n" role="img" aria-label="Не входит">%s</span>' % I('dash-lg')
    return c


def tariff_table(title, cols, groups, lead=None, note=None, id=None, alt=False, service=None):
    """Таблица тарифов: значения слева, справа 2–4 тарифа на серых подложках во всю высоту.
    Сверху над тарифом название и «кому подходит», внизу цена и кнопка. Заголовок секции — в левой верхней ячейке.
    cols = [dict(name, price, per, for_=None, extra=[...], href=None)]: с href кнопка «Подробнее» ведёт на страницу сервиса,
    без него «Оформить» открывает заявку на тариф (service — название сервиса для заявки).
    groups = [(название группы, [(строка, [значение по каждому тарифу])])]; значение True — ✓, False — «—»."""
    n = len(cols)
    head_ = '<h2>%s</h2>%s' % (title, '<p class="lead">%s</p>' % lead if lead else '')
    items = ['<div class="c0 tf-h" style="grid-row:1;grid-column:1">%s</div>' % head_]
    items += ['<div class="tf-h" style="grid-row:1;grid-column:%d"><h4>%s</h4>%s</div>'
              % (i + 2, c['name'], '<p class="tf-for">%s</p>' % c['for_'] if c.get('for_') else '') for i, c in enumerate(cols)]
    r = 1
    for g, rows in groups:
        r += 1
        items.append('<h4 class="tf-g" style="grid-row:%d;grid-column:1">%s</h4>' % (r, g))
        for label, vals in rows:
            r += 1
            items.append('<div class="tf-line" style="grid-row:%d"></div>' % r)
            items.append('<div class="c0 tf-c" style="grid-row:%d;grid-column:1">%s</div>' % (r, label))
            items += ['<div class="tf-c" style="grid-row:%d;grid-column:%d">%s</div>' % (r, i + 2, _cell(v)) for i, v in enumerate(vals)]
    r += 1
    for i, c in enumerate(cols):
        b = c.get('button') or (btn('Подробнее', c['href'], 'secondary') if c.get('href')
             else btn('Оформить', '#', 'primary', M('buy', service, re.sub('<[^>]+>', '', c['name']))))
        ex = ''.join('<span>%s</span>' % x for x in c.get('extra', []))
        items.append('<div class="tf-f" style="grid-row:%d;grid-column:%d"><div class="tf-price"><b>%s</b><span>%s</span>%s</div>%s</div>'
                     % (r, i + 2, c['price'], c['per'], ex, b))
    panels = ''.join('<div class="tf-panel" style="grid-row:1 / span %d;grid-column:%d"></div>' % (r, i + 2) for i in range(n))
    nt = '<p class="note-foot tf-note">%s</p>' % note if note else ''
    inner = ('<div class="tf-scroll"><div class="tariffs" style="--n:%d;--cw:%dpx">%s%s</div></div>%s'
             % (n, 260 if n > 3 else 300, panels, ''.join(items), nt))
    return sec(inner, id=id, alt=alt)


def data_table(cols, rows, first='Услуга', h=None, note=None, id=None, alt=False, copy=None):
    """Таблица условий без тарифов: строки-полосы без линий, фон чередуется, группы — заголовками над полосами.
    cols — подписи столбцов значений (None — без строки подписей, например реквизиты), first — подпись первого столбца;
    rows = [[название, значение, ...] или 'Группа']. copy — текст кнопки под таблицей, она копирует все строки («Название: значение»)."""
    n = len(cols) if cols else max(len(r) for r in rows if not isinstance(r, str)) - 1
    hd = '<div class="dt-row dt-head"><div>%s</div>%s</div>' % (first, ''.join('<div>%s</div>' % c for c in cols)) if cols else ''
    # data-l — подпись столбца у каждого значения: на телефоне строка складывается в столбик и подписи видны над значениями
    lab = [''] + [' data-l="%s"' % re.sub('<[^>]+>', '', c).replace('"', '&quot;') for c in cols] if cols else []
    body = ''.join('<h4 class="dt-grp">%s</h4>' % r if isinstance(r, str) else
                   '<div class="dt-row dt-line">%s</div>' % ''.join('<div%s>%s</div>' % (lab[i] if i < len(lab) else '', _cell(c)) for i, c in enumerate(r)) for r in rows)
    nt = '<p class="note-foot">%s</p>' % note if note else ''
    cp = '<button type="button" class="btn btn-secondary dt-copy" data-copy>%s</button>' % copy if copy else ''
    return sec('<div class="dtable" style="--n:%d">%s%s</div>%s%s' % (n, hd, body, cp, nt), id=id, alt=alt, h=h)


def vs_table(cols, rows, h=None, id=None, alt=False):
    """Сравнение двух вариантов: параметр слева без фона, справа две панели одной ширины —
    первый вариант на сером (на серой секции — на белом), второй, выделенный, на тёмном. rows = [[параметр, значение 1, значение 2]]."""
    a, m = cols
    o = '<div class="vs-q vs-top"></div><div class="vs-a vs-top"><h4>%s</h4></div><div class="vs-m vs-top"><h4>%s</h4></div>' % (a, m)
    for i, r in enumerate(rows):
        e = ' vs-end' if i == len(rows) - 1 else ''
        o += '<div class="vs-q%s">%s</div><div class="vs-a%s">%s</div><div class="vs-m%s">%s</div>' % (e, r[0], e, r[1], e, r[2])
    return sec('<div class="vs-table">%s</div>' % o, id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Аккордеон
def _acc_text(b):
    """Текст пункта без тегов оборачивается в абзац."""
    return b if re.match(r'\s*<(p|ul|ol|h\d|div|table)\b', b) else '<p>%s</p>' % b


PARTNER_ASK = 'Не нашли ответ? Напишите в сервисный отдел на <a href="mailto:%s">%s</a> или оставьте заявку' % (PARTNER_MAIL, PARTNER_MAIL)


def accordion(items, title, lead=None, link=None, ask=None, service=None, note=None, id=None, alt=False):
    """Аккордеон: вопросы и ответы, состав и условия сервиса.
    Слева, вровень с первой карточкой и закреплены при прокрутке: заголовок (title), ссылка на раздел (link — HTML ссылки),
    подзаголовок (lead), кнопка. Справа над списком кнопки «Раскрыть все» и «Закрыть все» с шевронами.
    Каждый пункт — карточка на своей подложке (на белом фоне серая, на сером белая), между группами промежуток и подпись группы.
    При загрузке открыт первый пункт, открыть можно сколько угодно.
    items = [(название, html) или (значок, название, резюме, html), ...]; значок не выводится, резюме (может быть None) —
    второй строкой под названием; строка вместо кортежа — подпись группы.
    ask: True — кнопка «Задать свой вопрос», открывает форму вопроса (service — сервис для формы);
    'partner' — кнопка «Оставить заявку» к форме внизу страницы, в подзаголовке почта сервисного отдела; строка — своя кнопка (HTML)."""
    groups, cur = [], None
    for it in items:
        if isinstance(it, str):
            cur = [it, []]
            groups.append(cur)
            continue
        if cur is None:
            cur = [None, []]
            groups.append(cur)
        cur[1].append((it[0], None, it[1]) if len(it) == 2 else (it[1], it[2], it[3]))
    pm = ('<i class="bi bi-plus-lg acc-pm acc-plus" aria-hidden="true"></i>'
          '<i class="bi bi-dash-lg acc-pm acc-minus" aria-hidden="true"></i>')
    out, first = '', True
    for g, rows in groups:
        cards = ''
        for name, summ, body in rows:
            s = '<span class="acc-sum">%s</span>' % summ if summ else ''
            cards += ('<details class="acc-card"%s><summary><span class="acc-t"><span>%s</span>%s</span>%s</summary>'
                      '<div class="acc-body">%s</div></details>' % (' open' if first else '', name, s, pm, _acc_text(body)))
            first = False
        out += '<div class="acc-grp">%s<div class="acc-list">%s</div></div>' % ('<p class="acc-grp-h">%s</p>' % g if g else '', cards)
    ctl = ('<div class="acc-all"><button type="button" data-acc-all="open">Раскрыть все<i class="bi bi-chevron-down" aria-hidden="true"></i></button>'
           '<button type="button" data-acc-all="close">Закрыть все<i class="bi bi-chevron-up" aria-hidden="true"></i></button></div>')
    b = ''
    if ask is True:
        b = btn('Задать свой вопрос', '#', 'primary', M('ask', service))
    elif ask == 'partner':
        b, lead = btn('Оставить заявку', '#form', 'primary'), lead or PARTNER_ASK
    elif ask:
        b = ask
    left = '<div class="acc-side-h"><h2>%s</h2>%s%s%s</div>' % (
        title, '<p class="acc-link">%s</p>' % link if link else '', '<p class="lead">%s</p>' % lead if lead else '',
        '<div class="acc-cta">%s</div>' % b if b else '')
    foot = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="acc-side">%s<div><div class="acc-box">%s<div class="acc acc-cards">%s</div></div>%s</div></div>'
               % (left, ctl, out, foot), id=id, alt=alt)


# ------------------------------------------------------------------ Шаги
def _steps_v(items):
    """Шаги столбиком в колонках «Как подключить и как пользоваться»: номер слева, справа название и описание."""
    return '<div class="cert-steps">%s</div>' % ''.join(
        '<div><span class="step-n">%d</span><div><h4>%s</h4>%s</div></div>' % (i, t, '<p class="muted small">%s</p>' % d if d else '')
        for i, (t, d) in enumerate(((it, None) if isinstance(it, str) else it for it in items), 1))


def steps(items, h=None, id=None, alt=False):
    """Шаги: крупный номер «01.», под ним название и описание; без карточек и линий (вариант S3, утверждён 2026-12-04).
    В ряду до 5 шагов, шестой и следующие переходят в следующие ряды.
    items = [(название, описание), ...]; строка вместо пары — шаг без описания."""
    out = ''
    for i, it in enumerate(items, 1):
        t, d = (it, None) if isinstance(it, str) else it
        out += '<div class="step"><span class="step-num">%02d.</span><div class="step-t"><h4>%s</h4>%s</div></div>' % (i, t, '<p>%s</p>' % d if d else '')
    return sec('<div class="steps" style="--n:%d">%s</div>' % (min(len(items), 5), out), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Почему МСГ
def why_block(items, figures, title='Почему МСГ', lead=None, id='why', alt=False, h=None, note=None):
    """Цифры компании; включаемый блок «Преимущества» над ними. items = [(значок, заголовок, описание)] или None, figures = [(значение, подпись)].
    С преимуществами шапка — title, lead и ссылка «О компании», без них — h (по желанию). Цифры всегда одного вида: крупные, в ряд. note — сноска-источник."""
    nums = '<div class="stats g%d" style="display:grid">%s</div>' % (len(figures), ''.join('<div class="stat"><b>%s</b><span>%s</span></div>' % i for i in figures))
    n = '<p class="note-foot">%s</p>' % note if note else ''
    if not items:
        return sec(nums + n, id=id, alt=alt, h=h)
    cards = ''.join('<div class="adv"><span class="ico">%s</span><h4>%s</h4><p>%s</p></div>' % i for i in items)
    return sec('<div class="grid g%d">%s</div><div class="why-nums">%s</div>%s' % (min(len(items), 4), cards, nums, n),
               id=id, alt=alt, h=h or head(title, lead, right='<a class="link-more" href="%s">О компании <i class="bi bi-chevron-right" aria-hidden="true"></i></a>' % L('about')))


# ------------------------------------------------------------------ Расчёт
# Уникальная секция страницы «Рули с выгодой»: в библиотеку секций не входит.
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
# Уникальная секция страницы «Финансовый защитник»: в библиотеку секций не входит.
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
def two_cards(cards, h=None, note=None, id=None, alt=False):
    """Две карточки рядом (S12). Поля карточки — dict: title (h3), sub (подзаголовок), body (произвольный html: абзацы, h4, кнопки),
    list (пункты с галочкой), dash (пункты с прочерком), steps (нумерованные шаги столбиком: [(название, описание)]),
    foot (низ карточки, прижат книзу: телефон phone_box(), кнопки). Незаполненные поля не выводятся, порядок полей постоянный."""
    def card(c):
        top = ('<div><h3>%s</h3>%s</div>' % (c['title'], '<p class="muted">%s</p>' % c['sub'] if c.get('sub') else '')) if c.get('title') else ''
        return '<div class="card cn">%s%s%s%s%s%s</div>' % (
            top, c.get('body') or '', check_list(c['list']) if c.get('list') else '', check_list(c['dash'], 'check dash') if c.get('dash') else '',
            _steps_v(c['steps']) if c.get('steps') else '', '<div class="cn-foot">%s</div>' % c['foot'] if c.get('foot') else '')
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="grid g2">%s</div>%s' % (''.join(card(c) for c in cards), n), id=id, alt=alt, h=h)


def yes_no(yes, no, titles=('Входит', 'Не входит'), h=None, note=None, id=None, alt=False):
    """«Две карточки» со списками: галочки и прочерки (входит и не входит, подходит и не подходит)."""
    return two_cards([dict(title=titles[0], list=yes), dict(title=titles[1], dash=no)], h=h, note=note, id=id, alt=alt)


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


# ------------------------------------------------------------------ Способы связи
# Уникальная секция страницы «Контакты»: в библиотеку секций не входит.
def contact_hub(items, main, h=None, id=None, alt=False):
    """Главный способ связи крупным блоком на 2 колонки и 2 строки, остальные — карточки со значком рядом и ниже, 3 колонки.
    main = (значок, заголовок, текст, крупное значение, подсказка, кнопка); items — как в icon_cards."""
    big = ('<div class="card ct-main"><div class="it-body"><span class="ico">%s</span><h2>%s</h2><p>%s</p>%s</div>'
           '<div class="it-body"><p>%s</p>%s</div></div>' % tuple(main))
    return sec('<div class="ct-grid">%s%s</div>' % (big, ''.join(icon_card(it, k) for k, it in enumerate(items, 1))), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Вкладки на всю страницу
# Уникальная секция страницы «Акции»: в библиотеку секций не входит.
def page_tabs(items):
    """Вкладки на всю страницу: переключают все секции под ними. items = [(якорь, название, секции), ...]; ссылка с якорем открывает свою вкладку."""
    chips, panels = '', ''
    for i, (key, name, html) in enumerate(items):
        chips += ('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d" data-tab-id="%s">%s</button>'
                  % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, key, name))
        panels += '<div role="tabpanel" data-panel="%d"%s>%s</div>' % (i, '' if i == 0 else ' hidden', html)
    return '<div class="page-tabs" data-tabs><div class="wrap"><div class="tab-chips" role="tablist">%s</div></div>%s</div>' % (chips, panels)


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


# ------------------------------------------------------------------ Отзывы
def reviews(items, h=None, csi=None, id=None, alt=False, demo=True):
    out = ''
    for r in items:
        name, city, svc, text, date = r
        ini = ''.join(x[0] for x in name.split()[:2])
        out += ('<article class="card rev"><div class="rev-who"><span class="ava">%s</span><div><b>%s</b><div class="caption">%s</div></div></div>'
                '<div class="stars" role="img" aria-label="5 из 5">%s</div><p>%s</p><div class="caption">%s, %s%s</div></article>'
                % (ini, name, city, I('star-fill') * 5, text, svc, date, ', демо' if demo else ''))
    return sec('<div class="slider"><div class="slider-track">%s</div>%s</div>' % (out, slider_nav()), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Документы
# тип файла → иконка Bootstrap Icons вместо надписи
FILE_ICONS = {'PDF': 'filetype-pdf', 'DOCX': 'filetype-docx', 'DOC': 'filetype-doc', 'XLSX': 'filetype-xlsx', 'PPTX': 'filetype-pptx', 'ZIP': 'file-earmark-zip'}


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
        cards += ('<a class="card file" href="%s"%s><span class="file-type" role="img" aria-label="%s">%s</span>'
                  '<span class="file-body"><span class="file-title">%s</span>%s<span class="file-meta">%s</span></span></a>'
                  % (href or '#', ' target="_blank" rel="noopener"' if href else '', kind, I(FILE_ICONS.get(kind, 'file-earmark')), title,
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
                '<div class="success"><span class="ok"><i class="bi bi-check-lg" aria-hidden="true"></i></span><h3>%s</h3><p class="muted">%s</p>'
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
            '<div class="success"><span class="ok"><i class="bi bi-check-lg" aria-hidden="true"></i></span><h3>Заявка принята</h3>%s'
            '<button class="btn btn-secondary" type="button" %s>%s</button></div>'
            % (svc_line(service), ex + extra, cert, _agree(),
               ('<p class="form-hint"><span class="not-cert">Перезваниваем %s. </span>Срочная помощь по сертификату: <a href="tel:%s">%s</a>, круглосуточно</p>'
                % (WORK_HOURS, PHONE_TEL, PHONE)) if modal else '', ok,
               'data-close' if modal else 'data-reset', 'Закрыть' if modal else 'Отправить ещё одну'))


def modal_html():
    return ('<div class="modal" id="modal" role="dialog" aria-modal="true" aria-labelledby="modal-t"><div class="modal-box">'
            '<button class="modal-x" aria-label="Закрыть"><i class="bi bi-x-lg" aria-hidden="true"></i></button><h3 id="modal-t">Оставить заявку</h3>'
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


def lead_form(title, text, bullets=None, service=None, id='form', alt=True, kind=None, email=None, fields=None, extra='', contact=None):
    """kind — вид формы из FORM_KINDS; email = (адрес, подпись) показывается вместо телефона;
    fields — дополнительные поля, по умолчанию из SERVICE_FIELDS; extra — готовый HTML ещё одного поля."""
    b = check_list(bullets) if bullets else ''
    # contact = (значение, подпись) — свой контакт вместо телефона МСГ
    contact = ('<a class="phone-big" href="#">%s</a><span class="caption">%s</span>' % contact if contact else
               '<a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span>' % (PHONE_TEL, PHONE)
               if not email else '<a class="phone-big" href="mailto:%s">%s</a><span class="caption">%s</span>' % (email[0], email[0], email[1]))
    inner = ('<div class="lead-sec"><div class="it-body"><h2>%s</h2><p class="lead">%s</p>%s'
             '<div class="phone-box">%s</div></div>'
             '<div class="card form-card form-wrap">%s</div></div>' % (title, text, b, contact, form_fields(service, kind=kind, fields=fields, extra=extra)))
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ CTA
def cta(title, sub=None, button=None, phone=True, icon=None, id=None, alt=False, number=None):
    """phone='big' — крупный телефон; number — свой номер вместо телефона МСГ."""
    i = '<span class="ico">%s</span>' % icon if icon else ''
    s = '<p class="muted">%s</p>' % sub if sub else ''
    p = '<a class="%s" href="tel:%s">%s</a>' % ('phone-big' if phone == 'big' else 'tel', re.sub(r'[^\d+]', '', number) if number else PHONE_TEL, number or PHONE) if phone else ''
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
    """Две колонки в карточках: как купить сервис и как получить помощь по сертификату. В колонке заголовок, подзаголовок,
    вертикальные шаги и низ: кнопка заявки или телефон с кнопкой «Получить помощь»."""
    return connect_cols([
        (titles[0], 'Если сертификата ещё нет', buy or BUY_STEPS, btn(buy_btn, '#', 'primary', M('buy', service, fields=fields))),
        (titles[1], 'Если сертификат уже есть', use or USE_STEPS, phone_box() + btn('Получить помощь', '#', 'secondary', M('cert', service)))],
        id=id, alt=alt, h=head('Как подключить и как пользоваться'))


def connect_cols(columns, h=None, id=None, alt=False):
    """«Две карточки» с шагами. columns = [(заголовок, подзаголовок, шаги, низ колонки html), ...]."""
    return two_cards([dict(title=t, sub=sub, steps=st, foot=foot) for t, sub, st, foot in columns], h=h, id=id, alt=alt)


def phone_box(number=None, caption='Круглосуточно, бесплатно по России'):
    """Телефон с подписью; по умолчанию телефон МСГ."""
    return ('<div class="phone-box"><a class="phone-big" href="tel:%s">%s</a><span class="caption">%s</span></div>'
            % (re.sub(r'[^\d+]', '', number) if number else PHONE_TEL, number or PHONE, caption))


# ------------------------------------------------------------------ Партнёрам
def partner_block(title, lead, points, id=None, alt=False, kicker='Для бизнеса', button=None, card=False):
    """Кнопка ведёт на «Стать партнёром по продажам»: там условия и форма. button — другая кнопка.
    card=True — блок в серой карточке, для белой секции."""
    pts = ''.join('<div class="pt"><span class="ico">%s</span><div><h4>%s</h4><p>%s</p></div></div>' % p for p in points)
    inner = ('<div class="partner%s"><div class="it-body"><p class="kicker">%s</p><h2>%s</h2><p class="lead">%s</p>'
             '<div class="btns">%s</div></div><div class="grid">%s</div></div>'
             % (' partner-card' if card else '', kicker, title, lead, button or btn('Стать партнёром', L('sales')), pts))
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ Промо-слайдер
# Уникальная секция страницы «Главная»: в библиотеку секций не входит.
def promo(banners, id=None, alt=False, h=None, demo=False):
    tag = 'h3' if h else 'h2'
    out = ''
    for b in banners:
        out += ('<div class="promo"><div class="promo-body">%s<%s>%s</%s><p class="lead">%s</p>%s</div>%s</div>'
                % ('<span class="caption">Демо</span>' if demo else '', tag, b['title'], tag, b['text'], b['button'], ph(b['img'], '4x3')))
    # первый баннер от левой границы контента, следующий виден справа до края экрана
    return ('<section class="sec promo-sec%s"%s><div class="wrap">%s</div><div class="slider"><div class="slider-track">%s</div><div class="wrap">%s</div></div></section>'
            % (' alt' if alt else '', ' id="%s"' % id if id else '', h or '', out, slider_nav()))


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
    i = I('info-circle') if variant == 'info' else I('exclamation-triangle')
    lk = ' <a href="%s">%s</a>' % link if link else ''
    return '<div class="note%s"><span class="ico">%s</span><span>%s%s</span></div>' % (' warn' if variant == 'warn' else '', i, text, lk)


# ------------------------------------------------------------------ Аннотация для P7
def ann(bid, name, anchor, cfg=None):
    """Пометка секции библиотеки: название (кнопка над секцией) и якорь; bid — номер, пустой — без номера;
    cfg — JSON настроек окна (см. A и CFG в library/page.py)."""
    c = ' data-settings="%s"' % cfg.replace('&', '&amp;').replace('"', '&quot;') if cfg else ''
    i = '<span class="id">%s</span>' % bid if bid else ''
    return '<div class="ann" id="%s"%s><div class="wrap"><div class="ann-box">%s<b>%s</b></div></div></div>' % (anchor, c, i, name)
