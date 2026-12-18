#!/usr/bin/env python3
"""Сборка PRESENTATION_FOR_DIRECTOR.pptx — пилот новой образовательной модели (16 слайдов)."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# Палитра: светлый фон, спокойный синий акцент, тёмный текст
BG = RGBColor(0xFA, 0xFB, 0xFC)
INK = RGBColor(0x1F, 0x2A, 0x37)
MUTED = RGBColor(0x5B, 0x6B, 0x7C)
ACCENT = RGBColor(0x1D, 0x6F, 0xB5)
ACCENT_SOFT = RGBColor(0xE8, 0xF1, 0xF9)
GREEN = RGBColor(0x2E, 0x7D, 0x4F)
WARN = RGBColor(0xB5, 0x6B, 0x14)
LINE = RGBColor(0xD5, 0xDD, 0xE5)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

FOOT = "МДК 01.03 · 134 часа · Академия ТОП-1 · 18.12.2026"


def add_bg(slide):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = BG
    shape.line.fill.background()
    shape.shadow.inherit = False
    slide.shapes._spTree.remove(shape._element)
    slide.shapes._spTree.insert(2, shape._element)
    return shape


def add_text(slide, left, top, width, height, runs, size=16, color=INK, bold=False,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.08, space_after=6):
    """runs: str | list[dict(text,size,color,bold,level,bullet)]"""
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    if isinstance(runs, str):
        runs = [{"text": runs}]
    first = True
    for r in runs:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = r.get("align", align)
        p.line_spacing = line_spacing
        p.space_after = Pt(r.get("space_after", space_after))
        if r.get("level"):
            p.level = r["level"]
        txt = r.get("text", "")
        if r.get("bullet"):
            txt = "•  " + txt
        run = p.add_run()
        run.text = txt
        run.font.size = Pt(r.get("size", size))
        run.font.bold = r.get("bold", bold)
        run.font.color.rgb = r.get("color", color)
        run.font.name = "Calibri"
    return box


def add_title(slide, title, kicker=None):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.10))
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT
    bar.line.fill.background()
    bar.shadow.inherit = False
    top = Inches(0.38)
    if kicker:
        add_text(slide, Inches(0.6), Inches(0.30), Inches(12.1), Inches(0.3),
                 kicker, size=13, color=ACCENT, bold=True)
        top = Inches(0.62)
    add_text(slide, Inches(0.6), top, Inches(12.1), Inches(0.75),
             title, size=30, color=INK, bold=True)
    return top


def add_footer(slide, page):
    add_text(slide, Inches(0.6), Inches(7.06), Inches(9), Inches(0.3),
             FOOT, size=10, color=MUTED)
    add_text(slide, Inches(12.2), Inches(7.06), Inches(0.7), Inches(0.3),
             str(page), size=10, color=MUTED, align=PP_ALIGN.RIGHT)


def add_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def chip(slide, left, top, width, height, text, fill=ACCENT_SOFT, color=ACCENT, size=14, bold=True):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = LINE
    sh.line.width = Pt(0.75)
    sh.shadow.inherit = False
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = "Calibri"
    return sh


def card(slide, left, top, width, height, line_color=LINE, fill=WHITE, width_pt=1.0):
    c = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    c.fill.solid()
    c.fill.fore_color.rgb = fill
    c.line.color.rgb = line_color
    c.line.width = Pt(width_pt)
    c.shadow.inherit = False
    return c


def new_slide():
    s = prs.slides.add_slide(BLANK)
    add_bg(s)
    return s


# ---------- Слайд 1: титул ----------
s = new_slide()
band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(2.3))
band.fill.solid()
band.fill.fore_color.rgb = ACCENT
band.line.fill.background()
band.shadow.inherit = False
add_text(s, Inches(0.8), Inches(0.5), Inches(11.8), Inches(1.6),
         [{"text": "Пилот новой организации образовательного процесса", "size": 34, "bold": True, "color": WHITE, "space_after": 6},
          {"text": "курс мобильной разработки · 134 часа", "size": 22, "color": RGBColor(0xD7, 0xE7, 0xF5)}])
add_text(s, Inches(0.8), Inches(2.9), Inches(11.8), Inches(2.6),
         [{"text": "МДК 01.03 «Разработка мобильных приложений»", "size": 22, "bold": True, "color": INK, "space_after": 10},
          {"text": "Предложение директору направления ДПО · площадка первого пилота обсуждается", "size": 17, "color": MUTED, "space_after": 10},
          {"text": "Тематические и практические точки отражены; обновление технологических средств требует согласования. Параллельно растёт собственная AI-инфраструктура преподавателя.", "size": 15, "color": ACCENT, "bold": True}])
add_text(s, Inches(0.8), Inches(6.4), Inches(11.8), Inches(0.5),
         "18 декабря 2026 · подготовил Тагир, педагог и проектировщик образовательных практик с ИИ",
         size=13, color=MUTED)
add_notes(s, "Это не предложение обновить программу. Это предложение пилота новой организации обучения: курс как контур А и растущая инфраструктура как контур Б. Площадка обсуждается с вами.")

# ---------- Слайд 2: тезис ----------
s = new_slide()
add_title(s, "Предложение в одном абзаце", "СУТЬ")
card(s, Inches(0.6), Inches(1.5), Inches(12.1), Inches(3.9))
add_text(s, Inches(1.0), Inches(1.75), Inches(11.3), Inches(3.5),
         [{"text": "Курс. План включает 134 часа тематической части. Все тематические и практические точки отражены в новой методике; обновление технологических средств при сохранении учебного назначения требует согласования. Студенты проходят темы, создавая собственные приложения: каждая тема — инструмент следующего шага. ИИ помогает исследовать и проверять, но студент принимает решения, запускает приложение и объясняет устройство.", "size": 16, "color": INK, "space_after": 10},
          {"text": "Инфраструктура. Параллельно с курсом преподаватель постепенно создаёт собственную AI-инфраструктуру вокруг реальных рутинных задач — на глазах у участников, от простых ручных сценариев (например, почты) к улучшениям по практике. Это не замена CRM Академии: официальная система остаётся у организации.", "size": 18, "color": INK}],
         line_spacing=1.14)
add_text(s, Inches(0.6), Inches(5.7), Inches(12.1), Inches(1.0),
         [{"text": "Это не «обновим старую программу» и не «добавим нейросети» — это пилот новой модели на одном курсе.", "size": 16, "color": ACCENT, "bold": True}])
add_footer(s, 2)
add_notes(s, "Две части: работающий курс и растущая инфраструктура. Обе части — предложение пилота, ни одна не согласована заранее.")

# ---------- Слайд 3: разметка ----------
s = new_slide()
add_title(s, "Что уже готово, что гипотеза, что решает офис", "РАЗМЕТКА")
cols = [
    ("УЖЕ ГОТОВО", ACCENT, ["пакет курса: карта программы, план 134 ч, методика, сценарии, оценивание", "презентация, brief для офиса, сайт", "исследования с датами проверки"]),
    ("ГИПОТЕЗА", WARN, ["новая организация обучения: ученик-автор + организатор среды", "растущая AI-инфраструктура из практики", "добровольные блоги студентов"]),
    ("НА ПИЛОТЕ", GREEN, ["работают ли собственные проекты как способ освоения программы", "убирает ли инфраструктура повторяющуюся рутину", "что останется ручным — честный список"]),
    ("РЕШЕТ ОФИС", INK, ["спонсор и разрешение на эксперимент", "доступы, время, бюджет на минимум", "бренд и права на компоненты"]),
]
x = Inches(0.6)
for h, color, pts in cols:
    c = card(s, x, Inches(1.55), Inches(3.0), Inches(4.6))
    add_text(s, x + Inches(0.2), Inches(1.75), Inches(2.6), Inches(0.5), h, size=15, bold=True, color=color)
    add_text(s, x + Inches(0.2), Inches(2.35), Inches(2.6), Inches(3.6),
             [{"text": p, "size": 13, "bullet": True, "space_after": 8} for p in pts])
    x += Inches(3.17)
add_text(s, Inches(0.6), Inches(6.35), Inches(12.1), Inches(0.5),
         "Категории не смешиваем: ничего из «готового» не выдаётся за согласованное, ничего из «гипотезы» — за доказанное.",
         size=14, bold=True, color=WARN)
add_footer(s, 3)
add_notes(s, "Ключевой слайд честности. Держим эту разметку во всём разговоре: готово / гипотеза / пилот / решение офиса.")

# ---------- Слайд 4: результаты и проверка ----------
s = new_slide()
add_title(s, "Два результата студента — и как проверяем", "ЧТО ПОЛУЧИТ СТУДЕНТ")
chip(s, Inches(0.6), Inches(1.5), Inches(5.9), Inches(0.46), "1. ПРОДУКТ", fill=ACCENT, color=WHITE, size=15)
add_text(s, Inches(0.6), Inches(2.05), Inches(5.9), Inches(1.5),
         [{"text": "Работающий учебный MVP: Android и веб — гарантированный проверяемый маршрут; iOS — при наличии устройства или среды; задача — понятного пользователя.", "size": 15, "bullet": True}])
chip(s, Inches(6.85), Inches(1.5), Inches(5.85), Inches(0.46), "2. ПОНИМАНИЕ", fill=GREEN, color=WHITE, size=15)
add_text(s, Inches(6.85), Inches(2.05), Inches(5.85), Inches(1.5),
         [{"text": "Объясняет структуру и код, находит ошибки, выполняет индивидуальное изменение, защищает решения.", "size": 15, "bullet": True}])
add_text(s, Inches(0.6), Inches(3.5), Inches(12.1), Inches(0.35),
         "Пять контрольных точек — сразу за практическими работами, по часам программы:", size=14, bold=True, color=ACCENT)
kp = [("КП1", "среда и\nплатформы"), ("КП2", "структура и\nчтение кода"), ("КП3", "экраны\nи события"),
      ("КП4", "списки, данные,\nнавигация"), ("КП5", "тесты, дефект,\nоптимизация")]
x = Inches(0.6)
for i, (k, d) in enumerate(kp):
    c = card(s, x, Inches(3.95), Inches(2.15), Inches(1.35), line_color=ACCENT, width_pt=1.25)
    tf = c.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = k; r.font.size = Pt(15); r.font.bold = True; r.font.color.rgb = ACCENT; r.font.name = "Calibri"
    p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run(); r2.text = d; r2.font.size = Pt(11); r2.font.color.rgb = INK; r2.font.name = "Calibri"
    if i < len(kp) - 1:
        add_text(s, x + Inches(2.15), Inches(4.4), Inches(0.32), Inches(0.5), "→", size=15, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    x += Inches(2.47)
add_text(s, Inches(0.6), Inches(5.55), Inches(12.1), Inches(1.3),
         [{"text": "→ Консультация (4 ч.) → Экзамен-защита (2 ч.): показ, объяснение кода, тесты, индивидуальная задача.", "size": 15, "bold": True, "color": GREEN, "space_after": 4},
          {"text": "Продукт и понимание оцениваются отдельно. ИИ не оценивает; детекторы не используются. Чего не обещаем: production-приложение, публикацию в магазинах для каждого, профессиональный уровень за 134 часа.", "size": 14, "color": INK}])
add_footer(s, 4)
add_notes(s, "Красивое приложение без понимания не проходит — и наоборот. Контрольные точки привязаны к часам программы.")

# ---------- Слайд 5: часы ----------
s = new_slide()
add_title(s, "Точная сверка часов с исходной программой", "134 ЧАСА")
rows = [
    ("Блок программы", "Часы", True),
    ("Глава 1: платформы, типы, языки, инструменты + ПР №32–33", "36", False),
    ("Глава 2: уроки (6 тем, в т.ч. 2 темы по 4 часа)", "32", False),
    ("Глава 2: практические работы №34–44 (11 × 6)", "66", False),
    ("ИТОГО МДК 01.03 (23 занятия)", "134  ✓", True),
    ("Консультация (4) + Экзамен (2) — после глав, в подытог не входят", "6  ⚠", False),
]
table = s.shapes.add_table(len(rows), 2, Inches(0.6), Inches(1.5), Inches(12.1), Inches(3.9)).table
table.columns[0].width = Inches(10.4)
table.columns[1].width = Inches(1.7)
for i, (a, b, hl) in enumerate(rows):
    for j, val in enumerate((a, b)):
        cell = table.cell(i, j)
        cell.text = val
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT if j == 1 else PP_ALIGN.LEFT
        for run in p.runs:
            run.font.size = Pt(15)
            run.font.name = "Calibri"
            run.font.bold = hl or i == 0
            run.font.color.rgb = WHITE if i == 0 else (ACCENT if i == 4 else INK)
        cell.fill.solid()
        cell.fill.fore_color.rgb = ACCENT if i == 0 else (ACCENT_SOFT if i == 4 else WHITE)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
add_text(s, Inches(0.6), Inches(5.7), Inches(12.1), Inches(1.1),
         [{"text": "Проверено построчно по файлу МДК 01.03.docx: 36 + 98 = 134. Шесть часов консультации и экзамена отдельно: нужно уточнить их учёт и преподавательскую нагрузку. ПР33 требует уточнения сценария: А — полноценная виртуальная машина; Б — AVD только с согласием методиста. Достаточность 2-часового экзамена проверить после уточнения размера группы.", "size": 13, "color": INK}])
add_footer(s, 5)
add_notes(s, "Программа не сокращается и не растёт: 134 часа — по исходному файлу. Шесть часов — открытый вопрос методисту, мы их не присваиваем ни туда, ни сюда.")

# ---------- Слайд 6: два цикла ----------
s = new_slide()
add_title(s, "Контур А: ученик-автор, два цикла", "МЕТОДОЛОГИЯ")
add_text(s, Inches(0.6), Inches(1.45), Inches(12), Inches(0.4),
         "Короткий цикл темы (обязательная тема программы):", size=15, bold=True, color=ACCENT)
steps1 = ["Контекст", "Объяснение", "Практика", "Применение", "Проверка", "Объяснение\nстудентом"]
x = Inches(0.6)
for i, t in enumerate(steps1):
    chip(s, x, Inches(1.95), Inches(1.85), Inches(0.85), t, size=13)
    if i < len(steps1) - 1:
        add_text(s, x + Inches(1.85), Inches(2.15), Inches(0.28), Inches(0.5), "→", size=16, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    x += Inches(2.03)
add_text(s, Inches(0.6), Inches(3.15), Inches(12), Inches(0.4),
         "Длинный проектный цикл (сквозной проект студента):", size=15, bold=True, color=GREEN)
steps2 = ["Идея", "Пользователь\nи проблема", "Требования", "Проектирование", "Разработка", "Тесты", "Обратная\nсвязь", "Улучшение", "Демонстрация"]
x = Inches(0.6)
w = Inches(1.32)
for i, t in enumerate(steps2):
    chip(s, x, Inches(3.65), w, Inches(0.9), t, fill=RGBColor(0xE9, 0xF5, 0xEE), color=GREEN, size=9)
    if i < len(steps2) - 1:
        add_text(s, x + w, Inches(3.85), Inches(0.06), Inches(0.5), "→", size=12, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    x += Inches(1.38)
add_text(s, Inches(0.6), Inches(5.0), Inches(12.1), Inches(1.6),
         [{"text": "Проект даёт смысл и потребность в знаниях. Короткие циклы дают обязательные темы и индивидуальную проверку.", "size": 16, "bullet": True},
          {"text": "Отличие от «просто PBL»: темы программы проходят последовательно и проверяются по отдельности — проект их не заменяет.", "size": 16, "bullet": True},
          {"text": "Студент начинает с собственного интереса («интересно — важно — понятно») и доводит идею до работающего MVP.", "size": 16, "bullet": True}])
add_footer(s, 6)
add_notes(s, "Эвристика «интересно — важно — понятно» — рабочая, не диагностический тест. Каждая тема проверяется отдельно.")

# ---------- Слайд 7: стек ----------
s = new_slide()
add_title(s, "Выбор стека: одна основная линия", "ТЕХНОЛОГИИ")
left = card(s, Inches(0.6), Inches(1.5), Inches(7.6), Inches(3.3), line_color=ACCENT, width_pt=1.5)
add_text(s, Inches(0.9), Inches(1.7), Inches(7.0), Inches(3.0),
         [{"text": "Рекомендация: Expo + React Native + TypeScript + AI-агент", "size": 17, "bold": True, "color": ACCENT, "space_after": 8},
          {"text": "один проект: Android и веб — результат; iOS — при наличии среды", "size": 15, "bullet": True},
          {"text": "быстрый первый запуск: настройка ~20 минут, проверка на телефоне (Expo Go, бесплатно)", "size": 15, "bullet": True},
          {"text": "официальный учебный маршрут работы с AI-агентом", "size": 15, "bullet": True}])
right = card(s, Inches(8.5), Inches(1.5), Inches(4.2), Inches(3.3))
add_text(s, Inches(8.8), Inches(1.7), Inches(3.6), Inches(3.0),
         [{"text": "Альтернатива: Kotlin + Jetpack Compose", "size": 15, "bold": True, "color": INK, "space_after": 8},
          {"text": "если Академия требует нативный Android и/или Java/Kotlin как результат", "size": 13, "color": MUTED, "bullet": True},
          {"text": "два стека параллельно не преподаём", "size": 13, "color": MUTED, "bullet": True}])
box = card(s, Inches(0.6), Inches(5.1), Inches(12.1), Inches(1.5), line_color=RGBColor(0xE8, 0xD5, 0xB5), fill=RGBColor(0xFD, 0xF4, 0xE7))
add_text(s, Inches(1.0), Inches(5.3), Inches(11.3), Inches(1.2),
         [{"text": "Честно: программа называет Java, Objective-C, JDK, Android Studio, WebView, Phonegap. Все тематические и практические точки отражены; предлагается обновление технологических средств при сохранении учебного назначения; допустимость замены требует согласования с методической комиссией (карта соответствия — отдельный документ).", "size": 15, "color": INK}])
add_footer(s, 7)
add_notes(s, "Стек — предложение, не факт. Согласование — с методической комиссией; для полного заключения нужна рабочая программа.")

# ---------- Слайд 8: контур А — урок как среда ----------
s = new_slide()
add_title(s, "Контур А: урок — пространство объяснения и проверки", "ОБРАЗОВАТЕЛЬНЫЙ ПРОЦЕСС")
seq = ["Задача\nпользователя", "Схема\nу доски", "Объяснение\nтемы", "Практика\nс ИИ",
       "Запуск\nна устройстве", "Проверка\nи факт", "Объяснение\nстудентом", "Следующий\nвопрос"]
x = Inches(0.6)
w = Inches(1.44)
for i, t in enumerate(seq):
    chip(s, x, Inches(1.7), w, Inches(1.0), t, size=10)
    if i < len(seq) - 1:
        add_text(s, x + w, Inches(2.0), Inches(0.13), Inches(0.5), "→", size=14, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    x += Inches(1.57)
add_text(s, Inches(0.6), Inches(3.2), Inches(12.1), Inches(3.3),
         [{"text": "Преподаватель объясняет основы, формирует среду, где можно задавать вопросы и предлагать гипотезы, организует обсуждение и совместное проектирование.", "size": 16, "bullet": True},
          {"text": "Каждое существенное изменение кода заканчивается запуском и проверкой — не «агент сказал, что готово».", "size": 16, "bullet": True},
          {"text": "ИИ: план → проверка человеком → ограниченное изменение → запуск → тест → объяснение. «Сделай всё приложение» — запрещено.", "size": 16, "bullet": True},
          {"text": "ИИ не принимает решений об оценке — это преподаватель. Подсказки постепенно убираются к защите.", "size": 16, "bullet": True},
          {"text": "Этот цикл повторяется 23 раза — по разу на каждую строку программы.", "size": 16, "bold": True, "color": ACCENT}])
add_footer(s, 8)
add_notes(s, "Урок — не выдача инструкций, а объяснение, обсуждение, проектирование, эксперимент и проверка. ИИ здесь инструмент, а не преподаватель.")

# ---------- Слайд 9: контур Б — рост инфраструктуры ----------
s = new_slide()
add_title(s, "Контур Б: инфраструктура растёт из практики", "САМОСТОЯТЕЛЬНАЯ AI-ИНФРАСТРУКТУРА")
add_text(s, Inches(0.6), Inches(1.45), Inches(12), Inches(0.4),
         "Цикл развития (повторяется столько раз, сколько нужно):", size=15, bold=True, color=ACCENT)
row1 = ["1. Наблюдение", "2. Описание\nзадачи", "3. Гипотеза", "4. Минимальный\nинструмент"]
row2 = ["5. Проба\nв безопасной ситуации", "6. Проверка:\nпомогает?", "7. Документирование\n→ повторяемость", "8. Улучшение\nили удаление"]
x = Inches(0.6)
for t in row1:
    chip(s, x, Inches(1.95), Inches(2.95), Inches(0.8), t, size=12)
    x += Inches(3.15)
x = Inches(0.6)
for t in row2:
    chip(s, x, Inches(2.95), Inches(2.95), Inches(0.8), t, fill=RGBColor(0xE9, 0xF5, 0xEE), color=GREEN, size=12)
    x += Inches(3.15)
add_text(s, Inches(0.6), Inches(4.15), Inches(12.1), Inches(2.5),
         [{"text": "Не заранее спроектированная CRM: сначала повторяющаяся реальная задача, потом инструмент. Сначала — простые ручные и полуручные процессы.", "size": 16, "bullet": True},
          {"text": "Инфраструктура отделена от CRM Академии: официальная система остаётся; отчёты формируются в рабочем контуре преподавателя и передаются вручную.", "size": 16, "bullet": True},
          {"text": "Полной автоматизации не обещаем — часть процессов останется ручной, и это нормально.", "size": 16, "bullet": True, "color": WARN},
          {"text": "Решения, оценки и важные письма — всегда за человеком.", "size": 16, "bullet": True, "color": WARN}])
add_footer(s, 9)
add_notes(s, "Это не готовая скрытая платформа. Участники видят, как система возникает постепенно, и могут предлагать улучшения.")

# ---------- Слайд 10: почта — первый образец ----------
s = new_slide()
add_title(s, "Первый образец: электронная почта как простой протокол", "КОНТУР Б · СТАРТ")
flow = ["ChatGPT преподавателя\n+ Gmail — по инструкции", "Письмо в рабочий\nящик Тагира",
        "Агент: тип обращения,\nконтекст, карточка", "Черновик ответа\nИЛИ вопрос человеку",
        "Проверка человеком\n→ ответ по почте"]
x = Inches(0.5)
for i, t in enumerate(flow):
    chip(s, x, Inches(1.7), Inches(2.35), Inches(1.15), t, size=11)
    if i < len(flow) - 1:
        add_text(s, x + Inches(2.35), Inches(2.1), Inches(0.25), Inches(0.5), "→", size=17, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    x += Inches(2.6)
add_text(s, Inches(0.6), Inches(3.3), Inches(12.1), Inches(3.2),
         [{"text": "Простой открытый мост между агентами и людьми: письмо и ручная проверка. Никаких интеграций с CRM не требуется.", "size": 16, "bullet": True},
          {"text": "Педагогический эффект: участники видят, как из простого обмена письмами возникают полезные функции — система растёт на глазах, а не приносится скрытой «магической платформой».", "size": 16, "bullet": True},
          {"text": "Правила: важные письма и нестандартные решения проверяет человек; чувствительные данные не уходят в модель без разрешения; аккаунты — по правилам Академии и возрасту.", "size": 16, "bullet": True, "color": WARN},
          {"text": "Успех первого витка: письма реально идут через поток, ответы не теряются, есть инструкция, по которой сценарий повторит другой человек.", "size": 16, "bullet": True, "color": GREEN}])
add_footer(s, 10)
add_notes(s, "Пример начального эксперимента, а не окончательное решение. Почтовый сценарий для студентов — только если разрешён и безопасен.")

# ---------- Слайд 11: студенты ----------
s = new_slide()
add_title(s, "Студенты: добровольное участие и публичные проекты", "СОВМЕСТНОЕ РАЗВИТИЕ")
c1 = card(s, Inches(0.6), Inches(1.55), Inches(6.0), Inches(4.4))
add_text(s, Inches(0.9), Inches(1.75), Inches(5.4), Inches(0.5), "Инфраструктура (добровольно)", size=16, bold=True, color=ACCENT)
add_text(s, Inches(0.9), Inches(2.35), Inches(5.4), Inches(3.4),
         [{"text": "предложить улучшение или описать проблему", "size": 14, "bullet": True, "space_after": 7},
          {"text": "создать безопасный учебный прототип", "size": 14, "bullet": True, "space_after": 7},
          {"text": "разработать отдельный модуль под наблюдением", "size": 14, "bullet": True, "space_after": 7},
          {"text": "продемонстрировать решение другим", "size": 14, "bullet": True, "space_after": 7},
          {"text": "не условие оценки по МДК; без production-доступов и персональных данных", "size": 14, "bullet": True, "color": WARN}])
c2 = card(s, Inches(6.9), Inches(1.55), Inches(5.8), Inches(4.4))
add_text(s, Inches(7.2), Inches(1.75), Inches(5.2), Inches(0.5), "Публичные проекты и блоги", size=16, bold=True, color=GREEN)
add_text(s, Inches(7.2), Inches(2.35), Inches(5.2), Inches(3.4),
         [{"text": "студент ведёт дневник разработки: проблема, решения, обратная связь (build in public)", "size": 14, "bullet": True, "space_after": 7},
          {"text": "портфолио + рефлексия + честный контент Академии под брендом TOP-1", "size": 14, "bullet": True, "space_after": 7},
          {"text": "публикация строго добровольна; согласия для несовершеннолетних", "size": 14, "bullet": True, "space_after": 7},
          {"text": "приватный режим, псевдоним, модерация", "size": 14, "bullet": True, "space_after": 7},
          {"text": "конверсию и клиентов не обещаем", "size": 14, "bullet": True, "color": WARN}])
add_text(s, Inches(0.6), Inches(6.2), Inches(12.1), Inches(0.6),
         "Блог — продолжение карточки решений: студент рассказывает о реальной проблеме, процессе и улучшениях, а не делает рекламу.",
         size=14, color=MUTED)
add_footer(s, 11)
add_notes(s, "Обе линии — добровольные. Публичность никогда не становится обязанностью студента.")

# ---------- Слайд 12: оценка пилота ----------
s = new_slide()
add_title(s, "Как оцениваем пилот: три стороны, без KPI-обещаний", "РЕЗУЛЬТАТ ЭКСПЕРИМЕНТА")
cols = [
    ("Образовательная", ACCENT, ["работающие MVP и соответствие темам программы", "студент объясняет решения, тестирует, чинит", "качество процесса и обсуждений — качественными наблюдениями", "обратная связь студентов и преподавателя"]),
    ("Инфраструктурная", GREEN, ["какие повторяющиеся задачи реально обнаружились", "какие сценарии созданы и использовались", "что осталось ручным — честный список", "повторяем ли сценарий без личной памяти преподавателя"]),
    ("Организационная", WARN, ["готовность поддержать следующий этап", "реальный объём ресурсов", "соответствие политике данных и безопасности", "готовность других преподавателей пробовать модель"]),
]
x = Inches(0.6)
for h, color, pts in cols:
    card(s, x, Inches(1.55), Inches(3.9), Inches(4.3))
    add_text(s, x + Inches(0.25), Inches(1.75), Inches(3.4), Inches(0.5), h, size=16, bold=True, color=color)
    add_text(s, x + Inches(0.25), Inches(2.35), Inches(3.4), Inches(3.3),
             [{"text": p, "size": 13, "bullet": True, "space_after": 8} for p in pts])
    x += Inches(4.1)
add_text(s, Inches(0.6), Inches(6.1), Inches(12.1), Inches(0.7),
         [{"text": "KPI не навязываем до базового измерения. Экономия времени, рост успеваемости и маркетинговая конверсия — гипотезы до фактов.", "size": 15, "bold": True, "color": WARN}])
add_footer(s, 12)
add_notes(s, "Сначала факты и примеры, потом — если нужно — числа. Инфраструктурная сторона считается отдельно от успеваемости студентов.")

# ---------- Слайд 13: путь к сети ----------
s = new_slide()
add_title(s, "Пилот → сеть: что обсуждаем с управляющим офисом", "ПУТЬ РАЗВИТИЯ")
add_text(s, Inches(0.6), Inches(1.5), Inches(12.1), Inches(4.4),
         [{"text": "Спонсор/куратор пилота со стороны филиала и управляющего офиса.", "size": 16, "bullet": True, "space_after": 9},
          {"text": "Официальное разрешение провести эксперимент в обозначенных границах (один курс, одна площадка).", "size": 16, "bullet": True, "space_after": 9},
          {"text": "Доступы: аудитория, расписание, учебное оборудование, организационная поддержка.", "size": 16, "bullet": True, "space_after": 9},
          {"text": "Рабочее время на проектирование и развитие инфраструктуры.", "size": 16, "bullet": True, "space_after": 9},
          {"text": "Бюджет/лимит на сервер, AI-подписки и сервисы — когда станет ясен минимальный набор.", "size": 16, "bullet": True, "space_after": 9},
          {"text": "Технический контакт по информационной безопасности, почте, данным и допустимым интеграциям.", "size": 16, "bullet": True, "space_after": 9},
          {"text": "Правила бренда TOP-1 в студенческих материалах и предварительное обсуждение прав на компоненты.", "size": 16, "bullet": True}])
add_text(s, Inches(0.6), Inches(6.15), Inches(12.1), Inches(0.7),
         "Это не список закупок. Сначала — интерес, владелец решения и процедура обращения; потом — конкретный минимум и бюджет.",
         size=15, bold=True, color=WARN)
add_footer(s, 13)
add_notes(s, "Пункты обсуждаемые, не обязательные. Первый вопрос не «сколько стоит», а «кто владелец решения и какая процедура».")

# ---------- Слайд 14: просьба ----------
s = new_slide()
add_title(s, "Просьба и следующий шаг", "ЧТО ПРЕДЛАГАЮ")
add_text(s, Inches(0.6), Inches(1.55), Inches(12.1), Inches(2.8),
         [{"text": "1. Разрешение провести пилот МДК 01.03 в ограниченных границах: один курс, одна площадка.", "size": 18, "bullet": True, "space_after": 12},
          {"text": "2. Помощь в выходе на управляющий офис: переслать краткий brief (16) и назначить разговор о пилоте, ресурсах и дальнейшей модели.", "size": 18, "bullet": True, "space_after": 12},
          {"text": "3. Закрыть условия старта: группа и расписание, стек, формы контроля, контакт по данным (короткий список — документ 10).", "size": 18, "bullet": True}])
box = card(s, Inches(0.6), Inches(4.55), Inches(12.1), Inches(1.9), line_color=LINE, fill=ACCENT_SOFT)
add_text(s, Inches(1.0), Inches(4.8), Inches(11.3), Inches(1.5),
         [{"text": "Я не прошу утверждать всё сразу:", "size": 15, "bold": True, "color": ACCENT, "space_after": 6},
          {"text": "два шага — разрешение на пилот и помощь в разговоре с управляющим офисом. План тематической части — 134 часа; тематические и практические точки отражены, допустимость обновления технологических средств требует согласования. Результат и опыт проверим на пилоте.", "size": 17, "color": INK}])
add_footer(s, 14)
add_notes(s, "Финальная просьба: не «утвердить всё», а два конкретных шага. Дальше — рабочая встреча по условиям.")

# ---------- Слайд 15: запасной — безопасность ----------
s = new_slide()
add_title(s, "Безопасность и равные условия", "ЗАПАСНОЙ СЛАЙД · ОРГАНИЗАЦИЯ")
cols = [
    ("Возраст и аккаунты", ["возрастные правила AI-сервисов проверяем до старта: пороги разные — от 13 с согласием родителя до строго 18+", "индивидуальные аккаунты под управлением Академии (не общий логин)"]),
    ("Данные и секреты", ["демонстрационные данные вместо персональных", "ключи, токены, пароли — никогда в код, промпты и репозитории", "раскрытие использования ИИ — норма"]),
    ("Равное участие", ["нет телефона — устройства Академии, парная работа, эмулятор", "нет подписки — бесплатные уровни", "нет интернета/ИИ — заготовки и задачи без агента: занятие не отменяется"]),
]
x = Inches(0.6)
for h, pts in cols:
    card(s, x, Inches(1.55), Inches(3.9), Inches(4.6))
    add_text(s, x + Inches(0.25), Inches(1.75), Inches(3.4), Inches(0.5), h, size=16, bold=True, color=ACCENT)
    add_text(s, x + Inches(0.25), Inches(2.35), Inches(3.4), Inches(3.6),
             [{"text": p, "size": 13, "bullet": True, "space_after": 8} for p in pts])
    x += Inches(4.1)
add_footer(s, 15)
add_notes(s, "Мы не предполагаем, что у каждого есть платный сервис или личный телефон. Показывать по запросу.")

# ---------- Слайд 16: запасной — исследования ----------
s = new_slide()
add_title(s, "Что показывают исследования", "ЗАПАСНОЙ СЛАЙД · ПРОВЕРЕНО 18.12.2026")
items = [
    ("Albadarin et al., 15.12.2026 · 152 студента", "ИИ помогает в отладке сразу, но через 7 недель контрольная группа лучше удержала навыки → уменьшаем подсказки."),
    ("Wu & Lee, 01.12.2026 · RCT, 106 студентов", "Помощник, привязанный к программе курса, отвечает точнее: 7% vs 38% конструкций «вне программы» → привязываем помощника к теме."),
    ("Noraset et al., 2026 · 42 участника", "Направляющий ассистент (подсказки без решений) лучше свободного чата → ступени помощи."),
    ("Lai et al., 03.09.2026 · смешанный результат", "AI-отладка не дала преимущества; группа сравнения лучше сдала экзамены → оцениваем продукт и понимание отдельно."),
    ("Мета-анализ (препринт arXiv), 2026 · 23 исследования", "Продуктивность с ИИ значимо выше (g=0.33), обучение — нет (g=0.14, не значимо) → быстрый результат ≠ понимание."),
]
y = Inches(1.45)
for h, t in items:
    add_text(s, Inches(0.6), y, Inches(12.1), Inches(1.0),
             [{"text": h, "size": 14, "bold": True, "color": ACCENT, "space_after": 1},
              {"text": t, "size": 13, "color": INK}])
    y += Inches(1.04)
add_footer(s, 16)
add_notes(s, "Документации вендоров — про их инструменты, а не одобрение методики. Часть результатов смешанная, часть источников — препринты; перенос на Академию — гипотеза пилота.")

out = "/home/user/biznes/top1/mobile-app-course/PRESENTATION_FOR_DIRECTOR.pptx"
prs.save(out)
print(f"Saved {out}, slides: {len(prs.slides._sldIdLst)}")
