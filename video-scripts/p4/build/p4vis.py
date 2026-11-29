from p4eng import *
import p4base as b
from PIL import ImageDraw
import math

def _at(a, c): return (c.get('ta') or 1e9) if a == 'ta' else a

# ---------- column arithmetic
def v_cols(top, bot, op, res, carries=(), rs=3.0, rstep=1.2, y0=310, fs=110, ta_res=False, note=None):
    n = max(len(top), len(bot), len(res)); sp = 120; xr = W / 2 + sp * (n - 1) / 2 + 60
    def fn(d, t, c):
        def row(s, y, at, col=INK):
            if t < at: return
            for i, ch in enumerate(reversed(s)): d.text((xr - sp * i, y), ch, font=F(B, fs), fill=col, anchor='mm')
        row(top, y0, 0.5); row(bot, y0 + 130, 1.3)
        if t >= 1.3:
            d.text((xr - sp * n - 30, y0 + 130), op, font=F(B, fs), fill=b.BLUE, anchor='mm')
            d.line([xr - sp * n - 60, y0 + 205, xr + 60, y0 + 205], fill=INK, width=7)
        r0 = _at('ta', c) if ta_res else rs
        for i, ch in enumerate(reversed(res)):
            if t >= r0 + rstep * i: d.text((xr - sp * i, y0 + 290), ch, font=F(B, fs), fill=GREEN, anchor='mm')
        for (col, txt, at) in carries:
            at = _at(at, c)
            if t >= at: d.text((xr - sp * col, y0 - 75), txt, font=F(B, 54), fill=b.RED, anchor='mm')
        if note and t >= (r0 if ta_res else rs): center(d, note, y0 + 430, 50, fill=MUT)
    return fn

# ---------- fraction bars
def v_bars(rows, y0=260, gap=140, bw=1100, bh=96, x0=None):
    """rows: (n_parts, shaded, label, at)"""
    X0 = x0 if x0 is not None else W / 2 - bw / 2 - 140
    def fn(d, t, c):
        for k, (n, sh, lab, at) in enumerate(rows):
            at = _at(at, c)
            if t < at: continue
            y = y0 + gap * k; w = bw / n
            for i in range(n):
                d.rectangle([X0 + w * i, y, X0 + w * (i + 1), y + bh], fill=GOLD if i < sh else WHITE, outline=INK, width=5)
            d.text((X0 + bw + 50, y + bh / 2), lab, font=F(B, 72), fill=b.BLUE, anchor='lm')
    return fn

# ---------- money
def v_money(items, y=450, per=6, at0=0.6, step=0.6):
    """items: text like '£5','50p','20p' (note if starts with £ and >=5)"""
    def fn(d, t, c):
        n = len(items); rows = (n + per - 1) // per
        for i, txt in enumerate(items):
            if t < at0 + step * i: continue
            r_, k = divmod(i, per); cnt = min(per, n - r_ * per)
            cx = W / 2 + (k - (cnt - 1) / 2) * 260; cy = y + (r_ - (rows - 1) / 2) * 200
            note = txt.startswith('£') and float(txt[1:]) >= 5
            if note:
                d.rounded_rectangle([cx - 105, cy - 62, cx + 105, cy + 62], radius=14, fill=(190, 235, 200), outline=INK, width=5)
            else:
                col = (240, 200, 90) if txt.startswith('£') or txt[:-1] in ('10', '20', '50') else (205, 130, 90)
                d.ellipse([cx - 78, cy - 78, cx + 78, cy + 78], fill=col, outline=INK, width=5)
            d.text((cx, cy), txt, font=F(B, 60), fill=INK, anchor='mm')
    return fn

