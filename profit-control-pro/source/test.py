import json,random,copy,datetime as dt,sys,os
from build import build; from data import *; from run import *; from model import model,eom,addm
from schema import SYSVAL
W=os.environ.get('PCP_TMP','/tmp/pcp_test'); os.makedirs(W,exist_ok=True)
D=dt.date; n_=[0]
def run(d,L=0):
    n_[0]+=1; p=f'{W}/t{os.getpid()}_{n_[0]}.xlsx'; b=build(L,copy.deepcopy(d),p); wb=calc(p,W+'/calc'); e=errors(wb); assert not e,e[:5]
    return getter(b,wb),b,wb
def cell(g,t,k,i): return g((t,k),i)
def compare(d,L=0):
    g,b,wb=run(d,L); a,z=g('PFrom').date(),g('PTo').date(); m=model(copy.deepcopy(d),a,z); bad=[]
    for k,v in m.items():
        x=g(k)
        if k=='dShort': x=x.date() if hasattr(x,'date') else None; ok=x==v
        else: ok=abs((x or 0)-v)<.015
        if not ok: bad.append((k,x,v))
    return bad,g
R=D(2026,3,31); CASH,CARD,RES,TAXA=ACC
def b0(**p):
    d=base(D(2026,1,1),R); d['params'].update(p); d['Acc'][1]['open']=20000
    d['Srv']=[dict(name='X',price=1000,cost=200,var=50,active='$stYes',cat=d['IncCat'][0]['name'])]; d['Cli']=[dict(name='A'),dict(name='B')]; return d
def sale(day,q,price,now=None,**k): return dict(date=day,client='A',srv='X',qty=q,price=price,now=now,pdate=day if now else None,acc=CARD if now else None,**k)
rep=[]
def T(no,uk,en,checks,fix=('','')):
    rows=[(u,e,exp,act) for u,e,exp,act in checks]; ok=all((abs(a-x)<.01 if isinstance(x,(int,float)) and isinstance(a,(int,float)) else a==x) for _,_,x,a in rows)
    rep.append(dict(no=no,uk=uk,en=en,ok=ok,checks=[(u,e,str(x),str(round(a,2) if isinstance(a,float) else a)) for u,e,x,a in rows])); print(no,'PASS' if ok else 'FAIL',[(x,a) for *_,x,a in rows])
