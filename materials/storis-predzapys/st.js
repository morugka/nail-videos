const { chromium } = require('playwright'); const dir = process.argv[2];
const base = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:#0d0f13;overflow:hidden}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0}
.ser{font-family:'Cormorant Garamond';font-weight:700;text-transform:uppercase;color:#fffaf2;text-align:center;text-shadow:0 2px 6px rgba(0,0,0,.9),0 0 30px rgba(0,0,0,.7)}
.mon{font-family:'Montserrat';color:#efe6d8;text-shadow:0 2px 6px rgba(0,0,0,.8)}
.d{display:flex;align-items:center;justify-content:center;gap:18px;width:440px;margin:34px auto}
.d:before,.d:after{content:"";flex:1;height:3px;background:#e0bf82}.d span{width:13px;height:13px;background:#e0bf82;transform:rotate(45deg)}
.gold{color:#e9c98a}
.zone{position:absolute;left:190px;right:190px;height:170px;border:3px dashed rgba(233,201,138,.55);border-radius:30px;display:flex;align-items:center;justify-content:center;font-family:'Montserrat';font-size:30px;color:rgba(233,201,138,.8);letter-spacing:2px}`;
const pages = {
 s1: `<div class="bg" style="background-image:url(bg1.jpg)"></div>
  <div class="sh" style="background:linear-gradient(to bottom,rgba(13,15,19,.75) 0%,rgba(13,15,19,0) 32%,rgba(13,15,19,0) 50%,rgba(13,15,19,.92) 72%,#0d0f13 100%)"></div>
  <div style="position:absolute;top:150px;left:60px;right:60px" class="ser"><div style="font-size:44px;letter-spacing:8px" class="gold">новина</div></div>
  <div style="position:absolute;top:1230px;left:60px;right:60px">
   <div class="ser" style="font-size:104px;line-height:1">Готую курс<br>манікюру<br>з нуля</div>
   <div class="d"><span></span></div>
   <div class="mon" style="font-size:40px;line-height:1.45;text-align:center">для тих, хто боїться почати<br>або вчився сам і плутається</div></div>`,
 s2: `<div class="bg" style="background-image:url(bg2.jpg);filter:blur(6px) brightness(.45);transform:scale(1.05)"></div>
  <div style="position:absolute;top:230px;left:70px;right:70px">
   <div class="ser" style="font-size:44px;letter-spacing:8px" class="gold"><span class="gold">курс «старт без страху»</span></div>
   <div class="ser" style="font-size:104px;line-height:1;margin-top:40px">Відкрила<br>попередній<br>запис</div>
   <div class="d"><span></span></div>
   <div class="mon" style="font-size:42px;text-align:center;margin-bottom:50px">Хто заповнить анкету, отримає:</div>
   <div class="mon" style="font-size:44px;line-height:1.35;display:grid;gap:44px;background:rgba(13,15,19,.55);border:2px solid rgba(224,191,130,.5);border-radius:36px;padding:56px 54px">
    <div>🎁 <b style="color:#fffaf2">чек-лист для новачків</b><br><span style="font-size:36px;opacity:.8">«Що купити на старт і не переплатити» — одразу</span></div>
    <div>🔔 <b style="color:#fffaf2">першою дізнається</b><br><span style="font-size:36px;opacity:.8">дату старту та умови</span></div>
    <div>💸 <b style="color:#fffaf2">спеціальну ціну</b><br><span style="font-size:36px;opacity:.8">для перших учениць</span></div>
   </div></div>`,
 s3: `<div class="bg" style="background-image:url(bg3.jpg)"></div>
  <div class="sh" style="background:linear-gradient(to bottom,rgba(13,15,19,.2) 0%,rgba(13,15,19,0) 30%,rgba(13,15,19,.9) 58%,#0d0f13 75%)"></div>
  <div style="position:absolute;top:1080px;left:60px;right:60px">
   <div class="ser" style="font-size:100px;line-height:1">Анкета —<br>2 хвилини</div>
   <div class="d"><span></span></div>
   <div class="mon" style="font-size:40px;text-align:center">ні до чого не зобов'язує 🤍</div></div>
`,
 s4: `<div class="bg" style="background-image:url(bg1.jpg);filter:blur(6px) brightness(.4);transform:scale(1.05)"></div>
  <div style="position:absolute;top:560px;left:60px;right:60px">
   <div class="ser" style="font-size:96px;line-height:1.02">Анкети<br>вже<br>приходять 🤍</div>
   <div class="d"><span></span></div>
   <div class="mon" style="font-size:44px;text-align:center">Ти ще встигаєш 👇</div></div>
`,
};
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
 for (const [n,body] of Object.entries(pages)){ const html=`<!doctype html><html><head><meta charset="utf-8"><base href="file://${dir}/"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&family=Montserrat:wght@400;600&display=swap" rel="stylesheet"><style>${base}</style></head><body>${body}</body></html>`;
  require('fs').writeFileSync(`${dir}/${n}.html`,html); await p.goto(`file://${dir}/${n}.html`,{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.screenshot({path:`${dir}/${n}.png`}); }
 await b.close(); })();