# ---------- clock
def v_clock(h, m, cx=W / 2, cy=470, r=240, at=0.5, label=None, lab_at=2.0, hands=True):
    def fn(d, t, c):
        if t < at: return
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK, width=8)
        for k in range(60):
            a = math.radians(k * 6 - 90); l = 26 if k % 5 == 0 else 12
            d.line([cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a), cx + (r - 8 - l) * math.cos(a), cy + (r - 8 - l) * math.sin(a)], fill=INK, width=5 if k % 5 == 0 else 3)
        for k in range(1, 13):
            a = math.radians(k * 30 - 90); d.text((cx + (r - 62) * math.cos(a), cy + (r - 62) * math.sin(a)), str(k), font=F(B, 50), fill=INK, anchor='mm')
        if hands:
            am = math.radians(m * 6 - 90); ah = math.radians((h % 12) * 30 + m * 0.5 - 90)
            d.line([cx, cy, cx + (r - 140) * math.cos(ah), cy + (r - 140) * math.sin(ah)], fill=INK, width=14)
            d.line([cx, cy, cx + (r - 45) * math.cos(am), cy + (r - 45) * math.sin(am)], fill=b.RED, width=9)
            d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=INK)
        if label and t >= _at(lab_at, c): centerx(d, label, cx, cy + r + 55, 64, fill=b.BLUE, maxw=900)
    return fn

# ---------- grid (area / perimeter)
def v_grid(cols, rows, cell=110, cells=None, count_at=None, edge_at=None, labs=None, cy=430, gx=None):
    cells = cells if cells is not None else {(i, j) for i in range(cols) for j in range(rows)}
    X0 = (gx if gx is not None else W / 2 - cols * cell / 2); Y0 = cy - rows * cell / 2
    def fn(d, t, c):
        ca = _at(count_at, c) if count_at is not None else None
        for (i, j) in sorted(cells, key=lambda p: (p[1], p[0])):
            d.rectangle([X0 + i * cell, Y0 + j * cell, X0 + (i + 1) * cell, Y0 + (j + 1) * cell], fill=(190, 225, 250), outline=INK, width=3)
        if ca is not None:
            k = 0
            for (i, j) in sorted(cells, key=lambda p: (p[1], p[0])):
                k += 1
                if t >= ca + 0.25 * (k - 1): d.text((X0 + (i + .5) * cell, Y0 + (j + .5) * cell), str(k), font=F(B, int(cell * 0.5)), fill=INK, anchor='mm')
        if edge_at is not None:
            ea = _at(edge_at, c); k = 0
            for (i, j) in sorted(cells, key=lambda p: (p[1], p[0])):
                for (di, dj, ln) in [(0, -1, lambda: [X0 + i * cell, Y0 + j * cell, X0 + (i + 1) * cell, Y0 + j * cell]), (0, 1, lambda: [X0 + i * cell, Y0 + (j + 1) * cell, X0 + (i + 1) * cell, Y0 + (j + 1) * cell]),
                                     (-1, 0, lambda: [X0 + i * cell, Y0 + j * cell, X0 + i * cell, Y0 + (j + 1) * cell]), (1, 0, lambda: [X0 + (i + 1) * cell, Y0 + j * cell, X0 + (i + 1) * cell, Y0 + (j + 1) * cell])]:
                    if (i + di, j + dj) not in cells:
                        k += 1
                        if t >= ea + 0.18 * (k - 1): d.line(ln(), fill=b.RED, width=9)
        if labs:
            for (txt, x, y, at) in labs:
                if t >= _at(at, c): d.text((X0 + x * cell, Y0 + y * cell), txt, font=F(B, 56), fill=b.BLUE, anchor='mm')
    return fn

# ---------- jug / dial
def v_jug(level, mx=1000, step=100, at=0.6, fill_at=1.5, lab=None):
    X0, X1, TOP, BOT = 700, 900, 240, 750
    def fn(d, t, c):
        d.rectangle([X0, TOP, X1, BOT], fill=WHITE, outline=INK, width=6)
        lv = level if level is not None else c.get('lv')
        if t >= fill_at:
            y = BOT - (lv / mx) * (BOT - TOP)
            d.rectangle([X0 + 4, y, X1 - 4, BOT - 3], fill=(120, 190, 240))
        for v in range(0, mx + 1, step):
            y = BOT - v / mx * (BOT - TOP)
            d.line([X1, y, X1 + 36, y], fill=INK, width=4)
            d.text((X1 + 60, y), str(v), font=F(B, 34), fill=MUT, anchor='lm')
        if lab and t >= _at(lab[1], c):
            y = BOT - level / mx * (BOT - TOP)
            d.line([X0 - 150, y, X0, y], fill=b.RED, width=6)
            d.text((X0 - 170, y), lab[0], font=F(B, 56), fill=b.RED, anchor='rm')
    return fn

