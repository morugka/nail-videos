"""Clean template data, demo data. '$x' = system value, tuples = (uk, en)."""
import datetime as dt, random, copy
D=dt.date
ACC=[('Готівка','Cash'),('Картка','Card'),('Резервний рахунок','Reserve account'),('Податковий рахунок','Tax account')]
CATS=[('Матеріали','Materials'),('Реклама','Advertising'),('Навчання','Training'),('Обладнання','Equipment'),('Транспорт','Transport'),('Банківські комісії','Bank fees'),
 ('Кредити','Loans'),('Розстрочки','Instalments'),('Податки','Taxes'),('Оренда','Rent'),('Комунальні послуги','Utilities'),('Підписки','Subscriptions'),('Постійні бізнес-витрати','Fixed business costs'),('Інші витрати','Other costs')]
CAT={e:(u,e) for u,e in CATS}
def base(start,rep=None,plan=None):
    return {'params':dict(Currency='UAH',StartDate=start,DateMode='$dmMan' if rep else '$dmAuto',ManualDate=rep,YearSel=None,PlanStart=plan or start,TaxRate=0,TaxBase='$tbRec',TaxOpen=0,ResPct=0,ResCap=0,Horizon=30,UseBudget='$stYes',UseAdv='$stYes',ConfRec=.9,ConfPlan=.5,WarnLevel=0),
     'Acc':[dict(name=ACC[0],type='$atOp',open=0),dict(name=ACC[1],type='$atOp',open=0),dict(name=ACC[2],type='$atRes',open=0),dict(name=ACC[3],type='$atTax',open=0)],
     'IncCat':[dict(name=x) for x in (('Основні послуги','Core services'),('Додаткові послуги','Extra services'),('Товари','Products'),('Навчання','Training'))],
     'SrvType':[dict(name=x) for x in (('Послуга','Service'),('Товар','Product'),('Пакет','Package'))],
     'ExpCat':[dict(name=x) for x in CATS],
     'Meth':[dict(name=x) for x in (('Готівка','Cash'),('Картка','Card'),('Переказ','Bank transfer'),('Онлайн-оплата','Online payment'))]}
