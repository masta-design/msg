# -*- coding: utf-8 -*-
"""Библиотека компонентов — страница для команды: мелкие элементы, из которых собраны секции.
Только то, что уже есть в _shared (blocks.py, common.py, styles/, app.js); новых компонентов здесь не придумываем.
Группы — GROUPS ниже: (название, якорь, [ряды]). Ряд — R(название, подпись, демо): подпись — функция или класс и варианты."""
import re

from common import *  # noqa: F401,F403 — общие секции, шапка, данные
from common import crumbs, search_box, BRAND_TG, BRAND_MAX
from lib_settings import F, FL, FT

TEL = '+7 000 000-00-00'  # демо обезличено, как в библиотеке секций


def code(*names):
    return ', '.join('<code>%s</code>' % n for n in names)


def R(name, sub, demo, rid=None):
    """Ряд: слева название и подпись (функция или класс, варианты), справа компонент в рабочем виде."""
    rid = rid or 'c-' + re.sub(r'[^a-z0-9]+', '-', re.sub(r'<[^>]+>', '', sub).lower()).strip('-')[:40]
    return (rid, name, '<div class="cmp" id="%s"><div class="cmp-h"><h4>%s</h4><p class="caption">%s</p></div><div class="cmp-demo">%s</div></div>'
            % (rid, name, sub, demo))


def V(label, html):
    """Вариант внутри ряда: подпись сверху, под ней компонент."""
    return '<div class="cmp-v"><p class="cmp-l">%s</p>%s</div>' % (label, html)


def row(*items):
    return '<div class="cmp-row">%s</div>' % ''.join(items)


