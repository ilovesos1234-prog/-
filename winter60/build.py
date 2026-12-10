# 채수학 겨울방학 60일 문장제 - HTML 생성
import random, sys, json, html
from common import *
import importlib, steps

# 책 목록: 키 → (짧은 이름, 부제, 모듈, 풀이칸 모드, 시리즈)
BOOKS = {
    "elem": ("초등 기초", "초등 3~6학년 기초", "probs_e", "calc", "기초"),
    "mid": ("중등 기초", "중1~중2 기초", "probs_m", "var", "기초"),
    "high": ("고등 기초", "고1~고2 기초", "probs_h", "none", "기초"),
}
for g in range(1, 7):
    for t in (1, 2):
        BOOKS[f"g{g}{t}"] = (f"초등 {g}-{t}", f"초등학교 {g}학년 {t}학기", f"probs_g{g}{t}", "calc", "초등")
for g in range(1, 4):
    for t in (1, 2):
        BOOKS[f"m{g}{t}"] = (f"중등 {g}-{t}", f"중학교 {g}학년 {t}학기", f"probs_m{g}{t}", "var", "중등")
for k, n, sub in [("c1", "공통수학1", "고등 공통과목"), ("c2", "공통수학2", "고등 공통과목"), ("alg", "대수", "고등 일반선택"),
                  ("cal1", "미적분Ⅰ", "고등 일반선택"), ("stat", "확률과 통계", "고등 일반선택"),
                  ("cal2", "미적분Ⅱ", "고등 진로선택"), ("geo", "기하", "고등 진로선택")]:
    BOOKS[k] = (n, sub, f"probs_{k}", "none", "고등")

# 학년별로 아직 안 배운 연산 기호는 칸에서 뺌
OPS = {"g11": "+−", "g12": "+−", "g21": "+−×", "g22": "+−×"}


class _Levels(dict):
    def __missing__(self, k):
        short, sub, mod, mode, _ = BOOKS[k]
        v = (short, sub, importlib.import_module(mod).UNITS, mode)
        self[k] = v
        return v


LEVELS = _Levels()
CUR = None
UCOL = [GREEN, BLUE, MAG, PURP, "#E39B1B", GREEN, BLUE, MAG, PURP, "#E39B1B"]


def has_fig(t):
    return t(random.Random(1))["fig"] is not None


def make_day(units, day, lv):
    r = random.Random(f"chae-s-{lv}-{day}" if SUMMER else f"chae-{lv}-{day}")
    avoid = (winter_qs(lv, units) | USED) if SUMMER else set()
    if day <= ND - 10:
        ui = (day - 1) // NP
        T = units[ui][2][:]
        r.shuffle(T)
        picks = [T[i % len(T)] for i in range(10)]
        nofig = [t for t in T if not has_fig(t)]
        seen = 0
        maxfig = 1 if lv in ("elem", "mid", "high") else 4   # 기초 3권은 예전 그대로
        for i, t in enumerate(picks):
            if has_fig(t):
                seen += 1
                if seen > maxfig and nofig:
                    picks[i] = nofig[i % len(nofig)]
        meta = (ui, units[ui][0], units[ui][1])
    else:
        picks = []
        nfig = 0
        for u in units:
            cand = u[2][:]
            if nfig >= (2 if lv in ("elem", "mid", "high") else 4):
                cand = [t for t in cand if not has_fig(t)] or cand
            t = r.choice(cand)
            nfig += has_fig(t)
            picks.append(t)
        meta = (10, "종합 복습", "문제를 끝까지 읽고 '구하는 것'에 밑줄부터 그어요!")
    pools = [units[ui][2]] * 10 if day <= ND - 10 else [u[2] for u in units]
    probs, texts = [], set()
    for t, pool in zip(picks, pools):
        ok = False
        for _ in range(300 if SUMMER else 50):
            p = t(r)
            key = p["q"] + (p["fig"] or "")
            if p["q"] not in texts and key not in avoid:
                ok = True
                break
        if SUMMER and not ok:      # 이 유형은 새 문제가 바닥남 → 같은 단원의 다른 유형
            others = [o for o in pool if o is not t and has_fig(o) == has_fig(t)] + \
                     [o for o in pool if o is not t and has_fig(o) != has_fig(t)]
            r.shuffle(others)
            for o in others:
                for _ in range(100):
                    p2 = o(r)
                    k2 = p2["q"] + (p2["fig"] or "")
                    if p2["q"] not in texts and k2 not in avoid:
                        t, p, key, ok = o, p2, k2, True
                        break
                if ok:
                    break
        texts.add(p["q"])
        if SUMMER:
            USED.add(key)
        p["q0"] = key
        p["tid"] = t.__name__
        if day <= 10:
            p["q"] = chunk(p["q"])
        probs.append(p)
    return meta, probs


