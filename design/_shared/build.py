# -*- coding: utf-8 -*-
"""Сборка дизайна: для каждой страницы берёт design/<папка>/page.py и пишет design/<папка>/index.html.

Запуск: python design/_shared/build.py
(в Claude Code запускается сам после правки файлов дизайна — хук в .claude/settings.json)
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DESIGN = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import blocks as B  # noqa: E402
from common import C, L, header, footer  # noqa: E402

# (папка, функция в page.py, заголовок вкладки, активный пункт меню, хлебные крошки)
SVC = lambda *more: C(('Наши сервисы', L('services')), ('Сервисы для недвижимости', L('realty')), *more)
PAGES = [
    ('our-services', 'p_services', 'Все сервисы', 'services', lambda: C(('Наши сервисы', None))),
    ('real-estate', 'p_realty', 'Сервисы для недвижимости', 'services', lambda: C(('Наши сервисы', L('services')), ('Сервисы для недвижимости', None))),
    ('home-service', 'p_home', 'Домовой сервис', 'services', lambda: SVC(('Домовой сервис', None))),
    ('checkup', 'p_checkup', 'Чекап недвижимости', 'services', lambda: SVC(('Чекап недвижимости', None))),
    ('acceptance', 'p_acceptance', 'Приёмка от застройщика', 'services', lambda: SVC(('Приёмка от застройщика', None))),
    ('appraisal', 'p_appraisal', 'Оценка недвижимости', 'services', lambda: SVC(('Оценка недвижимости', None))),
    ('library', 'p_blocks', 'Библиотека секций', '', lambda: C(('Библиотека секций', None))),
    ('consent', 'p_consent', 'Согласие на обработку персональных данных', '', lambda: C(('Согласие на обработку персональных данных', None))),
    ('privacy', 'p_privacy', 'Политика обработки персональных данных', '', lambda: C(('Политика обработки персональных данных', None))),
    ('stub', 'p_stub', 'Раздел в разработке', '', lambda: C(('Раздел в разработке', None))),
]

FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">')
HEAD = ('<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
        '<meta name="robots" content="noindex">')


def load(folder):
    spec = importlib.util.spec_from_file_location('page_' + folder.replace('-', '_'), os.path.join(DESIGN, folder, 'page.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build_css():
    """Склеивает части из _shared/styles/ по порядку имён в assets/styles.css (порядок важен для каскада)."""
    src = os.path.join(HERE, 'styles')
    parts = sorted(f for f in os.listdir(src) if f.endswith('.css'))
    css = ''.join(open(os.path.join(src, f), encoding='utf-8').read() for f in parts)
    with open(os.path.join(HERE, 'assets', 'styles.css'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('/* Собрано из _shared/styles/*.css командой build.py — не править этот файл руками. */\n' + css)


def build():
    build_css()
    for folder, fn, title, active, crumbs in PAGES:
        content = getattr(load(folder), fn)()
        page = B.no_dot('<div class="page" data-page="%s">%s%s<main>%s</main>%s</div>'
                        % (folder, header(active), crumbs(), content, footer()))
        html = ('<!doctype html><html lang="ru"><head>%s<title>%s — МСГ</title>%s'
                '<link rel="stylesheet" href="../_shared/assets/styles.css"></head>'
                '<body>%s%s<script charset="utf-8" src="../_shared/assets/app.js"></script></body></html>\n'
                % (HEAD, title, FONT, page, B.no_dot(B.modal_html())))
        with open(os.path.join(DESIGN, folder, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(html)
    with open(os.path.join(DESIGN, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
                '<meta http-equiv="refresh" content="0; url=our-services/index.html"><title>МСГ — дизайн</title></head>'
                '<body><a href="our-services/index.html">Открыть дизайн</a></body></html>\n')
    print('ok:', ', '.join(p[0] for p in PAGES))


if __name__ == '__main__':
    build()
