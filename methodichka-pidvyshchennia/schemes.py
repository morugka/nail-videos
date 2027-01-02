"""Авторські схеми (SVG) у стилі методички."""
import math
G='#C9A96E';L='#F4EFE8';D='#8f7a53';SK='#B88B77';SKL='#D9AE99';RED='#D9776A';OK='#8FB58A';MUT='#a59a8c'
def svg(w,h,b):return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
def t(x,y,s,sz=10,c=L,a='middle',w=500):return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{w}">{s}</text>'
def ln(x1,y1,x2,y2,c=G,w=1,dash=''):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def g(x,y,b,s=1):return f'<g transform="translate({x},{y}) scale({s})">{b}</g>'
def path(d,f='none',s=G,w=1.4,o=1,extra=''):return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" fill-opacity="{o}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def tick(x,y,ok=True):
    return path(f'M{x-6},{y} l4,5 l9,-11',s=OK,w=2.4) if ok else path(f'M{x-5},{y-5} l10,10 M{x+5},{y-5} l-10,10',s=RED,w=2.4)
FING='M0,46 C40,42 68,42 92,50 L200,62 C226,68 228,102 198,114 C140,128 60,126 0,122 Z'
def finger():return path(FING,SK,SKL,1,.45)
NAT={'std':'M92,50 Q155,34 226,64','beak':'M92,50 C140,30 205,38 240,92','tr':'M92,50 C140,60 195,54 244,30','flat':'M92,50 L240,57'}
def natural(k):return path(NAT[k],s='#F3C9BB',w=4.5)
def arc(cx,cy,w,p,th=0,fill='none',s=G,sw=2,thin=False):
    """Вигляд з торця: дуга, що становить частку p кола; cx,cy — середина хорди; w — ширина."""
    a=math.pi*p;r=w/(2*math.sin(a)) if p<=.5 else w/2
    oy=cy+r*math.cos(a)
    def P(R,b,yy=oy):return f'{cx+R*math.sin(b):.1f},{yy-R*math.cos(b):.1f}'
    big=1 if p>.5 else 0
    if not th:return path(f'M{P(r,-a)} A{r:.1f},{r:.1f} 0 {big} 1 {P(r,a)}',s=s,w=sw)
    if thin:  # звужується до кутів
        top=r*(1-math.cos(a)); h=top-th
        ri=((w/2)**2+h*h)/(2*h); 
        return path(f'M{P(r,-a)} A{r:.1f},{r:.1f} 0 {big} 1 {P(r,a)} A{ri:.1f},{ri:.1f} 0 0 0 {P(r,-a)} Z',fill,s,1.3,.55)
    R=r+th
    return path(f'M{P(R,-a)} A{R:.1f},{R:.1f} 0 {big} 1 {P(R,a)} L{P(r,a)} A{r:.1f},{r:.1f} 0 {big} 0 {P(r,-a)} Z',fill,s,1.3,.55)

