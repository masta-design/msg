# -*- coding: utf-8 -*-
"""Страница «Новости» (демо-контент: материалов от клиента нет)."""
from blocks import hero, img_cards
from demo import NEWS


def p_news():
    h = hero('C', 'Новости', lead='Новости компании и сервисов, советы о доме, автомобиле и финансах.')
    # пагинация — демо: 12 страниц, карточки при переходе не меняются
    return h + img_cards(NEWS, demo=True, pages=(1, 12))
