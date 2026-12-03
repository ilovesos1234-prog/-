const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+__dirname+'/calendar.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:__dirname+'/2027_탁상달력_B5.pdf',width:'257mm',height:'182mm',printBackground:true});
for(const i of [0,2]){await p.screenshot({path:'/tmp/claude-0/-home-user--/22df49f4-924c-5861-b6ec-4f2faf658188/scratchpad/p'+i+'.png',fullPage:true,clip:{x:0,y:971*182/257*i,width:971,height:687}});}await b.close()})();