def v_dial(val, mx=10, unit='kg', at=0.6, lab=None, cx=W / 2, cy=440, r=215):
    def fn(d, t, c):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK, width=8)
        for v in range(0, mx):
            a = math.radians(v / mx * 360 - 90)
            d.line([cx + (r - 10) * math.cos(a), cy + (r - 10) * math.sin(a), cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a)], fill=INK, width=6)
            d.text((cx + (r - 75) * math.cos(a), cy + (r - 75) * math.sin(a)), str(v), font=F(B, 48), fill=INK, anchor='mm')
        if t >= at:
            a = math.radians(val / mx * 360 - 90)
            d.line([cx, cy, cx + (r - 95) * math.cos(a), cy + (r - 95) * math.sin(a)], fill=b.RED, width=10)
            d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=INK)
        d.text((cx, cy + 62), unit, font=F(B, 50), fill=MUT, anchor='mm')
    return fn

# ---------- tessellation
def v_tess(kind, at=0.6, gap_at=None, cx=W / 2, cy=475):
    def fn(d, t, c):
        if t < at: return
        if kind == 'square':
            s = 100
            for i in range(-4, 4):
                for j in range(-2, 3):
                    d.rectangle([cx + i * s, cy + j * s - s / 2, cx + (i + 1) * s, cy + (j + 1) * s - s / 2], fill=(190, 225, 250), outline=INK, width=4)
        elif kind == 'tri':
            s = 120; h = s * math.sqrt(3) / 2
            for j in range(-2, 2):
                for i in range(-6, 6):
                    x = cx + i * s / 2 + (0 if j % 2 == 0 else 0); y = cy + j * h
                    up = (i + j) % 2 == 0
                    pts = [(x, y + h), (x + s, y + h), (x + s / 2, y)] if up else [(x, y), (x + s, y), (x + s / 2, y + h)]
                    pts = [(px - s / 2 - (0), py) for (px, py) in pts]
                    d.polygon(pts, fill=(250, 215, 150) if up else (190, 225, 250), outline=INK)
        elif kind == 'hex':
            R = 70
            for i in range(-4, 5):
                for j in range(-3, 4):
                    x = cx + i * R * 1.5; y = cy + j * R * math.sqrt(3) + (R * math.sqrt(3) / 2 if i % 2 else 0)
                    if abs(y - cy) > 250: continue
                    pts = [(x + R * math.cos(math.radians(60 * k)), y + R * math.sin(math.radians(60 * k))) for k in range(6)]
                    d.polygon(pts, fill=(190, 235, 200), outline=INK, width=3)
        elif kind == 'circle':
            R = 62
            for i in range(-5, 5):
                for j in range(-2, 3):
                    x = cx + i * 2 * R + R; y = cy + j * 2 * R
                    d.ellipse([x - R, y - R, x + R, y + R], fill=(250, 215, 150), outline=INK, width=4)
            if gap_at is not None and t >= _at(gap_at, c):
                for i in range(-4, 4):
                    for j in range(-2, 2):
                        x = cx + (i * 2 + 2) * R; y = cy + j * 2 * R + R
                        d.polygon([(x, y - R * 0.55), (x + R * 0.55, y), (x, y + R * 0.55), (x - R * 0.55, y)], fill=b.RED)
    return fn

