# -*- coding: utf-8 -*-
"""Библиотека секций — страница для команды."""
import itertools
import json
import re

from common import *  # noqa: F401,F403 — общие секции, шапка, данные


F = 'Заголовок секции до двух строк'
FL = 'Короткое пояснение к секции: одно-два предложения о том, что здесь находится и зачем пользователю это знать.'
FT = 'Короткое описание элемента в одну-две строки.'
# Секции библиотеки: название → якорь (имя функции в _shared/blocks.py; якорь не меняется при переименовании).
# Номеров нет: на секции ссылаемся по названию. В оглавлении и на странице секции идут по алфавиту —
# чтобы добавить секцию, допишите её сюда и добавьте демо A('<название>', ...) в p_blocks.
SECTIONS = {
    'Hero с фото/видео под текстом': 'hero-a', 'Hero компактный': 'hero-c', 'Hero с фото/видео на фоне': 'hero-d',
    'Медиа и текст': 'img-text', 'Текстовая секция': 'rich-text',
    'Карточки с фото': 'img-cards', 'Горизонтальные карточки с фото': 'img-cards-h', 'Карточки с иконкой': 'icon-cards',
    'Аккордеон': 'accordion', 'Таблица тарифов': 'tariff-table', 'Таблица': 'data-table', 'Две карточки': 'two-cards',
    'Шаги': 'steps', 'Преимущества и цифры': 'why-block', 'Сравнение': 'vs-table', 'Отзывы': 'reviews', 'Логотипы': 'partners-slider',
    'Список городов': 'geography', 'Документы': 'documents', 'Галерея': 'gallery',
    'Форма заявки': 'lead-form', 'Призыв к действию': 'cta', 'Блок с выгодами': 'partner-block',
}
ORDER = sorted(SECTIONS, key=lambda n: n.lower())
OUT = {}  # демо секций, собирает A(); на страницу выводятся в порядке ORDER


# ---------- Настройки секций ----------
# У каждой секции одно демо и окно «Настройки» рядом с ярлыком. Сборка заранее собирает секцию во всех сочетаниях настроек,
# на странице видно одно сочетание, остальные скрыты (атрибут data-cfg); переключает их app.js. Фон «Белый / Серый» — в том же окне.

def opt(label, key, options, when=None, default=None):
    """Настройка: options = [(значение, подпись), ...]; when = (ключ, [значения]) — показывать, только когда другая настройка такая;
    default — значение по умолчанию (иначе первое)."""
    return dict(label=label, key=key, options=[list(o) for o in options], when=list(when) if when else None,
                default=default or options[0][0])


def N(a, b):
    """Числовая настройка: варианты от a до b."""
    return [(str(i), str(i)) for i in range(a, b + 1)]


def _uniq(html, n):
    """id в скрытых сочетаниях делаем уникальными, иначе окошки и подписи полей ссылаются на первое."""
    for i in set(re.findall(r'\bid="([^"]+)"', html)):
        html = re.sub(r'(?<=["#])%s(?=")' % re.escape(i), '%s-v%d' % (i, n), html)
    return html


def CFG(settings, render):
    """Все сочетания настроек; первое (по умолчанию) видно, остальные скрыты.
    Настройка, скрытая условием when, в сочетании всегда со значением по умолчанию."""
    keys = [s['key'] for s in settings]
    by = {s['key']: s for s in settings}

    def on(s, st):  # условие проверяется по цепочке: настройка, от которой зависит эта, тоже должна быть видна
        return not s['when'] or (on(by[s['when'][0]], st) and st[s['when'][0]] in s['when'][1])
    combos = [dict(zip(keys, c)) for c in itertools.product(*[[o[0] for o in s['options']] for s in settings])]
    combos = [st for st in combos if all(on(s, st) or st[s['key']] == s['default'] for s in settings)]
    combos.sort(key=lambda st: any(st[s['key']] != s['default'] for s in settings))  # сочетание по умолчанию — первым
    out = []
    for st in combos:
        html = render(**st)
        if out:
            html = _uniq(html, len(out))
        attr = ' data-cfg="%s"%s' % ('|'.join('%s=%s' % (k, st[k]) for k in keys), ' hidden' if out else '')
        out.append(re.sub(r'^\s*<\w+', lambda m: m.group(0) + attr, html, count=1))
    return ''.join(out)


