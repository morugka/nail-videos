const { chromium } = require('playwright'); const fs=require('fs');
const D=process.argv[2], S=process.argv[3]; const G='#e0bf82';
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Montserrat:wght@400;500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#000;color:#fffaf2}
img.bg{position:absolute;left:0;top:-90px;width:100%}
.tg{position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(to bottom,#000 50%,rgba(0,0,0,.6) 75%,rgba(0,0,0,0))}
.lg{position:absolute;left:50px;top:50px;width:190px}
.w{position:absolute;left:280px;right:50px;top:70px;text-align:center}
.t{font-family:'Cormorant Garamond';font-weight:600;font-size:84px;line-height:1.02;color:#f3e3c4}
.d{display:flex;align-items:center;justify-content:center;gap:18px;width:420px;margin:24px auto 22px}.d:before{content:"";flex:1;height:2px;background:linear-gradient(90deg,transparent,${G})}.d:after{content:"";flex:1;height:2px;background:linear-gradient(90deg,${G},transparent)}.d i{width:14px;height:14px;background:${G};transform:rotate(45deg)}
.s{font-family:Montserrat;font-size:40px;line-height:1.3}.m{font-family:'Cormorant Garamond';font-style:italic;font-size:44px;color:#e9c98a;margin-top:14px}.s b{color:#e9c98a;font-weight:500}
.gr{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(to bottom,rgba(0,0,0,0),rgba(0,0,0,.8) 50%,#000)}
.c{position:absolute;left:0;right:0;bottom:100px;display:flex;justify-content:center;gap:24px}
.c div{font-family:Montserrat;font-size:34px;padding:20px 36px;border:2px solid rgba(224,191,130,.8);border-radius:60px;background:rgba(0,0,0,.4)}
.n{position:absolute;bottom:38px;left:0;right:0;text-align:center;font-family:Montserrat;font-size:24px;letter-spacing:.3em;color:${G}}
</style></head><body><img class="bg" src="file://${D}/zniattia-foto.png"><div class="tg"></div><img class="lg" src="file://${D}/logo-km.png">
<div class="w"><div class="t">Знімати акуратно —<br>цьому навчу</div><div class="d"><i></i></div><div class="s">Курс <b>«Старт без страху»</b></div><div class="m">на фото — моє зняття</div></div>
<div class="gr"></div><div class="c"><div>📌 Збережи</div><div>✍️ Анкета — у шапці</div></div><div class="n">8 / 8</div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
fs.writeFileSync(S+'/_s6.html',html);await p.goto('file://'+S+'/_s6.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:D+'/8.jpg',type:'jpeg',quality:94});await b.close();})();
