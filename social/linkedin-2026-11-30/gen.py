# Images for the LinkedIn posts of 1-3 Dec 2026. Follows social/atmosphere/ATMOSPHERE.md:
# one subject rebuilt from one unit on a grid, highlight = the image's own units recoloured,
# no star, no glow/grain, no pattern. Real figures come from site/proof/figures.json; others are labelled sample.
import numpy as np, json
from PIL import Image, ImageDraw, ImageFont
from atmos import *
B = '/home/claude/describe-brand-system'; F = B + '/decisions/fonts/'
NAVY, BRASS, GREY, DGREY = '#092052', '#D9AE62', '#64748B', '#8A99B0'
FIG = json.load(open(B + '/site/proof/figures.json'))

def bars_tone(W, H, vals, x0, x1, base, top, gapf=0.28):
    t = np.zeros((H, W)); n = len(vals); step = (x1 - x0) / n; boxes = []
    for k, v in enumerate(vals):
        a = int(x0 + k * step + step * gapf / 2); b = int(x0 + (k + 1) * step - step * gapf / 2)
        h = int((base - top) * v); t[base - h:base, a:b] = 1.0; boxes.append((a, base - h, b, base))
    return t, boxes

def mask_box(shape, box):
    m = np.zeros(shape, bool); a, b, c, d = box; m[b:d, a:c] = True; return m

def label(im, xy, text, color, size=15, anchor='la', font='IBMPlexMono-Medium.ttf'):
    S = 2; W, H = im.size; big = im.resize((W * S, H * S), Image.LANCZOS); d = ImageDraw.Draw(big)
    f = ImageFont.truetype(F + font, size * S)
    d.text((xy[0] * S, xy[1] * S), text, font=f, fill=hexrgb(color), anchor=anchor)
    return big.resize((W, H), Image.LANCZOS)


CORAL = '#E5484D'

def dotgrid(W, H, n, cols, cell, x0, y0, colour_of, size_of):
    S = 2; p = {k: hexrgb(v) for k, v in PALETTES['light'].items()}
    big = Image.new('RGB', (W * S, H * S), p['ground']); d = ImageDraw.Draw(big)
    for k in range(n):
        j, i = divmod(k, cols); cx, cy = (x0 + i * cell + cell / 2) * S, (y0 + j * cell + cell / 2) * S
        c, r = colour_of(k, p), size_of(k) * S
        if c is None: d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=p['lo'], width=S)
        else: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    return big.resize((W, H), Image.LANCZOS)


# S1: UCI Online Retail, 11-30 Nov 2011 (figures from the post): a normal day = 100, Black Friday 117, Mon 14 Nov 278
def s1():
    W, H = 1080, 700
    t, bx = bars_tone(W, H, [100/278, 117/278, 1.0], 150, 930, 560, 110, gapf=0.4)
    acc = mask_box(t.shape, bx[2])
    im = ascii(t * 0.95, PALETTES['navy'], seed=11, accent=acc)
    for (a, top, b, _), big, sub in zip(bx, ['100', '+17%', '+178%'], ['A NORMAL DAY', 'BLACK FRIDAY', 'MON 14 NOV']):
        im = label(im, ((a + b) / 2, top - 58), big, BRASS if sub.startswith('MON') else '#E6EFFF', 36, 'ma')
        im = label(im, ((a + b) / 2, 584), sub, DGREY, 16, 'ma')
    im = label(im, (540, 640), 'SALES PER DAY · 11-30 NOV 2011', DGREY, 14, 'ma')
    im.save('s1_img.png')

# S2: gross to net, sample: 100,000 - refunds 7,000 - returns in 30 days 6,500 = 86,500
def s2():
    W, H = 1080, 680; t = np.zeros((H, W)); acc = np.zeros((H, W), bool); sc = 760 / 100000; x0 = 200
    rows = [('GROSS', 0, 100000, 0.5), ('REFUNDS', 93000, 7000, 0.85), ('RETURNS, 30 DAYS', 86500, 6500, 0.85), ('NET', 0, 86500, 0.9)]
    for r, (_, s, v, tn) in enumerate(rows):
        y = 70 + r * 140; t[y:y + 70, x0 + int(s * sc):x0 + int((s + v) * sc)] = tn
    acc[70 + 3 * 140:70 + 3 * 140 + 70, :] = True
    im = pixels(t, PALETTES['light'], cell=10, gap=2, accent=acc)
    for r, (n, s, v, _) in enumerate(rows):
        y = 70 + r * 140
        im = label(im, (x0, y - 30), n, NAVY if r == 3 else GREY, 15)
        im = label(im, (x0 + int((s + v) * sc) + 14, y + 22), ('−' if r in (1, 2) else '') + f'{v:,}', NAVY, 20)
    im = label(im, (540, 640), 'SAMPLE STORE, NOT REAL DATA', GREY, 14, 'ma')
    im.save('s2_img.png')

