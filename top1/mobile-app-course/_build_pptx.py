#!/usr/bin/env python3
"""Сборка PRESENTATION_FOR_DIRECTOR.pptx (15 слайдов, светлый спокойный стиль)."""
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


def new_slide():
    s = prs.slides.add_slide(BLANK)
    add_bg(s)
    return s


# ---------- Слайд 1: титул ----------
s = new_slide()
band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(2.1))
band.fill.solid()
band.fill.fore_color.rgb = ACCENT
band.line.fill.background()
band.shadow.inherit = False
add_text(s, Inches(0.8), Inches(0.55), Inches(11.8), Inches(1.4),
         [{"text": "Мобильная разработка с ИИ", "size": 40, "bold": True, "color": WHITE, "space_after": 4},
          {"text": "курс на 134 часа", "size": 24, "color": RGBColor(0xD7, 0xE7, 0xF5)}])
add_text(s, Inches(0.8), Inches(2.7), Inches(11.8), Inches(2.4),
         [{"text": "МДК 01.03 «Разработка мобильных приложений»", "size": 22, "bold": True, "color": INK, "space_after": 10},
          {"text": "Предложение директору Академии ТОП-1", "size": 18, "color": MUTED, "space_after": 10},
          {"text": "Программа и 134 часа сохранены полностью — меняется способ обучения", "size": 16, "color": ACCENT, "bold": True}])
add_text(s, Inches(0.8), Inches(6.4), Inches(11.8), Inches(0.5),
         "18 декабря 2026 · подготовил Тагир, педагог и проектировщик образовательных практик с ИИ",
         size=13, color=MUTED)
add_notes(s, "Здравствуйте. Я подготовил предложение по курсу мобильной разработки. Главное: исходная программа и её 134 часа сохраняются — меняется способ, как студенты их проходят.")

# ---------- Слайд 2: тезис ----------
s = new_slide()
add_title(s, "Предложение в одном абзаце", "СУТЬ")
card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.5), Inches(12.1), Inches(3.6))
card.fill.solid()
card.fill.fore_color.rgb = WHITE
card.line.color.rgb = LINE
card.shadow.inherit = False
add_text(s, Inches(1.0), Inches(1.85), Inches(11.3), Inches(3.0),
         [{"text": "Программа и обязательные темы сохраняются. Меняется способ обучения: студент проходит её, создавая собственное мобильное приложение.", "size": 19, "color": INK, "space_after": 12},
          {"text": "Каждая тема — инструмент для следующего шага проекта. ИИ помогает исследовать, проектировать, писать и проверять, но студент остаётся автором: он принимает решения, запускает приложение и объясняет, как оно устроено.", "size": 19, "color": INK}],
         line_spacing=1.15)
add_text(s, Inches(0.6), Inches(5.4), Inches(12.1), Inches(1.2),
         [{"text": "Это не свободный проект вместо программы и не курс промптов — это те же темы через единый практический контекст.", "size": 16, "color": ACCENT, "bold": True}])
add_footer(s, 2)
add_notes(s, "Это не свободный проект вместо программы и не курс промптов. Это те же темы через единый практический контекст.")

# ---------- Слайд 3: два результата ----------
s = new_slide()
add_title(s, "Два обязательных результата", "ЧТО ПОЛУЧИТ СТУДЕНТ")
chip(s, Inches(0.6), Inches(1.55), Inches(5.9), Inches(0.5), "1. ПРОДУКТ", fill=ACCENT, color=WHITE, size=16)
add_text(s, Inches(0.6), Inches(2.2), Inches(5.9), Inches(1.8),
         [{"text": "Работающий учебный MVP приложения: проверяемый результат на Android и веб; iOS — при наличии устройства или среды; на реальной задаче пользователя.", "size": 16, "bullet": True}])