st=lambda k,L=0:SYSVAL[k][L]
def scenarios1():
    d=demo(); d['period']=dict(mode='$pfCust',**{'from':D(2026,1,1)},to=R); g,_,wb=run(d)
    a=[wb['CASHFLOW'].cell(r,3).value for r in (8,9,10)]
    T(0,'Базовий набір: 3 місяці','Base data: 3 months',[('Надходження, січень','Receipts, January',45000,a[0]),('Надходження, лютий','Receipts, February',22000,a[1]),('Надходження, березень','Receipts, March',36000,a[2]),('Разом за квартал','Quarter total',103000,g('kRec'))])
    z,_,_=run(b0()); z0=z('stsCurrent')
    d=b0(); d['Inc']=[sale(D(2026,3,2),1,1000,400)]; g1,_,_=run(d); d['Pay']=[dict(date=D(2026,3,9),doc='S-0001',amount=600,acc=CARD)]; g,_,_=run(d)
    T(1,'Часткова оплата','Partial payment',[('Борг після 400 грн','Debt after 400',600,g1('kDebt')),('Виручка','Revenue',1000,g('kRev')),('Надходження','Receipts',1000,g('kRec')),('Борг','Debt',0,g('kDebt')),('Статус','Status',st('psPaid'),cell(g,'Inc','status',0)),('Приріст грошей','Cash increase',1000,g('stsA')-z('stsA'))])
    d=b0(); d['Inc']=[sale(D(2026,3,20),1,1500)]; g,_,_=run(d)
    T(2,'Неоплачений рахунок','Unpaid invoice',[('Борг','Debt',1500,g('kDebt')),('Гроші не змінилися','Cash unchanged',20000,g('stsA')),('SAFE-TO-SPEND не змінився','SAFE-TO-SPEND unchanged',z0,g('stsCurrent'))])
    d=b0(); d['Obl']=[dict(name='Rent',cat=CAT['Rent'],amount=8000,due=D(2026,3,31),freq='$frOnce')]; g1,_,_=run(d); d['Obl'][0].update(pdate=R,acc=CARD); g,_,_=run(d)
    T(3,'Оплата зобовʼязання','Paying an obligation',[('Гроші до оплати','Cash before',20000,g1('stsA')),('Гроші після','Cash after',12000,g('stsA')),('Статус','Status',st('psPaid'),cell(g,'Obl','status',0)),('Зобовʼязання у розрахунку','Obligations in the calculation',0,g('stsB')),('SAFE-TO-SPEND до','SAFE-TO-SPEND before',12000,g1('stsCurrent')),('SAFE-TO-SPEND після','SAFE-TO-SPEND after',12000,g('stsCurrent'))])
    d=b0(); d['Tr']=[dict(date=D(2026,3,10),type='$trMove',**{'from':CARD},to=CASH,amount=5000)]; g,_,_=run(d)
    T(4,'Переказ між рахунками','Transfer between accounts',[('Усі гроші','Total cash',20000,g('stsA')),('Картка','Card',15000,cell(g,'Acc','bal',1)),('Готівка','Cash account',5000,cell(g,'Acc','bal',0)),('Виручка','Revenue',0,g('kRev')),('Надходження','Receipts',0,g('kRec')),('Витрати','Expenses',0,g('kExp'))])
    d=b0(); d['Res']=[dict(date=D(2026,3,1),name='R',type='$rsProt',amount=3000)]; g1,_,_=run(d); d['Tr']=[dict(date=D(2026,3,10),type='$trMove',**{'from':CARD},to=RES,amount=3000)]; g,_,_=run(d)
    T(5,'Захищений резерв','Protected reserve',[('SAFE-TO-SPEND з резервом','SAFE-TO-SPEND with reserve',17000,g1('stsCurrent')),('Після переказу на резервний рахунок','After moving it to the reserve account',17000,g('stsCurrent')),('Усі гроші','Total cash',20000,g('stsA'))])
