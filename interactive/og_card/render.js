// Render the social preview card: node render.js "$PWD/og.html" ../og.png (1200x630, deviceScaleFactor 1).
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:1});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(1500);
const f=await p.evaluate(()=>document.fonts.check('600 76px Spectral'));console.log('spectral',f);
await p.screenshot({path:process.argv[3]});await b.close();})();
