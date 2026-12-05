const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
await p.goto('file://'+__dirname+'/avatar.html');await p.evaluate(()=>window.ready);for(const v of ['mascot','name','rt']){await p.evaluate(v=>draw(v),v);await p.locator('#c').screenshot({path:__dirname+`/rippletoon_${v}.png`})}await b.close()})();