def scenarios2():
    d=b0(); d['Res']=[dict(date=D(2026,3,1),name='R',type='$rsProt',amount=9000)]; d['Obl']=[dict(name='Loan',cat=CAT['Loans'],amount=15000,due=D(2026,4,10),freq='$frOnce')]; g,b,wb=run(d); s,r,c=b.pos['stsCurrent']; msg=wb[s].cell(r+2,c+1).value
    T(6,'Відʼємний SAFE-TO-SPEND','Negative SAFE-TO-SPEND',[('Поточний показник','Current figure',-4000,g('stsCurrent')),('Попередження','Warning','ДЕФІЦИТ',msg.split(':')[0]),('Дата дефіциту','Shortfall date','2026-04-10',str(g('dShort'))[:10]),('Гроші не закінчуються','Cash does not run out','Не очікується',g('dGap'))])
    d=b0(Horizon=30); o=dict(name='Rent',cat=CAT['Rent'],amount=8000,due=D(2026,4,5),freq='$frOnce'); d['Obl']=[o]; g1,_,_=run(d); d['Bud']=[dict(cat=CAT['Rent'],amount=8000,**{'from':D(2026,1,1)})]; g,_,_=run(d); d['Obl']=[]; g2,_,_=run(d)
    T(7,'Дубль OBLIGATIONS і PLAN','Duplicate in OBLIGATIONS and PLAN',[('Лише OBLIGATIONS','OBLIGATIONS only',12000,g1('stsCurrent')),('OBLIGATIONS і PLAN','OBLIGATIONS and PLAN',12000,g('stsCurrent')),('Лише PLAN','PLAN only',12000,g2('stsCurrent'))])
    d=demo(); g1,_,w1=run(d); d['params']['ManualDate']=D(2026,4,20); d['Inc'].append(dict(date=D(2026,4,15),pdate=D(2026,4,15),client=d['Cli'][0]['name'],srv=d['Srv'][0]['name'],qty=2,price=700,now=1400,acc=CARD)); g,_,wb=run(d)
    T(8,'Новий місяць','New month',[('Виручка квітня в ANALYTICS (1 400 + запис 900)','April revenue in ANALYTICS (1,400 + booking 900)',2300,wb['ANALYTICS'].cell(11,2).value),('Було до додавання','Before adding',0,w1['ANALYTICS'].cell(11,2).value),('Виручка на DASHBOARD','Revenue on DASHBOARD',2300,g('kRev')),('Приріст грошей','Cash increase',1400,g('stsA')-g1('stsA'))])
    d=b0(); d['Inc']=[sale(D(2026,3,2),10,1000,10000)]; g1,_,_=run(d); d['params'].update(TaxRate=.05,ResPct=.1); g,_,_=run(d); d['params']['TaxRate']=.1; g2,_,_=run(d)
    T(9,'Зміна налаштувань','Changing settings',[('0% і 0%','0% and 0%',30000,g1('stsCurrent')),('Податок 5%, резерв 10%','Tax 5%, reserve 10%',28500,g('stsCurrent')),('Податковий резерв при 5%','Tax reserve at 5%',500,g('stsE')),('Податок 10%, резерв 10%','Tax 10%, reserve 10%',28000,g2('stsCurrent')),('Прибуток при 10%','Profit at 10%',9000,g2('kProfit'))])
    d=b0(); d['Inc']=[sale(D(2026,3,2),1,1000,400),sale(D(2026,3,3),1,700,700)]; d['Pay']=[dict(date=D(2026,3,9),doc='S-0001',amount=100,acc=CARD)]; g1,_,_=run(d); d['Inc'][0]['state']='$stCancel'; g,_,_=run(d); d['Inc'][0]['state']='$stRefund'; g2,_,_=run(d); d['Pay'].append(dict(date=D(2026,3,12),doc='S-0001',amount=-500,acc=CARD)); g3,_,_=run(d)
    T(10,'Скасування та повернення','Cancelling and refunding',[('Виручка до','Revenue before',1700,g1('kRev')),('Виручка після скасування','Revenue after cancelling',700,g('kRev')),('Гроші після скасування','Cash after cancelling',20700,g('stsA')),('Борг','Debt',0,g('kDebt')),('Замовлень у клієнта','Client orders',1,cell(g,'Cli','cnt',0)),('Повернення: резерв до виплати','Refund: held until paid back',500,g2('stsG')),('SAFE-TO-SPEND після повернення','SAFE-TO-SPEND after refund',20700,g3('stsCurrent'))])