# S3: three discount groups, sample: dots = units sold; new customers recoloured; margin left under each
def s3():
    W, H = 1080, 700; S = 2; p = {k: hexrgb(v) for k, v in PALETTES['light'].items()}
    big = Image.new('RGB', (W * S, H * S), p['ground']); d = ImageDraw.Draw(big)
    groups = [(110, 0.20, '38%'), (160, 0.25, '27%'), (240, 0.18, '12%')]; cell = 16; cols = 10
    xs = [110, 430, 750]
    for (n, new, _), x0 in zip(groups, xs):
        k_new = int(n * new)
        for k in range(n):
            j, i = divmod(k, cols); cx, cy = (x0 + i * cell + 8) * S, (560 - j * cell - 8) * S
            c = p['accent'] if k < k_new else lerp(p['lo'], p['hi'], 0.4); r = (5.4 if k < k_new else 4.2) * S
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    im = big.resize((W, H), Image.LANCZOS)
    for (n, new, m), x0, nm in zip(groups, xs, ['UNDER 10% OFF', '10-25% OFF', 'OVER 25% OFF']):
        im = label(im, (x0, 584), nm, NAVY, 16)
        im = label(im, (x0, 610), f'{n} UNITS · MARGIN {m}', GREY, 14)
        im = label(im, (x0, 632), f'NEW CUSTOMERS {int(new*100)}%', NAVY, 14)
    im = label(im, (110, 24), 'SAMPLE · DARK DOTS = FIRST-TIME CUSTOMERS', GREY, 14)
    im.save('s3_img.png')

# S4: one number in three states: forecast (dots only), so far (part filled), final (filled); final recoloured
def s4():
    W, H = 1080, 640; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    for r, f in enumerate([0.0, 0.62, 1.0]):
        y = 90 + r * 170
        t[y:y + 80, 330:990] = 0.25
        t[y:y + 80, 330:330 + int(660 * f)] = 0.9
    acc[90 + 340:90 + 340 + 80, :] = True
    im = ascii(t, PALETTES['navy'], seed=8, accent=acc, faint=None)
    for r, n in enumerate(['FORECAST', 'SO FAR', 'FINAL']):
        im = label(im, (90, 90 + r * 170 + 28), n, BRASS if r == 2 else '#E6EFFF', 22)
    im = label(im, (330, 40), 'THE SAME NUMBER, THREE STATES', DGREY, 14)
    im.save('s4_img.png')

# S5: 1,000 Black Friday orders as dots (sample); first-time customers recoloured
def s5():
    W, H = 1080, 640; cols, rows, cell = 50, 20, 18; x0, y0 = 90, 30
    rng = np.random.default_rng(12); first = set(rng.choice(1000, 230, replace=False).tolist())
    S = 2; p = {k: hexrgb(v) for k, v in PALETTES['light'].items()}
    big = Image.new('RGB', (W * S, H * S), p['ground']); d = ImageDraw.Draw(big)
    for k in range(1000):
        j, i = divmod(k, cols); cx, cy = (x0 + i * cell + 9) * S, (y0 + j * cell + 9) * S
        c = p['accent'] if k in first else lerp(p['lo'], p['hi'], 0.4); r = (5.4 if k in first else 4.2) * S
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    im = big.resize((W, H), Image.LANCZOS)
    im = label(im, (x0, y0 + rows * cell + 28), '1,000 BLACK FRIDAY ORDERS · SAMPLE', GREY, 15)
    im = label(im, (x0, y0 + rows * cell + 54), '230 FROM FIRST-TIME CUSTOMERS: THE JANUARY LIST', NAVY, 15)
    im.save('s5_img.png')

# N1: eight MEAL tasks as bars; the ones a script can do drawn in digits, the three that stay human recoloured
def n1():
    W, H = 1080, 720; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    lens = [0.9, 0.75, 0.85, 0.7, 0.8, 0.6, 0.7, 0.55]; human = {5, 6, 7}
    for k, v in enumerate(lens):
        y = 60 + k * 76; x1 = 990; x0 = x1 - int(760 * v)   # right-aligned for RTL reading
        t[y:y + 44, x0:x1] = 0.85 if k in human else 0.45
        if k in human: acc[y:y + 44, x0:x1] = True
    im = ascii(t, PALETTES['navy'], seed=6, accent=acc)
    for k in range(8): im = label(im, (90, 60 + k * 76 + 12), f'{k + 1:02d}', BRASS if k in human else DGREY, 18)
    im.save('n1_img.png')

# N2: a five-question checklist as cells; question 4 (do the numbers match last quarter?) recoloured
def n2():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    for r in range(5):
        y = 60 + r * 120
        t[y:y + 72, 830:902] = 0.9                       # tick box on the right (RTL)
        t[y + 12:y + 60, 130 + r * 30:800] = 0.35
        if r == 3: acc[y:y + 72, 120:910] = True; t[y + 12:y + 60, 130 + r * 30:800] = 0.6
    im = pixels(t, PALETTES['light'], cell=12, gap=2, accent=acc)
    for r in range(5): im = label(im, (940, 60 + r * 120 + 22), str(r + 1), NAVY if r == 3 else GREY, 24)
    im.save('n2_img.png')

if __name__ == '__main__':
    for f in (s1, s2, s3, s4, s5, n1, n2): f()
