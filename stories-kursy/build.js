const {chromium}=require('playwright');
const C=[
 {out:'1-vpevnenyi-start.png',img:'start-foto.jpg',pos:'top:660px;height:1350px;-webkit-mask-image:linear-gradient(180deg,transparent,#000 16%)',k:'Базовий курс',h:'Впевнений<br>старт',s:'Манікюр з нуля',t:['Комбі‑манікюр','Гель‑лак','Укріплення']},
 {out:'2-upgrade-verkhni-formy.png',img:'upgrade-foto.jpg',pos:'top:0;height:1920px',k:'Курс підвищення кваліфікації',h:'Upgrade:<br><em>Верхні форми</em>',s:'Нарощування нігтів',t:['Підбір форм','Архітектура','Опил і торець']}];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const c of C){require('fs').writeFileSync('_t.html',`<meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=Montserrat:wght@500;600&display=swap" rel="stylesheet"><style>
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#060608;position:relative;overflow:hidden;font-family:Montserrat;color:#F4EFE8}
img{position:absolute;left:0;width:1080px;object-fit:cover;object-position:50% 100%}
.g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,6,8,.35) 0,transparent 45%,transparent 78%,rgba(6,6,8,.85) 100%)}
.x{position:absolute;left:84px;right:84px;top:250px}
.k{font-size:30px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#C9A96E}
h1{font:600 150px/.95 "Cormorant Garamond";text-transform:uppercase;margin-top:28px;white-space:nowrap}
em{font-style:normal;font-size:112px;color:#C9A96E}
.l{width:90px;height:3px;background:#C9A96E;margin:36px 0 30px}
.s{font-size:44px;font-weight:500}
.t{margin-top:22px;font-size:31px;font-weight:500;color:#d8d1c5}.t i{font-style:normal;color:#C9A96E;margin:0 14px}
</style><img src="${c.img}" style="${c.pos}"><div class="g"></div><div class="x"><div class="k">${c.k}</div><h1>${c.h}</h1><div class="l"></div><div class="s">${c.s}</div><div class="t">${c.t.join('<i>·</i>')}</div></div>`);
await p.goto('file://'+process.cwd()+'/_t.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:c.out});}
require('fs').unlinkSync('_t.html');await b.close()})()