def fuzz(seed):
    r=random.Random(seed); start=D(2026,1,1); R=start+dt.timedelta(r.randint(20,330)); d=base(start,R); p=d['params']
    p.update(TaxRate=r.choice([0,.05,.1]),TaxBase=r.choice(['$tbRec','$tbRev']),ResPct=r.choice([0,.1]),ResCap=r.choice([0,3000]),Horizon=r.choice([1,7,14,30,60,90]),UseBudget=r.choice(['$stYes','$stNo']),UseAdv=r.choice(['$stYes','$stNo']),TaxOpen=r.choice([0,700]))
    for a in d['Acc']: a['open']=r.randint(0,30000)
    day=lambda a=-20,b=None:start+dt.timedelta(r.randint(a,(R-start).days+(60 if b is None else b)))
    past=lambda:start+dt.timedelta(r.randint(-10,(R-start).days+5)); acc=lambda:r.choice(ACC); stt=lambda l:r.choice([None]*8+l)
    d['Srv']=[dict(name='X',price=1000,active='$stYes')]; d['Cli']=[dict(name='A'),dict(name='B')]; cats=[c['name'] for c in d['ExpCat']]
    d['Inc']=[dict(date=day(b=20),client=r.choice('AB'),srv='X',qty=r.randint(1,3),price=r.randint(200,3000),disc=r.choice([None,100]),now=r.choice([None,200,1000]),pdate=past(),acc=acc(),exp=r.choice([None,day()]),state=stt(['$stCancel','$stRefund'])) for _ in range(40)]
    d['Exp']=[dict(date=day(),cat=r.choice(cats),amount=r.randint(100,4000),now=r.choice([None,100]),pdate=past(),acc=acc(),type='$exVar',due=r.choice([None,day()]),state=stt(['$stCancel'])) for _ in range(30)]
    d['Obl']=[dict(name=f'n{r.randint(1,9)}',cat=r.choice(cats),amount=r.randint(300,6000),princ=r.choice([None,200]),due=start+dt.timedelta(30*i//2+r.randint(0,14)),freq=r.choice(['$frOnce','$frWeek','$frMonth','$frMonth','$frQuart','$frYear']),pdate=r.choice([None,past()]),acc=acc(),tax=r.choice([None,None,'$stYes']),state=stt(['$stCancel'])) for i in range(20)]
    d['Obl'].append(dict(name='eom',cat=cats[0],amount=777,due=D(2026,1,31),freq='$frMonth'))
    ids=[f'S-{i:04d}' for i in range(1,41)]+[f'E-{i:04d}' for i in range(1,31)]+[f'O-{i:04d}' for i in range(1,21)]
    d['Pay']=[dict(date=past(),doc=r.choice(ids),amount=r.choice([-100,150,400]),acc=acc(),state=stt(['$stCancel'])) for _ in range(30)]
    d['Tr']=[]
    for _ in range(10):
        a,b=r.sample(ACC,2); t=r.choice(['$trMove','$trOwnIn','$trOwnOut','$trLoan']); d['Tr'].append(dict(date=past(),type=t,**{'from':a if t in('$trMove','$trOwnOut') else None},to=b if t!='$trOwnOut' else None,amount=r.randint(100,5000),state=stt(['$stCancel'])))
    d['Res']=[dict(date=past(),name='q',type=r.choice(['$rsProt','$rsGoal']),amount=r.choice([-500,1000,2000]),state=stt(['$stCancel'])) for _ in range(5)]
    d['Bud']=[dict(cat=r.choice(cats),amount=r.randint(500,5000),**{'from':D(2026,r.randint(1,9),1)},to=r.choice([None,D(2026,10,31)])) for _ in range(8)]
    d['Plan']={(2026,m):(20000,r.randint(5000,60000),0) for m in range(1,13)}
    d['period']=dict(mode=r.choice(['$pfCur','$pfPrev','$pfQuart','$pfYear','$pfCust']),**{'from':D(2026,2,10)},to=D(2026,7,3))
    return d
def one(i):
    if i<0: bad,g=compare(demo(),-1-i)
    else: bad,g=compare(fuzz(i),i%2)
    return i,bad,g('stsForecast')>=g('stsCurrent')-.01
if __name__=='__main__':
    # test.py sc1 | test.py sc2 | test.py fuzz FROM TO | test.py merge   (parts are independent, run them in parallel)
    m=sys.argv[1]; dump=lambda n,o:json.dump(o,open(f'{W}/part_{n}.json','w'),ensure_ascii=False)
    if m in('sc1','sc2'): globals()['scenarios'+m[-1]](); dump(m,rep)
    elif m=='fuzz':
        a,z=int(sys.argv[2]),int(sys.argv[3])
        for i in range(a,z):
            i,bad,inv=one(i); dump(f'fz{i}',not bad and inv); print('case',i,'ok' if not bad and inv else ('FAIL',inv,bad),flush=True)
    elif m=='merge':
        import glob
        f=[json.load(open(x)) for x in glob.glob(W+'/part_fz*.json')]
        json.dump(dict(sc=json.load(open(W+'/part_sc1.json'))+json.load(open(W+'/part_sc2.json')),ok=sum(f),n=len(f)),open('test_results.json','w'),ensure_ascii=False,indent=1); print(sum(f),'/',len(f))
