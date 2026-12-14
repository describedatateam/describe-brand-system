# Images for the LinkedIn posts of 15-17 Dec 2026. Same rules as social/atmosphere/ATMOSPHERE.md:
# one subject built from one unit, highlight = the image's own units recoloured, no star, no glow/grain, no pattern.
# Real figures are the ones quoted in each post; everything else is labelled sample or illustration.
# Arabic text lives only in the HTML pages (PIL can't shape it); image labels are short English mono.
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from atmos import *
B = '/home/claude/describe-brand-system'; F = B + '/decisions/fonts/'
NAVY, BRASS, GREY, DGREY, BLUE, PALE = '#092052', '#D9AE62', '#64748B', '#8A99B0', '#0F58E5', '#E6EFFF'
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


def rows_mask(shape, boxes):
    m = np.zeros(shape, bool)
    for a, b, c, d in boxes: m[b:d, a:c] = True
    return m

# S1 (personal): Saudi cloud regions, dates as each company stated them. Month track Sep 2026-Mar 2027; "available?" unconfirmed.
def s1():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    x0, mw = 140, 120   # 7 months
    for k, (y, m) in enumerate(((150, 2), (390, 3))):   # Microsoft: Nov (idx 2); AWS: Dec (idx 3)
        t[y:y + 10, x0:x0 + 7 * mw] = 0.35
        a = x0 + m * mw; t[y - 40:y + 50, a:a + mw - 8] = 0.95; acc[y - 40:y + 50, a:a + mw - 8] = True
    im = ascii(t, PALETTES['navy'], seed=17, accent=acc)
    for i, mn in enumerate(['SEP', 'OCT', 'NOV', 'DEC', 'JAN', 'FEB', 'MAR']):
        im = label(im, (x0 + i * mw + 56, 560), mn, DGREY, 15, 'ma')
    im = label(im, (x0, 60), 'MICROSOFT · SAUDI ARABIA EAST · "AVAILABLE NOV 2026"', PALE, 16)
    im = label(im, (x0, 300), 'AWS · FIRST SAUDI REGION · "ON TRACK FOR DEC 2026"', PALE, 16)
    im = label(im, (x0 + 2 * mw, 256), 'LAUNCH NOT CONFIRMED', BRASS, 14)
    im = label(im, (x0 + 3 * mw, 496), 'LAUNCH NOT CONFIRMED', BRASS, 14)
    im = label(im, (x0, 620), 'DATES AS STATED BY EACH COMPANY · CHECKED 14 DEC 2026', DGREY, 14)
    im.save('s1_img.png')

# G1 (company): gift cards sold Nov-Dec, split into redeemed and not yet earned (sample, 100 cards)
def g1():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    cols, cell, x0, y0 = 20, 40, 140, 60
    for k in range(100):
        j, i = divmod(k, cols); xa, ya = x0 + i * cell, y0 + j * 70
        red = k < 38
        t[ya:ya + 44, xa:xa + 30] = 0.35 if red else 0.9
        if not red: acc[ya:ya + 44, xa:xa + 30] = True
    im = pixels(t, PALETTES['light'], cell=6, gap=1, accent=acc)
    im = label(im, (x0, 420), 'LIGHT = REDEEMED: NOW A SALE', BLUE, 16)
    im = label(im, (x0, 452), 'NAVY = NOT YET USED: RECEIVED, NOT EARNED', NAVY, 16)
    im = label(im, (x0, 510), 'SAMPLE · 100 GIFT CARDS SOLD IN NOV AND DEC', GREY, 14)
    im.save('g1_img.png')

# G2 (personal): UCI Online Retail, as quoted: 34 vouchers, £769, under 0.1% of sales. 1,000 cells = all sales, 1 cell = vouchers.
def g2():
    W, H = 1080, 700; t = np.full((H, W), 0.0); acc = np.zeros((H, W), bool)
    cols, cw, x0, y0 = 50, 16, 140, 40
    for k in range(1000):
        j, i = divmod(k, cols); xa, ya = x0 + i * cw, y0 + j * 22
        hi = k == 0
        t[ya:ya + 14, xa:xa + 12] = 0.95 if hi else 0.5
        if hi: acc[ya:ya + 14, xa:xa + 11] = True
    im = pixels(t, PALETTES['navy'], cell=4, gap=1, accent=acc)
    im = label(im, (x0, 500), '1,000 CELLS = ONE YEAR OF SALES · 1 CELL ≈ 0.1%', PALE, 16)
    im = label(im, (x0, 532), 'GIFT VOUCHERS: 34 SOLD, £769, UNDER 0.1%', BRASS, 16)
    im = label(im, (x0, 576), 'A £20 VOUCHER IS STORED AS £16.67 (PRICE WITHOUT VAT)', DGREY, 14)
    im = label(im, (x0, 604), 'UCI ONLINE RETAIL · UK, DEC 2010 TO DEC 2011', DGREY, 14)
    im.save('g2_img.png')

