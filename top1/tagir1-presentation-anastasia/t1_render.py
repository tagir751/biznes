# -*- coding: utf-8 -*-
"""t1_render — два рендера одной модели макета: PIL (PNG/PDF/лист) и python-pptx.

Примитивы из t1_style рисуются идентично в обоих движках: одинаковые координаты,
одинаковые кегли (pt), заранее перенесённые по слова�� строки.
Навигации нет (линейная презентация) — есть верхний колонтитул и полоса прогресса.
"""
import os
from PIL import Image, ImageDraw, ImageColor, ImageOps
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

from t1_style import (W, H, EMU_PER_PX, PT_PER_PX, BG, INK, MILK, LINE, LINE_D,
                      TEAL, TERRA, font, pptx_font_name, pptx_font_bold, wrap,
                      text_block_h, rect, tx, line, ellipse, poly, dash_split)

HERE = os.path.dirname(os.path.abspath(__file__))
CROPS_DIR = os.path.join(HERE, 'images', '_crops')

EYEBROW = 'TAGIR THINK TECH  ·  «ТАГИР 1»'


def chrome(model, idx, total):
    """Колонтитул: колонтитул-строка сверху + номер + полоса прогресса снизу."""
    prims = []
    dark = model.get('bg', BG) in (INK, TEAL)
    hair = '#3D8580' if model.get('bg') == TEAL else (LINE_D if dark else LINE)
    txt = MILK if dark else INK
    txt2 = '#DDEBE9' if model.get('bg') == TEAL else ('#A8A296' if dark else '#5F5B52')

    prims.append(tx(72, 26, 1100, 52, EYEBROW, size=15, weight='sb', color=txt2,
                    spc=2.4, va='m', wrap_on=False))
    prims.append(tx(1560, 26, 288, 52, '%02d / %02d' % (idx + 1, total),
                    size=20, weight='m', color=txt2, align='r', va='m', wrap_on=False))
    prims.append(line([(72, 96), (1848, 96)], hair, 2))

    # полоса прогресса
    base = '#357C78' if model.get('bg') == TEAL else ('#4A473F' if dark else '#EDE6DA')
    prims.append(rect(72, 1040, 1776, 8, fill=base, radius=4))
    frac = (idx + 1) / float(total)
    prims.append(rect(72, 1040, max(int(1776 * frac), 40), 8, fill=TERRA, radius=4))
    return prims


# =================================================================== PIL
def _rgb(c):
    return ImageColor.getrgb(c) if c else None


_crop_cache = {}


def _crop_file(path, w, h, radius=0):
    """Cover-crop изображения под бокс; возвращает путь к PNG (с прозрачностью при radius)."""
    w, h = int(w), int(h)
    key = (path, w, h, radius)
    if key in _crop_cache:
        return _crop_cache[key]
    os.makedirs(CROPS_DIR, exist_ok=True)
    base = os.path.splitext(os.path.basename(path))[0]
    out = os.path.join(CROPS_DIR, '%s_%dx%d_r%d.png' % (base, w, h, radius))
    im = Image.open(path).convert('RGB')
    im = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, 0.45))
    if radius:
        mask = Image.new('L', (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)
        im = im.convert('RGBA')
        im.putalpha(mask)
    im.save(out)
    _crop_cache[key] = out
    return out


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


def _arrow_head(d, pts, color, lw, size=20):
    import math
    (x1, y1), (x0, y0) = pts[-1], pts[-2]
    ang = math.atan2(y1 - y0, x1 - x0)
    a1, a2 = ang + math.radians(152), ang - math.radians(152)
    tri = [(x1, y1),
           (x1 + size * math.cos(a1), y1 + size * math.sin(a1)),
           (x1 + size * math.cos(a2), y1 + size * math.sin(a2))]
    d.polygon(tri, fill=color)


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
        pts = [tuple(q) for q in p['pts']]
        if p.get('dash'):
            for seg in dash_split(pts):
                if len(seg) > 1:
                    d.line(seg, fill=color, width=lw, joint='curve')
        elif len(pts) > 1:
            d.line(pts, fill=color, width=lw, joint='curve')
        if p.get('arrow') and len(pts) > 1:
            _arrow_head(d, pts, color, lw, size=max(lw * 4, 18))
    elif k == 'text':
        _draw_text(img, p)
    elif k == 'img':
        crop = _crop_file(p['path'], p['w'], p['h'], p.get('r', 0))
        im = Image.open(crop)
        img.paste(im, (int(p['x']), int(p['y'])), im if im.mode == 'RGBA' else None)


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
        ln.append(ln.makeelement(qn('a:prstDash'), {'val': 'dash'}))
    if arrow:
        ln.append(ln.makeelement(qn('a:tailEnd'),
                                 {'type': 'triangle', 'w': 'med', 'len': 'med'}))


def _text_frame_setup(tf, anchor):
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE,
                          'b': MSO_ANCHOR.BOTTOM}[anchor]


