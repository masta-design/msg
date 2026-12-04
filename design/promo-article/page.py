# -*- coding: utf-8 -*-
"""Шаблон одной акции (демо-контент), по образцу шаблона новости: пока эту страницу открывают все карточки акций."""
from common import *  # noqa: F401,F403 — общие секции, шапка, данные
from demo import OFFERS_CLIENTS


def p_offer():
    o = OFFERS_CLIENTS[0]
    h = hero('C', o['title'], lead=o['until'], under='Шаблон акции, демо: пока эту страницу открывают все карточки акций.')
    notes = '<h2>Условия</h2><p>%s</p>' % o['conditions']
    body = rich_text('%s<p>%s Эксперт проверит электрику, сантехнику, окна и двери, найдёт скрытые дефекты и составит отчёт со стоимостью их устранения.</p>'
                     '%s<h2>Как воспользоваться акцией</h2><p>Оставьте заявку на этой странице или позвоните по номеру <a href="tel:%s">%s</a> и назовите акцию.'
                     ' Скидка учтётся при оплате.</p>%s<p class="caption">%s</p>'
                     % (ph(o['img'].replace('3:2', '16:9'), '16x9'), o['text'], notes, PHONE_TEL, PHONE, B.img_card(CARDS[o['service']], horizontal=True), B.PRICE_NOTE))
    other = img_cards(OFFERS_CLIENTS[1:4], alt=True, h=head('Другие акции', right='<a class="link-more" href="%s">Все акции <i class="bi bi-chevron-right" aria-hidden="true"></i></a>' % L('promo')))
    form = lead_form('Оформить сервис по акции', 'Оставьте телефон, и мы расскажем условия и оформим сертификат.', alt=False,
                     extra=B.field('Акция', 'promo', kind=[x['title'] for x in OFFERS_CLIENTS], hint='Выберите акцию'))
    return h + body + other + form
