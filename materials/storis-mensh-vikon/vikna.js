const { chromium } = require('playwright'); const fs=require('fs');
const U='/root/.claude/uploads/af997042-3343-5562-bf8c-49bc7361eac8/', OUT=process.argv[2], S=process.argv[3];
const slides=[
 {img:U+'82b55645-image.png',pos:'50% 30%',lg:'left:auto;right:70px;transform:none;top:240px',k:'важлива новина',t:'Робочих годин<br>і віконець<br>стане менше',s:'Частину часу тепер забирає навчання<br>і підготовка мого курсу 🤍'},
 {img:U+'c10070fb-image.jpg',pos:'50% 40%',st:'transform:translateY(-120px)',k:'запис відкритий',t:'Встигни зайняти<br>зручні віконця',s:'Пиши в директ або тисни на посилання ↓',space:1},
];
const css=`*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#0d0f13;overflow:hidden;position:relative}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.g{position:absolute;left:0;right:0;bottom:0;height:62%;background:linear-gradient(to bottom,rgba(13,15,19,0),rgba(13,15,19,.6) 35%,rgba(13,15,19,.92) 70%,#0d0f13)}
.top{position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(to bottom,rgba(13,15,19,.88),rgba(13,15,19,.55) 55%,rgba(13,15,19,0))}
.logo{position:absolute;top:230px;left:50%;transform:translateX(-50%);width:230px}
.tx{position:absolute;left:70px;right:70px;text-align:center;color:#fffaf2}
.k{font-family:'Montserrat';font-size:26px;letter-spacing:.42em;color:#e9c98a;text-transform:uppercase;margin-bottom:28px}
.t{font-family:'Cormorant Garamond';font-weight:700;font-size:92px;line-height:1.02;text-transform:uppercase;text-shadow:0 3px 20px rgba(0,0,0,.65)}
.d{display:flex;align-items:center;justify-content:center;gap:16px;width:320px;margin:34px auto}
.d:before,.d:after{content:"";flex:1;height:2px;background:#e0bf82}.d i{width:12px;height:12px;background:#e0bf82;transform:rotate(45deg)}
.s{font-family:'Cormorant Garamond';font-weight:600;font-style:italic;font-size:50px;line-height:1.18;color:#f4ecdf;text-shadow:0 2px 14px rgba(0,0,0,.7)}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [i,s] of slides.entries()){
 const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,700;1,600&family=Montserrat:wght@500&display=swap" rel="stylesheet"><style>${css}</style></head><body>
 <img class="bg" src="file://${s.img}" style="object-position:${s.pos};${s.st||''}"><div class="top"></div><div class="g"></div>
 <img class="logo" src="file://${OUT}/logo-km.png" style="${s.lg||''}">
 <div class="tx" style="bottom:${s.space?430:340}px"><div class="k">${s.k}</div><div class="t">${s.t}</div><div class="d"><i></i></div><div class="s">${s.s}</div></div></body></html>`;
 fs.writeFileSync(S+'/_v.html',html);await p.goto('file://'+S+'/_v.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:`${OUT}/storis-${i+1}.jpg`,type:'jpeg',quality:93});}
await b.close();})();
