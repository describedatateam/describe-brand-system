# Images for the LinkedIn posts of 17-19 Nov 2026. Follows social/atmosphere/ATMOSPHERE.md:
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


# R1: 1,000 dots = £328,713 sold; the 42 that came back (4.2%) recoloured brass, the rest kept
def r1():
    W, H = 1080, 640; cols, rows, cell = 50, 20, 18; x0, y0 = 90, 40
    S = 2; p = {k: hexrgb(v) for k, v in PALETTES['light'].items()}
    big = Image.new('RGB', (W * S, H * S), p['ground']); d = ImageDraw.Draw(big)
    for k in range(1000):
        j, i = divmod(k, cols); cx, cy = (x0 + i * cell + 9) * S, (y0 + j * cell + 9) * S
        back = k >= 1000 - 42
        c = p['accent'] if back else lerp(p['lo'], p['hi'], 0.45); r = (5.2 if back else 4.2) * S
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    im = big.resize((W, H), Image.LANCZOS)
    im = label(im, (x0, y0 + rows * cell + 30), '1,000 DOTS = £328,713 SOLD IN THE WEEK', GREY, 15)
    im = label(im, (x0, y0 + rows * cell + 56), '42 CAME BACK WITHIN 30 DAYS (4.2%)', NAVY, 15)
    im.save('r1_img.png')

# C1: four-line worksheet for last year's Black Friday week; line 4 (returns) is the one that matters most
def c1():
    W, H = 1080, 640; t = np.zeros((H, W)); rows = []
    for r in range(4):
        y = 60 + r * 140; rows.append(y)
        t[y:y + 108, 90:114] = 0.85
        t[y:y + 108, 560:990] = 0.15
    acc = mask_box(t.shape, (80, rows[3] - 4, 120, rows[3] + 112))
    im = pixels(t, PALETTES['light'], cell=12, gap=2, accent=acc)
    im = label(im, (560, 26), 'LAST YEAR, BLACK FRIDAY WEEK', GREY, 15)
    for r, n in enumerate(['1 REVENUE, NET OF RETURNS', '2 NUMBER OF ORDERS', '3 AVERAGE ORDER VALUE', '4 RETURNS, NEXT 30 DAYS']):
        im = label(im, (134, rows[r] + 44), n, NAVY, 17)
    im.save('c1_img.png')

# C2: ten words, each with an empty definition line drawn in digits; "REVENUE" recoloured
def c2():
    W, H = 1080, 760; words = ['CUSTOMER', 'REVENUE', 'ORDER', 'LATE', 'ACTIVE', 'REFUND', 'MARGIN', 'CHURN', 'LEAD', 'REPEAT']
    t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    for k in range(10):
        y = 30 + k * 72; t[y + 14:y + 40, 380:990] = 0.35
        if k == 1: acc[y + 14:y + 40, 380:990] = True; t[y + 14:y + 40, 380:990] = 0.75
    im = ascii(t, PALETTES['navy'], seed=21, accent=acc)
    for k, w in enumerate(words):
        im = label(im, (90, 30 + k * 72 + 14), f'{k + 1:02d} {w}', BRASS if k == 1 else '#E6EFFF', 20)
    im.save('c2_img.png')

# R2: revenue +7% split into orders, items per order and price (the post's worked example)
def r2():
    W, H = 1080, 720
    t, bx = bars_tone(W, H, [1.0, 0.03, 0.03, 1.0], 110, 970, 600, 110, gapf=0.4)
    for a, b_, c, d in (bx[1], bx[2]): t[d - 12:d, a:c] = 1.0
    acc = mask_box(t.shape, bx[3])
    im = ascii(t * 0.95, PALETTES['navy'], seed=14, accent=acc)
    for (a, top, b, _), big, sub in zip(bx, ['+7%', '0%', '0%', '+7%'], ['REVENUE', 'ORDERS', 'ITEMS / ORDER', 'PRICE']):
        im = label(im, ((a + b) / 2, min(top, 588) - 60), big, '#E6EFFF', 38, 'ma')
        im = label(im, ((a + b) / 2, 630), sub, DGREY, 16, 'ma')
    im = label(im, (540, 676), 'WORKED EXAMPLE, NOT REAL DATA', DGREY, 14, 'ma')
    im.save('r2_img.png')

# C3: a month of orders as dots (sample); the ones tagged as AI-assistant traffic recoloured
def c3():
    W, H = 1080, 640; r = np.random.default_rng(31); cols, rows, cell = 45, 22, 20; x0, y0 = 90, 40
    S = 2; p = {k: hexrgb(v) for k, v in PALETTES['light'].items()}
    big = Image.new('RGB', (W * S, H * S), p['ground']); d = ImageDraw.Draw(big)
    tagged = set(r.choice(cols * rows, 23, replace=False).tolist())
    for k in range(cols * rows):
        j, i = divmod(k, cols); cx, cy = (x0 + i * cell + 10) * S, (y0 + j * cell + 10) * S
        c = p['accent'] if k in tagged else lerp(p['lo'], p['hi'], 0.45); rr = (5.6 if k in tagged else 4.4) * S
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=c)
    im = big.resize((W, H), Image.LANCZOS)
    im = label(im, (x0, y0 + rows * cell + 28), 'ONE MONTH OF ORDERS · SAMPLE', GREY, 15)
    im = label(im, (x0, y0 + rows * cell + 54), 'TAGGED: CAME FROM AN AI ASSISTANT', NAVY, 15)
    im.save('c3_img.png')

# N1: what the diagnostic looks at: scattered sources -> ruled indicators -> one route; the route in brass
def n1():
    W, H = 1080, 760; t = np.zeros((H, W)); r = np.random.default_rng(4)
    for k in range(9):
        a, b = int(r.integers(70, 250)), int(r.integers(60, 600)); w, h = int(r.integers(60, 110)), int(r.integers(40, 90))
        t[b:b + h, a:a + w] = r.uniform(0.35, 0.8)
    for k in range(10): t[80 + k * 56:80 + k * 56 + 36, 420:660] = 0.6
    t[200:560, 770:1000] = 0.9
    acc = mask_box(t.shape, (770, 200, 1000, 560))
    im = pixels(t, PALETTES['navy'], cell=12, gap=2, accent=acc)
    for x, n in ((70, '01'), (420, '02'), (770, '03')): im = label(im, (x, 700), n, BRASS if n == '03' else DGREY, 22)
    im.save('n1_img.png')

# N2: one small team (brass column) next to the list of MEAL duties as bars (illustrative)
def n2():
    W, H = 1080, 760; t = np.zeros((H, W))
    t[90:650, 90:170] = 0.9
    for k, v in enumerate([0.9, 0.7, 0.8, 0.55, 0.95, 0.65, 0.75, 0.5]): t[90 + k * 72:90 + k * 72 + 44, 260:260 + int(720 * v)] = 0.75
    acc = mask_box(t.shape, (90, 90, 170, 650))
    im = dots(t, PALETTES['light'], cell=12, accent=acc)
    im.save('n2_img.png')

if __name__ == '__main__':
    for f in (r1, c1, c2, r2, c3, n1, n2): f()
