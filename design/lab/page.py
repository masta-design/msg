# -*- coding: utf-8 -*-
"""Демо-страница вариантов (временная). Здесь показываем варианты секций до выбора пользователя.
Удалять только после того, как закончим подбор вариантов для всех секций, или по просьбе пользователя.
2026-12-05: варианты по референсам пользователя из Figma (файл «МСГ (MSG)», страница Page 1). Все восемь утверждены и перенесены на страницы:
карточки с иконкой, цифры, призыв к действию, отзывы, логотипы, футер, галерея, список городов. Сейчас вариантов нет.
Вспомогательное: variant() — вкладки с данными страниц, page_data() — данные из page.py страницы,
calls() — аргументы, с которыми страница вызывает секцию (данные берутся с настоящих страниц без копирования),
cfg_block() — исходный блок с окном «Настройки»."""
import importlib.util
import os
import re

from common import *  # noqa: F401,F403 — общие секции, шапка, данные
import blocks as BL
from lib_settings import cfg_block

MOB = 'https://mobbin.com/sites/sections/'
FIGMA = 'https://www.figma.com/design/5miRzCACV0iwdrnZTjgQt4/'
DESIGN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ================================================================ Служебная разметка вариантов
def label(code, title, idea, refs):
    """refs — [(название, id в Mobbin), ...] или строка (референс не из Mobbin)."""
    if isinstance(refs, str):
        r = 'Референс: %s' % refs
    else:
        r = 'Примеры в Mobbin: ' + ', '.join('<a href="%s%s" target="_blank" rel="noopener">%s</a>' % (MOB, i, n) for n, i in refs)
    return ('<div class="lab-v"><div class="wrap"><p class="lab-code">%s</p><div><h3>%s</h3><p>%s</p><p class="lab-refs">%s</p></div></div></div>'
            % (code, title, idea, r))


def variant(code, title, idea, refs, sets, render):
    """Вариант с переключателем данных: одна вкладка = данные одной страницы сайта (sets — список dict с ключом name)."""
    chips = ''.join('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s</button>'
                    % (' is-active' if k == 0 else '', 'true' if k == 0 else 'false', k, d['name']) for k, d in enumerate(sets))
    panels = ''.join('<div data-panel="%d"%s>%s</div>' % (k, '' if k == 0 else ' hidden', render(d)) for k, d in enumerate(sets))
    return ('<div class="lab-var ann-stop" data-tabs>%s<div class="lab-sets"><div class="wrap"><span>Данные страницы:</span>'
            '<div class="tab-chips" role="tablist">%s</div></div></div>%s</div>' % (label(code, title, idea, refs), chips, panels))


def part(title, text):
    return '<div class="lab-part ann-stop"><div class="wrap"><h2>%s</h2><p class="lead">%s</p></div></div>' % (title, text)


