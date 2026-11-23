# HTML pages (1080x1350) around the images from gen.py; shot.js screenshots them.
import re
B = '/home/claude/describe-brand-system'; F = 'file://' + B + '/decisions/fonts/'
LD = re.sub(r'<metadata>.*?</metadata>', '', open(B + '/wordmark/lockup-horizontal-compact-dark.svg').read(), flags=re.S)
LL = re.sub(r'<metadata>.*?</metadata>', '', open(B + '/wordmark/lockup-horizontal-compact-light.svg').read(), flags=re.S)
CSS = f"""@font-face{{font-family:Fraunces;src:url('{F}Fraunces%255BSOFT,WONK,opsz,wght%255D.ttf')}}
@font-face{{font-family:Readex;src:url('{F}ReadexPro%255BHEXP,wght%255D.ttf')}}
@font-face{{font-family:Plex;src:url('{F}IBMPlexMono-Medium.ttf');font-weight:500}}
*{{margin:0;box-sizing:border-box}} html,body{{width:1080px;height:1350px}}
.page{{width:1080px;height:1350px;padding:88px 88px 72px;display:flex;flex-direction:column;position:relative;overflow:hidden;background:#F6F8FC;color:#092052;font-family:Readex;font-weight:300}}
.dark{{background:#092052;color:#F6F8FC}}
h1{{font-family:Fraunces;font-weight:300;font-variation-settings:'SOFT' 0,'WONK' 0;font-size:80px;line-height:1.06;letter-spacing:-1.5px;margin-top:30px}}
h1 span{{color:#0F58E5}} .dark h1 span{{color:#4F86F7}}
[dir=rtl] h1{{font-family:Readex;font-weight:400;font-size:76px;line-height:1.25;letter-spacing:0}}
.lbl{{font-family:Plex;font-weight:500;font-size:22px;letter-spacing:3px;text-transform:uppercase;color:#64748B}}
[dir=rtl] .lbl{{font-family:Readex;font-weight:500;letter-spacing:0;font-size:26px}}
.dark .lbl,.dark .src{{color:#8A99B0}}
.foot{{position:relative;z-index:5;margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;gap:40px}}
.foot svg{{height:46px;width:auto;flex:none}}
.src{{font-size:20px;color:#64748B;max-width:640px;line-height:1.4}} [dir=rtl] .src{{font-size:22px}}
.art{{position:absolute;left:0;width:1080px}}"""
P = {
 'p1': (0, 'ltr', 'Black Friday · new customers', '79 new customers.<br><span>One spent £8,438.</span>', 'Black Friday week 2011 in the public UCI Online Retail dataset. Not a client.', 'p1_img.png', 400),
 'k1': (1, 'ltr', 'Black Friday · 10am', 'Four numbers.<br><span>Ten minutes.</span>', 'If orders are down and checkout errors are up, it’s a checkout problem, not a demand problem.', 'k1_img.png', 400),
 'k2': (0, 'ltr', 'Holiday traffic · conversion', 'Same customers.<br><span>Lower conversion.</span>', 'Sample data. Work out conversion for people only, then compare with last year.', 'k2_img.png', 400),
 'p2': (1, 'ltr', 'Before Black Friday · one sum', 'At 30% off,<br><span>check what’s left.</span>', 'Price − cost − shipping − payment fees. Do it for each bestseller, then again at the discount.', 'p2_img.png', 400),
 'k3': (0, 'ltr', 'Before you close 2026', 'Write down why<br><span>while you remember.</span>', 'One page: five key numbers by month, and one line next to each spike or dip.', 'k3_img.png', 400),
 'n1': (1, 'ltr', 'NGO data · indicator dashboards', 'One row<br><span>per indicator.</span>', 'An indicator reference sheet: the first thing we fill in during a one-week Data Diagnostic.', 'n1_img.png', 400),
 'n2': (0, 'ltr', 'NGO data · one indicator', 'One indicator.<br><span>Three answers.</span>', '% of participants reporting improved wellbeing, divided three ways. Sample, not a real programme.', 'n2_img.png', 400),
}
for n, (dark, d, lbl, h1, src, img, top) in P.items():
    html = f"""<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
<div class='page{' dark' if dark else ''}' dir='{d}'><div class='art' style='top:{top}px;height:{1350-top-150}px;overflow:hidden'><img src='{img}'></div>
<div style='position:relative'><div class='lbl'>{lbl}</div><h1>{h1}</h1></div>
<div class='foot' dir='ltr'>{'<div class=src dir=rtl style="text-align:right;order:2">' + src + '</div>' if d == 'rtl' else '<div class=src>' + src + '</div>'}{LD if dark else LL}</div></div></body></html>"""
    open(n + '.html', 'w').write(html)