TEACHER = False
# 판: 겨울(60일) / 여름(30일)
SUMMER = False
ND, NP = 60, 5          # 전체 일수, Part 하나의 일수


def set_edition(summer):
    global SUMMER, ND, NP
    SUMMER = summer
    ND, NP = (30, 2) if summer else (60, 5)


def ed_name():
    return "여름방학 30일 문장제" if SUMMER else "겨울방학 60일 문장제"


_WINTER_Q = {}
USED = set()          # 여름판: 책 안에서 이미 쓴 문제


def winter_qs(lv, units):
    """여름판 문제가 겨울판과 겹치지 않게 겨울판 문제 문장 모음"""
    if lv not in _WINTER_Q:
        global SUMMER, ND, NP
        save = (SUMMER, ND, NP)
        set_edition(False)
        qs = set()
        for d in range(1, 61):
            for p in make_day(units, d, lv)[1]:
                qs.add(p["q0"])
        SUMMER, ND, NP = save
        _WINTER_Q[lv] = qs
    return _WINTER_Q[lv]

XDEF = {
    "m1": "x 없이 바로 계산", "m2": "x는 문제에서 정해 줌", "m9": "x, y는 문제에서 정해 줌", "m10": "x 없이 경우 세기",
    "m3_1": "가장 작은 수를 x", "m3_2": "x년 후", "m3_3": "사과 x개", "m3_4": "어떤 수를 x", "m3_5": "학생 x명", "m3_6": "작은 홀수를 x",
    "m4_1": "올라간 거리 x km", "m4_2": "형이 걸은 시간 x분", "m4_3": "만나는 시간 x분", "m4_4": "원가 x원", "m4_5": "기차 길이 x m",
    "m5_1": "x분 동안 y L", "m5_2": "x명이면 y일", "m5_3": "B가 x바퀴", "m5_4": "표의 x, y", "m5_5": "1분에 x L, y분", "m5_6": "x m의 무게 y g",
    "m6_1": "닭 x, 토끼 y", "m6_2": "어른 x, 어린이 y", "m6_3": "2점슛 x, 3점슛 y", "m6_4": "큰 수 x, 작은 수 y", "m6_5": "사과 x원, 배 y원", "m6_6": "100원 x개, 500원 y개",
    "m7_1": "십의 자리 x, 일의 자리 y", "m7_2": "걸은 거리 x, 뛴 거리 y", "m7_3": "진한 쪽 y g, 연한 쪽 x g", "m7_4": "작년 남 x, 여 y", "m7_5": "학생 x, 의자 y", "m7_6": "연필 x원, 지우개 y원",
    "m8_1": "초콜릿 x개", "m8_2": "통화 x분", "m8_3": "네 번째 점수 x", "m8_4": "상자 x개", "m8_5": "인원 x명", "m8_6": "세로 x cm",
}


def xdef(tid, p=None):
    if p and p.get("xdef"):
        return p["xdef"]
    return XDEF.get(tid) or XDEF.get(tid.split("_")[0], "")


# ---------- 끊어 읽기 ----------
import re as _re
SL_END = ("고", "서", "면", "는데", "때", "후", "후에", "동안", "씩", "중에서", "다면", "더니", "하여", "에서", "부터")
NO_WORD = {"최고", "해수면", "지면", "정면", "표면", "최저", "처음"}
NO_BEFORE = ("있", "합니다", "싶", "놓", "나타", "구하", "만들", "하면", "했", "생각", "간", "온", "갔", "왔", "줄어", "늘어")


