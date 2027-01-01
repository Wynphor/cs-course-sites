"""原生矢量教学图共享工具与注册入口。运行 tools/build.py 生成 assets/course.js。"""
from html import escape as E
import math, re

FIGURES = {}
BLUE = '#315e9f'
TEAL = '#167b75'
RED = '#b84b42'
AMBER = '#b87a24'
PURPLE = '#69518c'
INK = '#243449'
GRAY = '#6d7d8c'

def wrap(s, n=13):
    out = []
    for part in str(s).split('\n'):
        line = ''
        units = 0.0
        for token in re.findall(r'[A-Za-z0-9_.:/()<>+\-=*]+|.', part):
            u = sum(1.0 if ord(ch) > 255 else 0.56 for ch in token)
            if u > n:
                for ch in token:
                    cu = 1.0 if ord(ch) > 255 else 0.56
                    if units + cu > n and line:
                        out.append(line); line = ''; units = 0.0
                    line += ch; units += cu
            else:
                if units + u > n and line:
                    out.append(line); line = ''; units = 0.0
                line += token; units += u
        out.append(line)
    return out

def text(x, y, s, size=16, anchor='middle', color=INK, width=16, weight='400', underline=False, lh=1.42):
    lines = wrap(s, width)
    u = ' text-decoration="underline"' if underline else ''
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}"{u}>'
        + ''.join(f'<tspan x="{x}" dy="{0 if i==0 else round(size*lh,1)}">{E(ln)}</tspan>' for i, ln in enumerate(lines))
        + '</text>'
    )

def line(x1, y1, x2, y2, color=BLUE, dash=False, marker='arrow', width=2):
    d = ' stroke-dasharray="7 5"' if dash else ''
    m = f' marker-end="url(#{marker})"' if marker else ''
    return f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" stroke="{color}" stroke-width="{width}"{d}{m}/>'

def path(d, color=BLUE, dash=False, marker='arrow', width=2, fill='none'):
    ds = ' stroke-dasharray="7 5"' if dash else ''
    m = f' marker-end="url(#{marker})"' if marker else ''
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{ds}{m}/>'

def rect(x, y, w, h, fill='#eef4fc', stroke=BLUE, rx=8, sw=1.7, dash=False):
    ds = ' stroke-dasharray="6 4"' if dash else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{ds}/>'

def box(x, y, w, h, label, kind='process', color=BLUE, size=16, fill=None):
    if fill is None:
        fill = '#eef4fc' if color == BLUE else ('#fff2ee' if color == RED else ('#fff8ea' if color == AMBER else ('#f3effa' if color == PURPLE else '#eef8f5')))
    if kind == 'dfd':
        num, detail = label.split('\n', 1)
        lines = wrap(detail, max(5, int(w / 17)))
        ty = y + 30 + (h - 30) / 2 - (len(lines) - 1) * (size * 0.68) + size * 0.35
        return rect(x, y, w, h, fill, color, 12) + line(x, y + 30, x + w, y + 30, color, marker='') + text(x + w / 2, y + 21, num, 15, weight='600', color=color) + text(x + w / 2, ty, '\n'.join(lines), size, width=100)
    if kind == 'decision':
        shape = f'<polygon points="{x+w/2},{y} {x+w},{y+h/2} {x+w/2},{y+h} {x},{y+h/2}" fill="#fff7e8" stroke="{color}" stroke-width="1.8"/>'
    elif kind == 'store':
        shape = path(f'M{x+w},{y} H{x} V{y+h} H{x+w}', color, marker='', fill='#f8fbfd') + line(x + 28, y, x + 28, y + h, color, marker='')
    elif kind == 'io':
        shape = f'<polygon points="{x+18},{y} {x+w},{y} {x+w-18},{y+h} {x},{y+h}" fill="#eef8f5" stroke="{color}" stroke-width="1.8"/>'
    elif kind == 'diamond':
        shape = f'<polygon points="{x+w/2},{y} {x+w},{y+h/2} {x+w/2},{y+h} {x},{y+h/2}" fill="#fff8ea" stroke="{color}" stroke-width="1.8"/>'
    elif kind == 'ellipse':
        shape = f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="{fill}" stroke="{color}" stroke-width="1.7"/>'
    elif kind == 'package':
        shape = rect(x, y + 18, w, h - 18, fill, color, 0) + rect(x, y, 64, 18, fill, color, 0)
    elif kind == 'component':
        shape = rect(x, y, w, h, fill, color, 0) + rect(x + w - 26, y + 10, 12, 20, 'white', color, 0) + rect(x + w - 31, y + 13, 8, 5, 'white', color, 0) + rect(x + w - 31, y + 22, 8, 5, 'white', color, 0)
    else:
        rx = 0 if kind in ('external', 'class', 'sharp') else (h / 2 if kind == 'terminal' else 8)
        shape = rect(x, y, w, h, fill, color, rx)
    if kind == 'store' and '\n' in label:
        code, name = label.split('\n', 1)
        return shape + text(x + 14, y + h / 2 + 5, code, 14, color=color, weight='600', width=4) + text(x + 28 + (w - 28) / 2, y + h / 2 + 5, name, 15, width=max(5, int((w - 30) / 16)))
    lines = wrap(label, max(5, w / (size * 1.08) - 0.3))
    ty = y + h / 2 - (len(lines) - 1) * (size * 0.7) + size * 0.35
    return shape + text(x + w / 2, ty, '\n'.join(lines), size, width=100)

