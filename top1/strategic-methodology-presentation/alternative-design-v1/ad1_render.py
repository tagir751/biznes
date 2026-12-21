# -*- coding: utf-8 -*-
"""ad1_render — два рендера одной модели макета: PIL (PNG/PDF/контактный лист) и python-pptx.

Примитивы из ad1_style рисуются идентично в обоих движках: одинаковые координаты,
одинаковые размеры шрифта (pt), заранее перенесённые по словам строки.
"""
import copy
from PIL import Image, ImageDraw, ImageColor
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

from ad1_style import (W, H, EMU_PER_PX, PT_PER_PX, BG, INK, MILK, LINE, LINE_D,
                       font, pptx_font_name, pptx_font_bold, wrap, text_block_h,
                       MOD_A, MOD_B, MOD_P, rect, tx, line, btn, ellipse, poly)

# =================================================================== навигация
CHIP_MAP = ('Карта', 'toc')
CHIP_A = ('A · Основной маршрут', 'divA')
CHIP_B = ('B · Раскрывающие блоки', 'divB')
CHIP_P = ('Приложение', 'divP')


def _chip_w(label, size_pt=19, spc_pt=0.6):
    f = font('sb', int(size_pt * 2))
    wpx = f.getlength(label) + spc_pt * 2 * (len(label) - 1)
    return int(wpx + 52)


def chrome(model, idx, total):
    """Верхняя и нижняя навигационные полосы + кнопки-чипы. Возвращает список примитивов."""
    prims = []
    module = model.get('module', 'A')
    dark = model.get('bg', BG) in (INK,)
    hair = LINE_D if dark else LINE
    txt = MILK if dark else INK
    txt2 = '#A8A296' if dark else '#5F5B52'
    mod_color = {'A': MOD_A, 'B': MOD_B, 'P': MOD_P}.get(module)
    active = model.get('active')

    # ---- верх
    if module in ('A', 'B', 'P'):
        prims.append(rect(72, 20, 56, 56, fill=mod_color, radius=14))
        prims.append(tx(72, 20, 56, 56, module, size=30, weight='xb', color=BG,
                        align='c', va='m', wrap_on=False))
        prims.append(tx(146, 20, 1200, 56, model.get('topic', ''), size=25,
                        weight='sb', color=txt, va='m', wrap_on=False))
    else:
        prims.append(tx(72, 20, 1200, 56, model.get('topic', 'TOP-1 · альтернативный вариант'),
                        size=21, weight='m', color=txt2, va='m', spc=1.6, wrap_on=False))
    prims.append(tx(1560, 20, 288, 56, '%02d / %02d' % (idx + 1, total),
                    size=22, weight='m', color=txt2, align='r', va='m', wrap_on=False))
    prims.append(line([(72, 96), (1848, 96)], hair, 2))

    # ---- низ
    prims.append(line([(72, 1000), (1848, 1000)], hair, 2))
    x = 72
    for label, target in (CHIP_MAP, CHIP_A, CHIP_B, CHIP_P):
        wch = _chip_w(label)
        is_active = (active == target)
        if is_active:
            fill, lc, tc = (MILK, MILK, INK) if dark else (INK, INK, MILK)
        else:
            fill, lc, tc = None, ('#55524A' if dark else LINE), txt2
        prims.append(rect(x, 1016, wch, 48, fill=fill, line=lc, lw=2, radius=24))
        prims.append(tx(x, 1016, wch, 48, label, size=19, weight='sb', color=tc,
                        align='c', va='m', spc=0.6, wrap_on=False))
        prims.append(btn(x, 1016, wch, 48, '', target, invisible=True))
        x += wch + 14
    return prims


# =================================================================== PIL
def _rgb(c):
    return ImageColor.getrgb(c) if c else None


