const { chromium } = require('playwright'); const fs=require('fs');
// usage: node rule.js img out num title sub [n]
const [img,out,num,title,sub,n]=process.argv.slice(2); const G='#e0bf82'; const S=require('path').dirname(out);
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Montserrat:wght@400;500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#000;color:#fffaf2}
img{position:absolute;inset:0;width:100%;height:100%}
.top{position:absolute;left:0;right:0;top:0;height:460px;background:linear-gradient(to bottom,#000 55%,rgba(0,0,0,0))}
.w{position:absolute;left:50px;right:50px;top:60px;text-align:center}
.k{font-family:Montserrat;font-size:26px;letter-spacing:.4em;color:#e9c98a;text-transform:uppercase;margin-bottom:14px}
.num{font-family:'Cormorant Garamond';font-weight:600;font-size:64px;color:${G};line-height:1}
.t{font-family:'Cormorant Garamond';font-weight:600;font-size:96px;line-height:1;color:#f3e3c4;margin-top:6px}
.d{display:flex;align-items:center;justify-content:center;gap:18px;width:420px;margin:22px auto 20px}.d:before{content:"";flex:1;height:2px;background:linear-gradient(90deg,transparent,${G})}.d:after{content:"";flex:1;height:2px;background:linear-gradient(90deg,${G},transparent)}.d i{width:14px;height:14px;background:${G};transform:rotate(45deg)}
.s{font-family:Montserrat;font-size:40px;line-height:1.3}
.n{position:absolute;bottom:38px;left:0;right:0;text-align:center;font-family:Montserrat;font-size:24px;letter-spacing:.3em;color:${G}}
</style></head><body><img src="file://${img}"><div class="top"></div>
<div class="w"><div class="k">правило</div><div class="num">${num}</div><div class="t">${title}</div><div class="d"><i></i></div><div class="s">${sub}</div></div>
${n?`<div class="n">${n}</div>`:''}</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const f=out+'.html';fs.writeFileSync(f,html);await p.goto('file://'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:out,type:'jpeg',quality:94});fs.unlinkSync(f);await b.close();})();
