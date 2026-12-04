const { chromium } = require('playwright'); const fs=require('fs');
const OUT=process.argv[2], S=process.argv[3];
const G='#e0bf82', CR='#fffaf2';
const C={coat:'#d9b06a',dor:'#f6ead7',int:'#e3c4a2',ven:'#dfa39d',bed:'#b8434f'};
const L=(x1,y1,tx,ty,t,col=CR)=>`<path d="M${x1} ${y1} L${tx-40} ${ty} L${tx-14} ${ty}" fill="none" stroke="${G}" stroke-width="3"/><circle cx="${x1}" cy="${y1}" r="8" fill="${G}"/><text x="${tx}" y="${ty+19}" fill="${col}" font-family="Cormorant Garamond" font-weight="700" font-size="58">${t}</text>`;
const X=20, W=540, TX=640;
const rot=(px,py,x,y,a)=>{const r=a*Math.PI/180,dx=x-px,dy=y-py;return [px+dx*Math.cos(r)-dy*Math.sin(r),py+dx*Math.sin(r)+dy*Math.cos(r)]};
function diagram(o={}){
 const h={coat:80,dor:72,int:170,ven:62,bed:185};
 const y={}; let cur=o.peel?170:20;
 if(o.coat){y.coat=cur;cur+=h.coat}
 y.dor=cur;cur+=h.dor; y.int=cur;cur+=h.int; y.ven=cur;cur+=h.ven; y.bed=cur;
 const H=y.bed+h.bed+(o.spot?90:10);
 let g='',lab='';
 g+=`<rect x="${X}" y="${y.bed}" width="${W}" height="${h.bed}" rx="16" fill="${C.bed}"/>`;
 g+=`<path d="M${X+30} ${y.bed+100} q40 -32 80 0 t80 0 t80 0 t80 0 t80 0 t80 0" fill="none" stroke="#8e2a35" stroke-width="6"/>`;
 if(o.spot) g+=`<ellipse cx="${X+W/2}" cy="${y.bed+10}" rx="170" ry="80" fill="url(#rg)"/>`;
 g+=`<rect x="${X}" y="${y.ven}" width="${W}" height="${h.ven}" fill="${C.ven}"/>`;
 g+=`<rect x="${X}" y="${y.int}" width="${W}" height="${h.int}" fill="${C.int}"/>`;
 if(o.peel){
  const px=X+200, len=330, a=-26;
  g+=`<rect x="${X}" y="${y.dor}" width="${px-X}" height="${h.dor}" fill="${C.dor}"/>`;
  g+=`<rect x="${X}" y="${y.coat}" width="${px-X}" height="${h.coat}" fill="${C.coat}"/>`;
  let rough=`M${px} ${y.int}`; for(let x=px;x<X+W;x+=26) rough+=` L${x+13} ${y.int+5} L${x+26} ${y.int}`;
  g+=`<path d="${rough}" fill="none" stroke="#b08664" stroke-width="3"/>`;
  g+=`<g transform="rotate(${a} ${px} ${y.int})"><rect x="${px}" y="${y.dor}" width="${len}" height="${h.dor}" fill="${C.dor}"/><rect x="${px}" y="${y.coat}" width="${len}" height="${h.coat}" fill="${C.coat}"/></g>`;
  const c=rot(px,y.int,px+len-40,y.coat+h.coat/2,a), d=rot(px,y.int,px+len-40,y.dor+h.dor/2,a);
  lab+=L(c[0],c[1],TX,40,'Покриття','#e9c98a')+L(d[0],d[1],TX,140,'Шар нігтя');
  lab+=L(X+W-40,y.int+6,TX,y.int+60,'Без захисту');
 } else {
  g+=`<rect x="${X}" y="${y.dor}" width="${W}" height="${h.dor}" fill="${C.dor}"/>`;
  if(o.coat) g+=`<rect x="${X}" y="${y.coat}" width="${W}" height="${h.coat}" fill="${C.coat}"/>`;
  if(o.glow) g+=`<rect x="${X-7}" y="${y.dor-7}" width="${W+14}" height="${h.dor+14}" fill="none" stroke="${CR}" stroke-width="5" rx="8"/>`;
 }
 if(o.notch){const cx=X+W/2; g+=`<path d="M${cx-120} ${y.dor-1} Q${cx} ${y.dor+120} ${cx+120} ${y.dor-1} Z" fill="#0f1115"/>`;
  lab+=`<line x1="${cx}" y1="${y.bed+30}" x2="${cx}" y2="${H-55}" stroke="${G}" stroke-width="3"/><circle cx="${cx}" cy="${y.bed+30}" r="8" fill="${G}"/><text x="${cx}" y="${H-5}" text-anchor="middle" fill="#ff8a95" font-family="Cormorant Garamond" font-weight="700" font-size="60">червона пляма</text>`;}
 const mid={coat:h.coat/2,dor:h.dor/2,int:h.int/2,ven:h.ven/2,bed:h.bed/2};
 for(const [k,t,col] of (o.labels||[])) lab+=L(X+W-30,y[k]+mid[k],TX,y[k]+mid[k]+(o.spread?.[k]||0),t,col);
 return `<svg width="1000" height="${H}" viewBox="0 0 1000 ${H}"><defs><radialGradient id="rg"><stop offset="0" stop-color="#ff4d5e" stop-opacity=".95"/><stop offset="1" stop-color="#ff4d5e" stop-opacity="0"/></radialGradient></defs>${g}${lab}</svg>`;
}
const slides=[
 {photo:1,html:`<div class="k">пояснюю на схемах</div><div class="T">Звідки береться<br>червона пляма?</div><div class="d"><i></i></div><div class="big">гортай →</div>`},
 {html:`<div class="T2">Ніготь —<br>це 3 шари</div><div class="d"><i></i></div><div class="dia">${diagram({labels:[['dor','Дорсальний'],['int','Проміжний'],['ven','Вентральний'],['bed','Ложе']],spread:{dor:-25,ven:20,bed:30}})}</div>`},
 {html:`<div class="T2">Дорсальний шар —<br>захист нігтя</div><div class="d"><i></i></div><div class="dia">${diagram({coat:1,glow:1,labels:[['coat','Покриття','#e9c98a'],['dor','Дорсальний']],spread:{coat:-30,dor:30}})}</div><div class="big">З ним зчіплюється покриття</div>`},
 {html:`<div class="T2">Його спиляли —</div><div class="d"><i></i></div><div class="dia">${diagram({notch:1,spot:1,labels:[['dor','Дорсальний']]})}</div><div class="big">Ніготь тоншає.<br>Покриття тримається гірше</div>`},
 {html:`<div class="k">майстрам</div><div class="T2">Як не спиляти</div><div class="d"><i></i></div>
  <div class="rules"><div><span>01</span>Максимальні оберти</div><div><span>02</span>Не стій на одному місці</div><div><span>03</span>Фреза не лиса</div><div><span>04</span>Контроль тиску</div></div>`},
 {html:`<div class="k">клієнткам</div><div class="T2">Не здирай покриття</div><div class="d"><i></i></div><div class="dia">${diagram({coat:1,peel:1})}</div><div class="big">Воно відірветься<br>разом з шаром нігтя</div>`},
 {end:1,html:`<img class="lg" src="file://${OUT}/logo-km.png"><div class="T2" style="margin-top:50px">Знімати<br>акуратно —<br>цьому навчу</div><div class="d"><i></i></div>
  <div class="big">Курс <span style="color:${G}">«Старт без страху»</span></div><div class="ctas"><div>📌 Збережи</div><div>✍️ Анкета — у шапці профілю</div></div>`},
];
const css=`*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;background:radial-gradient(ellipse at 50% 0%,#1d1a16 0%,#0d0f13 60%);overflow:hidden;position:relative;color:${CR};font-family:'Montserrat'}
.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.pg{position:absolute;left:0;right:0;bottom:0;height:55%;background:linear-gradient(to bottom,rgba(13,15,19,0),rgba(13,15,19,.75) 45%,#0d0f13)}
.ring{position:absolute;left:395px;top:500px;width:300px;height:300px;border:5px solid ${G};border-radius:50%;box-shadow:0 0 30px rgba(224,191,130,.5)}
.wrap{position:absolute;left:50px;right:50px;top:40px;bottom:100px;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center}
.wrap.bot{top:auto;bottom:110px;justify-content:flex-end}
.k{font-size:28px;letter-spacing:.4em;color:#e9c98a;text-transform:uppercase;margin-bottom:18px}
.T{font-family:'Cormorant Garamond';font-weight:700;font-size:100px;line-height:1;text-transform:uppercase;text-shadow:0 3px 20px rgba(0,0,0,.6)}
.T2{font-family:'Cormorant Garamond';font-weight:700;font-size:84px;line-height:1.02;text-transform:uppercase}
.d{display:flex;align-items:center;justify-content:center;gap:16px;width:300px;margin:30px auto}
.d:before,.d:after{content:"";flex:1;height:2px;background:${G}}.d i{width:12px;height:12px;background:${G};transform:rotate(45deg)}
.big{font-family:'Cormorant Garamond';font-weight:700;font-size:58px;line-height:1.12;color:#f4ecdf;margin-top:24px}
.dia{margin-top:20px}
.rules{display:flex;flex-direction:column;gap:28px;margin-top:20px;width:900px;text-align:left}
.rules div{display:flex;align-items:center;gap:34px;font-family:'Cormorant Garamond';font-weight:700;font-size:64px;line-height:1.05;padding:34px 40px;border:2px solid rgba(224,191,130,.6);border-radius:22px;background:rgba(224,191,130,.06)}
.rules span{font-family:'Montserrat';font-size:36px;color:${G};flex:none}
.lg{width:280px;margin-top:80px}.ctas{margin-top:60px;display:flex;flex-direction:column;gap:24px}
.ctas div{font-size:40px;padding:24px 50px;border:2px solid rgba(224,191,130,.7);border-radius:60px}
.n{position:absolute;bottom:42px;left:0;right:0;text-align:center;font-size:24px;letter-spacing:.3em;color:${G}}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [i,s] of slides.entries()){
 const body=s.photo?`<img class="ph" src="file://${OUT}/foto-plyama.jpg"><div class="ring"></div><div class="pg"></div><div class="wrap bot">${s.html}</div>`:`<div class="wrap">${s.html}</div>`;
 const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Montserrat:wght@500;600&display=swap" rel="stylesheet"><style>${css}</style></head><body>${body}<div class="n">${i+1} / ${slides.length}${i<slides.length-1?'  →':''}</div></body></html>`;
 fs.writeFileSync(S+'/_b2.html',html);await p.goto('file://'+S+'/_b2.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:`${OUT}/${i+1}.jpg`,type:'jpeg',quality:94});}
await b.close();})();
