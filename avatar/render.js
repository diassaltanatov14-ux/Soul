const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1024,height:1024}});
await p.goto('file://'+__dirname+'/avatar.html');for(const v of ['orange','dark','cream']){await p.evaluate(v=>draw(v),v);await p.locator('#c').screenshot({path:__dirname+`/claude_avatar_${v}.png`})}await b.close()})();
