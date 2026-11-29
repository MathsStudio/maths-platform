import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p4base as b
from p4base import F, B, W, H, INK, GREEN, GOLD, MUT, WHITE, ap, center, centerx, wrap, logo_left, question_bar, canvas, setsec

RATE = 2.2          # words per second of narration (slow and clear for children)
def words(s): return len(s.split())
def say_time(s): return words(s) / RATE

# ---------------------------------------------------------------- visuals
# every visual: fn(d, t, c) where c is a dict with 'ta' (answer time or None)
def v_none(d, t, c): pass

def v_seq(items, hidden=(), arcs=None, arc_label='', arc_at=2.0, arc_step=1.2, item_at=0.6, item_step=0.5, y=470, fs=112, plain_hidden_at=None, colour_arcs=None, answers=None):
    """items: list of str. hidden: indices shown as '?' until the answer time.
    arcs: list of (i, j) index pairs (jump arcs) revealed one by one from arc_at."""
    n = len(items)
    sp = min(320, 1560 / max(n, 1)); x0 = W / 2 - sp * (n - 1) / 2
    def fn(d, t, c):
        ta = c.get('ta')
        for i, s in enumerate(items):
            p = ap(t, item_at + item_step * i, 0.35)
            if p <= 0: continue
            cx = x0 + sp * i
            if i in hidden:
                if ta is not None and t >= ta: d.text((cx, y), (answers or {}).get(i, s), font=F(B, int(fs * (0.6 + 0.4 * p))), fill=GREEN, anchor='mm')
                else: d.text((cx, y), '?', font=F(B, fs), fill=b.RED, anchor='mm')
            else:
                d.text((cx, y), s, font=F(B, int(fs * (0.6 + 0.4 * p))), fill=INK, anchor='mm')
        if arcs:
            for k, (i, j, lab) in enumerate(arcs):
                st = arc_at + arc_step * k
                if t < st: continue
                xa = x0 + sp * i + 30; xb = x0 + sp * j - 30; mid = (xa + xb) / 2; r = (xb - xa) / 2
                top = y - 95
                d.arc([xa, top - r * 0.55, xb, top + r * 0.55], 180, 360, fill=b.RED, width=6)
                d.polygon([(xb, top), (xb - 14, top - 18), (xb + 8, top - 20)], fill=b.RED)
                d.text((mid, top - r * 0.55 - 34), lab, font=F(B, 56), fill=b.RED, anchor='mm')
    return fn

def v_hto(digits, heads=('Hundreds', 'Tens', 'Ones'), hs=0.6, ds=3.0, ps=None, places=('100', '10', '1'), hi=None, hi_at=0.0, label=None, lab_at=0.0, blocks=True, cw=420, mark_zero=False):
    n = len(digits); x0 = W / 2 - cw * n / 2
    def fn(d, t, c):
        for k, i in enumerate(range(n - 1, -1, -1)):
            if t < hs + 0.7 * k: continue
            centerx(d, heads[i], x0 + cw * i + cw / 2, 290, 54, fill=MUT, maxw=cw - 20)
        for i, dg in enumerate(digits):
            p = ap(t, ds + 0.8 * i, 0.4)
            if p <= 0: continue
            on = hi is not None and i in (hi if isinstance(hi, (list, tuple)) else [hi]) and t >= hi_at
            cx = x0 + cw * i + cw / 2; cy = 500; sc = 0.6 + 0.4 * p
            if blocks:
                bw = cw - 50; bh = 210 * sc
                d.rounded_rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], radius=16, fill=GOLD if on else WHITE, outline=b.RED if on else b.BLUE, width=5)
            elif on:
                d.rounded_rectangle([cx - 110, cy - 110 * sc, cx + 110, cy + 110 * sc], radius=16, fill=GOLD)
            d.text((cx, cy), dg, font=F(B, int(140 * sc)), fill=INK, anchor='mm')
        if ps is not None:
            for k, i in enumerate(range(n - 1, -1, -1)):
                if t < ps + 0.7 * k: continue
                d.text((x0 + cw * i + cw / 2, 690), places[i], font=F(B, 64), fill=b.BLUE, anchor='mm')
        if label and hi is not None and t >= lab_at:
            hh = hi if not isinstance(hi, (list, tuple)) else hi[0]
            f = F(B, 54); w = d.textlength(label, font=f)
            xx = min(max(x0 + cw * hh + cw / 2, 100 + w / 2), W - 100 - w / 2)
            d.text((xx, 745), label, font=f, fill=b.RED, anchor='mm')
    return fn

