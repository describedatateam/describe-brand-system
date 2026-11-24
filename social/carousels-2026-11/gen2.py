# v2 of the .describe( LinkedIn carousels: closer to the Canva references, with one or two
# attention devices per carousel (tilted receipt + stamp, sticky file cards, annotation pills,
# marker blocks, rotating badge, scribble circle). Brand type and colours stay; coral is used
# only to circle the outlier, as in the token rules.
import os, math
import gen
from gen import NAVY, BLUE, OFF, GREY, DGREY, RULE, FIG, linechart
HERE = gen.HERE; OUT = os.path.join(HERE, 'out2')
CORAL, BRASS, SOFT = '#E5484D', '#D9AE62', '#4F86F7'

gen.CSS += f"""
.swipe{{position:absolute;right:88px;bottom:170px;font-family:Plex;font-weight:500;font-size:22px;letter-spacing:2px;background:{BLUE};color:#fff;border-radius:40px;padding:14px 26px;z-index:6}}
.dark .swipe{{background:{SOFT};color:{NAVY}}}
.pill{{position:absolute;font-family:Plex;font-weight:500;font-size:22px;background:#fff;color:{NAVY};border:2px solid {NAVY};border-radius:40px;padding:8px 20px;white-space:nowrap;z-index:4}}
.card{{position:absolute;background:#fff;border:2px solid {NAVY};box-shadow:10px 10px 0 {NAVY};padding:26px 30px;font-family:PlexR;color:{NAVY};z-index:3}}
.receipt{{position:absolute;background:#fff;width:440px;padding:34px 34px 50px;font-family:PlexR;font-size:22px;line-height:1.7;color:{NAVY};z-index:3;
  -webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/28px 100%;box-shadow:none}}
.receipt .r{{display:flex;justify-content:space-between}} .receipt hr{{border:0;border-top:2px dashed {RULE};margin:10px 0}}
.stamp{{position:absolute;font-family:Plex;font-weight:500;font-size:40px;letter-spacing:6px;color:{CORAL};border:5px solid {CORAL};border-radius:10px;padding:6px 20px;z-index:5;opacity:.92}}
.mark{{background:{NAVY};color:{BRASS};padding:0 16px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.dark .mark{{background:{BRASS};color:{NAVY}}}
.outline{{font-family:Fraunces;font-weight:400;color:transparent;-webkit-text-stroke:3px {BLUE};line-height:.8}}
.dark .outline{{-webkit-text-stroke:3px {SOFT}}}
.vert{{position:absolute;right:22px;top:50%;transform:rotate(90deg);transform-origin:right center;font-family:Plex;font-size:18px;letter-spacing:3px;color:{GREY}}}
.ul{{text-decoration:underline;text-decoration-thickness:5px;text-underline-offset:14px}}
.caps{{font-family:Readex;font-weight:600;text-transform:uppercase;letter-spacing:-3px;line-height:.92}}
"""

def save(name, html): open(os.path.join(OUT, name + '.html'), 'w').write(html)
def page(body, **k): return gen.page(body, **k)
A = '../out/'  # images made by gen.py

def scribble(w, h, color=CORAL, sw=5):
    """Hand-drawn loop: two slightly different ellipses, open at the end."""
    def loop(rx, ry, a0, a1, dx, dy):
        pts = []
        for i in range(60):
            a = a0 + (a1 - a0) * i / 59; r = 1 + 0.05 * math.sin(a * 3)
            pts.append(f'{w/2 + dx + rx * r * math.cos(a):.1f},{h/2 + dy + ry * r * math.sin(a):.1f}')
        return 'M' + ' L'.join(pts)
    d = loop(w * .46, h * .42, -2.6, 3.9, 0, 0) + ' ' + loop(w * .44, h * .45, -2.2, 2.2, 6, -4)
    return f"<svg width={w} height={h} style='overflow:visible'><path d='{d}' fill=none stroke='{color}' stroke-width={sw} stroke-linecap=round stroke-linejoin=round /></svg>"

def leader(x1, y1, x2, y2, color=NAVY):
    return (f"<svg style='position:absolute;left:0;top:0;overflow:visible;z-index:2' width=1 height=1>"
            f"<line x1={x1} y1={y1} x2={x2} y2={y2} stroke='{color}' stroke-width=2 /><circle cx={x2} cy={y2} r=8 fill='{color}' /></svg>")

