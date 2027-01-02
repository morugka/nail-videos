const {chromium}=require('playwright');(async()=>{const [f,o]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:o,preferCSSPageSize:true,printBackground:true});await b.close()})();
