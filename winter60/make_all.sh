#!/bin/bash
# 사용: ./make_all.sh [책키 ...]   (없으면 모듈이 있는 책 전부)
set -e
cd "$(dirname "$0")"
O=${OUT:-/tmp/w60build}; mkdir -p "$O"
KEYS="$@"
if [ -z "$KEYS" ]; then
  KEYS=$(python3 -c "
import build, os
print(' '.join(k for k,v in build.BOOKS.items() if os.path.exists(v[2]+'.py')))")
fi
if [ -n "$SUMMER" ]; then python3 build.py --summer "$O" $KEYS; else python3 build.py "$O" $KEYS; fi
ARGS=""; for k in $KEYS; do ARGS="$ARGS $k ${k}_t"; done
node render.js "$O" $ARGS
python3 - "$O" $KEYS <<'PY'
import sys, shutil, os, build
O = sys.argv[1]
S = bool(os.environ.get("SUMMER"))
root, nd = ("pdf_summer", 30) if S else ("pdf", 60)
for k in sys.argv[2:]:
    short, sub, mod, mode, grp = build.BOOKS[k]
    d = os.path.join(root, grp); os.makedirs(d, exist_ok=True)
    shutil.copy(f"{O}/{k}.pdf", f"{d}/{short} 문장제 {nd}일_학생용.pdf")
    shutil.copy(f"{O}/{k}_t.pdf", f"{d}/{short} 문장제 {nd}일_교사용 손풀이.pdf")
    print("저장:", d, short)
PY