# ---------- grid references
def v_gridref(cols=6, rows=5, cell=100, marks=(), cy=440, cl=None):
    X0 = W / 2 - cols * cell / 2; Y0 = cy - rows * cell / 2
    def fn(d, t, c):
        for i in range(cols):
            for j in range(rows):
                d.rectangle([X0 + i * cell, Y0 + j * cell, X0 + (i + 1) * cell, Y0 + (j + 1) * cell], fill=WHITE, outline=INK, width=4)
        for i in range(cols): d.text((X0 + (i + .5) * cell, Y0 + rows * cell + 40), 'ABCDEFGHIJ'[i], font=F(B, 52), fill=b.BLUE, anchor='mm')
        for j in range(rows): d.text((X0 - 45, Y0 + (rows - j - .5) * cell), str(j + 1), font=F(B, 52), fill=b.BLUE, anchor='mm')
        for (col, row, txt, at, colr) in marks:
            if t < _at(at, c): continue
            x = X0 + ('ABCDEFGHIJ'.index(col) + .5) * cell; y = Y0 + (rows - row + .5) * cell
            d.ellipse([x - 38, y - 38, x + 38, y + 38], fill=colr or b.RED)
            d.text((x, y), txt, font=F(B, 40), fill=WHITE, anchor='mm')
    return fn

# ---------- shapes with right angles / turns
def v_shapes(items, at0=0.6, step=0.9, y=430, marks=True):
    """items: (kind, label, n_right) kind in rect, rtri, tri, quarter"""
    def fn(d, t, c):
        n = len(items); sp = 520
        for i, (kind, lab, mk) in enumerate(items):
            if t < at0 + step * i: continue
            cx = W / 2 + (i - (n - 1) / 2) * sp; cy = y
            if kind == 'rect':
                pts = [(cx - 150, cy - 90), (cx + 150, cy - 90), (cx + 150, cy + 90), (cx - 150, cy + 90)]; d.polygon(pts, fill=(190, 225, 250), outline=INK)
                corners = [(cx - 150, cy - 90, 1, 1), (cx + 150, cy - 90, -1, 1), (cx + 150, cy + 90, -1, -1), (cx - 150, cy + 90, 1, -1)]
            elif kind == 'rtri':
                pts = [(cx - 150, cy + 100), (cx + 150, cy + 100), (cx - 150, cy - 110)]; d.polygon(pts, fill=(190, 225, 250), outline=INK)
                corners = [(cx - 150, cy + 100, 1, -1)]
            elif kind == 'tri':
                pts = [(cx - 160, cy + 100), (cx + 160, cy + 100), (cx, cy - 120)]; d.polygon(pts, fill=(190, 225, 250), outline=INK); corners = []
            elif kind == 'quarter':
                d.ellipse([cx - 140, cy - 140, cx + 140, cy + 140], outline=INK, width=6, fill=WHITE)
                d.pieslice([cx - 140, cy - 140, cx + 140, cy + 140], 270, 360, fill=GOLD, outline=INK, width=5)
                d.line([cx, cy, cx, cy - 140], fill=INK, width=6); d.line([cx, cy, cx + 140, cy], fill=INK, width=6); corners = []
            d.line(pts + [pts[0]] if kind != 'quarter' else [], fill=INK, width=6) if kind != 'quarter' else None
            if marks and mk:
                for (x, yy, sx, sy) in corners:
                    d.line([x + 40 * sx, yy, x + 40 * sx, yy + 40 * sy, x, yy + 40 * sy], fill=b.RED, width=6)
            d.text((cx, cy + 190), lab, font=F(B, 50), fill=b.BLUE, anchor='mm')
    return fn

# ---------- compass
def v_compass(marks=(), cx=W / 2, cy=450, r=230, arrow=None, steps=None):
    def fn(d, t, c):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK, width=6)
        d.line([cx - r, cy, cx + r, cy], fill=MUT, width=4); d.line([cx, cy - r, cx, cy + r], fill=MUT, width=4)
        for txt, dx, dy in (('N', 0, -1), ('E', 1, 0), ('S', 0, 1), ('W', -1, 0)):
            d.text((cx + dx * (r + 60), cy + dy * (r + 60)), txt, font=F(B, 80), fill=b.RED if txt == 'N' else INK, anchor='mm')
        for (txt, at) in marks:
            if t >= _at(at, c): pass
        if arrow:
            dirn, at = arrow
            if t >= _at(at, c):
                dx, dy = {'N': (0, -1), 'E': (1, 0), 'S': (0, 1), 'W': (-1, 0)}[dirn]
                d.line([cx, cy, cx + dx * (r - 20), cy + dy * (r - 20)], fill=GREEN, width=14)
                ex, ey = cx + dx * (r - 20), cy + dy * (r - 20)
                d.polygon([(ex + dx * 30, ey + dy * 30), (ex - dy * 26 - dx * 6, ey + dx * 26 - dy * 6), (ex + dy * 26 - dx * 6, ey - dx * 26 - dy * 6)], fill=GREEN)
    return fn

