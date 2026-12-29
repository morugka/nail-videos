"""Independent reference model: plain Python, day by day, no shared formulas."""
import datetime as dt, calendar
D=dt.date; DAY=dt.timedelta(1)
def eom(d): return D(d.year,d.month,calendar.monthrange(d.year,d.month)[1])
def addm(d,n):
    y,m=divmod(d.year*12+d.month-1+n,12); m+=1; return D(y,m,min(d.day,calendar.monthrange(y,m)[1]))
def model(d,pfrom,pto):
    p=d['params']; R=p['ManualDate']; S0=p['StartDate']; H=p['Horizon']; n=lambda x:x or 0
    for t,pre in (('Inc','S'),('Exp','E'),('Obl','O')):
        for i,x in enumerate(d.get(t,[])): x['_id']=x.get('id') or f'{pre}-{i+1:04d}'
    docs={x['_id']:(k,x) for t,k in (('Inc','S'),('Exp','E'),('Obl','O')) for x in d.get(t,[])}
    cash=[]  # (date, account, amount, kind)
    paid={k:0 for k in docs}; hist=[]
    for x in d.get('Pay',[]):
        if x.get('state') or x['date']>R or x['doc'] not in docs: continue
        k,o=docs[x['doc']]
        if o.get('state')=='$stCancel': continue
        paid[x['doc']]+=x['amount']; hist.append((x['doc'],x['date'],x['amount'])); cash.append((x['date'],x['acc'],x['amount'] if k=='S' else -x['amount'],k,o))
    for i,(k,o) in docs.items():
        if o.get('state')=='$stCancel' or not o.get('pdate') or o['pdate']>R: continue
        a=max(0,o['amount']-paid[i]) if k=='O' else n(o.get('now'))
        if k=='O' and o.get('state'): continue
        paid[i]+=a; hist.append((i,o['pdate'],a)); cash.append((o['pdate'],o['acc'],a if k=='S' else -a,k,o))
    for x in d.get('Tr',[]):
        if x.get('state') or x['date']>R: continue
        if x.get('from'): cash.append((x['date'],x['from'],-x['amount'],x['type'],x))
        if x.get('to'): cash.append((x['date'],x['to'],x['amount'],x['type'],x))
    cash=[c for c in cash if c[0]>=S0]
    bal={a['name']:a['open'] for a in d['Acc']}
    for _,a,v,_,_ in cash: bal[a]+=v
    typ=lambda t:sum(bal[a['name']] for a in d['Acc'] if a['type']==t)
    A=sum(bal.values())
    inc=[x for x in d.get('Inc',[]) if not x.get('state') and x['date']<=R]
    tot=lambda x:x['qty']*x['price']-n(x.get('disc'))
    rev=lambda a,b:sum(tot(x) for x in inc if a<=x['date']<=b)
    rec=lambda a,b:sum(v for t,_,v,k,_ in cash if k=='S' and a<=t<=b)
    tax=lambda a,b:p['TaxRate']*(rev(max(a,S0),b) if p['TaxBase']=='$tbRev' else rec(a,b))
    exp=lambda a,b:sum(x['amount'] for x in d.get('Exp',[]) if not x.get('state') and x['date']<=R and a<=x['date']<=b)+sum(x['amount']-n(x.get('princ')) for x in d.get('Obl',[]) if not x.get('state') and x.get('tax')!='$stYes' and x['due']<=R and a<=x['due']<=b)
    debt=sum(max(0,tot(x)-paid[x['_id']]) for x in inc)
    liab=0
    for x in d.get('Inc',[]):
        if x.get('state')=='$stCancel': continue
        liab+=max(0,paid[x['_id']]-(tot(x) if x in inc else 0))
    # future payments: explicit rows and generated repeats
    end=R+90*DAY; O=[]; T=[]; E=[]; rec_occ=[]
    act=[x for x in d.get('Obl',[]) if not x.get('state')]
    for x in act:
        left=max(0,x['amount']-paid[x['_id']]); (T if x.get('tax')=='$stYes' else O).append((x['due'],left))
        rec_occ.append((x['due'],x))
        f=x.get('freq')
        if f in (None,'$frOnce') or any(y['name']==x['name'] and y['due']>x['due'] for y in act): continue
        k=1
        while True:
            nx=x['due']+7*k*DAY if f=='$frWeek' else addm(x['due'],k*{'$frMonth':1,'$frQuart':3,'$frYear':12}[f]); k+=1
            if nx>end+200*DAY: break
            (T if x.get('tax')=='$stYes' else O).append((nx,x['amount'])); rec_occ.append((nx,x))
    for x in d.get('Exp',[]):
        if not x.get('state'): E.append((x.get('due') or x['date'],max(0,x['amount']-paid[x['_id']])))
    # budget and planned receipts per day
    bd={}; pr={}
    for i in range(5):
        a=addm(D(R.year,R.month,1),i); b=eom(a); days=(b-max(R,a-DAY)).days
        r=0
        for c in d['ExpCat']:
            c=c['name']; plan=sum(x['amount'] for x in d.get('Bud',[]) if x['cat']==c and x['from']<=b and (not x.get('to') or x['to']>=a))
            com=sum(x['amount'] for x in d.get('Exp',[]) if not x.get('state') and x['cat']==c and a<=x['date']<=b)+sum(x['amount'] for t,x in rec_occ if x['cat']==c and x.get('tax')!='$stYes' and a<=t<=b)
            r+=max(0,plan-com)
        er=sum(max(0,tot(x)-paid[x['_id']]) for x in inc if x.get('exp') and x['exp']>R and a<=x['exp']<=b)
        pl=d.get('Plan',{}).get((a.year,a.month),(0,0,0))[1]
        bd[a]=r/days if days and p['UseBudget']=='$stYes' else 0
        pr[a]=p['ConfPlan']*max(0,pl-rec(a,b)-er)/days if days else 0
    Rsv=max(0,min(sum(x['amount'] for x in d.get('Res',[]) if not x.get('state') and x['type']=='$rsProt' and x['date']<=R)+p['ResPct']*rec(S0,R),p['ResCap'] or 1e15),typ('$atRes'))
    taxpaid=-sum(v for _,_,v,k,o in cash if k=='O' and o.get('tax')=='$stYes')
    Et=max(0,p['TaxOpen']+tax(S0,R)-taxpaid,sum(v for t,v in T if t<=R+H*DAY and any(x['due']==t and x.get('tax')=='$stYes' for x in act)),typ('$atTax'))
    G=(liab if p['UseAdv']=='$stYes' else 0)+max(0,sum(x['amount'] for x in d.get('Res',[]) if not x.get('state') and x['type']=='$rsGoal' and x['date']<=R))
    s=lambda L,t:sum(v for q,v in L if q<=t); hz=R+H*DAY
    free=[A-Et-Rsv-G-s(O,R)-s(E,R)]; cb=[A-s(O,R)-s(E,R)-s(T,R)]; BU=0
    for k in range(1,91):
        t=R+k*DAY; m=D(t.year,t.month,1); on=lambda L:sum(v for q,v in L if q==t)
        i1=p['ConfRec']*sum(max(0,tot(x)-paid[x['_id']]) for x in inc if x.get('exp')==t); i2=pr[m]
        if k<=H: BU+=bd[m]
        free.append(free[-1]+i1*(1-p['ResPct']-(p['TaxRate'] if p['TaxBase']=='$tbRec' else 0))+i2*(1-p['ResPct']-p['TaxRate'])-on(O)-on(E)-bd[m])
        cb.append(cb[-1]+i1+i2-on(O)-on(E)-on(T)-bd[m])
    f=[i for i,v in enumerate(free) if round(v,2)<0]
    return dict(stsA=A,stsB=s(O,hz),stsC=s(E,hz),stsD=BU,stsE=Et,stsF=Rsv,stsG=G,stsCurrent=A-s(O,hz)-s(E,hz)-BU-Et-Rsv-G,stsForecast=min(free[:H+1]),
      kRev=rev(pfrom,pto),kRec=rec(pfrom,pto),kExp=exp(pfrom,pto),kProfit=rev(pfrom,pto)-exp(pfrom,pto)-tax(pfrom,pto),kDebt=debt,
      kOut=-sum(v for t,_,v,k,_ in cash if k in('E','O') and pfrom<=t<=pto),kFc=cb[H],dShort=(R+f[0]*DAY) if f else None)
