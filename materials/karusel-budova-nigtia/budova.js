const { chromium } = require('playwright'); const fs=require('fs');
const OUT=process.argv[2], S=process.argv[3];
const G='#e0bf82', CR='#fffaf2';
const lbl=(x1,y1,x2,y2,tx,ty,t,anchor='start')=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${G}" stroke-width="2"/><circle cx="${x1}" cy="${y1}" r="6" fill="${G}"/><text x="${tx}" y="${ty}" fill="${CR}" font-family="Montserrat" font-size="30" font-weight="500" text-anchor="${anchor}">${t}</text>`;
// top view nail
const topNail=(scale=1)=>`<svg width="${1000*scale}" height="${620*scale}" viewBox="-20 0 1020 620">
 <defs><linearGradient id="pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe9ec"/><stop offset=".55" stop-color="#f0b9bf"/><stop offset="1" stop-color="#e9a9b0"/></linearGradient>
 <linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8c1a4"/><stop offset="1" stop-color="#d9a985"/></linearGradient></defs>
 <path d="M325 620 L325 290 Q325 215 400 210 L580 210 Q655 215 655 290 L655 620 Z" fill="url(#sk)"/>
 <path d="M365 600 L365 190 Q365 70 490 70 Q615 70 615 190 L615 600 Z" fill="url(#pl)"/>
 <path d="M365 190 Q365 70 490 70 Q615 70 615 190 L615 215 Q490 160 365 215 Z" fill="#fff6ee" opacity=".95"/>
 <path d="M382 545 Q490 470 598 545 L598 600 L382 600 Z" fill="#fff3f0" opacity=".9"/>
 <path d="M365 600 Q490 520 615 600" fill="none" stroke="#c98c78" stroke-width="7"/>
 ${lbl(490,120,700,120,712,130,'Вільний край')}
 ${lbl(560,330,700,330,712,340,'Нігтьова пластина')}
 ${lbl(440,330,280,330,268,340,'Нігтьове ложе','end')}
 ${lbl(520,560,700,470,712,480,'Лунка')}
 ${lbl(400,590,280,580,268,590,'Кутикула','end')}
 ${lbl(345,400,280,470,268,480,'Бічний валик','end')}
</svg>`;
// cross section
const layers=(damaged=false,coat=false,peel=false)=>{
 const W=900,x0=40;
 let notch='';
 if(damaged) notch=`<path d="M420 ${coat?150:150} Q500 225 580 150 Z" fill="#0d0f13"/><ellipse cx="500" cy="300" rx="120" ry="40" fill="#e0505e" opacity=".55"/>`;
 return `<svg width="980" height="${coat||peel?470:440}" viewBox="0 0 980 ${coat||peel?470:440}">
 ${coat?`<rect x="${x0}" y="105" width="${W}" height="45" rx="8" fill="${G}" opacity=".85"/>`:''}
 ${peel?`<path d="M${x0} 105 L520 105 Q640 60 760 -10 L800 20 Q680 95 560 150 L${x0} 150 Z" fill="${G}" opacity=".85"/><path d="M520 150 Q640 105 760 35 L790 52 Q670 125 560 172 Z" fill="#f6ead7"/>`:''}
 <rect x="${x0}" y="150" width="${W}" height="36" fill="#f6ead7"/>
 <rect x="${x0}" y="186" width="${W}" height="80" fill="#e6c7a6"/>
 <rect x="${x0}" y="266" width="${W}" height="30" fill="#e3a9a3"/>
 <rect x="${x0}" y="296" width="${W}" height="110" fill="#c9545f"/>
 <path d="M80 360 q40 -30 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" fill="none" stroke="#9e2f3b" stroke-width="5"/>
 ${damaged?`<path d="M420 150 Q500 240 580 150 Z" fill="#0d0f13"/><path d="M430 186 Q500 232 570 186" fill="none" stroke="#e0505e" stroke-width="8" opacity=".9"/>`:''}
 ${peel?`<path d="M520 150 L${x0+W} 150 L${x0+W} 162 Q700 175 560 160 Z" fill="#0d0f13" opacity=".0"/>`:''}
</svg>`};
const peelSvg=`<svg width="1000" height="560" viewBox="0 0 1000 560">
 <defs><radialGradient id="rg"><stop offset="0" stop-color="#ff5a6a" stop-opacity=".75"/><stop offset="1" stop-color="#ff5a6a" stop-opacity="0"/></radialGradient></defs>
 <rect x="40" y="380" width="920" height="120" fill="#c9545f"/>
 <path d="M80 450 q40 -30 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" fill="none" stroke="#9e2f3b" stroke-width="5"/>
 <ellipse cx="720" cy="370" rx="200" ry="55" fill="url(#rg)"/>
 <rect x="40" y="350" width="920" height="30" fill="#e3a9a3"/>
 <rect x="40" y="270" width="920" height="80" fill="#e6c7a6"/>
 <path d="M470 270 l40 3 l40 -3 l40 4 l40 -4 l40 3 l40 -2 l40 4 l40 -4 l40 3 l40 -3 l40 3 L960 270" fill="none" stroke="#c9a585" stroke-width="3"/>
 <rect x="40" y="234" width="430" height="36" fill="#f6ead7"/>
 <rect x="40" y="190" width="430" height="44" fill="${G}"/>
 <g transform="rotate(-24 470 270)"><rect x="470" y="234" width="430" height="36" fill="#f6ead7"/><rect x="470" y="190" width="430" height="44" fill="${G}"/></g>
 <text x="60" y="221" fill="#2b241e" font-family="Montserrat" font-size="24" font-weight="600">ПОКРИТТЯ</text>
 <text x="60" y="260" fill="#6b5640" font-family="Montserrat" font-size="22" font-weight="600">ВЕРХНІЙ ШАР НІГТЯ</text>
 <g transform="rotate(-24 470 270)"><text x="560" y="221" fill="#2b241e" font-family="Montserrat" font-size="24" font-weight="600">ПОКРИТТЯ</text><text x="560" y="260" fill="#6b5640" font-family="Montserrat" font-size="22" font-weight="600">ВЕРХНІЙ ШАР НІГТЯ</text></g>
 <line x1="760" y1="275" x2="760" y2="540" stroke="${G}" stroke-width="2"/><circle cx="760" cy="275" r="6" fill="${G}"/><text x="740" y="548" fill="${CR}" font-family="Montserrat" font-size="28" font-weight="500" text-anchor="end">Ніготь без захисного шару</text>
</svg>`;
const layerLegend=`<div class="leg">
 <div><i style="background:#f6ead7"></i><b>Дорсальний</b> — верхній, найщільніший. Захищає ніготь. З ним відбувається зчеплення покриття</div>
 <div><i style="background:#e6c7a6"></i><b>Проміжний</b> — найтовщий шар пластини</div>
 <div><i style="background:#e3a9a3"></i><b>Вентральний</b> — нижній, з'єднаний з нігтьовим ложем</div>
 <div><i style="background:#c9545f"></i><b>Нігтьове ложе</b> — з капілярами, тому рожеве</div></div>`;