def v_nline(lo, hi, step, marks=(), jumps=(), label_every=1, y=520, tick_at=0.5, fs=44):
    """marks: (value, text, appear_time, colour or None). jumps: (from, to, appear_time, label)"""
    X0, X1 = 260, W - 260
    def xv(v): return X0 + (v - lo) / (hi - lo) * (X1 - X0)
    def fn(d, t, c):
        p = ap(t, tick_at, 0.8)
        if p <= 0: return
        d.line([X0 - 40, y, X0 + (X1 - X0 + 80) * p, y], fill=INK, width=7)
        v = lo; k = 0
        while v <= hi + 1e-9:
            x = xv(v)
            if x <= X0 - 40 + (X1 - X0 + 80) * p:
                d.line([x, y - 18, x, y + 18], fill=INK, width=5)
                if k % label_every == 0: d.text((x, y + 55), str(int(v) if v == int(v) else v), font=F(B, fs), fill=MUT, anchor='mm')
            v += step; k += 1
        for (v, txt, at, col) in marks:
            if at == 'ta': at = c.get('ta') or 1e9
            if t < at: continue
            x = xv(v); d.ellipse([x - 20, y - 20, x + 20, y + 20], fill=col or b.RED)
            d.text((x, y - 70), txt, font=F(B, 60), fill=col or b.RED, anchor='mm')
        for (a, z, at, lab) in jumps:
            if at == 'ta': at = c.get('ta') or 1e9
            if t < at: continue
            xa, xz = xv(a), xv(z); mid = (xa + xz) / 2; r = abs(xz - xa) / 2
            top = y - 130
            hh = min(r * 0.6, 100)
            d.arc([min(xa, xz), top - hh, max(xa, xz), top + hh], 180, 360, fill=GREEN, width=6)
            d.text((mid, top - hh - 36), lab, font=F(B, 54), fill=GREEN, anchor='mm')
    return fn

def v_thermo(level=None, level_at=0.8, marks=(), lo=-10, hi=10, hint=False, jump=None, start=None, move=6.0):
    """marks: (temp, text, appear_time). level: mercury temp (None = hide until answer time ta)."""
    TOP, BOT = 245, 735
    def yv(v): return BOT - (v - lo) / (hi - lo) * (BOT - TOP)
    cx = 700
    def fn(d, t, c):
        # tube
        d.rounded_rectangle([cx - 36, TOP - 24, cx + 36, BOT + 24], radius=36, fill=WHITE, outline=INK, width=6)
        for v in range(lo, hi + 1):
            y = yv(v); big = (v % 5 == 0)
            d.line([cx + 40, y, cx + (80 if big else 62), y], fill=INK, width=4 if big else 3)
            if v % 2 == 0 or v == 0: d.text((cx + 125, y), str(v).replace('-', '−'), font=F(B, 34 if v else 40), fill=INK if v == 0 else MUT, anchor='mm')
        d.line([cx - 90, yv(0), cx + 90, yv(0)], fill=b.RED, width=6)
        lv = level
        ta = c.get('ta')
        if start is not None:
            mv = (ta or 1e9) if move == 'ta' else move
            lv = start if t < mv else level
        if lv is None and c.get('level') is not None and ta is not None and t >= ta: lv = c['level']
        if lv is not None and t >= level_at:
            top = yv(lv)
            d.rounded_rectangle([cx - 22, top, cx + 22, BOT + 14], radius=14, fill=(220, 38, 38))
        for (v, txt, at) in marks:
            if at == 'ta': at = c.get('ta') or 1e9
            if t < at: continue
            y = yv(v)
            d.line([cx + 190, y, cx + 330, y], fill=b.RED, width=6)
            d.polygon([(cx + 190, y), (cx + 214, y - 14), (cx + 214, y + 14)], fill=b.RED)
            d.text((cx + 350, y), txt, font=F(B, 54), fill=b.RED, anchor='lm')
        if hint:
            d.text((cx + 330, yv(7)), 'above 0', font=F(B, 50), fill=MUT, anchor='lm')
            d.text((cx + 330, yv(-7)), 'below 0', font=F(B, 50), fill=MUT, anchor='lm')
    return fn

