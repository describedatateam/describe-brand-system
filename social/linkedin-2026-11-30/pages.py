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
 's1': (1, 'ltr', 'Gulf season · 11.11 to month end', 'The best day<br><span>wasn’t Black Friday.</span>', '11–30 Nov 2011 in the public UCI Online Retail dataset (a UK online shop). Not a client.', 's1_img.png', 400),
 's2': (0, 'ltr', 'Black Friday recap · check 1', 'Gross isn’t<br><span>the record.</span>', 'Take out refunds now, and returns in 30 days. Then call it a record.', 's2_img.png', 400),
 's3': (0, 'ltr', 'Black Friday recap · discounts', 'Same sales total.<br><span>Very different year.</span>', 'Group orders by discount. Look at units, margin left, and who was new.', 's3_img.png', 400),
 's4': (1, 'ltr', 'One habit · every number', 'Forecast, so far,<br><span>or final?</span>', 'Label every number you write down with one of three words.', 's4_img.png', 400),
 's5': (0, 'ltr', 'Before the year ends', 'Your January list<br><span>is in your orders.</span>', 'Keep only customers whose first-ever order was Black Friday week.', 's5_img.png', 400),
 'n1': (1, 'rtl', 'فرق المتابعة والتقييم · ٢٠٢٦', 'الفريق أصغر،<br><span>والتقرير بالحجم نفسه.</span>', 'رسم توضيحي: خمس مهام يمكن أن يقوم بها نظام، وثلاث تبقى للفريق (بالذهبي).', 'n1_img.png', 400),
 'n2': (0, 'rtl', 'ديسمبر · التقرير السنوي للمانح', 'خمسة أسئلة<br><span>قبل التقرير السنوي.</span>', 'رسم توضيحي: السؤال الرابع، هل تطابق الأرقام تقرير الربع الماضي؟', 'n2_img.png', 400),
}
for n, (dark, d, lbl, h1, src, img, top) in P.items():
    html = f"""<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
<div class='page{' dark' if dark else ''}' dir='{d}'><div class='art' style='top:{top}px;height:{1350-top-150}px;overflow:hidden'><img src='{img}'></div>
<div style='position:relative'><div class='lbl'>{lbl}</div><h1>{h1}</h1></div>
<div class='foot' dir='ltr'>{'<div class=src dir=rtl style="text-align:right;order:2">' + src + '</div>' if d == 'rtl' else '<div class=src>' + src + '</div>'}{LD if dark else LL}</div></div></body></html>"""
    open(n + '.html', 'w').write(html)
