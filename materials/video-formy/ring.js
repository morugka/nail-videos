const { chromium } = require('playwright'); const [out,x,y,r]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(`<html><body style="margin:0;background:transparent"><div style="position:absolute;left:${x-r}px;top:${y-r}px;width:${2*r}px;height:${2*r}px;border-radius:50%;border:6px solid #e9c98a;box-shadow:0 0 18px rgba(0,0,0,.6)"></div></body></html>`);
await p.screenshot({path:out,omitBackground:true});await b.close();})();