chip(s, Inches(6.85), Inches(1.55), Inches(5.85), Inches(0.5), "2. ПОНИМАНИЕ", fill=GREEN, color=WHITE, size=16)
add_text(s, Inches(6.85), Inches(2.2), Inches(5.85), Inches(2.0),
         [{"text": "Объясняет ключевые части и структуру.", "size": 16, "bullet": True},
          {"text": "Проверяет работу, находит ошибки.", "size": 16, "bullet": True},
          {"text": "Выполняет небольшое изменение или диагностику.", "size": 16, "bullet": True},
          {"text": "Защищает свои решения.", "size": 16, "bullet": True}])
box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(4.7), Inches(12.1), Inches(1.6))
box.fill.solid()
box.fill.fore_color.rgb = RGBColor(0xFD, 0xF4, 0xE7)
box.line.color.rgb = RGBColor(0xE8, 0xD5, 0xB5)
box.shadow.inherit = False
add_text(s, Inches(1.0), Inches(4.9), Inches(11.3), Inches(1.3),
         [{"text": "Чего НЕ обещаем:", "size": 15, "bold": True, "color": WARN, "space_after": 4},
          {"text": "коммерческое production-приложение · публикацию в магазинах для каждого · профессиональный уровень за 134 часа · 100% результат у всех.", "size": 15, "color": INK}])
add_footer(s, 3)
add_notes(s, "Красивое приложение без понимания не считается результатом — это отдельная ось оценки.")

# ---------- Слайд 4: два цикла ----------
s = new_slide()
add_title(s, "Как устроено обучение: два цикла", "МЕТОДОЛОГИЯ")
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
          {"text": "Отличие от «просто PBL»: темы программы проходят последовательно и проверяются по отдельности — проект их не заменяет.", "size": 16, "bullet": True}])
add_footer(s, 4)
add_notes(s, "Обычный PBL даёт проект и надежду на усвоение. Здесь каждая тема программы проходит отдельно и проверяется индивидуально — проект служит контекстом, а не заменой программы.")

# ---------- Слайд 5: проект ----------
s = new_slide()
add_title(s, "Сквозной проект: своя тема — единый минимум", "ПРОЕКТ")
add_text(s, Inches(0.6), Inches(1.5), Inches(6.1), Inches(0.4), "Каждый выбирает тему:", size=15, bold=True, color=ACCENT)
themes = ["планировщик учебных задач", "трекер привычки или тренировки", "каталог мест/книг с поиском",
          "приложение события", "помощник подготовки к экзамену", "приложение небольшого сообщества"]
add_text(s, Inches(0.6), Inches(1.95), Inches(6.1), Inches(3.0),
         [{"text": t, "size": 15, "bullet": True} for t in themes])
add_text(s, Inches(0.6), Inches(4.9), Inches(6.1), Inches(1.4),
         [{"text": "Ограничения первой версии: без медицинских, финансовых и платёжных данных — только демонстрационные.", "size": 14, "color": MUTED}])
add_text(s, Inches(7.0), Inches(1.5), Inches(5.7), Inches(0.4), "Единый минимум у всех (из программы):", size=15, bold=True, color=GREEN)
minim = ["платформы и типы приложений", "среда и терминал", "структура проекта", "язык и чтение кода",
         "интерфейс и события", "списки и хранение данных", "графика и медиа", "модули и навигация",
         "передача данных", "тестирование и отладка", "оптимизация и защита"]
add_text(s, Inches(7.0), Inches(1.95), Inches(5.7), Inches(4.4),
         [{"text": t, "size": 14, "bullet": True, "space_after": 3} for t in minim])
add_footer(s, 5)
add_notes(s, "Единый минимум — это ровно то, что есть в исходной программе. Ничего сверх не добавляем.")

# ---------- Слайд 6: часы (таблица) ----------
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
            run.font.size = Pt(15 if i else 15)
            run.font.name = "Calibri"
            run.font.bold = hl or i == 0
            run.font.color.rgb = WHITE if i == 0 else (ACCENT if i == 4 else INK)
        cell.fill.solid()
        cell.fill.fore_color.rgb = ACCENT if i == 0 else (ACCENT_SOFT if i == 4 else WHITE)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
