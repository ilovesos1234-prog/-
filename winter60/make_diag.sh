#!/bin/bash
# 3월 진단평가 대비 30회: ./make_diag.sh [책키 ...]
set -e
cd "$(dirname "$0")"
O=${OUT:-/tmp/w60diag}; mkdir -p "$O"
KEYS="$@"; [ -z "$KEYS" ] && KEYS=$(python3 -c "import diag; print(' '.join(diag.DBOOKS))")
python3 diag.py "$O" $KEYS
ARGS=""; for k in $KEYS; do ARGS="$ARGS $k ${k}_t"; done
node render.js "$O" $ARGS
python3 - "$O" $KEYS <<'PY'
import sys, shutil, os, diag
O = sys.argv[1]
for k in sys.argv[2:]:
    short, sub, mods, mode, grp = diag.DBOOKS[k]
    d = os.path.join("pdf_diag", grp); os.makedirs(d, exist_ok=True)
    shutil.copy(f"{O}/{k}.pdf", f"{d}/{short} 30회_학생용.pdf")
    shutil.copy(f"{O}/{k}_t.pdf", f"{d}/{short} 30회_교사용 손풀이.pdf")
    print("저장:", d, short)
PY