# ---------- bar chart / table / venn / carroll / chance
def v_barchart(labels, values, ymax, ystep=1, at=0.6, hl=None, hl_at=None, cy_top=250, ybot=675, unit_lab=None):
    X0, X1 = 380, W - 260
    def fn(d, t, c):
        d.line([X0, cy_top, X0, ybot], fill=INK, width=6); d.line([X0, ybot, X1, ybot], fill=INK, width=6)
        for v in range(0, ymax + 1, ystep):
            y = ybot - v / ymax * (ybot - cy_top)
            d.line([X0 - 14, y, X1, y], fill=(215, 215, 225), width=2); d.text((X0 - 30, y), str(v), font=F(B, 40), fill=MUT, anchor='rm')
        n = len(labels); w = (X1 - X0) / n
        for i, (lb, v) in enumerate(zip(labels, values)):
            p = ap(t, at + 0.5 * i, 0.6)
            if p <= 0: continue
            x = X0 + w * i + w * 0.18; y = ybot - v / ymax * (ybot - cy_top) * p
            on = hl is not None and i == hl and hl_at is not None and t >= _at(hl_at, c)
            d.rectangle([x, y, x + w * 0.64, ybot], fill=GOLD if on else (120, 170, 235), outline=INK, width=4)
            d.text((x + w * 0.32, ybot + 40), lb, font=F(B, 44), fill=INK, anchor='mm')
        if unit_lab: d.text((X0 + 20, cy_top - 30), unit_lab, font=F(B, 40), fill=MUT, anchor='lm')
    return fn

def v_table(heads, rows, at=0.6, step=0.5, hl=None, hl_at=None, cw=380, rh=100, y0=240, fs=52):
    def fn(d, t, c):
        n = len(heads); X0 = W / 2 - cw * n / 2
        for j, hd in enumerate(heads):
            d.rectangle([X0 + j * cw, y0, X0 + (j + 1) * cw, y0 + rh], fill=(190, 215, 245), outline=INK, width=4)
            d.text((X0 + (j + .5) * cw, y0 + rh / 2), hd, font=F(B, fs), fill=INK, anchor='mm')
        for i, row in enumerate(rows):
            if t < at + step * i: continue
            for j, v in enumerate(row):
                on = hl is not None and hl == (i, j) and hl_at is not None and t >= _at(hl_at, c)
                d.rectangle([X0 + j * cw, y0 + rh * (i + 1), X0 + (j + 1) * cw, y0 + rh * (i + 2)], fill=GOLD if on else WHITE, outline=INK, width=4)
                d.text((X0 + (j + .5) * cw, y0 + rh * (i + 1.5)), str(v), font=F(B, fs), fill=INK, anchor='mm')
    return fn

def v_venn(la, lb, a_items, both, b_items, at=0.6, step=0.4, outside=None):
    def fn(d, t, c):
        cxa, cxb, cy, r = W / 2 - 120, W / 2 + 120, 520, 220
        d.ellipse([cxa - r, cy - r, cxa + r, cy + r], outline=b.RED, width=7)
        d.ellipse([cxb - r, cy - r, cxb + r, cy + r], outline=b.BLUE, width=7)
        d.text((cxa - 60, cy - r - 36), la, font=F(B, 54), fill=b.RED, anchor='mm'); d.text((cxb + 60, cy - r - 36), lb, font=F(B, 54), fill=b.BLUE, anchor='mm')
        k = 0
        for grp, x in ((a_items, cxa - 100), (both, W / 2), (b_items, cxb + 100)):
            for i, it in enumerate(grp):
                if t >= at + step * k: d.text((x, cy - 60 + 90 * i - 45 * (len(grp) - 1)), it, font=F(B, 56), fill=INK, anchor='mm')
                k += 1
        if outside:
            for i, it in enumerate(outside):
                if t >= at + step * k: d.text((140 + 0, 330 + 90 * i), it, font=F(B, 50), fill=MUT, anchor='lm')
                k += 1
    return fn