def _draw_text(img, p):
    d = ImageDraw.Draw(img)
    size_px = max(int(round(p['size'] * PT_PER_PX * 2)), 8)
    weight, color = p['weight'], p['color']
    if p.get('wrap'):
        lines = wrap(p['text'], weight, size_px, p['w'], p['spc'] * PT_PER_PX * 2)
    else:
        lines = str(p['text']).split('\n')
    interval = size_px * p['ls']
    bh = text_block_h(lines, size_px, p['ls'])
    if p['va'] == 't':
        top = p['y']
    elif p['va'] == 'm':
        top = p['y'] + (p['h'] - bh) / 2
    else:
        top = p['y'] + p['h'] - bh
    f = font(weight, size_px)
    spc_px = p['spc'] * PT_PER_PX * 2
    for i, ln in enumerate(lines):
        y = top + i * interval
        wpx = f.getlength(ln) + spc_px * max(len(ln) - 1, 0)
        if p['align'] == 'c':
            x = p['x'] + (p['w'] - wpx) / 2
        elif p['align'] == 'r':
            x = p['x'] + p['w'] - wpx
        else:
            x = p['x']
        if spc_px > 0.01:
            cx = x
            for ch in ln:
                d.text((cx, y), ch, font=f, fill=_rgb(color))
                cx += f.getlength(ch) + spc_px
        else:
            d.text((x, y), ln, font=f, fill=_rgb(color))
    return lines


def _draw_prim(img, p):
    d = ImageDraw.Draw(img)
    k = p['k']
    if k == 'rect':
        fill, lc = _rgb(p['fill']), _rgb(p['line'])
        if p.get('r'):
            d.rounded_rectangle([p['x'], p['y'], p['x'] + p['w'], p['y'] + p['h']],
                                radius=p['r'], fill=fill, outline=lc, width=p['lw'] or 0)
        else:
            d.rectangle([p['x'], p['y'], p['x'] + p['w'], p['y'] + p['h']],
                        fill=fill, outline=lc, width=p['lw'] or 0)
    elif k == 'ellipse':
        d.ellipse([p['x'], p['y'], p['x'] + p['w'], p['y'] + p['h']],
                  fill=_rgb(p['fill']), outline=_rgb(p['line']), width=p['lw'] or 0)
    elif k == 'poly':
        pts = [tuple(pt) for pt in p['pts']]
        if p['fill']:
            d.polygon(pts, fill=_rgb(p['fill']))
        if p['line'] and p['lw']:
            seq = pts + [pts[0]] if p['close'] else pts
            d.line(seq, fill=_rgb(p['line']), width=p['lw'], joint='curve')
    elif k == 'line':
        color, lw = _rgb(p['color']), max(int(p['lw']), 1)
        if p.get('dash'):
            for seg in dash_list(p['pts']):
                if len(seg) > 1:
                    d.line([tuple(q) for q in seg], fill=color, width=lw, joint='curve')
        else:
            if len(p['pts']) > 1:
                d.line([tuple(q) for q in p['pts']], fill=color, width=lw, joint='curve')
    elif k == 'text':
        _draw_text(img, p)
    elif k == 'btn':
        if p.get('invisible'):
            return
        _draw_button(img, p)


def dash_list(pts):
    from ad1_style import dash_split
    return dash_split(pts)


def _draw_button(img, p):
    d = ImageDraw.Draw(img)
    fill, lc = _rgb(p['fill']), _rgb(p['line'])
    d.rounded_rectangle([p['x'], p['y'], p['x'] + p['w'], p['y'] + p['h']],
                        radius=p['r'], fill=fill, outline=lc, width=2)
    label = (p['label'] + '  ' + p.get('arrow', '')) if p['label'] else ''
    size_px = int(p['size'] * 2)
    f = font(p['weight'], size_px)
    wpx = f.getlength(label)
    x = p['x'] + (p['w'] - wpx) / 2
    d.text((x, p['y'] + p['h'] / 2), label, font=f, fill=_rgb(p['color']), anchor='lm')


def render_slide(model, total):
    img = Image.new('RGB', (W, H), _rgb(model.get('bg', BG)))
    for p in model['body']:
        _draw_prim(img, p)
    if model.get('chrome', True):
        for p in chrome(model, model['_idx'], total):
            _draw_prim(img, p)
    return img


