# 채수학 겨울방학 60일 문장제 - HTML 생성
import random, sys, json, html
from common import *
import probs_e, probs_m, probs_h

LEVELS = {
    "elem": ("초등", "초등 3~6학년 기초", probs_e.UNITS, "calc"),
    "mid": ("중등", "중1~중2 기초", probs_m.UNITS, "var"),
    "high": ("고등", "고1~고2 기초", probs_h.UNITS, "none"),
}
UCOL = [GREEN, BLUE, MAG, PURP, "#E39B1B", GREEN, BLUE, MAG, PURP, "#E39B1B"]


def has_fig(t):
    return t(random.Random(1))["fig"] is not None


def make_day(units, day, lv):
    r = random.Random(f"chae-{lv}-{day}")
    if day <= 50:
        ui = (day - 1) // 5
        T = units[ui][2][:]
        r.shuffle(T)
        picks = [T[i % len(T)] for i in range(10)]
        nofig = [t for t in T if not has_fig(t)]
        seen = 0
        for i, t in enumerate(picks):
            if has_fig(t):
                seen += 1
                if seen > 1:
                    picks[i] = nofig[i % len(nofig)]
        meta = (ui, units[ui][0], units[ui][1])
    else:
        picks = []
        nfig = 0
        for u in units:
            cand = u[2][:]
            if nfig >= 2:
                cand = [t for t in cand if not has_fig(t)] or cand
            t = r.choice(cand)
            nfig += has_fig(t)
            picks.append(t)
        meta = (10, "종합 복습", "문제를 끝까지 읽고 '구하는 것'에 밑줄부터 그어요!")
    probs, texts = [], set()
    for t in picks:
        for _ in range(50):
            p = t(r)
            if p["q"] not in texts:
                break
        texts.add(p["q"])
        probs.append(p)
    return meta, probs


LOGO = f'''<div class="logo"><div class="lt"><span>채수학</span><small>chae math</small></div>
<div class="tiles"><i style="background:{BLUE}">×</i><i style="background:{MAG}">+</i><i style="background:{PURP}">=</i><i style="background:{GREEN}">√</i></div></div>'''

CSS = open(__file__.replace("build.py", "style.css"), encoding="utf-8").read()


def step_html(mode, i):
    if mode == "calc":
        return ('<div class="step"><b>①</b> 어떤 계산일까요? <span class="ops"><i>+</i><i>−</i><i>×</i><i>÷</i></span></div>'
                '<div class="eqbox"><b>②</b> 식을 세워 봐요</div>')
    if mode == "var":
        return ('<div class="step"><b>①</b> 무엇을 x로 놓을까요? <span class="ln"></span></div>'
                '<div class="eqbox"><b>②</b> 식 세우기 · 풀이</div>')
    return '<div class="eqbox"><b>풀이</b></div>'


def cell_html(p, i, col, mode):
    fig = f'<div class="figw">{p["fig"]}</div>' if p["fig"] else ""
    return (f'<div class="cell"><div class="top"><span class="no" style="color:{col};border-color:{col}">{i}</span>'
            f'<div class="q">{p["q"]}</div>{fig}</div>{step_html(mode, i)}<div class="ans">답 <span></span></div></div>')


def day_page(lv, day, meta, probs, pno):
    short, sub, _, mode = LEVELS[lv]
    ui, uname, tip = meta
    col = UCOL[ui] if ui < 10 else RED
    part = f"Part {ui+1}" if ui < 10 else "Final"
    front = "".join(cell_html(p, i, col, mode) for i, p in enumerate(probs[:5], 1))
    back = "".join(cell_html(p, i, col, mode) for i, p in enumerate(probs[5:], 6))
    tipcard = (f'<div class="card tipcard"><div class="ch">💬 채쌤 한마디</div><div class="tipt">{tip}</div>'
               '<div class="howto"><span>① 천천히 읽고 밑줄</span><span>② 식 세우기</span><span>③ 답에 단위 쓰기</span></div>'
               '<div class="cheer">오늘도 차근차근, 할 수 있어요! 🌱</div></div>')
    rec = ('<div class="card reccard"><div class="ch">📝 오늘의 기록</div>'
           '<div class="recrow">맞은 개수 <b></b> / 10</div>'
           '<div class="recrow">오늘 기분 <span class="mood">😊</span><span class="mood">🙂</span><span class="mood">😥</span></div>'
           '<div class="recrow">어려웠던 번호 <b class="w"></b></div>'
           '<div class="recrow">선생님 확인 <span class="stamp">참 잘했어요</span></div></div>')
    head = f'''<header>{LOGO}
<div class="ttl"><div class="t1">겨울방학 60일 문장제 · {short}</div>
<div class="t2"><span class="chip" style="background:{col}">{part}</span> {uname}</div></div>
<div class="dayb" style="background:{col}"><small>DAY</small><b>{day:02d}</b></div></header>'''
    pa = f'''<section class="page day front">
<div class="tear"><span>✂ 하루 한 장(앞뒤) 뜯어서 풀어요</span></div>{head}
<div class="info"><span>이름 <u></u></span><span>날짜 <u class="s"></u>월 <u class="s"></u>일</span><span>걸린 시간 <u class="s"></u>분</span></div>
<div class="grid">{front}{tipcard}</div>
<footer><span class="next">뒷면에 6~10번이 있어요 →</span><div class="fno">채수학교습소 · {pno}</div></footer></section>'''
    pb = f'''<section class="page day back">
<div class="tear"><span>✂ 하루 한 장(앞뒤) 뜯어서 풀어요</span></div>
<div class="bh"><span class="chip" style="background:{col}">DAY {day:02d}</span> {uname} <small>· 뒷면</small></div>
<div class="grid">{back}{rec}</div>
<footer><span class="next">수고했어요! 정답표로 채점해 봐요 ✔</span><div class="fno">채수학교습소 · {pno+1}</div></footer></section>'''
    return pa + pb


