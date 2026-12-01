# usage: python3 -I mkn.py "<칸>" <code>   -> nbatches/<code>NN.json (one item per exam PDF; skips 2026 files and ones already done)
import os,json,sys
B='/home/user/-/_원본/2025_누리기출'; S='/tmp/claude-0/-home-user/84d60132-5d48-57e1-a9e4-40c41bc5565d/scratchpad/site/nbatches'
k,code=sys.argv[1],sys.argv[2]; R=f'{B}/{k}'; ex=[]; skip=0
for d in sorted(os.listdir(R)):
  p=f'{R}/{d}'
  if not os.path.isdir(p): continue
  fs=os.listdir(p)
  for f in sorted(fs):
    if not f.endswith(' (시험지·편집가능).pdf'): continue
    t=f[:-len(' (시험지·편집가능).pdf')]
    if t.startswith('2026 '): skip+=1; continue
    if f'{t} (적중리포트).pdf' in fs: continue
    ex.append(dict(dir=p,exam=d,pdf=f,title=t))
for old in os.listdir(S):
  if old.startswith(code) and old[len(code):-5].isdigit(): os.remove(f'{S}/{old}')
n=0
for i in range(0,len(ex),15):
  n+=1; json.dump(ex[i:i+15],open(f'{S}/{code}{n:02d}.json','w'),ensure_ascii=False,indent=1)
print(k,len(ex),'exams',n,'batches; skipped 2026:',skip)
