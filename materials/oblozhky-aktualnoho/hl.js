const { chromium } = require('playwright'); const dir=process.argv[2];
const items = [
 ['navchannia', 'Курс', 'старт без страху'],
 ['pro-mene', 'Про<br>мене', ''],
 ['vidguky', 'Відгуки', ''],
 ['naroshchuvannia', 'Наро&shy;щування', ''],
 ['prais', 'Прайс', ''],
 ['do-pislia', 'До /<br>після', ''],
 ['yak-znaity', 'Як<br>знайти', ''],
];
const css=`*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1080px;background:#0d0f13}
.c{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;
 background:radial-gradient(circle at 50% 50%,#181b21 0%,#0d0f13 62%)}
.ring{position:absolute;left:140px;top:140px;width:800px;height:800px;border-radius:50%;border:3px solid rgba(224,191,130,.55)}
.m{font-family:'Cormorant Garamond';font-weight:700;text-transform:uppercase;color:#f4ecdf;text-align:center;line-height:.98;letter-spacing:2px}
.d{display:flex;align-items:center;justify-content:center;gap:16px;width:300px;margin:34px auto 0}
.d:before,.d:after{content:"";flex:1;height:3px;background:#e0bf82}.d span{width:13px;height:13px;background:#e0bf82;transform:rotate(45deg)}
.s{margin-top:26px;font-family:'Cormorant Garamond';font-weight:700;font-size:54px;letter-spacing:4px;color:#e9c98a;text-transform:uppercase}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
for(const [n,m,s] of items){
 const len=Math.max(...m.replace(/&shy;/g,'').split('<br>').map(x=>x.length)); let fs; if(n==='naroshchuvannia') fs=135;
if(fs===undefined) fs = len>=11?86: len>=8?120: len>=7?150:190;
 const html=`<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&display=swap" rel="stylesheet"><style>${css}</style></head><body><div class="c"><div class="ring"></div><div class="m" style="font-size:${fs}px">${m.replace('Наро&shy;щування','Наро-<br>щування')}</div><div class="d"><span></span></div>${s?`<div class="s">${s}</div>`:''}</div></body></html>`;
 await p.setContent(html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${dir}/${n}.png`});}
await b.close();})();
