"""Schema and formulas of PROFIT CONTROL PRO. Every text is a (uk, en) pair."""
UK, EN = 0, 1

# System values: defined name -> (uk, en). Formulas compare against the names, never literals.
SYS = {
 'dateMode': (('Режим дати','Date mode'), [('dmAuto','Автоматично','Automatic'),('dmMan','Вручну','Manual')]),
 'yesno': (('Так чи ні','Yes or no'), [('stYes','Так','Yes'),('stNo','Ні','No')]),
 'taxBase': (('База податку','Tax base'), [('tbRec','Надходження','Receipts'),('tbRev','Виручка','Revenue')]),
 'accType': (('Тип рахунку','Account type'), [('atOp','Операційний','Operating'),('atRes','Резервний','Reserve'),('atTax','Податковий','Tax')]),
 'state': (('Стан операції','Record state'), [('stCancel','Скасовано','Cancelled'),('stRefund','Повернення','Refund')]),
 'expType': (('Тип витрати','Expense type'), [('exFix','Постійна','Fixed'),('exVar','Змінна','Variable')]),
 'freq': (('Періодичність','Frequency'), [('frOnce','Разово','One-time'),('frWeek','Щотижня','Weekly'),('frMonth','Щомісяця','Monthly'),('frQuart','Щокварталу','Quarterly'),('frYear','Щороку','Yearly')]),
 'trType': (('Тип переказу','Transfer type'), [('trMove','Між рахунками','Between accounts'),('trOwnIn','Внесок власника','Owner contribution'),('trOwnOut','Виведення власнику','Owner withdrawal'),('trLoan','Отримання кредиту','Loan received')]),
 'resType': (('Тип резерву','Reserve type'), [('rsProt','Захищений','Protected'),('rsGoal','Цільовий','Goal')]),
 'period': (('Період','Period'), [('pfCur','Поточний місяць','Current month'),('pfPrev','Попередній місяць','Previous month'),('pfQuart','Квартал','Quarter'),('pfYear','Рік','Year'),('pfCust','Довільний період','Custom period')]),
 'payStatus': (('Статус оплати','Payment status'), [('psPaid','Оплачено','Paid'),('psPart','Частково','Partly paid'),('psNone','Не оплачено','Unpaid'),('psOver','Переплата','Overpaid'),('psAdv','Аванс','Prepaid'),('psPlan','Заплановано','Planned'),('psLate','Прострочено','Overdue')]),
}
SYSVAL = {n:(u,e) for _,(h,vs) in SYS.items() for n,u,e in vs}

VALID_INC = 'N(@date)>0'

# table -> dict(sheet, prefix, rows, cols). col: key,(uk,en),kind i/c/h, fmt, width, dv, formula
def C(key, uk, en, kind='i', fmt='t', w=14, dv=None, f=None, sub=False):
    return dict(key=key, h=(uk,en), kind=kind, fmt=fmt, w=w, dv=dv, f=f, sub=sub)

def M(uk,en): return '«'+uk+'|'+en+'»'   # localized literal inside a formula

