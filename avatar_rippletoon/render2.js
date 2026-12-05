const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2560,height:1440}});
await p.goto('file://'+__dirname+'/v2.html');await p.evaluate(()=>window.ready);
for(const v of ['avatar_r','avatar_drop','cover']){await p.evaluate(v=>draw(v),v);await p.locator('#c').screenshot({path:__dirname+`/rippletoon_${v}.png`})}await b.close()})();
