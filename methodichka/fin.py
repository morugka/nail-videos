import fitz,re,subprocess,sys,unicodedata
TOC=[('День 1 · Основи та комбі‑манікюр',None),('s11','Зовнішній вигляд майстра'),('s12','Робоче місце майстра'),('s13','Техніка для роботи'),('s14','Інструменти'),('s15','Будова шкіри'),('s16','Анатомія нігтя'),('s17','Захворювання нігтів'),('s18','Види манікюру'),('s19','Технологія комбі‑манікюру'),
('День 2 · Архітектура і базова система',None),('s21','Дезінфекція і стерилізація'),('s22','Зняття покриття фрезером'),('s23','Підготовка нігтя до покриття'),('smat','Види матеріалів для манікюру'),('s24','Бази та покриття базою'),('s25','Архітектура і форма нігтя'),
('День 3 · Гель‑лак і укріплення',None),('salg','Алгоритм нанесення матеріалу'),('s31','Покриття кольоровим гель‑лаком'),('s32','Укріплення нігтів гелем'),('s33','Тріщини, сколи і дрібний ремонт'),('schk','Контрольний список майстра'),
('Після курсу',None),('s41','Що потрібно для старту'),('s42','Як фотографувати роботи'),('s43','Де шукати перших клієнтів'),('s44','Пам’ятка майстра'),('Нотатки',None)]
def norm(t):return re.sub(r'\s+',' ',t.replace('‑','-')).lower()
def toc_html(pages):
    blocks=[];cur=None
    for a,b in TOC:
        if b is None:
            if a=='Нотатки':continue
            cur=[a.split('·')[-1].strip(),[]];blocks.append(cur)
        else:cur[1].append(f'<div class="r"><span class="t">{b}</span><span class="n"></span><b>{pages.get(a,"")}</b></div>')
    h='<div class="tg">'
    for i,(t,rows) in enumerate(blocks):h+=f'<div class="tb"><div class="tn">0{i+1}</div><div class="tt">{t}</div>{"".join(rows)}</div>'
    h+=f'</div><div class="r" style="margin-top:18pt"><b style="color:#F4EFE8">Нотатки</b><span class="n"></span><b>{pages.get("notes","")}</b></div>'
    return h
def _old(pages):
    h=''
    for a,b in TOC:
        if b is None:
            if a=='Нотатки':h+=f'<div class="r" style="margin-top:12pt"><b>Нотатки</b><span class="n"></span><b>{pages.get("notes","")}</b></div>'
            else:h+=f'<div class="d">{a}</div>'
        else:h+=f'<div class="r"><span class="t">{b}</span><span class="n"></span><b>{pages.get(a,"")}</b></div>'
    return h
src=open('body.html').read()
def render(pages):
    open('body_t.html','w').write(src.replace('<!--TOC-->',toc_html(pages)))
    subprocess.run(['node','build.js','body_t.html','body.pdf'],check=True)
    return fitz.open('body.pdf')
d=render({k:'00' for k,_ in TOC})
pages={};start=2
for k,t in TOC:
    if t is None:continue
    for i in range(start,len(d)):
        if norm(t) in norm(d[i].get_text()):
            pages[k]=i+3;start=i;break
for i in range(len(d)-1,3,-1):
    if 'нотатки' in norm(d[i].get_text()):pages['notes']=i+3;break
print(pages)
d=render(pages)
cov=fitz.open('cover.pdf')
out=fitz.open();out.insert_pdf(cov,from_page=0,to_page=0)
W,H=d[0].rect.width,d[0].rect.height
out.new_page(width=W,height=H);blank={1}
out.insert_pdf(d)
if (len(out)+1)%2:out.new_page(width=W,height=H);blank.add(len(out)-1)
out.insert_pdf(cov,from_page=1,to_page=1)
cream=(244/255,239/255,232/255);gold=(201/255,169/255,110/255);lab=(201/255,169/255,110/255)
n=len(out)
for i in range(1,n-1):
    p=out[i];r=p.rect
    txt=p.get_text()
    p.insert_image(r,filename='bg.jpg',overlay=False)
    if i in blank:continue
    isday='впевненийстарт' in norm(txt[:120]).replace(' ','') and len(txt)<400
    if isday:continue
    p.insert_font(fontname='M6',fontfile='font/m600.ttf')
    f=fitz.Font(fontfile='font/m600.ttf')
    x=44
    lbl='ВПЕВНЕНИЙ СТАРТ  —  KM NAIL ARTIST'
    L=f.text_length(lbl,fontsize=6.5)
    yb=r.height-130
    p.draw_line((x,70),(x,yb-L-10),color=gold,width=0.5)
    s=f'{i+1:02d}'
    p.insert_text((x-f.text_length(s,fontsize=10)/2,r.height-96),s,fontname='M6',fontsize=10,color=lab)
    p.insert_text((x+2.3,yb),lbl,fontname='M6',fontsize=6.5,color=lab,rotate=90)
out.save('Metodychka_Vpevnenyi_start.pdf',garbage=3,deflate=True)
print(n)
