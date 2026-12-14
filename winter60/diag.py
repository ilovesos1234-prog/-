# 채수학 3월 기초학력 진단평가 대비 (1회 20문항 × 30회 = 60일)
# 사용: python3 diag.py <출력폴더> [책키 ...]
import random, re, sys, importlib
from fractions import Fraction
import build
from build import (GREEN, BLUE, MAG, PURP, RED, UCOL, LOGO, cell_html, step_html, eqfmt, F, N)
import steps

# 키 → (짧은 이름, 출제 범위, 모듈들, 풀이칸 모드, 묶음)
DBOOKS = {
    "d3": ("초3 진단평가 대비", "초등 2학년 1·2학기 전 범위", ["probs_g21", "probs_g22"], "calc", "초등"),
    "d4": ("초4 진단평가 대비", "초등 3학년 1·2학기 전 범위", ["probs_g31", "probs_g32"], "calc", "초등"),
    "d5": ("초5 진단평가 대비", "초등 4학년 1·2학기 전 범위", ["probs_g41", "probs_g42"], "calc", "초등"),
    "d6": ("초6 진단평가 대비", "초등 5학년 1·2학기 전 범위", ["probs_g51", "probs_g52"], "calc", "초등"),
    "dm1": ("중1 진단평가 대비", "초등 6학년 1·2학기 전 범위", ["probs_g61", "probs_g62"], "calc", "중등"),
    "dm2": ("중2 진단평가 대비", "중학교 1학년 전 범위", ["probs_m11", "probs_m12"], "var", "중등"),
    "dm3": ("중3 진단평가 대비", "중학교 2학년 전 범위", ["probs_m21", "probs_m22"], "var", "중등"),
    "dh1": ("고1 3월 학력평가 대비", "중학교 수학 전 범위", ["probs_m11", "probs_m12", "probs_m21", "probs_m22", "probs_m31", "probs_m32"], "var", "고등"),
    "dh2": ("고2 3월 학력평가 대비", "공통수학1 · 공통수학2", ["probs_c1", "probs_c2"], "none", "고등"),
}
OPS = {"d3": "+−×"}
NMC = 14                      # 객관식 문항 수 (나머지 6문항은 단답형)
CIRC = "①②③④⑤"


def setup(lv):
    short, sub, mods, mode, grp = DBOOKS[lv]
    units = []
    for m in mods:
        units += importlib.import_module(m).UNITS
    build.LEVELS[lv] = (short, sub, units, mode)
    build.BOOKS[lv] = (short, sub, mods[0], mode, grp)
    build.OPS.update(OPS)
    return units