def circle(cx, cy, r, label='', fill='#eef4fc', stroke=BLUE, size=16, color=INK, sw=1.8):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    if label:
        lines = wrap(label, max(4, int(r * 1.7 / size)))
        ty = cy - (len(lines) - 1) * (size * 0.68) + size * 0.34
        s += text(cx, ty, '\n'.join(lines), size, color=color, width=100)
    return s

def actor(x, y, label):
    return (
        f'<circle cx="{x}" cy="{y}" r="12" fill="white" stroke="{INK}" stroke-width="2"/>'
        + path(f'M{x},{y+12} V{y+48} M{x-22},{y+26} H{x+22} M{x},{y+48} L{x-20},{y+72} M{x},{y+48} L{x+20},{y+72}', INK, marker='')
        + text(x, y + 95, label, 15, width=12)
    )

def dot(x, y, final=False):
    return f'<circle cx="{x}" cy="{y}" r="{12 if final else 7}" fill="{INK if not final else "white"}" stroke="{INK}" stroke-width="2"/>' + (f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>' if final else '')

def titlebar(t, sub=''):
    return text(30, 34, t, 21, 'start', width=65, weight='650') + (text(30, 62, sub, 14, 'start', GRAY, width=90) if sub else '')

def register(k, title, kind, body, w=1100, h=380, caption=''):
    defs = (
        '<defs>'
        '<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9" fill="none" stroke="context-stroke" stroke-width="1.5"/></marker>'
        '<marker id="solid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="context-stroke"/></marker>'
        '<marker id="triangle" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="13" markerHeight="13" orient="auto"><path d="M1 1 L11 6 L1 11 Z" fill="white" stroke="context-stroke" stroke-width="1.4"/></marker>'
        '<marker id="diamond-open" viewBox="0 0 16 12" refX="1" refY="6" markerWidth="15" markerHeight="11" orient="auto"><path d="M1 6 L8 1 L15 6 L8 11 Z" fill="white" stroke="context-stroke" stroke-width="1.4"/></marker>'
        '<marker id="diamond-fill" viewBox="0 0 16 12" refX="1" refY="6" markerWidth="15" markerHeight="11" orient="auto"><path d="M1 6 L8 1 L15 6 L8 11 Z" fill="context-stroke" stroke="context-stroke" stroke-width="1.2"/></marker>'
        '<marker id="dot-open" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="8" markerHeight="8" orient="auto"><circle cx="5" cy="5" r="3.6" fill="white" stroke="context-stroke" stroke-width="1.5"/></marker>'
        '<marker id="dot-fill" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="8" markerHeight="8" orient="auto"><circle cx="5" cy="5" r="3.8" fill="context-stroke"/></marker>'
        '</defs>'
    )
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{E(title)}"><title>{E(title)}</title><desc>{E(caption or title)}</desc>{defs}<rect width="{w}" height="{h}" fill="#fbfcfe"/>{body}</svg>'
    for name in ['arrow', 'solid', 'triangle', 'diamond-open', 'diamond-fill', 'dot-open', 'dot-fill']:
        svg = svg.replace(f'id="{name}"', f'id="{k}-{name}"').replace(f'url(#{name})', f'url(#{k}-{name})')
    FIGURES[k] = dict(title=title, kind=kind, svg=svg, caption=caption or '依据最新课件内容绘制；点击可放大查看。')

def flow(k, title, labels, caption='', sub='流程示意 · 箭头表示阶段或活动衔接', loop_label='', color=BLUE, box_h=78):
    n = len(labels)
    gap = 28
    bw = max(120, min(190, int((1040 - gap * (n - 1)) / n)))
    total_w = n * bw + (n - 1) * gap
    x0 = max(30, int((1100 - total_w) / 2))
    w = max(1100, total_w + 60)
    b = titlebar(title, sub)
    for i, s in enumerate(labels):
        x = x0 + i * (bw + gap)
        b += box(x, 108, bw, box_h, s, color=color, size=15)
        if i < n - 1:
            b += line(x + bw, 108 + box_h / 2, x + bw + gap, 108 + box_h / 2, color=color)
    if loop_label:
        b += path(f'M{x0 + total_w - bw/2},{108 + box_h} V{108 + box_h + 44} H{x0 + bw/2} V{108 + box_h}', TEAL, True)
        b += text(w / 2, 108 + box_h + 70, loop_label, 14, color=TEAL, width=48)
        register(k, title, '流程示意', b, w, 108 + box_h + 98, caption)
    else:
        register(k, title, '流程示意', b, w, 108 + box_h + 48, caption)

def tree(k, title, root, children, caption='', sub='分类／层次结构 · 连线表示包含或分类关系', color=BLUE):
    n = len(children)
    gap = 18
    cw = max(130, min(225, int((1040 - gap * (n - 1)) / n)))
    total_w = n * cw + (n - 1) * gap
    x0 = int((1100 - total_w) / 2)
    cx = 550
    b = titlebar(title, sub) + box(cx - 140, 92, 280, 56, root, color=color, size=16)
    b += line(cx, 148, cx, 180, marker='', color=color)
    b += line(x0 + cw / 2, 180, x0 + total_w - cw / 2, 180, marker='', color=color)
    for i, s in enumerate(children):
        x = x0 + i * (cw + gap)
        b += line(x + cw / 2, 180, x + cw / 2, 210, marker='', color=color)
        b += box(x, 210, cw, 92, s, size=14, color=TEAL if i % 2 else color)
    register(k, title, '分类／层次图', b, 1100, 338, caption)

def grid(k, title, cells, caption='', cols=3, sub='对照示意 · 每卡片汇总一项课件要点', cell_h=126, kind='对照示意', accent=TEAL):
    rows = math.ceil(len(cells) / cols)
    gap = 20
    cw = (1040 - gap * (cols - 1)) / cols
    b = titlebar(title, sub)
    for i, (head, detail) in enumerate(cells):
        x = 30 + (i % cols) * (cw + gap)
        y = 92 + (i // cols) * (cell_h + 18)
        b += rect(x, y, cw, cell_h, 'white', '#cbd7e3', 8)
        b += text(x + 16, y + 29, head, 16, 'start', accent, width=max(8, int(cw / 18)), weight='650')
        b += text(x + 16, y + 58, detail, 14, 'start', INK, width=max(10, int(cw / 16.5)))
    register(k, title, kind, b, 1100, 96 + rows * (cell_h + 18) + 20, caption)

# 导入各章图形模块
import fig_ch1_4  # noqa: E402,F401
import fig_ch5_6  # noqa: E402,F401
import fig_ch7_11  # noqa: E402,F401