def cover(lv):
    short, sub, units, _ = LEVELS[lv]
    rows = "".join(f'<tr><th style="background:{UCOL[i]}">Part {i+1}</th><td>Day {i*5+1:02d} ~ {i*5+5:02d}</td><td>{u[0]}</td></tr>'
                   for i, u in enumerate(units))
    rows += f'<tr><th style="background:{RED}">Final</th><td>Day 51 ~ 60</td><td>종합 복습 (10단원 섞어서)</td></tr>'
    return f'''<section class="page cover">
<div class="cv-top">{LOGO}<div class="slogan">가능성이 열리는 시간</div></div>
<div class="cv-badge">겨울방학 2달 · 60일 완성</div>
<h1>하루 한 장<br><em>뜯어 푸는</em> 문장제</h1>
<div class="cv-lv">{short}편 <small>{sub}</small></div>
<div class="cv-sum"><div><b>60</b>일</div><div><b>10</b>문제/일</div><div><b>600</b>문제</div></div>
<table class="cv-tab"><tr><th>구분</th><th>날짜</th><th>내용</th></tr>{rows}</table>
<div class="cv-foot">채수학교습소 | 010-8677-2263 | 대구 수성구 범어동 261-33 4층 (수성구청역 2번 출구)<br>blog.naver.com/chaemath2263 | "수학하는 방법을 가르칩니다"</div>
</section>'''


def guide(lv):
    short, sub, units, mode = LEVELS[lv]
    s1 = {"calc": "어떤 계산인지 고르기 (+ − × ÷)", "var": "구하는 것을 x로 놓기", "none": "구하는 것 · 조건 표시하기"}[mode]
    cal = ""
    for w in range(6):
        cal += "<tr>" + "".join(f'<td><small>Day</small> {w*10+d+1:02d}<i>○</i></td>' for d in range(10)) + "</tr>"
    return f'''<section class="page guide">
<h2>이렇게 풀어요!</h2>
<div class="steps4"><div><b>1</b>문제 읽고<br><em>구하는 것</em>에 밑줄</div><div><b>2</b>{s1}</div><div><b>3</b>식 세워 계산</div><div><b>4</b>답에 <em>단위</em> 쓰기</div></div>
<h2>이렇게 활용해요!</h2>
<table class="gtab">
<tr><th>하루 1장</th><td><b>앞뒤 양면 인쇄</b>하면 하루가 종이 한 장! 앞면 1~5번, 뒷면 6~10번 (약 20~30분)</td></tr>
<tr><th>채점</th><td>뒤쪽 정답표로 채점하고 맞은 개수를 적어요. (8개 이상 ★★★, 5~7개 ★★, 4개 이하 ★)</td></tr>
<tr><th>틀린 문제</th><td>정답표의 <b>유형</b>을 보고, 같은 유형이 반복해서 틀리면 그 Part를 다시 풀어요.</td></tr>
<tr><th>식 먼저</th><td>계산보다 <b>식 세우기</b>가 목표예요. 식이 맞으면 반은 성공!</td></tr>
</table>
<h2>60일 체크표 <small>다 푼 날은 ○에 색칠!</small></h2>
<table class="cal">{cal}</table>
<div class="motto">"수학하는 방법을 가르칩니다" — 채수학교습소</div>
</section>'''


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


def build(lv):
    units = LEVELS[lv][2]
    days = [make_day(units, d, lv) for d in range(1, 61)]
    pages = [cover(lv), guide(lv)]
    for d, (meta, probs) in enumerate(days, 1):
        pages.append(day_page(lv, d, meta, probs, 2 * d + 1))
    pages += answers(lv, days, 123)
    doc = f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
    return doc


if __name__ == "__main__":
    out = sys.argv[1]
    for lv in sys.argv[2:] or LEVELS:
        open(f"{out}/{lv}.html", "w", encoding="utf-8").write(build(lv))
        print("ok", lv)
