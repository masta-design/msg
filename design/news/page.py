# -*- coding: utf-8 -*-
"""Страница «Новости» (демо-контент: материалов от клиента нет)."""
from common import *  # noqa: F401,F403 — общие секции, шапка, данные
from demo import NEWS


def p_news():
    h = hero('C', 'Новости', lead='Новости компании и сервисов, советы о доме, автомобиле и финансах.')
    return (h + img_cards(NEWS, demo=True) + cta('Нужна помощь по сертификату?', 'Колл-центр работает круглосуточно.', btn('Оставить заявку', '#', 'primary', M('cert')), icon=I('chat-dots'), alt=True))
