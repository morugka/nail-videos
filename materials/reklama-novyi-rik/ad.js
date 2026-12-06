const { chromium } = require('playwright'); const fs=require('fs');
const D=process.argv[2]; const G='#e0bf82';
const V={
c:{img:'foto-b.jpg',pos:'50% 62%',k:'Новий рік · Дніпро',t:'Манікюр, який<br>викликає компліменти',s:'Віконець до свят<br>залишилось <b>небагато</b> ✨',cta:'Записатися в директ →'},
a:{img:'foto-a.jpg',pos:'50% 60%',k:'Новий рік · Дніпро',t:'Манікюр, який<br>викликає компліменти',s:'Чиста обробка · стійке покриття<br>приватний кабінет',cta:'Обрати віконце до свят →'},
b:{img:'foto-b.jpg',pos:'50% 62%',k:'манікюр у Дніпрі',t:'Встигни<br>до свят ✨',s:'Віконець у грудні<br>залишилось <b>небагато</b>',cta:'Записатися в директ →'}};
const css=(W,H,st)=>`*{margin:0;padding:0;box-sizing:border-box}body{width:${W}px;height:${H}px;position:relative;overflow:hidden;background:#000;color:#fffaf2;font-family:Montserrat}
.bg{position:absolute;left:0;top:${st?240:210}px;width:100%;height:100%;object-fit:cover}
.tg{position:absolute;left:0;right:0;top:0;height:${st?1000:720}px;background:linear-gradient(to bottom,#000 ${st?50:45}%,rgba(0,0,0,0))}
.bgr{position:absolute;left:0;right:0;bottom:0;height:${st?620:420}px;background:linear-gradient(to top,rgba(0,0,0,.95) ${st?45:35}%,rgba(0,0,0,0))}
.lg{position:absolute;left:50%;transform:translateX(-50%);top:${st?290:50}px;width:150px}
.w{position:absolute;left:60px;right:60px;top:${st?510:250}px;text-align:center}
.k{font-size:28px;letter-spacing:.4em;color:#e9c98a;text-transform:uppercase;margin-bottom:22px}
.t{font-family:'Cormorant Garamond';font-weight:700;font-size:${st?104:92}px;line-height:1;color:#f3e3c4}
.d{display:flex;align-items:center;justify-content:center;gap:16px;width:300px;margin:30px auto 0}.d:before,.d:after{content:"";flex:1;height:2px;background:${G}}.d i{width:12px;height:12px;background:${G};transform:rotate(45deg)}
.b{position:absolute;left:60px;right:60px;bottom:${st?400:70}px;text-align:center}
.s{font-size:40px;line-height:1.35;margin-bottom:34px}.s b{color:#e9c98a;font-weight:500}
.cta{display:inline-block;font-size:38px;font-weight:500;color:#0d0f13;background:linear-gradient(90deg,#e9c98a,#e0bf82);border-radius:60px;padding:22px 54px}`;
(async()=>{const b=await chromium.launch();
const only=process.argv[3];for(const [key,v] of Object.entries(V).filter(([k])=>!only||k===only)) for(const [W,H,st,suf] of (only?[[1080,1920,1,'9x16']]:[[1080,1350,0,'4x5'],[1080,1920,1,'9x16']])){
 const p=await b.newPage({viewport:{width:W,height:H}});
 const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&family=Montserrat:wght@500&display=swap" rel="stylesheet"><style>${css(W,H,st)}</style></head><body>
 <img class="bg" style="object-position:${v.pos}" src="file://${D}/${v.img}"><div class="tg"></div><div class="bgr"></div><img class="lg" src="file://${D}/logo-km.png">
 <div class="w"><div class="k">${v.k}</div><div class="t">${v.t}</div><div class="d"><i></i></div></div>
 <div class="b"><div class="s">${v.s}</div><div class="cta">${v.cta}</div></div></body></html>`;
 const f=D+'/_ad.html';fs.writeFileSync(f,html);await p.goto('file://'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:`${D}/kreatyv-${key}-${suf}.jpg`,type:'jpeg',quality:94});fs.unlinkSync(f);await p.close();}
await b.close();})();
