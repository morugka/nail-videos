"""Builds PROFIT CONTROL PRO workbook: build(lang, data, path)."""
import re, datetime as dt, xlsxwriter
from xlsxwriter.utility import xl_rowcol_to_cell as rc, xl_col_to_name as cn
from schema import *

NAVY,GRAPH,GREEN,RED,AMBER='#1F3A5F','#3C4650','#2E7D5B','#B3372F','#9A6B00'
INP,CALC,LINE,SOFT,MUTE='#EEF4FB','#F3F4F6','#D5DAE0','#F7F9FB','#6B7580'
SHEETS=['START','DASHBOARD','SETTINGS','SERVICES','INCOME','EXPENSES','PAYMENTS','TRANSFERS','CLIENTS','OBLIGATIONS','PLAN','CASHFLOW','ANALYTICS']
HR=6   # header row index (row 7) of every input table
TNAMES='|'.join(sorted(TABLES,key=len,reverse=True))
FMT={'m':'#,##0.00;[Red]-#,##0.00;0.00','n':'#,##0','q':'#,##0.##','p':'0.0%','d':'dd.mm.yyyy','t':'General','chk':'General'}

def fix(f):
    """Close the nested IFs: trailing brackets are balanced automatically."""
    body=f.rstrip(')'); depth=0; q=False
    for ch in body:
        if ch=='"': q=not q
        elif not q: depth+= (ch=='(')-(ch==')')
    return body+')'*depth

def tr(f,lang,tbl=None,balance=False):
    f=re.sub('«(.*?)\\|(.*?)»',lambda m:'"'+m.group(lang+1)+'"',f)
    if balance: f=fix(f)
    parts=f.split('"')
    for i in range(0,len(parts),2):
        p=re.sub(r'\b(%s)\.(\w+)'%TNAMES,lambda m:'tbl%s[%s]'%(m[1],head(m[1],m[2],lang)),parts[i])
        if tbl: p=re.sub(r'@(\w+)',lambda m:'tbl%s[@[%s]]'%(tbl,head(tbl,m[1],lang)),p)
        parts[i]=p
    return '='+'"'.join(parts)
def head(t,k,lang):
    for c in TABLES[t]['cols']:
        if c['key']==k: return c['h'][lang]
    raise KeyError((t,k))
def colno(t,k): return [c['key'] for c in TABLES[t]['cols']].index(k)

