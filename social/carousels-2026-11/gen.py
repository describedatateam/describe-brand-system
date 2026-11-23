# .describe( LinkedIn carousel templates, 1080x1350 (LinkedIn document posts).
# Five layouts adapted from Canva references to the brand: Fraunces 300 headlines with a blue
# second line, Readex body, Plex Mono labels, navy / off-white grounds, brass only inside images,
# images built with atmos.py (digits on a grid). No star, no pattern, no glow.
import json, os, numpy as np
from atmos import *
HERE = os.path.dirname(os.path.abspath(__file__)); FD = 'file://' + HERE + '/fonts/'
NAVY, BLUE, OFF, GREY, DGREY, RULE, BRASS = '#092052', '#0F58E5', '#F6F8FC', '#64748B', '#8A99B0', '#D8E1EF', '#D9AE62'
FIG = json.load(open(os.path.join(HERE, 'figures.json')))
LOCK_D = open(os.path.join(HERE, 'lockup_dark.svg')).read()
LOCK_L = (LOCK_D.replace('#F6F8FC', '@@').replace('fill="#092052"', 'fill="#F6F8FC"')
          .replace('@@', NAVY).replace('#4F86F7', BLUE).replace(', dark<', ', light<'))

CSS = f"""@font-face{{font-family:Fraunces;src:url('{FD}Fraunces-Variable.ttf')}}
@font-face{{font-family:Readex;src:url('{FD}ReadexPro-Variable.ttf')}}
@font-face{{font-family:Plex;src:url('{FD}IBMPlexMono-Medium.ttf');font-weight:500}}
@font-face{{font-family:PlexR;src:url('{FD}IBMPlexMono-Regular.ttf')}}
*{{margin:0;box-sizing:border-box}} html,body{{width:1080px;height:1350px}}
.page{{width:1080px;height:1350px;padding:88px 88px 72px;display:flex;flex-direction:column;position:relative;overflow:hidden;background:{OFF};color:{NAVY};font-family:Readex;font-weight:300}}
.dark{{background:{NAVY};color:{OFF}}}
h1,h2{{font-family:Fraunces;font-weight:300;font-variation-settings:'SOFT' 0,'WONK' 0;letter-spacing:-1.5px}}
h1{{font-size:96px;line-height:1.02}} h2{{font-size:68px;line-height:1.08}}
h1 span,h2 span{{color:{BLUE}}} .dark h1 span,.dark h2 span{{color:#4F86F7}}
em{{font-style:italic}}
.lbl{{font-family:Plex;font-weight:500;font-size:22px;letter-spacing:3px;text-transform:uppercase;color:{GREY}}}
.dark .lbl,.dark .src{{color:{DGREY}}}
p{{font-size:34px;line-height:1.45;color:#5A6B85}} .dark p{{color:#B9C6DD}}
.foot{{position:relative;z-index:5;margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;gap:40px}}
.foot svg{{height:46px;width:auto;flex:none}}
.src{{font-size:20px;color:{GREY};max-width:640px;line-height:1.4}}
.pg{{font-family:Plex;font-weight:500;font-size:20px;letter-spacing:2px;color:{GREY}}}
.chip{{display:inline-block;font-family:Plex;font-weight:500;font-size:20px;letter-spacing:2px;text-transform:uppercase;border:2px solid currentColor;border-radius:40px;padding:10px 22px;margin-right:14px;color:{NAVY}}}
.note{{font-family:PlexR;font-size:21px;line-height:1.45;color:{NAVY};border:1.5px solid {RULE};padding:18px 22px;background:#fff;max-width:420px}}
.rule{{height:1.5px;background:{RULE}}}
.num{{font-family:Fraunces;font-weight:300;font-size:300px;line-height:.9;letter-spacing:-8px}}
img.art{{position:absolute;display:block}}
"""

def page(body, cls='', dark=False, n=None, total=None, src=''):
    lock = LOCK_D if dark else LOCK_L
    pg = f"<div class=pg>{n:02d} / {total:02d}</div>" if n else ''
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
            f"<div class='page {'dark' if dark else ''} {cls}'>{body}"
            f"<div class=foot><div><div class=src>{src}</div>{pg}</div>{lock}</div></div></body></html>")

