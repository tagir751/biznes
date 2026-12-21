# -*- coding: utf-8 -*-
"""Слайды1–17: обложка, карта, разделитель A, основной маршрут A1–A10."""
from ad1_style import (W, H, BG, INK, INK2, MILK, LINE, TERRA, TERRA_T, TEAL, TEAL_T,
                       YELLOW, YELLOW_T, BLUE, BLUE_T, VIOLET, VIOLET_T,
                       rect, ellipse, poly, line, tx, btn, eyebrow, arc_points,
                       polyline_arrow, font)


def head(t, y=150, size=40, color=INK, x=72, w=1776, align='l', weight='xb', h=70, ls=1.12):
    return tx(x, y, w, h, t, size=size, weight=weight, color=color, align=align, va='t', ls=ls)


def sub(t, y=222, size=21, color=INK2, x=72, w=1776, align='l', h=56):
    return tx(x, y, w, h, t, size=size, weight='m', color=color, align=align, va='t', ls=1.2)


def foot(t, color=INK2, y=946):
    return tx(72, y, 1776, 40, t, size=15, weight='m', color=color, va='t')


def eb(t, color=INK2, y=124, x=72, w=1776, align='l'):
    return tx(x, y, w, 34, t, size=16, weight='sb', color=color, spc=2.2, align=align, wrap_on=False)