def _add_text(slide, p):
    tb = slide.shapes.add_textbox(_emu(p['x']), _emu(p['y']), _emu(p['w']), _emu(p['h']))
    tf = tb.text_frame
    _text_frame_setup(tf, p.get('va', 't'))
    if p.get('wrap'):
        lines = wrap(p['text'], p['weight'], int(p['size'] * 2), p['w'], p['spc'] * 2)
    else:
        lines = str(p['text']).split('\n')
    align = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[p['align']]
    for i, ln in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.line_spacing = Pt(round(p['size'] * p['ls'], 1))
        para.space_before = Pt(0)
        para.space_after = Pt(0)
        run = para.add_run()
        run.text = ln
        run.font.size = Pt(p['size'])
        run.font.name = pptx_font_name(p['weight'])
        run.font.bold = pptx_font_bold(p['weight'])
        run.font.color.rgb = _rgbptx(p['color'])
        if p.get('spc'):
            run.font._rPr.set('spc', str(int(round(p['spc'] * 100))))
    return tb


def _add_picture(slide, p):
    crop = _crop_file(p['path'], p['w'], p['h'], 0)
    pic = slide.shapes.add_picture(crop, _emu(p['x']), _emu(p['y']),
                                   _emu(p['w']), _emu(p['h']))
    if p.get('r'):
        spPr = pic._element.spPr
        for tag in ('a:prstGeom', 'a:custGeom'):
            el = spPr.find(qn(tag))
            if el is not None:
                spPr.remove(el)
        geom = spPr.makeelement(qn('a:prstGeom'), {'prst': 'roundRect'})
        av = geom.makeelement(qn('a:avLst'), {})
        gd = av.makeelement(qn('a:gd'),
                            {'name': 'adj',
                             'fmla': 'val %d' % int(p['r'] / min(p['w'], p['h']) * 100000)})
        av.append(gd)
        geom.append(av)
        # prstGeom должен идти после xfrm
        xfrm = spPr.find(qn('a:xfrm'))
        if xfrm is not None:
            xfrm.addnext(geom)
        else:
            spPr.insert(0, geom)
    return pic


def _add_shape(slide, p):
    k = p['k']
    if k == 'rect':
        shp_kind = MSO_SHAPE.ROUNDED_RECTANGLE if p.get('r') else MSO_SHAPE.RECTANGLE
        shp = slide.shapes.add_shape(shp_kind, _emu(p['x']), _emu(p['y']),
                                     _emu(p['w']), _emu(p['h']))
        if p.get('r'):
            try:
                shp.adjustments[0] = min(p['r'] / min(p['w'], p['h']), 0.5)
            except Exception:
                pass
        if p['fill']:
            shp.fill.solid(); shp.fill.fore_color.rgb = _rgbptx(p['fill'])
        else:
            shp.fill.background()
        if p['line']:
            shp.line.color.rgb = _rgbptx(p['line']); shp.line.width = Pt(p.get('lw', 2) * PT_PER_PX)
        else:
            shp.line.fill.background()
        shp.shadow.inherit = False
        return shp
    if k == 'ellipse':
        shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, _emu(p['x']), _emu(p['y']),
                                     _emu(p['w']), _emu(p['h']))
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
        shp.line.color.rgb = _rgbptx(p['color'])
        shp.line.width = Pt(max(p['lw'], 1) * PT_PER_PX)
        shp.shadow.inherit = False
        _ln_set(shp, dash=p.get('dash', False), arrow=p.get('arrow', False))
        return shp
    if k == 'text':
        return _add_text(slide, p)
    if k == 'img':
        return _add_picture(slide, p)
    return None


def build_pptx(slides, path, total):
    prs = Presentation()
    prs.slide_width = Emu(W * EMU_PER_PX)
    prs.slide_height = Emu(H * EMU_PER_PX)
    for m in slides:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        for p in m['body']:
            _add_shape(slide, p)
        if m.get('chrome', True):
            for p in chrome(m, m['_idx'], total):
                _add_shape(slide, p)
        notes = slide.notes_slide.notes_text_frame
        notes.text = m.get('notes', '')
    prs.save(path)


# =================================================================== PDF / лист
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
