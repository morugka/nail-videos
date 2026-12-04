const { chromium } = require('playwright'); const fs=require('fs');
const OUT=process.argv[2], S=process.argv[3];
const W=['Пн','Вт','Ср','Чт','Пт','Сб','Нд'];
const raw=`05|5|11:00,13:00,15:00
07|0|14:00,16:00,18:00
08|1|10:00,15:00,17:00
09|2|13:00,15:00,17:00
10|3|10:00,14:00,16:00,18:00
12|5|13:00,15:00
14|0|10:00,12:00,14:00,16:00,18:00
15|1|10:00,12:00,14:00,16:00,18:00
16|2|10:00,12:00
17|3|10:00,12:00,14:00,16:00,18:00
18|4|10:00,12:00,14:00,16:00,18:00
19|5|13:00,15:00
21|0|11:00,13:00,15:00,17:00
22|1|18:00
23|2|10:00,12:00,14:00,16:00,18:00
24|3|10:00,12:00
25|4|off
26|5|11:00,13:00,15:00
28|0|13:00,15:00,17:00`.split('\n').map(l=>{const [d,w,t]=l.split('|');return {d,w:W[w],t:t==='off'?null:t.split(',')}});
const pages=[raw.slice(0,9),raw.slice(9)];
const css=`*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 0%,#1d1a16 0%,#0d0f13 55%);overflow:hidden;position:relative;color:#fffaf2;font-family:'Montserrat'}
.logo{position:absolute;top:215px;left:50%;transform:translateX(-50%);width:170px}
.head{position:absolute;top:400px;left:0;right:0;text-align:center}
.k{font-size:24px;letter-spacing:.42em;color:#e9c98a;text-transform:uppercase}
.t{font-family:'Cormorant Garamond';font-weight:700;font-size:84px;line-height:1;text-transform:uppercase;margin-top:16px}
.d{display:flex;align-items:center;justify-content:center;gap:16px;width:300px;margin:26px auto 0}
.d:before,.d:after{content:"";flex:1;height:2px;background:#e0bf82}.d i{width:11px;height:11px;background:#e0bf82;transform:rotate(45deg)}
.list{position:absolute;left:60px;right:60px;top:625px}
.row{display:flex;align-items:center;gap:22px;padding:14px 0;border-bottom:1px solid rgba(224,191,130,.22)}
.date{flex:none;width:200px;display:flex;align-items:baseline;gap:14px}
.date b{font-family:'Cormorant Garamond';font-weight:700;font-size:58px;line-height:1}
.date span{font-size:24px;letter-spacing:.12em;color:#e9c98a;text-transform:uppercase}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.c{border:1.5px solid rgba(224,191,130,.75);border-radius:40px;padding:9px 0;width:136px;text-align:center;font-size:28px;font-weight:500;color:#fffaf2;background:rgba(224,191,130,.07)}
.off{font-family:'Cormorant Garamond';font-style:italic;font-size:40px;color:rgba(244,236,223,.55)}
.foot{position:absolute;left:0;right:0;bottom:330px;text-align:center;font-family:'Cormorant Garamond';font-style:italic;font-weight:600;font-size:46px;color:#f4ecdf}
.pg{position:absolute;left:0;right:0;bottom:285px;text-align:center;font-size:20px;letter-spacing:.3em;color:#e0bf82}.L .bgimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.L .card{position:absolute;left:45px;right:45px;top:215px;bottom:250px;background:rgba(255,250,243,.84);backdrop-filter:blur(6px);border:2px solid rgba(190,150,90,.55);border-radius:28px;box-shadow:0 20px 60px rgba(120,90,50,.18)}.L{color:#2b241e}.L .logo{top:245px;filter:brightness(.78) saturate(1.2)}.L .head{top:415px}.L .k{color:#a67c3d}.L .t{color:#2b241e}.L .d:before,.L .d:after,.L .d i{background:#b8914f}.L .row{border-bottom:1px solid rgba(166,124,61,.28)}.L .list{left:85px;right:85px}.L .date{width:190px}.L .date b{font-size:54px;color:#2b241e}.L .date span{color:#a67c3d}.L .c{width:128px;font-size:27px;color:#2b241e;border-color:rgba(166,124,61,.8);background:rgba(255,255,255,.55)}.L .foot{color:#2b241e;bottom:330px}.L .pg{color:#a67c3d;bottom:290px}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [i,rows] of pages.entries()){
 const list=rows.map(r=>`<div class="row"><div class="date"><b>${r.d}.12</b><span>${r.w}</span></div>${r.t?`<div class="chips">${r.t.map(x=>`<div class="c">${x}</div>`).join('')}</div>`:`<div class="off">вихідний ✨</div>`}</div>`).join('');
 const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,700;1,600&family=Montserrat:wght@500&display=swap" rel="stylesheet"><style>${css}</style></head><body class="${i===0?'L':''}">${i===0?`<img class="bgimg" src="file://${OUT}/fon-1.jpg"><div class="card"></div>`:''}
 <img class="logo" src="file://${OUT}/logo-km.png">
 <div class="head"><div class="k">вільні віконця перед новим роком</div><div class="t">Грудень${i?' · частина 2':''}</div><div class="d"><i></i></div></div>
 <div class="list">${list}</div>
 <div class="foot">${i?'Обирай час і пиши в директ 🤍':'Далі — ще дати →'}</div><div class="pg">${i+1} / 2</div></body></html>`;
 fs.writeFileSync(S+'/_k.html',html);await p.goto('file://'+S+'/_k.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:`${OUT}/kalendar-${i+1}.jpg`,type:'jpeg',quality:94});}
await b.close();})();