def v_stack(lines, y0=330, gap=110, fs=88, start=0.8, step=1.5, col=None):
    def fn(d, t, c):
        for i, (txt, cl) in enumerate(lines):
            if t >= start + step * i:
                center(d, txt, y0 + gap * i, fs, fill=cl or INK, maxw=1700)
    return fn

# ---------------------------------------------------------------- slide builders
class S:  # slide
    def __init__(self, sec, kind, **kw):
        self.sec = sec; self.kind = kind; self.__dict__.update(kw)

def title(t1, t2, narr):
    return S('title', 'title', t1=t1, t2=t2, narr=[narr])

def std(sec, q, vis, lines, narr, think=False, level=None):
    return S(sec, 'std', q=q, vis=vis, lines=lines, narr=narr, think=think, level=level)

def real(head, text, calc, answer, why, narr):
    return S('real', 'real', head=head, text=text, calc=calc, answer=answer, why=why, narr=narr, think=True)

def mistake(title_, vis, wrong, why, right, narr):
    return S('mis', 'mis', q=title_, vis=vis, wrong=wrong, why=why, right=right, narr=[narr])

def recap(topic, bullets, narr):
    return S('title', 'recap', topic=topic, bullets=bullets, narr=[narr])

def timing(s):
    """sets s.dur and answer time s.ta, line times s.lt"""
    s.ta = None
    if s.kind == 'title': s.dur = max(6, say_time(s.narr[0]) + 2.5)
    elif s.kind == 'recap': s.dur = max(18, say_time(s.narr[0]) + 3)
    elif s.kind == 'mis':
        base = say_time(s.narr[0]); s.dur = max(14, base + 3); s.lt = [2.5, 2.5 + base * 0.4 + 1.5, 2.5 + base * 0.75 + 2.5]
        s.lt = [3.0, 3.0 + max(3.5, base * 0.35), 3.0 + max(3.5, base * 0.35) + max(3.5, base * 0.3)]
    elif s.think:
        q, ex = s.narr[0], s.narr[1]
        tq = 1.0 + say_time(q)
        s.tq = tq; s.ta = tq + 5.0
        s.dur = s.ta + 2.5 + say_time(ex) + 2.0
        n = len(s.lines) if s.kind == 'std' else 0
        s.lt = [s.ta + 0.0] + [s.ta + 2.5 + k * max(2.5, say_time(ex) / max(n, 1)) for k in range(1, n)]
    else:
        base = sum(say_time(x) for x in s.narr)
        s.dur = max(7, base + 3)
        n = len(s.lines)
        s.lt = [1.2 + k * (s.dur - 3.2) / max(n, 1) for k in range(n)] if n else []
    return s

SLOTS = {0: [], 1: [850], 2: [855, 950], 3: [815, 895, 975], 4: [740, 825, 910, 995]}
SIZES = {1: [76], 2: [72, 58], 3: [64, 58, 56], 4: [64, 58, 56, 54]}