def chunk(q):
    prot = _re.sub(r"<[^>]+>", lambda m: m.group(0).replace(" ", "\x00"), q)
    tk = prot.split(" ")
    out, pos = [], 0
    # 마지막 문장(구하는 것) 시작 위치
    qs = 0
    for i, t in enumerate(tk[:-1]):
        if t.endswith("니다.") or t.endswith("다.") or t.endswith("요."):
            qs = i + 1
    for i, t in enumerate(tk):
        bare = _re.sub(r"<[^>]+>", "", t.replace("\x00", " ")).rstrip(",")
        nxt = tk[i + 1] if i + 1 < len(tk) else ""
        mark = False
        if i < len(tk) - 1 and not t.endswith((".", "?")):
            if t.endswith(","):
                mark = bool(_re.search(r"\d", bare)) or bare.endswith(("때", "고", "서", "면", "데", "후"))
            elif bare.endswith(SL_END) and len(bare) >= 2 and bare.split("(")[-1] not in NO_WORD and not nxt.startswith(NO_BEFORE):
                mark = True
            elif pos <= 1 and bare.endswith(("는", "은")) and len(bare) >= 2 and bare not in ("남은", "있는", "같은", "많은", "어떤", "작은", "큰"):
                mark = True
        if i == qs and qs > 0:
            t = '<span class="qmk">' + t
        out.append([t, mark])
        pos = 0 if t.endswith((".", "?")) else pos + 1
    if qs == 0:  # 한 문장짜리: 마지막 끊는 곳 뒤를 밑줄
        ms = [i for i, (t, m) in enumerate(out) if m]
        if ms:
            qs = ms[-1] + 1
            out[qs][0] = '<span class="qmk">' + out[qs][0]
    res = " ".join(t + (' <i class="sl">/</i>' if m else "") for t, m in out)
    if qs > 0:
        res += "</span>"
    return res.replace("\x00", " ")


def hand(p, mode):
    """교사용 손풀이"""
    lines = []
    for seg in p["eq"].split(" → "):
        parts = seg.split(", ")
        if all(_re.search(r"[=<>≤≥]", x) for x in parts):
            lines += parts
        else:
            lines.append(seg)
    lines = [eqfmt(x) for x in lines]
    if mode != "calc":
        lines += ["→ " + eqfmt(x) for x in steps.solve_lines(p["eq"])]
    body = "".join(f"<div>{l}</div>" for l in lines)
    return f'<div class="hw">{body}</div>'


LOGO = f'''<div class="logo"><div class="lt"><span>채수학</span><small>chae math</small></div>
<div class="tiles"><i style="background:{BLUE}">×</i><i style="background:{MAG}">+</i><i style="background:{PURP}">=</i><i style="background:{GREEN}">√</i></div></div>'''

CSS = open(__file__.replace("build.py", "style.css"), encoding="utf-8").read()


def used_ops(eq):
    last = eq.split(", ")[-1].split(" → ")[-1]
    last = _re.sub(r"^□=", "", last)
    left = last.split("=")[0]
    return {o for o, ch in (("+", "+"), ("−", "-"), ("×", "×"), ("÷", "÷")) if ch in left}


def step_html(mode, i, p=None):
    hw = hand(p, mode) if TEACHER else ""
    if mode == "calc":
        ops = used_ops(p["eq"]) if TEACHER else set()
        chips = "".join(f'<i class="{"on" if o in ops else ""}">{o}</i>' for o in OPS.get(CUR, "+−×÷"))
        return (f'<div class="step"><b>①</b> 어떤 계산일까요? <span class="ops">{chips}</span></div>'
                f'<div class="eqbox"><b>②</b> 식을 세워 봐요{hw}</div>')
    if mode == "var":
        xl = f'<span class="hwl">{xdef(p["tid"], p)}</span>' if TEACHER else ""
        return (f'<div class="step"><b>①</b> 무엇을 x로 놓을까요? <span class="ln">{xl}</span></div>'
                f'<div class="eqbox"><b>②</b> 식 세우기 · 풀이{hw}</div>')
    return f'<div class="eqbox"><b>풀이</b>{hw}</div>'


def wide_fig(p):
    """넓은 표나 큰 그림+긴 문장은 문제 아래에 둔다"""
    f = p["fig"]
    if "<table" in f:
        row = f.split("</tr>")[0]
        return row.count("<td") + row.count("<th") > 5
    m = re.search(r"width:(\d+)mm", f)
    plain = re.sub(r"<[^>]+>", "", p["q"])
    return bool(m) and int(m.group(1)) >= 38 and len(plain) >= 85