def v_carroll(h1, h2, r1, r2, cells, at=0.6, step=0.5, cw=440, rh=150):
    """cells: [[a11,a12],[a21,a22]] lists of text"""
    def fn(d, t, c):
        X0 = W / 2 - cw * 1.5 + 0; Y0 = 230
        d.rectangle([X0, Y0, X0 + cw * 3, Y0 + rh * 3], fill=WHITE, outline=INK, width=5)
        d.line([X0 + cw, Y0, X0 + cw, Y0 + rh * 3], fill=INK, width=5); d.line([X0 + cw * 2, Y0, X0 + cw * 2, Y0 + rh * 3], fill=INK, width=5)
        d.line([X0, Y0 + rh, X0 + cw * 3, Y0 + rh], fill=INK, width=5); d.line([X0, Y0 + rh * 2, X0 + cw * 3, Y0 + rh * 2], fill=INK, width=5)
        d.text((X0 + cw * 1.5, Y0 + rh / 2), h1, font=F(B, 52), fill=b.RED, anchor='mm'); d.text((X0 + cw * 2.5, Y0 + rh / 2), h2, font=F(B, 52), fill=b.BLUE, anchor='mm')
        d.text((X0 + cw / 2, Y0 + rh * 1.5), r1, font=F(B, 52), fill=b.RED, anchor='mm'); d.text((X0 + cw / 2, Y0 + rh * 2.5), r2, font=F(B, 52), fill=b.BLUE, anchor='mm')
        k = 0
        for i in range(2):
            for j in range(2):
                for it_ in cells[i][j]:
                    k += 1
                for m, it_ in enumerate(cells[i][j]):
                    pass
        k = 0
        for i in range(2):
            for j in range(2):
                txt = '  '.join(cells[i][j]) if cells[i][j] else ''
                if t >= at + step * k and txt: d.text((X0 + cw * (j + 1.5), Y0 + rh * (i + 1.5)), txt, font=F(B, 54), fill=INK, anchor='mm', )
                k += 1
    return fn

def v_chance(marks=(), at=0.6):
    labs = ['Impossible', 'Unlikely', 'Even chance', 'Likely', 'Certain']
    def fn(d, t, c):
        X0, X1, y = 260, W - 260, 460
        d.line([X0, y, X1, y], fill=INK, width=8)
        for i, lb in enumerate(labs):
            x = X0 + i * (X1 - X0) / 4
            if t >= at + 0.5 * i:
                d.line([x, y - 22, x, y + 22], fill=INK, width=6)
                d.text((x, y + 70 + (0 if i % 2 == 0 else 62)), lb, font=F(B, 48), fill=INK, anchor='mm')
        for (idx, txt, ma) in marks:
            if t >= _at(ma, c):
                x = X0 + idx * (X1 - X0) / 4
                d.ellipse([x - 24, y - 24, x + 24, y + 24], fill=b.RED)
                d.text((x, y - 90), txt, font=F(B, 56), fill=b.RED, anchor='mm')
    return fn

# ---------- doubling/arrays/dots
def v_array(rows, cols, cell=90, at=0.6, label=None, lab_at=2.0, shade_rows=None):
    def fn(d, t, c):
        X0 = W / 2 - cols * cell / 2; Y0 = 430 - rows * cell / 2
        k = 0
        for j in range(rows):
            for i in range(cols):
                if t >= at + 0.06 * k: d.ellipse([X0 + i * cell + 12, Y0 + j * cell + 12, X0 + (i + 1) * cell - 12, Y0 + (j + 1) * cell - 12], fill=(120, 170, 235) if not (shade_rows and j in shade_rows) else GOLD, outline=INK, width=3)
                k += 1
        if label and t >= _at(lab_at, c): center(d, label, Y0 + rows * cell + 50, 56, fill=b.BLUE)
    return fn