# =================================================================== PPTX
def _emu(px):
    return Emu(int(round(px * EMU_PER_PX)))


def _rgbptx(c):
    return RGBColor.from_string(c.lstrip('#'))


def _ln_set(shape, dash=False, arrow=False):
    ln = shape.line._get_or_add_ln()
    if dash:
        el = ln.makeelement(qn('a:prstDash'), {'val': 'dash'})
        ln.append(el)
    if arrow:
        el = ln.makeelement(qn('a:tailEnd'), {'type': 'triangle', 'w': 'med', 'len': 'med'})
        ln.append(el)


def _text_frame_setup(tf, anchor):
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}[anchor]


def _add_text(slide, p, size_override=None):
    size = size_override or p['size']
    tb = slide.shapes.add_textbox(_emu(p['x']), _emu(p['y']), _emu(p['w']), _emu(p['h']))
    tf = tb.text_frame
    _text_frame_setup(tf, p.get('va', 't'))
    if p.get('wrap'):
        lines = wrap(p['text'], p['weight'], int(size * 2), p['w'], p['spc'] * 2)
    else:
        lines = str(p['text']).split('\n')
    align = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[p['align']]
    for i, ln in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.line_spacing = Pt(round(size * p['ls'], 1))
        para.space_before = Pt(0)
        para.space_after = Pt(0)
        run = para.add_run()
        run.text = ln
        run.font.size = Pt(size)
        run.font.name = pptx_font_name(p['weight'])
        run.font.bold = pptx_font_bold(p['weight'])
        run.font.color.rgb = _rgbptx(p['color'])
        if p.get('spc'):
            run.font._rPr.set('spc', str(int(round(p['spc'] * 100))))
    return tb


def _add_shape(slide, p, click_target=None):
    k = p['k']
    if k in ('rect', 'btn'):
        shp_kind = MSO_SHAPE.ROUNDED_RECTANGLE if p.get('r') else MSO_SHAPE.RECTANGLE
        shp = slide.shapes.add_shape(shp_kind, _emu(p['x']), _emu(p['y']), _emu(p['w']), _emu(p['h']))
        if k == 'btn' and p.get('invisible'):
            shp.fill.background(); shp.line.fill.background(); shp.shadow.inherit = False
            if click_target is not None:
                shp.click_action.target_slide = click_target
            return shp
        if p.get('r'):
            try:
                shp.adjustments[0] = min(p['r'] / min(p['w'], p['h']), 0.5)
            except Exception:
                pass
        if k == 'btn' and p.get('fill'):
            shp.fill.solid(); shp.fill.fore_color.rgb = _rgbptx(p['fill'])
        elif p.get('fill'):
            shp.fill.solid(); shp.fill.fore_color.rgb = _rgbptx(p['fill'])
        else:
            shp.fill.background()
        if p.get('line'):
            shp.line.color.rgb = _rgbptx(p['line']); shp.line.width = Pt(p.get('lw', 2) * PT_PER_PX)
        else:
            shp.line.fill.background()
        shp.shadow.inherit = False
        if k == 'btn':
            tf = shp.text_frame
            _text_frame_setup(tf, 'm')
            para = tf.paragraphs[0]
            para.alignment = PP_ALIGN.CENTER
            label = (p['label'] + '  ' + p.get('arrow', '')) if p['label'] else ''
            run = para.add_run(); run.text = label
            run.font.size = Pt(p['size']); run.font.name = pptx_font_name(p['weight'])
            run.font.bold = pptx_font_bold(p['weight']); run.font.color.rgb = _rgbptx(p['color'])
            if p.get('arrow') and p['label']:
                pass
            if click_target is not None:
                shp.click_action.target_slide = click_target
        return shp
    if k == 'ellipse':
        shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, _emu(p['x']), _emu(p['y']), _emu(p['w']), _emu(p['h']))
        if p['fill']:
            shp.fill.solid(); shp.fill.fore_color.rgb = _rgbptx(p['fill'])
        else:
            shp.fill.background()
        if p['line']:
            shp.line.color.rgb = _rgbptx(p['line']); shp.line.width = Pt(p['lw'] * PT_PER_PX)
        else:
            shp.line.fill.background()
        shp.shadow.inherit = False
        return shp
    if k == 'poly':
        pts = [tuple(q) for q in p['pts']]
        b = slide.shapes.build_freeform(pts[0][0], pts[0][1], scale=EMU_PER_PX)
        b.add_line_segments(pts[1:], close=p.get('close', True))
        shp = b.convert_to_shape()
        if p['fill']:
            shp.fill.solid(); shp.fill.fore_color.rgb = _rgbptx(p['fill'])
        else:
            shp.fill.background()
        if p['line'] and p['lw']:
            shp.line.color.rgb = _rgbptx(p['line']); shp.line.width = Pt(p['lw'] * PT_PER_PX)
        else:
            shp.line.fill.background()
        shp.shadow.inherit = False
        return shp
    if k == 'line':
        pts = [tuple(q) for q in p['pts']]
        b = slide.shapes.build_freeform(pts[0][0], pts[0][1], scale=EMU_PER_PX)
        b.add_line_segments(pts[1:], close=False)
        shp = b.convert_to_shape()
        shp.fill.background()
        shp.line.color.rgb = _rgbptx(p['color']); shp.line.width = Pt(max(p['lw'], 1) * PT_PER_PX)
        shp.shadow.inherit = False
        _ln_set(shp, dash=p.get('dash', False), arrow=False)
        return shp
    if k == 'text':
        return _add_text(slide, p)
    return None