def badge(text, size=260, color=NAVY, ground=BRASS, center='1'):
    r = size / 2 - 26
    return (f"<svg width={size} height={size} viewBox='0 0 {size} {size}'><circle cx={size/2} cy={size/2} r={size/2} fill='{ground}' />"
            f"<defs><path id=c d='M {size/2},{size/2} m -{r},0 a {r},{r} 0 1,1 {2*r},0 a {r},{r} 0 1,1 -{2*r},0' /></defs>"
            f"<text font-family=Plex font-size=21 letter-spacing=4 fill='{color}'><textPath href='#c'>{text}</textPath></text>"
            f"<text x={size/2} y={size/2 + 34} text-anchor=middle font-family=Fraunces font-size=110 fill='{color}'>{center}</text></svg>")

# ---------- T1 RETURNS (ref "Why Time Feels Faster"): tilted receipt + RETURNED stamp, scribble on the outlier ----------
def t1():
    T = 5; yr = -FIG['returns_value'] / FIG['gross_sales'] * 100
    src = 'Data: UCI Online Retail, a real UK online shop, Dec 2010 to Dec 2011.'
    rec = f"""<div class=receipt style='right:100px;top:120px;width:400px;font-size:20px;transform:rotate(5deg)'>
      <div style='text-align:center;font-family:Plex;letter-spacing:3px'>ORDER #4471</div><hr>
      <div class=r><span>Linen dress</span><span>240.00</span></div><div class=r><span>Shipping out</span><span>18.00</span></div><hr>
      <div class=r><span>Refund</span><span>-240.00</span></div><div class=r><span>Shipping back</span><span>-18.00</span></div>
      <div class=r><span>Payment fee</span><span>-7.20</span></div><hr><div class=r style='font-family:Plex'><span>YOU KEPT</span><span style='color:{CORAL}'>-43.20</span></div>
      <div style='font-size:15px;color:{GREY};margin-top:10px'>Sample order</div></div>
      <div class=stamp style='right:120px;top:300px;transform:rotate(-14deg)'>RETURNED</div>"""
    save('t1-1', page(f"""<div style='height:130px;background:{NAVY};margin:-88px -88px 0'></div>{rec}
      <div class=note style='position:absolute;left:88px;top:240px;width:390px;border:2px solid {NAVY}'>Sales went up.<br>Profit did not follow.
        <i style='position:absolute;left:-7px;top:-7px;width:12px;height:12px;background:{NAVY}'></i><i style='position:absolute;right:-7px;bottom:-7px;width:12px;height:12px;background:{NAVY}'></i></div>
      <div style='margin-top:auto;margin-bottom:40px'><div class=lbl>Online stores · returns</div>
      <h1 style='margin-top:26px;font-size:88px'>Why your best<br>month can hide<br><span class=ul>your worst loss</span></h1></div>
      <div class=swipe>SWIPE →</div>""", n=1, total=T, src=src))
    save('t1-2', page(f"""<div class=lbl>The usual report</div>
      <h2 style='margin-top:30px'>Most dashboards count<br><span>the sale. Not the return.</span></h2>
      <div style='position:relative;height:520px;margin-top:40px'>
        <div class=card style='left:0;top:40px;width:420px;transform:rotate(-4deg);font-size:26px'><div class=lbl>Dashboard says</div><div style='font-family:Fraunces;font-size:96px;margin-top:10px'>+240</div></div>
        <div class=card style='left:470px;top:110px;width:420px;transform:rotate(3deg);font-size:26px;border-color:{CORAL};box-shadow:10px 10px 0 {CORAL}'><div class=lbl style='color:{CORAL}'>Bank says</div><div style='font-family:Fraunces;font-size:96px;margin-top:10px;color:{CORAL}'>−43</div></div>
      </div><p style='max-width:860px'>A return reverses the sale, and you still pay shipping both ways and the payment fee.</p>""", n=2, total=T, src='Sample order.'))
    save('t1-3', page(f"""<div class=lbl>Across the year</div>
      <div class=num style='margin-top:60px;font-size:400px;margin-left:-14px;color:{BLUE}'>{yr:.1f}<span style='font-size:180px'>%</span></div>
      <div class=pill style='position:relative;align-self:flex-start;transform:rotate(-3deg);margin-top:20px;background:{BRASS};border-color:{BRASS}'>≈ 1 IN EVERY 12 SALES</div>
      <p style='margin-top:40px;max-width:820px'>of everything this shop sold came back: <b style='color:{NAVY};font-weight:400'>£{-FIG['returns_value']/1000:,.0f}k</b> of £{FIG['gross_sales']/1e6:.1f}m.</p>""", n=3, total=T, src=src))
    vals = [-m['returns'] / m['sales'] * 100 for m in FIG['monthly'][1:12]]
    labs = [(i, s) for i, s in enumerate('J F M A M J J A S O N'.split())]
    save('t1-4', page(f"""<div class=lbl>Returns as a share of sales, by month</div>
      <h2 style='margin-top:30px'>One month was<br><span>more than double the year.</span></h2>
      <div style='margin-top:70px;position:relative'>{linechart(vals, 0, labels=labs, avg=yr)}
        <div style='position:absolute;left:-36px;top:-50px'>{scribble(150, 120)}</div>
        <div class=pill style='left:150px;top:30px;transform:rotate(-3deg);border-color:{CORAL};color:{CORAL}'>← January. Read on its own, it looks like a sales month.</div></div>""", n=4, total=T, src=src))
    save('t1-5', page(f"""<div class=lbl>Profit Snapshot</div>
      <h2 style='margin-top:30px'>We put your returns,<br>shipping and fees<br><span>next to your sales.</span></h2>
      <p style='margin-top:48px;max-width:840px'>One page, from your own order export. If we find no leak, you don't pay.</p>
      <div style='margin-top:50px'><span class=swipe style='position:static;display:inline-block'>COMMENT “PROFIT” →</span></div>
      <div style='position:absolute;right:70px;top:560px;transform:rotate(12deg)'>{badge('NO LEAK · NO PAY · NO LEAK · NO PAY · ', center='£0')}</div>""", dark=True, n=5, total=T))

