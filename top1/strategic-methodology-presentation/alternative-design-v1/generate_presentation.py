#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генерация альтернативной презентации: PNG -> PPTX + PDF + контактный лист + авто-QA.

Запуск: python3 generate_presentation.py
"""
import os
import sys
import json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from ad1_style import W, H, font, wrap, text_block_h, FONTS_DIR          # noqa: E402
from ad1_render import render_slide, build_pptx, build_pdf, build_montage  # noqa: E402
from ad1_slides1 import SLIDES_1                                          # noqa: E402
from ad1_slides2 import SLIDES_2                                          # noqa: E402

SLIDES = SLIDES_1 + SLIDES_2
TOTAL = len(SLIDES)
RENDERS = os.path.join(HERE, 'renders')

# ---------------------------------------------------------------- подготовка
def _fits_one_line(p, size):
    lines = wrap(p['text'], p['weight'], int(size * 2), p['w'], p['spc'] * 2)
    return len(lines) == 1


def _fits_box(p, size):
    size_px = int(size * 2)
    for ln in str(p['text']).split('\n'):
        wpx = font(p['weight'], size_px).getlength(ln) + p['spc'] * 2 * max(len(ln) - 1, 0)
        if wpx > p['w'] + 3:
            return False
    return True


def autofit():
    """Ужать слишком широкий/многострочный текст до границ бокса (без изменения макета)."""
    changed = 0
    for m in SLIDES:
        for p in m['body']:
            if p['k'] != 'text':
                continue
            if not p.get('wrap'):
                while p['size'] > 15 and not _fits_box(p, p['size']):
                    p['size'] -= 1
                    changed += 1
            elif p['size'] >= 32 and '\n' not in p['text']:
                while p['size'] > 32 and not _fits_one_line(p, p['size']):
                    p['size'] -= 1
                    changed += 1
    return changed


def prepare():
    keys = set()
    for i, m in enumerate(SLIDES):
        assert m['key'] not in keys, 'дубликат ключа ' + m['key']
        keys.add(m['key'])
        m['_idx'] = i
    print('autofit: ужато размеров:', autofit())
    return keys


# ---------------------------------------------------------------- авто-QA
from ad1_style import WEIGHTS as _WEIGHTS
_CMAPS = {}


def _cmap(weight):
    if weight not in _CMAPS:
        from fontTools.ttLib import TTFont
        _CMAPS[weight] = TTFont(os.path.join(FONTS_DIR, _WEIGHTS[weight][0])).getBestCmap()
    return _CMAPS[weight]


def iter_text_prims(m):
    for p in m['body']:
        if p['k'] == 'text':
            yield p


def qa(keys):
    rep = {'errors': [], 'warnings': [], 'stats': {}}
    sizes, comps, seq = [], [], []
    for m in SLIDES:
        comps.append(m.get('comp', '?'))
        #1. заметки
        notes = m.get('notes', '')
        if len(notes) < 80:
            rep['errors'].append('%s: заметки докладчика отсутствуют или слишком коротки' % m['key'])
        #2. примитивы в границах холста
        for p in m['body'] + (['chrome'] and []):
            pass
        prims = list(m['body'])
        for p in prims:
            k = p['k']
            if k in ('rect', 'ellipse', 'btn', 'text'):
                x, y, w, h = p['x'], p['y'], p['w'], p['h']
            elif k in ('poly', 'line'):
                xs = [q[0] for q in p['pts']]; ys = [q[1] for q in p['pts']]
                x, y, w, h = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
            else:
                continue
            if x < -2 or y < -2 or x + w > W + 2 or y + h > H + 2:
                rep['errors'].append('%s: примитив %s вне холста (%.0f,%.0f,%.0f,%.0f)'
                                     % (m['key'], k, x, y, w, h))
        #3. текст: размеры, переполнение строк, нижняя граница
        for p in iter_text_prims(m):
            sizes.append(p['size'])
            if p['size'] < 15:
                rep['errors'].append('%s: шрифт %spt ниже минимума15' % (m['key'], p['size']))
            if p['size'] > 42:
                # разрешено: декоративный глиф модуля на разделителе (72)
                if not (p['text'] in ('A', 'B', 'П') and p['size'] == 72):
                    rep['warnings'].append('%s: шрифт %spt >42 ("%s")'
                                           % (m['key'], p['size'], p['text'][:30]))
            size_px = int(round(p['size'] * 2))
            if p.get('wrap'):
                lines = wrap(p['text'], p['weight'], size_px, p['w'], p['spc'] * 2)
                # подсказка о высоте
                bh = text_block_h(lines, size_px, p['ls'])
                if bh > p['h'] * 1.9 and p['h'] > 40:
                    rep['warnings'].append('%s: текст выше бокса (%.0f>%.0f): "%s"'
                                           % (m['key'], bh, p['h'], p['text'][:34]))
            else:
                for ln in str(p['text']).split('\n'):
                    wpx = font(p['weight'], size_px).getlength(ln) + p['spc'] * 2 * max(len(ln) - 1, 0)
                    if wpx > p['w'] + 3:
                        rep['warnings'].append('%s: строка шире бокса (%.0f>%.0f): "%s"'
                                               % (m['key'], wpx, p['w'], ln[:40]))
            # нижний предел (чтобы не залезать под навигацию)
            lines = (wrap(p['text'], p['weight'], size_px, p['w'], p['spc'] * 2)
                     if p.get('wrap') else str(p['text']).split('\n'))
            bh = text_block_h(lines, size_px, p['ls'])
            if p['va'] == 't':
                top = p['y']
            elif p['va'] == 'm':
                top = p['y'] + (p['h'] - bh) / 2
            else:
                top = p['y'] + p['h'] - bh
            if top + bh > H - 92:
                rep['warnings'].append('%s: текст опускается под навигацию (низ %.0f): "%s"'
                                       % (m['key'], top + bh, p['text'][:34]))
            if top < 8:
                rep['warnings'].append('%s: текст выше верхней границы: "%s"'
                                       % (m['key'], p['text'][:34]))
            # глифы
            for ch in set(str(p['text'])):
                if ch in ('\n', ' '):
                    continue
                if ord(ch) not in _cmap(p['weight']):
                    rep['errors'].append('%s: глиф %r отсутствует в шрифте %s'
                                         % (m['key'], ch, p['weight']))
        #4. кнопки -> существующие цели
        allp = list(m['body'])
        if m.get('chrome', True):
            from ad1_render import chrome
            allp += chrome(m, m['_idx'], TOTAL)
        for p in allp:
            if p['k'] == 'btn' and p['target'] not in keys:
                rep['errors'].append('%s: кнопка ведёт на несуществующий слайд %s'
                                     % (m['key'], p['target']))
    #5. разнообразие композиций
    rep['stats']['compositions'] = len(set(comps))
    rep['stats']['slides'] = TOTAL
    run = 1
    for i in range(1, len(comps)):
        if comps[i] == comps[i - 1]:
            run += 1
            if run > 2:
                rep['errors'].append('подряд %d слайдов с композицией %s' % (run, comps[i]))
        else:
            run = 1
    rep['stats']['font_sizes'] = {'min': min(sizes), 'max': max(sizes)}
    #6. модули
    mods = [m['module'] for m in SLIDES]
    rep['stats']['modules'] = {x: mods.count(x) for x in sorted(set(mods))}
    return rep


def pptx_check(path):
    from pptx import Presentation
    prs = Presentation(path)
    rep = {'slides': len(prs.slides), 'no_notes': [], 'runs': 0, 'min_pt': 999, 'max_pt': 0}
    for i, s in enumerate(prs.slides, 1):
        notes = s.notes_slide.notes_text_frame.text.strip()
        if len(notes) < 80:
            rep['no_notes'].append(i)
        for sh in s.shapes:
            if sh.has_text_frame:
                for para in sh.text_frame.paragraphs:
                    for r in para.runs:
                        rep['runs'] += 1
                        if r.font.size:
                            pt = r.font.size.pt
                            rep['min_pt'] = min(rep['min_pt'], pt)
                            rep['max_pt'] = max(rep['max_pt'], pt)
    return rep


def main():
    keys = prepare()
    os.makedirs(RENDERS, exist_ok=True)

    # PNG
    images = []
    for m in SLIDES:
        img = render_slide(m, TOTAL)
        images.append(img)
        img.save(os.path.join(RENDERS, 'slide_%02d_%s.png' % (m['_idx'] + 1, m['key'])))
    print('PNG: %d слайдов -> renders/' % len(images))

    # PPTX
    pptx_path = os.path.join(HERE, 'PRESENTATION.pptx')
    build_pptx(SLIDES, pptx_path, TOTAL)
    print('PPTX:', pptx_path)

    # PDF
    pdf_path = os.path.join(HERE, 'PRESENTATION.pdf')
    build_pdf(images, pdf_path)
    print('PDF:', pdf_path)

    # MONTAGE
    mon_path = os.path.join(HERE, 'MONTAGE.png')
    build_montage(images, [m['key'] for m in SLIDES], mon_path)
    print('MONTAGE:', mon_path)

    # QA
    rep = qa(keys)
    rep['stats']['pptx'] = pptx_check(pptx_path)
    with open(os.path.join(HERE, 'qa_auto.json'), 'w', encoding='utf-8') as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    print('\n=== АВТО-QA ===')
    print('слайдов:', rep['stats']['slides'],
          '| композиций:', rep['stats']['compositions'],
          '| шрифт pt:', rep['stats']['font_sizes'],
          '| модули:', rep['stats']['modules'])
    print('PPTX:', rep['stats']['pptx'])
    print('ошибок:', len(rep['errors']), '| предупреждений:', len(rep['warnings']))
    for e in rep['errors']:
        print('  [ОШИБКА]', e)
    for w in rep['warnings'][:40]:
        print('  [WARN]', w)
    if len(rep['warnings']) > 40:
        print('  ... ещё', len(rep['warnings']) - 40, 'предупреждений в qa_auto.json')


if __name__ == '__main__':
    main()
