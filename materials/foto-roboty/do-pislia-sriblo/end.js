const { chromium } = require('playwright'); const dir=process.argv[2];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const html=`<!doctype html><html><head><meta charset="utf-8"><base href="file://${dir}/"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&family=Montserrat:wght@500;600&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#0d0f13}
.bg{position:absolute;inset:-40px;background:url(endbg.jpg) center/cover;filter:blur(14px) brightness(.38)}
.c{position:absolute;left:70px;right:70px;top:50%;transform:translateY(-55%);text-align:center}
.m{font-family:'Cormorant Garamond';font-weight:700;font-size:118px;line-height:1;color:#fffaf2;text-transform:uppercase;text-shadow:0 2px 8px rgba(0,0,0,.8)}
.d{display:flex;align-items:center;justify-content:center;gap:18px;width:440px;margin:44px auto}
.d:before,.d:after{content:"";flex:1;height:3px;background:#e0bf82}.d span{width:13px;height:13px;background:#e0bf82;transform:rotate(45deg)}
.s{font-family:'Cormorant Garamond';font-weight:700;font-size:56px;letter-spacing:5px;color:#e9c98a;text-transform:uppercase}
.box{margin-top:110px;padding:40px 40px;border:2px solid rgba(224,191,130,.55);border-radius:36px;background:rgba(13,15,19,.5);font-family:'Montserrat';font-size:40px;line-height:1.45;color:#efe6d8}
.box b{color:#fffaf2;font-weight:600}
</style></head><body><div class="bg"></div><div class="c">
<div class="m">Зроблю<br>тонко</div><div class="d"><span></span></div>
<div class="s" style="font-size:62px">і тебе навчу так само</div>
<div class="box">💅 Запис на манікюр<br>🎓 Курс <b>«Старт без страху»</b><br><span style="color:#e9c98a">— у шапці профілю</span></div>
</div></body></html>`;
require('fs').writeFileSync(`${dir}/end.html`,html);await p.goto(`file://${dir}/end.html`,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${dir}/end.png`});await b.close();})();