def clean(): return base(D(2026,12,1))
def demo():
    d=base(D(2026,1,1),D(2026,3,31)); p=d['params']; p.update(TaxRate=.05,ResPct=.05,WarnLevel=5000)
    d['Acc'][0]['open']=4000; d['Acc'][1]['open']=18000; d['Acc'][2]['open']=2000
    S=[(('Манікюр із покриттям','Manicure with polish'),700,120,40),(('Нарощування нігтів','Nail extensions'),1300,260,70),(('Педикюр','Pedicure'),900,150,50),(('Корекція','Refill'),1000,190,50),(('Дизайн нігтів','Nail art'),250,20,10),(('Олія для кутикули','Cuticle oil'),220,110,5),(('Навчання: 1 день','Training: 1 day'),4500,600,200),(('Індивідуальна робота','Custom work'),500,60,20)]
    cat=[0,0,0,0,1,2,3,0]
    d['Srv']=[dict(name=n,cat=d['IncCat'][cat[i]]['name'],type=d['SrvType'][1 if i==5 else 0]['name'],price=a,cost=b,var=c,active='$stYes') for i,(n,a,b,c) in enumerate(S)]
    C=[(('Олена К.','Olena K.')),(('Марина С.','Maryna S.')),(('Ірина Б.','Iryna B.')),(('Юлія Т.','Yuliia T.')),(('Анна Д.','Anna D.')),(('Софія Л.','Sofiia L.')),(('Дарина В.','Daryna V.')),(('Наталія П.','Nataliia P.'))]
    d['Cli']=[dict(name=c,contact=f'demo-{i+1}') for i,c in enumerate(C)]; d['Cli'][0]['next']=D(2026,4,8); d['Cli'][3]['next']=D(2026,4,14)
    rnd=random.Random(7); inc=[]; pay=[]
    # receipts per month must be exactly 45 000 / 22 000 / 36 000
    for m,target,extra in ((1,45000,0),(2,22000,1500),(3,36000,600+800)):
        left=target-extra; day=2
        while left>0:
            i=rnd.choice([0,0,1,1,2,3,3,4,5]) if left<30000 or m!=1 else 1
            if m!=2 and left>12000 and day in(9,10,16,17): i=6
            pr=S[i][1]; dt_=D(2026,m,min(28,day)); day+=1 if m!=2 else 2; day= day if day<=28 else 3
            disc=0
            if left<pr or left-pr<220 and left!=pr:  # last sale of the month closes the target
                i=7; pr=left
            total=pr-disc
            inc.append(dict(date=dt_,pdate=dt_,client=C[rnd.randrange(8)],srv=S[i][0],qty=1,price=pr,disc=disc or None,now=total,acc=ACC[rnd.random()<.75],method=None)); left-=total
    for x in inc: x['method']=d['Meth'][0 if x['acc'] is ACC[0] else 1]['name']
    inc.sort(key=lambda x:x['date'])
    # partial payment: 1500 in Feb + 600 in Mar on a 2100 sale; unpaid 1500; prepaid booking 800
    inc.append(dict(date=D(2026,2,20),pdate=D(2026,2,20),client=C[1],srv=S[1][0],qty=2,price=1300,disc=500,now=1500,acc=ACC[1],method=d['Meth'][1]['name']))
    pay.append(dict(date=D(2026,3,5),doc=f'S-{len(inc):04d}',amount=600,acc=ACC[1],method=d['Meth'][2]['name'],note=('Доплата','Second payment')))
    inc.append(dict(date=D(2026,3,25),client=C[4],srv=S[0][0],qty=2,price=700,disc=None,exp=D(2026,4,10),note=('Оплатить у квітні','Will pay in April')))
    inc.append(dict(date=D(2026,4,9),pdate=D(2026,3,28),client=C[2],srv=S[2][0],qty=1,price=900,now=800,acc=ACC[1],method=d['Meth'][1]['name'],note=('Передоплата за запис','Prepaid booking')))
    d['Inc']=inc
    e=[]
    for m,a in ((1,5200),(2,3100),(3,4300)):
        e+= [dict(date=D(2026,m,6),cat=CAT['Materials'],desc=('Гель-лаки та база','Gel polish and base'),amount=a,now=a,pdate=D(2026,m,6),acc=ACC[1],type='$exVar'),
             dict(date=D(2026,m,12),cat=CAT['Advertising'],desc=('Реклама в соцмережах','Social media ads'),amount=1500,now=1500,pdate=D(2026,m,12),acc=ACC[1],type='$exVar'),
             dict(date=D(2026,m,27),cat=CAT['Bank fees'],desc=('Обслуговування рахунку','Account fee'),amount=180,now=180,pdate=D(2026,m,27),acc=ACC[1],type='$exFix')]
    e+=[dict(date=D(2026,3,18),cat=CAT['Equipment'],desc=('Лампа','Lamp'),amount=3200,now=1200,pdate=D(2026,3,18),acc=ACC[1],type='$exFix',due=D(2026,4,15),note=('Решта у квітні','Rest in April')),
        dict(date=D(2026,4,12),cat=CAT['Training'],desc=('Майстер-клас','Workshop'),amount=1800,type='$exVar')]
    d['Exp']=e
    o=[]
    for m in (1,2,3,4):
        pd=lambda x: D(2026,m,x) if m<4 else None
        o+=[dict(name=('Оренда кабінету','Studio rent'),cat=CAT['Rent'],amount=8000,due=D(2026,m,5),freq='$frMonth',pdate=pd(5),acc=ACC[1]),
            dict(name=('Кредит на обладнання','Equipment loan'),cat=CAT['Loans'],amount=2500,princ=2000,due=D(2026,m,15),freq='$frMonth',pdate=pd(15),acc=ACC[1]),
            dict(name=('Комунальні послуги','Utilities'),cat=CAT['Utilities'],amount=1100,due=D(2026,m,20),freq='$frMonth',pdate=pd(20) if m!=3 else None,acc=ACC[1])]
    o+=[dict(name=('Сервіс онлайн-запису','Booking app'),cat=CAT['Subscriptions'],amount=350,due=D(2026,3,10),freq='$frMonth',pdate=D(2026,3,10),acc=ACC[1]),
        dict(name=('Податок за 1 квартал','Tax for Q1'),cat=CAT['Taxes'],amount=5150,due=D(2026,4,20),freq='$frOnce',tax='$stYes')]
    d['Obl']=o; d['Pay']=pay
    d['Tr']=[dict(date=D(2026,1,31),type='$trMove',**{'from':ACC[1]},to=ACC[2],amount=2000),dict(date=D(2026,2,10),type='$trMove',**{'from':ACC[1]},to=ACC[3],amount=2250,note=('Відкладено на податок','Set aside for tax')),
      dict(date=D(2026,1,30),type='$trOwnOut',**{'from':ACC[1]},amount=12000),dict(date=D(2026,3,30),type='$trOwnOut',**{'from':ACC[1]},amount=9000)]
    d['Res']=[dict(date=D(2026,1,10),name=('Подушка безпеки','Safety cushion'),type='$rsProt',amount=3000),dict(date=D(2026,3,1),name=('На нове крісло','New chair'),type='$rsGoal',amount=1500)]
    d['Bud']=[dict(cat=CAT['Materials'],amount=4500,**{'from':D(2026,1,1)}),dict(cat=CAT['Advertising'],amount=1500,**{'from':D(2026,1,1)}),dict(cat=CAT['Rent'],amount=8000,**{'from':D(2026,1,1)}),dict(cat=CAT['Training'],amount=2000,**{'from':D(2026,3,1)},to=D(2026,6,30))]
    d['Plan']={(2026,m):(r,c,1500) for m,r,c in ((1,42000,42000),(2,30000,30000),(3,35000,35000),(4,38000,38000),(5,40000,40000),(6,40000,40000))}
    return d