def save(name, html):
    open(os.path.join(HERE, 'out', name + '.html'), 'w').write(html)

def linechart(vals, hi_idx, w=904, h=360, labels=None, dark=False, avg=None, fmt='{:.0f}%'):
    """Thin line, one story point recoloured. Context grey, story blue (charts/CHARTS.md)."""
    mx, mn = max(vals), 0
    xs = [20 + i * (w - 40) / (len(vals) - 1) for i in range(len(vals))]; ys = [h - (v - mn) / (mx - mn) * (h - 30) for v in vals]
    pts = ' '.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))
    ink = '#3B5488' if dark else '#CBD5E1'; line = '#B9C6DD' if dark else GREY; story = '#4F86F7' if dark else BLUE
    g = f"<line x1=0 x2={w} y1={h} y2={h} stroke='{ink}' stroke-width=1.5 />"
    if avg is not None:
        ya = h - avg / mx * (h - 30)
        g += f"<line x1=0 x2={w} y1={ya:.1f} y2={ya:.1f} stroke='{line}' stroke-width=1.5 stroke-dasharray='6 8' /><text x={w} y={ya - 14:.1f} font-family=Plex font-size=18 fill='{line}' text-anchor=end>YEAR {avg:.1f}%</text>"
    g += f"<text x={xs[hi_idx] + 24:.1f} y={ys[hi_idx] + 8:.1f} font-family=Plex font-size=22 fill='{story}'>{fmt.format(vals[hi_idx])}</text>"
    dots = ''.join(f"<circle cx={x:.1f} cy={y:.1f} r={11 if i == hi_idx else 5} fill='{story if i == hi_idx else line}' />" for i, (x, y) in enumerate(zip(xs, ys)))
    lab = ''
    if labels:
        lab = ''.join(f"<text x={xs[i]:.1f} y={h + 40} font-family=Plex font-size=18 fill='{DGREY if dark else GREY}' text-anchor=middle>{t}</text>" for i, t in labels)
    return f"<svg width={w} height={h + 50} viewBox='0 -10 {w} {h + 60}'>{g}<polyline points='{pts}' fill=none stroke='{line}' stroke-width=3 />{dots}{lab}</svg>"

# ---------- images (atmos) ----------
def img_month_bars():
    """T1 cover window: 12 months of net sales as digit columns; January recoloured brass (returns 19%)."""
    W, H = 470, 560; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    m = FIG['monthly'][1:12]  # Jan-Nov 2011, full months
    mx = max(x['sales'] for x in m); n = len(m); step = (W - 40) / n
    for k, x in enumerate(m):
        a = int(20 + k * step + 4); b = int(20 + (k + 1) * step - 4)
        hs = int((H - 60) * x['sales'] / mx); hr = int((H - 60) * -x['returns'] / mx)
        t[H - 30 - hs:H - 30, a:b] = 0.85
        if k == 0: acc[H - 30 - hs:H - 30 - hs + hr * 3, a:b] = True
    im = ascii(t, PALETTES['navy'], cw=8, ch=13, size=12, seed=3, accent=acc)
    im.save(os.path.join(HERE, 'out', 'img_t1.png'))

def img_earth():
    W, H = 540, 1350
    t = tone(os.path.join(HERE, 'earth_hd.png'), W, H, scale=1.25, offset=(60, -40))
    t = focus(t, 300, 560, 260, floor=0.4)
    im = ascii(t, PALETTES['navy'], seed=5, accent=ellipse(t.shape, 330, 600, 70, 55))
    im.save(os.path.join(HERE, 'out', 'img_t5.png'))

def img_rows():
    """T2/T3: survey rows as a digit table; the broken rows (blank/duplicate) recoloured."""
    W, H = 904, 380; t = np.zeros((H, W)); acc = np.zeros((H, W), bool)
    rng = np.random.default_rng(2)
    for r in range(14):
        y = 10 + r * 26
        for c in range(6):
            x0 = 10 + c * 150
            fill = 0.0 if (r in (4, 9) and c in (2, 3)) else 0.75
            t[y:y + 14, x0:x0 + 120] = fill
        if r in (6, 7): acc[y:y + 14, :] = True
    im = ascii(t, PALETTES['light'], cw=8, ch=13, size=12, seed=11, accent=acc, faint=t == 0)
    im.save(os.path.join(HERE, 'out', 'img_rows.png'))

