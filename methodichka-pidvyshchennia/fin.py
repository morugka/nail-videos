"""Збірка: python3 -W ignore fin.py  (потрібні PyMuPDF і Playwright)."""
import fitz,os,re,subprocess,content
OUT='Metodychka_Upgrade_Verkhni_formy.pdf'
PARTS=['Ніготь і архітектура','Форми та підбір','Робота крок за кроком']
IDS=re.findall(r'<div class="k">Частина (\d)</div><h2 id="(\w+)">(.*?)</h2>',content.H)
norm=lambda t:re.sub(r'\s+|\u00ad','',t.replace('‑','-')).lower()
def toc(pg):
    h='<div class="tg">'
    for i,t in enumerate(PARTS,1):
        h+=f'<div class="tb"><div class="tn">0{i}</div><div class="tt">{t}</div>'+''.join(f'<div class="r"><span class="t">{n}</span><span class="n"></span><b>{pg.get(k,"00")}</b></div>' for q,k,n in IDS if q==str(i))+'</div>'
    return h+f'</div><div class="r" style="margin-top:18pt"><b style="color:#F4EFE8">Нотатки</b><span class="n"></span><b>{pg.get("notes","00")}</b></div>'
def render(pg):
    css=open('base.css').read()+open('extra.css').read()
    open('body_t.html','w').write('<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet"><style>'+css+'</style></head><body>'+content.H.replace('<!--TOC-->',toc(pg))+'</body></html>')
    subprocess.run(['node','build.js','body_t.html','body.pdf'],check=True);return fitz.open('body.pdf')
subprocess.run(['node','build.js','cover.html','cover.pdf'],check=True)
d=render({});pg={};start=2
for q,k,n in IDS:
    for i in range(start,len(d)):
        x=norm(d[i].get_text())[:140]
        if norm(n) in x and f'частина{q}' in x:pg[k]=i+3;start=i+1;break
    else:raise SystemExit('не знайдено: '+n)
pg['notes']=max(i for i in range(len(d)) if 'нотатки' in norm(d[i].get_text())[:80])+3
d=render(pg);cov=fitz.open('cover.pdf');out=fitz.open();W,H=d[0].rect.width,d[0].rect.height
out.insert_pdf(cov,from_page=0,to_page=0);out.new_page(width=W,height=H);blank={1};out.insert_pdf(d)
if (len(out)+1)%2:out.new_page(width=W,height=H);blank.add(len(out)-1)
out.insert_pdf(cov,from_page=1,to_page=1)
gold=(201/255,169/255,110/255);f=fitz.Font(fontfile='font/m600.ttf');xref=0
for i in range(1,len(out)-1):
    p=out[i];r=p.rect;txt=p.get_text()
    isday='upgrade:верхніформи·частина' in norm(txt)[:80]
    xref=p.insert_image(r,filename='bg.jpg',overlay=False) if not xref else p.insert_image(r,xref=xref,overlay=False)
    if i in blank or isday:continue
    p.insert_font(fontname='M6',fontfile='font/m600.ttf')
    L='UPGRADE: ВЕРХНІ ФОРМИ  —  KM NAIL ARTIST';x=44;yb=r.height-130
    p.draw_line((x,70),(x,yb-f.text_length(L,fontsize=6.5)-10),color=gold,width=.5)
    s=f'{i+1:02d}';p.insert_text((x-f.text_length(s,fontsize=10)/2,r.height-96),s,fontname='M6',fontsize=10,color=gold)
    p.insert_text((x+2.3,yb),L,fontname='M6',fontsize=6.5,color=gold,rotate=90)
out.set_metadata({'title':'Upgrade: Верхні форми — методичка курсу підвищення кваліфікації','author':'Катерина Моруга'})
out.save(OUT,garbage=3,deflate=True);print(len(out),pg)

fin=fitz.open(OUT);rows=[]
for k,cap,what in content.SHOTS:
    sq=lambda t:re.sub(r'\s+','',t.replace('‑','-'))
    pgn=next(i+1 for i in range(5,len(fin)) if sq(cap.upper()) in sq(fin[i].get_text()) and (re.search(rf'(?m)^{k}$',fin[i].get_text()) or any(os.path.exists(f'photos/{k}.{e}') for e in('jpg','jpeg','png'))))
    rows.append(f'| {k} | {pgn} | {cap} | {what} |')
open('FOTO.md','w').write('# Фото для методички\n\nПокладіть файл у photos/ з номером слота (01.jpg) і запустіть fin.py.\n\n| № | Стор. | Підпис | Що зняти |\n|---|---|---|---|\n'+'\n'.join(rows)+'\n');print('\n'.join(rows))