class Book:
    def __init__(s,lang,data,path):
        s.L=lang; s.D=data; s.wb=xlsxwriter.Workbook(path); s.fc={}; s.ws={}; s.pos={}
        s.wb.formats[0].set_font_name('Arial'); s.wb.formats[0].set_font_size(10)
        s.wb.set_calc_mode('auto')
        s.wb.set_properties({'title':'PROFIT CONTROL PRO','subject':s.T('Фінансова система для малого бізнесу','Financial system for small business')})
        tabs=[NAVY,GREEN,GRAPH,'#4A78B0','#4A78B0','#4A78B0','#4A78B0','#4A78B0','#4A78B0','#4A78B0','#4A78B0',GREEN,GREEN]
        for n,c in zip(SHEETS,tabs):
            w=s.ws[n]=s.wb.add_worksheet(n); w.hide_gridlines(2); w.set_tab_color(c)
            w.set_landscape(); w.set_paper(9); w.fit_to_pages(1,0); w.set_margins(.4,.4,.5,.5)
    def T(s,u,e): return (u,e)[s.L]
    def F(s,**k):
        key=tuple(sorted(k.items()))
        if key not in s.fc: s.fc[key]=s.wb.add_format({'font_name':'Arial','font_size':10,'valign':'vcenter',**k})
        return s.fc[key]
    def f(s,x,**k): return tr(x,s.L,**k)
    def name(s,n,sheet,r,c,r2=None,c2=None):
        ref=rc(r,c,1,1)+('' if r2 is None else ':'+rc(r2,c2,1,1))
        s.wb.define_name(n,f"={sheet}!{ref}"); s.pos[n]=(sheet,r,c)
    def val(s,v): return SYSVAL[v[1:]][s.L] if isinstance(v,str) and v.startswith('$') else (v[s.L] if isinstance(v,tuple) else v)
    def header(s,n,title,hint,width=12):
        w=s.ws[n]; w.set_row(0,30); w.set_row(1,20); w.set_row(2,18)
        for c in range(width): w.write_blank(0,c,None,s.F(bg_color=NAVY))
        w.write(0,0,title,s.F(bold=True,font_size=16,font_color='white',bg_color=NAVY))
        w.write(2,0,hint,s.F(font_color=MUTE,italic=True))
        i=SHEETS.index(n)
        links=['START','DASHBOARD','SETTINGS']+([SHEETS[i-1]] if i>3 and i-1>2 else [])+([SHEETS[i+1]] if i<len(SHEETS)-1 and i+1>2 else [])
        links=[x for x in dict.fromkeys(links) if x!=n]
        for c,l in enumerate(links):
            w.write_url(1,c,f"internal:'{l}'!A1",s.F(font_color=NAVY,underline=1,font_size=9),l,s.T('Перейти на аркуш ','Go to sheet ')+l)
    def section(s,n,r,c,text,span=1):
        for k in range(span): s.ws[n].write_blank(r,c+k,None,s.F(bottom=2,bottom_color=NAVY))
        s.ws[n].write(r,c,text,s.F(bold=True,font_size=12,font_color=NAVY,bottom=2,bottom_color=NAVY))

    def dv(s,ws,r1,c1,r2,c2,d,ref=None):
        T=s.T
        err={'error_title':T('Перевірте значення','Check the value')}
        if d is None: return
        if d=='lock': o={'validate':'custom','value':'=FALSE','error_title':T('Комірка з формулою','Formula cell'),'error_message':T('Тут розрахунок. Змінюйте лише сині комірки.','This cell is calculated. Edit only the blue cells.')}
        elif d=='date': o={'validate':'date','criteria':'between','minimum':dt.date(2015,1,1),'maximum':dt.date(2099,12,31),**err,'error_message':T('Введіть дату у форматі ДД.ММ.РРРР.','Enter a valid date, for example 31.03.2026.')}
        elif d=='>=0': o={'validate':'decimal','criteria':'>=','value':0,**err,'error_message':T('Введіть число від 0.','Enter a number of 0 or more.')}
        elif d=='num': o={'validate':'decimal','criteria':'between','minimum':-1e12,'maximum':1e12,**err,'error_message':T('Введіть число.','Enter a number.')}
        elif d=='pct': o={'validate':'decimal','criteria':'between','minimum':0,'maximum':1,**err,'error_message':T('Введіть відсоток від 0% до 100%.','Enter a percentage from 0% to 100%.')}
        elif d=='hor': o={'validate':'integer','criteria':'between','minimum':1,'maximum':90,**err,'error_message':T('Введіть ціле число від 1 до 90.','Enter a whole number from 1 to 90.')}
        elif d=='ref': o={'validate':'list','source':'='+ref,'show_error':False}
        elif d.startswith('~'): o={'validate':'list','source':'='+d[1:],'error_type':'warning','error_title':T('Немає в довіднику','Value is not in the list'),'error_message':T('Додайте його також у CLIENTS. Залишити введене значення?','Also add it to CLIENTS. Keep this value?')}
        else: o={'validate':'list','source':'='+d,**err,'error_message':T('Виберіть значення зі списку. Списки редагуються в SETTINGS.','Choose a value from the list. Lists are edited in SETTINGS.')}
        ws.data_validation(r1,c1,r2,c2,o)

    def table(s,t,r0,c0,rows=None,subtotals=False,widths=True):
        d=TABLES[t]; n=d['sheet']; w=s.ws[n]; data=s.D.get(t,[]); rows=max(rows or d['rows'],len(data)); L=s.L
        cols=[]; b=dict(border=1,border_color=LINE)
        for i,c in enumerate(d['cols']):
            c0i=c0+i; base=dict(b,num_format='dd.mm.yyyy;;' if c['key']=='hTo' else FMT[c['fmt']],**({'align':'center'} if c['fmt']=='d' or c['key']=='id' else {}))
            if c['kind']=='i': fm=s.F(font_color='#0000FF',bg_color=INP,**base)
            elif c['kind']=='c': fm=s.F(font_color=RED if c['fmt']=='chk' else 'black',bg_color=CALC,**base)
            else: fm=s.F(font_color='#7A828A',**base)
            hf=s.F(bold=True,font_color='white',text_wrap=True,align='center',bg_color={'i':NAVY,'c':GRAPH,'h':'#8A939C'}[c['kind']],border=1,border_color='white')
            o={'header':c['h'][L],'format':fm,'header_format':hf}
            if c['f']: o['formula']=tr(c['f'],L,t,True)
            cols.append(o)
            if widths: w.set_column(c0i,c0i,c['w'],None,{'level':1,'hidden':True} if c['kind']=='h' else {})
            r1,r2=r0+1,r0+rows
            if c['kind']=='i':
                for k in range(rows):
                    v=data[k].get(c['key']) if k<len(data) else None
                    if c['key']=='id' and d['prefix']: v=v or f"{d['prefix']}-{k+1:04d}"
                    v=s.val(v)
                    if v is None: w.write_blank(r1+k,c0i,None,fm)
                    elif isinstance(v,(dt.date,dt.datetime)): w.write_datetime(r1+k,c0i,v,fm)
                    else: w.write(r1+k,c0i,v,fm)
                ref=rc(r1,c0+colno(t,'ref'),0,1) if c['dv']=='ref' else None
                s.dv(w,r1,c0i,r2,c0i,c['dv'],ref)
            else: s.dv(w,r1,c0i,r2,c0i,'lock')
            if subtotals and c['sub']:
                w.write_formula(r0-1,c0i,tr(f'SUBTOTAL(109,{t}.{c["key"]})',L),s.F(bold=True,num_format=FMT[c['fmt']],font_color=NAVY))
            s.pos[(t,c['key'])]=(n,r1,c0i)
        if subtotals: w.write(r0-1,c0,s.T('Разом','Total'),s.F(bold=True,font_color=NAVY))
        w.set_row(r0,34)
        w.add_table(r0,c0,r0+rows,c0+len(cols)-1,{'name':'tbl'+t,'style':None,'columns':cols})
        # conditional formats
        for i,c in enumerate(d['cols']):
            if c['key']=='status':
                cell=rc(r0+1,c0+i,0,1); rg=(r0+1,c0+i,r0+rows,c0+i)
                for names,fcol,bg in ((('psPaid',),GREEN,'#E3F2EA'),(('psLate','psNone'),RED,'#FBE6E4'),(('psPart','psOver','psAdv','stRefund'),AMBER,'#FFF4D6'),(('psPlan','stCancel'),MUTE,'#ECEEF1')):
                    if t=='Exp' and 'psNone' in names: names=('psLate','psNone')
                    w.conditional_format(*rg,{'type':'formula','criteria':'=OR('+','.join(f'{cell}={x}' for x in names)+')','format':s.wb.add_format({'font_color':fcol,'bg_color':bg})})
            if c['key']=='chk':
                w.conditional_format(r0+1,c0+i,r0+rows,c0+i,{'type':'text','criteria':'containing','value':' ','format':s.wb.add_format({'bg_color':'#FBE6E4','font_color':RED})})
        # broken formula counter
        fcols=[c['key'] for c in d['cols'] if c['f']]
        if fcols: s.broken.append('+'.join(f'ROWS({t}.{k})-SUMPRODUCT(1*_xlfn.ISFORMULA({t}.{k}))' for k in fcols))

    def cards(s,n,items,c0=1):
        w=s.ws[n]; w.set_row(3,28); w.set_row(4,20)
        for i,(lab,f,fm) in enumerate(items):
            w.write(3,c0+i,lab,s.F(font_size=9,font_color=MUTE,text_wrap=True,bg_color=SOFT,top=2,top_color=NAVY))
            w.write_formula(4,c0+i,s.f(f),s.F(bold=True,num_format=FMT[fm],bg_color=SOFT))
    # ---------------------------------------------------------------- sheets
    def settings(s):
        T=s.T; n='SETTINGS'; w=s.ws[n]; P=s.D['params']
        s.header(n,T('Налаштування','Settings'),T('Почніть звідси. Сині комірки редагуються, сірі розраховуються.','Start here. Blue cells are editable, grey cells are calculated.'),20)
        w.set_column(0,0,40); w.set_column(1,1,17); w.set_column(2,2,62); w.set_column(3,3,3)
        rows=[('#',T('Загальні','General')),
         ('Currency','Валюта','Currency','t',None,'Код валюти для підписів, наприклад UAH, EUR, USD. Суми не конвертуються.','Currency code shown in labels, e.g. UAH, EUR, USD. Amounts are not converted.'),
         ('StartDate','Початкова дата обліку','Accounting start date','d','date','Оплати до цієї дати вже враховано в початкових залишках рахунків.','Payments before this date are already included in opening balances.'),
         ('DateMode','Режим дати звіту','Report date mode','t','lstDateMode','Автоматично: сьогодні. Вручну: дата з наступного рядка.','Automatic: today. Manual: the date in the next row.'),
         ('ManualDate','Дата звіту вручну','Manual report date','d','date','Діє лише в режимі «Вручну».','Used only in Manual mode.'),
         ('=RepDate','Чинна дата звіту','Effective report date','d','IF(DateMode=dmMan,ManualDate,TODAY())','Операції з пізнішою датою не вважаються фактом.','Records dated later are not treated as actual.'),
         ('YearSel','Рік аналітики','Analytics year','y','num','Порожньо: рік дати звіту. Інакше введіть рік, наприклад 2026.','Blank: the year of the report date. Otherwise enter a year, e.g. 2026.'),
         ('PlanStart','Перший місяць плану','First plan month','d','date','Аркуш PLAN охоплює 24 місяці від цієї дати.','The PLAN sheet covers 24 months from this date.'),
         ('#',T('Податковий резерв','Tax reserve')),
         ('TaxRate','Податкова ставка','Tax rate','p','pct','Ставка вашої системи оподаткування. Фіксовані податки вносьте в OBLIGATIONS.','The rate of your tax regime. Enter fixed-amount taxes in OBLIGATIONS.'),
         ('TaxBase','База податку','Tax base','t','lstTaxBase','З чого рахувати відсоток: фактичні надходження чи виручка.','What the percentage applies to: actual receipts or revenue.'),
         ('TaxOpen','Податковий борг на початок','Opening tax debt','m','>=0','Нарахований, але не сплачений до початкової дати податок.','Tax accrued but not yet paid at the start date.'),
         ('#',T('Захищений резерв','Protected reserve')),
         ('ResPct','Відсоток резерву від надходжень','Reserve, % of receipts','p','pct','0%, якщо резерв задаєте лише сумами на аркуші TRANSFERS.','0% if you set the reserve only as amounts on the TRANSFERS sheet.'),
         ('ResCap','Ліміт захищеного резерву','Protected reserve cap','m','>=0','0: без ліміту. Після досягнення ліміту резерв не росте.','0: no cap. Once the cap is reached the reserve stops growing.'),
         ('#',T('Розрахунок SAFE-TO-SPEND','SAFE-TO-SPEND calculation')),
         ('Horizon','Горизонт, днів','Horizon, days','n','hor','Платежі за скільки днів наперед захищати. Від 1 до 90.','How many days of upcoming payments to protect. 1 to 90.'),
         ('UseBudget','Враховувати залишок бюджету','Include remaining budget','t','lstYesno','Так: ще не витрачений бюджет із PLAN зменшує безпечну суму.','Yes: unspent budget from PLAN reduces the safe amount.'),
         ('UseAdv','Резервувати аванси клієнтів','Reserve client advances','t','lstYesno','Так: гроші за ще не надані послуги не вважаються вільними.','Yes: money for services not yet delivered is not treated as free.'),
         ('ConfRec','Надійність оплати боргів','Debt collection confidence','p','pct','Яку частку очікуваних оплат враховувати у FORECAST.','Share of expected debt payments counted in FORECAST.'),
         ('ConfPlan','Надійність планових надходжень','Planned receipts confidence','p','pct','Яку частку планових надходжень враховувати у FORECAST.','Share of planned receipts counted in FORECAST.'),
         ('WarnLevel','Поріг попередження','Warning threshold','m','>=0','Якщо безпечна сума нижча, показник стає жовтим.','If the safe amount is lower, the indicator turns yellow.'),
         ('#',T('Службові дати','Service dates')),
         ('=HorDate','Кінець горизонту','Horizon end','d','RepDate+Horizon','',''),
         ('=YearFrom','Початок року аналітики','Analytics year start','d','DATE(IF(N(YearSel)>0,YearSel,YEAR(RepDate)),1,1)','',''),
         ('=YearTo','Кінець року аналітики','Analytics year end','d','DATE(YEAR(YearFrom),12,31)','','')]
        r=3
        for x in rows:
            if x[0]=='#': s.section(n,r,0,x[1],3); r+=1; continue
            key,u,e,fm,d,hu,he=x; nf='0' if fm=='y' else FMT[fm]
            w.write(r,0,T(u,e),s.F(bottom=1,bottom_color=LINE)); w.write(r,2,T(hu,he),s.F(font_color=MUTE,font_size=9,bottom=1,bottom_color=LINE,text_wrap=True))
            if key[0]=='=':
                w.write_formula(r,1,s.f(d),s.F(num_format=nf,bg_color=CALC,border=1,border_color=LINE,align='right')); s.dv(w,r,1,r,1,'lock'); key=key[1:]
            else:
                v=s.val(P[key]); fmx=s.F(num_format=nf,font_color='#0000FF',bg_color=INP,border=1,border_color=LINE,align='right')
                if v is None: w.write_blank(r,1,None,fmx)
                elif isinstance(v,dt.date): w.write_datetime(r,1,v,fmx)
                else: w.write(r,1,v,fmx)
                s.dv(w,r,1,r,1,d)
            s.name(key,n,r,1); r+=1
        c=4
        for t,lst in (('Acc','lstAccounts'),('IncCat','lstIncCat'),('SrvType','lstSrvType'),('ExpCat','lstExpCat'),('Meth','lstMethods')):
            s.table(t,HR,c); s.listname(lst,t); 
            c+=len(TABLES[t]['cols']); w.set_column(c,c,3); c+=1
        s.section(n,4,4,T('Рахунки та довідники (нові рядки додавайте одразу під таблицею)','Accounts and lists (add new rows right below a table)'),c-5)
        s.section(n,4,c,T('Системні значення (не змінювати)','System values (do not change)'),len(SYS))
        for key,(h,vals) in SYS.items():
            w.set_column(c,c,20); w.write(HR,c,h[s.L],s.F(bold=True,font_color='white',bg_color='#8A939C',align='center',text_wrap=True))
            for i,(nm,u,e) in enumerate(vals):
                w.write(HR+1+i,c,(u,e)[s.L],s.F(bg_color=CALC,font_color=MUTE,border=1,border_color=LINE)); s.name(nm,n,HR+1+i,c)
            s.dv(w,HR+1,c,HR+len(vals),c,'lock')
            s.name('lst'+key[0].upper()+key[1:],n,HR+1,c,HR+len(vals),c); c+=1
        w.freeze_panes(3,1)
    def listname(s,lst,t):
        n,r,c=s.pos[(t,'name')]
        col=tr(f'{t}.name',s.L)[1:]
        s.wb.define_name(lst,f"={n}!{rc(r,c,1,1)}:INDEX({col},MAX(1,COUNTA({col})))")

    def inputs(s):
        T=s.T
        defs=[('SERVICES','Srv',T('Послуги та товари','Services and products'),T('Собівартість показує маржу одиниці й не віднімається від прибутку вдруге. Якщо ціна змінилася, просто оновіть її: минулі продажі збережуть свою.','Direct cost shows the unit margin and is not deducted from profit again. When a price changes, just update it: past sales keep theirs.'),1),
         ('INCOME','Inc',T('Доходи та продажі','Income and sales'),T('Один рядок = один продаж. Доплати вносьте в PAYMENTS за ID операції, новий продаж не створюйте.','One row = one sale. Enter later payments in PAYMENTS using the record ID; do not create a new sale.'),2),
         ('EXPENSES','Exp',T('Витрати','Expenses'),T('Регулярні обовʼязкові платежі (оренда, кредити, податки) вносьте лише в OBLIGATIONS. Майбутня дата = запланована витрата.','Enter regular mandatory payments (rent, loans, taxes) only in OBLIGATIONS. A future date = planned expense.'),2),
         ('PAYMENTS','Pay',T('Доплати та часткові оплати','Later and partial payments'),T('Вкажіть ID продажу (S), витрати (E) або зобовʼязання (O). Повернення клієнту вносьте з мінусом.','Enter the ID of a sale (S), expense (E) or obligation (O). Enter client refunds with a minus sign.'),2),
         ('CLIENTS','Cli',T('Клієнти та заборгованість','Clients and debts'),T('Внесіть імʼя й контакт. Замовлення, суми й борги надходять з INCOME.','Enter the name and contact. Orders, amounts and debts come from INCOME.'),1),
         ('OBLIGATIONS','Obl',T('Обовʼязкові платежі','Obligations'),T('Один рядок = один платіж. Вкажіть дату фактичної оплати, коли платіж здійснено повністю. Часткові оплати вносьте в PAYMENTS.','One row = one payment. Fill in the actual payment date once it is paid in full. Enter partial payments in PAYMENTS.'),2)]
        for n,t,title,hint,fz in defs:
            s.header(n,title,hint,sum(c['kind']!='h' for c in TABLES[t]['cols'])); s.table(t,HR,0,subtotals=True); s.ws[n].freeze_panes(HR+1,fz); s.ws[n].repeat_rows(HR)
        s.listname('lstClients','Cli'); s.listname('lstServices','Srv')
        s.cards('INCOME',[(T('Визнана виручка','Recognised revenue'),'SUM(Inc.hRev)','m'),(T('Оплачено за продажами','Paid on sales'),'SUM(Inc.paid)','m'),(T('Борг клієнтів','Client debt'),'SUM(Inc.rest)','m'),(T('Аванси та повернення','Advances and refunds'),'SUM(Inc.hLiab)','m'),(T('Рядків із зауваженнями','Rows with issues'),'COUNTIF(Inc.chk,"?*")','n')])
        s.cards('EXPENSES',[(T('Фактично сплачено','Actually paid'),'SUM(Exp.paid)','m'),(T('Заплановані','Planned'),'SUMIFS(Exp.rest,Exp.date,">"&RepDate)','m'),(T('Неоплачені рахунки','Unpaid bills'),'SUMIFS(Exp.rest,Exp.date,"<="&RepDate)','m'),(T('Постійні','Fixed'),'SUMIFS(Exp.hExp,Exp.type,exFix)','m'),(T('Змінні','Variable'),'SUMIFS(Exp.hExp,Exp.type,exVar)','m'),(T('Рядків із зауваженнями','Rows with issues'),'COUNTIF(Exp.chk,"?*")','n')])
        s.cards('PAYMENTS',[(T('Від клієнтів','From clients'),'SUMIFS(Pay.eff,Pay.kind,"S")','m'),(T('За витрати','For expenses'),'SUMIFS(Pay.eff,Pay.kind,"E")','m'),(T('За зобовʼязання','For obligations'),'SUMIFS(Pay.eff,Pay.kind,"O")','m'),(T('Рядків із зауваженнями','Rows with issues'),'COUNTIF(Pay.chk,"?*")','n')])
        s.cards('CLIENTS',[(T('Клієнтів із боргом','Clients in debt'),'COUNTIF(Cli.rest,">0")','n'),(T('Борг клієнтів','Client debt'),'SUM(Cli.rest)','m'),(T('Борг без клієнта в довіднику','Debt with no listed client'),'ROUND(SUM(Inc.rest)-SUM(Cli.rest),2)','m')])
        s.cards('SERVICES',[(T('Активних послуг','Active services'),'COUNTIF(Srv.active,stYes)','n'),(T('Виручка за рік','Revenue this year'),'SUM(Srv.rev)','m')])
        def due(k): return f'SUMIFS(Obl.rest,Obl.due,">="&RepDate,Obl.due,"<="&RepDate+{k})+{VIRT(f"(RepDate+{k})")}-{VIRT("(RepDate-1)")}'
        s.cards('OBLIGATIONS',[(T('Усі зобовʼязання','All obligations'),'SUM(Obl.hAmt)','m'),(T('Оплачено','Paid'),'SUM(Obl.paid)','m'),(T('Не оплачено','Unpaid'),'SUM(Obl.rest)','m'),(T('Прострочено','Overdue'),f'SUMIFS(Obl.rest,Obl.due,"<"&RepDate)+{VIRT("(RepDate-1)")}','m'),
            (T('Наступні 7 днів','Next 7 days'),due(7),'m'),(T('Наступні 14 днів','Next 14 days'),due(14),'m'),(T('Наступні 30 днів','Next 30 days'),due(30),'m'),(T('Рядків із зауваженнями','Rows with issues'),'COUNTIF(Obl.chk,"?*")','n')])
        s.name('OblOverdue','OBLIGATIONS',4,4)
        # transfers
        n='TRANSFERS'; s.header(n,T('Перекази та резерви','Transfers and reserves'),T('Ці операції не є доходом чи витратою. Кошти на резервному чи податковому рахунку вже виключені з вільних.','These records are neither income nor expense. Money on reserve and tax accounts is already excluded from free funds.'),17)
        s.table('Tr',HR,0,subtotals=True); s.ws[n].set_column(10,10,3)
        s.table('Res',HR,11,subtotals=True); s.ws[n].freeze_panes(HR+1,0)
        s.section(n,3,0,T('Перекази, внески, виведення, кредити','Transfers, contributions, withdrawals, loans'),9); s.section(n,3,11,T('Резерви: зменшення або використання вносьте з мінусом','Reserves: enter a decrease or use with a minus sign'),7)
        # inactive service hint
        w=s.ws['INCOME']; r=HR+1; sv=rc(r,4,0,1)
        w.conditional_format(r,4,r+499,4,{'type':'formula','criteria':f'=AND({sv}<>"",COUNTIFS({s.rel("Srv","name")},{sv},{s.rel("Srv","active")},stNo)>0)','format':s.wb.add_format({'bg_color':'#FFF4D6'})})
    def rel(s,t,k):
        n,r,c=s.pos[(t,k)]; return f"{n}!{rc(r,c,1,1)}:{rc(r+TABLES[t]['rows']-1,c,1,1)}"

    def grid(s,n,r0,c0,heads,rowsf,nrows,fmts,total=None):
        """plain calculated grid; rowsf(i, r) -> list of formulas"""
        w=s.ws[n]; w.set_row(r0,34)
        for j,h in enumerate(heads): w.write(r0,c0+j,h,s.F(bold=True,font_color='white',bg_color=GRAPH,align='center',text_wrap=True,border=1,border_color='white'))
        for i in range(nrows):
            for j,x in enumerate(rowsf(i,r0+1+i)):
                fm=s.F(num_format='mm.yyyy' if fmts[j]=='mon' else FMT[fmts[j]],border=1,border_color=LINE,align='left' if fmts[j] in('mon','t') else 'right')
                w.write_formula(r0+1+i,c0+j,s.f(x),fm)
        if total:
            for j,x in enumerate(total):
                fm=s.F(num_format=FMT.get(fmts[j],'General'),bold=True,top=1,bg_color=SOFT)
                if x is None: w.write_blank(r0+1+nrows,c0+j,None,fm)
                elif x.startswith('='): w.write_formula(r0+1+nrows,c0+j,s.f(x[1:]),fm)
                else: w.write(r0+1+nrows,c0+j,x,fm)

    def plan(s):
        T=s.T; n='PLAN'; w=s.ws[n]
        s.header(n,T('План і факт','Plan vs actual'),T('План не змінює факт. Виручка, надходження і гроші ведуться окремо. Бюджет, уже охоплений витратами або зобовʼязаннями, вдруге не віднімається.','Plan never changes actuals. Revenue, receipts and cash stay separate. Budget already covered by expenses or obligations is not deducted twice.'),16)
        s.section(n,4,0,T('1. План по місяцях','1. Monthly plan'),16)
        heads=[T('Місяць','Month'),T('Планова виручка','Planned revenue'),T('Планові надходження','Planned receipts'),T('Плановий резерв','Planned reserve'),T('Факт виручки','Actual revenue'),T('Виконання виручки','Revenue vs plan'),T('Факт надходжень','Actual receipts'),T('Виконання надходжень','Receipts vs plan'),T('Бюджет витрат','Expense budget'),T('Факт витрат','Actual expenses'),T('Використання бюджету','Budget used'),T('Зобовʼязання місяця','Obligations of the month'),T('З них сплачено','Of which paid'),T('Факт резерву','Actual reserve')]
        pl=s.D.get('Plan',{})
        def rows(i,r):
            a=f'$A{r+1}'; b=f'EOMONTH($A{r+1},0)'
            return [f'EDATE(DATE(YEAR(PlanStart),MONTH(PlanStart),1),{i})','0','0','0',REV(a,b),f'IF(N(B{r+1})=0,"",E{r+1}/B{r+1})',RECEIPTS(a,b),f'IF(N(C{r+1})=0,"",G{r+1}/C{r+1})',
              f'SUMIFS(Bud.amount,Bud.from,"<="&{b},Bud.hTo,">="&{a})',EXPACC(a,b),f'IF(I{r+1}=0,"",J{r+1}/I{r+1})',
              f'SUMIFS(Obl.hAmt,Obl.due,">="&{a},Obl.due,"<="&{b})+{VIRT(b)}-{VIRT(f"({a}-1)")}',
              f'SUMIFS(Obl.paid,Obl.due,">="&{a},Obl.due,"<="&{b})',
              f'SUMIFS(Res.eff,Res.type,rsProt,Res.date,">="&{a},Res.date,"<="&{b})+ResPct*G{r+1}']
        N=24; r0=6; fm=['mon','m','m','m','m','p','m','p','m','m','p','m','m','m']
        s.grid(n,r0,0,heads,rows,N,fm); s.dv(w,r0+1,0,r0+N,0,'lock'); s.dv(w,r0+1,4,r0+N,13,'lock')
        P=s.D['params']['PlanStart']
        for i in range(N):
            y,m=divmod(P.year*12+P.month-1+i,12); v=pl.get((y,m+1),(None,)*3)
            for j in range(3):
                f=s.F(num_format=FMT['m'],font_color='#0000FF',bg_color=INP,border=1,border_color=LINE)
                w.write(r0+1+i,1+j,v[j],f) if v[j] is not None else w.write_blank(r0+1+i,1+j,None,f)
        s.dv(w,r0+1,1,r0+N,3,'>=0')
        s.name('plMonth',n,r0+1,0,r0+N,0); s.name('plRev',n,r0+1,1,r0+N,1); s.name('plRec',n,r0+1,2,r0+N,2)
        # budgets + remaining budget grid
        b0=r0+N+7   # header row
        s.section(n,b0-4,0,T('2. Бюджет витрат за категоріями','2. Expense budget by category'),4)
        w.write(b0-3,0,T('Сума діє щомісяця між вказаними датами. Порожня кінцева дата: безстроково.','The amount applies every month between the dates. Blank end date: open-ended.'),s.F(font_color=MUTE,italic=True))
        s.table('Bud',b0,0,widths=False)
        w.set_column(0,0,26); w.set_column(1,13,14); w.set_column(4,4,14); w.set_column(14,15,14)
        for j in (1,2,3): w.write(r0,j,heads[j],s.F(bold=True,font_color='white',bg_color=NAVY,align='center',text_wrap=True,border=1,border_color='white'))
        w.set_column(6,6,24)
        g=6
        s.section(n,b0-4,g,T('Залишок бюджету, що враховується в SAFE-TO-SPEND','Remaining budget used in SAFE-TO-SPEND'),9)
        lab=[T('Днів до кінця місяця','Days left in month'),T('Надходження на день','Receipts per day'),T('Бюджет на день','Budget per day')]
        for k,l in enumerate(lab): w.write(b0-3+k,g+3,l,s.F(font_color=MUTE,font_size=9,align='right'))
        hd=[T('Категорія','Category'),T('Бюджет поточного місяця','Current month budget'),T('Уже внесено','Already recorded'),T('Відхилення','Variance')]
        K=30
        for j,h in enumerate(hd): w.write(b0,g+j,h,s.F(bold=True,font_color='white',bg_color=GRAPH,align='center',text_wrap=True,border=1,border_color='white'))
        cat=lambda r:f'$G{r+1}'
        def com(r,a,b): return (f'(SUMIFS(Exp.hAmt,Exp.cat,{cat(r)},Exp.date,">="&{a},Exp.date,"<="&{b})+SUMIFS(Obl.hAmt,Obl.cat,{cat(r)},Obl.hNT,1,Obl.due,">="&{a},Obl.due,"<="&{b})'
              f'+{VIRT(b,f"*Obl.hNT*(Obl.cat={cat(r)})")}-{VIRT(f"({a}-1)",f"*Obl.hNT*(Obl.cat={cat(r)})")})')
        def bud(r,a,b): return f'SUMIFS(Bud.amount,Bud.cat,{cat(r)},Bud.from,"<="&{b},Bud.hTo,">="&{a})'
        cell=lambda **k: s.F(border=1,border_color=LINE,**k)
        for i in range(K):
            r=b0+1+i
            w.write_formula(r,g,s.f(f'IF({i+1}>ROWS(ExpCat.name),"",INDEX(ExpCat.name,{i+1})&"")'),cell())
            h=f'K${b0+1}'; a0=f'$K${b0+1}'; e0=f'EOMONTH({a0},0)'
            w.write_formula(r,g+1,s.f(f'IF({cat(r)}="",0,{bud(r,a0,e0)})'),cell(num_format=FMT['m']))
            w.write_formula(r,g+2,s.f(f'IF({cat(r)}="",0,{com(r,a0,e0)})'),cell(num_format=FMT['m']))
            w.write_formula(r,g+3,s.f(f'H{r+1}-I{r+1}'),cell(num_format=FMT['m']))
            for m in range(5):
                L=cn(g+4+m); a=f'{L}${b0+1}'; e=f'EOMONTH({a},0)'
                w.write_formula(r,g+4+m,s.f(f'IF({cat(r)}="",0,MAX(0,ROUND({bud(r,a,e)}-{com(r,a,e)},2)))'),cell(num_format=FMT['m']))
        for m in range(5):
            c=g+4+m; L=cn(c); a=f'{L}${b0+1}'; e=f'EOMONTH({a},0)'
            w.write_formula(b0,c,s.f(f'EDATE(DATE(YEAR(RepDate),MONTH(RepDate),1),{m})'),s.F(bold=True,font_color='white',bg_color=GRAPH,align='center',num_format='mm.yyyy',border=1,border_color='white'))
            w.write_formula(b0-3,c,s.f(f'{e}-MAX(RepDate,{a}-1)'),s.F(num_format='0',font_color=MUTE,font_size=9))
            w.write_formula(b0-2,c,s.f(f'IF({L}{b0-2}=0,0,ConfPlan*MAX(0,SUMIFS(plRec,plMonth,{a})-{RECEIPTS(a,e)}-SUMIFS(Inc.hExp,Inc.exp,">="&{a},Inc.exp,"<="&{e}))/{L}{b0-2})'),s.F(num_format=FMT['m'],font_color=MUTE,font_size=9))
            w.write_formula(b0-1,c,s.f(f'IF(OR({L}{b0-2}=0,UseBudget<>stYes),0,SUM({L}{b0+2}:{L}{b0+1+K})/{L}{b0-2})'),s.F(num_format=FMT['m'],font_color=MUTE,font_size=9))
        s.name('prPerDay',n,b0-2,g+4,b0-2,g+8); s.name('bdPerDay',n,b0-1,g+4,b0-1,g+8)
        s.dv(w,b0-3,g+4,b0-1,g+8,'lock'); s.dv(w,b0+1,g,b0+K,g+8,'lock')
        w.set_row(b0,34); w.freeze_panes(3,1)

    def cashflow(s):
        T=s.T; n='CASHFLOW'; w=s.ws[n]; w.set_column(0,0,13); w.set_column(1,11,15)
        s.header(n,T('Рух грошових коштів','Cash flow'),T('Верхня таблиця: лише факт. Нижня: лише прогноз. Вони ніколи не складаються.','Upper table: actuals only. Lower table: forecast only. They are never added together.'),11)
        s.section(n,4,0,T('1. Факт по місяцях року аналітики','1. Actuals by month of the analytics year'),10)
        heads=[T('Місяць','Month'),T('Початковий залишок','Opening balance'),T('Надходження від клієнтів','Client receipts'),T('Внески та кредити','Contributions and loans'),T('Оплата витрат','Expenses paid'),T('Оплата зобовʼязань','Obligations paid'),T('Виведення власнику','Owner withdrawals'),T('Чистий потік','Net flow'),T('Кінцевий залишок','Closing balance'),T('Перекази між рахунками (довідково)','Transfers between accounts (info)')]
        def rows(i,r):
            a=f'$A{r+1}'; b=f'EOMONTH($A{r+1},0)'; x=r+1
            flow=lambda p,q:f'{RECEIPTS(p,q)}+{TR(["trOwnIn","trLoan"],p,q)}-{EXPCASH(p,q)}-{OBLCASH(p,q)}-{TR(["trOwnOut"],p,q)}'
            op=f'IF({b}<StartDate,0,SUM(Acc.open)+{flow("StartDate",f"({a}-1)")})' if i==0 else f'IF({a}>RepDate,"",IF({b}<StartDate,0,IF(EOMONTH({a},-1)<StartDate,SUM(Acc.open),I{x-1})))'
            return [f'EDATE(YearFrom,{i})',op,RECEIPTS(a,b),TR(['trOwnIn','trLoan'],a,b),EXPCASH(a,b),OBLCASH(a,b),TR(['trOwnOut'],a,b),f'C{x}+D{x}-E{x}-F{x}-G{x}',f'IF({a}>RepDate,"",B{x}+H{x})',TR(['trMove'],a,b)]
        r0=6; s.grid(n,r0,0,heads,rows,12,['mon']+['m']*9,[T('Разом','Total'),None]+[f'=SUM({cn(c)}{r0+2}:{cn(c)}{r0+13})' for c in range(2,8)]+[None,f'=SUM(J{r0+2}:J{r0+13})'])
        # daily forecast
        q0=r0+18; s.fc0=q0; nd=91; x0=q0+2
        s.section(n,q0-2,0,T('2. Прогноз на 90 днів від дати звіту','2. 90-day forecast from the report date'),11)
        w.write(q0-1,0,T('Очікувані суми зменшено на коефіцієнти надійності. Вільні гроші враховують податок і резерв із майбутніх надходжень.','Expected amounts are reduced by the confidence rates. Free money accounts for tax and reserve on future receipts.'),s.F(font_color=MUTE,italic=True))
        heads=[T('День','Day'),T('Дата','Date'),T('Оплата боргів клієнтами','Client debt payments'),T('Планові надходження','Planned receipts'),T('Зобовʼязання','Obligations'),T('Податки з резерву','Taxes from reserve'),T('Витрати','Expenses'),T('Залишок бюджету','Remaining budget'),T('Прогноз залишку грошей','Forecast cash balance'),T('Вільні гроші','Free money'),T('Ознака дефіциту','Shortfall flag')]
        nt='*Obl.hNT'; tx='*(1-Obl.hNT)'
        def rows2(i,r):
            x=r+1; D=f'$B{x}'
            if i==0: return ['0','RepDate','0','0',f'SUMIFS(Obl.rest,Obl.hNT,1,Obl.due,"<="&{D})+{VIRT(D,nt)}',f'SUMIFS(Obl.rest,Obl.hNT,0,Obl.due,"<="&{D})+{VIRT(D,tx)}',f'SUMIFS(Exp.rest,Exp.hDue,"<="&{D})','0',
                f'stsA-E{x}-F{x}-G{x}-H{x}',f'stsA-stsE-stsF-stsG-E{x}-G{x}-H{x}',f'IF(J{x}<0,1,0)']
            p=f'({D}-1)'; ix=f'(YEAR({D})*12+MONTH({D})-YEAR(RepDate)*12-MONTH(RepDate)+1)'
            return [f'{i}',f'RepDate+A{x}',f'ConfRec*SUMIFS(Inc.hExp,Inc.exp,{D})',f'INDEX(prPerDay,1,{ix})',f'SUMIFS(Obl.rest,Obl.hNT,1,Obl.due,{D})+{VIRT(D,nt)}-{VIRT(p,nt)}',f'SUMIFS(Obl.rest,Obl.hNT,0,Obl.due,{D})+{VIRT(D,tx)}-{VIRT(p,tx)}',
                f'SUMIFS(Exp.rest,Exp.hDue,{D})',f'INDEX(bdPerDay,1,{ix})',f'I{x-1}+C{x}+D{x}-E{x}-F{x}-G{x}-H{x}',f'J{x-1}+C{x}*(1-ResPct-IF(TaxBase=tbRec,TaxRate,0))+D{x}*(1-ResPct-TaxRate)-E{x}-G{x}-H{x}',f'IF(ROUND(J{x},2)<0,1,0)']
        s.grid(n,q0,0,heads,rows2,nd,['n','d']+['m']*8+['n'])
        for k,c in (('fcDay',0),('fcDate',1),('fcIn1',2),('fcIn2',3),('fcObl',4),('fcTax',5),('fcExp',6),('fcBud',7),('fcCash',8),('fcFree',9),('fcFlag',10)): s.name(k,n,q0+1,c,q0+nd,c)
        w.conditional_format(q0+1,8,q0+nd,9,{'type':'cell','criteria':'<','value':0,'format':s.wb.add_format({'bg_color':'#FBE6E4','font_color':RED})})
        w.freeze_panes(3,1); w.protect('',{'select_locked_cells':True,'format_columns':True,'format_rows':True})

    def analytics(s):
        T=s.T; n='ANALYTICS'; w=s.ws[n]; w.set_column(0,0,26); w.set_column(1,14,13.5)
        s.header(n,T('Аналітика за 12 місяців','12-month analytics'),T('Рік задається в SETTINGS. Майбутні місяці заповняться після внесення операцій.','The year is set in SETTINGS. Future months fill in as records are added.'),14)
        heads=[T('Місяць','Month'),T('Виручка','Revenue'),T('Надходження','Receipts'),T('Витрати','Expenses'),T('Податок (нараховано)','Tax (accrued)'),T('Чистий прибуток','Net profit'),T('Рентабельність','Net margin'),T('Кількість продажів','Sales count'),T('Середній чек','Average sale'),T('Борг клієнтів на кінець','Client debt at month end'),T('План виручки','Planned revenue'),T('Виконання плану','Plan achieved'),T('Зміна виручки','Revenue change'),T('Зміна витрат','Expense change')]
        def rows(i,r):
            x=r+1; a=f'$A{x}'; b=f'EOMONTH($A{x},0)'
            debt=f'(Inc.hRev*(Inc.date<={b})-Inc.hCash*(Inc.pdate<={b})-SUMIFS(Pay.eff,Pay.doc,Inc.id,Pay.date,"<="&{b}))'
            return [f'EDATE(YearFrom,{i})',REV(a,b),RECEIPTS(a,b),EXPACC(a,b),TAX(a,b),f'B{x}-D{x}-E{x}',f'IF(B{x}=0,"",F{x}/B{x})',f'SUMIFS(Inc.hCnt,{rng("Inc.date",a,b)})',f'IF(H{x}=0,"",B{x}/H{x})',
              f'IF({a}>RepDate,"",SUMPRODUCT(({debt}>0.004)*{debt}))',f'SUMIFS(plRev,plMonth,{a})',f'IF(K{x}=0,"",B{x}/K{x})']+(['""','""'] if i==0 else [f'IF(OR(B{x-1}=0,{a}>RepDate),"",B{x}/B{x-1}-1)',f'IF(OR(D{x-1}=0,{a}>RepDate),"",D{x}/D{x-1}-1)'])
        r0=6; a,b=r0+2,r0+13; s.section(n,4,0,T('1. Показники по місяцях','1. Monthly figures'),14)
        sm=lambda c:f'=SUM({c}{a}:{c}{b})'; t=b+1
        s.grid(n,r0,0,heads,rows,12,['mon','m','m','m','m','m','p','n','m','m','m','p','p','p'],
            [T('Рік','Year')]+[sm(c) for c in 'BCDEF']+[f'=IF(B{t}=0,"",F{t}/B{t})',sm('H'),f'=IF(H{t}=0,"",B{t}/H{t})',None,sm('K'),f'=IF(K{t}=0,"",B{t}/K{t})',None,None])
        s.an=(r0+1,r0+12)
        # rankings
        q=r0+17
        def rank(c0,title,tb,cols,fm,k):
            s.section(n,q-1,c0,title,len(cols)); w.set_row(q,30)
            for j,(h,_) in enumerate(cols): w.write(q,c0+j,h,s.F(bold=True,font_color='white',bg_color=GRAPH,align='center',text_wrap=True))
            for i in range(k):
                for j,(_,ff) in enumerate(cols):
                    key=f'LARGE({tb}.hKey,{i+1})'
                    w.write_formula(q+1+i,c0+j,s.f(f'IF(IFERROR({key},0)=0,"",{ff(f"MATCH({key},{tb}.hKey,0)")})'),s.F(num_format=FMT[fm[j]],border=1,border_color=LINE))
        rank(0,T('2. Найприбутковіші послуги за виручкою','2. Top services by revenue'),'Srv',[(T('Послуга','Service'),lambda m:f'INDEX(Srv.name,{m})'),(T('Виручка','Revenue'),lambda m:f'INDEX(Srv.rev,{m})'),(T('Продано','Sold'),lambda m:f'INDEX(Srv.sold,{m})'),(T('Маржа одиниці','Unit margin'),lambda m:f'INDEX(Srv.margin,{m})')],['t','m','n','p'],8)
        w.merge_range(q,6,q,7,'')
        s.section(n,q-1,6,T('3. Структура витрат','3. Expense structure'),4)
        for j,h in ((6,T('Категорія','Category')),(8,T('Сума','Amount')),(9,T('Частка','Share'))): w.write(q,j,h,s.F(bold=True,font_color='white',bg_color=GRAPH,align='center',text_wrap=True))
        for i in range(8):
            key=f'LARGE(ExpCat.hKey,{i+1})'; m=f'MATCH({key},ExpCat.hKey,0)'; fm=dict(border=1,border_color=LINE)
            w.merge_range(q+1+i,6,q+1+i,7,'',s.F(**fm))
            w.write_formula(q+1+i,6,s.f(f'IF(IFERROR({key},0)=0,"",INDEX(ExpCat.name,{m}))'),s.F(**fm))
            w.write_formula(q+1+i,8,s.f(f'IF(IFERROR({key},0)=0,"",INDEX(ExpCat.sum,{m}))'),s.F(num_format=FMT['m'],**fm))
            w.write_formula(q+1+i,9,s.f(f'IF(IFERROR({key},0)=0,"",INDEX(ExpCat.sum,{m})/SUM(ExpCat.sum))'),s.F(num_format=FMT['p'],**fm))
        s.section(n,q+11,0,T('4. Графіки','4. Charts'),14)
        A,B=s.an; X=['ANALYTICS',A,0,B,0]
        ch=s.chart('column',T('Виручка: план і факт','Revenue: plan vs actual'))
        ch.add_series({'name':T('План','Plan'),'categories':X,'values':['ANALYTICS',A,10,B,10],'fill':{'color':'#C3CCD6'},'gap':60})
        ch.add_series({'name':T('Факт','Actual'),'categories':X,'values':['ANALYTICS',A,1,B,1],'fill':{'color':NAVY}})
        ch.set_size({'width':690,'height':290}); w.insert_chart(q+13,0,ch)
        ch=s.chart('column',T('Чистий прибуток','Net profit')); ch.add_series({'name':T('Чистий прибуток','Net profit'),'categories':X,'values':['ANALYTICS',A,5,B,5],'fill':{'color':GREEN},'gap':60,'invert_if_negative':True,'invert_if_negative_color':RED}); ch.set_legend({'none':True})
        ch.set_size({'width':690,'height':290}); w.insert_chart(q+13,7,ch)
        ch=s.chart('line',T('Динаміка доходів і витрат','Income and expense trend'))
        for c,nm,col in ((1,T('Виручка','Revenue'),NAVY),(3,T('Витрати','Expenses'),'#C27B2C')): ch.add_series({'name':nm,'categories':X,'values':['ANALYTICS',A,c,B,c],'line':{'color':col,'width':2.25}})
        ch.set_size({'width':690,'height':290}); w.insert_chart(q+29,0,ch)
        ch=s.chart('bar',T('Структура витрат','Expense structure')); ch.add_series({'categories':['ANALYTICS',q+1,6,q+8,6],'values':['ANALYTICS',q+1,8,q+8,8],'fill':{'color':'#4A78B0'},'gap':50}); ch.set_legend({'none':True}); ch.set_y_axis({'reverse':True,'num_font':{'name':'Arial','size':9}}); ch.set_x_axis({'num_format':'#,##0','major_gridlines':{'visible':True,'line':{'color':'#E3E7EB'}},'num_font':{'name':'Arial','size':9}})
        ch.set_size({'width':690,'height':290}); w.insert_chart(q+29,7,ch)
        w.freeze_panes(3,1); w.protect('',{'format_columns':True,'format_rows':True,'objects':True})
    def chart(s,typ,title):
        ch=s.wb.add_chart({'type':typ}); ch.set_title({'name':title,'overlay':False,'name_font':{'name':'Arial','size':11,'color':NAVY}})
        ch.set_legend({'position':'bottom','font':{'name':'Arial','size':9}})
        ch.set_x_axis({'num_format':'mm.yy' if typ!='bar' else '#,##0','num_font':{'name':'Arial','size':9},'line':{'color':LINE},'label_position':'low','text_axis':True})
        ch.set_y_axis({'num_format':'#,##0','num_font':{'name':'Arial','size':9},'major_gridlines':{'visible':True,'line':{'color':'#E3E7EB'}},'line':{'none':True}})
        ch.set_chartarea({'border':{'color':LINE}}); return ch

    def dashboard(s):
        T=s.T; n='DASHBOARD'; w=s.ws[n]; w.set_column(0,0,2); w.set_column(1,12,13.3)
        for c in range(13): w.write_blank(0,c,None,s.F(bg_color=NAVY))
        w.set_row(0,34); w.write(0,1,'PROFIT CONTROL PRO',s.F(bold=True,font_size=18,font_color='white',bg_color=NAVY))
        for i,l in enumerate([x for x in SHEETS if x!=n]): w.write_url(1,1+i,f"internal:'{l}'!A1",s.F(font_color=NAVY,underline=1,font_size=9),l)
        lab=s.F(font_color=MUTE,font_size=9); inp=dict(font_color='#0000FF',bg_color=INP,border=1,border_color=LINE,align='center',locked=False); cal=s.F(bg_color=CALC,num_format=FMT['d'],align='center',border=1,border_color=LINE)
        pd=s.D.get('period',{})
        # period row
        w.write(3,1,T('Період','Period'),lab); w.merge_range(3,2,3,3,s.val(pd.get('mode','$pfCur')),s.F(bold=True,**inp)); s.name('PerMode',n,3,2); s.dv(w,3,2,3,2,'lstPeriod')
        w.write(3,4,T('Довільний: з','Custom: from'),lab); w.write(3,6,T('по','to'),s.F(font_color=MUTE,font_size=9,align='center'))
        for c,k in ((5,'from'),(7,'to')):
            f=s.F(num_format=FMT['d'],**inp); v=pd.get(k)
            w.write_datetime(3,c,v,f) if v else w.write_blank(3,c,None,f)
            s.dv(w,3,c,3,c,'date')
        s.name('CustFrom',n,3,5); s.name('CustTo',n,3,7)
        w.write(3,8,T('Показано за','Showing'),s.F(font_color=MUTE,font_size=9,align='right'))
        M1='DATE(YEAR(RepDate),MONTH(RepDate),1)'; Q1='DATE(YEAR(RepDate),INT((MONTH(RepDate)-1)/3)*3+1,1)'
        w.write_formula(3,9,s.f(f'IF(PerMode=pfCur,{M1},IF(PerMode=pfPrev,EDATE({M1},-1),IF(PerMode=pfQuart,{Q1},IF(PerMode=pfYear,DATE(YEAR(RepDate),1,1),IF(N(CustFrom)>0,CustFrom,StartDate)))))'),cal)
        w.write_formula(3,10,s.f(f'IF(PerMode=pfCur,EOMONTH(RepDate,0),IF(PerMode=pfPrev,EOMONTH(RepDate,-1),IF(PerMode=pfQuart,EOMONTH({Q1},2),IF(PerMode=pfYear,DATE(YEAR(RepDate),12,31),IF(N(CustTo)>0,CustTo,RepDate)))))'),cal)
        s.name('PFrom',n,3,9); s.name('PTo',n,3,10)
        w.write(3,11,T('Дата звіту','Report date'),s.F(font_color=MUTE,font_size=9,align='right')); w.write_formula(3,12,'=RepDate',cal)
        w.merge_range(4,1,4,12,'',s.F())
        w.write_formula(4,1,s.f('IF(RepDate<StartDate,'+M('Увага: дата звіту раніша за початкову дату обліку. Перевірте SETTINGS.','Note: the report date is before the accounting start date. Check SETTINGS.')+',IF(ChkTotal=0,'+M('Контроль цілісності: зауважень немає.','Integrity check: no issues.')+','+M('Контроль цілісності: є зауваження (','Integrity check: issues found (')+'&ChkTotal&'+M('). Деталі на аркуші START.','). See the START sheet.')+'))'),s.F(font_size=9,font_color=MUTE))
        w.conditional_format(4,1,4,12,{'type':'formula','criteria':'=OR(ChkTotal>0,RepDate<StartDate)','format':s.wb.add_format({'font_color':RED,'bold':True})})
        # hero
        def hero(c,title,f,nm,sub):
            bg='#EAF4EF' if c==1 else '#F1F6FA'
            for r in range(6,11):
                for k in range(4): w.write_blank(r,c+k,None,s.F(bg_color=bg))
                
            w.merge_range(6,c,6,c+3,title,s.F(bold=True,font_color=NAVY,bg_color=bg,indent=1)); w.set_row(7,34)
            w.merge_range(7,c,7,c+3,'',s.F(bg_color=bg)); w.write_formula(7,c,s.f(f),s.F(bold=True,font_size=24,font_color=GREEN,bg_color=bg,num_format='#,##0.00;-#,##0.00',align='left',indent=1)); s.name(nm,n,7,c)
            w.merge_range(8,c,8,c+3,'',s.F(bg_color=bg)); w.write_formula(8,c,s.f('IF('+nm+'<0,'+M('ДЕФІЦИТ: не витрачайте, бракує цієї суми','SHORTFALL: do not spend, this amount is missing')+',IF('+nm+'<WarnLevel,'+M('Увага: сума нижча за ваш поріг','Caution: below your warning threshold')+','+M('Можна витратити без ризику для платежів','Safe to spend without risking payments')+'))'),s.F(bold=True,font_size=10,bg_color=bg,indent=1))
            w.merge_range(9,c,10,c+3,sub,s.F(font_size=9,font_color=MUTE,bg_color=bg,text_wrap=True,indent=1,valign='top'))
            for cr,bgc,fc in ((f'={nm}<0','#FBE6E4',RED),(f'=AND({nm}>=0,{nm}<WarnLevel)','#FFF4D6',AMBER)): w.conditional_format(6,c,10,c+3,{'type':'formula','criteria':cr,'format':s.wb.add_format({'bg_color':bgc,'font_color':fc})})
        hz='fcDay,"<="&Horizon'
        hero(1,T('SAFE-TO-SPEND зараз (CURRENT)','SAFE-TO-SPEND now (CURRENT)'),'ROUND(stsA-stsB-stsC-stsD-stsE-stsF-stsG,2)','stsCurrent',T('Лише гроші, які вже є. Це не залишок на рахунках, а його вільна частина.','Only money you already have. This is not the account balance but its free part.'))
        hero(5,T('SAFE-TO-SPEND прогноз (FORECAST)','SAFE-TO-SPEND forecast (FORECAST)'),f'ROUND(_xlfn.MINIFS(fcFree,{hz}),2)','stsForecast',T('Найнижчий рівень вільних грошей у межах горизонту з урахуванням очікуваних надходжень.','The lowest level of free money within the horizon, including expected receipts.'))
        extra=[(T('Необхідно зберегти','Must be kept'),'stsB+stsC+stsD+stsE+stsF+stsG','m',None),(T('Уже зарезервовано','Already reserved'),'stsE+stsF+stsG','m',None),
          (T('Вистачить, днів','Days covered'),f'IF(RepDate-StartDate+1<14,'+M('Недостатньо даних','Not enough data')+f',IF({EXPCASH("(RepDate-89)","RepDate")}+{OBLCASH("(RepDate-89)","RepDate")}+{TR(["trOwnOut"],"(RepDate-89)","RepDate")}=0,'+M('Недостатньо даних','Not enough data')+f',INT(MAX(0,stsA-stsE-stsF-stsG)/(({EXPCASH("(RepDate-89)","RepDate")}+{OBLCASH("(RepDate-89)","RepDate")}+{TR(["trOwnOut"],"(RepDate-89)","RepDate")})/MIN(90,RepDate-StartDate+1)))))','n','dDays'),
          (T('Дефіцит вільних грошей','Free money shortfall'),'IFERROR(INDEX(fcDate,MATCH(1,fcFlag,0)),'+M('Не очікується','Not expected')+')','d','dShort'),
          (T('Гроші закінчаться','Cash runs out'),'IF(COUNTIF(fcCash,"<0")=0,'+M('Не очікується','Not expected')+',_xlfn.MINIFS(fcDate,fcCash,"<0"))','d','dGap')]
        for i,(l,f,fm,nm) in enumerate(extra):
            b=dict(bg_color=SOFT,bottom=1,bottom_color=LINE); w.merge_range(6+i,9,6+i,10,l,s.F(font_size=9,font_color=MUTE,indent=1,**b)); w.merge_range(6+i,11,6+i,12,'',s.F(**b))
            w.write_formula(6+i,11,s.f(f),s.F(bold=True,num_format=FMT[fm],align='right',**b))
            if nm: s.name(nm,n,6+i,11)
        # KPI
        s.section(n,12,1,T('Показники','Key figures'),12); w.write_formula(12,12,'="' +T('Валюта: ','Currency: ')+'"&Currency',s.F(font_size=9,font_color=MUTE,align='right',bottom=2,bottom_color=NAVY))
        P=('PFrom','PTo'); per=T('за період','period'); now=T('на дату звіту','at report date'); hor=T('на горизонт','horizon')
        k=[(T('Виручка','Revenue'),per,REV(*P),'kRev','m'),(T('Надходження від клієнтів','Client receipts'),per,RECEIPTS(*P),'kRec','m'),(T('Витрати (нараховані)','Expenses (accrued)'),per,EXPACC(*P),'kExp','m'),(T('Чистий прибуток','Net profit'),per,f'kRev-kExp-{TAX(*P)}','kProfit','m'),
           (T('Грошовий залишок','Cash balance'),now,'stsA','kCash','m'),(T('Борг клієнтів','Client debt'),now,'SUM(Inc.rest)','kDebt','m'),(T('Фактичні списання','Actual payments out'),per,f'{EXPCASH(*P)}+{OBLCASH(*P)}','kOut','m'),(T('Рентабельність','Net margin'),per,'IF(kRev=0,"",kProfit/kRev)','kMargin','p'),
           (T('Майбутні обовʼязкові платежі','Upcoming obligations'),hor,f'SUMIFS(fcObl,{hz})+SUMIFS(fcTax,{hz})','kObl','m'),(T('Прогноз грошового залишку','Forecast cash balance'),hor,'INDEX(fcCash,Horizon+1)','kFc','m'),(T('Податковий резерв','Tax reserve'),now,'stsE','kTax','m'),(T('Захищений резерв','Protected reserve'),now,'stsF','kRes','m')]
        for i,(l,sub,f,nm,fm) in enumerate(k):
            r=13+(i//4)*3; c=1+(i%4)*3
            for q in range(3): w.set_row(r+q,[16,24,6][q])
            w.merge_range(r,c,r,c+2,f'{l} · {sub}',s.F(font_size=9,font_color=MUTE,bg_color=SOFT,indent=1,left=5,left_color=NAVY)); w.merge_range(r+1,c,r+1,c+2,'',s.F(bg_color=SOFT,left=5,left_color=NAVY))
            w.write_formula(r+1,c,s.f(f),s.F(bold=True,font_size=15,font_color=GRAPH,bg_color=SOFT,num_format=FMT[fm].replace('[Red]',''),align='left',indent=1,left=5,left_color=NAVY)); s.name(nm,n,r+1,c)
            w.conditional_format(r+1,c,r+1,c+2,{'type':'cell','criteria':'<','value':0,'format':s.wb.add_format({'font_color':RED})})
        # breakdown
        r=23; s.section(n,r,1,T('З чого складається SAFE-TO-SPEND','How SAFE-TO-SPEND is built'),6); s.section(n,r,8,T('Платежі, що створюють навантаження','Payments creating the load'),5)
        rec0=RECEIPTS('StartDate','RepDate'); taxed=f'SUMIFS(Obl.hCash,Obl.hNT,0,Obl.pdate,">="&StartDate)+SUMIFS(Obl.hPart,Obl.hNT,0)'
        B=[('stsA',T('Гроші на всіх рахунках','Money on all accounts'),'SUM(Acc.bal)'),
           ('stsB',T('− Зобовʼязання (прострочені та в межах горизонту)','− Obligations (overdue and within horizon)'),f'SUMIFS(fcObl,{hz})'),
           ('stsC',T('− Неоплачені та заплановані витрати','− Unpaid and planned expenses'),f'SUMIFS(fcExp,{hz})'),
           ('stsD',T('− Залишок бюджету без уже внесених сум','− Remaining budget net of recorded amounts'),f'ROUND(SUMIFS(fcBud,{hz}),2)'),
           ('stsE',T('− Податковий резерв','− Tax reserve'),f'ROUND(MAX(0,TaxOpen+{TAX("StartDate","RepDate")}-{taxed},SUMIFS(Obl.rest,Obl.hNT,0,Obl.due,"<="&HorDate),SUMIFS(Acc.bal,Acc.type,atTax)),2)'),
           ('stsF',T('− Захищений резерв','− Protected reserve'),f'ROUND(MAX(0,MIN(SUMIFS(Res.eff,Res.type,rsProt)+ResPct*{rec0},IF(ResCap>0,ResCap,1E+15)),SUMIFS(Acc.bal,Acc.type,atRes)),2)'),
           ('stsG',T('− Аванси клієнтів, повернення та цільові резерви','− Client advances, refunds and goal reserves'),'ROUND(IF(UseAdv=stYes,SUM(Inc.hLiab),0)+MAX(0,SUMIFS(Res.eff,Res.type,rsGoal)),2)')]
        for i,(nm,l,f) in enumerate(B):
            x=r+1+i; b=dict(bottom=1,bottom_color=LINE); w.merge_range(x,1,x,4,l,s.F(**b)); w.merge_range(x,5,x,6,'',s.F(**b)); w.write_formula(x,5,s.f(f),s.F(num_format=FMT['m'],bold=i==0,**b)); s.name(nm,n,x,5)
        x=r+8; b=dict(top=2,top_color=NAVY,bold=True,bg_color='#EAF4EF'); w.merge_range(x,1,x,4,T('Можна безпечно витратити зараз','Safe to spend now'),s.F(**b)); w.merge_range(x,5,x,6,'',s.F(**b)); w.write_formula(x,5,'=stsCurrent',s.F(num_format=FMT['m'],**b))
        for i in range(6):
            x=r+1+i; key=f'LARGE(Obl.hKey,{i+1})'; b=dict(bottom=1,bottom_color=LINE); m=f'MATCH({key},Obl.hKey,0)'; g=lambda z:s.f(f'IF(IFERROR({key},0)=0,"",{z})')
            w.merge_range(x,8,x,10,'',s.F(**b)); w.write_formula(x,8,g(f'INDEX(Obl.name,{m})'),s.F(**b))
            w.write_formula(x,11,g(f'IF(INDEX(Obl.rest,{m})>0,INDEX(Obl.due,{m}),INDEX(Obl.next,{m}))'),s.F(num_format=FMT['d'],align='center',**b)); w.write_formula(x,12,g(f'INDEX(Obl.hLoad,{m})'),s.F(num_format=FMT['m'],**b))
        x=r+7; w.merge_range(x,8,x,10,T('Прострочено','Overdue'),s.F(font_color=RED)); w.write_formula(x,12,'=OblOverdue',s.F(num_format=FMT['m'],font_color=RED,bold=True))
        # charts
        r=33; s.section(n,r,1,T('Динаміка та прогноз','Trend and forecast'),12); A,Bb=s.an
        ch=s.chart('column',T('Показники по місяцях','Monthly figures'))
        for c,nm,col in ((1,T('Виручка','Revenue'),NAVY),(2,T('Надходження','Receipts'),GREEN),(3,T('Витрати','Expenses'),'#C27B2C')): ch.add_series({'name':nm,'categories':['ANALYTICS',A,0,Bb,0],'values':['ANALYTICS',A,c,Bb,c],'fill':{'color':col},'gap':60})
        ch.set_size({'width':580,'height':290}); w.insert_chart(r+1,1,ch,{'y_offset':6})
        ch=s.chart('line',T('Прогноз на 90 днів','90-day forecast')); q=s.fc0
        for c,nm,col in ((8,T('Залишок грошей','Cash balance'),NAVY),(9,T('Вільні гроші','Free money'),GREEN)): ch.add_series({'name':nm,'categories':['CASHFLOW',q+1,1,q+91,1],'values':['CASHFLOW',q+1,c,q+91,c],'line':{'color':col,'width':2.25}})
        ch.set_x_axis({'num_format':'dd.mm','interval_unit':15,'interval_tick':15,'num_font':{'name':'Arial','size':9},'label_position':'low','text_axis':True}); ch.set_size({'width':580,'height':290}); w.insert_chart(r+1,7,ch,{'y_offset':6})
        # accounts
        r=50; s.section(n,r,1,T('Залишки за рахунками','Account balances'),12)
        for i in range(8):
            c=1+(i%4)*3; x=r+1+i//4; b=dict(bottom=1,bottom_color=LINE); w.merge_range(x,c,x,c+1,'',s.F(**b)); w.write_formula(x,c,s.f(f'INDEX(Acc.name,{i+1})&""'),s.F(font_color=MUTE,**b)); w.write_formula(x,c+2,s.f(f'IF(INDEX(Acc.name,{i+1})="","",INDEX(Acc.bal,{i+1}))'),s.F(num_format=FMT['m'],bold=True,**b))
        w.freeze_panes(5,0); w.protect('',{'objects':True}); w.print_area(0,0,r+3,12); w.fit_to_pages(1,1)

    def start(s):
        T=s.T; n='START'; w=s.ws[n]; w.set_column(0,0,2); w.set_column(1,1,25); w.set_column(2,2,86); w.set_column(3,3,14); w.set_column(4,4,14)
        for r,h in ((0,38),(1,22)): 
            w.set_row(r,h)
            for c in range(5): w.write_blank(r,c,None,s.F(bg_color=NAVY))
        w.write(0,1,'PROFIT CONTROL PRO',s.F(bold=True,font_size=20,font_color='white',bg_color=NAVY))
        w.write(1,1,T('Показує не лише скільки грошей у бізнесу, а й скільки з них можна безпечно витратити','Shows not just how much money the business has, but how much of it is safe to spend'),s.F(font_color='white',bg_color=NAVY))
        tx=s.F(text_wrap=True,bottom=1,bottom_color=LINE,valign='top'); lk=s.F(font_color=NAVY,underline=1,bold=True,bottom=1,bottom_color=LINE,valign='top')
        def rows(r,title,items):
            s.section(n,r,1,title,4); r+=1
            for a,b in items:
                w.write_url(r,1,f"internal:'{a}'!A1",lk,a) if a in SHEETS else w.write(r,1,a,s.F(bold=True,bottom=1,bottom_color=LINE,valign='top'))
                w.merge_range(r,2,r,4,b,tx)
                if len(b)>112: w.set_row(r,28)
                r+=1
            return r+1
        r=rows(3,T('Перше налаштування: 10 хвилин','First setup: 10 minutes'),[
          ('SETTINGS',T('Крок 1. Вкажіть валюту, початкову дату, рахунки та їхні залишки, податкову ставку й відсоток резерву.','Step 1. Set the currency, start date, accounts and their balances, tax rate and reserve percentage.')),
          ('SERVICES',T('Крок 2. Внесіть послуги, ціни та собівартість.','Step 2. Enter services, prices and direct costs.')),
          ('CLIENTS',T('Крок 3. Додайте клієнтів. Старі борги внесіть в INCOME з реальною датою продажу.','Step 3. Add clients. Enter old debts in INCOME with the real sale date.')),
          ('OBLIGATIONS',T('Крок 4. Внесіть оренду, кредити, податки та інші регулярні платежі.','Step 4. Enter rent, loans, taxes and other regular payments.')),
          ('PLAN',T('Крок 5. За бажанням задайте план надходжень і бюджет витрат.','Step 5. Optionally set planned receipts and the expense budget.')),
          ('DASHBOARD',T('Крок 6. Перевірте результат. Рядок під фільтром періоду має показувати, що зауважень немає.','Step 6. Check the result. The line under the period filter should say there are no issues.'))])
        r=rows(r,T('Щоденна робота','Daily work'),[
          ('INCOME',T('Новий продаж. Якщо клієнт заплатив одразу, заповніть «Оплачено одразу», дату та рахунок.','A new sale. If the client paid straight away, fill in “Paid at once”, the date and the account.')),
          ('PAYMENTS',T('Доплата клієнта, часткова оплата витрати чи зобовʼязання, повернення з мінусом.','A later client payment, a partial payment of an expense or obligation, a refund with a minus sign.')),
          ('EXPENSES',T('Поточні витрати: матеріали, реклама, доставка. Не дублюйте тут платежі з OBLIGATIONS.','Day-to-day expenses: materials, advertising, delivery. Do not repeat payments from OBLIGATIONS here.')),
          ('TRANSFERS',T('Перекази між своїми рахунками, внески й виведення власника, отримані кредити, резерви.','Transfers between own accounts, owner contributions and withdrawals, loans received, reserves.')),
          ('CASHFLOW',T('Фактичний рух грошей і щоденний прогноз.','Actual cash flow and the daily forecast.')),('ANALYTICS',T('Показники та графіки за 12 місяців.','12 months of figures and charts.'))])
        s.section(n,r,1,T('Контроль цілісності','Integrity check'),4); r+=1; c0=r
        flow=f'SUM(Acc.open)+{RECEIPTS("StartDate","RepDate")}+{TR(["trOwnIn","trLoan"],"StartDate","RepDate")}-{EXPCASH("StartDate","RepDate")}-{OBLCASH("StartDate","RepDate")}-{TR(["trOwnOut"],"StartDate","RepDate")}'
        chk=[('INCOME',T('Рядки із зауваженнями в колонці «Перевірка»','Rows flagged in the Check column'),'COUNTIF(Inc.chk,"?*")'),('EXPENSES',T('Рядки із зауваженнями, зокрема можливі дублі OBLIGATIONS','Rows flagged, including possible duplicates of OBLIGATIONS'),'COUNTIF(Exp.chk,"?*")'),
          ('PAYMENTS',T('Оплати з невідомим документом, без рахунку або з майбутньою датою','Payments with an unknown document, no account or a future date'),'COUNTIF(Pay.chk,"?*")'),('TRANSFERS',T('Неповні перекази','Incomplete transfers'),'COUNTIF(Tr.chk,"?*")'),
          ('OBLIGATIONS',T('Незаповнені рядки, дублі, не створені наступні платежі','Incomplete rows, duplicates, next payments not created'),'COUNTIF(Obl.chk,"?*")'),
          ('SETTINGS',T('Сума рахунків не збігається із загальним рухом грошей (1 = так)','Account total does not match the overall cash flow (1 = yes)'),f'IF(ABS(SUM(Acc.bal)-({flow}))>0.01,1,0)'),
          (T('Формули','Formulas'),T('Розрахункові комірки, де формулу стерто. Відновіть: скопіюйте сусідню комірку тієї ж колонки.','Calculated cells where the formula was erased. To restore, copy a neighbouring cell of the same column.'),'+'.join(s.broken))]
        for a,b,f in chk:
            w.write_url(r,1,f"internal:'{a}'!A1",lk,a) if a in SHEETS else w.write(r,1,a,s.F(bold=True,bottom=1,bottom_color=LINE))
            w.merge_range(r,2,r,3,b,tx); w.write_formula(r,4,s.f(f),s.F(bold=True,num_format='0',align='center',bottom=1,bottom_color=LINE)); r+=1
        w.write(r,1,T('Разом зауважень','Total issues'),s.F(bold=True)); w.write_formula(r,4,f'=SUM(E{c0+1}:E{r})',s.F(bold=True,num_format='0',align='center')); s.name('ChkTotal',n,r,4)
        w.conditional_format(c0,4,r,4,{'type':'cell','criteria':'>','value':0,'format':s.wb.add_format({'font_color':RED,'bg_color':'#FBE6E4'})}); w.conditional_format(c0,4,r,4,{'type':'cell','criteria':'=','value':0,'format':s.wb.add_format({'font_color':GREEN,'bg_color':'#E3F2EA'})})
        r+=2; s.section(n,r,1,T('Кольори та статуси','Colours and statuses'),4); r+=1
        for lab,b,k in ((T('Синій текст','Blue text'),T('Введення даних: ці комірки можна змінювати.','Data entry: you can edit these cells.'),dict(font_color='#0000FF',bg_color=INP)),(T('Чорний на сірому','Black on grey'),T('Формула: не змінювати.','Formula: do not edit.'),dict(bg_color=CALC)),(T('Сірий текст','Grey text'),T('Довідкова інформація та службові розрахунки.','Reference information and service calculations.'),dict(font_color=MUTE)),
            (SYSVAL['psPaid'][s.L],T('Позитивний результат або повна оплата.','Positive result or fully paid.'),dict(font_color=GREEN,bg_color='#E3F2EA')),(' / '.join(SYSVAL[x][s.L] for x in('psPart','psAdv','psOver')),T('Потребує уваги: частково сплачено, послугу ще не надано, сплачено забагато.','Needs attention: partly paid, service not delivered yet, paid too much.'),dict(font_color=AMBER,bg_color='#FFF4D6')),
            (' / '.join(SYSVAL[x][s.L] for x in('psNone','psLate')),T('Борг, прострочення, помилка або дефіцит.','Debt, overdue payment, error or shortfall.'),dict(font_color=RED,bg_color='#FBE6E4')),(SYSVAL['stCancel'][s.L],T('Операції не було: рядок та його оплати не враховуються.','It never happened: the row and its payments are not counted.'),dict(font_color=MUTE,bg_color='#ECEEF1')),(SYSVAL['stRefund'][s.L],T('Гроші надходили, але продаж скасовано: виручка 0, неповернута сума резервується.','Money was received but the sale was reversed: revenue is 0, the amount not yet refunded is reserved.'),dict(font_color=AMBER,bg_color='#FFF4D6'))):
            w.write(r,1,lab,s.F(text_wrap=True,border=1,border_color=LINE,**k)); w.merge_range(r,2,r,4,b,tx); w.set_row(r,28 if len(lab)>26 else 15); r+=1
        r=rows(r+1,T('Правила, які захищають від помилок','Rules that prevent mistakes'),[(T('Один дім','One home'),T('Кожну суму вносьте лише один раз. Усі інші аркуші прочитають її самі.','Enter every amount only once. All other sheets read it from there.')),(T('Скасування','Cancelling'),T('Не видаляйте рядки. Виберіть «Скасовано» в колонці «Стан операції».','Do not delete rows. Choose “Cancelled” in the Record state column.')),
          (T('Нові рядки','New rows'),T('Заповнюйте наступний вільний рядок. Коли таблиця закінчиться, пишіть одразу під нею: Excel розширить її разом із формулами.','Fill in the next free row. When the table is full, type right below it: Excel extends it together with the formulas.')),(T('Податкова ставка','Tax rate'),T('Зміна ставки перераховує весь облік від початкової дати. Коли ставка змінюється, почніть нову копію файлу з новою початковою датою.','Changing the rate recalculates everything from the start date. When your rate changes, start a new copy of the file with a new start date.'))])
        w.protect('',{'objects':True}); w.set_portrait()
    def run(s):
        s.broken=[]; s.settings(); s.inputs(); s.plan(); s.cashflow(); s.analytics(); s.dashboard(); s.start()
        s.ws['START'].activate(); s.wb.close(); return s

def build(lang,data,path): return Book(lang,data,path).run()
