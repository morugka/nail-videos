const { chromium } = require('playwright'); const fs=require('fs');
const D=process.argv[2], S=process.argv[3]; const G='#e0bf82';
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Montserrat:wght@400;500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#000;color:#fffaf2}
img{position:absolute;inset:0;width:100%;height:100%}
.gr{position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(to bottom,rgba(0,0,0,0),rgba(0,0,0,.85) 40%,#000)}
.w{position:absolute;left:60px;right:60px;bottom:95px;text-align:center}
.t{font-family:'Cormorant Garamond';font-weight:600;font-size:86px;line-height:1;color:#f3e3c4}
.d{display:flex;align-items:center;justify-content:center;gap:18px;width:460px;margin:22px auto 24px}.d:before,.d:after{content:"";flex:1;height:2px;background:linear-gradient(90deg,transparent,${G})}.d:after{background:linear-gradient(90deg,${G},transparent)}.d i{width:14px;height:14px;background:${G};transform:rotate(45deg)}
.s{font-family:Montserrat;font-size:40px;line-height:1.3;color:#fffaf2}.s b{color:#f3a0a8;font-weight:500}
.n{position:absolute;bottom:38px;left:0;right:0;text-align:center;font-family:Montserrat;font-size:24px;letter-spacing:.3em;color:${G}}
</style></head><body><img src="file://${D}/spyleno-foto.jpg"><div class="gr"></div>
<svg style="position:absolute;inset:0" width="1080" height="1350"><circle cx="560" cy="625" r="9" fill="${G}"/><circle cx="560" cy="625" r="26" fill="none" stroke="${G}" stroke-width="2.5"/><line x1="560" y1="651" x2="560" y2="985" stroke="${G}" stroke-width="2.5"/></svg>
<div class="w"><div class="t">Спиляний дорсальний шар</div><div class="d"><i></i></div><div class="s">Пластина тоншає → <b>просвічує ложе</b><br>Покриття тримається гірше</div></div><div class="n">3 / 8  →</div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
fs.writeFileSync(S+'/_s3.html',html);await p.goto('file://'+S+'/_s3.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:D+'/3.jpg',type:'jpeg',quality:94});await b.close();})();
