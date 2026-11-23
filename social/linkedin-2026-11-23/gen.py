# Images for the LinkedIn posts of 24-26 Nov 2026. Follows social/atmosphere/ATMOSPHERE.md:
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

# P1: 569 customers of Black Friday week 2011 (UCI Online Retail); 79 new recoloured navy; the £8,438 one coral
def p1():
    W, H = 1080, 640; cols, cell = 38, 22; x0, y0 = 122, 30
    rng = np.random.default_rng(7); new = set(rng.choice(569, 79, replace=False).tolist()); top = sorted(new)[40]
    col = lambda k, p: hexrgb(CORAL) if k == top else (p['accent'] if k in new else lerp(p['lo'], p['hi'], 0.4))
    im = dotgrid(W, H, 569, cols, cell, x0, y0, col, lambda k: 7.5 if k == top else (5.6 if k in new else 4.4))
    rows = -(-569 // cols)
    im = label(im, (x0, y0 + rows * cell + 26), '569 CUSTOMERS IN BLACK FRIDAY WEEK', GREY, 15)
    im = label(im, (x0, y0 + rows * cell + 52), '79 NEW (14%) · £33,686 BETWEEN THEM', NAVY, 15)
    im = label(im, (x0, y0 + rows * cell + 78), '1 SPENT £8,438 OVER 6 ORDERS', CORAL, 15)
    im.save('p1_img.png')

# K1: the 10am check, sample: this year (full) vs same hour last year (dim) for the four numbers; errors recoloured
def k1():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    vals = [(0.62, 0.74), (0.70, 0.72), (0.40, 0.66), (0.80, 0.22)]
    for r, (now, last) in enumerate(vals):
        y = 70 + r * 160
        t[y:y + 30, 330:330 + int(620 * last)] = 0.3
        t[y + 40:y + 78, 330:330 + int(620 * now)] = 0.9
    acc[70 + 3 * 160 + 40:70 + 3 * 160 + 78, 330:950] = True
    im = ascii(t, PALETTES['navy'], seed=9, accent=acc)
    for r, n in enumerate(['1 ORDERS', '2 AVG ORDER', '3 STOCK LEFT', '4 CHECKOUT ERRORS']):
        im = label(im, (90, 70 + r * 160 + 30), n, BRASS if r == 3 else '#E6EFFF', 19)
    im = label(im, (330, 20), 'DIM: SAME HOUR LAST YEAR · BRIGHT: TODAY', DGREY, 14)
    im = label(im, (540, 668), 'SAMPLE, NOT REAL DATA', DGREY, 14, 'ma')
    im.save('k1_img.png')

# K2: sample 1,000 human visits + 250 non-human (outlined) ; 25 orders recoloured navy
def k2():
    W, H = 1080, 660; cols, cell = 50, 18; x0, y0 = 90, 30
    rng = np.random.default_rng(3); human = rng.permutation(1250)[:1000]; hs = set(human.tolist())
    orders = set(human[:25].tolist())
    col = lambda k, p: p['accent'] if k in orders else (lerp(p['lo'], p['hi'], 0.4) if k in hs else None)
    im = dotgrid(W, H, 1250, cols, cell, x0, y0, col, lambda k: 5.8 if k in orders else 4.0)
    yb = y0 + 25 * cell + 24
    im = label(im, (x0, yb), 'SAMPLE · 1,000 PEOPLE (FILLED) + 250 BOT VISITS (OUTLINE)', GREY, 15)
    im = label(im, (x0, yb + 26), '25 ORDERS: 2.5% OF PEOPLE · 2.0% OF ALL VISITS', NAVY, 15)
    im.save('k2_img.png')

# P2: one bestseller, sample: price 40 = cost 22 + shipping 6 + fees 3% + what's left; again at 30% off
def p2():
    W, H = 1080, 620; t = np.zeros((H, W)); acc = np.zeros((H, W), bool); sc = 820 / 40; x0 = 130
    rows = [(40, 1.20, 10.80), (28, 0.84, -0.84)]
    for r, (price, fee, left) in enumerate(rows):
        y = 90 + r * 250; x = x0
        for k, (v, tn) in enumerate([(22, 0.9), (6, 0.6), (fee, 0.4)]):
            w = int(v * sc); t[y:y + 90, x:x + max(w, 10) - 6] = tn; x += w
        if left > 0: t[y:y + 90, x:x + int(left * sc)] = 0.2
    im = ascii(t, PALETTES['navy'], seed=5, accent=acc)
    for r, (price, fee, left) in enumerate(rows):
        y = 90 + r * 250
        im = label(im, (x0, y - 40), ('FULL PRICE £40' if r == 0 else '30% OFF £28'), '#E6EFFF', 19)
        im = label(im, (x0 + 4, y + 104), 'COST £22 · SHIPPING £6 · FEES £%.2f' % fee, DGREY, 14)
        im = label(im, (950, y + 30), ('£%.2f' % left).replace('£-', '−£'), CORAL if left < 0 else BRASS, 28, 'ra')
    im = label(im, (540, 590), 'SAMPLE PRODUCT, NOT REAL DATA', DGREY, 14, 'ma')
    im.save('p2_img.png')

# K3: a sample year of one key number, month by month; the spike and the dip recoloured, each with its one line
def k3():
    W, H = 1080, 700
    v = [0.52, 0.55, 0.92, 0.6, 0.58, 0.62, 0.57, 0.6, 0.63, 0.3, 0.66, 0.72]
    t, bx = bars_tone(W, H, v, 90, 990, 560, 150, gapf=0.3)
    acc = mask_box(t.shape, bx[2]) | mask_box(t.shape, bx[9])
    im = pixels(t * 0.75, PALETTES['light'], cell=12, gap=2, accent=acc)
    for k, m in enumerate('JFMAMJJASOND'):
        a, _, b, _ = bx[k]; im = label(im, ((a + b) / 2, 580), m, NAVY if k in (2, 9) else GREY, 16, 'ma')
    a, top, b, _ = bx[2]; im = label(im, (a, top - 40), 'MAR: A BIG CLIENT', NAVY, 15)
    a, top, b, _ = bx[9]; im = label(im, (b, 200), 'OCT: SUPPLIER PROBLEM', NAVY, 15, 'ra')
    im = label(im, (540, 640), 'SAMPLE YEAR, NOT REAL DATA', GREY, 14, 'ma')
    im.save('k3_img.png')

# N1: an indicator reference sheet: six columns, rows as cells; the denominator column recoloured
def n1():
    W, H = 1080, 720; t = np.zeros((H, W)); cols = ['DEFINITION', 'NUMERATOR', 'DENOMINATOR', 'SOURCE', 'BREAKDOWN', 'WHEN']
    xs = [90 + k * 152 for k in range(6)]
    for r in range(6):
        y = 120 + r * 88
        for k, x in enumerate(xs): t[y:y + 60, x:x + 136] = 0.85 if k == 2 else (0.55 if k == 0 else 0.4)
    acc = mask_box(t.shape, (xs[2], 110, xs[2] + 136, 120 + 6 * 88))
    im = pixels(t, PALETTES['navy'], cell=12, gap=2, accent=acc)
    for k, (x, c) in enumerate(zip(xs, cols)): im = label(im, (x, 74), c, BRASS if k == 2 else DGREY, 14)
    im = label(im, (90, 680), 'ONE ROW PER INDICATOR', DGREY, 14)
    im.save('n1_img.png')

# N2: one indicator, three denominators (sample): 70%, 65%, 56%
def n2():
    W, H = 1080, 700
    t, bx = bars_tone(W, H, [0.70, 0.65, 0.56], 120, 960, 560, 90, gapf=0.35)
    im = dots(t, PALETTES['light'], cell=12)
    for (a, top, b, _), big, sub, frac in zip(bx, ['70%', '65%', '56%'], ['ENDLINE ANSWERS', 'BOTH SURVEYS', 'ALL REGISTERED'], ['112 / 160', '91 / 140', '112 / 200']):
        im = label(im, ((a + b) / 2, top - 62), big, NAVY, 38, 'ma')
        im = label(im, ((a + b) / 2, 584), sub, NAVY, 16, 'ma')
        im = label(im, ((a + b) / 2, 612), frac, GREY, 15, 'ma')
    im = label(im, (540, 666), 'SAMPLE PROGRAMME, NOT REAL DATA', GREY, 14, 'ma')
    im.save('n2_img.png')

if __name__ == '__main__':
    for f in (p1, k1, k2, p2, k3, n1, n2): f()
