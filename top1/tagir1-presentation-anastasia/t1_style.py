# -*- coding: utf-8 -*-
"""t1_style — палитра, шрифты, метрики и примитивы макета презентации «Тагир 1» для Анастасии.

Координаты всех примитивов — в пикселях холста 1920x1080 (16:9).
1 pt = 2 px. В PPTX пересчёт: EMU = px * 6350.
Стиль: тёплый, яркий, иллюстративный (см. TZ docs/23, §7).
"""
import os
from PIL import ImageFont

W, H = 1920, 1080
EMU_PER_PX = 6350          # 1920 * 6350 = 12192000 EMU = 13.333 in (стандарт 16:9)
PT_PER_PX = 0.5            # 144 dpi: 1 pt = 1/72 in = 2 px

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS_DIR = os.path.join(HERE, 'fonts')

# ---------------------------------------------------------------- палитра
BG      = '#FAF6EF'   # молочная основа (поле карты)
INK     = '#2B2A26'   # графит: текст и «точки человеческого решения»
INK2    = '#5F5B52'   # вторичный текст
MILK    = '#FFFDF8'   # светлые карточки на молоке
LINE    = '#D9D2C3'   # волосяные линии на молоке
LINE_D  = '#4A473F'   # волосяные линии на графите

# смысловые цвета процессов (постоянное назначение на всех слайдах)
TERRA   = '#E2725B'   # ученический процесс (длинный цикл, задача ученика)
TERRA_T = '#F8E4DD'   # заливка-тинт ученика
TEAL    = '#1F6F6B'   # развитие методологии
TEAL_T  = '#DDEBE9'
YELLOW  = '#F2B441'   # педагогическая деятельность (тёмный текст на заливке)
YELLOW_T= '#FBEFD3'
BLUE    = '#274C9B'   # организация и инфраструктура
BLUE_T  = '#E2E8F5'
VIOLET  = '#6A4FA3'   # информационные потоки
VIOLET_T= '#ECE5F6'

WEIGHTS = {  # ключ начертания -> файл / имя в PPTX
    'r':  ('Montserrat-Regular.ttf',    'Montserrat',            False),
    'm':  ('Montserrat-Medium.ttf',     'Montserrat Medium',     False),
    'sb': ('Montserrat-SemiBold.ttf',   'Montserrat SemiBold',   False),
    'b':  ('Montserrat-Bold.ttf',       'Montserrat',            True),
    'xb': ('Montserrat-ExtraBold.ttf',  'Montserrat ExtraBold',  False),
    'k':  ('Montserrat-Black.ttf',      'Montserrat Black',      False),
}

_font_cache = {}


def font(weight='r', size_px=40):
    key = (weight, size_px)
    if key not in _font_cache:
        path = os.path.join(FONTS_DIR, WEIGHTS[weight][0])
        _font_cache[key] = ImageFont.truetype(path, size_px)
    return _font_cache[key]


def pptx_font_name(weight='r'):
    return WEIGHTS[weight][1]


def pptx_font_bold(weight='r'):
    return WEIGHTS[weight][2]


# ---------------------------------------------------------------- текст
def wrap(text, weight, size_px, max_w, spc_px=0.0):
    """Жадный перенос по словам. spc_px — трекинг (доп. пиксель на символ)."""
    out = []
    for para in str(text).split('\n'):
        if not para:
            out.append('')
            continue
        f = font(weight, size_px)
        words, line = para.split(' '), ''
        for w_ in words:
            trial = w_ if not line else line + ' ' + w_
            wpx = f.getlength(trial) + spc_px * max(len(trial) - 1, 0)
            if wpx <= max_w or not line:
                line = trial
            else:
                out.append(line)
                line = w_
        out.append(line)
    return out


def text_block_h(lines, size_px, ls=1.16):
    """Высота блока в px: интервалы между строками + высота первой строки (по метрике)."""
    if not lines:
        return 0
    f = font('r', size_px)
    bbox = f.getbbox('Яг')          # (x0,y0,x1,y1) относительно baseline-бокса
    asc, desc = -bbox[1], bbox[3]
    return (len(lines) - 1) * size_px * ls + asc + desc


