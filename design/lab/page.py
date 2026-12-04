# -*- coding: utf-8 -*-
"""Демо-страница вариантов (временная). Здесь показываем варианты секций до выбора пользователя.
Удалять только после того, как закончим подбор вариантов для всех секций, или по просьбе пользователя.
Сейчас вариантов нет: карточки с фото I2, шаги S3, аккордеон А1-А и документы D1 перенесены на страницы 2026-12-04.
Вспомогательное для следующих вариантов: variant() — вкладки с данными страниц, page_data() — данные из page.py страницы,
cfg_block() — исходный блок с окном «Настройки»."""
import importlib.util
import os

from common import *  # noqa: F401,F403 — общие секции, шапка, данные
from lib_settings import cfg_block, accordion_demo, img_cards_demo

MOB = 'https://mobbin.com/sites/sections/'
DESIGN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ================================================================ Служебная разметка вариантов
def label(code, title, idea, refs):
    r = ', '.join('<a href="%s%s" target="_blank" rel="noopener">%s</a>' % (MOB, i, n) for n, i in refs)
    return ('<div class="lab-v"><div class="wrap"><p class="lab-code">%s</p><div><h3>%s</h3><p>%s</p><p class="lab-refs">Примеры в Mobbin: %s</p></div></div></div>'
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


def page_data(folder, name):
    """Данные с настоящей страницы (переменная модуля её page.py), без копирования."""
    spec = importlib.util.spec_from_file_location('lab_src_' + folder.replace('-', '_'), os.path.join(DESIGN, folder, 'page.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, name)


# ================================================================ Страница
def p_lab():
    return ('<section class="sec lab-intro"><div class="wrap"><h1>Демо-страница вариантов</h1>'
            '<p class="lead">Временная страница: варианты секций до выбора. Сейчас вариантов нет: документы (вариант D1) перенесены в библиотеку и на страницы</p></div></section>')
