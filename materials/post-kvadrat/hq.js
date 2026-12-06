const { chromium } = require('playwright'); const fs=require('fs'); const D=process.argv[2]; const O=D+'/png-hq';
const g=JSON.parse(fs.readFileSync(D+'/geom.json'));
const L={'liniyi-2-paraleli':['2',1600,2000,4729,5911],'liniyi-3-rebra':['3',1600,2000,4187,5233],'liniyi-4-kut':['4',1252,1564,1252,1564]};
(async()=>{const b=await chromium.launch();
for(const [k,[id,w,h,W,H]] of Object.entries(L)){
 const p=await b.newPage({viewport:{width:W,height:H}});
 const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&display=swap" rel="stylesheet"><style>*{margin:0}html,body{background:transparent}svg{display:block;width:${W}px;height:${H}px}</style></head><body><svg viewBox="0 0 ${w} ${h}">${g[id]}</svg></body></html>`;
 const f=O+'/_l.html';fs.writeFileSync(f,html);await p.goto('file://'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:`${O}/${k}.png`,omitBackground:true});fs.unlinkSync(f);await p.close();}
await b.close();})();
