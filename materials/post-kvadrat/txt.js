const { chromium } = require('playwright'); const fs=require('fs'); const D=process.argv[2]; const O=D+'/png';
const G='#d9b77a';
const T={
'tekst-1-oblozhka':['ЯК ПЕРЕВІРИТИ','СВІЙ КВАДРАТ','3 ознаки якісної роботи'],
'tekst-2-paraleli':['ОЗНАКА 01','ПАРАЛЕЛІ','Бокові лінії не звужуються<br>і не розширюються до краю'],
'tekst-3-rebra':['ОЗНАКА 02','РЕБРА ЖОРСТКОСТІ','Подивись на ніготь з торця — арка рівна.<br>Саме вона береже від зламів'],
'tekst-4-kut':['ОЗНАКА 03','КУТ 90°','Край рівний, кути чіткі —<br>охайно з будь-якого боку'],
'tekst-5-final':['ХОЧЕШ ТАКИЙ','КВАДРАТ?','Пиши в директ — підберемо віконце']};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [k,[a,c,s]] of Object.entries(T)){
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Montserrat:wght@400;500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0}html,body{background:transparent}body{width:1080px;height:1350px;position:relative}
.w{position:absolute;left:40px;right:40px;top:70px;text-align:center;text-shadow:0 2px 14px rgba(0,0,0,.55)}
.a,.c{font-family:'Cormorant Garamond';font-weight:500;font-size:84px;line-height:1.05;letter-spacing:.04em;font-variant-numeric:lining-nums;font-feature-settings:"lnum"}
.a{color:#f6f1e8}.c{color:${G}}
.d{display:flex;align-items:center;justify-content:center;gap:14px;width:300px;margin:26px auto 22px}.d:before,.d:after{content:"";flex:1;height:1.5px;background:${G}}.d i{width:9px;height:9px;background:${G};transform:rotate(45deg)}
.s{font-family:Montserrat;font-weight:500;font-size:27px;letter-spacing:.22em;line-height:1.6;text-transform:uppercase;color:#f6f1e8}
</style></head><body><div class="w"><div class="a">${a}</div><div class="c">${c}</div><div class="d"><i></i></div><div class="s">${s}</div></div></body></html>`;
const f=O+'/_t.html';fs.writeFileSync(f,html);await p.goto('file://'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:`${O}/${k}.png`,omitBackground:true});fs.unlinkSync(f);}
// line overlays aligned to photos at full width 1080
const g=JSON.parse(fs.readFileSync(D+'/geom.json'));
const L={'liniyi-2-paraleli':['2',1600,2000],'liniyi-3-rebra':['3',1600,2000],'liniyi-4-kut':['4',1252,1564]};
for(const [k,[id,w,h]] of Object.entries(L)){
 const H=Math.round(1080*h/w);await p.setViewportSize({width:1080,height:H});
 const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&display=swap" rel="stylesheet"><style>*{margin:0}html,body{background:transparent}svg{display:block;width:1080px;height:${H}px}</style></head><body><svg viewBox="0 0 ${w} ${h}">${g[id]}</svg></body></html>`;
 const f=O+'/_l.html';fs.writeFileSync(f,html);await p.goto('file://'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:`${O}/${k}.png`,omitBackground:true});fs.unlinkSync(f);}
await b.close();})();
