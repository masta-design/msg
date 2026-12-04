# -*- coding: utf-8 -*-
"""Страница ошибки 404 «Такой страницы нет»."""
from common import *  # noqa: F401,F403 — общие секции, шапка, данные


def p_stub():
    return ('<section class="wrap stub"><span class="ico"><i class="ms" data-i="search" aria-hidden="true"></i></span><h1>Такой страницы нет</h1>'
            '<p class="lead">Возможно, она переехала или в адресе ошибка. Найдите сервис через поиск или позвоните.</p>%s'
            '<div class="phone-box"><a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span></div>%s</section>'
            % (search_box(), PHONE_TEL, PHONE, btn('Все сервисы', L('services'), 'primary')))