def types():
    b='';N=[('std','Стандартний'),('beak','Клюючий'),('tr','Трамплін'),('flat','Плаский')]
    for i,(k,n) in enumerate(N):
        x,y=(i%2)*270,(i//2)*158
        b+=g(x,y,finger()+natural(k)+t(125,148,n.upper(),9.5,G,w=600),1)
    return svg(530,312,b)
def arches():
    b=''
    for i,p in enumerate((10,20,30,40,50)):
        x=54+i*106
        b+=arc(x,70,74,p/100,5,G)+t(x,98,f'{p}%',13,L,w=600)
    for x1,x2,n in((17,196,'пласка і класична'),(229,303,'середня'),(335,515,'арочна')):
        b+=ln(x1,110,x2,110,D)+t((x1+x2)/2,126,n.upper(),8.2,G,w=600)
    return svg(530,132,b)
def material(end,apx,top,droop=0,th=9):
    """Матеріал поверх нігтя: end — кінець довжини, apx/top — апекс."""
    ey=66+droop
    return path(f'M93,49 C{apx-38},{top} {apx-14},{top} {apx},{top} C{apx+40},{top} {end-50},{ey-16} {end},{ey-th/2} L{end},{ey+th/2} C{end-40},{ey-2} 240,66 218,64 Q155,36 93,50 Z',G,G,1.3,.5)
SHORT='M93,49 C118,31 150,29 168,31 C200,35 232,50 250,62 L250,72 C240,70 226,66 214,62 Q155,36 93,50 Z'
FLAT='M93,49 C130,18 158,18 180,20 C226,24 280,44 320,58 L320,67 L214,67 L204,62 Q155,36 93,50 Z'
def apex():
    def one(end,ap,top,n):
        return finger()+(path(SHORT,G,G,1.3,.5) if end<260 else material(end,ap,top,4))+natural('std').replace('226,64','212,58')+ln(ap,top-2,ap,top-17,L,.9)+t(ap,top-21,'апекс',9.5)+path('M190,76 h34',s=RED,w=2.5)+t(230,96,'стресова зона',9,L,'start')+t(150,146,n.upper(),9,G,w=600)
    return svg(560,168,g(0,20,one(246,168,31,'коротка довжина: апекс нижчий'),.9)+g(275,20,one(312,178,20,'велика довжина: апекс вищий'),.9))
def torec():
    b=arc(95,78,104,.45,9,G)+t(95,18,'конвекс — верхня арка',9.5)+ln(95,22,95,29,L,.8)
    b+=t(95,88,'конкейв — нижня арка',9.5)+ln(95,78,95,50,L,.8)+tick(95,112)+t(95,136,'ТОВЩИНА ОДНАКОВА',8.5,G,w=600)
    b+=arc(270,78,104,.45,14,G,thin=True)+tick(270,112,False)+t(270,136,'ТОНКІ КУТИ',8.5,G,w=600)
    # товстий центр зверху, пласка нижня
    b+=path('M393,78 C393,14 497,14 497,78 L486,78 C480,62 410,62 404,78 Z',G,G,1.3,.55)+tick(445,112,False)+t(445,136,'НАДЛИШОК ПО ЦЕНТРУ',8.5,G,w=600)
    return svg(530,146,b)
def axis():
    F='M0,40 C60,34 120,36 190,36 C262,35 330,30 372,42 C398,50 398,86 372,94 C330,106 262,100 190,100 C120,101 60,103 0,97 Z'
    b=path(F,SK,SKL,1,.45)
    b+=path('M316,45 C345,40 385,46 394,57 L456,60 L456,76 L394,79 C385,90 345,96 316,91 C306,78 306,58 316,45 Z',G,G,1.2,.5)
    b+=ln(6,68,500,68,L,1.1,'6 4')
    for x in(108,228):b+=path(f'M{x},39 q6,29 0,58',s=D,w=1)
    for x,n in((54,'проксимальна'),(168,'проміжна'),(270,'дистальна')):b+=t(x,120,n,9.5)
    b+=t(505,60,'вісь',10,G,w=600)
    return svg(530,128,b)
def lowpar():
    b=finger()+path(FLAT,G,G,1.3,.5)+ln(0,86,330,86,L,1,'6 4')+t(336,89,'бічна вісь пальця',9.5,L,'start')
    b+=ln(196,67,322,67,RED,1.6)+t(336,65,'нижня паралель',9.5,RED,'start')
    return svg(460,130,b)
def topv(k,W=46,H=118):
    """Форма зверху. Початок координат — середина кутикули."""
    w=W/2
    cut=f'M{-w*.86},4 Q0,-13 {w*.86},4 '
    if k=='nocut':return path(f'M{-w},-2 L{-w*.72},12 Q0,-2 {w*.72},12 L{w},-2 L{w},{H} L{-w},{H} Z',G,G,1.3,.3)
    if k=='sq':body=f'C{w},12 {w},26 {w},40 L{w},{H} L{-w},{H} L{-w},40 C{-w},26 {-w},12 {-w*.86},4 Z'
    if k=='sqn':body=f'C{w},12 {w},26 {w},36 L{w*.84},{H} L{-w*.84},{H} L{-w},36 C{-w},26 {-w},12 {-w*.86},4 Z'
    if k=='al':body=f'C{w*1.05},16 {w},34 {w*.96},46 C{w*.84},{H*.74} {w*.5},{H} 0,{H} C{-w*.5},{H} {-w*.84},{H*.74} {-w*.96},46 C{-w},34 {-w*1.05},16 {-w*.86},4 Z'
    if k=='st':body=f'C{w*1.05},16 {w},34 {w*.94},44 C{w*.7},{H*.7} {w*.22},{H} 0,{H+10} C{-w*.22},{H} {-w*.7},{H*.7} {-w*.94},44 C{-w},34 {-w*1.05},16 {-w*.86},4 Z'
    if k=='ba':body=f'C{w*1.05},16 {w},34 {w*.96},44 L{w*.46},{H+4} L{-w*.46},{H+4} L{-w*.96},44 C{-w},34 {-w*1.05},16 {-w*.86},4 Z'
    return path(cut+body,G,G,1.3,.3)
def sidev(ap=.4,h=20,drop=6,W=175,apx=True):
    """Профіль форми: ap — місце апекса (частка довжини), h — висота, drop — опускання кінця."""
    x=ap*W
    if h<=6:d=f'M0,40 C12,{36-h} 30,{35-h} 46,{35-h} L{W},{36-h+drop}'
    else:d=f'M0,40 C{x*.35},{40-h} {x*.7},{40-h} {x},{40-h} C{x+W*.22},{40-h} {W*.84},{38-h*.55+drop*.6} {W},{40-h*.25+drop}'
    b=path(d,s=G,w=3)
    if apx and h>6:b+=f'<circle cx="{x}" cy="{40-h}" r="3.2" fill="{L}"/>'+t(x,40-h-8,'апекс',8.5)
    return b
def card(shape,ap,h,drop,p,apx=True):
    b=g(62,26,f'<g transform="rotate(0)">{topv(shape)}</g>',.93)
    b+=g(150,50,sidev(ap,h,drop,apx=apx))
    b+=arc(437,92,78,p/100,0,sw=3)+t(437,116,f'арка ≈ {p}%',10.5,L,w=600)
    for x,n in((62,'зверху'),(237,'збоку'),(437,'з торця')):b+=t(x,162,n.upper(),8,MUT,w=600)
    return svg(530,168,b)
def walls():
    b=''
    for x,k in((75,'sq'),(140,'sqn')):b+=g(x,22,topv(k),.9)
    for x,k in((300,'al'),(370,'st'),(440,'ba')):b+=g(x,22,topv(k),.9)
    return svg(530,172,b+ln(215,14,215,150,D,.7)+t(108,164,'ПАРАЛЕЛЬНІ СТІНКИ',9,G,w=600)+t(370,164,'ЗВУЖЕНІ СТІНКИ',9,G,w=600))
def sizes():
    def one(x,w,ok,n,s):
        r=g(x,0,path('M-62,104 C-70,66 -52,56 -40,62 C-20,38 20,38 40,62 C52,56 70,66 62,104 Z',SK,SKL,1,.45))
        r+=arc(x,66,80,.3,0,s='#F3C9BB',sw=4)
        r+=arc(x,66 if w>=84 else 58,w,.38,0,s=G,sw=2.6)
        return r+tick(x,122,ok)+t(x,145,n.upper(),9,G,w=600)+t(x,159,s,9,MUT)
    return svg(530,166,one(90,58,False,'замала','розтискається на нігті')+one(265,88,True,'ваш розмір','лягає без зусилля')+one(440,118,False,'завелика','збоку буде сходинка'))
def growth():
    def one(yd,ok,n):
        y=yd
        f=path(f'M94,45 C130,18 190,12 230,26 L318,46 L318,{54} L216,{y} C190,{y} 130,{y-14} 94,54 Z',G,G,1.5,.28)
        return finger()+natural('std').replace('226,64','212,60')+f+f'<circle cx="203" cy="66" r="4.2" fill="{RED}"/>'+ln(206,70,226,128,L,.8)+t(232,140,'точка росту',9.5)+tick(60,146,ok)+t(75,150,n,9.5,G,'start',600)
    return svg(560,160,g(0,12,one(75,True,'перекрита'),.82)+g(292,12,one(56,False,'відкрита'),.82))
def setform():
    def form(rot,dx,dy,fill=.5):
        return f'<g transform="translate({dx},{dy}) rotate({rot},92,48)">'+path('M92,46 C130,18 190,14 228,28 L306,44 L304,54 L210,62 C180,54 130,46 92,54 Z',G,G,1.4,fill)+'</g>'
    def a(d):return path(d,s=L,w=1.5,extra='marker-end="url(#m)"')
    defs=f'<defs><marker id="m" viewBox="0 0 8 8" refX="5" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{L}"/></marker></defs>'
    base=finger()+natural('std').replace('226,64','210,60')
    s1=base+form(-32,10,0)+a('M150,4 L118,22')
    s2=base+form(-15,2,0)+a('M292,-26 Q306,-8 302,16')
    s3=base+form(0,0,0)+a('M168,-10 L168,10')
    r=''
    for i,(s,n) in enumerate(((s1,'1 · торкнулися біля кутикули'),(s2,'2 · плавно опускаємо'),(s3,'3 · притиснули до точок росту'))):
        r+=g(i*188,62,s,.56)+t(i*188+84,154,n,8.4,G,w=600)
    return svg(560,162,defs+r)
def fills():
    def one(fill,ok,n):
        o=path('M0,0 C36,-30 100,-32 140,-18 L220,-2 L220,6 L122,14 C90,6 36,4 0,8 Z',s=G,w=1.6)
        m={'ok':'M6,2 C40,-22 100,-25 138,-13 L190,-3 L190,3 L122,11 C90,3 36,2 6,5 Z','few':'M44,-8 C60,-20 90,-22 108,-18 L112,4 C90,2 66,0 44,2 Z','much':'M-6,4 C36,-28 100,-31 140,-17 L218,-2 L218,14 L122,26 C90,20 36,18 -6,14 Z'}[fill]
        return path(m,'#E7B9A8','none',0,.85)+o+tick(110,46,ok)+t(110,70,n.upper(),9,G,w=600)
    return svg(560,112,g(6,38,one('few',False,'замало'),.78)+g(194,38,one('ok',True,'достатньо'),.78)+g(382,38,one('much',False,'забагато'),.78))
def zones():
    o=topv('sq',90,150)
    b=g(120,24,o+ln(-45,46,45,46,RED,1.3,'5 4')+path('M-38,10 Q0,-6 38,10 L42,44 L-42,44 Z','#7fa0c0','none',0,.35)+path('M-44,48 H44 V92 H-44 Z',RED,'none',0,.35)+path('M-44,94 H44 V149 H-44 Z',OK,'none',0,.35))
    for y,h,s in((48,'Біля кутикули','Матеріалу мінімум: тонкий перехід без сходинки.'),(98,'Стресова зона','Найбільша товщина: тут ніготь тримає навантаження.'),(146,'Вільний край','Рівна товщина, близько 1 мм, разом із кутами.')):
        b+=ln(170,y-4,205,y-4,D)+t(214,y-6,h,11,G,'start',700)+t(214,y+9,s,9.5,L,'start',400)
    return svg(530,182,b)
