"""템플릿 모듈 검사: python3 check.py probs_xxx
- UNITS 10개, 단원마다 템플릿 4개 이상
- 템플릿마다 300번 실행: 예외 없음, 필수 키, 이상한 글자(None, {, }, nan) 없음
- 같은 템플릿에서 서로 다른 문제가 충분히 나오는지
- 그림(fig) 있는 템플릿 비율
- steps.solve_lines(eq)가 터지지 않는지
"""
import sys, random, importlib, re
import steps

mod = importlib.import_module(sys.argv[1])
U = mod.UNITS
errs = []
if len(U) != 10:
    errs.append(f"UNITS 개수 {len(U)} (10이어야 함)")
nfig = ntpl = 0
for ui, (title, tip, T) in enumerate(U):
    if len(T) < 4:
        errs.append(f"Part{ui+1} {title}: 템플릿 {len(T)}개 (4개 이상)")
    for t in T:
        ntpl += 1
        qs = set(); hasfig = False
        for s in range(300):
            r = random.Random(s * 7919 + ui)
            try:
                p = t(r)
            except Exception as e:
                errs.append(f"{t.__name__} seed{s}: {type(e).__name__} {e}"); break
            for k in ("q", "eq", "ans", "kind"):
                if not p.get(k) and p.get(k) != 0:
                    errs.append(f"{t.__name__}: '{k}' 비어 있음"); break
            txt = re.sub(r"<[^>]+>", "", f'{p["q"]} {p["ans"]}')
            if re.search(r"None|nan|\{|\}|inf\b|\[|\]", txt):
                errs.append(f"{t.__name__}: 이상한 글자 → {txt[:80]}")
            if re.search(r"\d\.\d{4,}", txt):
                errs.append(f"{t.__name__}: 긴 소수 → {txt[:80]}")
            try:
                steps.solve_lines(p["eq"])
            except Exception as e:
                errs.append(f"{t.__name__}: steps 오류 {e}")
            qs.add(p["q"] + str(p.get("fig"))); hasfig |= p.get("fig") is not None
        if len(qs) < 5:
            errs.append(f"{t.__name__}: 서로 다른 문제가 {len(qs)}개뿐 (5개 이상)")
        nfig += hasfig
seen = set()
for e in errs:
    if e.split(":")[0] not in seen:
        print("❌", e)
    seen.add(e.split(":")[0])
print(f"템플릿 {ntpl}개, 그림 있는 템플릿 {nfig}개, 오류 {len(errs)}건")
sys.exit(1 if errs else 0)