const slides=[
 {cover:1,html:`<div class="k">розбираємо</div><div class="T">Звідки береться<br>червона пляма?</div><div class="d"><i></i></div><div class="sub">Будова нігтя та шари пластини — на схемах</div><div class="dia" style="margin-top:40px">${topNail(.9)}</div>`},
 {html:`<div class="k">крок 1</div><div class="T2">Будова нігтя</div><div class="d"><i></i></div><div class="dia">${topNail(1)}</div><div class="txt">Пластина прозора — рожевий колір їй дає нігтьове ложе під нею</div>`},
 {html:`<div class="k">крок 2</div><div class="T2">Шари нігтьової пластини</div><div class="d"><i></i></div><div class="dia">${layers()}</div>${layerLegend}`},
 {html:`<div class="k">крок 3</div><div class="T2">Здоровий / пошкоджений</div><div class="d"><i></i></div>
  <div class="cmp"><div class="lab">Здоровий ніготь</div>${layers().replace('height="440"','height="330"').replace('viewBox="0 0 980 440"','viewBox="0 100 980 330"')}
  <div class="lab">Спиляний дорсальний шар</div>${layers(true).replace('height="440"','height="330"').replace('viewBox="0 0 980 440"','viewBox="0 100 980 330"')}</div>
  <div class="txt">Пластина стоншується → крізь неї просвічує ложе → <span class="red">червона пляма</span>.<br>Зчеплення гірше — покриття тримається гірше</div>`},
 {html:`<div class="k">майстрам</div><div class="T2">Як не пошкодити<br>дорсальний шар</div><div class="d"><i></i></div>
  <div class="rules"><div><span>01</span>Знімай матеріал на максимальних обертах</div><div><span>02</span>Не затримуйся на одному місці</div><div><span>03</span>Фреза не повинна бути лисою</div><div><span>04</span>Контролюй тиск</div></div>`},
 {html:`<div class="k">клієнткам</div><div class="T2">Не здирай покриття<br>самостійно</div><div class="d"><i></i></div><div class="dia" style="margin-top:10px">${peelSvg}</div>
  <div class="txt">Покриття відірветься <b>разом</b> з верхнім захисним шаром — і ніготь буде пошкоджений.<br><b>Краще прийти до майстра на акуратне зняття 🤍</b></div>`},
 {end:1,html:`<img class="lg" src="file://${OUT}/logo-km.png"><div class="T2" style="margin-top:40px">Знімати акуратно —<br>цьому можна навчитись</div><div class="d"><i></i></div>
  <div class="sub">Вчу на курсі <b>«Старт без страху»</b></div><div class="ctas"><div>📌 Збережи, щоб не загубити</div><div>✍️ Анкета передзапису — у шапці профілю</div></div>`},
];
const css=`*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;background:radial-gradient(ellipse at 50% 0%,#1d1a16 0%,#0d0f13 60%);overflow:hidden;position:relative;color:${CR};font-family:'Montserrat'}
.wrap{position:absolute;left:50px;right:50px;top:90px;text-align:center;display:flex;flex-direction:column;align-items:center}
.k{font-size:24px;letter-spacing:.42em;color:#e9c98a;text-transform:uppercase}
.T{font-family:'Cormorant Garamond';font-weight:700;font-size:96px;line-height:1.02;text-transform:uppercase;margin-top:22px}
.T2{font-family:'Cormorant Garamond';font-weight:700;font-size:72px;line-height:1.04;text-transform:uppercase;margin-top:18px}
.d{display:flex;align-items:center;justify-content:center;gap:16px;width:300px;margin:26px auto}
.d:before,.d:after{content:"";flex:1;height:2px;background:${G}}.d i{width:11px;height:11px;background:${G};transform:rotate(45deg)}
.sub{font-family:'Cormorant Garamond';font-style:italic;font-weight:600;font-size:48px;color:#f4ecdf}
.txt{font-family:'Cormorant Garamond';font-weight:600;font-size:44px;line-height:1.22;color:#f4ecdf;margin-top:20px;max-width:900px}
.txt b{color:${G}}.red{color:#ef7a85}
.leg{text-align:left;margin-top:10px;display:flex;flex-direction:column;gap:26px;max-width:960px;margin-top:30px}
.leg div{font-size:33px;line-height:1.35;color:#e8e0d4;padding-left:58px;position:relative}.leg i{position:absolute;left:0;top:6px;width:38px;height:28px;border-radius:5px}
.leg b{color:${CR};font-weight:600}
.cmp{display:flex;flex-direction:column;align-items:center}.lab{font-size:26px;letter-spacing:.3em;text-transform:uppercase;color:#e9c98a;margin:6px 0 -6px}
.rules{display:flex;flex-direction:column;gap:26px;margin-top:30px;width:880px;text-align:left}
.rules div{display:flex;align-items:center;gap:30px;font-family:'Cormorant Garamond';font-weight:600;font-size:52px;line-height:1.1;padding:28px 34px;border:1.5px solid rgba(224,191,130,.6);border-radius:20px;background:rgba(224,191,130,.06)}
.rules span{font-family:'Montserrat';font-size:30px;color:${G};flex:none}
.lg{width:240px;margin-top:120px}.ctas{margin-top:60px;display:flex;flex-direction:column;gap:22px}
.ctas div{font-size:32px;padding:22px 40px;border:1.5px solid rgba(224,191,130,.7);border-radius:50px}
.n{position:absolute;bottom:42px;left:0;right:0;text-align:center;font-size:20px;letter-spacing:.3em;color:${G}}
.h{position:absolute;top:40px;left:0;right:0;text-align:center;font-size:20px;letter-spacing:.35em;color:rgba(255,250,242,.6)}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [i,s] of slides.entries()){
 const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Montserrat:wght@500;600&display=swap" rel="stylesheet"><style>${css}</style></head><body>
 ${s.end?'':'<div class="h">@MORUGA_NAILART</div>'}<div class="wrap">${s.html}</div><div class="n">${i+1} / ${slides.length}${i<slides.length-1?'  →':''}</div></body></html>`;
 fs.writeFileSync(S+'/_b.html',html);await p.goto('file://'+S+'/_b.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:`${OUT}/${i+1}.jpg`,type:'jpeg',quality:94});}
await b.close();})();