def cell_html(p, i, col, mode):
    fig, below = "", ""
    if p["fig"]:
        if wide_fig(p):
            below = f'<div class="figb">{p["fig"]}</div>'
        else:
            fig = f'<div class="figw">{p["fig"]}</div>'
    return (f'<div class="cell"><div class="top"><span class="no" style="color:{col};border-color:{col}">{i}</span>'
            f'<div class="q">{p["q"]}</div>{fig}</div>{below}{step_html(mode, i, p)}'
            + (f'<div class="ans"><em class="kd">{p["kind"]}</em> 답 <span class="hwa">{p["ans"]}</span></div></div>' if TEACHER
               else '<div class="ans">답 <span></span></div></div>'))


def day_page(lv, day, meta, probs, pno):
    short, sub, _, mode = LEVELS[lv]
    ui, uname, tip = meta
    col = UCOL[ui] if ui < 10 else RED
    part = f"Part {ui+1}" if ui < 10 else "Final"
    front = "".join(cell_html(p, i, col, mode) for i, p in enumerate(probs[:5], 1))
    back = "".join(cell_html(p, i, col, mode) for i, p in enumerate(probs[5:], 6))
    tipcard = (f'<div class="card tipcard"><div class="ch">채쌤 한마디</div><div class="tipt">{tip}</div>'
               '<div class="howto"><span>① 천천히 읽고 밑줄</span><span>② 식 세우기</span><span>③ 답에 단위 쓰기</span></div>'
               '<div class="cheer">오늘도 차근차근, 할 수 있어요!</div></div>')
    rec = ('<div class="card reccard"><div class="ch">오늘의 기록</div>'
           '<div class="recrow">맞은 개수 <b></b> / 10</div>'
           '<div class="recrow">오늘 기분 <span class="mood">○ 좋아요</span><span class="mood">○ 보통</span><span class="mood">○ 힘들어요</span></div>'
           '<div class="recrow">어려웠던 번호 <b class="w"></b></div>'
           '<div class="recrow">선생님 확인 <span class="stamp">참 잘했어요</span></div></div>')
    head = f'''<header>{LOGO}
<div class="ttl"><div class="t1">{ed_name()} · {short}</div>
<div class="t2"><span class="chip" style="background:{col}">{part}</span> {uname}{' <span class="tchip">교사용 손풀이</span>' if TEACHER else ''}</div></div>
<div class="dayb" style="background:{col}"><small>DAY</small><b>{day:02d}</b></div></header>'''
    pa = f'''<section class="page day front">
<div class="tear"><span>✂ 하루 한 장(앞뒤) 뜯어서 풀어요</span></div>{head}
<div class="info"><span>이름 <u></u></span><span>날짜 <u class="s"></u>월 <u class="s"></u>일</span><span>걸린 시간 <u class="s"></u>분</span>{'<span class="slguide"><i class="sl">/</i> 끊어 읽기 · <span class="qmk">밑줄</span>은 구하는 것</span>' if day <= 10 else ''}</div>
<div class="grid">{front}{tipcard}</div>
<footer><span class="next">뒷면에 6~10번이 있어요 →</span><div class="fno">채수학교습소 · {pno}</div></footer></section>'''
    pb = f'''<section class="page day back">
<div class="tear"><span>✂ 하루 한 장(앞뒤) 뜯어서 풀어요</span></div>
<div class="bh"><span class="chip" style="background:{col}">DAY {day:02d}</span> {uname} <small>· 뒷면</small></div>
<div class="grid">{back}{rec}</div>
<footer><span class="next">{"수고했어요! 정답표로 채점해 봐요 ✔" if TEACHER else "수고했어요! 선생님께 채점받아요 ✔"}</span><div class="fno">채수학교습소 · {pno+1}</div></footer></section>'''
    return pa + pb


def cover(lv):
    short, sub, units, _ = LEVELS[lv]
    tch = '<div class="cv-t">교사용 손풀이</div>' if TEACHER else ''
    return f"""<section class="page cover">
<div class="cv-top">{LOGO}<div class="slogan">가능성이 열리는 시간</div></div>
<div class="cv-badge">{"여름방학 한 달 · 30일 완성" if SUMMER else "겨울방학 2달 · 60일 완성"}</div>
<h1>하루 한 장<br><em>뜯어 푸는</em> 문장제</h1>
<div class="cv-lv">{short} <small>{sub}</small></div>{tch}
<div class="cv-sum"><div><b>{ND}</b>일</div><div><b>10</b>문제/일</div><div><b>{ND*10}</b>문제</div></div>
<div class="cv-ops"><i style="background:{BLUE}">×</i><i style="background:{MAG}">+</i><i style="background:{PURP}">÷</i><i style="background:{GREEN}">−</i></div>
<div class="cv-name">이름 <u></u></div>
<div class="cv-foot">채수학교습소 · "수학하는 방법을 가르칩니다"</div>
</section>"""


