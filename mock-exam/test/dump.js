const fs=require('fs'),path=require('path'),vm=require('vm');const dir=path.join(__dirname,'..');
const ctx={console};ctx.globalThis=ctx;vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(dir,'core.js'),'utf8'),ctx);
for(const f of fs.readdirSync(path.join(dir,'units')).sort()) vm.runInContext(fs.readFileSync(path.join(dir,'units',f),'utf8'),ctx);
const [g,w,L,s]=process.argv.slice(2);const t=ctx.CM.build(g,+w,+L,s||'A');
const st=h=>String(h).replace(/<span class="fr"><span>(.*?)<\/span><span>(.*?)<\/span><\/span>/g,'($1/$2)').replace(/<sup>(.*?)<\/sup>/g,'^$1').replace(/<svg.*?<\/svg>/g,'[그림]').replace(/<br>/g,' ').replace(/<[^>]+>/g,'');
console.log(t.gradeName,t.range);t.items.forEach(it=>console.log(it.no,`[${it.unitName}]`,st(it.q),'|',it.choices.map((c,i)=>(i+1===it.ans?'*':'')+st(c)).join(' / '),' ## ',st(it.e)));
