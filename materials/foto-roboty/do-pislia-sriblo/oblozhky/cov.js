const { chromium } = require('playwright'); const dir=process.argv[2];
const pages={
 A:`<img src="a_soft.jpg" style="position:absolute;inset:0;width:1080px;height:1920px">
    <img src="a_sharp.jpg" style="position:absolute;inset:0;width:1080px;height:1920px;-webkit-mask-image:radial-gradient(ellipse 560px 400px at 52% 58%,#000 55%,transparent 100%)">
    <div style="position:absolute;inset:0;background:radial-gradient(ellipse 75% 60% at 52% 57%,transparent 50%,rgba(13,15,19,.7) 100%)"></div>`,
 B:`<img src="b_before.jpg" style="position:absolute;inset:0;width:1080px;height:1920px">
    <img src="b_after.jpg" style="position:absolute;inset:0;width:1080px;height:1920px;clip-path:polygon(62% 0,100% 0,100% 100%,38% 100%)">
    <svg width="1080" height="1920" style="position:absolute;inset:0"><line x1="669.6" y1="0" x2="410.4" y2="1920" stroke="#e0bf82" stroke-width="5"/></svg>
    <div style="position:absolute;inset:0;background:radial-gradient(ellipse 80% 65% at 50% 55%,transparent 55%,rgba(13,15,19,.6) 100%)"></div>`,
 C:`<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,#1b1e24 0%,#0d0f13 65%)"></div>
    <div style="position:absolute;left:130px;top:360px;width:820px;height:1081px;border-radius:410px 410px 24px 24px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6)"><img src="c_nails.jpg" style="width:820px;height:1081px"></div>
    <div style="position:absolute;left:104px;top:334px;width:872px;height:1133px;border-radius:436px 436px 40px 40px;border:3px solid rgba(224,191,130,.75)"></div>
    <div style="position:absolute;left:0;right:0;top:1560px;display:flex;align-items:center;justify-content:center;gap:18px"><span style="width:160px;height:3px;background:#e0bf82"></span><span style="width:14px;height:14px;background:#e0bf82;transform:rotate(45deg)"></span><span style="width:160px;height:3px;background:#e0bf82"></span></div>`,
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [n,body] of Object.entries(pages)){require('fs').writeFileSync(`${dir}/${n}.html`,`<!doctype html><html><head><meta charset="utf-8"><style>*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#0d0f13}</style></head><body>${body}</body></html>`);
await p.goto(`file://${dir}/${n}.html`,{waitUntil:'networkidle'});await p.screenshot({path:`${dir}/${n}.jpg`,type:'jpeg',quality:93});}
await b.close();})();