# ---------- T1 ESSAY (ref: "Why Time Feels Faster") ----------
def t1():
    T = 5; yr = -FIG['returns_value'] / FIG['gross_sales'] * 100
    jan = -FIG['monthly'][1]['returns'] / FIG['monthly'][1]['sales'] * 100
    src = 'Data: UCI Online Retail, a real UK online shop, Dec 2010 to Dec 2011.'
    save('t1-1', page(f"""<div style='height:150px;background:{NAVY};margin:-88px -88px 0'></div>
      <img class=art src='img_t1.png' style='right:88px;top:96px;width:400px;border:10px solid #fff'>
      <div class=note style='position:absolute;left:88px;top:300px;width:400px'>Sales went up.<br>Profit did not follow.</div>
      <div style='margin-top:auto;margin-bottom:30px'><div class=lbl>Online stores · returns</div>
      <h1 style='margin-top:26px;font-size:88px'>Why your best<br>month can hide<br><span>your worst loss</span></h1></div>""", n=1, total=T, src=src))
    save('t1-2', page(f"""<div class=lbl>The usual report</div>
      <h2 style='margin-top:30px'>Most dashboards show<br><span>sales, not what came back.</span></h2>
      <p style='margin-top:48px;max-width:840px'>A return is a sale reversed, plus the shipping both ways, plus a product you may not sell again at full price. When the report only counts orders, every one of those costs is invisible.</p>""", n=2, total=T, src=src))
    save('t1-3', page(f"""<div class=lbl>Across the year</div>
      <div class=num style='margin-top:60px'>{yr:.1f}<span style='font-size:150px'>%</span></div>
      <p style='margin-top:40px;max-width:820px'>of everything this shop sold came back as returns: <b style='color:{NAVY};font-weight:400'>£{-FIG['returns_value']/1000:,.0f}k</b> of £{FIG['gross_sales']/1e6:.1f}m.</p>""", n=3, total=T, src=src))
    vals = [-m['returns'] / m['sales'] * 100 for m in FIG['monthly'][1:12]]
    labs = [(i, s) for i, s in enumerate('J F M A M J J A S O N'.split())]
    save('t1-4', page(f"""<div class=lbl>Returns as a share of sales, by month</div>
      <h2 style='margin-top:30px'>One month was<br><span>more than double the year.</span></h2>
      <div style='margin-top:70px'>{linechart(vals, 0, labels=labs, avg=yr)}</div>
      <p style='margin-top:30px;max-width:860px'>January 2011: {jan:.0f}% of sales came back. Read on its own, January looks like a sales month.</p>""", n=4, total=T, src=src))
    save('t1-5', page(f"""<div class=lbl>Profit Snapshot</div>
      <h2 style='margin-top:30px'>We put your returns,<br>shipping and fees<br><span>next to your sales.</span></h2>
      <p style='margin-top:48px;max-width:840px'>One page, from your own order export. If we find no leak, you don't pay.</p>
      <div style='margin-top:50px'><span class=chip>describe.team</span><span class=chip>Comment "profit"</span></div>""", dark=True, n=5, total=T))

# ---------- T2 QUIET (ref: "Networking Feels Exhausting?") ----------
def t2():
    T = 5
    def quiet(lbl, a, b, c, n, dark=False):
        return page(f"""<div style='text-align:center'><div class=lbl>{lbl}</div><div class=rule style='margin:26px auto 0;width:860px'></div></div>
          <div style='margin:auto 0;text-align:center'><h2 style='font-size:84px'>{a}<br><em><span>{b}</span></em></h2>
          <p style='margin:56px auto 0;max-width:780px;font-size:36px;color:{'#B9C6DD' if dark else NAVY}'>{c}</p></div>
          <div class=rule style='width:860px;margin:0 auto 50px'></div>""", dark=dark, n=n, total=T)
    save('t2-1', quiet('For NGO M&amp;E teams', 'Your donor report', 'took three weeks?', "You're not doing it wrong.", 1))
    save('t2-2', quiet('What is really happening', 'The report is fast.', 'The data trail is not.', 'Most of those weeks go into finding, cleaning and matching files, not into writing.', 2))
    save('t2-3', quiet('Sign one', 'Three versions', 'of the same Excel.', 'Nobody is sure which one the last report used.', 3))
    save('t2-4', quiet('Sign two', 'Indicators', 'counted by hand.', 'Every quarter, the same formulas are rebuilt from scratch.', 4))
    save('t2-5', quiet('Data Diagnostic · one week', 'We map where', 'the weeks go.', 'You get an issues log and a plan to make the next report take days. describe.team', 5, dark=True))

