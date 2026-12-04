const { chromium } = require('playwright'); const fs=require('fs');
const D=process.argv[2], S=process.argv[3]; const G='#e0bf82';
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Montserrat:wght@400;500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#000;color:#fffaf2}
img{position:absolute;left:0;top:140px;width:100%;height:100%}
.tg{position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(to bottom,#000 60%,rgba(0,0,0,0))}
.w{position:absolute;left:50px;right:50px;top:60px;text-align:center}
.k{font-family:Montserrat;font-size:26px;letter-spacing:.4em;color:#e9c98a;text-transform:uppercase;margin-bottom:14px}
.num{font-family:'Cormorant Garamond';font-weight:600;font-size:64px;color:#e0bf82;line-height:1}
.t{font-family:'Cormorant Garamond';font-weight:600;font-size:84px;line-height:1;color:#f3e3c4}
.d{display:flex;align-items:center;justify-content:center;gap:18px;width:420px;margin:22px auto 20px}.d:before{content:"";flex:1;height:2px;background:linear-gradient(90deg,transparent,${G})}.d:after{content:"";flex:1;height:2px;background:linear-gradient(90deg,${G},transparent)}.d i{width:14px;height:14px;background:${G};transform:rotate(45deg)}
.s{font-family:Montserrat;font-size:38px;line-height:1.35}
.lab{position:absolute;top:780px;font-family:"Cormorant Garamond";font-weight:600;font-size:56px;text-align:center;width:200px}
.gr{position:absolute;left:0;right:0;bottom:0;height:470px;background:linear-gradient(to bottom,rgba(0,0,0,0),rgba(0,0,0,.88) 35%,#000)}
.b{position:absolute;left:70px;right:70px;bottom:95px}
.bt{font-family:'Cormorant Garamond';font-weight:600;font-size:56px;color:#e9c98a;text-align:center;margin-bottom:14px}
.li{font-family:Montserrat;font-size:38px;line-height:1.5;text-align:center}
.n{position:absolute;bottom:38px;left:0;right:0;text-align:center;font-family:Montserrat;font-size:24px;letter-spacing:.3em;color:${G}}
</style></head><body><img src="file://${D}/freza-foto.jpg"><div class="tg"></div>
<div class="w"><div class="k">правило</div><div class="num">03</div><div class="t">Лиса фреза — небезпечна</div><div class="d"><i></i></div><div class="s">Не спилює → ковзає → гріє та здирає<br>Тиснеш сильніше → спилюєш ніготь</div></div>
<div class="lab" style="left:30px;color:#f3e3c4">Нова</div><div class="lab" style="left:865px;color:#ef8f98">Лиса</div>
<div class="gr"></div><div class="b"><div class="bt">Час міняти, якщо:</div><div class="li">знімає довше, ніж раніше<br>клієнтка відчуває печіння<br>доводиться тиснути</div></div>
<div class="n">6 / 8  →</div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
fs.writeFileSync(S+'/_sf.html',html);await p.goto('file://'+S+'/_sf.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:D+'/6.jpg',type:'jpeg',quality:94});await b.close();})();