TABLES = {}
TABLES['Srv'] = dict(sheet='SERVICES', prefix=None, rows=40, cols=[
 C('name','Назва послуги','Service name',w=34),
 C('cat','Категорія','Category',w=20,dv='lstIncCat'),
 C('type','Тип','Type',w=16,dv='lstSrvType'),
 C('price','Ціна','Price',fmt='m',dv='>=0'),
 C('cost','Собівартість','Direct cost',fmt='m',dv='>=0'),
 C('var','Змінні витрати','Variable costs',fmt='m',dv='>=0'),
 C('unit','Прибуток з одиниці','Profit per unit','c','m',f='IF(@name="","",N(@price)-N(@cost)-N(@var))'),
 C('margin','Маржинальність','Margin','c','p',f='IF(OR(@name="",N(@price)=0),"",(N(@price)-N(@cost)-N(@var))/@price)'),
 C('active','Активна','Active',w=11,dv='lstYesno'),
 C('sold','Продано за рік','Sold this year','c','n',f='IF(@name="","",SUMIFS(Inc.hQty,Inc.srv,@name,Inc.date,">="&YearFrom,Inc.date,"<="&YearTo))',sub=True),
 C('rev','Виручка за рік','Revenue this year','c','m',f='IF(@name="","",SUMIFS(Inc.hRev,Inc.srv,@name,Inc.date,">="&YearFrom,Inc.date,"<="&YearTo))',sub=True),
 C('hKey','Ключ рейтингу','Rank key','h','n',f='IF(N(@rev)>0,@rev+ROW()/10000000,0)'),
])
TABLES['Inc'] = dict(sheet='INCOME', prefix='S', rows=500, cols=[
 C('id','ID операції','Record ID',w=11),
 C('date','Дата продажу','Sale date',fmt='d',w=12,dv='date'),
 C('pdate','Дата фактичної оплати','Actual payment date',fmt='d',w=13,dv='date'),
 C('client','Клієнт','Client',w=22,dv='~lstClients'),
 C('srv','Послуга','Service',w=30,dv='lstServices'),
 C('qty','Кількість','Quantity',fmt='q',w=11,dv='>=0'),
 C('ref','Ціна в довіднику','List price','c','m',w=12,f='IF(@srv="","",IFERROR(INDEX(Srv.price,MATCH(@srv,Srv.name,0)),""))'),
 C('price','Ціна','Price',fmt='m',w=12,dv='ref'),
 C('disc','Знижка','Discount',fmt='m',w=11,dv='>=0'),
 C('total','Підсумкова сума','Total amount','c','m',f='IF(N(@date)=0,"",IF(OR(@state=stCancel,@state=stRefund),0,ROUND(N(@qty)*N(@price)-N(@disc),2)))',sub=True),
 C('now','Оплачено одразу','Paid at once',fmt='m',dv='>=0'),
 C('paid','Оплачено','Paid','c','m',f='IF(N(@date)=0,"",ROUND(@hCash+SUMIFS(Pay.eff,Pay.doc,@id),2))',sub=True),
 C('rest','Залишок заборгованості','Outstanding debt','c','m',w=15,f='IF(N(@date)=0,"",IF(@hRev=0,0,MAX(0,ROUND(@hRev-@paid,2))))',sub=True),
 C('status','Статус оплати','Payment status','c','t',f='IF(N(@date)=0,"",IF(@state<>"",@state,IF(@date>RepDate,IF(@paid>0,psAdv,psPlan),IF(@paid>@total,psOver,IF(@paid=@total,psPaid,IF(@paid>0,psPart,psNone))))))'),
 C('method','Спосіб оплати','Payment method',w=16,dv='lstMethods'),
 C('acc','Рахунок надходження','Receiving account',w=18,dv='lstAccounts'),
 C('note','Коментар','Comment',w=26),
 C('exp','Очікувана дата оплати','Expected payment date',fmt='d',w=13,dv='date'),
 C('state','Стан операції','Record state',w=14,dv='lstState'),
 C('chk','Перевірка','Check','c','chk',w=34,f=
  'IF(N(@date)=0,IF(OR(@client<>"",@srv<>"",N(@price)<>0,N(@now)<>0,@date<>""),'+M('Вкажіть дату продажу','Enter the sale date')+',""),'
  'IF(@id="",'+M('Вкажіть ID операції','Enter the record ID')+',IF(COUNTIF(Inc.id,@id)>1,'+M('ID повторюється','Duplicate ID')+','
  'IF(@state=stCancel,"",'
  'IF(AND(@client<>"",COUNTIF(Cli.name,@client)=0),'+M('Додайте клієнта в CLIENTS','Add the client to CLIENTS')+','
  'IF(N(@paid)<0,'+M('Повернено більше, ніж отримано','Refunded more than received')+','
  'IF(N(@qty)*N(@price)=0,'+M('Вкажіть кількість і ціну','Enter quantity and price')+','
  'IF(N(@qty)*N(@price)<N(@disc),'+M('Знижка більша за суму','Discount exceeds the amount')+','
  'IF(AND(N(@now)<>0,N(@pdate)=0),'+M('Вкажіть дату оплати','Enter the payment date')+','
  'IF(AND(N(@now)<>0,@pdate>RepDate),'+M('Дата оплати в майбутньому','Payment date is in the future')+','
  'IF(AND(N(@now)<>0,COUNTIF(Acc.name,@acc)=0),'+M('Вкажіть рахунок','Enter the account')+','
  'IF(AND(@state="",@paid>@total),'+M('Оплачено більше за суму продажу','Paid more than the sale total')+',"")))))))))))'),
 C('hRev','Визнана виручка','Recognised revenue','h','m',f='IF(N(@date)=0,0,IF(@date<=RepDate,N(@total),0))'),
 C('hCash','Перша оплата','First payment','h','m',f='IF(OR(N(@date)=0,@state=stCancel,N(@pdate)=0,N(@pdate)>RepDate),0,N(@now))'),
 C('hLiab','Аванс або повернення','Advance or refund due','h','m',f='IF(N(@date)=0,0,MAX(0,ROUND(N(@paid)-@hRev,2)))'),
 C('hQty','Продана кількість','Quantity sold','h','n',f='IF(AND(N(@date)>0,N(@date)<=RepDate,@state=""),N(@qty),0)'),
 C('hCnt','Лічильник продажів','Sales counter','h','n',f='IF(AND(N(@date)>0,N(@date)<=RepDate,@state=""),1,0)'),
 C('hExp','Очікувана сума','Expected amount','h','m',f='IF(N(@exp)>RepDate,N(@rest),0)'),
])
TABLES['Exp'] = dict(sheet='EXPENSES', prefix='E', rows=300, cols=[
 C('id','ID операції','Record ID',w=11),
 C('date','Дата витрати','Expense date',fmt='d',w=12,dv='date'),
 C('cat','Категорія','Category',w=24,dv='lstExpCat'),
 C('sub','Підкатегорія','Subcategory',w=18),
 C('desc','Опис','Description',w=28),
 C('amount','Сума','Amount',fmt='m',dv='>=0',sub=True),
 C('now','Оплачено одразу','Paid at once',fmt='m',dv='>=0'),
 C('pdate','Дата фактичної оплати','Actual payment date',fmt='d',w=13,dv='date'),
 C('paid','Оплачено','Paid','c','m',f='IF(N(@date)=0,"",ROUND(@hCash+SUMIFS(Pay.eff,Pay.doc,@id),2))',sub=True),
 C('rest','Залишок до оплати','Left to pay','c','m',f='IF(N(@date)=0,"",MAX(0,ROUND(@hAmt-@paid,2)))',sub=True),
 C('status','Статус','Status','c','t',f='IF(N(@date)=0,"",IF(@state<>"",@state,IF(@paid>N(@amount),psOver,IF(@paid=N(@amount),psPaid,IF(@date>RepDate,psPlan,IF(@hDue<RepDate,psLate,IF(@paid>0,psPart,psNone)))))))'),
 C('acc','Рахунок списання','Paying account',w=18,dv='lstAccounts'),
 C('type','Тип витрати','Expense type',w=13,dv='lstExpType'),
 C('note','Коментар','Comment',w=26),
 C('due','Оплатити до','Pay by',fmt='d',w=12,dv='date'),
 C('state','Стан операції','Record state',w=14,dv='lstState'),
 C('chk','Перевірка','Check','c','chk',w=34,f=
  'IF(N(@date)=0,IF(OR(@cat<>"",N(@amount)<>0,N(@now)<>0,@date<>""),'+M('Вкажіть дату витрати','Enter the expense date')+',""),'
  'IF(@id="",'+M('Вкажіть ID операції','Enter the record ID')+',IF(COUNTIF(Exp.id,@id)>1,'+M('ID повторюється','Duplicate ID')+','
  'IF(@state=stCancel,"",'
  'IF(@cat="",'+M('Вкажіть категорію','Enter the category')+','
  'IF(N(@amount)=0,'+M('Вкажіть суму','Enter the amount')+','
  'IF(AND(N(@now)<>0,N(@pdate)=0),'+M('Вкажіть дату оплати','Enter the payment date')+','
  'IF(AND(N(@now)<>0,@pdate>RepDate),'+M('Дата оплати в майбутньому','Payment date is in the future')+','
  'IF(AND(N(@now)<>0,COUNTIF(Acc.name,@acc)=0),'+M('Вкажіть рахунок','Enter the account')+','
  'IF(AND(@state="",@paid>N(@amount)),'+M('Оплачено більше за суму витрати','Paid more than the expense amount')+','
  'IF(COUNTIFS(Obl.cat,@cat,Obl.amount,@amount,Obl.due,">"&EOMONTH(@date,-1),Obl.due,"<="&EOMONTH(@date,0),Obl.state,"<>"&stCancel)>0,'+M('Можливий дубль з OBLIGATIONS','Possible duplicate of OBLIGATIONS')+',"")))))))))))'),
 C('hAmt','Чинна сума','Valid amount','h','m',f='IF(OR(N(@date)=0,@state<>""),0,N(@amount))'),
 C('hCash','Перша оплата','First payment','h','m',f='IF(OR(N(@date)=0,@state=stCancel,N(@pdate)=0,N(@pdate)>RepDate),0,N(@now))'),
 C('hExp','Визнана витрата','Recognised expense','h','m',f='IF(AND(N(@date)>0,N(@date)<=RepDate),@hAmt,0)'),
 C('hDue','Строк оплати','Due date','h','d',f='IF(N(@due)>0,@due,N(@date))'),
])
TABLES['Obl'] = dict(sheet='OBLIGATIONS', prefix='O', rows=120, cols=[
 C('id','ID зобовʼязання','Obligation ID',w=14),
 C('name','Назва','Name',w=30),
 C('cat','Категорія','Category',w=24,dv='lstExpCat'),
 C('amount','Сума','Amount',fmt='m',dv='>=0',sub=True),
 C('princ','У тому числі тіло кредиту','Of which loan principal',fmt='m',w=15,dv='>=0'),
 C('due','Дата платежу','Due date',fmt='d',w=12,dv='date'),
 C('freq','Періодичність','Frequency',w=14,dv='lstFreq'),
 C('status','Статус','Status','c','t',f='IF(@name="","",IF(@state<>"",stCancel,IF(@rest=0,psPaid,IF(N(@due)<RepDate,psLate,IF(@paid>0,psPart,psPlan)))))'),
 C('pdate','Дата фактичної оплати','Actual payment date',fmt='d',w=13,dv='date'),
 C('acc','Рахунок оплати','Paying account',w=18,dv='lstAccounts'),
 C('note','Коментар','Comment',w=26),
 C('tax','З податкового резерву','From tax reserve',w=13,dv='lstYesno'),
 C('state','Стан операції','Record state',w=14,dv='stCancel'),
 C('paid','Оплачено','Paid','c','m',f='IF(@name="","",ROUND(@hPart+@hCash,2))',sub=True),
 C('rest','Залишок до оплати','Left to pay','c','m',f='IF(@name="","",IF(@state<>"",0,MAX(0,ROUND(N(@amount)-@paid,2))))',sub=True),
 C('next','Наступний платіж','Next payment','c','d',w=13,f='IF(@hLast=0,"",IF(@hW=1,@due+7,EDATE(@due,@hStep)))'),
 C('chk','Перевірка','Check','c','chk',w=38,f=
  'IF(@name="",IF(OR(N(@amount)<>0,@due<>""),'+M('Вкажіть назву','Enter the name')+',""),'
  'IF(@id="",'+M('Вкажіть ID зобовʼязання','Enter the obligation ID')+',IF(COUNTIF(Obl.id,@id)>1,'+M('ID повторюється','Duplicate ID')+','
  'IF(@state<>"","",'
  'IF(N(@due)=0,'+M('Вкажіть дату платежу','Enter the due date')+','
  'IF(N(@amount)=0,'+M('Вкажіть суму','Enter the amount')+','
  'IF(N(@princ)>N(@amount),'+M('Тіло кредиту більше за платіж','Principal exceeds the payment')+','
  'IF(AND(N(@pdate)>0,@pdate>RepDate),'+M('Дата оплати в майбутньому','Payment date is in the future')+','
  'IF(AND(N(@pdate)>0,@hCash>0,COUNTIF(Acc.name,@acc)=0),'+M('Вкажіть рахунок','Enter the account')+','
  'IF(@paid>N(@amount),'+M('Оплачено більше за суму','Paid more than the amount')+','
  'IF(COUNTIFS(Obl.name,@name,Obl.due,@due,Obl.state,"<>"&stCancel)>1,'+M('Можливий дубль: та сама назва й дата','Possible duplicate: same name and date')+','
  'IF(N(@next)>0,IF(@next<=RepDate,'+M('Додайте рядок наступного платежу','Add a row for the next payment')+',""),"")))))))))))))'),
 C('hPart','Часткові оплати','Partial payments','h','m',f='SUMIFS(Pay.eff,Pay.doc,@id)'),
 C('hCash','Остаточна оплата','Final payment','h','m',f='IF(OR(@name="",@state<>"",N(@pdate)=0,N(@pdate)>RepDate),0,MAX(0,N(@amount)-@hPart))'),
 C('hNT','Не податковий резерв','Not tax reserve','h','n',f='IF(@tax=stYes,0,1)'),
 C('hAmt','Чинна сума','Valid amount','h','m',f='IF(OR(@name="",@state<>"",N(@due)=0),0,N(@amount))'),
 C('hExp','Визнана витрата','Recognised expense','h','m',f='IF(N(@due)<=RepDate,(@hAmt-MIN(@hAmt,N(@princ)))*@hNT,0)'),
 C('hW','Щотижневий','Weekly flag','h','n',f='IF(@freq=frWeek,1,0)'),
 C('hStep','Крок у місяцях','Step in months','h','n',f='IF(@freq=frQuart,3,IF(@freq=frYear,12,1))'),
 C('hLast','Останній у серії','Last in series','h','n',f='IF(OR(@hAmt=0,@freq="",@freq=frOnce),0,IF(COUNTIFS(Obl.name,@name,Obl.due,">"&@due,Obl.state,"<>"&stCancel)=0,1,0))'),
 C('hVAmt','Сума повторення','Repeat amount','h','m',f='@hLast*@hAmt'),
 C('hDue','Дата числом','Due number','h','n',f='N(@due)'),
 C('hYM','Місяць числом','Month number','h','n',f='IF(@hDue=0,0,YEAR(@hDue)*12+MONTH(@hDue))'),
 C('hDay','День числом','Day number','h','n',f='IF(@hDue=0,0,DAY(@hDue))'),
 C('hLoad','Навантаження','Load','h','m',f='IF(@hAmt=0,0,IF(@hDue<=HorDate,N(@rest)+@hVAmt*IF(@hW=1,INT((HorDate-@hDue)/7),INT((YEAR(HorDate)*12+MONTH(HorDate)-@hYM-IF(AND(DAY(HorDate)<@hDay,HorDate<EOMONTH(HorDate,0)),1,0))/@hStep)),0))'),
 C('hKey','Ключ рейтингу','Rank key','h','n',f='IF(@hLoad>0,@hLoad+ROW()/10000000,0)'),
])
TABLES['Pay'] = dict(sheet='PAYMENTS', prefix='P', rows=200, cols=[
 C('id','ID оплати','Payment ID',w=11),
 C('date','Дата оплати','Payment date',fmt='d',w=12,dv='date'),
 C('doc','ID документа','Document ID',w=14),
 C('info','Документ','Document','c','t',w=34,f='IF(@doc="","",IF(@kind="S",IFERROR(INDEX(Inc.client,MATCH(@doc,Inc.id,0))&" · "&INDEX(Inc.srv,MATCH(@doc,Inc.id,0)),""),IF(@kind="E",IFERROR(INDEX(Exp.cat,MATCH(@doc,Exp.id,0))&" · "&INDEX(Exp.desc,MATCH(@doc,Exp.id,0)),""),IF(@kind="O",IFERROR(INDEX(Obl.name,MATCH(@doc,Obl.id,0))&"",""),'+M('Не знайдено','Not found')+'))))'),
 C('left','Залишок за документом','Document balance','c','m',w=15,f='IF(OR(@doc="",@kind=""),"",IF(@kind="S",SUMIFS(Inc.rest,Inc.id,@doc),IF(@kind="E",SUMIFS(Exp.rest,Exp.id,@doc),SUMIFS(Obl.rest,Obl.id,@doc))))'),
 C('amount','Сума','Amount',fmt='m',dv='num',sub=True),
 C('method','Спосіб оплати','Payment method',w=16,dv='lstMethods'),
 C('acc','Рахунок','Account',w=18,dv='lstAccounts'),
 C('note','Коментар','Comment',w=26),
 C('state','Стан операції','Record state',w=14,dv='stCancel'),
 C('chk','Перевірка','Check','c','chk',w=34,f=
  'IF(@state<>"","",IF(AND(@doc="",N(@amount)=0,@date=""),"",'
  'IF(N(@date)=0,'+M('Вкажіть дату оплати','Enter the payment date')+','
  'IF(@kind="",'+M('Документ з таким ID не знайдено','No document with this ID')+','
  'IF(N(@amount)=0,'+M('Вкажіть суму','Enter the amount')+','
  'IF(@date>RepDate,'+M('Дата оплати в майбутньому','Payment date is in the future')+','
  'IF(COUNTIF(Acc.name,@acc)=0,'+M('Вкажіть рахунок','Enter the account')+','
  'IF(COUNTIF(Pay.id,@id)>1,'+M('ID повторюється','Duplicate ID')+',""))))))))'),
 C('kind','Вид документа','Document kind','h','t',f='IF(@doc="","",IF(COUNTIFS(Inc.id,@doc,Inc.date,">0")>0,"S",IF(COUNTIFS(Exp.id,@doc,Exp.date,">0")>0,"E",IF(COUNTIFS(Obl.id,@doc,Obl.name,"?*")>0,"O",""))))'),
 C('eff','Враховано','Counted','h','m',f='IF(OR(@kind="",@state<>"",N(@date)=0,N(@date)>RepDate),0,IF(COUNTIFS(Inc.id,@doc,Inc.state,stCancel)+COUNTIFS(Exp.id,@doc,Exp.state,stCancel)+COUNTIFS(Obl.id,@doc,Obl.state,stCancel)>0,0,N(@amount)))'),
])
TABLES['Tr'] = dict(sheet='TRANSFERS', prefix='T', rows=100, cols=[
 C('id','ID переказу','Transfer ID',w=12),
 C('date','Дата','Date',fmt='d',w=12,dv='date'),
 C('type','Тип операції','Transfer type',w=21,dv='lstTrType'),
 C('from','З рахунку','From account',w=18,dv='lstAccounts'),
 C('to','На рахунок','To account',w=18,dv='lstAccounts'),
 C('amount','Сума','Amount',fmt='m',dv='>=0',sub=True),
 C('note','Коментар','Comment',w=26),
 C('state','Стан операції','Record state',w=14,dv='stCancel'),
 C('chk','Перевірка','Check','c','chk',w=36,f=
  'IF(OR(@state<>"",AND(@date="",@type="",N(@amount)=0)),"",'
  'IF(OR(N(@date)=0,@type="",N(@amount)=0),'+M('Вкажіть дату, тип і суму','Enter date, type and amount')+','
  'IF(@date>RepDate,'+M('Дата в майбутньому','Date is in the future')+','
  'IF(AND(@type=trMove,OR(COUNTIF(Acc.name,@from)=0,COUNTIF(Acc.name,@to)=0,@from=@to)),'+M('Вкажіть два різні рахунки','Enter two different accounts')+','
  'IF(AND(@type=trOwnOut,OR(COUNTIF(Acc.name,@from)=0,@to<>"")),'+M('Заповніть лише рахунок «З»','Fill in only the From account')+','
  'IF(AND(OR(@type=trOwnIn,@type=trLoan),OR(COUNTIF(Acc.name,@to)=0,@from<>"")),'+M('Заповніть лише рахунок «На»','Fill in only the To account')+',""))))))'),
 C('eff','Враховано','Counted','h','m',f='IF(OR(N(@date)=0,@state<>"",@chk<>""),0,N(@amount))'),
])
TABLES['Res'] = dict(sheet='TRANSFERS', prefix=None, rows=40, cols=[
 C('date','Дата','Date',fmt='d',w=12,dv='date'),
 C('name','Назва резерву','Reserve name',w=26),
 C('type','Тип резерву','Reserve type',w=14,dv='lstResType'),
 C('amount','Сума','Amount',fmt='m',dv='num',sub=True),
 C('state','Стан операції','Record state',w=14,dv='stCancel'),
 C('note','Коментар','Comment',w=26),
 C('eff','Враховано','Counted','c','m',f='IF(OR(N(@date)=0,N(@date)>RepDate,@state<>""),0,N(@amount))',sub=True),
])
TABLES['Cli'] = dict(sheet='CLIENTS', prefix=None, rows=200, cols=[
 C('name','Клієнт','Client',w=26),
 C('contact','Контакт','Contact',w=20),
 C('cnt','Кількість замовлень','Orders','c','n',f='IF(@name="","",SUMIFS(Inc.hCnt,Inc.client,@name))',sub=True),
 C('sum','Нарахована сума','Amount billed','c','m',f='IF(@name="","",SUMIFS(Inc.hRev,Inc.client,@name))',sub=True),
 C('paid','Оплачено','Paid','c','m',f='IF(@name="","",SUMIFS(Inc.paid,Inc.client,@name))',sub=True),
 C('rest','Залишок заборгованості','Outstanding debt','c','m',w=15,f='IF(@name="","",SUMIFS(Inc.rest,Inc.client,@name))',sub=True),
 C('liab','Аванси та повернення','Advances and refunds','c','m',w=14,f='IF(@name="","",SUMIFS(Inc.hLiab,Inc.client,@name))',sub=True),
 C('last','Останній візит','Last visit','c','d',w=12,f='IF(N(@cnt)=0,"",_xlfn.MAXIFS(Inc.date,Inc.client,@name,Inc.hCnt,1))'),
 C('next','Наступний візит','Next visit',fmt='d',w=12,dv='date'),
 C('note','Коментар','Comment',w=30),
])
TABLES['Bud'] = dict(sheet='PLAN', prefix=None, rows=30, cols=[
 C('cat','Категорія витрат','Expense category',w=26,dv='lstExpCat'),
 C('amount','Бюджет на місяць','Monthly budget',fmt='m',dv='>=0'),
 C('from','Діє з місяця','From month',fmt='d',w=12,dv='date'),
 C('to','Діє до місяця','To month',fmt='d',w=12,dv='date'),
 C('hTo','Кінець дії','Ends on','h','d',f='IF(@cat="",0,IF(N(@to)=0,2958465,@to))'),
])
TABLES['Acc'] = dict(sheet='SETTINGS', prefix=None, rows=8, cols=[
 C('name','Рахунок','Account',w=20),
 C('type','Тип рахунку','Account type',w=15,dv='lstAccType'),
 C('open','Початковий залишок','Opening balance',fmt='m',w=15,dv='num'),
 C('bal','Поточний залишок','Current balance','c','m',w=15,f='IF(@name="",0,ROUND(N(@open)'
  '+SUMIFS(Inc.hCash,Inc.acc,@name,Inc.pdate,">="&StartDate)+SUMIFS(Pay.eff,Pay.acc,@name,Pay.kind,"S",Pay.date,">="&StartDate)'
  '-SUMIFS(Exp.hCash,Exp.acc,@name,Exp.pdate,">="&StartDate)-SUMIFS(Pay.eff,Pay.acc,@name,Pay.kind,"E",Pay.date,">="&StartDate)'
  '-SUMIFS(Obl.hCash,Obl.acc,@name,Obl.pdate,">="&StartDate)-SUMIFS(Pay.eff,Pay.acc,@name,Pay.kind,"O",Pay.date,">="&StartDate)'
  '+SUMIFS(Tr.eff,Tr.to,@name,Tr.date,">="&StartDate)-SUMIFS(Tr.eff,Tr.from,@name,Tr.date,">="&StartDate),2))'),
])
TABLES['IncCat'] = dict(sheet='SETTINGS', prefix=None, rows=15, cols=[C('name','Категорії доходів','Income categories',w=22)])
TABLES['SrvType'] = dict(sheet='SETTINGS', prefix=None, rows=15, cols=[C('name','Типи послуг','Service types',w=18)])
TABLES['ExpCat'] = dict(sheet='SETTINGS', prefix=None, rows=30, cols=[C('name','Категорії витрат','Expense categories',w=26),
 C('sum','Витрати за рік','Expenses this year','c','m',w=14,f='IF(@name="",0,SUMIFS(Exp.hExp,Exp.cat,@name,Exp.date,">="&YearFrom,Exp.date,"<="&YearTo)+SUMIFS(Obl.hExp,Obl.cat,@name,Obl.due,">="&YearFrom,Obl.due,"<="&YearTo))'),
 C('hKey','Ключ рейтингу','Rank key','h','n',f='IF(@sum>0,@sum+ROW()/10000000,0)')])