# ---------- T2 QUIET QUESTION (ref "Networking Feels Exhausting?" + Déjà Vu cards): sticky file cards, tally marks ----------
def files(names, x0=150, y0=0):
    out = ''
    for k, (n, r) in enumerate(names):
        out += f"<div class=card style='left:{x0 + k * 70}px;top:{y0 + k * 90}px;transform:rotate({r}deg);font-size:26px;width:520px'><span style='color:{GREY}'>▤</span> {n}</div>"
    return f"<div style='position:relative;height:{y0 + len(names) * 90 + 90}px;margin-top:30px'>{out}</div>"

def t2():
    T = 5
    def quiet(lbl, a, b, c, n, extra='', dark=False, swipe=False):
        return page(f"""<div style='text-align:center'><div class=lbl>{lbl}</div><div class=rule style='margin:26px auto 0;width:860px'></div></div>
          <div style='margin:auto 0;text-align:center'><h2 style='font-size:84px'>{a}<br><em><span>{b}</span></em></h2>
          <p style='margin:40px auto 0;max-width:780px;font-size:36px;color:{'#B9C6DD' if dark else NAVY}'>{c}</p></div>{extra}
          <div class=rule style='width:860px;margin:0 auto 50px'></div>{'<div class=swipe>SWIPE →</div>' if swipe else ''}""", dark=dark, n=n, total=T)
    save('t2-1', quiet('For NGO M&amp;E teams', 'Your donor report', 'took three weeks?', "You're not doing it wrong.", 1,
                       extra=f"<div style='position:absolute;left:425px;top:860px;transform:rotate(8deg)'>{badge('3 WEEKS · 2 DAYS OF WRITING · ', size=230, center='?')}</div>", swipe=True))
    save('t2-2', quiet('What is really happening', 'The report is fast.', 'The data trail is not.', 'Most of those weeks go into finding, cleaning and matching files, not into writing.', 2))
    save('t2-3', page(f"""<div style='text-align:center'><div class=lbl>Sign one</div><div class=rule style='margin:26px auto 0;width:860px'></div>
      <h2 style='font-size:84px;margin-top:60px'>Three versions<br><em><span>of the same Excel.</span></em></h2></div>
      {files([('donor_report_v3.xlsx', -5), ('donor_report_FINAL.xlsx', 3), ('FINAL_final_USE THIS.xlsx', -2)])}
      <p style='text-align:center;color:{NAVY}'>Nobody is sure which one the last report used.</p>""", n=3, total=T))
    tally = ''.join(f"<svg width=120 height=130 style='margin:0 14px'>{''.join(f'<line x1={12+i*22} y1=10 x2={8+i*22} y2=120 stroke={NAVY} stroke-width=6 stroke-linecap=round />' for i in range(4))}<line x1=0 y1=100 x2=110 y2=30 stroke='{CORAL}' stroke-width=6 stroke-linecap=round /></svg>" for _ in range(4))
    save('t2-4', quiet('Sign two', 'Indicators', 'counted by hand.', 'Every quarter, the same formulas are rebuilt from scratch.', 4,
                       extra=f"<div style='text-align:center;margin-bottom:60px'>{tally}<div class=lbl style='margin-top:14px'>Q1 · Q2 · Q3 · Q4</div></div>"))
    save('t2-5', quiet('Data Diagnostic · one week', 'We map where', 'the weeks go.', 'Start with a free 20-minute call at describe.team', 5, dark=True))