add_text(s, Inches(0.6), Inches(5.7), Inches(12.1), Inches(1.1),
         [{"text": "Проверено построчно по файлу МДК 01.03.docx: 36 + 98 = 134. Единственная неоднозначность исходника — 6 часов консультации и экзамена: вопрос методисту, входят ли они в общий объём.", "size": 15, "color": INK}])
add_footer(s, 6)
add_notes(s, "Проверено по файлу МДК 01.03.docx напрямую. Единственная неоднозначность исходника — эти 6 часов; прошу уточнить.")

# ---------- Слайд 7: типовое занятие ----------
s = new_slide()
add_title(s, "Что студент делает на занятих", "ПОВТОРЯЕМЫЙ ЦИКЛ")
seq = ["Задача\nпользователя", "Схема\nу доски", "Объяснение\nтемы", "Практика\nс ИИ",
       "Запуск\nна устройстве", "Проверка\nи факт", "Объяснение\nстудентом", "Следующий\nвопрос"]
x = Inches(0.6)
w = Inches(1.44)
for i, t in enumerate(seq):
    chip(s, x, Inches(1.8), w, Inches(1.0), t, size=10)
    if i < len(seq) - 1:
        add_text(s, x + w, Inches(2.1), Inches(0.13), Inches(0.5), "→", size=14, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    x += Inches(1.57)
add_text(s, Inches(0.6), Inches(3.3), Inches(12.1), Inches(3.2),
         [{"text": "Каждое существенное изменение кода заканчивается запуском и проверкой — не «агент сказал, что готово».", "size": 17, "bullet": True},
          {"text": "Практика — только над ограниченной задачей по критериям; крупные задачи делятся на шаги.", "size": 17, "bullet": True},
          {"text": "Домашнее задание: «выполни шаг проекта и зафиксируй проверку», а не «попроси ИИ сделать приложение».", "size": 17, "bullet": True},
          {"text": "Этот цикл повторяется 23 раза — по разу на каждую строку программы.", "size": 17, "bold": True, "color": ACCENT}])
add_footer(s, 7)
add_notes(s, "Этот цикл повторяется 23 раза — по разу на каждую строку программы из рабочей программы.")

# ---------- Слайд 8: стек ----------
s = new_slide()
add_title(s, "Выбор стека: одна основная линия", "ТЕХНОЛОГИИ")
left = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.5), Inches(7.6), Inches(3.3))
left.fill.solid(); left.fill.fore_color.rgb = WHITE; left.line.color.rgb = ACCENT; left.line.width = Pt(1.5); left.shadow.inherit = False
add_text(s, Inches(0.9), Inches(1.7), Inches(7.0), Inches(3.0),
         [{"text": "Рекомендация: Expo + React Native + TypeScript + AI-агент", "size": 17, "bold": True, "color": ACCENT, "space_after": 8},
          {"text": "один проект: Android и веб — результат; iOS — при наличии среды", "size": 15, "bullet": True},
          {"text": "быстрый первый запуск: настройка ~20 минут, проверка на телефоне (Expo Go, бесплатно)", "size": 15, "bullet": True},
          {"text": "официальный учебный маршрут работы с AI-агентом", "size": 15, "bullet": True}])
right = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.5), Inches(1.5), Inches(4.2), Inches(3.3))
right.fill.solid(); right.fill.fore_color.rgb = WHITE; right.line.color.rgb = LINE; right.shadow.inherit = False
add_text(s, Inches(8.8), Inches(1.7), Inches(3.6), Inches(3.0),
         [{"text": "Альтернатива: Kotlin + Jetpack Compose", "size": 15, "bold": True, "color": INK, "space_after": 8},
          {"text": "если Академия требует нативный Android и/или Java/Kotlin как результат", "size": 13, "color": MUTED, "bullet": True},
          {"text": "два стека параллельно не преподаём", "size": 13, "color": MUTED, "bullet": True}])
