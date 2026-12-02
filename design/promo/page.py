# -*- coding: utf-8 -*-
"""Страница «Акции» (демо-контент: действующих акций от клиента нет)."""
from common import *  # noqa: F401,F403 — общие секции, шапка, данные
from demo import OFFERS_CLIENTS, OFFERS_PARTNERS, OFFERS_NOTE


def p_promo():
    h = hero('C', 'Акции', lead='Выгодные предложения для клиентов и программы для партнёров.')
    sn = subnav([('clients', 'Для клиентов'), ('partners', 'Для партнёров')])
    return (h + sn + offer_cards(OFFERS_CLIENTS[:3], id='clients', h=head('Для клиентов', right='<a class="link-more" href="%s">Все акции для клиентов →</a>' % L('promo-clients')))
            + offer_cards(OFFERS_PARTNERS[:3], id='partners', alt=True, h=head('Для партнёров', right='<a class="link-more" href="%s">Все акции для партнёров →</a>' % L('promo-partners')), note=OFFERS_NOTE)
            + lead_form('Не нашли подходящую акцию?', 'Оставьте контакты — подскажем выгодный вариант.', alt=False))
