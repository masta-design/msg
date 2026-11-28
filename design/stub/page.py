# -*- coding: utf-8 -*-
"""Заглушка «Раздел в разработке» для незаполненных разделов."""
from common import *  # noqa: F401,F403 — общие секции, шапка, данные


def p_stub():
    return ('<section class="wrap stub"><span class="ico">🚧</span><h1>Раздел в разработке</h1>'
            '<p class="lead">Эта страница не входит в первый этап прототипа.</p>%s</section>' % btn('Вернуться ко всем сервисам', L('services'), 'primary'))
