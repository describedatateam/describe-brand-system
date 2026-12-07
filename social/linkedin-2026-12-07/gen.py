# Images for the LinkedIn posts of 8-10 Dec 2026. Same rules as social/atmosphere/ATMOSPHERE.md:
# one subject built from one unit, highlight = the image's own units recoloured, no star, no glow/grain, no pattern.
# Real figures are the ones quoted in each post; everything else is labelled sample or illustration.
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from atmos import *
B = '/home/claude/describe-brand-system'; F = B + '/decisions/fonts/'
NAVY, BRASS, GREY, DGREY, BLUE = '#092052', '#D9AE62', '#64748B', '#8A99B0', '#0F58E5'

def bars_tone(W, H, vals, x0, x1, base, top, gapf=0.28, tn=1.0):
    t = np.zeros((H, W)); n = len(vals); step = (x1 - x0) / n; boxes = []
    for k, v in enumerate(vals):
        a = int(x0 + k * step + step * gapf / 2); b = int(x0 + (k + 1) * step - step * gapf / 2)
        h = int((base - top) * v); t[base - h:base, a:b] = tn; boxes.append((a, base - h, b, base))
    return t, boxes

def mask_box(shape, box):
    m = np.zeros(shape, bool); a, b, c, d = box; m[b:d, a:c] = True; return m

def label(im, xy, text, color, size=15, anchor='la', font='IBMPlexMono-Medium.ttf'):
    S = 2; W, H = im.size; big = im.resize((W * S, H * S), Image.LANCZOS); d = ImageDraw.Draw(big)
    f = ImageFont.truetype(F + font, size * S)
    d.text((xy[0] * S, xy[1] * S), text, font=f, fill=hexrgb(color), anchor=anchor)
    return big.resize((W, H), Image.LANCZOS)

# C1: UCI Online Retail fallback from the post: ordinary week vs Cyber Week, average order £552 vs £465 (-22.6% sales)
def c1():
    W, H = 1080, 700
    t, bx = bars_tone(W, H, [1.0, 1 - 0.226], 250, 830, 540, 120, gapf=0.45, tn=0.95)
    acc = mask_box(t.shape, bx[1])
    im = ascii(t, PALETTES['navy'], seed=21, accent=acc)
    for (a, top, b, _), big, sub, c in zip(bx, ['100', '−22.6%'], ['A WEEK, 4 WEEKS EARLIER', 'CYBER WEEK'], ['#E6EFFF', BRASS]):
        im = label(im, ((a + b) / 2, top - 58), big, c, 36, 'ma')
        im = label(im, ((a + b) / 2, 566), sub, DGREY, 16, 'ma')
    im = label(im, ((bx[0][0] + bx[0][2]) / 2, 594), 'AVG ORDER £552', DGREY, 15, 'ma')
    im = label(im, ((bx[1][0] + bx[1][2]) / 2, 594), 'AVG ORDER £465', BRASS, 15, 'ma')
    im = label(im, (540, 650), 'SALES, SAME 3-DAY BASIS · UCI ONLINE RETAIL 2010-11', DGREY, 14, 'ma')
    im.save('c1_img.png')

# C2: days of stock left at the Black Friday rate for 12 products (sample); a line at 16 days = 24 Dec; short ones recoloured
def c2():
    W, H = 1080, 720; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    days = [31, 9, 24, 44, 12, 19, 6, 27, 38, 14, 22, 52]; x0, sc = 200, 14
    for k, d in enumerate(days):
        y = 40 + k * 50; w = min(int(d * sc), 820)
        t[y:y + 30, x0:x0 + w] = 0.9 if d < 16 else 0.45
        if d < 16: acc[y:y + 30, x0:x0 + w] = True
    xl = x0 + 16 * sc; t[30:640, xl:xl + 3] = 0.8
    im = pixels(t, PALETTES['light'], cell=10, gap=2, accent=acc)
    for k, d in enumerate(days):
        y = 40 + k * 50
        im = label(im, (x0 - 24, y + 6), f'P{k + 1:02d}', NAVY if d < 16 else GREY, 15, 'ra')
        im = label(im, (x0 + min(int(d * sc), 820) + 12, y + 6), f'{d}d', NAVY if d < 16 else GREY, 15)
    im = label(im, (xl + 10, 646), '24 DEC', NAVY, 15)
    im = label(im, (x0, 680), 'SAMPLE · DAYS OF STOCK AT BLACK FRIDAY PACE', GREY, 14)
    im.save('c2_img.png')

# C3: 400 visits as dots (illustration). Filled = arrived from an AI tool (counted). Ringed = AI "helped along" (depends on definition).
def c3():
    W, H = 1080, 700; cols, rows, cell = 40, 10, 22; x0, y0 = 100, 60
    rng = np.random.default_rng(5); ids = rng.permutation(400)
    referred = set(ids[:36].tolist()); influenced = set(ids[36:150].tolist())
    S = 2; p = {k: hexrgb(v) for k, v in PALETTES['light'].items()}
    big = Image.new('RGB', (W * S, H * S), p['ground']); d = ImageDraw.Draw(big)
    for k in range(400):
        j, i = divmod(k, cols); cx, cy = (x0 + i * cell + 11) * S, (y0 + j * cell * 2 + 11) * S
        if k in referred: r = 6.5 * S; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=p['accent'])
        elif k in influenced: r = 6 * S; d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=p['hi'], width=int(1.6 * S))
        else: r = 4 * S; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=p['lo'])
    im = big.resize((W, H), Image.LANCZOS)
    im = label(im, (x0, 520), 'FILLED = ARRIVED FROM AN AI TOOL: COUNTED', NAVY, 16)
    im = label(im, (x0, 550), 'RINGED = AI HELPED SOMEWHERE: DEPENDS ON THE DEFINITION', BLUE, 16)
    im = label(im, (x0, 600), 'ILLUSTRATION, NOT DATA', GREY, 14)
    im.save('c3_img.png')

