const { chromium } = require('playwright'); const fs=require('fs');
const [D]=process.argv.slice(2); const G='#e0bf82';
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Montserrat:wght@400;500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#000;color:#fffaf2}
img{position:absolute;left:43px;top:125px;width:994px}
.fl{position:absolute;left:0;top:0;bottom:0;width:120px;background:linear-gradient(90deg,#000 35%,rgba(0,0,0,0))}
.fr{position:absolute;right:0;top:0;bottom:0;width:80px;background:linear-gradient(270deg,#000 40%,rgba(0,0,0,0))}
.w{position:absolute;left:50px;right:50px;top:40px;text-align:center}
.t{font-family:'Cormorant Garamond';font-weight:600;font-size:88px;line-height:1;color:#f3e3c4}.t span{color:${G};font-size:64px;margin-right:18px}
.d{display:flex;align-items:center;justify-content:center;gap:18px;width:420px;margin:18px auto 14px}.d:before{content:"";flex:1;height:2px;background:linear-gradient(90deg,transparent,${G})}.d:after{content:"";flex:1;height:2px;background:linear-gradient(90deg,${G},transparent)}.d i{width:14px;height:14px;background:${G};transform:rotate(45deg)}
.s{font-family:Montserrat;font-size:38px;line-height:1.3}
</style></head><body><img src="file://${D}/pravylo-4-foto.png"><div class="fl"></div><div class="fr"></div>
<div class="w"><div class="t"><span>04</span>Контроль тиску</div><div class="d"><i></i></div><div class="s">Легкий дотик — фреза працює сама</div></div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const f=D+'/_r4.html';fs.writeFileSync(f,html);await p.goto('file://'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:D+'/pravylo-4.jpg',type:'jpeg',quality:94});fs.unlinkSync(f);await b.close();})();