# ---------- T3 MISTAKES (ref "3 Mistakes" + "why do we dream" annotation pills) ----------
def t3():
    T = 5
    save('t3-1', page(f"""<div class=lbl>Survey data · Kobo, ODK, Google Forms</div>
      <div class=pill style='left:600px;top:250px;transform:rotate(6deg)'>Kobo?</div>
      <div class=pill style='left:770px;top:350px;transform:rotate(-5deg)'>Excel?</div>
      {leader(640, 300, 560, 520)}{leader(820, 400, 760, 660)}
      <div style='margin-top:auto'><h1 style='font-size:116px'>3 mistakes<br><span>that make survey<br>data unusable</span></h1>
      <div class=rule style='margin:50px 0 30px'></div>
      <p style='color:{NAVY}'>What we see most often in NGO survey exports</p>
      <div style='margin-top:28px'><span class=chip>Design</span><span class=chip>Collection</span><span class=chip>Cleaning</span></div></div>
      <div class=swipe style='bottom:290px'>SWIPE →</div>""", n=1, total=T))
    pills = [('“Gaza”', 120, 640, -4), ('“gaza city”', 380, 600, 3), ('“غزة”', 660, 650, -3), ('“Gz”', 820, 590, 5)]
    pl = ''.join(f"<div class=pill style='left:{x}px;top:{y}px;transform:rotate({r}deg)'>{t}</div>" for t, x, y, r in pills)
    ld = ''.join(leader(x + 60, y + 50, 540, 900, BLUE) for t, x, y, r in pills)
    items = [('Design', 'Free text where<br><span>a list would do.</span>', 'Four spellings, one place. A computer counts four. Give enumerators a list.', pl + ld + f"<div style='position:absolute;left:470px;top:880px;width:140px;height:40px;border:3px solid {BLUE};border-radius:6px'></div><div class=lbl style='position:absolute;left:390px;top:940px'>one column, four answers</div>"),
             ('Collection', 'No ID that<br><span>survives a re-visit.</span>', 'Without one household ID, round two cannot be matched to round one, and change cannot be measured.',
              f"<div class=card style='left:120px;top:690px;width:420px;transform:rotate(-4deg);font-size:24px'>ROUND 1<br>HH-0412 · Khan Younis</div><div class=card style='left:560px;top:760px;width:380px;transform:rotate(3deg);font-size:24px'>ROUND 2<br>??? · Khan Yunis</div><div class=stamp style='left:390px;top:950px;transform:rotate(-8deg)'>NO MATCH</div>"),
             ('Cleaning', 'Fixing the export,<br><span>not the source.</span>', 'If cleaning happens in a copy of Excel, it happens again next month. Fix it once, in the form or a script.',
              f"<div style='position:absolute;left:110px;top:700px'>{badge('EVERY MONTH · AGAIN · AGAIN · ', size=250, ground=NAVY, color=OFF, center='↻')}</div>")]
    for k, (tag, h, p_, art) in enumerate(items):
        save(f't3-{k + 2}', page(f"""<div style='display:flex;justify-content:space-between;align-items:center'><span class=chip>{tag}</span><span class=lbl>Mistake {k + 1} of 3</span></div>
          <div class=outline style='position:absolute;right:40px;top:120px;font-size:520px'>{k + 1}</div>
          <h2 style='margin-top:150px;position:relative;z-index:3'>{h}</h2><p style='margin-top:30px;max-width:620px;position:relative;z-index:3'>{p_}</p>{art}""", n=k + 2, total=T))
    save('t3-5', page(f"""<div class=lbl>Data Diagnostic</div>
      <h2 style='margin-top:30px'>Send us one export.<br><span>We send back the fixes.</span></h2>
      <div class=rule style='margin:56px 0 30px;background:#1C3566'></div>
      <p>One week. An issues log, a cleaned sample and a plan. Start with a free 20-minute call.</p>
      <div style='margin-top:40px'><span class=swipe style='position:static;display:inline-block'>BOOK AT DESCRIBE.TEAM →</span></div>""", dark=True, n=5, total=T))