def guide(lv):
    short, sub, units, mode = LEVELS[lv]
    s1 = {"calc": "어떤 계산인지 고르기 (+ − × ÷)", "var": "구하는 것을 x로 놓기", "none": "구하는 것 · 조건 표시하기"}[mode]
    rows = "".join(f'<tr><th style="background:{UCOL[i]}">Part {i+1}</th><td class="l">{u[0]}</td><td>Day {i*NP+1:02d}~{i*NP+NP:02d}</td><td>{2*NP*i+3}~{2*NP*i+2*NP+2}쪽</td></tr>'
                   for i, u in enumerate(units))
    fp = 2 * (ND - 10) + 3
    rows += f'<tr><th style="background:{RED}">Final</th><td class="l">종합 복습 (10단원 섞어서)</td><td>Day {ND-9}~{ND}</td><td>{fp}~{fp+19}쪽</td></tr>'
    rows += f'<tr><th style="background:#555252">부록</th><td class="l">매일 수학하면 좋은 점 · {ND}일 도장판</td><td>-</td><td>{2*ND+3}쪽</td></tr>'
    if TEACHER:
        a0 = 2 * ND + 4
        rows += f'<tr><th style="background:#555252">정답</th><td class="l">정답표 (식 · 정답 · 유형)</td><td>-</td><td>{a0}~{a0 + (ND + 5) // 6 - 1}쪽</td></tr>'
    grade = "교사용 손풀이와 정답표로 채점해요." if TEACHER else "선생님께 채점받고 맞은 개수를 적어요."
    return f"""<section class="page guide">
<h2>차례</h2>
<table class="toc"><tr><th>구분</th><th>단원</th><th>날짜</th><th>쪽</th></tr>{rows}</table>
<h2>이렇게 풀어요!</h2>
<div class="steps4"><div><b>1</b>문제 읽고<br><em>구하는 것</em>에 밑줄</div><div><b>2</b>{s1}</div><div><b>3</b>식 세워 계산</div><div><b>4</b>답에 <em>단위</em> 쓰기</div></div>
<h2>이렇게 활용해요!</h2>
<table class="gtab">
<tr><th>하루 1장</th><td><b>앞뒤 양면 인쇄</b>하면 하루가 종이 한 장! 앞면 1~5번, 뒷면 6~10번 (약 20~30분)</td></tr>
<tr><th>끊어 읽기</th><td>Day 01~10은 <b>/</b> 표시를 따라 끊어 읽고, <span class="qmk">밑줄</span> 친 '구하는 것'을 먼저 확인해요.</td></tr>
<tr><th>채점</th><td>{grade} (8개 이상 ★★★, 5~7개 ★★, 4개 이하 ★)</td></tr>
<tr><th>식 먼저</th><td>계산보다 <b>식 세우기</b>가 목표예요. 식이 맞으면 반은 성공!</td></tr>
</table>
</section>"""


