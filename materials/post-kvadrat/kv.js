const { chromium } = require('playwright'); const fs=require('fs');
const D=process.argv[2]; const only=process.argv[3]; const G='#e9c98a';
// helpers in image px coords
const line=(a,b,o='')=>`<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" ${o}/>`;
const ext=(a,b,k)=>{const dx=b[0]-a[0],dy=b[1]-a[1];return [[a[0]-dx*k,a[1]-dy*k],[b[0]+dx*k,b[1]+dy*k]]};
const SL=JSON.parse(fs.readFileSync(D+'/geom.json'));
const slides={
1:{img:'m2.jpg',iw:1600,ih:2000,sc:1080/1600,ox:0,oy:300,k:'архітектура нігтя',num:'',t:'Ідеальний<br>квадрат',s:'3 правила, які видно одразу',n:'1 / 5  →',top:620},
2:{img:'m4.jpg',iw:1600,ih:2000,sc:1080/1600,ox:0,oy:0,k:'правило',num:'01',t:'Паралелі',s:'Бокові лінії — чітко паралельні',n:'2 / 5  →',top:470},
3:{img:'m1.jpg',iw:1600,ih:2000,sc:1080/1600,ox:0,oy:150,k:'правило',num:'02',t:'Ребра жорсткості',s:'Рівні за вигином і товщиною —<br>саме вони роблять ніготь міцним',n:'3 / 5  →',top:500},
4:{img:'m3.jpg',iw:1252,ih:1564,sc:1080/1252,ox:0,oy:70,k:'правило',num:'03',t:'Кут 90°',s:'Вільний край — під прямим кутом<br>до паралелей',n:'4 / 5  →',top:500},
c1:{img:'m1.jpg',iw:1600,ih:2000,sc:1080/1600,ox:0,oy:70,k:'архітектура нігтя',num:'',t:'Ідеальний квадрат',s:'3 правила, які видно одразу',n:'1 / 5  →',top:420,cover:1},
c6:{img:'m6.jpg',iw:1600,ih:2844,sc:1080/1600,ox:0,oy:-330,k:'архітектура нігтя',num:'',t:'Ідеальний квадрат',s:'3 правила, які видно одразу',n:'1 / 5  →',top:420,cover:1},
5:{img:'m6.jpg',iw:1600,ih:2844,sc:1080/1600,ox:0,oy:-130,k:'запис до свят',num:'',t:'Хочеш такий<br>квадрат?',s:'Пиши в директ —<br>підберемо віконце ✨',n:'5 / 5',top:560}};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [i,v] of Object.entries(slides)){ if(only&&only!==i) continue;
 const svg=(SL[i]||'');
 const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Montserrat:wght@500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#000;color:#fffaf2;font-family:Montserrat}
.im{position:absolute;left:${v.ox}px;top:${v.oy}px;width:${v.iw*v.sc}px;height:${v.ih*v.sc}px}
.im img,.im svg{position:absolute;inset:0;width:100%;height:100%}
.tg{position:absolute;left:0;right:0;top:0;height:${v.top}px;background:linear-gradient(to bottom,rgba(0,0,0,.95) 55%,rgba(0,0,0,0))}
.w{position:absolute;left:50px;right:50px;top:60px;text-align:center}
.k{font-size:26px;letter-spacing:.4em;color:${G};text-transform:uppercase;margin-bottom:14px}
.num{font-family:'Cormorant Garamond';font-weight:600;font-size:64px;color:#e0bf82;line-height:1}
.t{font-family:'Cormorant Garamond';font-weight:600;font-size:${i==1?120:(v.cover?108:96)}px;line-height:1;color:#f3e3c4;margin-top:6px}
.d{display:flex;align-items:center;justify-content:center;gap:18px;width:420px;margin:22px auto 20px}.d:before{content:"";flex:1;height:2px;background:linear-gradient(90deg,transparent,#e0bf82)}.d:after{content:"";flex:1;height:2px;background:linear-gradient(90deg,#e0bf82,transparent)}.d i{width:14px;height:14px;background:#e0bf82;transform:rotate(45deg)}
.s{font-size:40px;line-height:1.3}
.lg{position:absolute;left:50%;transform:translateX(-50%);top:50px;width:150px}
.n{position:absolute;bottom:38px;left:0;right:0;text-align:center;font-size:24px;letter-spacing:.3em;color:#e0bf82}
.bg2{position:absolute;left:0;right:0;bottom:0;height:160px;background:linear-gradient(to top,rgba(0,0,0,.7),rgba(0,0,0,0))}
</style></head><body><div class="im"><img src="file://${D}/${v.img.replace('m','k')}"><svg viewBox="0 0 ${v.iw} ${v.ih}">${svg}</svg></div><div class="tg"></div><div class="bg2"></div>
${i==1?`<img class="lg" src="file://${D}/logo-km.png"><div class="w" style="top:230px">`:'<div class="w">'}<div class="k">${v.k}</div>${v.num?`<div class="num">${v.num}</div>`:''}<div class="t">${v.t}</div><div class="d"><i></i></div><div class="s">${v.s}</div></div>
<div class="n">${v.n}</div></body></html>`;
 const f=D+'/_kv.html';fs.writeFileSync(f,html);await p.goto('file://'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:`${D}/${i}.jpg`,type:'jpeg',quality:97});fs.unlinkSync(f);}
await b.close();})();
