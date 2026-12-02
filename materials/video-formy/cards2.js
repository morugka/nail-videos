// usage: node cards.js out_dir '[{"main":"..","sub":".."},...]'  -> c1..cN.png + g.png
const { chromium } = require('playwright');
const out = process.argv[2]; const cards = JSON.parse(process.argv[3]); const top = process.argv[4]==='top';
const css = `html,body{margin:0;width:720px;height:1280px;background:transparent}
.g{position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(to bottom,rgba(13,15,19,0) 0%,rgba(13,15,19,.55) 30%,rgba(13,15,19,.92) 52%,rgba(13,15,19,1) 60%,rgba(13,15,19,1) 100%)}
.t{position:absolute;left:40px;right:40px;top:960px;transform:translateY(-50%);text-align:center}
.m{font-family:'Cormorant Garamond';font-weight:700;font-size:64px;line-height:1.02;color:#fffaf2;text-transform:uppercase;letter-spacing:1px;text-shadow:0 2px 4px rgba(0,0,0,.9),0 0 22px rgba(0,0,0,.75)}
.d{display:flex;align-items:center;justify-content:center;gap:12px;width:300px;margin:22px auto 0}
.d:before,.d:after{content:"";flex:1;height:2px;background:#e0bf82}
.d span{width:9px;height:9px;background:#e0bf82;transform:rotate(45deg)}
.s{margin-top:18px;font-family:'Cormorant Garamond';font-weight:700;font-size:38px;color:#e9c98a;text-transform:uppercase;letter-spacing:3px;text-shadow:0 2px 4px rgba(0,0,0,.9),0 0 16px rgba(0,0,0,.7)}`;
const page = body => `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&display=swap" rel="stylesheet"><style>${css}</style></head><body>${body}</body></html>`;
(async()=>{
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:720,height:1280},deviceScaleFactor:1.5});
  const shots = [['g', top?'<div class="g" style="top:0;bottom:auto;height:760px;background:linear-gradient(to top,rgba(13,15,19,0) 0%,rgba(13,15,19,.55) 45%,rgba(13,15,19,.85) 100%)"></div>':'<div class="g"></div>'], ...cards.map((c,i)=>['c'+(i+1), `<div class="t" ${top?'style="top:250px"':''}><div class="m">${c.main}</div><div class="d"><span></span></div>${c.sub?`<div class="s">${c.sub}</div>`:''}</div>`])];
  for (const [n,body] of shots){ await p.setContent(page(body),{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.screenshot({path:`${out}/${n}.png`,omitBackground:true}); }
  await b.close();
})();
