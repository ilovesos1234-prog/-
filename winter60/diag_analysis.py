# 3월 진단평가 대비 30회 · 분석표 HTML (책 9권을 한 파일에)
# 사용: python3 diag_analysis.py <출력.html>
import json, re, sys
import diag

data = {}
for lv, (short, sub, mods, mode, grp) in diag.DBOOKS.items():
    diag.setup(lv)
    units, rounds = [], []
    for n in range(1, 31):
        row = []
        for p in diag.make_round(lv, n):
            u = re.sub(r"<[^>]+>", "", p.get("unit", p["kind"]))
            if u not in units:
                units.append(u)
            row.append([units.index(u), 1 if p.get("opts") else 0])
        rounds.append(row)
    # 단원은 교과서 순서대로
    order = []
    for m in mods:
        for u in __import__(m).UNITS:
            if u[0] in units and u[0] not in order:
                order.append(u[0])
    order += [u for u in units if u not in order]
    remap = [order.index(u) for u in units]
    rounds = [[[remap[a], b] for a, b in row] for row in rounds]
    data[short] = {"sub": sub, "units": order, "r": rounds}

HTML = r"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>채수학 3월 진단평가 대비 30회 · 분석표</title>
<style>
:root{--t:#5E7D1B;--td:#3F5612;--ts:#F1F6E4;--tl:#C9DBA0;--r:#E72827}
*{box-sizing:border-box}body{margin:0;font-family:"Malgun Gothic","Noto Sans KR",sans-serif;color:#222;background:#f5f6f4}
.wrap{max-width:1080px;margin:0 auto;padding:16px}
header{background:var(--t);color:#fff;border-radius:12px;padding:14px 18px}
header h1{font-size:20px;margin:0}header small{opacity:.92}
.bar{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0;align-items:center}
.bar label{font-weight:700;color:var(--td);font-size:14px}
select,input[type=text]{font-size:15px;padding:6px 8px;border:1.5px solid var(--tl);border-radius:8px}
button{font-size:14px;padding:7px 12px;border:0;border-radius:8px;background:var(--t);color:#fff;font-weight:700;cursor:pointer}
button.g{background:#888}
.card{background:#fff;border-radius:12px;padding:14px;margin:12px 0;box-shadow:0 1px 3px #0001}
.card h2{font-size:16px;color:var(--td);margin:0 0 10px;border-left:5px solid var(--t);padding-left:8px}
.card h2 small{font-weight:400;color:#777}
.rrow{display:flex;gap:6px;align-items:center;border-bottom:1px dashed var(--tl);padding:4px 0}
.rrow .nm{width:54px;flex:none;font-weight:700;font-size:13px;color:var(--td)}
.rrow .sc{width:62px;flex:none;text-align:right;font-weight:800;font-size:14px}
.qs{display:flex;flex-wrap:wrap;gap:3px;flex:1}
.q{width:38px;height:34px;border:1px solid #ddd;border-radius:6px;background:#fff;color:#999;font-size:10px;line-height:1;padding:2px 0;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center}
.q b{font-size:15px;color:#333}
.q.mc{border-top:3px solid #84AC26}.q.sa{border-top:3px solid #028AB9}
.q.o{background:#d7f0c2}.q.x{background:#fde2df}
.q.o b{color:#2e8b2e}.q.x b{color:#E72827}
.hint{font-size:12px;color:#777;margin-top:8px;line-height:1.6}
.kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.kpi div{background:var(--ts);border-radius:10px;padding:10px;text-align:center}
.kpi b{display:block;font-size:24px;color:var(--td)}.kpi span{font-size:12px;color:#555}
.bars .row{display:flex;align-items:center;gap:8px;margin:4px 0;font-size:13px}
.bars .nm{width:300px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bars .tr{flex:1;background:#eee;border-radius:6px;height:16px}
.bars .fl{display:block;height:100%;border-radius:6px}
.bars .v{width:120px;text-align:right;font-weight:700}
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.two .bars .nm{width:60px}
ul.adv{margin:6px 0 0 18px;padding:0;line-height:1.8;font-size:14px}
.tag{display:inline-block;padding:1px 6px;border-radius:5px;color:#fff;font-size:11px;margin-right:4px}
@media(max-width:640px){.kpi{grid-template-columns:repeat(2,1fr)}.bars .nm{width:130px}.two{grid-template-columns:1fr}.q{width:30px}}
@media print{body{background:#fff}.noprint,#input{display:none!important}.wrap{padding:0}.card{box-shadow:none;border:1px solid #ddd;break-inside:avoid}
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
</style></head><body><div class="wrap">
<header><h1>3월 진단평가 대비 30회 · 분석표</h1><small>문항마다 ○/✕를 누르면 바로 분석표가 나옵니다 · 1회 20문항 · 1문항 5점 · 80점 이상 ★★★, 60~75점 ★★, 55점 이하 ★ · 채수학교습소</small></header>
<div class="bar noprint">
<label>학생</label><input type="text" id="stu" placeholder="이름" style="width:110px">
<label>책</label><select id="book"></select>
<button onclick="allO()">이 회 모두 ○</button><button class="g" onclick="clearAll()">이 책 비우기</button><button onclick="window.print()">🖨 인쇄 / PDF</button>
</div>
<div class="card" id="input"><h2>채점 넣기 <small>— 칸을 누를 때마다 빈칸 → ○ → ✕</small></h2>
<div class="hint"><span class="tag" style="background:#84AC26">초록 줄</span>객관식 <span class="tag" style="background:#028AB9">파란 줄</span>단답형 · 칸 아래 글자는 단원 첫 글자예요. 마지막으로 누른 회가 '이 회 모두 ○'의 대상이에요.</div>
<div id="grid"></div>
<div class="hint">입력은 이 컴퓨터(브라우저)에 학생·책마다 저장됩니다. 🖨 로 분석표만 인쇄할 수 있어요.</div></div>
<div id="report"></div></div>
<script>
const DATA=__DATA__;
const SHORT="3월 진단평가 30회";
const $=s=>document.querySelector(s);
const bookSel=$('#book');Object.keys(DATA).forEach(k=>{const o=document.createElement('option');o.value=k;o.textContent=k+' ('+DATA[k].sub+')';bookSel.appendChild(o)});
let lastR=1;
function key(){return 'chaemath-an|'+SHORT+'|'+($('#stu').value.trim()||'_')+'|'+bookSel.value}
function load(){try{return JSON.parse(localStorage.getItem(key()))||{}}catch(e){return {}}}
function store(d){localStorage.setItem(key(),JSON.stringify(d));localStorage.setItem('chaemath-an-last|'+SHORT,JSON.stringify({stu:$('#stu').value,book:bookSel.value}))}
function clearAll(){if(confirm('이 학생·이 책의 채점을 모두 지울까요?')){localStorage.removeItem(key());draw()}}
function allO(){const d=load();for(let i=1;i<=20;i++)d[lastR+'-'+i]='o';store(d);draw()}
function score(d,r){let c=0,n=0;for(let i=1;i<=20;i++){const v=d[r+'-'+i];if(v){n++;if(v==='o')c++}}return [c,n]}
function draw(){
 const B=DATA[bookSel.value],d=load();
 $('#grid').innerHTML=B.r.map((row,ri)=>{const r=ri+1,[c,n]=score(d,r);
  return '<div class="rrow"><div class="nm">'+String(r).padStart(2,'0')+'회</div><div class="qs">'+row.map((q,qi)=>{const v=d[r+'-'+(qi+1)]||'';
   return '<button class="q '+(q[1]?'mc':'sa')+' '+v+'" data-k="'+r+'-'+(qi+1)+'" title="'+(qi+1)+'번 · '+B.units[q[0]]+(q[1]?' · 객관식':' · 단답형')+'"><b>'+(v==='o'?'○':v==='x'?'✕':(qi+1))+'</b>'+B.units[q[0]].slice(0,2)+'</button>'}).join('')+
   '</div><div class="sc">'+(n?(c*5)+'점':'')+'</div></div>'}).join('');
 document.querySelectorAll('#grid .q').forEach(b=>b.onclick=()=>{const d=load(),k=b.dataset.k,v=d[k]||'';
  d[k]=v===''?'o':v==='o'?'x':'';if(!d[k])delete d[k];lastR=+k.split('-')[0];store(d);draw()});
 report();
}
function bar(nm,p,txt){const c=p>=80?'#5bb85b':p>=60?'#e8b730':'#E72827';
 return '<div class="row"><span class="nm" title="'+nm+'">'+nm+'</span><span class="tr"><span class="fl" style="width:'+p+'%;background:'+c+'"></span></span><span class="v">'+txt+'</span></div>'}
function report(){
 const B=DATA[bookSel.value],d=load(),stu=$('#stu').value.trim()||'학생';
 const seq=[],U=B.units.map(()=>[0,0]),T=[[0,0],[0,0]],Q=Array.from({length:20},()=>[0,0]);
 B.r.forEach((row,ri)=>{const r=ri+1,[c,n]=score(d,r);if(n)seq.push([r,c*5,n]);
  row.forEach((q,qi)=>{const v=d[r+'-'+(qi+1)];if(!v)return;const ok=v==='o'?1:0;U[q[0]][0]+=ok;U[q[0]][1]++;T[q[1]][0]+=ok;T[q[1]][1]++;Q[qi][0]+=ok;Q[qi][1]++})});
 if(!seq.length){$('#report').innerHTML='<div class="card"><h2>분석표</h2>채점을 넣으면 여기에 분석표가 나옵니다.</div>';return}
 const full=seq.filter(x=>x[2]===20),avg=full.length?full.reduce((a,x)=>a+x[1],0)/full.length:null;
 const good=full.filter(x=>x[1]>=80).length,best=full.length?Math.max(...full.map(x=>x[1])):0;
 let h='<div class="card"><h2>'+stu+' · '+bookSel.value+' 분석표 <small>'+B.sub+' · '+new Date().toLocaleDateString('ko-KR')+'</small></h2>'+
  '<div class="kpi"><div><b>'+(avg===null?'—':avg.toFixed(1)+'점')+'</b><span>평균 점수 (다 푼 회)</span></div><div><b>'+full.length+' / 30</b><span>다 푼 회</span></div>'+
  '<div><b>'+good+'</b><span>80점 이상 (★★★)</span></div><div><b>'+best+'점</b><span>최고 점수</span></div></div></div>';
 const st=[0,0,0,0];full.forEach(x=>st[x[1]>=80?3:x[1]>=60?2:1]++);
 h+='<div class="card"><h2>별 세기 · 문항 형식</h2><div class="two"><div style="font-size:15px;line-height:2"><span style="color:#E0A800;font-size:20px">★★★</span> '+st[3]+'회 &nbsp; <span style="color:#E0A800;font-size:20px">★★</span> '+st[2]+'회 &nbsp; <span style="color:#E0A800;font-size:20px">★</span> '+st[1]+'회</div><div class="bars">'+
  ['단답형','객관식'].map((nm,i)=>T[i][1]?bar(nm,T[i][0]/T[i][1]*100,Math.round(T[i][0]/T[i][1]*100)+'% <small style="color:#999">('+T[i][0]+'/'+T[i][1]+')</small>'):'').reverse().join('')+'</div></div></div>';
 h+='<div class="card"><h2>단원별 정답률 <small>— 교과서 순서</small></h2><div class="bars">'+B.units.map((u,i)=>U[i][1]?
  bar(u,U[i][0]/U[i][1]*100,Math.round(U[i][0]/U[i][1]*100)+'% <small style="color:#999">('+U[i][0]+'/'+U[i][1]+')</small>'):
  '<div class="row"><span class="nm">'+u+'</span><span class="tr"></span><span class="v" style="color:#aaa">—</span></div>').join('')+'</div></div>';
 const W=900,H=220,P=34,n=seq.length,Y=v=>H-P-v*(H-2*P)/100,X=i=>P+(n>1?i*(W-2*P)/(n-1):(W-2*P)/2);
 let svg='<svg viewBox="0 0 '+W+' '+H+'" width="100%"><rect x="'+P+'" y="'+Y(100)+'" width="'+(W-2*P)+'" height="'+(Y(80)-Y(100))+'" fill="#eaf6dc"/>';
 for(let s=0;s<=100;s+=20)svg+='<line x1="'+P+'" x2="'+(W-P)+'" y1="'+Y(s)+'" y2="'+Y(s)+'" stroke="#e5e5e5"/><text x="4" y="'+(Y(s)+4)+'" font-size="11" fill="#888">'+s+'</text>';
 svg+='<polyline fill="none" stroke="var(--t)" stroke-width="2.5" points="'+seq.map((x,i)=>X(i)+','+Y(x[1])).join(' ')+'"/>';
 svg+=seq.map((x,i)=>'<circle cx="'+X(i)+'" cy="'+Y(x[1])+'" r="4.5" fill="'+(x[1]>=80?'#3a9a3a':x[1]>=60?'#e8b730':'#E72827')+'"><title>'+x[0]+'회 : '+x[1]+'점'+(x[2]<20?' (채점 '+x[2]+'문항)':'')+'</title></circle><text x="'+X(i)+'" y="'+(H-10)+'" font-size="10" fill="#999" text-anchor="middle">'+x[0]+'</text>').join('');
 svg+='</svg>';
 h+='<div class="card"><h2>점수 흐름 <small>— 회차 차례대로 (초록 띠 = 80점 이상)</small></h2>'+svg+'</div>';
 const adv=[],weak=B.units.map((u,i)=>[u,U[i]]).filter(x=>x[1][1]>=2&&x[1][0]/x[1][1]<0.7).sort((a,b)=>a[1][0]/a[1][1]-b[1][0]/b[1][1]);
 weak.slice(0,4).forEach(x=>adv.push('<b>'+x[0]+'</b> — 정답률 '+Math.round(x[1][0]/x[1][1]*100)+'%. 교과서 그 단원 개념을 다시 보고, 틀린 문제를 식부터 다시 세워요.'));
 if(T[0][1]>=5&&T[1][1]>=5&&T[0][0]/T[0][1]<T[1][0]/T[1][1]-0.15)adv.push('단답형 정답률이 객관식보다 낮아요 — 계산 실수와 단위 빠뜨림을 점검해요.');
 if(full.length>=6){const a=full.slice(0,Math.floor(full.length/2)),b=full.slice(Math.floor(full.length/2));const ma=a.reduce((s,x)=>s+x[1],0)/a.length,mb=b.reduce((s,x)=>s+x[1],0)/b.length;
  if(mb<ma-5)adv.push('앞쪽 평균 '+ma.toFixed(0)+'점 → 뒤쪽 '+mb.toFixed(0)+'점. 틀린 단원을 먼저 복습하고 다음 회로 가요.');
  else if(mb>ma+5)adv.push('앞쪽 평균 '+ma.toFixed(0)+'점 → 뒤쪽 '+mb.toFixed(0)+'점 — 점점 좋아지고 있어요! 👍')}
 const gaps=[];for(let r=1;r<=(seq.length?seq[seq.length-1][0]:0);r++)if(!seq.find(x=>x[0]===r))gaps.push(r+'회');
 if(gaps.length)adv.push('빠진 회: '+gaps.slice(0,8).join(', ')+(gaps.length>8?' …':'')+' — 밀린 것부터 채워요.');
 if(!adv.length)adv.push('아주 좋아요! 3월 진단평가도 자신 있게 봐요.');
 h+='<div class="card"><h2>채쌤의 처방</h2><ul class="adv">'+adv.map(a=>'<li>'+a+'</li>').join('')+'</ul></div>';
 h+='<div class="card" style="text-align:center;color:#888;font-size:12px">채수학교습소 | 생각이 다른 수학, 채수학 | ☎ 010-8677-2263 | 교습소 등록번호: 교재2015-225</div>';
 $('#report').innerHTML=h;
}
try{const l=JSON.parse(localStorage.getItem('chaemath-an-last|'+SHORT));if(l){$('#stu').value=l.stu||'';if(DATA[l.book])bookSel.value=l.book}}catch(e){}
bookSel.onchange=draw;$('#stu').onchange=draw;draw();
</script></body></html>"""

open(sys.argv[1], "w", encoding="utf-8").write(HTML.replace("__DATA__", json.dumps(data, ensure_ascii=False)))
print("ok", sys.argv[1], {k: len(v["units"]) for k, v in data.items()})
