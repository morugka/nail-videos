const { chromium } = require('playwright'); const fs=require('fs'); const D=process.argv[2]; const G='#e0bf82';
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Montserrat:wght@500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;color:#fffaf2;font-family:Montserrat}
.bg{position:absolute;inset:0;width:100%;height:100%}
.card{position:absolute;left:90px;right:90px;top:430px;padding:70px 60px 80px;background:rgba(13,15,19,.86);border:2px solid rgba(224,191,130,.75);border-radius:30px;box-shadow:0 25px 70px rgba(0,0,0,.45);text-align:center}
.lg{width:160px;margin:0 auto 30px;display:block}
.k{font-size:26px;letter-spacing:.42em;color:#e9c98a;text-transform:uppercase}
.t{font-family:'Cormorant Garamond';font-weight:700;font-size:92px;line-height:1.02;margin-top:22px;color:#f3e3c4}
.d{display:flex;align-items:center;justify-content:center;gap:16px;width:300px;margin:36px auto}.d:before,.d:after{content:"";flex:1;height:2px;background:${G}}.d i{width:12px;height:12px;background:${G};transform:rotate(45deg)}
.s{font-size:42px;line-height:1.35}.s b{color:#e9c98a;font-weight:500}
.cta{display:inline-block;margin-top:50px;font-family:'Cormorant Garamond';font-style:italic;font-weight:600;font-size:56px;color:#fffaf2;border:2px solid ${G};border-radius:60px;padding:14px 56px}
</style></head><body><img class="bg" src="file://${D}/fon.jpg"><div class="card"><img class="lg" src="file://${D}/logo-km.png">
<div class="k">нагадування</div><div class="t">Новорічний<br>манікюр —<br>запишись заздалегідь</div><div class="d"><i></i></div>
<div class="s">Віконець до свят<br>стає <b>все менше</b> ✨</div><div class="cta">Пиши в директ 🤍</div></div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});const f=D+'/_n.html';fs.writeFileSync(f,html);
await p.goto('file://'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:D+'/nahaduvannia.jpg',type:'jpeg',quality:94});fs.unlinkSync(f);await b.close();})();