# ---------- T3 CHECKLIST (ref: "3 Mistakes to Avoid") ----------
def t3():
    T = 5
    save('t3-1', page(f"""<div class=lbl>Survey data · Kobo, ODK, Google Forms</div>
      <div style='margin-top:auto'><h1 style='font-size:104px'>3 mistakes<br><span>that make survey<br>data unusable</span></h1>
      <div class=rule style='margin:56px 0 30px'></div>
      <p style='color:{NAVY}'>What we see most often in NGO survey exports</p>
      <div style='margin-top:28px'><span class=chip>Design</span><span class=chip>Collection</span><span class=chip>Cleaning</span></div></div>""", n=1, total=T))
    items = [('Design', 'Free text where<br><span>a list would do.</span>', '“Gaza”, “gaza city”, “غزة” and “Gz” are four places to a computer. Give enumerators a list.'),
             ('Collection', 'No ID that<br><span>survives a re-visit.</span>', 'Without one household ID, round two cannot be matched to round one, and change cannot be measured.'),
             ('Cleaning', 'Fixing the export,<br><span>not the source.</span>', 'If cleaning happens in a copy of Excel, it happens again next month. Fix it once, in the form or a script.')]
    for k, (tag, h, p_) in enumerate(items):
        extra = f"<img src='img_rows.png' style='width:904px;margin-top:56px;display:block'>" if k == 0 else ''
        save(f't3-{k + 2}', page(f"""<div style='display:flex;justify-content:space-between;align-items:center'><span class=chip>{tag}</span><span class=lbl>Mistake {k + 1} of 3</span></div>
          <div class=num style='font-size:220px;margin-top:60px;color:{BLUE}'>{k + 1}</div>
          <h2 style='margin-top:20px'>{h}</h2><p style='margin-top:36px;max-width:860px'>{p_}</p>{extra}""", n=k + 2, total=T))
    # Note: t3-5 is the CTA
    save('t3-5', page(f"""<div class=lbl>Data Diagnostic</div>
      <h2 style='margin-top:30px'>Send us one export.<br><span>We send back the fixes.</span></h2>
      <div class=rule style='margin:56px 0 30px;background:#1C3566'></div>
      <p>One week. An issues log, a cleaned sample and a plan. Start with a free 20-minute call.</p>
      <div style='margin-top:40px'><span class=chip style='color:{OFF}'>describe.team</span></div>""", dark=True, n=5, total=T))