def A(key, settings=(), render=None, bg=True):
    """Секция библиотеки: пометка (название из SECTIONS) и демо. settings — список opt(...),
    render(**значения настроек) — HTML секции; bg=False — у секции нет фона на выбор (hero, вкладки).
    Демо складывается в OUT, на страницу секции выводятся по алфавиту."""
    settings = list(settings)
    cfg = json.dumps(dict(settings=settings, bg=bg), ensure_ascii=False)
    OUT[key] = ann('', key, SECTIONS[key], cfg) + CFG(settings, render)
    return ''


def p_blocks():
    toc = '<ul class="plain toc-list">%s</ul>' % ''.join('<li><a href="#%s">%s</a></li>' % (SECTIONS[n], n) for n in ORDER)
    intro = hero('C', 'Библиотека секций')
    intro += sec('<div class="toc">%s</div>' % toc)
    o = intro
    fish3 = [('Пункт списка с галочкой'), ('Второй пункт списка'), ('Третий пункт')]
    two = [btn('Главное действие'), btn('Второе действие', '#', 'secondary')]
    media = opt('Медиа', 'media', [('photo', 'фото'), ('video', 'видео')])
    TEL = '+7 000 000-00-00'  # демо обезличено: свои телефон, подписи и сноски вместо данных МСГ
    PN = '* Сноска к цене.'

    # === Первый экран
    o += A('Hero с фото/видео под текстом', [media],
           lambda media: hero('A', 'Заголовок страницы в одну-две строки', lead=FL, bullets=fish3, buttons=two, under='Строка под кнопками',
                              img='главная иллюстрация услуги', video='click' if media == 'video' else None), bg=False)
    o += A('Hero компактный', render=lambda: hero('C', 'Заголовок каталога', lead=FL), bg=False)
    o += A('Hero с фото/видео на фоне', [opt('Полоса покупки', 'bar', [('yes', 'есть'), ('no', 'нет')]), media],
           lambda bar, media: hero('D', 'Заголовок страницы в две-три строки', lead=FL, bullets=fish3, buttons=two,
                                   caption=[FT, 'Короткая строка со <a href="#">ссылкой</a>'], img='главная иллюстрация',
                                   video='click' if media == 'video' else None,
                                   **(dict(price=('Стоимость услуги', '0 000 ₽'), under='Строка под ценой: срок, условие или проверка',
                                               offer='Строка об акции', bar_buttons=two, price_note=PN) if bar == 'yes' else {})), bg=False)


    # === Текст и описание
    o += A('Медиа и текст', [opt('Медиа', 'media', [('img', 'картинка'), ('video', 'видео')]), opt('Сторона медиа', 'side', [('left', 'слева'), ('right', 'справа')])],
           lambda media, side: img_text(F, [FL, 'Второй абзац текста. ' + FT], 'ролик об услуге, 4:3' if media == 'video' else 'иллюстрация к тексту, 4:3',
                                        kicker='Надзаголовок', sub='Подзаголовок третьего уровня', bullets=fish3, button=btn('Действие', '#', 'secondary'),
                                        side=side, video=media == 'video'))
    o += A('Текстовая секция',
           render=lambda: rich_text('<h2>%s</h2><p>%s <a href="#">Ссылка в тексте</a>. %s</p><h3>Подзаголовок третьего уровня</h3><ul><li>Пункт списка</li><li>Пункт списка</li></ul>'
                                    '<blockquote>Цитата или важная мысль, выделенная в тексте.</blockquote><ol><li>Нумерованный пункт</li><li>Нумерованный пункт</li></ol>%s'
                                    % (F, FL, FL, note_block('Примечание внутри текста.'))))

    # === Сервисы и состав

    cards6 = [dict(img='фото, 3:2', cat='Категория', title='Заголовок карточки', desc=FT, price='от 0 000 ₽', href='#'),
              dict(img='изображение направления, 3:2', title='Заголовок карточки', text=FT, href='#', links=[('Ссылка', '#', '0 000 ₽')] * 3),
              dict(img='изображение акции, 3:2', until='До 00 месяца', title='Заголовок акции', text=FT, price=('Подпись к цене', '0 000 ₽', '0 000 ₽'),
                   terms=['Условие', 'Условие'], button=btn('Действие', '#', 'secondary')),
              dict(img='изображение новости, 3:2', date='00.00.0000', tag='Рубрика', title='Заголовок новости до двух строк', text=FT, href='#'),
              dict(img='фото находки, 3:2', title='Заголовок кейса', rec=FL, risk=FT, cost='0 000 ₽'),
              dict(img='офис на карте, город, 3:2', map=True, title='Город', text='Индекс, город, улица, дом, офис', lines=[FT])]
    o += A('Карточки с фото',
           [opt('Вид', 'view', [('grid', 'сетка'), ('slider', 'слайдер')]),
            opt('Колонки', 'cols', [('2', '2'), ('3', '3')], when=('view', ['grid']), default='3')],
           lambda view, cols: img_cards(cards6, variant=view, cols=int(cols), note='Сноска под карточками.',
                                        h=head(F, FL, right='<a class="link-more" href="#">Ссылка справа →</a>')))
    sh = dict(img='фото, 3:2', term='Срок', title='Заголовок карточки', desc=FT, price='от 0 000 ₽', href='#')
    o += A('Горизонтальные карточки с фото',
           render=lambda: img_cards([sh, sh, sh, dict(sh, price=None)], card='h', note='Сноска под карточками.',
                                    h=head(B.title_link(F, '#'), FL, right='<a class="link-more" href="#">Ссылка справа →</a>')))

    wt = '<p>%s</p><h5>Не входит</h5><ul><li>Пункт</li></ul>' % FL

    def r_icons(head_, frame, cols):
        items = [dict(ico=I('wrench'), title='Название позиции', text=FT),
                 dict(ico=I('lightning'), title='Название позиции', list=['Пункт', 'Пункт', 'Пункт']),
                 dict(ico=I('telephone'), title='Способ связи', value='<a href="#">+7 000 000-00-00</a>', text=FT, links=[('Ссылка по теме', '#')]),
                 dict(ico=I('building-gear'), title='Карточка целиком ссылка', text=FT, href='#'),
                 dict(ico=I('star'), title='Название позиции', text=FT, button=btn('Действие', '#', 'secondary')),
                 dict(ico=I('search'), title='Тип работ', list=['Работа', 'Работа', 'Работа'], more=[wt, wt])]
        acts = (btn('Кнопка', '#', 'secondary'), '<a class="link-more" href="#">Текстовая ссылка →</a>')
        kw = (dict(h=head(F, FL, right='<div class="btns">%s%s</div>' % acts)) if head_ == 'top' else dict(intro=(F, [FL], acts[0], acts[1])))
        return icon_cards(items, cols=int(cols), frame=frame == 'yes', img='изображение объекта, 21:9', note='Сноска под карточками.', id='ic-demo', **kw)

    o += A('Карточки с иконкой',
           [opt('Шапка', 'head_', [('top', 'заголовок сверху'), ('side', 'заголовок слева, текст справа')]),
            opt('Рамка', 'frame', [('yes', 'есть'), ('no', 'нет')]),
            opt('Колонки', 'cols', N(2, 4), default='3')],
           r_icons)

    body = '<p>%s %s</p><h5>Входит</h5><ul><li>Пункт</li><li>Пункт</li></ul><h5>Не входит</h5><ul><li>Пункт</li></ul>' % (FL, FT)
    det = ['Группа', (I('wrench'), 'Название позиции', 'резюме', body), (I('lightning'), 'Название позиции', 'резюме', body), (None, 'Вопрос без значка и резюме?', None, FL),
           'Группа', (I('droplet'), 'Название позиции', 'резюме', body), (None, 'Вопрос клиента в одну строку?', None, FL)]
    o += A('Аккордеон',
           [opt('Заголовок', 'side', [('top', 'сверху'), ('left', 'слева')]),
            opt('Вид', 'flat', [('acc', 'аккордеон'), ('flat', 'всё раскрыто')]),
            opt('Плашка «Не нашли ответ?»', 'ask', [('yes', 'есть'), ('no', 'нет')])],
           lambda side, flat, ask: accordion(det, h=head(F, FL) if side == 'top' else None, side=(F, FL) if side == 'left' else None, flat=flat == 'flat',
                                             ask=('Заголовок плашки', 'Короткий текст плашки в одну-две строки.', btn('Действие')) if ask == 'yes' else None, note='Сноска к списку.'))

    tfs = [dict(name='Тариф %d' % i, for_='Кому подходит, одна-две строки', price='0 000 ₽', per='за период', extra=['Вторая строка цены'],
                button=btn('Действие')) for i in (1, 2, 3)]
    tfr = [('Группа строк', [('Позиция', [True, True, True]), ('Позиция', [False, True, True]), ('Позиция', ['1', '2', '3'])]),
           ('Группа строк', [('Позиция', ['Короткий текст', True, True]), ('Позиция', [False, False, True])])]
    o += A('Таблица тарифов', [opt('Тарифов', 'n', N(1, 3), default='3')],
           lambda n: tariff_table(F, tfs[:int(n)], [(g, [(r, v[:int(n)]) for r, v in rs]) for g, rs in tfr],
                                  lead=FL, note='Сноска к таблице. ' + PN))

    row = ['Позиция', 'Значение', 'Условие', 'Срок']
    o += A('Таблица', [opt('Столбцов значений', 'n', N(2, 3)), opt('Кнопка «Скопировать»', 'copy', [('no', 'нет'), ('yes', 'есть')])],
           lambda n, copy: data_table(['Столбец 1', 'Столбец 2', 'Столбец 3'][:int(n)],
                                      ['Группа строк'] + [row[:int(n) + 1]] * 3 + ['Группа строк'] + [row[:int(n) + 1]] * 2,
                                      first='Позиция', h=head(F, FL), note='Сноска к таблице.', copy='Скопировать' if copy == 'yes' else None))

    # поля карточки: заголовок, подзаголовок, текст (абзацы, h4, кнопки), список с галочками или прочерками, шаги, низ (телефон, кнопки)
    o += A('Две карточки',
           render=lambda: B.two_cards([dict(title='Заголовок карточки', sub='Подзаголовок карточки', body='<p>%s</p>' % FL, list=['Пункт списка', 'Пункт списка', 'Пункт списка'],
                                            foot=btn('Главное действие')),
                                       dict(title='Заголовок карточки', sub='Подзаголовок карточки', steps=[('Шаг процесса', FT)] * 3,
                                            foot=B.phone_box(TEL, 'Подпись к телефону') + btn('Второе действие', '#', 'secondary'))],
                                      h=head(F), note='Сноска к карточкам.', id='s-two'))


    # === Процесс
    o += A('Шаги', [opt('Шагов', 'n', N(3, 8), default='4')], lambda n: steps([('Шаг процесса', FT)] * int(n), h=head(F)))

    # === Доверие
    figs = [('000+', 'подпись к значению'), ('00/0', 'подпись к значению'), ('0,0', 'подпись к значению'), ('00 000', 'подпись к значению')]
    o += A('Преимущества и цифры', [opt('Преимущества', 'adv', [('yes', 'есть'), ('no', 'нет')])],
           lambda adv: why_block([(I('star'), 'Преимущество', FT)] * 4 if adv == 'yes' else None, figs, id='s-why', note='Источник данных.',
                                 h=head(F, FL, right='<a class="link-more" href="#">Ссылка справа →</a>')))
    o += A('Сравнение', render=lambda: vs_table(['Вариант 1', 'Вариант 2'], [['Параметр сравнения', 'Значение варианта 1', 'Значение варианта 2']] * 4, h=head(F)))
    o += A('Отзывы', render=lambda: reviews([('Имя Фамилия', 'Город', 'Услуга', FL, 'месяц 2026')] * 4, h=head(F)))
    o += A('Логотипы', render=lambda: partners_slider(F, FL, ['партнёр %d' % i for i in range(1, 9)]))

    # === Справка
    o += A('Список городов',
           [opt('Поле «Ваш город»', 'search', [('yes', 'есть'), ('no', 'нет')]),
            opt('Кликабельные города', 'pick', [('yes', 'да'), ('no', 'нет')], when=('search', ['yes']))],
           lambda search, pick: geography([('Первая услуга', ['Город %d' % i for i in range(1, 25)]), ('Вторая услуга', ['Город %d' % i for i in range(1, 61)])],
                                          F, FL, note='Примечание к списку.', search=search == 'yes', button=btn('Действие', '#', 'secondary'),
                                          pick=btn('Заявка', '#', 'primary', M('buy', fields=['city']), sm=True) if search == 'yes' and pick == 'yes' else None))
    fd = [('PDF', 'Название документа', '320 КБ', '01.09.2026'), ('XLSX', 'Название таблицы', '1,2 МБ', '15.08.2026'),
          ('DOCX', 'Название документа', '86 КБ', '20.07.2026'), ('PPTX', 'Название презентации', '4,6 МБ', '03.06.2026'),
          ('ZIP', 'Название архива', '12,8 МБ', '28.05.2026')]
    o += A('Документы', render=lambda: documents([dict(type=t, title=n, caption='Короткая подпись к документу', size=z, date=d) for t, n, z, d in fd], h=head(F, FL)))

    # === Медиа
    gi = [('изображение галереи %d' % i, 'Подпись к изображению') for i in range(1, 6)]
    o += A('Галерея', [opt('Вид', 'view', [('A', 'слайдер с превью'), ('B', 'сетка')])],
           lambda view: gallery(gi if view == 'A' else gi[:4], variant=view, h=head(F)))

    # === Конверсия

    def r_form(kind):
        if kind == 'lead':
            return lead_form(F, FL, fish3, id='s-form', contact=(TEL, 'Подпись к телефону'))
        mail = ('name@site.ru', 'Подпись к почте') if kind in ('sales', 'contractor') else None
        return lead_form(F, FL, fish3, id='form-' + kind, kind=kind, email=mail, contact=None if mail else (TEL, 'Подпись к телефону'))

    o += A('Форма заявки', [opt('Форма', 'kind', [('lead', 'заявка'), ('sales', 'партнёр по продажам'), ('contractor', 'исполнитель услуг'), ('refund', 'заявление на возврат'), ('ask', 'вопрос')])],
           r_form)
    o += A('Призыв к действию', [opt('Телефон', 'phone', [('normal', 'обычный'), ('big', 'крупный')])],
           lambda phone: cta('Призыв к действию в одну строку', FT, btn('Действие'), phone=True if phone == 'normal' else 'big', icon=I('chat-dots'), number=TEL), bg=False)
    o += A('Блок с выгодами', [opt('Вид', 'card', [('no', 'без карточки'), ('yes', 'в карточке')])],
           lambda card: partner_block(F, FL, [(I('star'), 'Выгода', FT)] * 3, card=card == 'yes', kicker='Надзаголовок', button=btn('Действие')))
    return o + ''.join(OUT[n] for n in ORDER)