# ---------- T4 WORKSHEET (ref "Personal Brand": grid paper, quote marks, marker blocks, vertical page label, arrow) ----------
GRID = gen.GRID
def t4():
    T = 5; vert = lambda n: f"<div class=vert>page {n:02d}</div>"
    g = lambda html: html.replace("class='page  '", f"class='page' style='{GRID}'")
    save('t4-1', g(page(f"""<div class=lbl>Store owners · a worksheet</div>{vert(1)}
      <div style='font-family:Fraunces;font-size:200px;line-height:.6;margin-top:120px;color:{BLUE}'>“</div>
      <h1 style='font-size:112px;line-height:1.18;margin-top:10px'>Your true<br>profit in<br><span class=mark>four lines</span></h1>
      <p style='margin-top:40px;color:{NAVY}'>Fill it in with last month's numbers.</p>
      <div style='position:absolute;right:88px;top:880px;font-size:90px;color:{NAVY}'>→</div>""", n=1, total=T)))
    rows = [('Sales', '40,000'), ('Returns and refunds', '−3,400'), ('Product and fees', '−24,100'), ('What you kept', '12,500')]
    desc = ['What customers paid you, after discounts.', 'Count the shipping you paid both ways.', 'Cost of goods, payment and platform fees.']
    for k in range(3):
        body = ''.join(f"<div style='display:flex;justify-content:space-between;align-items:baseline;padding:24px 0;border-bottom:1.5px solid {RULE};opacity:{1 if i <= k else .22}'><div style='font-family:Fraunces;font-size:46px'>{'<span class=mark>' + rh + '</span>' if i == k else rh}</div><div style='font-family:Plex;font-size:44px;color:{BLUE if i == k else NAVY}'>{rv}</div></div>" for i, (rh, rv) in enumerate(rows))
        save(f't4-{k + 2}', g(page(f"""<div class=lbl>Line {k + 1} of 4</div>{vert(k + 2)}
          <div class=outline style='font-size:300px;margin-top:20px'>{k + 1}</div>
          <p style='margin-top:10px;color:{NAVY}'>{desc[k]}</p><div style='margin-top:40px;background:{OFF};padding:0 10px'>{body}</div>""", n=k + 2, total=T, src='Sample numbers, not a real store.')))
    save('t4-5', page(f"""<div class=lbl>Line 4 · what you kept</div>
      <div style='position:relative;margin-top:60px;align-self:flex-start'><div class=num style='font-size:300px'>31<span style='font-size:140px'>%</span></div>
        <div style='position:absolute;left:-50px;top:-40px'>{scribble(520, 340, BRASS, 6)}</div></div>
      <h2 style='margin-top:40px'>of sales is what<br><span>this store really kept.</span></h2>
      <p style='margin-top:30px'>Want this from your real export? Get the free worksheet at describe.team</p>""", dark=True, n=5, total=T, src='Sample numbers, not a real store.'))

