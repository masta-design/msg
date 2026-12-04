# -*- coding: utf-8 -*-
"""Окно «Настройки» для демо секций: библиотека (library) и исходные блоки на демо-странице вариантов (lab).
Здесь же общие тексты-заглушки и демо секций, которые показываются на обеих страницах."""
import itertools
import json
import re

from blocks import ann, btn, accordion, img_cards, head

F = 'Заголовок секции до двух строк'
FL = 'Короткое пояснение к секции: одно-два предложения о том, что здесь находится и зачем пользователю это знать.'
FT = 'Короткое описание элемента в одну-две строки.'


# ---------- Настройки секций ----------
# У каждой секции одно демо и окно «Настройки» рядом с ярлыком. Сборка заранее собирает секцию во всех сочетаниях настроек,
# на странице видно одно сочетание, остальные скрыты (атрибут data-cfg); переключает их app.js. Фон «Белый / Серый» — в том же окне.

def opt(label, key, options, when=None, default=None):
    """Настройка: options = [(значение, подпись), ...]; when = (ключ, [значения]) — показывать, только когда другая настройка такая;
    default — значение по умолчанию (иначе первое)."""
    return dict(label=label, key=key, options=[list(o) for o in options], when=list(when) if when else None,
                default=default or options[0][0])


def N(a, b):
    """Числовая настройка: варианты от a до b."""
    return [(str(i), str(i)) for i in range(a, b + 1)]


def _uniq(html, n):
    """id в скрытых сочетаниях делаем уникальными, иначе окошки и подписи полей ссылаются на первое."""
    for i in set(re.findall(r'\bid="([^"]+)"', html)):
        html = re.sub(r'(?<=["#])%s(?=")' % re.escape(i), '%s-v%d' % (i, n), html)
    return html


def CFG(settings, render):
    """Все сочетания настроек; первое (по умолчанию) видно, остальные скрыты.
    Настройка, скрытая условием when, в сочетании всегда со значением по умолчанию."""
    keys = [s['key'] for s in settings]
    by = {s['key']: s for s in settings}

    def on(s, st):  # условие проверяется по цепочке: настройка, от которой зависит эта, тоже должна быть видна
        return not s['when'] or (on(by[s['when'][0]], st) and st[s['when'][0]] in s['when'][1])
    combos = [dict(zip(keys, c)) for c in itertools.product(*[[o[0] for o in s['options']] for s in settings])]
    combos = [st for st in combos if all(on(s, st) or st[s['key']] == s['default'] for s in settings)]
    combos.sort(key=lambda st: any(st[s['key']] != s['default'] for s in settings))  # сочетание по умолчанию — первым
    out = []
    for st in combos:
        html = render(**st)
        if out:
            html = _uniq(html, len(out))
        attr = ' data-cfg="%s"%s' % ('|'.join('%s=%s' % (k, st[k]) for k in keys), ' hidden' if out else '')
        out.append(re.sub(r'^\s*<\w+', lambda m: m.group(0) + attr, html, count=1))
    return ''.join(out)


def cfg_block(anchor, title, settings, render, bg=True):
    """Пометка с окном «Настройки» и секция во всех сочетаниях настроек (см. CFG)."""
    settings = list(settings)
    cfg = json.dumps(dict(settings=settings, bg=bg), ensure_ascii=False)
    return ann('', title, anchor, cfg) + CFG(settings, render)


# ---------- Демо секций, общие для библиотеки и демо-страницы вариантов ----------
def accordion_demo():
    """«Аккордеон»: (настройки, render)."""
    body = '<p>%s %s</p><h5>Входит</h5><ul><li>Пункт</li><li>Пункт</li></ul><h5>Не входит</h5><ul><li>Пункт</li></ul>' % (FL, FT)
    det = ['Группа', ('Заголовок пункта', 'Подзаголовок пункта', body), ('Заголовок пункта', 'Подзаголовок пункта', body), ('Заголовок пункта без подзаголовка', FL),
           'Группа', ('Заголовок пункта', 'Подзаголовок пункта', body), ('Заголовок пункта', FL)]
    det = [d if isinstance(d, str) or len(d) == 2 else (None,) + d for d in det]
    # кнопка, ссылка и подзаголовок — контент: заполняются или нет на усмотрение редактора, отдельной настройки нет
    return ([], lambda: accordion(det, F, FL, link='<a class="link-more" href="#">Ссылка на раздел <i class="bi bi-chevron-right" aria-hidden="true"></i></a>',
                                  ask=btn('Действие'), note='Сноска к списку.'))


def img_cards_demo():
    """«Карточки с фото»: (настройки, render). В ряду до трёх карточек; одна или две делят ширину пополам. Карточка всегда вертикальная."""
    cards6 = [dict(img='фото сервиса, 3:2', title='Заголовок карточки', desc=FT, price='от 0 000 ₽ <small>/ на 1 год</small>', href='#'),
              dict(img='изображение направления, 3:2', title='Заголовок карточки', text=FT, href='#', links=[('Ссылка', '#', '0 000 ₽')] * 3),
              dict(img='изображение акции, 3:2', until='До 00 месяца', title='Заголовок акции', text=FT, href='#'),
              dict(img='изображение новости, 3:2', date='00.00.0000', title='Заголовок новости до двух строк', text=FT, href='#'),
              dict(img='фото находки, 3:2', title='Заголовок кейса', notes=[('Заголовок пункта', FL), ('Заголовок пункта', FT)], cost='0 000 ₽')]
    settings = [opt('Вид', 'view', [('grid', 'сетка'), ('slider', 'слайдер')])]
    return settings, lambda view: img_cards(cards6, variant=view, note='Сноска под карточками.',
                                                  h=head(F, FL, right='<a class="link-more" href="#">Ссылка справа <i class="bi bi-chevron-right" aria-hidden="true"></i></a>'))
