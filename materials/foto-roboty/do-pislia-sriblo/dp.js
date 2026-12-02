const { chromium } = require('playwright'); const dir=process.argv[2];
const lab=(t,pos)=>`<div style="position:absolute;${pos};padding:14px 34px;background:rgba(13,15,19,.72);border:2px solid rgba(224,191,130,.7);border-radius:40px;font-family:'Cormorant Garamond';font-weight:700;font-size:46px;letter-spacing:6px;color:#fffaf2;text-transform:uppercase">${t}</div>`;
const pages={
 cover:`<div style="position:absolute;left:0;top:0;width:539px;height:1350px;background:url(bord1.jpg) center/auto 1350px no-repeat;background-position:30% 0"></div>
  <div style="position:absolute;left:541px;top:0;width:539px;height:1350px;background:url(silv1.jpg) center/auto 1350px no-repeat;background-position:45% 0"></div>
  <div style="position:absolute;left:538px;top:0;width:4px;height:1350px;background:#e0bf82"></div>
  ${lab('До','left:40px;top:40px')}${lab('Після','right:40px;top:40px')}`,
 before:`<img src="bord2.jpg" style="width:1080px;height:1350px">${lab('До','left:40px;top:40px')}`,
 after:`<img src="silv1.jpg" style="width:1080px;height:1350px">${lab('Після','left:40px;top:40px')}`,
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [n,body] of Object.entries(pages)){require('fs').writeFileSync(`${dir}/${n}.html`,`<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&display=swap" rel="stylesheet"><style>*{margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#0d0f13}</style></head><body>${body}</body></html>`);
await p.goto(`file://${dir}/${n}.html`,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${dir}/${n}.jpg`,type:'jpeg',quality:93});}
await b.close();})();
