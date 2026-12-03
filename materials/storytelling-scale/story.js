const { chromium } = require('playwright');
const U='/root/.claude/uploads/af997042-3343-5562-bf8c-49bc7361eac8/', S=process.argv[2], OUT=process.argv[3];
const slides=[
 {img:'/home/user/nail-videos/materials/storytelling-scale/oblozhka/foto-1-z-logo.jpg',pos:'50% 50%',noh:1,light:1,k:'історія',t:'Я ледь не пропустила,<br>як збулась моя мрія'},
 {img:U+'c63a3de4-image.jpg',pos:'50% 40%',t:'Клієнтки, записи,<br>втома, сто справ…',s:'Я так сховалась у буднях,'},
 {img:U+'6a4a73cd-image.jpg',pos:'50% 45%',t:'що навіть не помітила<br>головного'},
 {card:S+'/scale-band.jpg',t:'Я — у менторській<br>програмі THE SCALE 🤍',s:'від @kharchenko_tetianaa'},
 {img:U+'6dbbe235-image.jpg',pos:'50% 62%',t:'Роки практики й навчання —',s:'і тепер я вчуся ділитися цим з іншими'},
 {img:U+'8d814fd7-image.jpg',pos:'50% 55%',t:'Це перший крок.',s:'Маленький, але дуже важливий'},
 {img:U+'fa7b92c0-image.jpg',pos:'50% 45%',t:'Не знецінюй свої перемоги.<br>Навіть тихі.',s:'Зупинись. Поміть. Порадій 🤍'},
];
const css=`*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#0d0f13;overflow:hidden;position:relative;font-family:'Montserrat'}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:brightness(.97) saturate(1.04)}
.g{position:absolute;left:0;right:0;bottom:0;height:62%;background:linear-gradient(to bottom,rgba(13,15,19,0),rgba(13,15,19,.55) 38%,rgba(13,15,19,.9) 75%,#0d0f13)}
.face{position:absolute;left:400px;top:400px;width:480px;height:560px;background:radial-gradient(ellipse at center,rgba(255,236,220,.30),rgba(255,236,220,.12) 45%,transparent 72%);mix-blend-mode:screen}.g2{height:42%;background:linear-gradient(to bottom,rgba(13,15,19,0),rgba(13,15,19,.35) 45%,rgba(13,15,19,.6))}.tx{position:absolute;left:70px;right:70px;bottom:110px;text-align:center;color:#fffaf2}
.k{font-size:24px;letter-spacing:.4em;color:#e9c98a;text-transform:uppercase;margin-bottom:26px}
.t{font-family:'Cormorant Garamond';font-weight:700;font-size:72px;line-height:1.08;text-transform:uppercase;text-shadow:0 3px 18px rgba(0,0,0,.6)}
.d{display:flex;align-items:center;justify-content:center;gap:16px;width:300px;margin:30px auto}
.d:before,.d:after{content:"";flex:1;height:2px;background:#e0bf82}.d i{width:11px;height:11px;background:#e0bf82;transform:rotate(45deg)}
.s{font-family:'Cormorant Garamond';font-weight:600;font-style:italic;font-size:50px;line-height:1.15;color:#f4ecdf;text-shadow:0 2px 14px rgba(0,0,0,.7)}
.h{position:absolute;top:56px;left:0;right:0;text-align:center;font-size:22px;letter-spacing:.35em;color:rgba(255,250,242,.85);text-shadow:0 1px 8px rgba(0,0,0,.6)}
.n{position:absolute;bottom:44px;left:0;right:0;text-align:center;font-size:20px;letter-spacing:.3em;color:#e0bf82}
.card{position:absolute;top:230px;left:90px;right:90px;border:2px solid #e0bf82;padding:14px;border-radius:6px;box-shadow:0 20px 60px rgba(0,0,0,.6)}
.card img{width:100%;display:block;border-radius:2px}
.glow{position:absolute;inset:0;background:radial-gradient(circle at 50% 30%,rgba(224,191,130,.16),transparent 60%)}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [i,s] of slides.entries()){
 const media=s.card?`<div class="glow"></div><div class="card"><img src="file://${s.card}"></div>`:`<img class="bg" src="file://${s.img}" style="object-position:${s.pos}">${s.light?'<div class="face"></div><div class="g g2"></div>':'<div class="g"></div>'}`;
 const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Montserrat:wght@500&display=swap" rel="stylesheet"><style>${css}</style></head><body>${media}
 ${s.noh?'':'<div class="h">@MORUGA_NAILART</div>'}${s.light?'<style>.tx{bottom:72px}.t{font-size:62px}.k{margin-bottom:16px}.n{bottom:26px}.face{left:380px;top:430px}</style>':''}
 <div class="tx">${s.k?`<div class="k">${s.k}</div>`:''}<div class="t">${s.t}</div>${s.s?`<div class="d"><i></i></div><div class="s">${s.s}</div>`:''}</div>
 <div class="n">${i+1} / ${slides.length}${i<slides.length-1?'  →':''}</div></body></html>`;
 require('fs').writeFileSync(S+'/_s.html',html);await p.goto('file://'+S+'/_s.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:`${OUT}/${i+1}.jpg`,type:'jpeg',quality:93});}
await b.close();})();