box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(5.1), Inches(12.1), Inches(1.5))
box.fill.solid(); box.fill.fore_color.rgb = RGBColor(0xFD, 0xF4, 0xE7); box.line.color.rgb = RGBColor(0xE8, 0xD5, 0xB5); box.shadow.inherit = False
add_text(s, Inches(1.0), Inches(5.3), Inches(11.3), Inches(1.2),
         [{"text": "Честно: программа называет Java, Objective-C, JDK, Android Studio, WebView, Phonegap. Все тематические и практические точки отражены; предлагается обновление технологических средств при сохранении учебного назначения; допустимость замены требует согласования с методической комиссией (карта соответствия — отдельный документ).", "size": 15, "color": INK}])
add_footer(s, 8)
add_notes(s, "Гипотеза «Expo» проверена по актуальной документации Google и Expo 18 декабря 2026. Условия переключения на Kotlin зафиксированы в концепции.")

# ---------- Слайд 9: роль ИИ ----------
s = new_slide()
add_title(s, "Роль ИИ: цикл без «сделай всё»", "AI-WORKFLOW")
steps = ["1. Задача\nи контекст", "2. Критерии\nготовности", "3. План\nагента", "4. Проверка\nчеловеком",
         "5. Ограниченное\nизменение", "6. Запуск", "7. Тесты", "8. Объяснение", "9. Фиксация\nи вопрос"]
x = Inches(0.45)
w = Inches(1.36)
for i, t in enumerate(steps):
    hl = (i == 3)
    chip(s, x, Inches(1.7), w, Inches(1.1), t,
         fill=RGBColor(0xFD, 0xF4, 0xE7) if hl else ACCENT_SOFT,
         color=WARN if hl else ACCENT, size=10)
    x += Inches(1.42)
add_text(s, Inches(0.6), Inches(3.15), Inches(12.1), Inches(0.4),
         "Ступени помощи: вопрос/подсказка → пример → ограниченная генерация кода (записывается в карточку решений)",
         size=15, bold=True, color=INK)
add_text(s, Inches(0.6), Inches(3.75), Inches(12.1), Inches(2.8),
         [{"text": "Запрещено: «сделай всё приложение» и сдача без разбора.", "size": 16, "bullet": True, "color": WARN},
          {"text": "ИИ не принимает решений об оценке и качестве обучения — это преподаватель.", "size": 16, "bullet": True},
          {"text": "Каждый студент ведёт короткую карточку: что поручил → что предложил → что принял/отверг → как проверил.", "size": 16, "bullet": True},
          {"text": "Использование ИИ скрывать не нужно — оно раскрывается на защите.", "size": 16, "bullet": True}])
add_footer(s, 9)
add_notes(s, "Правило из исследований: направляющие подсказки работают лучше свободной выдачи решений — поэтому агент сначала даёт план, а не результат.")

# ---------- Слайд 10: контроль ----------
s = new_slide()
add_title(s, "Проверка понимания: 5 контрольных точек", "КОНТРОЛЬ")
kp = [("КП1", "среда и выбор\nплатформы"), ("КП2", "структура и\nчтение кода"), ("КП3", "экраны\nи события"),
      ("КП4", "списки, данные,\nнавигация"), ("КП5", "тесты, дефект,\nоптимизация")]