def _load(folder):
    spec = importlib.util.spec_from_file_location('lab_src_' + folder.replace('-', '_'), os.path.join(DESIGN, folder, 'page.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def page_data(folder, name):
    """Данные с настоящей страницы (переменная модуля её page.py), без копирования."""
    return getattr(_load(folder), name)


def calls(folder, fn, name):
    """Все вызовы секции name на странице: [(args, kwargs), ...]. Страница собирается с подменённой функцией секции."""
    mod, got = _load(folder), []

    def rec(*a, **k):
        got.append((a, k))
        return ''
    setattr(mod, name, rec)
    getattr(mod, fn)()
    return got


def src(anchor, name, demo, bg=True):
    """Исходный блок: как секция выглядит сейчас, с окном «Настройки», как в библиотеке."""
    return cfg_block(anchor, 'Исходный блок: ' + name, *demo, bg=bg)


# ================================================================ Страница
def fig_ref(section):
    return '<a href="%s" target="_blank" rel="noopener">Figma, секция «%s»</a>' % (FIGMA, section)


# ================================================================ Шапка: варианты H1 и H3 (референсы пользователя, Figma, секция «Header»)
# Разделы меню те же, что сейчас; «Информация» и «О компании» объединены в «Компанию». Описания продуктов — из карточек сервисов (CARDS),
# описания остальных пунктов — черновые (не тексты клиента).
HX_SVC = [('Недвижимость', 'Сервисы для недвижимости', 'realty', ('home-service', 'checkup', 'acceptance', 'appraisal')),
          ('Авто', 'Сервисы для авто', 'auto', ('tech', 'drive', 'tires')),
          ('Жизнь', 'Сервисы для жизни', 'life', ('fin', 'multi', 'expert', 'legal'))]
HX_ICON = {'home-service': 'home_repair_service', 'checkup': 'fact_check', 'acceptance': 'key', 'appraisal': 'request_quote',
           'tech': 'car_crash', 'drive': 'sell', 'tires': 'tire_repair',
           'fin': 'shield_lock', 'multi': 'verified_user', 'expert': 'badge', 'legal': 'gavel'}
HX_MENU = [('clients', 'Клиентам', [('Как получить сервис', 'howto', 'Подключение и вызов специалиста'),
                                     ('Отказ от договора и возврат', 'refund', 'Порядок и условия возврата'),
                                     ('Вопросы и ответы', 'faq', 'Ответы на частые вопросы')]),
           ('partners', 'Партнёрам', [('Стать партнёром по продажам', 'sales', 'Предлагайте сервисы МСГ своим клиентам'),
                                       ('Стать исполнителем услуг', 'contractor', 'Выполняйте заявки клиентов МСГ')]),
           ('company', 'Компания', [('О компании', 'about', 'Кто мы и как работаем'), ('Новости', 'news', 'События и обновления'),
                                    ('Контакты', 'contacts', 'Телефон, почта и адреса'),
                                    ('Правовая информация и документы', 'docs', 'Правила сервисов и документы компании')])]
HX_POPULAR = [('Сантехник', 'home-service'), ('Электрик', 'home-service'), ('Приёмка квартиры', 'acceptance'),
              ('Оценка для ипотеки', 'appraisal'), ('Эвакуатор', 'roadside')]


def hx_logo(h):
    return ('<a class="hx-logo" href="%s" aria-label="МультиСервисГарант, на главную">'
            '<img src="../_shared/assets/msg-logo.svg" alt="" style="height:%dpx"></a>' % (L('home'), h))


def hx_prod(k):
    c = CARDS[k]
    return ('<a class="hx-prod" href="%s">%s<span><b>%s</b><small>%s</small></span></a>'
            % (c['href'], I(HX_ICON[k]), c['title'], c['desc'].rstrip('.')))


def hx_link(t, k, d, cls='hx-link'):
    return '<a class="%s" href="%s"><b>%s</b><small>%s</small></a>' % (cls, L(k), t, d)


def hx_item(key, title):
    return ('<button type="button" class="hx-item" data-hx="%s" aria-expanded="false">%s%s</button>'
            % (key, title, I('expand_more')))


def hx_plain(title, k):
    return '<a class="hx-item" href="%s">%s</a>' % (L(k), title)


def hx_phone():
    return ('<div class="hx-phone"><a href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span></div>'
            % (PHONE_TEL, PHONE))


def hx_nav5():
    """Пять пунктов: «Наши сервисы», «Акции», «Клиентам», «Партнёрам», «Компания»."""
    return (hx_item('services', 'Наши сервисы') + hx_plain('Акции', 'promo')
            + ''.join(hx_item(k, t) for k, t, _ in HX_MENU))


def hx_groups(cls='hx-svc3'):
    return '<div class="%s">%s</div>' % (cls, ''.join(
        '<div><a class="hx-head" href="%s">%s%s</a>%s</div>' % (L(key), long, I('chevron_right'), ''.join(hx_prod(k) for k in keys))
        for _, long, key, keys in HX_SVC))


def hx_all():
    return '<a class="hx-all" href="%s">Все сервисы%s</a>' % (L('services'), I('chevron_right'))


def hx_stage(header, cls=''):
    """Сцена варианта: шапка, под ней заглушка страницы и слой затемнения с размытием (при открытом меню)."""
    return ('<div class="hx-stage %s">%s<div class="wrap hx-fake">%s</div><div class="hx-dim"></div></div>'
            % (cls, header, ph('первый экран страницы', '21x9')))


def hx1():
    """H1: три зоны в одну строку — логотип, меню в капсуле по центру, справа поиск, телефон, заявка.
    Выпадающее окно всегда одной ширины, по центру, содержимое соседних пунктов сменяется со сдвигом."""
    panes = ('<div class="hx-pane" data-pane="services">%s%s</div>' % (hx_groups(), hx_all())
             + ''.join('<div class="hx-pane" data-pane="%s"><div class="hx-list">%s</div></div>'
                       % (k, ''.join(hx_link(*x) for x in items)) for k, _, items in HX_MENU))
    return ('<header class="hx hx1"><div class="wrap hx-bar">%s<nav class="hx-pill" aria-label="Основное меню">%s</nav>'
            '<div class="hx-right"><button type="button" class="hx-ico" data-hx-search aria-label="Поиск">%s</button>%s%s</div>'
            '<div class="hx-drop">%s</div></div></header>'
            % (hx_logo(64), hx_nav5(), I('search'), hx_phone(), lead_btn('', 'lab', 'primary'), panes))


def hx3():
    """H3: шапка — плашка с отступом от краёв над страницей. Меню слева от центра, справа кнопка-поле поиска, телефон, заявка.
    Выпадающее окно — вторая плашка той же ширины: слева название раздела и кнопка, справа пункты крупным шрифтом."""
    def pane(key, title, body, more=''):
        return ('<div class="hx-pane" data-pane="%s"><div class="hx-fr"><div class="hx-intro"><p class="h3">%s</p>%s</div>%s</div></div>'
                % (key, title, more, body))
    panes = (pane('services', 'Наши сервисы', hx_groups(), btn('Все сервисы', L('services'), 'secondary', sm=True))
             + ''.join(pane(k, t, '<div class="hx-list2">%s</div>' % ''.join(hx_link(*x) for x in items)) for k, t, items in HX_MENU))
    return ('<header class="hx hx3"><div class="wrap"><div class="hx-bar">%s<nav aria-label="Основное меню">%s</nav>'
            '<div class="hx-right"><button type="button" class="hx-sbtn" data-hx-search>%s<span>Поиск</span></button>%s%s</div></div>'
            '<div class="hx-drop">%s</div></div></header>'
            % (hx_logo(60), hx_nav5(), I('search'), hx_phone(), lead_btn('', 'lab', 'primary'), panes))


def hx_search():
    """Поиск в отдельном окне поверх страницы (общий для трёх вариантов)."""
    rows = ''.join('<a href="%s">%s%s</a>' % (L(k), I('search'), t) for t, k in HX_POPULAR)
    return ('<div class="hx-search" hidden><div class="hx-s-in" role="dialog" aria-label="Поиск">'
            '<label class="hx-s-field">%s<input type="search" placeholder="Найти сервис или услугу" aria-label="Найти сервис или услугу">'
            '<button type="button" class="hx-s-x" data-hx-close aria-label="Закрыть">%s</button></label>'
            '<p class="caption">Частые запросы</p><div class="hx-s-list">%s</div>%s</div></div>'
            % (I('search'), I('close'), rows, hx_all()))


def p_lab():
    o = ('<section class="sec lab-intro"><div class="wrap"><h1>Демо-страница вариантов</h1>'
         '<p class="lead">Временная страница: варианты секций до выбора. Сейчас здесь два варианта шапки</p></div></section>')
    ref = fig_ref('Header')
    o += part('Шапка', 'Два варианта по референсам из Figma, будем их совмещать. Меню раскрывается при наведении, поиск открывается отдельным окном. '
                       'Логотип — файл клиента. Разделы меню те же, что сейчас: «Информация» и «О компании» собраны в «Компанию»')
    o += ('<div class="lab-v"><div class="wrap"><p class="lab-code">Сейчас</p><div><h3>Исходный блок: шапка</h3>'
          '<p>Как шапка выглядит сейчас. Настроек у шапки нет</p></div></div></div>' + hx_stage(header('', 'lab'), 'hx-src'))
    o += label('H1', 'Три зоны в одну строку',
               'Логотип 64px, меню в капсуле по центру, справа поиск кнопкой, телефон с подписью и заявка. Выпадающее окно всегда одной ширины, '
               'без тени; сервисы — тремя группами с заголовками, у каждого своя иконка (без подложки) и короткое описание. '
               'При переходе к соседнему пункту содержимое сдвигается вбок, страница под меню затемняется и размывается', ref)
    o += hx_stage(hx1())
    o += label('H3', 'Плашка над страницей',
               'Шапка — белая плашка с отступом от краёв, логотип 60px. Меню рядом с логотипом, справа кнопка-поле поиска, телефон и заявка. '
               'Выпадающее окно — вторая плашка той же ширины: слева название раздела (у сервисов — кнопка «Все сервисы»), '
               'справа группы с заголовками и пункты крупнее', ref)
    o += hx_stage(hx3(), 'hx-stage-dark')
    return o + hx_search()
