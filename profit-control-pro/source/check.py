"""Structural and behavioural checks that the scenarios do not cover."""
import sys,re,zipfile,copy
from test import *
from build import tr
res={}
def growth():
    d=b0(); d['Inc']=[sale(D(2026,3,1),1,10,10) for _ in range(520)]; d['Exp']=[dict(date=D(2026,3,1),cat=CAT['Materials'],amount=1,now=1,pdate=D(2026,3,1),acc=CARD,type='$exVar') for _ in range(310)]
    g,_,_=run(d); return (g('kRev'),g('kExp'),g('stsA'))==(5200,310,20000+5200-310)
def alerts():
    d=b0(); d['Inc']=[sale(D(2026,3,1),1,100,150),dict(client='A',srv='X',qty=1,price=5),sale(D(2026,3,1),1,100,50)]; d['Inc'][2]['acc']=None
    d['Obl']=[dict(name='Rent',cat=CAT['Rent'],amount=500,due=D(2026,3,5),freq='$frOnce')]; d['Exp']=[dict(date=D(2026,3,9),cat=CAT['Rent'],amount=500)]
    d['Pay']=[dict(date=D(2026,3,1),doc='S-9999',amount=5,acc=CARD)]; d['Tr']=[dict(date=D(2026,3,1),type='$trMove',**{'from':CARD},to=CARD,amount=5)]
    g,b,_=run(d); m=[g(('Inc','chk'),i) for i in range(3)]+[g(('Exp','chk')),g(('Pay','chk')),g(('Tr','chk'))]; print(m,'total',g('ChkTotal')); return all(m) and g('ChkTotal')==7  # 6 rows + account mismatch
def periods():
    ok=True
    for mode,a,z in (('$pfCur',D(2026,3,1),D(2026,3,31)),('$pfPrev',D(2026,2,1),D(2026,2,28)),('$pfQuart',D(2026,1,1),D(2026,3,31)),('$pfYear',D(2026,1,1),D(2026,12,31)),('$pfCust',D(2026,1,15),D(2026,2,15))):
        d=demo(); d['period']=dict(mode=mode,**{'from':D(2026,1,15)},to=D(2026,2,15)); bad,g=compare(d); ok&=not bad and (g('PFrom').date(),g('PTo').date())==(a,z)
    return ok
def structure():
    ok=True
    for L in (0,1):
        p=f'{W}/s{L}.xlsx'; b=build(L,demo(),p); wb=openpyxl.load_workbook(p); names=set(wb.defined_names); txt=[]
        z=zipfile.ZipFile(p); ok&=not any('externalLink' in n or 'vba' in n for n in z.namelist())
        for ws in wb:
            tabs=list(ws.tables.values()); 
            for t in tabs:
                c=openpyxl.utils.range_boundaries(t.ref); hd=[ws.cell(c[1],x).value for x in range(c[0],c[2]+1)]; ok&=hd==[k.name for k in t.tableColumns] and len(set(map(str.lower,hd)))==len(hd) and t.autoFilter is not None
                for m in ws.merged_cells.ranges: ok&=m.min_row>c[3] or m.max_row<c[1] or m.min_col>c[2] or m.max_col<c[0]
            for v in ws.data_validations.dataValidation:
                if v.type=='list' and re.fullmatch(r'\w+',v.formula1) and v.formula1 not in names and not re.fullmatch(r'[A-Z]+\d+',v.formula1): ok=False; print('no name',v.formula1)
                ok&=len(v.error or '')<=255 and len(v.errorTitle or '')<=32
            for row in ws.iter_rows():
                for c in row:
                    v=c.value
                    if isinstance(v,str):
                        if v.startswith('='):
                            ok&=len(v)<8000
                            if re.search(r'\bTEXT\(|\[\d+\]',v): ok=False; print(c.coordinate,v[:80])
                            v=' '.join(re.findall(r'"([^"]*)"',v))
                        txt.append(v)
        cyr=[x for x in txt if re.search('[а-яіїєґА-ЯІЇЄҐ]',x)]
        if L==1 and cyr: ok=False; print('Cyrillic in EN:',cyr[:5])
        if L==0:
            en=[x for x in set(txt) if re.fullmatch(r"[A-Za-z][a-z]+( [A-Za-z]+)+",x)]; print('latin-only phrases in UK:',en)
        print('lang',L,'formulas',sum(1 for ws in wb for r in ws.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith('=')))
    return ok
if __name__=='__main__':
    for f in sys.argv[1:]: print(f,'PASS' if globals()[f]() else 'FAIL')