# M1 (company): a metric that drifts after a quiet change (illustration): monthly line, manual-count check dots
def m1():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    x0, step, base = 140, 70, 460
    rep = [300, 310, 305, 318, 322, 315, 280, 272, 268, 262, 258, 255]
    true = [300, 310, 305, 318, 322, 315, 320, 326, 330, 334, 338, 342]
    for k in range(12):
        x = x0 + k * step
        h = int((rep[k] - 200) * 2.6); t[base - h:base, x:x + 40] = 0.9 if k >= 6 else 0.4
        if k >= 6: acc[base - h:base, x:x + 40] = True
        h2 = int((true[k] - 200) * 2.6); t[base - h2 - 4:base - h2, x:x + 40] = 0.7
    xl = x0 + 6 * step - 16; t[40:base + 10, xl:xl + 3] = 0.8
    im = pixels(t, PALETTES['light'], cell=6, gap=1, accent=acc)
    for k, m in enumerate('JFMAMJJASOND'): im = label(im, (x0 + k * step + 20, 476), m, GREY, 15, 'ma')
    im = label(im, (xl + 10, 40), 'A COLUMN WAS RENAMED', NAVY, 15)
    im = label(im, (x0, 530), 'BARS = REPORTED · THIN LINE = MANUAL COUNT OF A SAMPLE', NAVY, 15)
    im = label(im, (x0, 562), 'ILLUSTRATION, NOT DATA', GREY, 14)
    im.save('m1_img.png')

# Y1 (company): 12 months from 4 systems become one sheet (illustration); the unmatched cells recoloured
def y1():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    x0, cw, y0, rh = 300, 56, 60, 80
    bad = {(1, 7), (2, 3), (3, 10)}
    for r in range(4):
        for m in range(12):
            xa, ya = x0 + m * cw, y0 + r * rh
            hi = (r, m) in bad
            t[ya:ya + 52, xa:xa + 44] = 0.95 if hi else 0.4
            if hi: acc[ya:ya + 52, xa:xa + 44] = True
    ya = y0 + 4 * rh + 40; t[ya:ya + 52, x0:x0 + 12 * cw - 12] = 0.7
    im = ascii(t, PALETTES['navy'], seed=27, accent=acc)
    for r, n in enumerate(['ORDERS', 'REFUNDS', 'PAYMENT FEES', 'MANUAL FIXES']):
        im = label(im, (x0 - 24, y0 + r * rh + 16), n, DGREY, 15, 'ra')
    im = label(im, (x0 - 24, ya + 16), 'ONE SHEET', PALE, 15, 'ra')
    for m, n in enumerate('JFMAMJJASOND'): im = label(im, (x0 + m * cw + 22, 30), n, DGREY, 14, 'ma')
    im = label(im, (x0, 530), 'BRASS = DOESN’T MATCH THE BANK STATEMENT YET', BRASS, 15)
    im = label(im, (x0, 562), 'ILLUSTRATION, NOT DATA', DGREY, 14)
    im.save('y1_img.png')

# A1 (personal, Arabic): sample from the post: 480 registered = 260 female + 192 male + 28 blank
def a1():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    cols, cw, x0, y0 = 40, 20, 140, 60
    for k in range(480):
        j, i = divmod(k, cols); xa, ya = x0 + i * cw, y0 + j * 30
        if k < 260: v = 0.55
        elif k < 452: v = 0.3
        else: v = 0.95; acc[ya:ya + 20, xa:xa + 14] = True
        t[ya:ya + 20, xa:xa + 14] = v
    im = pixels(t, PALETTES['light'], cell=5, gap=1, accent=acc)
    im = label(im, (x0, 450), '480 REGISTERED = 260 F + 192 M + 28 BLANK', NAVY, 17)
    im = label(im, (x0, 484), 'NAVY = SEX NOT RECORDED', NAVY, 15)
    im = label(im, (x0, 528), 'SAMPLE, NOT FROM A REAL PROGRAMME', GREY, 14)
    im.save('a1_img.png')

# A2 (company, Arabic): day one = one file. Three possible files, one picked; its name/phone columns removed (illustration)
def a2():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    for k, x in enumerate((140, 440, 740)):
        t[80:440, x:x + 220] = 0.3
        for r in range(8):
            y = 110 + r * 40
            for c in range(4):
                a = x + 16 + c * 50
                if k == 0 and c < 2: t[y + 10:y + 14, a:a + 40] = 0.15
                else: t[y:y + 22, a:a + 40] = 0.9 if k == 0 else 0.5
                if k == 0 and c >= 2: acc[y:y + 22, a:a + 40] = True
    im = ascii(t, PALETTES['navy'], seed=41, accent=acc)
    for x, n in zip((140, 440, 740), ('KOBO / ODK EXPORT', 'INDICATOR SHEET', 'LAST DONOR REPORT')):
        im = label(im, (x, 460), n, DGREY, 15)
    im = label(im, (140, 520), 'ANY ONE OF THREE · NAMES AND PHONES REMOVED BEFORE SENDING', PALE, 15)
    im = label(im, (140, 552), 'ILLUSTRATION', DGREY, 14)
    im.save('a2_img.png')

