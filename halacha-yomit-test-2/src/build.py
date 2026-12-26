import os,re
D=os.path.dirname(os.path.abspath(__file__))
r=lambda f:open(os.path.join(D,f),encoding='utf-8').read()
html='''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns=%%27http://www.w3.org/2000/svg%%27 viewBox=%%270 0 100 100%%27%%3E%%3Ctext y=%%27.9em%%27 font-size=%%2790%%27%%3E📜%%3C/text%%3E%%3C/svg%%3E">
<title>לומדת חזרה · הלכה יומית · מבחן מס׳ 2 (שאלות 31–60)</title><style>%s%s</style></head><body>
<header class="topbar" id="topbar" hidden><button class="menu-btn" id="menuBtn" aria-label="תפריט">☰</button><div class="brand"><span class="brand-mark">ה</span><span class="brand-text">לומדת חזרה · הלכה יומית · מבחן מס׳ 2</span></div><div class="prog"><div class="prog-bar"><div class="prog-fill" id="progFill"></div></div><span id="progText">0%%</span></div><button class="fs-btn top-fs" type="button"></button><span class="pts">⭐ <span id="points">0</span></span><span class="who" id="whoName"></span></header>
<div class="layout"><nav class="side" id="side" hidden></nav><main id="view"></main></div><div class="scrim" id="scrim" hidden></div><div class="toast" id="toast"></div><div class="gpop" id="gpop" hidden></div>
<script>%s</script><script>window.GLOSS=[];</script><script>%s</script></body></html>'''%(r('fonts.css'),r('style.css'),r('content.js'),r('app.js'))
assert not re.search(r'(src|href)=["\']?https?:',html)
out=os.path.join(os.path.dirname(D),'index.html');open(out,'w',encoding='utf-8').write(html);print(out,len(html)//1024,'KB')