# C4: growth on Cyber Monday as quoted in the post (Adobe): all online spend +9.5%, buy now pay later +6.0%
def c4():
    W, H = 1080, 700
    t, bx = bars_tone(W, H, [1.0, 6.0 / 9.5], 250, 830, 540, 130, gapf=0.45, tn=0.95)
    acc = mask_box(t.shape, bx[1])
    im = ascii(t, PALETTES['navy'], seed=31, accent=acc)
    for (a, top, b, _), big, sub, c in zip(bx, ['+9.5%', '+6.0%'], ['ALL ONLINE SPEND', 'BUY NOW, PAY LATER'], ['#E6EFFF', BRASS]):
        im = label(im, ((a + b) / 2, top - 58), big, c, 36, 'ma')
        im = label(im, ((a + b) / 2, 566), sub, DGREY, 16, 'ma')
    im = label(im, ((bx[1][0] + bx[1][2]) / 2, 594), 'RECORD $1.10B', BRASS, 15, 'ma')
    im = label(im, (540, 650), 'US CYBER MONDAY VS LAST YEAR · ADOBE, AS QUOTED', DGREY, 14, 'ma')
    im.save('c4_img.png')

# C5: two groups of brands over 8 quarters (sample). Adopted the tool at Q5; the gap was already there before.
def c5():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    a = [0.52, 0.56, 0.60, 0.64, 0.69, 0.74, 0.79, 0.84]; b = [0.40, 0.42, 0.44, 0.46, 0.48, 0.50, 0.52, 0.54]
    x0, step, base, top = 140, 100, 560, 80
    for q in range(8):
        for v, off, tn, hl in ((a[q], 8, 0.9, True), (b[q], 50, 0.4, False)):
            xa = x0 + q * step + off; h = int((base - top) * v)
            t[base - h:base, xa:xa + 34] = tn
            if hl and q < 4: acc[base - h:base, xa:xa + 34] = True
    xl = x0 + 4 * step - 4; t[60:base + 10, xl:xl + 3] = 0.8
    im = pixels(t, PALETTES['light'], cell=8, gap=2, accent=acc)
    for q in range(8): im = label(im, (x0 + q * step + 42, 578), f'Q{q + 1}', GREY, 15, 'ma')
    im = label(im, (xl + 10, 60), 'TOOL ADOPTED', NAVY, 15)
    im = label(im, (x0, 618), 'LEFT BAR = BRANDS THAT ADOPTED · RIGHT BAR = THE REST', NAVY, 15)
    im = label(im, (x0, 648), 'SAMPLE · NAVY = THE ADOPTERS BEFORE THEY HAD THE TOOL', GREY, 14)
    im.save('c5_img.png')

# N1: 300 records as cells (illustration); the few with a problem recoloured, by type
def n1():
    W, H = 1080, 700; t = np.full((H, W), 0.0); acc = np.zeros((H, W), bool)
    cols, rows, cw, chh = 30, 10, 28, 46; x0, y0 = 120, 40
    rng = np.random.default_rng(9); bad = set(rng.choice(300, 27, replace=False).tolist())
    for k in range(300):
        j, i = divmod(k, cols); xa, ya = x0 + i * cw, y0 + j * chh
        t[ya:ya + 34, xa:xa + 20] = 0.9 if k in bad else 0.35
        if k in bad: acc[ya:ya + 34, xa:xa + 20] = True
    im = pixels(t, PALETTES['light'], cell=6, gap=1, accent=acc)
    im = label(im, (x0, 520), 'DUPLICATES · MISSING IDS · BROKEN FORMULAS · TWO DEFINITIONS', NAVY, 15)
    im = label(im, (x0, 560), 'ILLUSTRATION: 300 RECORDS, THE ONES WITH ISSUES IN NAVY', GREY, 14)
    im.save('n1_img.png')

# N2: survey rows; name and phone columns blanked, answer column kept and tagged (illustration)
def n2():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    rng = np.random.default_rng(3); cols = [(120, 300, 'NAME'), (330, 520, 'PHONE'), (550, 840, 'ANSWER'), (870, 960, 'TAG')]
    for r in range(9):
        y = 90 + r * 50
        for c, (a, b, _) in enumerate(cols):
            if c < 2: t[y + 16:y + 22, a:b] = 0.25                 # removed: a thin line where the value was
            elif c == 2: w = int((b - a) * rng.uniform(0.55, 1.0)); t[y + 6:y + 32, a:a + w] = 0.55
            else: t[y + 6:y + 32, a:b] = 0.95; acc[y + 6:y + 32, a:b] = True
    im = ascii(t, PALETTES['navy'], seed=13, accent=acc)
    for a, b, n in cols: im = label(im, (a, 50), n, BRASS if n == 'TAG' else DGREY, 15)
    im = label(im, (120, 560), 'NAMES AND PHONES REMOVED FIRST · TAGS ADDED BY A MODEL ON YOUR OWN MACHINE', DGREY, 14)
    im = label(im, (120, 590), 'ILLUSTRATION, NOT DATA', DGREY, 14)
    im.save('n2_img.png')

if __name__ == '__main__':
    for f in (c1, c2, c3, c4, c5, n1, n2): f()