def buckets(units):
    """단원을 20묶음으로: 문항 번호 k는 k번째 묶음에서"""
    n = len(units)
    return [units[k * n // 20:(k + 1) * n // 20] for k in range(20)]


# ---------------- 객관식 보기 만들기 ----------------
NUM = re.compile(r"(?<![\d.])(-?\d[\d,]*(?:\.\d+)?)")
FR = re.compile(r'(\d*)<span class="fr"><span>(\d+)</span><span>(\d+)</span></span>')


def _fmt(v, like):
    if isinstance(v, Fraction):
        v = float(v)
    if "." in like:
        places = len(like.split(".")[1])
        s = f"{v:.{places}f}".rstrip("0").rstrip(".")
        return s
    v = int(v)
    return f"{v:,}" if "," in like else str(v)


def choices(ans, r):
    """정답 HTML → (보기 5개, 정답 번호) 또는 None"""
    m = list(FR.finditer(ans))
    if len(m) == 1 and not NUM.search(FR.sub("", ans)):
        w, a, b = m[0].groups()
        w, a, b = int(w or 0), int(a), int(b)
        v = w + Fraction(a, b)
        mixed = bool(w)
        cands = [w + Fraction(a + d, b) for d in (-2, -1, 1, 2) if 0 < a + d] + \
                [w + d + Fraction(a, b) for d in (-1, 1) if w + d >= 0] + [w + Fraction(a, b + 1), w + Fraction(a, b - 1) if b > 2 else None]
        cands = [c for c in cands if c is not None and c > 0 and c != v and Fraction(c).denominator != 1]
        seen, alts = set(), []
        r.shuffle(cands)
        for c in cands:
            h = F(c, mixed=mixed)
            if h not in seen and h != F(v, mixed=mixed):
                seen.add(h)
                alts.append(ans[:m[0].start()] + h + ans[m[0].end():])
        if len(alts) < 4:
            return None
        opts = [ans] + alts[:4]
    else:
        plain = re.sub(r"<[^>]+>", "", ans)
        toks = NUM.findall(plain)
        if not toks or ("<" in ans and "<sup>" not in ans) or ", " in plain:
            return None
        if len(toks) > 1 and not re.match(r"^-?\d+√\d", plain):
            return None
        tok = toks[0]
        v = Fraction(tok.replace(",", ""))
        dec = "." in tok
        step = Fraction(1, 10 ** len(tok.split(".")[1])) if dec else 1
        if not dec and v != 0:      # 큰 수는 끝자리 0에 맞춰서 (53,500 → 100씩)
            t = abs(int(v))
            while t % 10 == 0 and step * 10 * 3 <= abs(v):
                step *= 10
                t //= 10
        mags = [1, 2, 3, 5, 10] if abs(v) >= 20 * step else [1, 2, 3, 4]
        cands = [v + s * k * step for k in mags for s in (1, -1)] + [v * 2, v * 10 if abs(v) < 1000 else None,
                                                                     v / 10 if dec or v % 10 == 0 else None]
        cands = [c for c in cands if c is not None and c != v and (c > 0 or v <= 0)
                 and (dec or Fraction(c).denominator == 1)]
        r.shuffle(cands)
        seen, alts = {tok}, []
        i = ans.find(tok)
        for c in cands:
            s = _fmt(c, tok)
            if s not in seen:
                seen.add(s)
                alts.append(ans[:i] + s + ans[i + len(tok):])
            if len(alts) == 4:
                break
        if len(alts) < 4:
            return None
        opts = [ans] + alts
    # 숫자 크기 순으로 늘어놓기 (실제 시험처럼)
    def key(h):
        mm = FR.search(h)
        if mm:
            return int(mm.group(1) or 0) + Fraction(int(mm.group(2)), int(mm.group(3)))
        t = NUM.findall(re.sub(r"<[^>]+>", "", h))
        return Fraction(t[0].replace(",", "")) if t else 0
    opts.sort(key=key)
    return opts, opts.index(ans)


# ---------------- 계산형으로 바꾸기 ----------------
def to_calc(p, mode):
    eq = p["eq"]
    if mode == "calc":
        m = re.fullmatch(r"([\d,.+\-−×÷() ]+)=([\d,.]+)", eq)
        if not m or not re.search(r"[+\-−×÷]", m.group(1)):
            return None
        expr, val = m.group(1).strip(), m.group(2)
        if any(len(x.replace(",", "").split(".")[0]) > 5 for x in re.findall(r"[\d,.]+", expr + " " + val)):
            return None
        return dict(p, q=f"다음을 계산하세요.<div class='cq'>{expr}</div>", ans=val, kind="계산", fig=None,
                    eq=f"{expr}={val}")
    seg = eq.split(" → ")[0]
    if ", " in seg or not re.search(r"x", seg) or re.search(r"[yt n]", seg.replace("x", "")):
        return None
    try:
        lines = steps.solve_lines(seg)
    except Exception:
        return None
    if not lines or not re.fullmatch(r"x=-?\d+", lines[-1]):
        return None
    kind = "부등식" if re.search(r"[<>≤≥]", seg) else "방정식"
    if kind == "부등식":
        return None
    return dict(p, q=f"다음 일차방정식을 푸세요.<div class='cq'>{eqfmt(seg)}</div>", ans=lines[-1], kind="방정식 풀이",
                fig=None, eq=seg, xdef="x는 주어짐")


# ---------------- 한 회 만들기 ----------------
_ROUND = {}


def make_round(lv, n):
    if (lv, n) in _ROUND:
        return _ROUND[(lv, n)]
    units = build.LEVELS[lv][2]
    mode = build.LEVELS[lv][3]
    used = _ROUND.setdefault(("used", lv), set())
    r = random.Random(f"chae-diag-{lv}-{n}")
    items = []
    for k, bk in enumerate(buckets(units)):
        u = bk[(n - 1) % len(bk)] if len(bk) > 1 else bk[0]
        T = u[2][:]
        random.Random(f"{lv}-{u[0]}").shuffle(T)
        t = T[((n - 1) // len(bk)) % len(T)]
        for _ in range(200):
            p = t(r)
            if p["q"] + (p["fig"] or "") not in used:
                break
        used.add(p["q"] + (p["fig"] or ""))
        p["tid"] = t.__name__
        p["unit"] = u[0]
        items.append(p)
    # 계산형 4문항
    idx = list(range(20))
    r.shuffle(idx)
    nc = 0
    for i in idx:
        if nc >= 4:
            break
        c = to_calc(items[i], mode)
        if c and c["q"] not in used:
            used.add(c["q"])
            items[i] = c
            nc += 1
    # 객관식 / 단답형 나누기
    mc, sa = [], []
    for k, p in enumerate(items):
        ch = choices(p["ans"], r)
        (mc if ch else sa).append((k, p, ch))
    while len(mc) > NMC:          # 단답형이 6개가 되도록 뒤쪽 객관식을 단답형으로
        sa.append(mc.pop(r.randrange(len(mc))))
    mc.sort(key=lambda x: x[0])
    sa.sort(key=lambda x: x[0])
    out = []
    for k, p, ch in mc:
        p = dict(p)
        p["opts"], p["ci"] = ch
        out.append(p)
    for k, p, ch in sa:
        p = dict(p)
        p["opts"] = None
        out.append(p)
    _ROUND[(lv, n)] = out
    return out


def make_day(units, day, lv):
    n, half = (day + 1) // 2, (day - 1) % 2
    probs = make_round(lv, n)[half * 10: half * 10 + 10]
    ui = (n - 1) % 10
    meta = (ui, f"제 {n}회 ({'1~10' if half == 0 else '11~20'}번)", "")
    return meta, probs


# ---------------- 쪽 꾸미기 ----------------
def dcell(p, i, col, mode):
    h = cell_html(p, i, col, mode)
    if p.get("opts"):
        cl = "".join(f'<span class="{"on" if (build.TEACHER and j == p["ci"]) else ""}">{CIRC[j]} {o}</span>'
                     for j, o in enumerate(p["opts"]))
        tag = '<em class="mct">객관식</em>'
        h = h.replace('</div><div class="step">', f'</div><div class="ch5">{cl}</div><div class="step">', 1) \
            if '<div class="step">' in h else h.replace('<div class="eqbox">', f'<div class="ch5">{cl}</div><div class="eqbox">', 1)
        if build.TEACHER:
            h = h.replace('<span class="hwa">', f'<span class="hwa">{CIRC[p["ci"]]} ', 1)
    else:
        tag = '<em class="mct sa">단답형</em>'
    return h.replace('<div class="q">', f'<div class="q">{tag}', 1)


def day_page(lv, day, meta, probs, pno):
    short, sub, _, mode = build.LEVELS[lv]
    ui, uname, _ = meta
    n, half = (day + 1) // 2, (day - 1) % 2
    col = UCOL[ui]
    base = half * 10
    front = "".join(dcell(p, base + i, col, mode) for i, p in enumerate(probs[:5], 1))
    back = "".join(dcell(p, base + i, col, mode) for i, p in enumerate(probs[5:], 6))
    if half == 0:
        side = ('<div class="card tipcard"><div class="ch">시험 요령</div><div class="tipt">객관식은 답을 구한 뒤 보기에서 고르고, 단답형은 단위까지 써요!</div>'
                '<div class="howto"><span>① 문제를 끝까지 읽기</span><span>② 식 세우고 계산</span><span>③ 보기·단위 확인</span></div>'
                f'<div class="cheer">제 {n}회 시작! 오늘은 1~10번</div></div>')
        side2 = ('<div class="card reccard"><div class="ch">오늘의 기록</div>'
                 '<div class="recrow">1~10번 맞은 개수 <b></b> / 10</div>'
                 '<div class="recrow">걸린 시간 <b></b> 분</div>'
                 '<div class="recrow">헷갈린 번호 <b class="w"></b></div>'
                 '<div class="recrow">내일은 11~20번! <span class="stamp">참 잘했어요</span></div></div>')
    else:
        side = ('<div class="card tipcard"><div class="ch">채쌤 한마디</div><div class="tipt">틀린 문제는 다시 풀고, 왜 틀렸는지 한 줄로 적어 두어요.</div>'
                '<div class="howto"><span>① 천천히 읽고 밑줄</span><span>② 식 세우기</span><span>③ 답에 단위 쓰기</span></div>'
                f'<div class="cheer">제 {n}회 마무리! 11~20번</div></div>')
        side2 = ('<div class="card reccard"><div class="ch">제 ' + str(n) + '회 성적표</div>'
                 '<div class="recrow">20문항 중 맞은 개수 <b></b> / 20</div>'
                 '<div class="recrow">점수 <b></b> 점 (1문항 5점)</div>'
                 '<div class="recrow">다시 풀 번호 <b class="w"></b></div>'
                 '<div class="recrow">선생님 확인 <span class="stamp">참 잘했어요</span></div></div>')
    head = f'''<header>{LOGO}
<div class="ttl"><div class="t1">3월 진단평가 대비 30회 · {short.split(" ")[0]}</div>
<div class="t2"><span class="chip" style="background:{col}">제 {n}회</span> {sub} · {'1~10번' if half == 0 else '11~20번'}{' <span class="tchip">교사용 손풀이</span>' if build.TEACHER else ''}</div></div>
<div class="dayb" style="background:{col}"><small>DAY</small><b>{day:02d}</b></div></header>'''
    pa = f'''<section class="page day front">
<div class="tear"><span>✂ 하루 한 장(앞뒤) 뜯어서 풀어요</span></div>{head}
<div class="info"><span>이름 <u></u></span><span>날짜 <u class="s"></u>월 <u class="s"></u>일</span><span>걸린 시간 <u class="s"></u>분</span></div>
<div class="grid">{front}{side}</div>
<footer><span class="next">뒷면에 {base+6}~{base+10}번이 있어요 →</span><div class="fno">채수학교습소 · {pno}</div></footer></section>'''
    pb = f'''<section class="page day back">
<div class="tear"><span>✂ 하루 한 장(앞뒤) 뜯어서 풀어요</span></div>
<div class="bh"><span class="chip" style="background:{col}">DAY {day:02d}</span> 제 {n}회 {base+6}~{base+10}번 <small>· 뒷면</small></div>
<div class="grid">{back}{side2}</div>
<footer><span class="next">{"내일 11~20번으로 이어져요 →" if half == 0 else "제 " + str(n) + "회 끝! 채점하고 틀린 문제 다시 풀기 ✔"}</span><div class="fno">채수학교습소 · {pno+1}</div></footer></section>'''
    return pa + pb


def cover(lv):
    short, sub, units, _ = build.LEVELS[lv]
    tch = '<div class="cv-t">교사용 손풀이</div>' if build.TEACHER else ''
    return f"""<section class="page cover">
<div class="cv-top">{LOGO}<div class="slogan">가능성이 열리는 시간</div></div>
<div class="cv-badge">3월 기초학력 진단평가 대비 · 60일 완성</div>
<h1>실전 <em>30회</em><br>진단평가 대비</h1>
<div class="cv-lv">{short.split(" ")[0]} <small>{sub}</small></div>{tch}
<div class="cv-sum"><div><b>30</b>회</div><div><b>20</b>문항/회</div><div><b>600</b>문항</div></div>
<div class="cv-ops"><i style="background:{BLUE}">×</i><i style="background:{MAG}">+</i><i style="background:{PURP}">÷</i><i style="background:{GREEN}">−</i></div>
<div class="cv-name">이름 <u></u></div>
<div class="cv-foot">채수학교습소 · "수학하는 방법을 가르칩니다"</div>
</section>"""


def guide(lv):
    short, sub, units, mode = build.LEVELS[lv]
    rows = ""
    for g in range(6):
        a, b = g * 5 + 1, g * 5 + 5
        rows += (f'<tr><th style="background:{UCOL[g]}">{a}~{b}회</th><td class="l">20문항 × 5회 (객관식 · 단답형)</td>'
                 f'<td>Day {2*a-1:02d}~{2*b:02d}</td><td>{4*a-1}~{4*b+2}쪽</td></tr>')
    rows += '<tr><th style="background:#555252">부록</th><td class="l">매일 수학하면 좋은 점 · 60일 도장판</td><td>-</td><td>123쪽</td></tr>'
    if build.TEACHER:
        rows += '<tr><th style="background:#555252">정답</th><td class="l">정답표 (식 · 정답 · 단원)</td><td>-</td><td>124~133쪽</td></tr>'
    names = []
    for bk in buckets(units):
        nm = bk[0][0] if len(bk) == 1 else f"{bk[0][0]} 외"
        if nm not in names:
            names.append(nm)
    scope = "".join(f"<span>{i+1}. {x}</span>" for i, x in enumerate(names))
    return f"""<section class="page guide">
<h2>차례</h2>
<table class="toc"><tr><th>회차</th><th>내용</th><th>날짜</th><th>쪽</th></tr>{rows}</table>
<h2>출제 범위 <small>{sub} · 매회 1번부터 20번까지 단원 순서대로</small></h2>
<div class="scope">{scope}</div>
<h2>이렇게 활용해요!</h2>
<table class="gtab">
<tr><th>1회 = 2일</th><td>하루 한 장(앞뒤) 10문항. 첫날 1~10번, 다음 날 11~20번 → <b>30회 = 60일</b></td></tr>
<tr><th>문항 구성</th><td>앞쪽은 <b>객관식</b>(5개 중 고르기), 뒤쪽은 <b>단답형</b>(답 쓰기). 회마다 객관식 약 {NMC}문항, 계산·문장제 골고루</td></tr>
<tr><th>채점</th><td>1문항 5점, 100점 만점. 80점 이상 ★★★, 60~75점 ★★, 55점 이하 ★</td></tr>
<tr><th>오답</th><td>틀린 문제는 다시 풀고 '왜 틀렸는지' 한 줄 적기. 같은 단원 번호를 다음 회에서 꼭 맞혀 봐요!</td></tr>
</table>
</section>"""


def back_cover(lv):
    series = "".join(f'<span class="{"on" if k == lv else ""}">{v[0].split(" ")[0]}</span>' for k, v in DBOOKS.items())
    return f"""<section class="page backc">
<div class="bc-series"><div class="bc-st">3월 진단평가 대비 30회 시리즈</div><div class="bc-s">{series}</div></div>
<div class="bc-mid">
<div class="bc-slogan">가능성이 열리는 시간</div>
<div class="bc-logo">{LOGO}</div>
<div class="bc-main">"수학하는 방법을 가르칩니다"</div>
</div>
<div class="bc-info">
<div><b>채수학교습소</b></div>
<div><em>전화</em> 010-8677-2263</div>
<div><em>주소</em> 대구 수성구 범어동 261-33 4층 (수성구청역 2번 출구)</div>
<div><em>블로그</em> blog.naver.com/chaemath2263</div>
<div class="bc-reg">교습소 등록번호: 교재2015-225</div>
</div>
</section>"""


def answers(lv, days, start_pno):
    pages, block = [], []
    for d, (meta, probs) in enumerate(days, 1):
        n, half = (d + 1) // 2, (d - 1) % 2
        rows = "".join(
            f'<tr><td>{half*10+i}</td><td class="e">{eqfmt(p["eq"])}</td>'
            f'<td class="a">{(CIRC[p["ci"]] + " ") if p.get("opts") else ""}{p["ans"]}</td><td class="k">{p.get("unit", p["kind"])}</td></tr>'
            for i, p in enumerate(probs, 1))
        block.append(f'<div class="ablk"><div class="ah">제 {n}회 <small>{half*10+1}~{half*10+10}번</small></div>'
                     f'<table class="atab"><tr><th>번</th><th>식</th><th>정답</th><th>단원</th></tr>{rows}</table></div>')
    per = 6
    for i in range(0, len(block), per):
        pno = start_pno + i // per
        pages.append(f'<section class="page anspage"><div class="anh">{LOGO}<h2>정답표 <small>식 · 정답 · 단원</small></h2></div>'
                     f'<div class="agrid">{"".join(block[i:i+per])}</div><div class="fno2">채수학교습소 · {pno}</div></section>')
    return pages


EXTRA_CSS = """
.ch5 { display: flex; flex-wrap: wrap; gap: 0.6mm 3.2mm; margin: 1.2mm 0 0 9mm; font-size: 9.4pt; color: #333; }
.ch5 span { white-space: nowrap; }
.ch5 span.on { color: #B34888; font-weight: 800; border: 0.35mm solid #B34888; border-radius: 2mm; padding: 0 1mm; }
.ch5 .fr { font-size: 0.85em; }
.mct { font-style: normal; display: inline-block; font-size: 7pt; color: #fff; background: #84AC26; border-radius: 2mm; padding: 0 1.6mm; margin-right: 1.2mm; vertical-align: 1px; line-height: 1.6; }
.mct.sa { background: #028AB9; }
.cq { font-size: 12.5pt; font-weight: 700; margin: 1.2mm 0 0 2mm; letter-spacing: 0.3px; }
.scope { display: grid; grid-template-columns: 1fr 1fr; gap: 1mm 6mm; font-size: 9.5pt; margin: 0 2mm 4mm; color: #333; }
"""


def make(lv, teacher):
    setup(lv)
    build.set_edition(False)
    build.TEACHER, build.CUR = teacher, lv
    units = build.LEVELS[lv][2]
    days = [make_day(units, d, lv) for d in range(1, 61)]
    pages = [cover(lv), guide(lv)]
    for d, (meta, probs) in enumerate(days, 1):
        pages.append(day_page(lv, d, meta, probs, 2 * d + 1))
    pages.append(build.benefits(123))
    if teacher:
        pages += answers(lv, days, 124)
    pages.append(back_cover(lv))
    return (f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><style>{build.CSS}{EXTRA_CSS}</style></head>'
            f'<body>{"".join(pages)}</body></html>')


if __name__ == "__main__":
    out = sys.argv[1]
    for lv in sys.argv[2:] or DBOOKS:
        open(f"{out}/{lv}.html", "w", encoding="utf-8").write(make(lv, False))
        open(f"{out}/{lv}_t.html", "w", encoding="utf-8").write(make(lv, True))
        print("ok", lv)