def render(s, t):
    setsec(s.sec)
    im, d = canvas()
    c = {'ta': s.ta, 'level': getattr(s, 'level', None)}
    if s.kind == 'title':
        logo_left(d, 80, 50, 90)
        center(d, s.t1, 450 if not s.t2 else 410, 100)
        if s.t2: center(d, s.t2, 540, 100)
    elif s.kind == 'recap':
        logo_left(d, 80, 50, 90)
        center(d, 'Let’s recap', 230, 100); center(d, s.topic, 335, 46, fill=MUT)
        f = F(B, 48); y = 450
        for i, txt in enumerate(s.bullets):
            lines = wrap(txt, f, 1400)
            if ap(t, 2.0 + 3.5 * i, 0.5) > 0:
                d.ellipse([210, y + 8, 244, y + 42], fill=b.BLUE)
                for j, l in enumerate(lines): d.text((280, y + 25 + j * 62), l, font=f, fill=INK, anchor='lm')
            y += len(lines) * 62 + 36
    elif s.kind == 'real':
        center(d, s.head, 150, 76)
        f = F(B, 54); y = 265
        for l in wrap(s.text, f, 1500):
            d.text((W / 2, y), l, font=f, fill=INK, anchor='mm'); y += 72
        tq = s.tq
        if t >= tq - 1.0: center(d, s.calc, 560, 104, fill=b.BLUE)
        if tq <= t < s.ta: center(d, 'Think… %d' % (int(s.ta - t) + 1), 730, 84, fill=b.RED)
        if t >= s.ta: center(d, 'Answer: ' + s.answer, 730, 80, fill=GREEN)
        if t >= s.ta + 3.0: center(d, s.why, 880, 56, fill=GREEN, maxw=W - 240)
    elif s.kind == 'mis':
        question_bar(d, s.q)
        s.vis(d, t, c)
        if t >= s.lt[0]: center(d, s.wrong, 800, 60, fill=MUT, maxw=W - 200)
        if t >= s.lt[1]: center(d, s.why, 890, 56, fill=INK, maxw=W - 240)
        if t >= s.lt[2]: center(d, s.right, 980, 66, fill=GREEN, maxw=W - 200)
    else:
        if s.q: question_bar(d, s.q)
        s.vis(d, t, c)
        n = len(s.lines)
        if s.think:
            if s.tq <= t < s.ta: center(d, 'Think… %d' % (int(s.ta - t) + 1), 800, 84, fill=b.RED)
            shown = [(i, l) for i, l in enumerate(s.lines) if t >= s.lt[i]]
        else:
            shown = [(i, l) for i, l in enumerate(s.lines) if t >= s.lt[i]]
        if n:
            ys = SLOTS[n]; sz = SIZES[n]
            for i, l in shown:
                txt, col = l if isinstance(l, tuple) else (l, INK)
                center(d, txt, ys[i], sz[i], fill=col, maxw=W - 200)
    return im

def last_frame(s, name):
    render(s, s.dur - 0.05).save(name)

def build(slides, outdir, tag):
    os.makedirs(outdir, exist_ok=True)
    tot = 0
    for i, s in enumerate(slides, 1):
        timing(s); tot += s.dur
        s.png = f'{outdir}/{tag}_s{i:02d}.png'; last_frame(s, s.png)
        if s.kind == 'std' and s.think or s.kind == 'real':
            render(s, s.tq + 2.0).save(f'{outdir}/{tag}_think{i:02d}.png')
    return tot

def sheets(slides, outdir, tag):
    from PIL import Image
    fs = [f'{outdir}/{tag}_s{i:02d}.png' for i in range(1, len(slides) + 1)]
    for k, chunk in enumerate([fs[0:8], fs[8:14], fs[14:]]):
        ims = [Image.open(f).resize((960, 540)) for f in chunk]
        rows = (len(ims) + 1) // 2
        S_ = Image.new('RGB', (1920, rows * 540), 'white')
        for i, im in enumerate(ims): S_.paste(im, ((i % 2) * 960, (i // 2) * 540))
        S_.save(f'{outdir}/{tag}_sheet{k + 1}.png')

def make_doc(slides, name, heading, question):
    from docx import Document
    from docx.shared import Inches, Pt
    d = Document(); d.styles['Normal'].font.name = 'Calibri'; d.styles['Normal'].font.size = Pt(12)
    d.add_heading(heading, 0)
    d.add_paragraph(question + ' Each slide image shows the final frame of the slide. Narration is spoken only and is not written on the slides. Edit the narration under each slide and send the file back.')
    for i, s in enumerate(slides, 1):
        lab = {'title': 'Title', 'recap': "Let's recap"}.get(s.kind) or {'learn': "Let's learn", 'ex': 'Example', 'turn': 'Your turn', 'real': 'Real life', 'mis': 'Common mistake'}[s.sec]
        d.add_heading(f'Slide {i}: {lab} ({int(round(s.dur))} s)', 1)
        d.add_picture(s.png, width=Inches(5.6))
        if len(s.narr) == 2 and (s.kind == 'real' or s.think):
            txt = s.narr[0] + ' [Pause 5 seconds] ' + s.narr[1]
        else: txt = ' '.join(s.narr)
        p = d.add_paragraph(); r = p.add_run('Narration: '); r.bold = True; p.add_run(txt)
    d.save(name)