# ------------------------------------------------------------------ 1. Основы
def g_base():
    sw = lambda var, note='': '<div class="cmp-sw"><span style="background:var(%s)"></span><code>%s</code>%s</div>' % (
        var, var, '<small class="caption">%s</small>' % note if note else '')
    sw_text = lambda var, note: '<div class="cmp-sw"><span class="cmp-sw-t" style="color:var(%s)">Аа</span><code>%s</code><small class="caption">%s</small></div>' % (var, var, note)
    sw_inv = lambda var, note: '<div class="cmp-sw"><span class="cmp-sw-t cmp-dark" style="color:var(%s)">Аа</span><code>%s</code><small class="caption">%s</small></div>' % (var, var, note)
    colors = ('<div class="cmp-sws">%s</div>' % ''.join([
        sw_text('--text-primary', 'основной текст, #111'), sw_text('--text-secondary', 'второстепенный, #555'), sw_text('--text-link', 'ссылки, #2457F5'),
        sw_inv('--text-inverse-primary', 'на тёмном фоне'), sw_inv('--text-inverse-secondary', 'на тёмном, второстепенный'), sw_inv('--text-inverse-link', 'ссылка на тёмном'),
        sw_text('--text-error', 'ошибка поля'), sw_text('--text-success', 'успех')]) +
        '<div class="cmp-sws">%s</div>' % ''.join([
            sw('--accent', 'кнопки, ссылки, активное'), sw('--accent-hover', 'наведение'), sw('--accent-soft', 'подложка наведения'),
            sw('--bg', 'фон, белый'), sw('--bg-alt', 'серый фон секции и подложки'), sw('--line', 'линии и рамки'),
            sw('--border-strong', 'рамка заметная'), sw('--ph', 'заглушка изображения')]))
    sizes = ''.join('<div class="cmp-type"><code>%s</code><p style="font-size:var(%s);line-height:var(%s)">%s</p></div>' % (v, v, lh, t) for v, lh, t in [
        ('--fs-s', '--lh-s', '14px — подписи, сноски, мелкий текст'), ('--fs-m', '--lh', '16px — основной текст'),
        ('--fs-l', '--lh-l', '18px, на телефоне 16px — лид, подзаголовки, списки')])
    weights = ''.join('<div class="cmp-type"><code>%s</code><p style="font-weight:var(%s)">%s</p></div>' % (v, v, t) for v, t in [
        ('--fw-regular', '400 — обычный текст'), ('--fw-medium', '500 — пункты меню, чипы'), ('--fw-bold', '700 — заголовки, кнопки, цена')])
    heads = ''.join('<div class="cmp-type"><code>%s, %s</code><%s>Заголовок %s</%s></div>' % (t, v, t, t, t) for t, v in [
        ('h1', '--h1-fluid 32→61'), ('h2', '--h2-fluid 24→35'), ('h3', '--h3-fluid 21→26'), ('h4', '--h4-fluid 18→20')])
    nums = ''.join('<div class="cmp-type"><code>%s</code><span class="cmp-num" style="font-size:var(%s)">%s</span><small class="caption">%s</small></div>' % (v, v, n, d) for v, n, d in [
        ('--num-step', '01', 'номер шага, 40→64'), ('--num-stat', '500 000+', 'цифры компании, 32→48'), ('--num-price', '0 000 ₽', 'цена в hero, телефон колл-центра, 28→40'),
        ('--num-gain', '0 000 ₽', 'выгода, 26→36'), ('--num-csi', '4,9', 'оценка, 24→32'), ('--num-phone', TEL, 'телефон в карточках, цена тарифа, 22→28'),
        ('--num-sum', '0 000 ₽', 'суммы в расчётах, 20→24')])
    classes = ''.join('<div class="cmp-type"><code>%s</code>%s</div>' % (c, h) for c, h in [
        ('.kicker', '<p class="kicker">Надзаголовок</p>'), ('.lead', '<p class="lead">%s</p>' % FL), ('.muted', '<p class="muted">%s</p>' % FT),
        ('.caption', '<p class="caption">Подпись под элементом</p>'), ('.small', '<p class="small">Мелкий текст основного цвета</p>'),
        ('.note-foot', '<p class="note-foot" style="margin-top:0">* Сноска под секцией.</p>')])
    sp = ''.join('<div class="cmp-sp"><code>--sp-%d</code><span style="width:var(--sp-%d)"></span><small class="caption">%d px, на 768px и уже — %d px</small></div>'
                 % (n, n, n, n // 2 + 4) for n in (16, 18, 20, 24, 28, 32, 36, 40, 48, 56, 64, 72, 80, 96, 120, 128))
    sp += ''.join('<div class="cmp-sp"><code>%s</code><span style="width:var(%s)"></span><small class="caption">%s</small></div>' % (v, v, d) for v, d in [
        ('--sec-py', 'отступ секции сверху и снизу, = --sp-96'), ('--same-gap', 'между секциями с одним фоном, = --sp-128'), ('--hero-gap', 'от hero до белой секции, = --sp-96')])
    return [
        R('Цвета', 'Текст: 3 цвета и те же 3 на тёмном фоне, цвета валидации. Ниже — акцент, фоны, линии. Токены в ' + code('01-base.css'), colors, 'c-colors'),
        R('Размеры текста', '3 размера, высота строки — формула «размер + добавка»: ' + code('--lh-s', '--lh', '--lh-l') + '. Настройки — ' + code('scale.py'), sizes, 'c-sizes'),
        R('Толщина текста', '3 толщины', weights, 'c-weights'),
        R('Заголовки', 'h1–h4 или классы ' + code('.h1', '.h2', '.h3', '.h4') + '; плавно от 360 до 1680px. В колонках сеток — ' + code('--h3-col', '--h4-col'), heads, 'c-heads'),
        R('Крупные цифры', 'Только через токены ' + code('--num-*') + ', высота строки ' + code('--lh-h'), nums, 'c-nums'),
        R('Классы текста', 'Надзаголовок, лид, второстепенный текст, подпись, мелкий текст, сноска', classes, 'c-text'),
        R('Шапка секции', code('head(title, lead, kicker, right, tag)') + ': надзаголовок, заголовок, подзаголовок; справа ссылка или кнопка (' + code('right') + ')',
          head(F, FL, kicker='Надзаголовок', right='<a class="link-more" href="#">Ссылка справа %s</a>' % I('chevron_right')), 'c-head'),
        R('Отступы', 'Гибкие ' + code('--sp-N') + ': N px от 1680px, N/2 + 4 px на 768px и уже, между ними плавно. Внутри текста — в ' + code('lh'), sp, 'c-space'),
    ]


# ------------------------------------------------------------------ 2. Кнопки и ссылки
def g_buttons():
    acc_ctl = ('<div class="acc-all"><button type="button">Раскрыть все%s</button><button type="button" disabled>Закрыть все%s</button></div>'
               % (I('expand_more'), I('expand_less')))
    return [
        R('Кнопки', code("btn(text, href, kind, attrs, sm)") + ': ' + code('kind=\'primary\'', '\'secondary\'') + ', маленькая ' + code('sm=True') + ' (' + code('.btn-sm') + ')',
          row(V('primary', btn('Главное действие')), V('secondary', btn('Второе действие', '#', 'secondary')),
              V('primary, sm', btn('Маленькая', sm=True)), V('secondary, sm', btn('Маленькая', '#', 'secondary', sm=True))), 'c-btn'),
        R('Кнопка на всю ширину', code('.btn-block') + ' — кнопка отправки формы. В мобильной версии кнопки секций на всю ширину сами (' + code('06-responsive.css') + ')',
          '<div class="cmp-narrow">%s</div>' % '<button class="btn btn-primary btn-block" type="button">Отправить заявку</button>', 'c-btn-block'),
        R('Группа кнопок', code('.btns') + ' — кнопки в ряд с промежутком 12px',
          '<div class="btns">%s%s</div>' % (btn('Главное действие'), btn('Второе действие', '#', 'secondary')), 'c-btns'),
        R('Ссылка в тексте', 'Синяя, при наведении темнее и с подчёркиванием. В таблице — цветом текста с подчёркиванием (' + code('.dtable a') + ')',
          '<p>Обычный текст и <a href="#">ссылка в тексте</a>, затем снова текст.</p>', 'c-link'),
        R('Ссылка с шевроном', code('.link-more') + ' + ' + code("I('chevron_right')") + ': «Все новости», «Ссылка на раздел». Кнопка-ссылка — ' + code('button.link-more'),
          row(V('a.link-more', '<a class="link-more" href="#">Ссылка на раздел %s</a>' % I('chevron_right')),
              V('button.link-more', '<button type="button" class="link-more">Показать все города (24)</button>')), 'c-link-more'),
        R('Заголовок-ссылка', code('title_link(title, href)') + ' — заголовок секции со стрелкой (группы сервисов в каталоге)',
          '<h2>%s</h2>' % B.title_link('Заголовок-ссылка', '#'), 'c-title-link'),
        R('Текстовые кнопки', code('.acc-all') + ' — «Раскрыть все» и «Закрыть все» над аккордеоном; неактивная, когда делать нечего', acc_ctl, 'c-acc-all'),
        R('Кнопка «Скопировать»', code("_copy_btn(text, attr, short)") + ' — иконка и подпись, после нажатия «Скопировано»',
          B._copy_btn('Скопировать', 'data-copy-text="Текст для копирования"'), 'c-copy'),
    ]


# ------------------------------------------------------------------ 3. Формы
def g_forms():
    f = B.field
    return [
        R('Поле ввода', code("field(label, name, req, kind, hint, cls, tip)") + ': ' + code('kind') + ' — тип поля (text, tel, email, number, date); ' + code('req') + ' — звёздочка; ' + code('hint') + ' — подсказка в поле',
          '<div class="cmp-form">%s%s%s%s</div>' % (f('Имя', 'n1', True), f('Телефон', 'n2', True, 'tel', '+7 ___ ___-__-__'),
                                                   f('Площадь, м²', 'n3', kind='number', hint='Например, 54'), f('Дата передачи ключей', 'n4', kind='date')), 'c-field'),
        R('Многострочное поле', code("field(..., kind='area')"), '<div class="cmp-form">%s</div>' % f('Комментарий', 'n5', kind='area', hint='Опишите ситуацию или вопрос'), 'c-area'),
        R('Выпадающий список', code("field(..., kind=[варианты])") + '; список сервисов — ' + code("kind='service'"),
          '<div class="cmp-form">%s%s</div>' % (f('Тема', 'n6', kind=['Первый вариант', 'Второй вариант', 'Третий вариант']), f('Сервис', 'n7', True, 'service')), 'c-select'),
        R('Подсказка под полем', code("field(..., tip='…')") + ' → ' + code('.form-hint'), '<div class="cmp-form">%s</div>' % f('Номер сертификата', 'n8', hint='Например, ДС-000123', tip='Номер указан в письме, которое пришло после покупки'), 'c-tip'),
        R('Ошибка поля', code('.field.err') + ' — красная рамка у пустого обязательного поля, ставит ' + code('app.js') + ' при отправке. Текста ошибки под полем нет',
          '<div class="cmp-form">%s%s</div>' % (f('Имя', 'n9', True, cls='err'), f('Сервис', 'n10', True, 'service', cls='err')), 'c-err'),
        R('Галочка согласия', code('.agree') + ' (' + code('_agree()') + ') — единственный чекбокс на сайте; без звёздочки', '<div class="cmp-narrow">%s</div>' % B._agree(), 'c-agree'),
        R('Переключатель', code("seg(label, name, options, cls)") + ' — радиокнопки в виде сегментов; 3 варианта, на 2 — ' + code("cls='seg-2'"),
          '<div class="cmp-form">%s%s</div>' % (B.seg('Три варианта', 'sg1', [('a', 'Первый'), ('b', 'Второй'), ('c', 'Третий')]),
                                               B.seg('Два варианта', 'sg2', [('a', 'Первый'), ('b', 'Второй')], 'seg-2')), 'c-seg'),
        R('Строка выбранного сервиса', code('svc_line(service)') + ' → ' + code('.form-svc') + ': сервис и акция в форме, заполняет окно заявки', '<div class="cmp-narrow">%s</div>' % B.svc_line('Название сервиса'), 'c-svc-line'),
        R('Форма целиком', code("form_fields(kind='ask')") + ' в ' + code('.form-wrap') + ': нажмите «Отправить» пустой — поля с ошибкой; заполненной — экран ' + code('.success'),
          '<div class="card form-card form-wrap cmp-narrow">%s</div>' % B.form_fields(kind='ask'), 'c-form'),
        R('Телефон с подписью', code('phone_box(number, caption)') + ' → ' + code('.phone-box', '.phone-big'), B.phone_box(TEL, 'Подпись к телефону'), 'c-phone'),
        R('Поиск', code('search_box()') + ' в ' + code('common.py') + ' — поле поиска с выпадающим окном (популярные запросы, сервисы); сейчас в окне поиска шапки и на странице 404',
          '<div class="cmp-search">%s</div>' % search_box(), 'c-search'),
    ]


# ------------------------------------------------------------------ 4. Иконки
def g_icons():
    used = [('chevron_right', 'ссылки, «Дальше»'), ('chevron_left', 'назад, слайдер'), ('expand_more', 'раскрыть'), ('expand_less', 'закрыть'),
            ('arrow_outward', 'карточка-ссылка'), ('arrow_back', 'пагинация'), ('arrow_forward', 'пагинация'), ('download', 'скачать'),
            ('content_copy', 'скопировать'), ('search', 'поиск'), ('info', 'примечание'), ('warning', 'предупреждение')]
    used_b = [('check', 'галочка «входит», успех'), ('add', 'аккордеон'), ('remove', 'аккордеон'), ('close', 'закрыть окно')]
    cell = lambda n, d, m='': '<div class="cmp-ic">%s<code>%s</code><small class="caption">%s</small></div>' % (I(n, m), n, d)
    files = ''.join('<div class="cmp-ic">%s<code>%s</code><small class="caption">%s</small></div>' % (I(i), i, t) for t, i in B.FILE_ICONS.items() if t != 'DOC')
    files += '<div class="cmp-ic">%s<code>draft</code><small class="caption">другой тип</small></div>' % I('draft')
    return [
        R('Иконка', code("I('имя', mod)") + ' — Material Symbols Sharp, имена на fonts.google.com/icons. Размер 1.2em от текста, цвет — цвет текста рядом',
          row(V('тонкая, по умолчанию', '<span class="cmp-big">%s %s %s</span>' % (I('home'), I('star'), I('check'))),
              V("толще, 'b' — к жирному тексту", '<span class="cmp-big">%s %s %s</span>' % (I('home', 'b'), I('star', 'b'), I('check', 'b'))),
              V("залитая, 'fill' — звёзды, play", '<span class="cmp-big">%s %s</span>' % (I('star', 'fill'), I('play_arrow', 'fill')))), 'c-icon'),
        R('Иконка рядом с текстом', 'Размер следует за текстом; синяя ссылка — синяя иконка',
          row(V('14px', '<p class="small">%s Мелкий текст</p>' % I('info')), V('16px', '<p>%s Основной текст</p>' % I('info')),
              V('18px', '<p class="lead">%s Крупный текст</p>' % I('info')), V('ссылка', '<a href="#">%s Ссылка с иконкой</a>' % I('download'))), 'c-icon-text'),
        R('Иконки на сайте', 'Тонкие', '<div class="cmp-ics">%s</div>' % ''.join(cell(n, d) for n, d in used), 'c-icons-used'),
        R('Иконки толще', code("'b'") + ' — к жирному тексту и элементам управления', '<div class="cmp-ics">%s</div>' % ''.join(cell(n, d, 'b') for n, d in used_b), 'c-icons-b'),
        R('Значки типов файлов', code('FILE_ICONS') + ' в ' + code('blocks.py') + ': PDF, DOCX и DOC, XLSX, PPTX, ZIP; остальные — ' + code('draft'), '<div class="cmp-ics">%s</div>' % files, 'c-files-ic'),
        R('Логотипы мессенджеров', code('BRAND_TG', 'BRAND_MAX') + ' в ' + code('common.py') + ' — одноцветные SVG, единственное исключение из Material Symbols',
          '<div class="btns"><a class="ct-pill" href="#">%sTelegram</a><a class="ct-pill" href="#">%sMAX</a></div>' % (BRAND_TG, BRAND_MAX), 'c-brand'),
    ]


# ------------------------------------------------------------------ 5. Навигация
def g_nav():
    cr = crumbs([('Главная', '#'), ('Раздел', '#'), ('Подраздел', '#'), ('Текущая страница', None)]).replace('class="wrap crumbs"', 'class="crumbs"')
    sn = B.subnav([('cmp-x1', 'Первый раздел'), ('cmp-x2', 'Второй раздел'), ('cmp-x3', 'Третий раздел'), ('cmp-x4', 'Четвёртый раздел')]).replace('class="sn"', 'class="sn is-active"', 1)
    chips = ''.join('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s <span class="count">%d</span></button>'
                    % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, t, c) for i, (t, c) in enumerate([('Первая вкладка', 24), ('Вторая', 60), ('Третья', 8)]))
    panels = ''.join('<div role="tabpanel" data-panel="%d"%s><p class="muted">Содержимое вкладки %d.</p></div>' % (i, '' if i == 0 else ' hidden', i + 1) for i in range(3))
    tabs = '<div data-tabs><div class="tab-chips" role="tablist">%s</div>%s</div>' % (chips, panels)
    mt = '<div class="mtabs cmp-narrow"><button class="is-active" type="button">Первая вкладка</button><button type="button">Вторая</button><button type="button">Третья</button></div>'
    slides = ''.join('<div>%s</div>' % ph('слайд %d, 3:2' % i, '3x2') for i in range(1, 7))
    slider = '<div class="slider"><div class="slider-track">%s</div>%s</div>' % (slides, B.slider_nav())
    return [
        R('Хлебные крошки', code('crumbs(items)') + ' в ' + code('common.py') + ' (на страницах — ' + code('C(...)') + '); текущей страницы нет, на телефоне только предыдущий раздел', cr, 'c-crumbs'),
        R('Подменю', code('subnav(items)') + ' — разделы страницы, активный подсвечивается при прокрутке. На страницах прилипает под шапкой', '<div class="cmp-subnav">%s</div>' % sn, 'c-subnav'),
        R('Вкладки', code('.tab-chips') + ' из ' + code('.chip') + ' в ' + code('[data-tabs]') + ': ' + code('data-tab') + ' ↔ ' + code('data-panel') + '; ' + code('.count') + ' — число. Так устроены ' + code('page_tabs()') + ', вкладки «Списка городов» и «Таблицы тарифов» на телефоне', tabs, 'c-tabs'),
        R('Вкладки окна заявки', code('.mtabs') + ' — только в окне заявки (' + code('modal_html()') + '), там они и работают', mt, 'c-mtabs'),
        R('Пагинация', code('pager(cur, total)') + ' по гайду Контура: номера, многоточия, «Дальше» (на последней серая), Ctrl + ← / →. В секции — ' + code('img_cards(..., pages=(cur, total))'),
          row(V('3 страницы, первая', B.pager(1, 3)), V('12 страниц, пятая', B.pager(5, 12)), V('12 страниц, последняя', B.pager(12, 12))), 'c-pager'),
        R('Слайдер', code('.slider', '.slider-track') + ' + ' + code('slider_nav()') + ': точки слева (' + code('.dot', '.dot.is-active') + ', ставит ' + code('app.js') + '), стрелки справа (' + code('.slider-btn') + ', у края неактивна)', slider, 'c-slider'),
    ]


# ------------------------------------------------------------------ 6. Карточки
def g_cards():
    sv = lambda **c: B.img_card(dict(img='фото карточки, 3:2', title='Заголовок карточки', **c))
    ics = [dict(ico=I('home_repair_service'), title='С описанием', text=FT), dict(ico=I('fact_check'), title='Со списком', list=['Пункт списка', 'Пункт списка', 'Пункт списка']),
           dict(ico=I('key'), title='Карточка-ссылка', text=FT, href='#')]
    files = [('Название документа в одну-две строки', 'PDF, 320 КБ, от 01.09.2026'), ('Таблица', 'XLSX, 48 КБ, от 01.09.2026'), ('Архив', 'ZIP, 2,1 МБ, от 01.09.2026')]
    return [
        R('Карточка', code('.card') + ' — белая с рамкой: форма заявки, «Две карточки»', '<div class="card cmp-narrow"><h4>Заголовок карточки</h4><p class="muted">%s</p></div>' % FT, 'c-card'),
        R('Карточка с фото', code('img_card(c)') + ' → ' + code('.svc') + ': всегда вертикальная, фото 3:2. Плашка на фото только с датой (' + code('date', 'until') + '), цена с периодом через слэш (' + code('price') + '), описание, ссылки-капсулы (' + code('links') + '), кнопка; с ' + code('href') + ' — карточка целиком ссылка',
          '<div class="grid g3">%s%s%s</div>' % (sv(date='1 декабря 2026', desc=FT, href='#'), sv(price='0 000 ₽ / на 1 год', desc=FT, button=btn('Действие', sm=True)),
                                                sv(desc=FT, href='#', links=[('Первая ссылка', '#'), ('Вторая', '#', '0 000 ₽')])), 'c-svc'),
        R('Карточка со значком', code('icon_card(it)') + ' в ' + code('.ic-grid') + ' (секция «Карточки с иконкой»): значок, заголовок, текст или список; с ' + code('href') + ' — стрелка ' + code('.ic-go'),
          '<div class="grid g3 ic-grid">%s</div>' % ''.join(B.icon_card(it, go=True) for it in ics), 'c-inc'),
        R('Карточка документа', code('.file') + ' (секция «Документы»): значок типа файла, название, размер и дата, значок скачивания; карточка целиком ссылка',
          '<div class="grid g3">%s</div>' % re.sub(r'^<div class="files">|</div>$', '', B.documents(files, id='bare')), 'c-file'),
        R('Номер шага', code('.step-n') + ' в ' + code('_steps_v(items)') + ' (шаги столбиком в «Двух карточках»)', '<div class="cmp-narrow">%s</div>' % B._steps_v([('Шаг процесса', FT), ('Второй шаг', FT), 'Шаг без описания']), 'c-step-n'),
    ]


# ------------------------------------------------------------------ 7. Содержимое
def g_content():
    acc = B.accordion(['Подпись группы', ('Пункт аккордеона', FL), (I('info'), 'Пункт с резюме', 'Короткое резюме второй строкой', FL), 'Вторая группа', ('Пункт аккордеона', FL)], '', id='bare')
    ctl = ('<div class="acc-all"><button type="button" data-acc-all="open">Раскрыть все%s</button>'
           '<button type="button" data-acc-all="close">Закрыть все%s</button></div>' % (I('expand_more'), I('expand_less')))
    r = ['Позиция', 'Значение', 'Условие с <a href="#">ссылкой</a>']
    tbl = B.data_table(['Столбец 1', 'Столбец 2'], ['Группа строк', r, r, 'Группа строк', r], first='Позиция', id='bare', note='Сноска к таблице.', copy='Скопировать')
    return [
        R('Аккордеон', code("accordion(items, title, ...)") + '; без секции — ' + code("id='bare'") + ' (для текста статьи). Пункт — ' + code('details.acc-card') + ', резюме второй строкой, подписи групп; при загрузке открыт первый',
          '<section class="cmp-sec"><div class="acc-box">%s%s</div></section>' % (ctl, acc), 'c-acc'),
        R('Примечание', code("note_block(text, variant, link)") + ': ' + code("'info'") + ' на подложке, ' + code("'warn'") + ' в рамке; ' + code('link=(ссылка, текст)'),
          '<div class="cmp-col">%s%s%s</div>' % (B.note_block('Примечание к тексту.'), B.note_block('Предупреждение, которое важно не пропустить.', 'warn'),
                                                B.note_block('Примечание со ссылкой.', link=('#', 'Подробнее'))), 'c-note'),
        R('Таблица', code("data_table(cols, rows, first, note, copy)") + '; без секции — ' + code("id='bare'") + '. Строки-полосы, группы, ссылки в ячейках цветом текста, кнопка «Скопировать» (' + code('.dt-copy') + ')',
          '<section class="cmp-sec">%s</section>' % tbl, 'c-dtable'),
        R('Списки', code('check_list(items)') + ' → ' + code('.check') + ' (галочки, «входит»); ' + code("check_list(items, 'check dash')") + ' — прочерки («не входит»)',
          row(V('.check', B.check_list(['Пункт списка', 'Второй пункт', 'Третий пункт'])), V('.check.dash', B.check_list(['Пункт списка', 'Второй пункт'], 'check dash'))), 'c-lists'),
        R('Цена', code('.price') + ' с периодом в ' + code('small') + '; период через слэш', '<span class="price">0 000 ₽ <small>/ на 1 год</small></span>', 'c-price'),
    ]


# ------------------------------------------------------------------ 8. Медиа и окно
def g_media():
    phs = row(*[V(r.replace('x', ':'), ph('заглушка %s' % r, r)) for r in ('16x9', '4x3', '3x2', '1x1', '3x4', '21x9')])
    video = '<div class="cmp-narrow">%s</div>' % B.hero_media('ролик об услуге', '16x9', 'click')
    return [
        R('Заглушка изображения', code("ph('что изображено', ratio)") + ': только фон, описание в ' + code('aria-label') + '; пропорции ' + code('.r-16x9', '.r-4x3', '.r-3x2', '.r-1x1', '.r-3x4', '.r-21x9'), '<div class="cmp-phs">%s</div>' % phs, 'c-ph'),
        R('Заглушка видео', code('.ph-play') + ' — кнопка play по центру; ' + code("hero_media(label, ratio, video='click')") + ' в hero, ' + code('art_video()') + ' в статье. Нажатие запускает «воспроизведение»', video, 'c-video'),
        R('Модальное окно', 'Одно окно заявки на все страницы (' + code('modal_html()') + '); открывает любая кнопка с ' + code("M(tab, service, ...)") + ', заголовок окна — текст кнопки',
          row(V("M('buy')", btn('Оставить заявку', '#', 'primary', M('buy'))), V("M('buy', service)", btn('Оформить сервис', '#', 'secondary', M('buy', 'Название сервиса'))),
              V("M('cert')", btn('Получить помощь', '#', 'secondary', M('cert'))), V("M('ask')", btn('Задать вопрос', '#', 'secondary', M('ask'))),
              V("M('partner', who='sales')", btn('Стать партнёром', '#', 'secondary', M('partner', who='sales')))), 'c-modal'),
    ]


# ------------------------------------------------------------------ 9. Текст статьи
def g_article():
    rich = ('<div class="rich cmp-rich">%s<h2>Заголовок второго уровня</h2><p>%s <a href="#">Ссылка в тексте</a>. <strong>Выделенный текст.</strong> %s</p>'
            '<h3>Заголовок третьего уровня</h3><ul><li>Пункт списка</li><li>Пункт списка</li></ul><h4>Заголовок четвёртого уровня</h4>'
            '<ol><li>Нумерованный пункт</li><li>Нумерованный пункт</li></ol><blockquote>Цитата или важная мысль, выделенная в тексте.</blockquote></div>'
            % (B.art_lead('Лид — вступление крупнее обычного текста, первым в статье. ' + FT), FL, FT))
    return [
        R('Текст', code('.rich') + ' (' + code('rich_text()') + ', ' + code('article()') + '): лид ' + code('art_lead()') + ', h2–h4, абзацы не шире 65 знаков, ссылки, списки, ' + code('blockquote'), rich, 'c-rich'),
        R('Цитата с подписью', code('art_quote(text, who, role)'), '<div class="rich cmp-rich">%s</div>' % B.art_quote('Текст цитаты в одно-два предложения.', 'Имя Фамилия', 'Должность'), 'c-quote'),
        R('Фото с подписью', code("art_figure(label, caption, ratio)") + ': на ширину колонки; вертикальное (3x4, 2x3, 9x16) — не выше 60% экрана',
          '<div class="rich cmp-rich">%s%s</div>' % (B.art_figure('фото к статье, 16:9', 'Подпись к фото'), B.art_figure('вертикальное фото, 3:4', 'Вертикальное фото', '3x4')), 'c-figure'),
        R('Видео с подписью', code('art_video(label, caption)') + ' — 16:9, play по центру', '<div class="rich cmp-rich">%s</div>' % B.art_video('ролик к статье', 'Подпись к видео'), 'c-art-video'),
        R('Документы в тексте', code("documents(items, id='bare')") + ' → ' + code('.files') + ' — карточки столбиком; так же в текст ставятся ' + code("data_table(..., id='bare')") + ' и ' + code("accordion(..., id='bare')"),
          '<div class="rich cmp-rich">%s</div>' % B.documents([('Название документа', 'PDF, 320 КБ, от 01.09.2026'), ('Второй документ', 'DOCX, 54 КБ, от 01.09.2026')], id='bare'), 'c-art-docs'),
    ]


GROUPS = [('Основы', 'base', g_base), ('Кнопки и ссылки', 'buttons', g_buttons), ('Формы', 'forms', g_forms), ('Иконки', 'icons', g_icons),
          ('Навигация', 'nav', g_nav), ('Карточки', 'cards', g_cards), ('Содержимое', 'content', g_content), ('Медиа и окно', 'media', g_media),
          ('Текст статьи', 'article', g_article)]


def p_components():
    groups = [(t, a, fn()) for t, a, fn in GROUPS]
    toc = ''.join('<div><h4><a href="#%s">%s</a></h4><ul class="plain">%s</ul></div>' % (a, t, ''.join('<li><a href="#%s">%s</a></li>' % (rid, n) for rid, n, _ in rows))
                  for t, a, rows in groups)
    o = hero('C', 'Библиотека компонентов', lead='Кнопки, поля, иконки, карточки и другие элементы, из которых собраны секции. '
             'Секции целиком — в <a href="%s">Библиотеке секций</a>' % L('blocks'))
    o += sec('<div class="toc cmp-toc">%s</div>' % toc)
    for t, a, rows in groups:
        o += ann('', t, a) + sec('<div class="cmp-list">%s</div>' % ''.join(h for _, _, h in rows))
    return o