def build_pptx(slides, path, total):
    prs = Presentation()
    prs.slide_width = Emu(W * EMU_PER_PX)
    prs.slide_height = Emu(H * EMU_PER_PX)
    by_key = {}
    for m in slides:
        s = prs.slides.add_slide(prs.slide_layouts[6])
        by_key[m['key']] = (m, s)
    for m in slides:
        _, slide = by_key[m['key']]
        for p in m['body']:
            pp = dict(p)
            target = None
            if pp['k'] == 'btn' and not pp.get('invisible'):
                target = by_key[pp['target']][1]
            elif pp['k'] == 'btn' and pp.get('invisible'):
                target = by_key[pp['target']][1]
            _add_shape(slide, pp, click_target=target)
        if m.get('chrome', True):
            for p in chrome(m, m['_idx'], total):
                pp = dict(p)
                target = by_key[pp['target']][1] if pp['k'] == 'btn' else None
                _add_shape(slide, pp, click_target=target)
        notes = slide.notes_slide.notes_text_frame
        notes.text = m.get('notes', '')
    prs.save(path)


# =================================================================== PDF / MONTAGE
def build_pdf(images, path):
    rgb = [im.convert('RGB') for im in images]
    rgb[0].save(path, save_all=True, append_images=rgb[1:], resolution=144.0)


def build_montage(images, keys, path, cols=4, tw=640, th=360):
    n = len(images)
    rows = (n + cols - 1) // cols
    pad, label_h = 18, 40
    cw, ch = tw + pad, th + pad + label_h
    sheet = Image.new('RGB', (cols * cw + pad, rows * ch + pad), '#EFE9DE')
    d = ImageDraw.Draw(sheet)
    f = font('sb', 26)
    for i, im in enumerate(images):
        r, c = divmod(i, cols)
        x, y = pad + c * cw, pad + r * ch
        thumb = im.resize((tw, th), Image.LANCZOS)
        sheet.paste(thumb, (x, y))
        d.rectangle([x, y, x + tw, y + th], outline='#C9C1B2', width=2)
        d.text((x + 4, y + th + 8), '%02d  %s' % (i + 1, keys[i]), font=f, fill=INK)
    sheet.save(path)
