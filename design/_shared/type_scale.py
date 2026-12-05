# -*- coding: utf-8 -*-
"""Шкала заголовков: размеры h1–h4 считаются из базового размера и коэффициента шкалы.

На узком экране (MIN_W) и на широком (MAX_W) шкала своя: база и коэффициент; между ними размер каждого уровня
меняется плавно (clamp с vw), шире MAX_W — не растёт. Уровень заголовка — ступень шкалы: размер = база × коэффициент^ступень.
h1 — ступень 4, а не 3: главный заголовок заметно крупнее остальных.

Чтобы поменять все заголовки сразу, правьте числа ниже; сборка (build.py) пишет готовые токены в styles/00-type-scale.css.
CSS сам не умеет возводить в степень коэффициент, который меняется с шириной экрана, поэтому значения считаются здесь.
"""
import os

MIN_W, MAX_W = 360, 1680          # ширины экрана, px
BASE = (18, 20)                    # база (размер h4), px: на MIN_W и на MAX_W
RATIO = (1.155, 1.32)              # коэффициент шкалы: на MIN_W и на MAX_W
STEPS = {'h4': 0, 'h3': 1, 'h2': 2, 'h1': 4}


def rem(px):
    return ('%.4f' % (px / 16)).rstrip('0').rstrip('.') + 'rem'


def token(step):
    lo = BASE[0] * RATIO[0] ** step
    hi = BASE[1] * RATIO[1] ** step
    slope = (hi - lo) / (MAX_W - MIN_W)            # px размера на px ширины экрана
    vw = slope * 100
    icpt = lo - slope * MIN_W
    return lo, hi, 'clamp(%s,%.4fvw + %s,%s)' % (rem(lo), vw, rem(icpt), rem(hi))


def write(styles_dir):
    lines = ['/* Создано сборкой из _shared/type_scale.py — не править руками: числа шкалы меняются там.',
             '   Шкала заголовков: база %g→%gpx, коэффициент %g→%g (экран %d→%dpx), уровень = база × коэффициент^ступень. */'
             % (BASE[0], BASE[1], RATIO[0], RATIO[1], MIN_W, MAX_W), ':root{']
    for name in ('h1', 'h2', 'h3', 'h4'):
        lo, hi, v = token(STEPS[name])
        lines.append('  --%s-fluid:%s; /* %.0f → %.0fpx */' % (name, v, lo, hi))
    lines.append('}')
    css = '\n'.join(lines) + '\n'
    path = os.path.join(styles_dir, '00-type-scale.css')
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != css:
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(css)