# E1 (personal): what I need vs what the file holds (illustration): personal columns struck, counts kept
def e1():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    cols = [(140, 270, 'NAME', 0), (290, 420, 'PHONE', 0), (440, 570, 'LOCATION', 0), (590, 720, 'HEALTH', 0), (740, 840, 'AGE BAND', 1), (860, 960, 'SEX', 1)]
    for r in range(9):
        y = 90 + r * 44
        for a, b, _, keep in cols:
            if keep: t[y:y + 26, a:b] = 0.95; acc[y:y + 26, a:b] = True
            else: t[y + 11:y + 15, a:b] = 0.4
    im = pixels(t, PALETTES['light'], cell=5, gap=1, accent=acc)
    for a, b, n, keep in cols: im = label(im, (a, 50), n, NAVY if keep else GREY, 14)
    im = label(im, (140, 520), 'WHAT A DIAGNOSTIC USUALLY NEEDS: COUNTS AND CATEGORIES', NAVY, 15)
    im = label(im, (140, 552), 'ILLUSTRATION, NOT DATA', GREY, 14)
    im.save('e1_img.png')

# E2 (company): a form changed in June. Old column empties after June, new column starts in July (illustration)
def e2():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    x0, step = 300, 60
    for m in range(12):
        x = x0 + m * step
        for r, (y, on) in enumerate(((100, m < 6), (220, m >= 6))):
            if on:
                t[y:y + 70, x:x + 46] = 0.95 if r == 1 else 0.5
                if r == 1: acc[y:y + 70, x:x + 46] = True
            else: t[y + 33:y + 37, x:x + 46] = 0.25
        h = 120 if m < 6 else 40; t[440 - h:440, x:x + 46] = 0.5
    im = ascii(t, PALETTES['navy'], seed=19, accent=acc)
    im = label(im, (x0 - 24, 126), 'Q7 (OLD)', DGREY, 15, 'ra')
    im = label(im, (x0 - 24, 246), 'Q7_V2 (NEW)', BRASS, 15, 'ra')
    im = label(im, (x0 - 24, 400), 'INDICATOR', PALE, 15, 'ra')
    for m, n in enumerate('JFMAMJJASOND'): im = label(im, (x0 + m * step + 23, 456), n, DGREY, 14, 'ma')
    im = label(im, (x0, 510), 'THE FORMULA ONLY READS THE OLD COLUMN', PALE, 15)
    im = label(im, (x0, 542), 'ILLUSTRATION, NOT DATA', DGREY, 14)
    im.save('e2_img.png')

# A3 (personal, Arabic): numbers in a report traced to their source; three can't be traced (illustration)
def a3():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    broken = {2, 5, 7}
    for k in range(9):
        y = 60 + k * 48
        t[y:y + 28, 140:300] = 0.5                       # source
        t[y:y + 28, 760:940] = 0.95 if k in broken else 0.5  # report figure
        if k in broken:
            acc[y:y + 28, 760:940] = True; t[y + 12:y + 16, 300:420] = 0.6
        else: t[y + 12:y + 16, 300:760] = 0.6
    im = pixels(t, PALETTES['light'], cell=4, gap=1, accent=acc)
    im = label(im, (140, 30), 'SOURCE FILE', GREY, 14); im = label(im, (760, 30), 'REPORT', GREY, 14)
    im = label(im, (140, 520), 'NAVY = A REPORTED NUMBER WITH NO WAY BACK TO ITS SOURCE', NAVY, 15)
    im = label(im, (140, 552), 'ILLUSTRATION, NOT DATA', GREY, 14)
    im.save('a3_img.png')

# A4 (company, Arabic): the issues log, 5 columns; priority column recoloured. First row is the post's made-up example (34 duplicates)
def a4():
    W, H = 1080, 700; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    cols = [(140, 420), (440, 580), (600, 720), (740, 860), (880, 960)]
    rng = np.random.default_rng(6)
    for r in range(8):
        y = 90 + r * 46
        for c, (a, b) in enumerate(cols):
            w = int((b - a) * (1 if c == 4 else rng.uniform(0.6, 1)))
            pri = c == 4 and r < 3
            t[y:y + 26, a:a + w] = 0.95 if pri else 0.5
            if pri: acc[y:y + 26, a:a + w] = True
    im = ascii(t, PALETTES['navy'], seed=23, accent=acc)
    for (a, b), n in zip(cols, ('ISSUE', 'WHERE', 'IMPACT', 'FIX', 'WHEN')): im = label(im, (a, 50), n, DGREY, 14)
    im = label(im, (140, 480), 'ROW 1: 34 PEOPLE REGISTERED TWICE → MATCH ON ID FIRST → NOW', PALE, 15)
    im = label(im, (140, 512), 'BRASS = FIX NOW', BRASS, 15)
    im = label(im, (140, 544), 'SAMPLE ENTRIES, MADE UP FOR ILLUSTRATION', DGREY, 14)
    im.save('a4_img.png')

if __name__ == '__main__':
    for f in (s1, g1, g2, m1, y1, a1, a2, e1, e2, a3, a4): f()
