const { chromium } = require('playwright'); const fs=require('fs');
const [D]=process.argv.slice(2); const G='#e0bf82';
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Montserrat:wght@400;500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#000;color:#fffaf2}
img{position:absolute;left:110px;top:330px;width:860px}
.tg{position:absolute;left:0;right:0;top:0;height:480px;background:linear-gradient(to bottom,#000 72%,rgba(0,0,0,0))}
.fl{position:absolute;left:0;top:0;bottom:0;width:240px;background:linear-gradient(90deg,#000 50%,rgba(0,0,0,0))}
.fr{position:absolute;right:0;top:0;bottom:0;width:220px;background:linear-gradient(270deg,#000 52%,rgba(0,0,0,0))}
.bg{position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(to top,#000 30%,rgba(0,0,0,0))}
.w{position:absolute;left:50px;right:50px;top:60px;text-align:center}
.k{font-family:Montserrat;font-size:26px;letter-spacing:.4em;color:#e9c98a;text-transform:uppercase;margin-bottom:14px}
.num{font-family:'Cormorant Garamond';font-weight:600;font-size:64px;color:${G};line-height:1}
.t{font-family:'Cormorant Garamond';font-weight:600;font-size:96px;line-height:1;color:#f3e3c4;margin-top:6px}.t span{color:${G};font-size:64px;margin-right:18px}
.d{display:flex;align-items:center;justify-content:center;gap:18px;width:420px;margin:22px auto 20px}.d:before{content:"";flex:1;height:2px;background:linear-gradient(90deg,transparent,${G})}.d:after{content:"";flex:1;height:2px;background:linear-gradient(90deg,${G},transparent)}.d i{width:14px;height:14px;background:${G};transform:rotate(45deg)}
.s{font-family:Montserrat;font-size:40px;line-height:1.3}
</style></head><body><img src="file://${D}/pravylo-4-foto.png"><div class="fl"></div><div class="fr"></div><div class="tg"></div><div class="bg"></div>
<div class="w"><div class="k">правило</div><div class="num">04</div><div class="t">Контроль тиску</div><div class="d"><i></i></div><div class="s">Помірний тиск — без зайвого зусилля</div></div><div style="position:absolute;bottom:38px;left:0;right:0;text-align:center;font-family:Montserrat;font-size:24px;letter-spacing:.3em;color:#e0bf82">7 / 8  →</div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const f=D+'/_r4.html';fs.writeFileSync(f,html);await p.goto('file://'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:D+'/7.jpg',type:'jpeg',quality:94});fs.unlinkSync(f);await b.close();})();
