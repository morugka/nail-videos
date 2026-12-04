const { chromium } = require('playwright'); const fs=require('fs');
const OUT=process.argv[2], S=process.argv[3];
const G='#e0bf82';
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&family=Montserrat:wght@500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}body{width:1080px;height:1350px;position:relative;overflow:hidden;color:#fffaf2;font-family:Montserrat}
.pg{position:absolute;left:0;right:0;bottom:0;height:55%;background:linear-gradient(to bottom,rgba(13,15,19,0),rgba(13,15,19,.75) 45%,#0d0f13)}
.w{position:absolute;left:50px;right:50px;bottom:110px;text-align:center}
.k{font-size:28px;letter-spacing:.4em;color:#e9c98a;text-transform:uppercase;margin-bottom:18px}
.T{font-family:'Cormorant Garamond';font-weight:700;font-size:100px;line-height:1;text-transform:uppercase;text-shadow:0 3px 20px rgba(0,0,0,.6)}
.d{display:flex;align-items:center;justify-content:center;gap:16px;width:300px;margin:30px auto}.d:before,.d:after{content:"";flex:1;height:2px;background:${G}}.d i{width:12px;height:12px;background:${G};transform:rotate(45deg)}
.big{font-family:'Cormorant Garamond';font-weight:700;font-size:58px;color:#f4ecdf}
.n{position:absolute;bottom:42px;left:0;right:0;text-align:center;font-size:24px;letter-spacing:.3em;color:${G}}
</style></head><body><div class="pg"></div><div class="w"><div class="k">майстрам</div><div class="T">Червона пляма<br>після зняття?</div><div class="d"><i></i></div><div class="big">Розбираємо, як не допустити →</div></div><div class="n">1 / 8  →</div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
fs.writeFileSync(S+'/_o1.html',html);await p.goto('file://'+S+'/_o1.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:OUT,omitBackground:true});await b.close();})();