def benefits(pno):
    items = [("1", "수학 감각이 살아나요", "긴 방학에도 잊지 않고, 매일 조금씩 감각을 지켜요."),
             ("2", "문제 읽는 힘이 자라요", "끊어 읽기와 '구하는 것' 찾기는 다른 과목 공부에도 도움이 돼요."),
             ("3", "공부 습관이 생겨요", "같은 시간에 하루 한 장. 작은 약속이 습관이 돼요."),
             ("4", "자신감이 쌓여요", "도장판의 ○가 늘어날수록 '나도 할 수 있다!'는 마음이 커져요."),
             ("5", "실수가 줄어요", "식 세우기와 단위 쓰기를 반복하면 실수가 눈에 띄게 줄어요."),
             ("6", "새 학기가 편해져요", "기초를 단단히 다져 두면 새 학기 수업이 훨씬 쉬워져요.")]
    cards = "".join(f'<div class="bcard"><span class="be">{e}</span><b>{t}</b><p>{d}</p></div>' for e, t, d in items)
    st = ND // 6
    bars = "".join(f'<div class="bar"><div class="bv" style="height:{k*6.5:.1f}mm"><span>{k*st*10}</span></div><small>{k*st}일</small></div>'
                   for k in range(1, 7))
    cal = ""
    for w in range(ND // 10):
        cal += "<tr>" + "".join(f'<td><small>Day</small> {w*10+d+1:02d}<i>○</i></td>' for d in range(10)) + "</tr>"
    TOT = ('<tr><th>2주</th><td>140문제 · 4시간 40분</td></tr><tr><th>30일</th><td><b>300문제 · 10시간</b></td></tr>' if SUMMER else
           '<tr><th>30일</th><td>300문제 · 10시간</td></tr><tr><th>60일</th><td><b>600문제 · 20시간</b></td></tr>')
    return f"""<section class="page guide bene">
<h2>매일 수학하면 좋은 점</h2>
<div class="bgrid">{cards}</div>
<h2>{ND}일 동안 이만큼 쌓여요! <small>하루 10문제 · 약 20분</small></h2>
<div class="bwrap"><div class="bchart">{bars}</div>
<table class="gtab btab"><tr><th>1일</th><td>10문제 · 20분</td></tr><tr><th>1주</th><td>70문제 · 2시간 20분</td></tr>
{TOT}</table></div>
<h2>나의 {ND}일 도장판 <small>다 푼 날은 ○에 색칠!</small></h2>
<table class="cal">{cal}</table>
<div class="fno2">채수학교습소 · {pno}</div>
</section>"""


def back_cover(lv):
    grp = BOOKS[lv][4]
    series = "".join(f'<span class="{"on" if k == lv else ""}">{v[0]}</span>' for k, v in BOOKS.items() if v[4] == grp)
    return f"""<section class="page backc">
<div class="bc-series"><div class="bc-st">{ed_name()} 시리즈</div><div class="bc-s">{series}</div></div>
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


import re


def eqfmt(e):
    e = html.escape(e)
    e = re.sub(r"(\d+)([PC])(\d+)", r"<sub>\1</sub>\2<sub>\3</sub>", e)
    e = re.sub(r"\^(\d+)", r"<sup>\1</sup>", e)
    e = e.replace("²", "<sup>2</sup>")
    return e


def answers(lv, days, start_pno):
    pages, block = [], []
    for d, (meta, probs) in enumerate(days, 1):
        rows = "".join(f'<tr><td>{i}</td><td class="e">{eqfmt(p["eq"])}</td><td class="a">{p["ans"]}</td><td class="k">{p["kind"]}</td></tr>'
                       for i, p in enumerate(probs, 1))
        block.append(f'<div class="ablk"><div class="ah">DAY {d:02d} <small>{meta[1]}</small></div>'
                     f'<table class="atab"><tr><th>번</th><th>식</th><th>정답</th><th>유형</th></tr>{rows}</table></div>')
    per = 6
    for i in range(0, len(block), per):
        pno = start_pno + i // per
        pages.append(f'<section class="page anspage"><div class="anh">{LOGO}<h2>정답표 <small>식 · 정답 · 유형</small></h2></div>'
                     f'<div class="agrid">{"".join(block[i:i+per])}</div><div class="fno2">채수학교습소 · {pno}</div></section>')
    return pages


def build(lv, teacher=False):
    global TEACHER, CUR
    TEACHER, CUR = teacher, lv
    units = LEVELS[lv][2]
    USED.clear()
    days = [make_day(units, d, lv) for d in range(1, ND + 1)]
    pages = [cover(lv), guide(lv)]
    for d, (meta, probs) in enumerate(days, 1):
        pages.append(day_page(lv, d, meta, probs, 2 * d + 1))
    pages.append(benefits(2 * ND + 3))
    if TEACHER:
        pages += answers(lv, days, 2 * ND + 4)
    pages.append(back_cover(lv))
    doc = f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
    return doc


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--summer":
        set_edition(True)
        args = args[1:]
    out = args[0]
    for lv in args[1:] or BOOKS:
        open(f"{out}/{lv}.html", "w", encoding="utf-8").write(build(lv))
        open(f"{out}/{lv}_t.html", "w", encoding="utf-8").write(build(lv, True))
        print("ok", lv)