x = Inches(0.6)
for i, (k, d) in enumerate(kp):
    c = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.7), Inches(2.15), Inches(1.7))
    c.fill.solid(); c.fill.fore_color.rgb = WHITE; c.line.color.rgb = ACCENT; c.line.width = Pt(1.25); c.shadow.inherit = False
    tf = c.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = k; r.font.size = Pt(18); r.font.bold = True; r.font.color.rgb = ACCENT; r.font.name = "Calibri"
    p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run(); r2.text = d; r2.font.size = Pt(12); r2.font.color.rgb = INK; r2.font.name = "Calibri"
    if i < len(kp) - 1:
        add_text(s, x + Inches(2.15), Inches(2.3), Inches(0.32), Inches(0.5), "→", size=16, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    x += Inches(2.47)
add_text(s, Inches(0.6), Inches(3.75), Inches(12.1), Inches(0.4),
         "→ Консультация (4 ч.) → Экзамен-защита (2 ч.)", size=16, bold=True, color=GREEN)
add_text(s, Inches(0.6), Inches(4.35), Inches(12.1), Inches(2.2),
         [{"text": "Точки идут сразу за практическими работами №32–44 — привязаны к часам программы.", "size": 16, "bullet": True},
          {"text": "На каждой точке — индивидуальное задание или устная проверка, а не «группа сделала».", "size": 16, "bullet": True},
          {"text": "На защите: демонстрация, объяснение выбранного фрагмента кода, разбор тестов и дефекта, вклад ИИ, индивидуальное изменение или диагностика.", "size": 16, "bullet": True}])
add_footer(s, 10)
add_notes(s, "Контрольные точки идут сразу за практическими работами №32–44, то есть привязаны к часам программы.")

# ---------- Слайд 11: оценивание ----------
s = new_slide()
add_title(s, "Оценивание: продукт и понимание — отдельно", "ОЦЕНКА")
chip(s, Inches(0.6), Inches(1.55), Inches(6.0), Inches(0.5), "ОСЬ A · КАЧЕСТВО ПРОДУКТА", fill=ACCENT, color=WHITE, size=14)
add_text(s, Inches(0.6), Inches(2.2), Inches(6.0), Inches(2.4),
         [{"text": "работает MVP", "size": 15, "bullet": True},
          {"text": "соответствие требованиям паспорта", "size": 15, "bullet": True},
          {"text": "структура и читаемость кода", "size": 15, "bullet": True},
          {"text": "тесты и найденный дефект", "size": 15, "bullet": True},
          {"text": "зафиксированная оптимизация", "size": 15, "bullet": True}])
chip(s, Inches(6.9), Inches(1.55), Inches(5.8), Inches(0.5), "ОСЬ B · ПОНИМАНИЕ СТУДЕНТА", fill=GREEN, color=WHITE, size=14)
add_text(s, Inches(6.9), Inches(2.2), Inches(5.8), Inches(2.4),
         [{"text": "объяснение структуры и кода", "size": 15, "bullet": True},
          {"text": "обоснование решений", "size": 15, "bullet": True},
          {"text": "индивидуальное изменение/диагностика", "size": 15, "bullet": True},
          {"text": "тестирование как мышление", "size": 15, "bullet": True},
          {"text": "честный вклад ИИ и рефлексия", "size": 15, "bullet": True}])
box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(4.85), Inches(12.1), Inches(1.7))
box.fill.solid(); box.fill.fore_color.rgb = WHITE; box.line.color.rgb = LINE; box.shadow.inherit = False
add_text(s, Inches(1.0), Inches(5.05), Inches(11.3), Inches(1.4),
         [{"text": "ИИ не оценивает · «детекторы ИИ» не используются · провал оси B не спасает хороший продукт · официальные баллы и веса — по регламенту Академии (в исходной программе их нет — ничего не выдумываем).", "size": 15, "color": INK}])
add_footer(s, 11)
add_notes(s, "Это прямой ответ на риск «приложение собрал, а не понимаю».")

# ---------- Слайд 12: исследования ----------
s = new_slide()
add_title(s, "Что показывают исследования", "ДОКАЗАТЕЛЬНАЯ ОСНОВА · ПРОВЕРЕНО 18.12.2026")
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
add_footer(s, 12)
add_notes(s, "Это независимые исследования; документации Google, Expo, OpenAI, Anthropic — про их инструменты, а не одобрение нашей методики. Часть результатов смешанная — мы честно это показываем.")