# ---------------------------------------------------------------- геометрия
def arc_points(cx, cy, rx, ry, a0, a1, steps=64):
    """Полилиния дуги. Углы в градусах,0 — восток, против часовой (математическая конвенция)."""
    import math
    pts = []
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        pts.append((cx + rx * math.cos(a), cy - ry * math.sin(a)))
    return pts


def polyline_arrow(pts, size=26):
    """Треугольная стрелка на конце ломаной (возвращает кортеж из3 точек)."""
    import math
    (x1, y1), (x0, y0) = pts[-1], pts[-2]
    ang = math.atan2(y1 - y0, x1 - x0)
    a1 = ang + math.radians(155)
    a2 = ang - math.radians(155)
    return [(x1, y1),
            (x1 + size * math.cos(a1), y1 + size * math.sin(a1)),
            (x1 + size * math.cos(a2), y1 + size * math.sin(a2))]


def dash_split(pts, on=22.0, off=16.0):
    """Разбивает ломаную на пунктирные сегменты (список ломаных)."""
    import math
    segs, cur, acc, mode = [], [pts[0]], 0.0, True
    for i in range(1, len(pts)):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i]
        d = math.hypot(x1 - x0, y1 - y0)
        if d == 0:
            continue
        t = 0.0
        while t < d:
            step = min((on if mode else off) - acc, d - t)
            t2 = t + step
            px, py = x0 + (x1 - x0) * (t2 / d), y0 + (y1 - y0) * (t2 / d)
            if mode:
                cur.append((px, py))
            acc += step
            t = t2
            if acc >= (on if mode else off):
                if mode:
                    if len(cur) > 1:
                        segs.append(cur)
                    cur = [(px, py)]
                else:
                    cur = [(px, py)]
                mode = not mode
                acc = 0.0
    if mode and len(cur) > 1:
        segs.append(cur)
    return segs


# ---------------------------------------------------------------- примитивы
def rect(x, y, w, h, fill=None, line=None, lw=2, radius=0):
    return dict(k='rect', x=x, y=y, w=w, h=h, fill=fill, line=line, lw=lw, r=radius)

def ellipse(x, y, w, h, fill=None, line=None, lw=2):
    return dict(k='ellipse', x=x, y=y, w=w, h=h, fill=fill, line=line, lw=lw)

def poly(points, fill=None, line=None, lw=2, close=True):
    return dict(k='poly', pts=points, fill=fill, line=line, lw=lw, close=close)

def line(pts, color=INK, lw=3, arrow=False, dash=False):
    return dict(k='line', pts=pts, color=color, lw=lw, arrow=arrow, dash=dash)

def tx(x, y, w, h, text, size=24, weight='r', color=INK, align='l', va='t',
       ls=1.16, spc=0.0, wrap_on=True):
    """size — в pt. spc — трекинг в pt. align: l/c/r; va: t/m/b."""
    return dict(k='text', x=x, y=y, w=w, h=h, text=str(text), size=size, weight=weight,
                color=color, align=align, va=va, ls=ls, spc=spc, wrap=wrap_on)

def btn(x, y, w, h, label, target, size=20, fill=None, color=INK, line_c=INK,
        weight='sb', radius=23, arrow='→', invisible=False):
    return dict(k='btn', x=x, y=y, w=w, h=h, label=label, target=target, size=size,
                fill=fill, color=color, line=line_c, weight=weight, r=radius, arrow=arrow,
                invisible=invisible)

def eyebrow(x, y, text, color=INK2, size=16, w=900):
    """Короткий трекинговый надзаголовок."""
    return tx(x, y, w, size * 2.6, text, size=size, weight='sb', color=color, spc=2.2, wrap_on=False)


def img(path, x, y, w, h, radius=0):
    """Изображение-иллюстрация: cover-crop под бокс (w x h), скругление radius px."""
    return dict(k='img', path=path, x=x, y=y, w=w, h=h, r=radius)