# ---------- T5 DIAGNOSTIC (ref "Business Proposal": big caps, edition line, prepared for / by) ----------
def t5():
    T = 5
    side = lambda inner: f"<div style='position:absolute;left:0;top:0;width:560px;height:1350px;background:{NAVY};padding:88px;color:{OFF};display:flex;flex-direction:column;z-index:2'>{inner}</div>"
    save('t5-1', page(side(f"""<div class=lbl style='color:{DGREY}'>2026 edition · for NGOs</div>
      <div class=caps style='margin-top:auto;font-size:104px'>Data<br>Diag&shy;nostic</div><div style='height:3px;width:70px;background:{BRASS};margin:40px 0'></div>
      <p style='font-size:28px;color:#B9C6DD'>One week to find out why your reports are slow, and what to fix first.</p>
      <div style='margin-top:90px;display:flex;gap:30px;font-size:22px'><div><div class=lbl style='font-size:16px;color:{DGREY}'>Prepared for</div><div style='margin-top:6px'>Your M&amp;E team</div></div>
      <div style='border-left:2px solid #3B5488;padding-left:30px'><div class=lbl style='font-size:16px;color:{DGREY}'>Prepared by</div><div style='margin-top:6px'>.describe(</div></div></div>""")
      + f"<img class=art src='{A}img_t5.png' style='left:540px;top:0;width:540px;height:1350px'>"
      + f"<div style='position:absolute;left:430px;top:150px;z-index:4;transform:rotate(-10deg)'>{badge('ONE WEEK · ONE EXPORT · ONE PLAN · ', size=250, center='5d')}</div>", dark=True).replace('<div class=foot>', "<div class=foot style='display:none'>"))
    steps = [('Day 1', 'You send<br><span>one export.</span>', 'A survey, a beneficiary list or last quarter’s indicator sheet. Under an NDA if you need one.', ['Kobo / ODK export', 'Indicator sheet', 'Last donor report']),
             ('Days 2–4', 'We trace<br><span>every number.</span>', 'Duplicates, missing IDs, broken formulas, and where each indicator really comes from.', ['Duplicates', 'Missing IDs', 'Broken formulas']),
             ('Day 5', 'You get<br><span>three things.</span>', 'An issues log, a cleaned sample, and a one-page plan.', ['Issues log', 'Cleaned sample', 'One-page plan'])]
    for k, (d, h, p_, ticks) in enumerate(steps):
        tk = ''.join(f"<div style='display:flex;gap:20px;align-items:center;font-size:32px;padding:16px 0;border-bottom:1.5px solid {RULE}'><span style='display:inline-flex;width:44px;height:44px;border-radius:50%;background:{BLUE};color:#fff;align-items:center;justify-content:center;font-size:26px'>✓</span>{t}</div>" for t in ticks)
        save(f't5-{k + 2}', page(f"""<div style='display:flex;justify-content:space-between'><div class=lbl>{d}</div><div class=lbl>Step {k + 1} of 3</div></div>
          <div class=rule style='margin:26px 0 0'></div>
          <div class=outline style='position:absolute;right:-30px;top:110px;font-size:440px'>0{k + 1}</div>
          <h2 style='margin-top:200px;font-size:92px;position:relative'>{h}</h2>
          <p style='margin-top:30px;max-width:700px'>{p_}</p><div style='margin-top:40px;max-width:640px'>{tk}</div>""", n=k + 2, total=T))
    save('t5-5', page(f"""<div class=lbl>Next step</div>
      <h2 style='margin-top:auto;font-size:92px'>Book a free<br><span>20-minute call.</span></h2>
      <p style='margin-top:40px;max-width:840px'>We look at one of your reports together and tell you where the weeks go. No preparation needed.</p>
      <div style='margin:50px 0 80px'><span class=swipe style='position:static;display:inline-block'>DESCRIBE.TEAM →</span></div>
      <div style='position:absolute;right:90px;top:200px;transform:rotate(10deg)'>{badge('FREE · 20 MINUTES · FREE · 20 MINUTES · ', size=260, center='20')}</div>""", dark=True, n=5, total=T))

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    t1(); t2(); t3(); t4(); t5()