# ---------- T4 GRID NOTEBOOK (ref: "Build a Strong Personal Brand") ----------
GRID = f"background-image:linear-gradient({RULE} 1.5px,transparent 1.5px),linear-gradient(90deg,{RULE} 1.5px,transparent 1.5px);background-size:54px 54px;background-position:-1px -1px"
def t4():
    T = 5
    hl = lambda s: f"<span style='background:{NAVY};color:{OFF};padding:0 14px;box-decoration-break:clone;-webkit-box-decoration-break:clone'>{s}</span>"
    save('t4-1', page(f"""<div class=lbl>Store owners · a worksheet</div>
      <div style='margin-top:auto;margin-bottom:40px'><h1 style='font-size:104px;line-height:1.12'>Your true profit<br>in {hl('four lines')}</h1>
      <p style='margin-top:40px;color:{NAVY}'>Swipe, and fill it in with last month's numbers.</p></div>""", cls='grid', n=1, total=T).replace("class='page  grid'", f"class='page' style='{GRID}'"))
    rows = [('Line 1', 'Sales', 'What customers paid you, after discounts.', '40,000'),
            ('Line 2', '− Returns and refunds', 'Count the shipping you paid both ways.', '−3,400'),
            ('Line 3', '− Product and fees', 'Cost of goods, payment and platform fees.', '−24,100'),
            ('Line 4', '= What you kept', 'Before rent and salaries. This is the number to watch.', '12,500')]
    for k, (l, h, d, v) in enumerate(rows[:3]):
        body = ''.join(f"<div style='display:flex;justify-content:space-between;align-items:baseline;padding:26px 0;border-bottom:1.5px solid {RULE};opacity:{1 if i <= k else .25}'><div><div class=lbl>{rl}</div><div style='font-family:Fraunces;font-size:48px;margin-top:8px'>{rh}</div></div><div style='font-family:Plex;font-size:44px;color:{BLUE if i == k else NAVY}'>{rv}</div></div>" for i, (rl, rh, rd, rv) in enumerate(rows))
        save(f't4-{k + 2}', page(f"""<div class=lbl>{l} of 4</div><h2 style='margin-top:24px'>{hl(h.replace('− ', ''))}</h2>
          <p style='margin-top:30px;color:{NAVY}'>{d}</p><div style='margin-top:50px;background:{OFF}'>{body}</div>""", n=k + 2, total=T, src='Sample numbers, not a real store.').replace("class='page  '", f"class='page' style='{GRID}'"))
    save('t4-5', page(f"""<div class=lbl>Line 4</div><div class=num style='margin-top:50px;font-size:240px'>31<span style='font-size:120px'>%</span></div>
      <h2 style='margin-top:30px'>of sales is what<br><span>this store really kept.</span></h2>
      <p style='margin-top:40px'>Want this from your real export? Free worksheet and the Profit Snapshot at describe.team</p>""", dark=True, n=5, total=T, src='Sample numbers, not a real store.'))

# ---------- T5 NAVY SPLIT (ref: "Business Proposal") ----------
def t5():
    T = 5
    side = lambda inner: f"<div style='position:absolute;left:0;top:0;width:540px;height:1350px;background:{NAVY};padding:88px;color:{OFF};display:flex;flex-direction:column'>{inner}</div>"
    save('t5-1', page(side(f"""<div class=lbl style='color:{DGREY}'>For NGOs · 2026</div>
      <h1 style='margin-top:auto;font-size:82px'>The Data<br>Diagnostic</h1><div style='height:2px;width:60px;background:{OFF};margin:40px 0'></div>
      <p style='font-size:28px;color:#B9C6DD'>One week to find out why your reports are slow, and what to fix first.</p>
      <div style='margin-top:120px;display:flex;gap:40px'><div><div class=lbl style='font-size:17px;color:{DGREY}'>For</div><div style='font-size:24px;margin-top:6px'>M&amp;E and programme leads</div></div></div>""")
      + "<img class=art src='img_t5.png' style='left:540px;top:0;width:540px;height:1350px'>", dark=True).replace('<div class=foot>', "<div class=foot style='display:none'>"))
    steps = [('Day 1', 'You send<br><span>one export.</span>', 'A survey, a beneficiary list or last quarter’s indicator sheet. Under an NDA if you need one.'),
             ('Days 2–4', 'We trace<br><span>every number.</span>', 'Duplicates, missing IDs, broken formulas, and where each indicator really comes from.'),
             ('Day 5', 'You get<br><span>three things.</span>', 'An issues log, a cleaned sample, and a one-page plan with costs.')]
    for k, (d, h, p_) in enumerate(steps):
        save(f't5-{k + 2}', page(f"""<div style='display:flex;justify-content:space-between'><div class=lbl>{d}</div><div class=lbl>Step {k + 1} of 3</div></div>
          <div class=rule style='margin:26px 0 0'></div><h2 style='margin-top:auto;font-size:92px'>{h}</h2>
          <p style='margin-top:40px;max-width:840px;margin-bottom:80px'>{p_}</p>""", n=k + 2, total=T))
    save('t5-5', page(f"""<div class=lbl>Next step</div>
      <h2 style='margin-top:auto;font-size:92px'>Book a free<br><span>20-minute call.</span></h2>
      <p style='margin-top:40px;max-width:840px'>We look at one of your reports together and tell you where the weeks go. No preparation needed.</p>
      <div style='margin:50px 0 80px'><span class=chip style='color:#F6F8FC'>describe.team</span></div>""", dark=True, n=5, total=T))

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    img_month_bars(); img_earth(); img_rows()
    t1(); t2(); t3(); t4(); t5()