def chip(x, y, label, fill=None, lc=INK, tc=INK, size=20, pad=30, h=56, weight='sb'):
    w = int(font(weight, size * 2).getlength(label) + pad * 2)
    out = [rect(x, y, w, h, fill=fill, line=lc, lw=2, radius=h // 2),
           tx(x, y, w, h, label, size=size, weight=weight, color=tc, align='c', va='m', wrap_on=False)]
    return out, w


def rule_block(x, y, w, h, rule_color, title, text, tsize=24, bsize=21,
               tcolor=INK, bcolor=INK2, rule_w=7):
    return [rect(x, y, rule_w, h, fill=rule_color, radius=3),
            tx(x + 34, y, w - 34, 52, title, size=tsize, weight='sb', color=tcolor, va='t', wrap_on=False),
            tx(x + 34, y + 60, w - 34, h - 60, text, size=bsize, weight='m', color=bcolor, va='t', ls=1.24)]


# ====================================================================== S1
def s01_cover():
    body = [
        eb('АВТОРСКАЯ КОНЦЕПЦИЯ · ПРЕДЛОЖЕНИЕ СОБСТВЕННИКУ · ДЕКАБРЬ 2026'),
        tx(72, 190, 1150, 340, 'Целостная\nобразовательная\nметодология', size=42, weight='k',
           color=INK, ls=1.18),
        tx(72, 560, 1060, 170,
           'Предложение собственнику образовательной компании: разработка методологии '
           '+ её практическая реализация + ИИ-инфраструктура.',
           size=24, weight='m', color=INK, ls=1.32),
    ]
    # риппл: система шире (три концентрические дуги)
    cx, cy = 1620, 540
    for r, c in ((150, TEAL), (260, '#7FAFAC'), (370, '#B8D2D0')):
        body.append(line(arc_points(cx, cy, r, r, 55, 305, steps=70), c, 9))
    body.append(ellipse(cx - 16, cy - 16, 32, 32, fill=TEAL))
    body.append(tx(1310, 752, 600, 96, 'методология задаёт средства развития',
                   size=17, weight='sb', color=TEAL, align='c', va='m'))
    # три ключа
    keys = [(TERRA, 'практика'), (TEAL, 'методология'), (BLUE, 'ИИ-инфраструктура')]
    kx = 72
    for c, lab in keys:
        body.append(rect(kx, 780, 22, 22, fill=c, radius=5))
        body.append(tx(kx + 34, 774, 430, 34, lab, size=18, weight='sb', color=INK, wrap_on=False))
        kx += int(font('sb', 36).getlength(lab)) + 90
    body += [
        btn(72, 850, 380, 58, 'Карта презентации', 'toc', size=21, fill=INK, color=MILK,
            line_c=INK, weight='sb'),
        foot('Авторская концепция Тагира · аналитическая редакция агента · '
             'не согласованная концепция Академии'),
    ]
    return dict(key='cover', module='cover', topic='TOP-1 · АЛЬТЕРНАТИВНЫЙ ВАРИАНТ ДИЗАЙНА',
                bg=BG, body=body, chrome=True, comp='cover-type', active=None,
                notes='Открытие. «Это альтернативный вариант презентации по целостной '
                      'образовательной методологии. Центр разговора — предложение собственнику: '
                      'разработка методологии, её практическая реализация и создание '
                      'ИИ-инфраструктуры как одно компактное направление работы. Дальше — карта '
                      'разговора: основной маршрут, раскрывающие блоки и приложение. Вы можете '
                      'переходить между разделами свободно: навигация внизу каждого слайда.»')


# ====================================================================== S2
def s02_toc():
    topics_a = ['Предложение собственнику', 'Образовательный результат', 'Методология и ученик',
                'Сквозной пример', 'Коллективное и индивидуальное', 'Педагог',
                'Методология и организации', 'Информационная среда',
                'ИИ и инфраструктура', 'Завершение']
    topics_b = ['Саморазвитие методологии', 'R&D', 'Масштабирование',
                'Педагоги: кадровый риск', 'Границы доказательности']
    topics_p = ['Карта ролей', 'Информационная среда и Elif',
                'Функциональное разделение', 'Исследовательский резерв',
                'Словарь и условные примеры']
    body = [eb('НАВИГАЦИЯ · КЛИК ПО БЛОКУ — ПЕРЕХОД В РАЗДЕЛ'),
            head('Карта презентации', y=160)]

    def region(x, w, fill, lc, letter, lcolor, title, items, target):
        out = [rect(x, 260, w, 640, fill=fill, radius=28),
               tx(x + 44, 300, 160, 90, letter, size=42, weight='k', color=lcolor, wrap_on=False),
               tx(x + 44, 400, w - 88, 56, title, size=20, weight='sb', color=INK, wrap_on=False),
               line([(x + 44, 472), (x + w - 44, 472)], lc, 3)]
        y = 500
        for it in items:
            out.append(rect(x + 46, y + 12, 12, 12, fill=lc, radius=3))
            out.append(tx(x + 76, y, w - 120, 44, it, size=20, weight='m', color=INK, va='t'))
            y += 40
        out.append(btn(x, 260, w, 640, '', target, invisible=True))
        return out

    body += region(72, 560, TEAL_T, TEAL, 'A', TEAL, 'Основной маршрут', topics_a, 'divA')
    body += region(664, 560, BLUE_T, BLUE, 'B', BLUE, 'Раскрывающие блоки', topics_b, 'divB')
    body += region(1256, 592, VIOLET_T, VIOLET, 'П', VIOLET, 'Приложение', topics_p, 'divP')
    body.append(foot('Основной маршрут — связанная линия. Раскрывающие блоки — по реакции. '
                     'Приложение — по запросу.'))
    return dict(key='toc', module='toc', topic='Карта презентации', bg=BG, body=body,
                chrome=True, comp='toc-map', active='toc',
                notes='«Вот структура разговора. Слева — основной маршрут: от предложения '
                      'собственнику к архитектуре системы. В центре — раскрывающие блоки, их я '
                      'показываю, если будут вопросы. Справа — приложение: роли, информационная '
                      'среда, границы компактной модели, исследовательский резерв и словарь. '
                      'Клик по блоку ведёт в раздел; нижняя панель всегда возвращает на карту.»')


# ====================================================================== S3
def s03_divA():
    items = ['Предложение собственнику', 'Образовательный результат', 'Методология и ученик',
             'Сквозной пример', 'Коллективное и индивидуальное', 'Педагог',
             'Методология и организации', 'Информационная среда',
             'ИИ и инфраструктура', 'Завершение']
    body = [rect(72, 140, 640, 760, fill=TEAL, radius=32),
            tx(140, 220, 500, 140, 'A', size=72, weight='k', color=BG, wrap_on=False),
            tx(140, 400, 500, 220, 'Основной\nмаршрут', size=42, weight='xb', color=BG, ls=1.2),
            tx(140, 740, 500, 110, 'Связная линия\nразговора', size=22, weight='m',
               color='#CFE3E1', ls=1.3),
            tx(800, 160, 1048, 200, 'От предложения — к архитектуре системы',
               size=42, weight='xb', color=MILK, ls=1.2),
            tx(800, 250, 1048, 70, 'Десять тем основного маршрута. Каждый слайд несёт одну '
               'главную мысль и схему.', size=22, weight='m', color='#C9C2B4', ls=1.3)]
    y = 360
    for i, it in enumerate(items):
        col = i // 5
        row = i % 5
        x = 800 + col * 540
        yy = 360 + row * 90
        body.append(rect(x, yy + 14, 26, 26, fill=TEAL, radius=6))
        body.append(tx(x - 7, yy + 14, 40, 26, str(i + 1), size=15, weight='xb', color=BG,
                       align='c', va='m', wrap_on=False))
        body.append(tx(x + 46, yy, 470, 70, it, size=21, weight='sb', color=MILK, va='m', ls=1.15))
    body.append(btn(800, 830, 480, 60, 'Начать маршрут', 'a1', size=21, fill=MILK,
                    color=INK, line_c=MILK))
    return dict(key='divA', module='A', topic='Модуль A · основной маршрут', bg=INK, body=body,
                chrome=True, comp='divider', active='divA',
                notes='«Первый раздел — основной маршрут. Мы начнём с предложения собственнику: '
                      'три взаимосвязанные выгоды. Потом — как устроена система: результат, '
                      'два цикла ученика, коллективная работа, педагог, асимметрия методологии '
                      'и организаций, информационная среда и ИИ. Завершим обратной связью.»')


# ====================================================================== S4 A1
def s04_a1_offer():
    bands = [
        ('1', 'Стратегическая',
         'Новое направление развития: система, которая адаптируется к изменениям'),
        ('2', 'Организационно-экономическая',
         'Методологическая функция без предварительного создания большого отдела'),
        ('3', 'Операционная',
         'Реальные процессы через ИИ от потребности: коммуникация, отчётность, база'),
    ]
    body = [eb('A1 · ГЛАВНЫЙ СМЫСЛ'),
            head('Три взаимосвязанные выгоды — одно предложение', y=158)]
    ys = [258, 468, 678]
    for (num, title, text), y in zip(bands, ys):
        body.append(rect(72, y, 1230, 190, fill=MILK, line=LINE, lw=2, radius=20))
        body.append(ellipse(112, y + 45, 100, 100, fill=INK))
        body.append(tx(112, y + 45, 100, 100, num, size=34, weight='k', color=MILK,
                       align='c', va='m', wrap_on=False))
        body.append(tx(252, y + 34, 1020, 52, title, size=27, weight='sb', color=INK, wrap_on=False))
        body.append(tx(252, y + 92, 1020, 90, text, size=20, weight='m', color=INK2, ls=1.24))
    # связка
    body.append(rect(1370, 258, 478, 576, fill=INK, radius=24))
    body.append(tx(1414, 306, 390, 40, 'СВЯЗКА', size=16, weight='sb',
                   color='#A8A296', spc=2.2, wrap_on=False))
    body.append(tx(1414, 358, 390, 410,
                   'Три работы — одно направление:\n\n'
                   'методология\nпрактическая проверка\nИИ-инфраструктура',
                   size=20, weight='sb', color=MILK, ls=1.34))
    body.append(tx(1414, 778, 430, 56, 'R&D — один из вариантов',
                   size=16, weight='m', color='#C9C2B4', wrap_on=False))
    for y in ys:
        body.append(line([(1314, y + 88), (1362, 546)], INK, 3, arrow=True))
    body.append(foot('Экономический эффект — ожидаемая возможность для оценки на практике, '
                     'а не измеренная экономия.'))
    return dict(key='a1', module='A', topic='A1 · Предложение собственнику', bg=BG, body=body,
                chrome=True, comp='bands', active='divA',
                notes='«Центр презентации — не отдельный R&D, а комплексное предложение. Первая '
                      'выгода стратегическая: новое направление развития, система, которая '
                      'адаптируется. Вторая — организационно-экономическая: методологическая '
                      'функция без предварительного создания большого отдела; компактная '
                      'стартовая модель. Третья — операционная: реальные процессы организации '
                      'через ИИ, от конкретной потребности. Их связка: один разработчик ведёт '
                      'разработку методологии, её практическую проверку и ИИ-инфраструктуру. '
                      'R&D — лишь один из возможных результатов, а не всё предложение. '
                      'Экономический эффект пока не измерен — это гипотеза для оценки.»')


# ====================================================================== S5 A1b
def s05_a1b_scope():
    rows = [
        (TEAL, None, 'Автор',
         'Методологическая разработка, практическая проверка, архитектура и развитие '
         'ИИ-инфраструктуры.'),
        (BLUE, BLUE_T, 'ИИ и автоматизация',
         'Рутинные операции: коммуникация, отчётность, документооборот, часть аналитики.'),
        (YELLOW, YELLOW_T, 'Педагоги и руководители',
         'Образовательные решения, управление, люди и ресурсы — полномочия сохраняются.'),
        (INK, MILK, 'Профильные специалисты',
         'Отдельная экспертиза — там, где она действительно нужна.'),
    ]
    body = [eb('A1 · ГРАНИЦЫ КОМПАКТНОЙ МОДЕЛИ'),
            head('Компактная функция — не замена всем специалистам', y=150),
            sub('Сначала единая функция → при необходимости распределение задач и передача '
                'накопленной компетенции.', y=216)]
    offs = [0, 56, 112, 168]
    ys = [300, 448, 596, 744]
    for (edge, fill, label, text), ox, y in zip(rows, offs, ys):
        x = 72 + ox
        w = 1776 - ox
        body.append(rect(x, y, w, 128, fill=fill if fill != MILK else MILK,
                         line=None if fill == MILK else None, lw=0, radius=18))
        if fill == MILK:
            body[-1] = rect(x, y, w, 128, fill=MILK, line=LINE, lw=2, radius=18)
        if label == 'Автор':
            for i, c in enumerate((TERRA, TEAL, BLUE)):
                body.append(rect(x, y + i * 43, 12, 43, fill=c))
        else:
            body.append(rect(x, y, 12, 128, fill=edge, radius=6))
        body.append(tx(x + 44, y, 560, 128, label, size=25, weight='sb', color=INK, va='m', ls=1.15))
        body.append(tx(x + 640, y, w - 690, 128, text, size=21, weight='m', color=INK,
                       va='m', ls=1.26))
    body.append(foot('Не обещаем, что один человек физически заменит все функции всех '
                     'специалистов.'))
    return dict(key='a1b', module='A', topic='A1 · Кто за что отвечает', bg=BG, body=body,
                chrome=True, comp='staircase', active='divA',
                notes='«Компактность не значит, что один человек заменяет весь отдел. Вот '
                      'явные границы: автор отвечает за методологическую разработку, '
                      'практическую проверку и архитектуру инфраструктуры. ИИ и автоматизация '
                      'берут рутинные операции. Педагоги и руководители сохраняют '
                      'образовательные решения и управление. Профильные специалисты '
                      'подключаются там, где нужна отдельная экспертиза. Это и есть '
                      'архитектура масштабирования: сначала единая функция, затем — '
                      'распределение задач и передача компетенции.»')


# ====================================================================== S6 A2
def s06_a2_result():
    body = [eb('A2 · ЧТО СЧИТАТЬ РЕЗУЛЬТАТОМ'),
            head('«Создано» ≠ «понято вместе» ≠ «может каждый»', y=158)]
    #1 продукт
    body.append(rect(160, 300, 340, 340, fill=TERRA_T, line=TERRA, lw=6, radius=24))
    body.append(tx(160, 300, 340, 340, 'продукт', size=27, weight='sb', color=INK,
                   align='c', va='m', wrap_on=False))
    body.append(tx(72, 670, 520, 110, 'Что сделано и сдано', size=25, weight='sb',
                   color=INK, align='c', va='m'))
    body.append(tx(72, 790, 520, 110, 'Продукт — свидетельство работы, но не доказательство '
                   'понимания.', size=20, weight='m', color=INK2, align='c', ls=1.26))
    body.append(tx(596, 380, 90, 90, '≠', size=40, weight='k', color=INK, align='c', va='m',
                   wrap_on=False))
    #2 коллективное
    for dx, dy, r in ((0, 0, 170), (-150, 90, 100), (150, 90, 100), (-90, -110, 90), (95, -110, 90)):
        body.append(ellipse(760 + dx + (170 - r), 300 + dy + (170 - r), r * 2, r * 2,
                            fill=TERRA_T, line=TERRA, lw=5))
    body.append(tx(640, 670, 640, 110, 'Коллективное понимание', size=25, weight='sb',
                   color=INK, align='c', va='m'))
    body.append(tx(640, 790, 640, 110, 'Что построила группа: объяснения, схемы, '
                   'сопоставление версий.', size=20, weight='m', color=INK2, align='c', ls=1.26))
    body.append(tx(1296, 380, 90, 90, '≠', size=40, weight='k', color=INK, align='c', va='m',
                   wrap_on=False))
    #3 индивидуальное
    body.append(poly([(1566, 300), (1736, 470), (1566, 640), (1396, 470)], fill=INK))
    body.append(tx(1330, 670, 518, 110, 'Индивидуальное понимание', size=25, weight='sb',
                   color=INK, align='c', va='m'))
    body.append(tx(1330, 790, 518, 110, 'Что может объяснить и применить каждый — '
                   'проверяется отдельно.', size=20, weight='m', color=INK2, align='c', ls=1.26))
    body.append(foot('Не один рейтинг и не одна сданная работа.'))
    return dict(key='a2', module='A', topic='A2 · Образовательный результат', bg=BG, body=body,
                chrome=True, comp='triad-shapes', active='divA',
                notes='«Результат надо различать. Продукт — что сделано и сдано: это '
                      'свидетельство работы, но не доказательство понимания. Коллективное '
                      'понимание — что построила группа: объяснения, схемы, сопоставление '
                      'версий; это самостоятельная ценность. Индивидуальное понимание — что '
                      'может объяснить и применить каждый; оно проверяется отдельно — через '
                      'объяснение, применение или новую задачу. Три разных свидетельства, '
                      'их нельзя подменять друг друга.»')


# ====================================================================== S7 A3
def s07_a3_cycles():
    cx, cy, rx, ry = 960, 610, 560, 268
    body = [eb('A3 · МЕТОДОЛОГИЯ И УЧЕНИК'),
            head('Длинный цикл ведёт задача', y=140),
            sub('Короткие тематические циклы — ворота, а не вторая программа', y=206)]
    import math
    pts = arc_points(cx, cy, rx, ry, 150, -210, steps=110)
    body.append(line(pts, TERRA, 8, arrow=True))
    stations = [
        (150, 'Собственная задача', 'l'),
        (110, 'Нехватка знаний', 't'),
        (70, 'Исследование и вопросы', 't'),
        (30, 'Совместная работа и проверка', 'r'),
        (-10, 'Возврат в задачу', 'r'),
        (-50, 'Результат и проверка', 'b'),
        (-130, 'Новый вопрос', 'b'),
    ]
    for ang, label, pos in stations:
        a = math.radians(ang)
        px, py = cx + rx * math.cos(a), cy - ry * math.sin(a)
        body.append(ellipse(px - 15, py - 15, 30, 30, fill=BG, line=TERRA, lw=6))
        if pos == 'l':
            body.append(tx(100, py - 34, 340, 76, label, size=21, weight='sb', color=INK,
                           align='r', va='m', ls=1.2))
        elif pos == 't':
            body.append(tx(px - 120, py - 96, 240, 76, label, size=21, weight='sb', color=INK,
                           align='c', va='m', ls=1.2))
        elif pos == 'r':
            body.append(tx(px + 40, py - 38, 350, 84, label, size=21, weight='sb', color=INK,
                           va='m', ls=1.2))
        else:
            body.append(tx(px - 170, py + 34, 340, 76, label, size=21, weight='sb', color=INK,
                           align='c', va='m', ls=1.2))
    # ворота на вершине цикла
    body.append(rect(890, 272, 140, 108, fill=YELLOW_T, line=YELLOW, lw=7, radius=22))
    body.append(tx(890, 272, 140, 108, 'ВОРОТА', size=15, weight='xb', color=INK,
                   align='c', va='m', spc=0, wrap_on=False))
    body.append(tx(680, 396, 560, 70, 'ворота: предметные знания',
                   size=17, weight='m', color=INK2, align='c', wrap_on=False))
    # легенда в центре
    body.append(line([(700, 560), (790, 560)], TERRA, 8))
    body.append(tx(810, 536, 520, 44, 'длинный цикл — задача', size=19, weight='sb',
                   color=INK, va='m', wrap_on=False))
    body.append(rect(700, 626, 90, 26, fill=YELLOW_T, line=YELLOW, lw=4, radius=8))
    body.append(tx(810, 612, 520, 54, 'короткий цикл — ворота', size=19, weight='sb',
                   color=INK, va='m', wrap_on=False))
    body.append(tx(700, 690, 520, 110, 'Ворота не заменяют длинный цикл\nи не являются '
                   'отдельной программой.', size=19, weight='m', color=INK2, ls=1.3))
    body.append(foot('Задача может меняться; наставник помогает сформулировать её '
                     'и найти способы достижения.'))
    return dict(key='a3', module='A', topic='A3 · Два цикла ученика', bg=BG, body=body,
                chrome=True, comp='route-loop', active='divA',
                notes='«Два цикла — самая ясная точка входа. Длинный цикл ведёт собственная '
                      'задача: замысел, обнаружение нехватки знаний, исследование, совместная '
                      'работа, возврат к задаче, результат — и новый вопрос. Короткий цикл — '
                      'это ворота: конкретные предметные знания, которые нужны на пути к '
                      'длинному результату. Ворота не заменяют длинный цикл и не являются '
                      'отдельной программой: это взаимодополнение, а не замена учебной '
                      'программы проектами.»')


# ====================================================================== S8 A3b
def s08_a3b_engagement():
    body = [eb('A3 · ПОСТОЯННАЯ ИНТЕЛЛЕКТУАЛЬНАЯ ВОВЛЕЧЁННОСТЬ'),
            tx(72, 190, 1776, 70, 'Не четыре–шесть часов в неделю —', size=40, weight='xb',
               color=INK, wrap_on=False),
            tx(72, 272, 1776, 70, 'а постоянная интеллектуальная деятельность', size=40,
               weight='xb', color=TERRA, wrap_on=False)]
    # лента активностей (две строки)
    items = ['Размышления', 'Поиск информации', 'Общение', 'Эксперименты',
             'ИИ как инструмент', 'Блог', 'Работа над собственной задачей']
    x, y = 72, 400
    for i, it in enumerate(items):
        c, w = chip(x, y, it, fill=TERRA_T, lc=TERRA, tc=INK, size=20, h=56)
        if x + w > 1848:
            x, y = 72, y + 76
            c, w = chip(x, y, it, fill=TERRA_T, lc=TERRA, tc=INK, size=20, h=56)
        body += c
        x += w + 18
    body += rule_block(72, 580, 840, 300, TERRA, 'Актуальность — не только сверху',
                       'Ученик ищет новые сведения и инструменты: проверяет, сравнивает, '
                       'оценивает пригодность, достоверность, ограничения и безопасность.')
    body += rule_block(980, 580, 868, 300, INK, '«40 часов» — образ, не норматив',
                       'Непрерывность: размышления, общение, эксперименты, блог, работа '
                       'над задачей. Не обязательные домашние часы.')
    body.append(rect(980, 896, 380, 40, fill=None, line=INK2, lw=2, radius=20))
    body.append(tx(980, 896, 380, 40, 'УСЛОВНЫЙ ОБРАЗ', size=15, weight='sb', color=INK2,
                   align='c', va='m', spc=1.8, wrap_on=False))
    body.append(foot('Цель — постоянное участие в решении собственной задачи, '
                     'а не только часы занятий.'))
    return dict(key='a3b', module='A', topic='A3 · Постоянная вовлечённость', bg=BG, body=body,
                chrome=True, comp='hero-type', active='divA',
                notes='«Образование не должно ограничиваться четырьмя-шестью часами занятий в '
                      'неделю. Мы вовлекаем учащегося в постоянную интеллектуальную '
                      'деятельность: размышления, поиск информации, общение, эксперименты, '
                      'использование ИИ, блог, работу над собственной задачей. Здесь важный '
                      'границы: „40 часов“ — это образ непрерывности, а не обязательная '
                      'домашняя нагрузка. И второй смысл: ученик не ограничивается материалами '
                      'прошлых лет — он находит новые инструменты, проверяет их, сравнивает '
                      'и оценивает пригодность и безопасность.»')


# ====================================================================== S9 A4
def s09_a4_example():
    body = [eb('A4 · СКВОЗНОЙ ПРИМЕР'),
            head('Сквозной пример: карта маршрута', y=140),
            sub('От предметной потребности к расширенной задаче', y=206)]
    y0 = 600
    xs = [180, 560, 940, 1320, 1700]
    labels = ['Предметная\nпотребность\nв задаче', 'Ворота:\nтематический\nцикл',
              'Исследование\nи совместная\nработа', 'Проверка\nпонимания',
              'Возврат:\nзадача\nрасширена']
    above = [True, False, True, False, True]
    body.append(line([(xs[0], y0), (xs[-1] - 40, y0)], TERRA, 6, arrow=True, dash=True))
    for i, (x, lab, up) in enumerate(zip(xs, labels, above)):
        if i == 1:
            body.append(rect(x - 80, y0 - 130, 160, 84, fill=YELLOW_T, line=YELLOW, lw=6,
                             radius=18))
            body.append(tx(x - 80, y0 - 130, 160, 84, 'ВОРОТА', size=15, weight='xb',
                           color=INK, align='c', va='m', spc=1.2, wrap_on=False))
        body.append(ellipse(x - 20, y0 - 20, 40, 40, fill=BG, line=TERRA, lw=7))
        if up:
            body.append(tx(x - 160, y0 - 210, 320, 150, lab, size=21, weight='sb', color=INK,
                           align='c', va='b', ls=1.24))
        else:
            body.append(tx(x - 160, y0 + 50, 320, 150, lab, size=21, weight='sb', color=INK,
                           align='c', va='t', ls=1.24))
    body.append(line([(180, 470), (180, 360)], INK2, 4, arrow=True, dash=True))
    body.append(tx(60, 260, 380, 90, 'Замысел, интерес,\nцель ученика', size=19, weight='m',
                   color=INK2, align='c', ls=1.26))
    body.append(rect(72, 852, 780, 56, fill=None, line=INK, lw=2, radius=28))
    body.append(tx(72, 852, 780, 56, 'Условная иллюстрация — не кейс Академии', size=19,
                   weight='sb', color=INK, align='c', va='m', wrap_on=False))
    body.append(tx(900, 852, 948, 56, 'Маршрут связывает оба цикла: потребность → ворота → '
                   'возвращение к задаче.', size=19, weight='m',
                   color=INK2, va='m', ls=1.25))
    body.append(foot('Пример условный: показывает связь циклов, а не реальный кейс '
                     'и не обещанный результат.'))
    return dict(key='a4', module='A', topic='A4 · Сквозной пример', bg=BG, body=body,
                chrome=True, comp='map-path', active='divA',
                notes='«Сквозной пример показывает, как циклы связаны на одном маршруте. '
                      'Ученик начинает с предметной потребности внутри собственной задачи, '
                      'проходит ворота тематического цикла, исследует и работает совместно, '
                      'проверяет понимание и возвращается к задаче — уже расширенной. '
                      'Это условная иллюстрация, а не кейс Академии: она показывает механику, '
                      'а не обещает результат.»')


# ====================================================================== S10 A4b
def s10_a4b_spread():
    body = [eb('A4 · РАСПРОСТРАНЕНИЕ НАХОДОК'),
            head('Как находки становятся общей средой', y=150)]
    body.append(tx(72, 260, 430, 110, '20 / 10', size=40, weight='k', color=TERRA, wrap_on=False))
    body.append(tx(72, 384, 430, 240, 'Условный пример: в группе из 20 — не менее 10 '
                   'самостоятельно ищут, пробуют и применяют новые инструменты.',
                   size=20, weight='m', color=INK2, ls=1.3))
    body.append(rect(72, 660, 430, 48, fill=None, line=TERRA, lw=2, radius=24))
    body.append(tx(72, 660, 430, 48, 'УСЛОВНЫЙ ПРИМЕР', size=16, weight='sb', color=TERRA,
                   align='c', va='m', spc=2.0, wrap_on=False))
    steps = ['Самостоятельное\nисследование', 'Практическое\nприменение',
             'Коллективное\nраспространение', 'Вовлечение\nостальных',
             'Обогащение\nобщей среды']
    x = 560
    for i, st in enumerate(steps):
        last = (i == 4)
        body.append(rect(x, 270, 236, 130, fill=TERRA if last else TERRA_T,
                         line=TERRA, lw=3, radius=18))
        body.append(tx(x + 12, 270, 212, 130, st, size=19, weight='sb',
                       color=MILK if last else INK, align='c', va='m', ls=1.22))
        if not last:
            body.append(line([(x + 244, 335), (x + 268, 335)], TERRA, 5, arrow=True))
        x += 256
    body.append(tx(560, 470, 80, 70, '«', size=40, weight='k', color=TERRA, wrap_on=False))
    body.append(tx(610, 470, 1210, 200,
                   'Новые знания и инструменты могут обнаруживаться самими учащимися, '
                   'проверяться в практической деятельности и распространяться внутри группы, '
                   'ставясь частью общей образовательной среды.',
                   size=23, weight='sb', color=INK, ls=1.32))
    body.append(tx(610, 700, 1210, 140, 'Не статистика, не норматив и не деление на '
                   '«активных» и «пассивных»: иллюстрация механизма, в котором участие '
                   'распределено неравномерно.', size=20, weight='m', color=INK2, ls=1.3))
    body.append(foot('Основной тезис передаётся без чисел; числа 20/10 — только '
                     'дополнительная иллюстрация.'))
    return dict(key='a4b', module='A', topic='A4 · Распространение находок', bg=BG, body=body,
                chrome=True, comp='chain5', active='divA',
                notes='«Актуальность возникает не только сверху. Часть учащихся сама находит '
                      'и испытывает новые решения, применяет их к своим задачам, показывает '
                      'результаты. Остальные видят реальные результаты, задают вопросы, '
                      'сравнивают инструменты и могут вовлекаться. Цепочка из пяти шагов '
                      'заканчивается тем, что группа получает больше актуальных знаний, чем '
                      'каждый участник мог бы найти сам. Условный пример двадцать на десять — '
                      'только иллюстрация: не статистика, не норматив и не деление на '
                      '„активных“ и „пассивных“.»')


# ====================================================================== S11 A5
def s11_a5_collective():
    body = [eb('A5 · КОЛЛЕКТИВНАЯ ИНТЕЛЛЕКТУАЛЬНАЯ РАБОТА'),
            head('Общий результат группы ≠ понимание каждого', y=158)]
    body.append(rect(72, 270, 840, 560, fill=TERRA_T, radius=28))
    for dx, dy, r in ((240, 380, 66), (370, 350, 66), (500, 385, 66), (300, 480, 66),
                      (440, 485, 66)):
        body.append(ellipse(dx, dy, r * 2, r * 2, fill=TERRA, line=None))
    body.append(tx(110, 600, 760, 56, 'Коллективная работа', size=23, weight='sb',
                   color=INK, align='c', wrap_on=False))
    body.append(tx(130, 668, 720, 130, 'объясняют · строят схемы · сопоставляют версии · '
                   'находят противоречия · создают общее понимание', size=21, weight='m',
                   color=INK, align='c', ls=1.34))
    body.append(rect(1008, 270, 840, 560, fill=INK, radius=28))
    body.append(poly([(1428, 350), (1538, 460), (1428, 570), (1318, 460)], fill=TERRA))
    body.append(tx(1046, 600, 760, 56, 'Индивидуальное понимание', size=23, weight='sb',
                   color=MILK, align='c', wrap_on=False))
    body.append(tx(1066, 668, 720, 130, 'объяснить · применить · решить новую задачу — '
                   'проверяется отдельно, через объяснение или действие', size=21, weight='m',
                   color='#C9C2B4', align='c', ls=1.34))
    body.append(tx(912, 500, 96, 96, '≠', size=40, weight='k', color=INK, align='c', va='m',
                   wrap_on=False))
    body.append(foot('Ценность групповой работы сохраняется — но она не доказывает '
                     'понимание каждого участника.'))
    return dict(key='a5', module='A', topic='A5 · Коллективное и индивидуальное', bg=BG,
                body=body, chrome=True, comp='duo-contrast', active='divA',
                notes='«Очная аудитория — место коллективной интеллектуальной работы: ученики '
                      'объясняют, строят схемы, сопоставляют версии, выявляют противоречия и '
                      'вместе создают общее понимание. Это самостоятельная ценность. Но она '
                      'не доказывает, что каждый участник понял материал. Индивидуальное '
                      'понимание проверяется отдельно — через объяснение, применение или '
                      'новую задачу. Мы не сводим очную работу к формальному групповому '
                      'заданию.»')


# ====================================================================== S12 A6
def s12_a6_gate_freedom():
    body = [eb('A6 · ПЕДАГОГ: ОБЯЗАТЕЛЬНОЕ И СВОБОДНОЕ'),
            head('Свобода способа — не свобода от результата', y=158)]
    # ворота
    body.append(rect(150, 300, 420, 500, fill=YELLOW_T, line=YELLOW, lw=8, radius=170))
    body.append(tx(195, 420, 330, 150, 'Обязательные предметные результаты', size=25,
                   weight='sb', color=INK, align='c', va='m', ls=1.26))
    body.append(tx(195, 590, 330, 90, 'содержание, которое нужно провести', size=20,
                   weight='m', color=INK2, align='c', va='m', ls=1.26))
    body.append(rect(150, 840, 420, 52, fill=None, line=INK, lw=2, radius=26))
    body.append(tx(150, 840, 420, 52, 'НЕЛЬЗЯ ОБОЙТИ', size=16, weight='sb',
                   color=INK, align='c', va='m', spc=1.6, wrap_on=False))
    # свободное поле
    body.append(rect(680, 300, 1168, 500, fill=None, line=LINE, lw=2, radius=24))
    body.append(tx(730, 336, 1068, 110, 'Способ работы — профессиональный выбор педагога',
                   size=25, weight='sb', color=INK, va='t'))
    import math
    for i, (y_start, y_end) in enumerate(((450, 520), (560, 480), (670, 700), (490, 660))):
        pts = []
        for t in range(41):
            f = t / 40
            x = 740 + f * 1040
            y = y_start + (y_end - y_start) * f + math.sin(f * math.pi * (1.6 + i * 0.4)) * 46
            pts.append((x, y))
        body.append(line(pts, YELLOW, 6, arrow=True))
    body.append(tx(730, 740, 1068, 60, 'Контекст · компетентность · понимание ученика',
                   size=20, weight='m', color=INK2, va='m', wrap_on=False))
    body.append(rect(680, 840, 480, 52, fill=None, line=YELLOW, lw=3, radius=26))
    body.append(tx(680, 840, 480, 52, 'СВОБОДА СПОСОБА', size=16, weight='sb',
                   color='#8A6A1F', align='c', va='m', spc=1.6, wrap_on=False))
    body.append(foot('Единого сценария урока и инструкции «сначала это, потом это, затем '
                     'заполни форму» — нет.'))
    return dict(key='a6', module='A', topic='A6 · Педагог: ворота и свобода', bg=BG, body=body,
                chrome=True, comp='gate-field', active='divA',
                notes='«У педагога нет единого обязательного сценария урока. Есть обязательные '
                      'предметные результаты — ворота, через которые нужно провести ученика; '
                      'их нельзя обойти. Но способ организации процесса педагог выбирает сам: '
                      'исходя из контекста, компетентности и понимания конкретного ученика. '
                      'Свобода относится к способу, а не к результату: отсутствие инструкции '
                      'не означает отсутствия общих требований.»')


# ====================================================================== S13 A6b
def s13_a6b_growth():
    import math
    cx, cy, r = 620, 590, 240
    body = [eb('A6 · ПРОФЕССИОНАЛЬНЫЙ РОСТ ПЕДАГОГА'),
            head('Собственная задача роста — вместо KPI', y=150)]
    body.append(line(arc_points(cx, cy, r, r, 90, -270, steps=90), YELLOW, 7, arrow=True))
    stations = [(90, 'Проектирование', 't'), (30, 'Организация', 'r'),
                (-30, 'Наблюдение', 'r'), (-90, 'Гипотеза', 'b'),
                (-150, 'Проверка', 'l'), (150, 'Изменение практики', 'l')]
    for ang, label, pos in stations:
        a = math.radians(ang)
        px, py = cx + r * math.cos(a), cy - r * math.sin(a)
        body.append(ellipse(px - 14, py - 14, 28, 28, fill=BG, line=YELLOW, lw=6))
        if pos == 't':
            body.append(tx(px - 210, py - 92, 420, 60, label, size=20, weight='sb', color=INK,
                           align='c', va='m', wrap_on=False))
        elif pos == 'b':
            body.append(tx(px - 180, py + 34, 360, 60, label, size=20, weight='sb', color=INK,
                           align='c', va='m', wrap_on=False))
        elif pos == 'r':
            body.append(tx(px + 36, py - 30, 300, 64, label, size=20, weight='sb', color=INK,
                           va='m', ls=1.2))
        else:
            body.append(tx(px - 336, py - 30, 300, 64, label, size=20, weight='sb', color=INK,
                           align='r', va='m', ls=1.2))
    body.append(tx(cx - 230, cy - 56, 460, 56, 'Контур практики', size=24, weight='sb',
                   color=INK, align='c', va='m', wrap_on=False))
    body.append(tx(cx - 230, cy + 8, 460, 90, 'педагога:\nнаблюдение → решение', size=19,
                   weight='m', color=INK2, align='c', va='m', ls=1.3))
    body += rule_block(1020, 280, 828, 180, BLUE, 'ИИ снимает рутину',
                       'Документооборот, отчётность, повторяющаяся координация — чтобы '
                       'оставалось время на содержательную работу.')
    body += rule_block(1020, 500, 828, 150, INK, 'Смысл — не в KPI',
                       'Педагог вовлечён в собственную задачу профессионального роста.')
    body.append(rect(1020, 690, 7, 210, fill=TERRA, radius=3))
    body.append(poly([(1064, 740), (1094, 690), (1124, 740)], fill=TERRA))
    body.append(tx(1150, 690, 698, 52, 'Центральный риск — не скрываем', size=24,
                   weight='sb', color=INK, va='m', wrap_on=False))
    body.append(tx(1150, 754, 698, 146, 'Где взять и как развивать педагогов такой '
                   'модели: инструкция или програма не решают вопрос.',
                   size=21, weight='m', color=INK2, ls=1.26))
    body.append(foot('ИИ-наставник — возможный дополнительный инструмент вне основного '
                     'рассказа, не готовое решение.'))
    return dict(key='a6b', module='A', topic='A6 · Рост и рутина', bg=BG, body=body,
                chrome=True, comp='ring', active='divA',
                notes='«Педагог должен быть вовлечён в собственную задачу роста: '
                      'проектирование, организация, наблюдение, гипотеза, проверка, изменение '
                      'практики — профессиональный цикл, а не выполнение KPI. ИИ-инфраструктура '
                      'снимает максимум административной рутины, документооборота и '
                      'повторяющейся координации. И честно о центральном риске: где взять '
                      'и как развивать педагогов, готовых работать в такой модели — '
                      'инструкцией или программой этот вопрос не решить.»')


# ====================================================================== S14 A7
def s14_a7_asymmetry():
    body = [eb('A7 · МЕТОДОЛОГИЯ И ОРГАНИЗАЦИИ'),
            head('Методология шире организации', y=140),
            sub('и не подменяет её управленческие решения', y=206)]
    # навес методологии
    body.append(line(arc_points(960, 800, 780, 430, 35, 145, steps=80), TEAL, 10))
    body.append(tx(360, 272, 1200, 46, 'Целостная развивающаяся методология', size=26,
                   weight='sb', color=TEAL, align='c', wrap_on=False))
    body.append(tx(260, 322, 1400, 44, 'общие основания, принципы, самоисследование, адаптация',
                   size=20, weight='m', color=INK2, align='c', wrap_on=False))
    # стрелки вниз / обратно + подписи у стрелок
    body.append(line([(640, 420), (640, 550)], TEAL, 5, arrow=True))
    body.append(line([(1330, 430), (1330, 600)], TEAL, 5, arrow=True))
    body.append(line([(790, 550), (790, 435)], TEAL, 4, arrow=True, dash=True))
    body.append(tx(200, 360, 435, 40, 'задаёт средства развития', size=16, weight='sb',
                   color=INK, va='m', wrap_on=False))
    body.append(tx(810, 470, 470, 40, 'опыт и вопросы обратно', size=16, weight='sb',
                   color=INK, va='m', wrap_on=False))
    # организации
    body.append(rect(260, 560, 600, 270, fill=BLUE_T, line=BLUE, lw=4, radius=20))
    body.append(tx(300, 586, 520, 50, 'Организация А', size=25, weight='sb', color=BLUE,
                   wrap_on=False))
    body.append(tx(300, 644, 520, 60, 'своё состояние и ресурсы', size=20,
                   weight='m', color=INK, wrap_on=False))
    body.append(line([(310, 800), (810, 640)], BLUE, 4, arrow=True, dash=True))
    body.append(rect(1060, 610, 600, 270, fill=BLUE_T, line=BLUE, lw=4, radius=20))
    body.append(tx(1100, 636, 520, 50, 'Организация Б', size=25, weight='sb', color=BLUE,
                   wrap_on=False))
    body.append(tx(1100, 694, 520, 60, 'другие условия и цели', size=20,
                   weight='m', color=INK, wrap_on=False))
    body.append(line([(1110, 850), (1610, 760)], BLUE, 4, arrow=True, dash=True))
    body.append(tx(260, 850, 600, 44, 'решения — за организацией', size=19, weight='sb',
                   color=BLUE, align='c', va='m', wrap_on=False))
    body.append(tx(1060, 900, 600, 44, 'своя траектория развития', size=19, weight='sb',
                   color=BLUE, align='c', va='m', wrap_on=False))
    body.append(foot('Схематическая иллюстрация, а не утверждённая схема внедрения '
                     'и не административное подчинение.'))
    return dict(key='a7', module='A', topic='A7 · Методология и организации', bg=BG, body=body,
                chrome=True, comp='architecture', active='divA',
                notes='«Ключевая асимметрия: методология — более широкая система, чем '
                      'отдельная организация. Она задаёт средства развития, общие основания '
                      'и механизмы исследования и адаптации. Организации А и Б — разные '
                      'уровни, свои ресурсы и свои траектории; методология не обязана '
                      'внедряться одинаково. При этом контуры самостоятельны: организация '
                      'принимает собственные решения об устройстве, процессах и людях, '
                      'а методология исследует основания и не подменяет управленческую '
                      'ответственность. Это не две равные петли и не иерархия подчинения.»')


# ====================================================================== S15 A8
def s15_a8_info():
    import math
    body = [eb('A8 · ИНФОРМАЦИОННАЯ СРЕДА'),
            head('Сначала потребность — потом возможность', y=150)]
    steps = ['Потребность', 'Задача', 'Требования', 'Инструменты\nи автоматизация',
             'Проверка\nрезультата', 'Следующая\nпотребность']
    x = 72
    for i, st in enumerate(steps):
        first = (i == 0)
        body.append(rect(x, 300, 250, 116, fill=INK if first else MILK,
                         line=None if first else INK, lw=3, radius=16))
        body.append(tx(x + 14, 300, 222, 116, st, size=20, weight='sb',
                       color=MILK if first else INK, align='c', va='m', ls=1.22))
        if i < 5:
            body.append(line([(x + 258, 358), (x + 274, 358)], INK, 4, arrow=True))
        x += 274
    # петля «следующая потребность»
    body.append(line([(1650, 424), (1650, 500), (190, 500), (190, 428)], INK, 3, arrow=True))
    # сквозная волна
    wave = [(x, 700 + 44 * math.sin(x / 150.0)) for x in range(0, 1921, 12)]
    body.append(line(wave, VIOLET, 9))
    body.append(tx(72, 600, 1000, 52, 'Информационная среда — сквозная основа', size=25,
                   weight='sb', color=VIOLET, va='m', wrap_on=False))
    body.append(tx(72, 780, 1240, 150, 'Сбор, связь, анализ и распространение информации '
                   'между всеми областями. Не отдельный продукт рядом с учеником '
                   'и педагогом.', size=21, weight='m', color=INK, ls=1.32))
    body.append(tx(1380, 780, 468, 150, 'Может быть продуктом, набором инструментов '
                   'или их комбинацией.',
                   size=19, weight='m', color=INK2, ls=1.32))
    body.append(foot('Источники информации и ограничения наблюдаемости должны оставаться '
                     'видимыми.'))
    return dict(key='a8', module='A', topic='A8 · Информационная среда', bg=BG, body=body,
                chrome=True, comp='wave-steps', active='divA',
                notes='«Информационная среда — сквозная основа: она связывает источники, '
                      'процессы, сведения и представления и пронизывает все области, а не '
                      'является отдельным продуктом рядом с учеником и педагогом. И '
                      'последовательность строительства: сначала реальная потребность, '
                      'потом задача, требования, инструменты и автоматизация, проверка '
                      'результата — и следующая потребность. Система меняется вместе '
                      'с организацией. Источники и ограничения наблюдаемости остаются '
                      'видимыми.»')


# ====================================================================== S16 A9
def s16_a9_ai():
    body = [eb('A9 · ИИ И ОРГАНИЗАЦИОННАЯ ИНФРАСТРУКТУРА'),
            head('ИИ меняет не только обучение — но и работу организации', y=150)]
    body.append(rect(72, 260, 840, 530, fill=TERRA_T, radius=28))
    body.append(tx(120, 306, 744, 56, 'Учебный контур', size=27, weight='sb', color=INK,
                   wrap_on=False))
    body.append(line([(120, 380), (864, 380)], TERRA, 3))
    left_items = ['поддержка ученика и педагога', 'актуальные инструменты и сведения',
                  'помощь в проверке и рефлексии', 'границы: решения — за человеком']
    y = 420
    for it in left_items:
        body.append(rect(124, y + 14, 14, 14, fill=TERRA, radius=3))
        body.append(tx(158, y, 700, 70, it, size=21, weight='m', color=INK, va='t', ls=1.25))
        y += 84
    body.append(rect(1008, 260, 840, 530, fill=BLUE_T, radius=28))
    body.append(tx(1056, 306, 744, 56, 'Организационный контур', size=27, weight='sb',
                   color=INK, wrap_on=False))
    body.append(line([(1056, 380), (1800, 380)], BLUE, 3))
    right_items = ['коммуникация · отчётность · документооборот', 'общая база знаний и анализ',
                   'сводки и поддержка управленческих решений', 'быстрое обновление процессов']
    y = 420
    for it in right_items:
        body.append(rect(1060, y + 14, 14, 14, fill=BLUE, radius=3))
        body.append(tx(1094, y, 700, 70, it, size=21, weight='m', color=INK, va='t', ls=1.25))
        y += 84
    body.append(rect(72, 830, 1776, 96, fill=INK, radius=20))
    body.append(tx(120, 830, 560, 96, 'Решения принимают люди', size=25, weight='sb',
                   color=MILK, va='m', wrap_on=False))
    body.append(tx(720, 830, 1080, 96, 'ИИ поддерживает работу, не превращает гипотезу '
                   'в факт и не принимает решения вместо людей.', size=21, weight='m',
                   color='#C9C2B4', va='m', ls=1.26))
    body.append(foot('ИИ появляется от конкретной задачи — не сразу большая платформа.'))
    return dict(key='a9', module='A', topic='A9 · ИИ и инфраструктура', bg=BG, body=body,
                chrome=True, comp='dual-panel', active='divA',
                notes='«ИИ здесь не только помощник ученика или преподавателя. Он меняет '
                      'организационную работу: коммуникации, отчётность, документооборот, '
                      'общую базу знаний, анализ данных, подготовку сводок и поддержку '
                      'решений, скорость обновления процессов. Два контура работают вместе, '
                      'но граница ясна: решения принимают люди. ИИ не превращает гипотезу '
                      'в факт и не принимает решения вместо людей. И появляется инфраструктура '
                      'от конкретной задачи — не сразу большая платформа.»')


# ====================================================================== S17 A10
def s17_a10_close():
    body = [eb('A10 · ЗАВЕРШЕНИЕ', color='#A8A296'),
            tx(72, 280, 1650, 260, 'Где предложенная рамка полезна —\n'
               'и где она не совпадает с вашим опытом?', size=40, weight='xb', color=MILK,
               ls=1.34),
            tx(72, 590, 1500, 130, 'При взаимном интересе — отдельный разговор '
               'о совместной постановке задачи развития и исследования.', size=24,
               weight='m', color='#C9C2B4', ls=1.32)]
    x = 72
    for lab in ('Сегодня не просим: пилот', 'бюджет', 'немедленную реформу'):
        c, w = chip(x, 780, lab, fill=None, lc='#55524A', tc='#A8A296', size=19, h=54)
        body += c
        x += w + 20
    body.append(btn(72, 880, 400, 58, 'Вернуться на карту', 'toc', size=20, fill=MILK,
                    color=INK, line_c=MILK))
    body.append(tx(1350, 890, 498, 50, 'Спасибо за внимание', size=22, weight='sb',
                   color='#A8A296', align='r', va='m', wrap_on=False))
    return dict(key='a10', module='A', topic='A10 · Обратная связь', bg=INK, body=body,
                chrome=True, comp='hero-dark', active='divA',
                notes='«Завершение. Мне важна сначала содержательная обратная связь: где '
                      'предложенная рамка полезна, а где она не совпадает с вашим опытом. '
                      'Если интерес взаимный — следующим шагом может быть отдельный разговор '
                      'о совместной постановке задачи развития или исследования. Сегодня я '
                      'не прошу ни пилота, ни бюджета, ни немедленной реформы. Если что-то '
                      'в постановке неубедительно — зафиксируем, именно это и важно.»')


SLIDES_1 = [s01_cover(), s02_toc(), s03_divA(), s04_a1_offer(), s05_a1b_scope(),
            s06_a2_result(), s07_a3_cycles(), s08_a3b_engagement(), s09_a4_example(),
            s10_a4b_spread(), s11_a5_collective(), s12_a6_gate_freedom(),
            s13_a6b_growth(), s14_a7_asymmetry(), s15_a8_info(), s16_a9_ai(),
            s17_a10_close()]
