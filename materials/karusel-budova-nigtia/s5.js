const { chromium } = require('playwright'); const fs=require('fs');
const D=process.argv[2], S=process.argv[3]; const G='#e0bf82';
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Montserrat:wght@400;500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#000;color:#fffaf2}
img{position:absolute;inset:0;width:100%;height:100%}
.w{position:absolute;left:60px;right:60px;top:70px;text-align:center}
.k{font-family:Montserrat;font-size:26px;letter-spacing:.4em;color:#e9c98a;text-transform:uppercase;margin-bottom:16px}
.t{font-family:'Cormorant Garamond';font-weight:600;font-size:92px;line-height:1;color:#f3e3c4}
.d{display:flex;align-items:center;justify-content:center;gap:18px;width:460px;margin:22px auto 22px}.d:before{content:"";flex:1;height:2px;background:linear-gradient(90deg,transparent,${G})}.d:after{content:"";flex:1;height:2px;background:linear-gradient(90deg,${G},transparent)}.d i{width:14px;height:14px;background:${G};transform:rotate(45deg)}
.s{font-family:Montserrat;font-size:40px;line-height:1.3}
.lb{position:absolute;font-family:'Cormorant Garamond';font-weight:600;font-size:48px;color:#f3e3c4}
.n{position:absolute;bottom:38px;left:0;right:0;text-align:center;font-family:Montserrat;font-size:24px;letter-spacing:.3em;color:${G}}
</style></head><body><img src="file://${D}/zdyrannia-foto.jpg">
<svg style="position:absolute;inset:0" width="1080" height="1350">
<circle cx="815" cy="545" r="9" fill="${G}"/><polyline points="815,545 840,420 870,420" fill="none" stroke="${G}" stroke-width="2.5"/>
<circle cx="868" cy="640" r="9" fill="${G}"/><polyline points="868,640 905,690 920,690" fill="none" stroke="${G}" stroke-width="2.5"/>
<circle cx="560" cy="700" r="9" fill="${G}"/><polyline points="560,700 760,930 795,930" fill="none" stroke="${G}" stroke-width="2.5"/>
</svg>
<div class="lb" style="left:878px;top:388px">Покриття</div>
<div class="lb" style="left:928px;top:660px;line-height:1">Шар<br>нігтя</div>
<div class="lb" style="left:805px;top:900px;line-height:1">Пошкоджена<br>поверхня</div>
<div class="w"><div class="k">клієнткам</div><div class="t">Не здирай покриття</div><div class="d"><i></i></div><div class="s">Воно відірве верхній шар нігтя</div></div>
<div class="n">5 / 6  →</div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
fs.writeFileSync(S+'/_s5.html',html);await p.goto('file://'+S+'/_s5.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:D+'/5.jpg',type:'jpeg',quality:94});await b.close();})();
