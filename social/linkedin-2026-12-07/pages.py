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
 'c1': (1, 'ltr', 'Cyber Week · compared with what?', 'Compare with last year,<br><span>not last month.</span>', 'Public UCI Online Retail data (a UK shop, 2010-11). No last-year Cyber Week in the file, so the fallback compared with an ordinary week.', 'c1_img.png', 400),
 'c2': (0, 'ltr', 'Christmas · 16 days left', 'Will it last<br><span>until the 24th?</span>', 'Black Friday week units ÷ 7 = peak daily rate. Compare with the stock you have left.', 'c2_img.png', 400),
 'c3': (0, 'ltr', 'Reading the headlines', 'Referred or influenced?<br><span>Read the verb.</span>', 'Counted, or estimated? Arrived from, or helped along? They can’t be added together.', 'c3_img.png', 400),
 'c4': (1, 'ltr', 'Cyber Monday · pay later', 'A record,<br><span>and a smaller share.</span>', 'Figures as quoted in the post, from Adobe. Growth is against Cyber Monday last year.', 'c4_img.png', 400),
 'c5': (0, 'ltr', 'Before you buy the tool', 'The gap was there<br><span>before the tool.</span>', 'Were the two groups similar before? Try it on part of the business and compare.', 'c5_img.png', 400),
 'n1': (0, 'ltr', 'For NGOs · one-week Data Diagnostic', 'Small problems,<br><span>every reporting cycle.</span>', 'At the end of the week: an issues log, a cleaned sample and a one-page plan.', 'n1_img.png', 400),
 'n2': (1, 'ltr', 'For NGOs · AI and beneficiary data', 'AI on survey data,<br><span>without it leaving.</span>', 'Open-source models on the organisation’s own computer. Personal details removed first.', 'n2_img.png', 400),
}
for n, (dark, d, lbl, h1, src, img, top) in P.items():
    html = f"""<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
<div class='page{' dark' if dark else ''}' dir='{d}'><div class='art' style='top:{top}px;height:{1350-top-150}px;overflow:hidden'><img src='{img}'></div>
<div style='position:relative'><div class='lbl'>{lbl}</div><h1>{h1}</h1></div>
<div class='foot' dir='ltr'>{'<div class=src dir=rtl style="text-align:right;order:2">' + src + '</div>' if d == 'rtl' else '<div class=src>' + src + '</div>'}{LD if dark else LL}</div></div></body></html>"""
    open(n + '.html', 'w').write(html)