TABLES['Meth'] = dict(sheet='SETTINGS', prefix=None, rows=10, cols=[C('name','Способи оплати','Payment methods',w=18)])

# ---- reusable aggregate expressions (a, b are Excel expressions for dates) ----
def rng(col,a,b): return f'{col},">="&{a},{col},"<="&{b}'
def cash_rng(col,a,b): return f'{col},">="&MAX({a},StartDate),{col},"<="&{b}'
def REV(a,b): return f'SUMIFS(Inc.hRev,{rng("Inc.date",a,b)})'
def RECEIPTS(a,b): return f'(SUMIFS(Inc.hCash,{cash_rng("Inc.pdate",a,b)})+SUMIFS(Pay.eff,Pay.kind,"S",{cash_rng("Pay.date",a,b)}))'
def EXPACC(a,b): return f'(SUMIFS(Exp.hExp,{rng("Exp.date",a,b)})+SUMIFS(Obl.hExp,{rng("Obl.due",a,b)}))'
def EXPCASH(a,b): return f'(SUMIFS(Exp.hCash,{cash_rng("Exp.pdate",a,b)})+SUMIFS(Pay.eff,Pay.kind,"E",{cash_rng("Pay.date",a,b)}))'
def OBLCASH(a,b): return f'(SUMIFS(Obl.hCash,{cash_rng("Obl.pdate",a,b)})+SUMIFS(Pay.eff,Pay.kind,"O",{cash_rng("Pay.date",a,b)}))'
def TR(types,a,b): return '('+'+'.join(f'SUMIFS(Tr.eff,Tr.type,{t},{cash_rng("Tr.date",a,b)})' for t in types)+')'
def TAX(a,b): return f'(TaxRate*IF(TaxBase=tbRev,SUMIFS(Inc.hRev,{cash_rng("Inc.date",a,b)}),{RECEIPTS(a,b)}))'
def VIRT(D, flt=''):
    """Repeats of recurring obligations (rows not created yet) falling due after the last row and up to D."""
    return (f'SUMPRODUCT(Obl.hVAmt*(Obl.hDue<={D}){flt}*(Obl.hW*INT(({D}-Obl.hDue)/7)+(1-Obl.hW)*INT((YEAR({D})*12+MONTH({D})-Obl.hYM'
            f'-(DAY({D})<Obl.hDay)*({D}<EOMONTH({D},0)))/Obl.hStep)))')
