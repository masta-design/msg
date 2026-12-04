# -*- coding: utf-8 -*-
"""Демо-страница вариантов (временная). Здесь показываем варианты секций до выбора пользователя.
Удалять только после того, как закончим подбор вариантов для всех секций, или по просьбе пользователя.
Сейчас вариантов нет: крошки на фото hero D выбраны и перенесены на страницы 2026-12-04."""
from common import *  # noqa: F401,F403 — общие секции, шапка, данные

MOB = 'https://mobbin.com/sites/sections/'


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
    return ('<div class="lab-var" data-tabs>%s<div class="lab-sets"><div class="wrap"><span>Данные страницы:</span>'
            '<div class="tab-chips" role="tablist">%s</div></div></div>%s</div>' % (label(code, title, idea, refs), chips, panels))


def part(title, text):
    return '<div class="lab-part"><div class="wrap"><h2>%s</h2><p class="lead">%s</p></div></div>' % (title, text)


# ================================================================ Страница
def p_lab():
    return ('<section class="sec lab-intro"><div class="wrap"><h1>Демо-страница вариантов</h1>'
            '<p class="lead">Временная страница: варианты секций до выбора. Сейчас вариантов нет, '
            'хлебные крошки на фото выбраны и перенесены на страницы</p></div></section>')
