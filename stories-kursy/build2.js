const {chromium}=require('playwright'),fs=require('fs');
const css=`*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:radial-gradient(circle at 60% 60%,#2b2a2a,#0c0c0e 75%);position:relative;overflow:hidden;font-family:Montserrat;color:#F4EFE8}
.x{position:absolute;left:84px;right:84px;top:250px;z-index:3}.k{font-size:30px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#C9A96E}
h1{font:600 124px/.95 "Cormorant Garamond";text-transform:uppercase;margin-top:26px;font-variant-numeric:lining-nums}em{font-style:normal;color:#C9A96E}
.l{width:90px;height:3px;background:#C9A96E;margin:34px 0 26px}.s{font-size:38px;font-weight:500;line-height:1.35}
.w{position:absolute;left:-120px;top:800px;width:1320px;display:grid;grid-template-columns:repeat(3,1fr);gap:30px;transform:rotate(-9deg)}
.w div{display:grid;gap:30px;align-content:start}.w div:nth-child(2){margin-top:-90px}.w div:nth-child(3){margin-top:20px}
.w img{width:100%;border-radius:10px;border:1px solid #6f6147;box-shadow:0 20px 50px #000a;display:block}
.v{position:absolute;inset:0;z-index:2;background:linear-gradient(180deg,#0c0c0e 0,#0c0c0e 34%,transparent 47%,transparent 82%,#0c0c0e 100%)}
.c{position:absolute;left:84px;right:84px;height:510px;border:2px solid #806e4e;border-radius:18px;overflow:hidden;background:#09090b}
.c img{position:absolute;right:0;top:0;height:100%;width:60%;object-fit:cover}.c:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#09090b 42%,#09090bcc 58%,transparent 88%)}
.c section{position:absolute;z-index:2;left:44px;top:40px;width:640px}.c h2{font:600 66px/1 "Cormorant Garamond";text-transform:uppercase;margin:14px 0 20px}.c .k{font-size:22px}
.c li{list-style:none;font-size:29px;font-weight:500;line-height:1.3;margin-bottom:13px;padding-left:34px;position:relative;width:500px}.c ul{padding:0}.c li:before{content:"";position:absolute;left:0;top:18px;width:18px;height:2px;background:#C9A96E}`;
const wall=a=>'<div class="w">'+[0,1,2].map(i=>'<div>'+a.slice(i*3,i*3+3).map(n=>`<img src="pages/${n}.jpg">`).join('')+'</div>').join('')+'</div><div class="v"></div>';
const head=(k,h,s)=>`<div class="x"><div class="k">${k}</div><h1>${h}</h1><div class="l"></div><div class="s">${s}</div></div>`;
const F={
'3-start-vseredyni.png':wall(['b10','b55','b6','b56','b20','b73','b54','b58','b66'])+head('Впевнений старт','<em>94 сторінки</em><br>для старту','Уся теорія базового курсу<br>в одній методичці'),
'4a-upgrade-vseredyni.png':wall(['u11','u24','u38','u21','u9','u12','u27','u25','u39'])+head('Upgrade: Верхні форми','Наступний<br><em>рівень</em>','Схеми, таблиця підбору<br>і робота крок за кроком'),
'4b-upgrade-vseredyni.png':wall(['u11','u24','u38','u21','u9','u12','u27','u25','u39'])+head('Upgrade: Верхні форми','Від бази<br><em>до довжини</em>','Схеми, таблиця підбору<br>і робота крок за кроком'),
'4c-upgrade-vseredyni.png':wall(['u11','u24','u38','u21','u9','u12','u27','u25','u39'])+head('Upgrade: Верхні форми','Довжина,<br><em>що носиться</em>','Схеми, таблиця підбору<br>і робота крок за кроком'),
'5-yakyi-kurs-tvii.png':head('Два курси','Який <em>твій?</em>','')+`<div class="c" style="top:560px"><img src="start-foto.jpg" style="object-position:62% 50%"><section><div class="k">Базовий</div><h2>Впевнений<br>старт</h2><ul><li>починаєш з нуля</li><li>хочеш чистий комбі‑манікюр</li><li>вчишся рівному покриттю</li></ul></section></div><div class="c" style="top:1100px"><img src="upgrade-foto.jpg" style="object-position:60% 64%"><section><div class="k">Підвищення</div><h2>Upgrade:<br>Верхні форми</h2><ul><li>база вже є</li><li>хочеш нарощувати</li><li>вчишся підбирати форми</li></ul></section></div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [o,h] of Object.entries(F)){fs.writeFileSync('_t.html',`<meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=Montserrat:wght@500;600&display=swap" rel="stylesheet"><style>${css}</style>${h}`);
await p.goto('file://'+process.cwd()+'/_t.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:o});}fs.unlinkSync('_t.html');await b.close()})()
