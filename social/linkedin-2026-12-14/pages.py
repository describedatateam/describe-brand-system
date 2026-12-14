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
 's1': (1, 'ltr', 'Saudi cloud regions · as of 14 Dec', 'Announced is not<br><span>available.</span>', 'Dates as stated by Microsoft and AWS. No official launch announcement found for either yet.', 's1_img.png', 400),
 'g1': (0, 'ltr', 'Holiday gift cards', 'Sold is not<br><span>earned.</span>', 'Cards not yet used are money received, not revenue. Sample of 100 cards.', 'g1_img.png', 400),
 'g2': (1, 'ltr', 'Gift card check · public data', 'Under 0.1% here.<br><span>Not in a gift shop.</span>', 'UCI Online Retail, a UK wholesaler, Dec 2010 to Dec 2011. Prices stored without VAT.', 'g2_img.png', 400),
 'm1': (0, 'ltr', 'Quiet week · check your metrics', 'Reports don’t break.<br><span>They drift.</span>', 'Pick three metrics. Compare this month’s figure with a manual count of a sample.', 'm1_img.png', 400),
 'y1': (1, 'ltr', 'Before January', 'The full year,<br><span>in one sheet.</span>', 'Export 12 months from each system, one row per transaction, then check against the bank.', 'y1_img.png', 400),
 'a1': (0, 'rtl', 'مراجعة المؤشرات', 'المجموع ٤٨٠.<br><span>أين ذهب ٢٨ شخصاً؟</span>', 'مثال مصنوع للتوضيح، لا من برنامج حقيقي.', 'a1_img.png', 420),
 'a2': (1, 'rtl', 'فحص البيانات · اليوم الأول', 'ملف واحد<br><span>يكفي للبداية.</span>', 'احذفوا الأسماء وأرقام الهواتف قبل الإرسال.', 'a2_img.png', 420),
 'e1': (0, 'ltr', 'For NGOs · before the data', 'Who is allowed<br><span>to see this?</span>', 'Usually counts and categories are enough. Names stay with the organisation.', 'e1_img.png', 400),
 'e2': (1, 'ltr', 'For NGOs · Data Diagnostic', 'The form changed.<br><span>The sheet didn’t.</span>', 'Keep a change log next to the form, and map old and new answers before calculating.', 'e2_img.png', 400),
 'a3': (0, 'rtl', 'قبل شراء نظام جديد', 'أصلحوا الأساس<br><span>قبل النظام.</span>', 'كل رقم في التقرير يجب أن يعود إلى مصدره. توضيح، لا بيانات حقيقية.', 'a3_img.png', 420),
 'a4': (1, 'rtl', 'نهاية أسبوع الفحص', 'سجل المشكلات:<br><span>ما يُصلح أولاً.</span>', 'أمثلة مصنوعة للتوضيح.', 'a4_img.png', 420),
}
for n, (dark, d, lbl, h1, src, img, top) in P.items():
    html = f"""<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
<div class='page{' dark' if dark else ''}' dir='{d}'><div class='art' style='top:{top}px;height:{1350-top-150}px;overflow:hidden'><img src='{img}'></div>
<div style='position:relative'><div class='lbl'>{lbl}</div><h1>{h1}</h1></div>
<div class='foot' dir='ltr'>{'<div class=src dir=rtl style="text-align:right;order:2">' + src + '</div>' if d == 'rtl' else '<div class=src>' + src + '</div>'}{LD if dark else LL}</div></div></body></html>"""
    open(n + '.html', 'w').write(html)
