const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/posts.html');await p.evaluate(()=>window.ready);
for(let n=1;n<=7;n++){await p.evaluate(n=>draw(n),n);await p.locator('#c').screenshot({path:__dirname+`/images/post_${n}.png`})}await b.close()})();