# ---------- Слайд 13: безопасность ----------
s = new_slide()
add_title(s, "Безопасность и равные условия", "ОРГАНИЗАЦИЯ")
cols = [
    ("Возраст и аккаунты", ["Возрастные правила AI-сервисов проверяем до старта:", "пороги у сервисов разные — от 13 с согласием родителя до строго 18+", "индивидуальные аккаунты под управлением Академии (не общий логин)"]),
    ("Данные и секреты", ["демонстрационные данные вместо персональных", "ключи, токены, пароли — никогда в код, промпты и репозитории", "раскрытие использования ИИ — норма"]),
    ("Равное участие", ["нет телефона — устройства Академии, парная работа, эмулятор", "нет подписки — бесплатные уровни", "нет интернета/ИИ — заготовки и задачи без агента: занятие не отменяется"]),
]
x = Inches(0.6)
for h, pts in cols:
    c = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.55), Inches(3.9), Inches(4.6))
    c.fill.solid(); c.fill.fore_color.rgb = WHITE; c.line.color.rgb = LINE; c.shadow.inherit = False
    add_text(s, x + Inches(0.25), Inches(1.75), Inches(3.4), Inches(0.5), h, size=16, bold=True, color=ACCENT)
    add_text(s, x + Inches(0.25), Inches(2.35), Inches(3.4), Inches(3.6),
             [{"text": p, "size": 13, "bullet": True, "space_after": 8} for p in pts])
    x += Inches(4.1)
add_footer(s, 13)
add_notes(s, "Мы не предполагаем, что у каждого есть платный сервис или личный телефон.")

# ---------- Слайд 14: вопросы ----------
s = new_slide()
add_title(s, "Вопросы, которые нужно решить", "РЕШЕНИЯ ДЛЯ АКАДЕМИИ")
qs = [
    "1. Возраст и размер группы → выбор разрешённых AI-сервисов.",
    "2. Расписание 134 часов: сколько занятий и как считаются 6-часовые блоки.",
    "3. Согласование замены инструментов + полная рабочая программа/паспорт дисциплины.",
    "4. Формы контроля, шкала оценок и длительность защиты (2 ч. экзамена).",
    "5. Куда входят часы консультации (4) и экзамена (2).",
    "6. Что директор считает успешным результатом курса.",
]
add_text(s, Inches(0.6), Inches(1.6), Inches(12.1), Inches(4.2),
         [{"text": q, "size": 17, "space_after": 12} for q in qs])
add_text(s, Inches(0.6), Inches(5.9), Inches(12.1), Inches(0.8),
         "Вопросы 1–3 блокирующие: без них нельзя утвердить расписание и стек.", size=15, bold=True, color=WARN)
add_footer(s, 14)
add_notes(s, "Вопросы 1–3 блокирующие — без них нельзя утвердить план и стек.")

# ---------- Слайд 15: следующий шаг ----------
s = new_slide()
add_title(s, "Следующий шаг", "ЧТО ПРЕДЛАГАЮ")
add_text(s, Inches(0.6), Inches(1.6), Inches(12.1), Inches(2.6),
         [{"text": "Согласовать стек, часы и вопросы 1–5.", "size": 19, "bullet": True, "space_after": 10},
          {"text": "Провести пилотный поток по плану 134 часов с контрольными точками КП1–КП5.", "size": 19, "bullet": True, "space_after": 10},
          {"text": "По итогам пилота — решение о втором потоке и развитии курса.", "size": 19, "bullet": True}])
box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(4.3), Inches(12.1), Inches(2.1))
box.fill.solid(); box.fill.fore_color.rgb = ACCENT_SOFT; box.line.color.rgb = LINE; box.shadow.inherit = False
add_text(s, Inches(1.0), Inches(4.55), Inches(11.3), Inches(1.7),
         [{"text": "Ключевая формула курса:", "size": 15, "bold": True, "color": ACCENT, "space_after": 6},
          {"text": "не «ИИ сделал приложение за студента», а «студент научился организовывать разработку с ИИ, понимать результат и отвечать за его качество».", "size": 18, "color": INK}])
add_footer(s, 15)
add_notes(s, "Ключевая формула: не «ИИ сделал приложение за студента», а «студент научился организовывать разработку с ИИ, понимать результат и отвечать за его качество».")

out = "/home/user/biznes/top1/mobile-app-course/PRESENTATION_FOR_DIRECTOR.pptx"
prs.save(out)
print(f"Saved {out}, slides: {len(prs.slides._sldIdLst)}")
