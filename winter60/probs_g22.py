# 초등 2-2 문장제 템플릿 (2022 개정: 네 자리 수, 곱셈구구, 길이 재기, 시각과 시간, 표와 그래프, 규칙 찾기)
import math
from common import *

ITEMS = [("사탕", "개"), ("구슬", "개"), ("색종이", "장"), ("스티커", "장"), ("공책", "권"),
         ("연필", "자루"), ("딱지", "장"), ("귤", "개"), ("쿠키", "개"), ("동화책", "권")]
DAYS = ["일", "월", "화", "수", "목", "금", "토"]
ORD = ["", "첫째", "둘째", "셋째", "넷째", "다섯째"]


def it(r):
    return r.choice(ITEMS)


def K(n, u, p):
    return J(f"{n}{u}", p)


def clock_svg(h, m):
    s = ['<svg viewBox="0 0 70 70" class="fig" style="width:24mm">',
         f'<circle cx="35" cy="35" r="32" fill="#fff" stroke="{DEEP}" stroke-width="2"/>']
    for k in range(1, 13):
        a = math.radians(k * 30)
        s.append(f'<text x="{35+25*math.sin(a):.1f}" y="{35-25*math.cos(a)+3:.1f}" font-size="8" text-anchor="middle" fill="#333">{k}</text>')
    for k in range(60):
        if k % 5:
            a = math.radians(k * 6)
            s.append(f'<circle cx="{35+30*math.sin(a):.1f}" cy="{35-30*math.cos(a):.1f}" r="0.6" fill="#888"/>')
    ah = math.radians((h % 12) * 30 + m * 0.5); am = math.radians(m * 6)
    s.append(f'<line x1="35" y1="35" x2="{35+15*math.sin(ah):.1f}" y2="{35-15*math.cos(ah):.1f}" stroke="{CHAR}" stroke-width="3" stroke-linecap="round"/>')
    s.append(f'<line x1="35" y1="35" x2="{35+24*math.sin(am):.1f}" y2="{35-24*math.cos(am):.1f}" stroke="{RED}" stroke-width="1.8" stroke-linecap="round"/>')
    s.append(f'<circle cx="35" cy="35" r="2" fill="{CHAR}"/></svg>')
    return "".join(s)


def tm(h, m):
    return f"{h}시" if m == 0 else f"{h}시 {m}분"


def dur(d):
    h, m = divmod(d, 60)
    if h == 0:
        return f"{m}분"
    return f"{h}시간" if m == 0 else f"{h}시간 {m}분"


def mcm(c):
    m, cm = divmod(c, 100)
    if m == 0:
        return f"{cm}cm"
    return f"{m}m" if cm == 0 else f"{m}m {cm}cm"


def grid_svg(rows, cols, col=GREEN):
    W, H = 8 + 11 * cols, 8 + 11 * rows
    o = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:{min(36, W*0.3):.0f}mm">']
    for i in range(rows):
        for j in range(cols):
            o.append(f'<circle cx="{9.5+11*j}" cy="{9.5+11*i}" r="4" fill="{col}"/>')
    o.append("</svg>")
    return "".join(o)


def circle_graph(labels, values, title=""):
    """○ 그래프 (아래에서 위로)"""
    n, mx = len(labels), max(values)
    W, H = 20 + 24 * n, 24 + 9 * mx
    o = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:{min(40, W*0.3):.0f}mm">',
         f'<text x="{W/2}" y="7" font-size="6.5" text-anchor="middle" font-weight="700" fill="{CHAR}">{title}</text>']
    y0 = H - 12
    for i, (lb, v) in enumerate(zip(labels, values)):
        x = 22 + 24 * i
        for k in range(v):
            o.append(f'<circle cx="{x}" cy="{y0-5-9*k}" r="3.4" fill="none" stroke="{[GREEN, BLUE, MAG, PURP][i%4]}" stroke-width="1.3"/>')
        o.append(f'<text x="{x}" y="{H-3}" font-size="6" text-anchor="middle" fill="#333">{lb}</text>')
    o.append(f'<line x1="8" y1="{y0}" x2="{W-4}" y2="{y0}" stroke="{CHAR}" stroke-width="0.7"/></svg>')
    return "".join(o)


def grid_table(rh, ch, f, star):
    """곱셈표/덧셈표: rh 행머리, ch 열머리, f(a,b) 값, star=(i,j)"""
    head = "<tr><th>" + ("×" if f(2, 3) == 6 else "+") + "</th>" + "".join(f"<th>{c}</th>" for c in ch) + "</tr>"
    body = ""
    for i, a in enumerate(rh):
        body += f"<tr><th>{a}</th>" + "".join(
            f"<td>{'★' if (i, j) == star else f(a, b)}</td>" for j, b in enumerate(ch)) + "</tr>"
    return f'<table class="ftab">{head}{body}</table>'


# ---------- Part 1 네 자리 수 (천·자리값) ----------
def g22_1_1(r):
    a, b, c = r.randint(1, 9), r.randint(0, 9), r.randint(0, 9)
    n = 1000 * a + 100 * b + 10 * c
    return P(f"{J(nm(r),'은는')} 1000원짜리 지폐 {a}장, 100원짜리 동전 {b}개, 10원짜리 동전 {c}개를 모았습니다. 모은 돈은 모두 얼마일까요?",
             f"1000이 {a}, 100이 {b}, 10이 {c} → {n}", f"{N(n)}원", "네 자리 수 만들기")


def g22_1_2(r):
    while True:
        n = r.randint(1000, 9999); d = str(n)
        if len(set(d)) == 4 and "0" not in d:
            break
    k = r.randrange(4); val = int(d[k]) * 10 ** (3 - k)
    return P(f"수 {n}에서 숫자 {J(d[k],'은는')} 얼마를 나타낼까요?",
             f"{['천','백','십','일'][k]}의 자리 숫자 {d[k]} → {val}", f"{N(val)}", "자리값")


def g22_1_3(r):
    x = r.choice([100 * k for k in range(1, 10)] + [10 * k for k in range(91, 100)])
    s = r.choice(["저금통", "지갑"])
    return P(f"{nm(r)}의 {s}에 {N(x)}원이 있습니다. 1000원이 되려면 얼마가 더 있어야 할까요?",
             f"1000-{x}={1000-x}", f"{1000-x}원", "1000 알기")


def g22_1_4(r):
    k = r.randint(2, 9)
    s = r.choice([("한 상자에 1000장씩 든 색종이", "상자", "색종이", "장"), ("100개씩 든 구슬 봉지", "봉지", "구슬", "개")])
    if s[1] == "상자":
        return P(f"{J(s[0],'이가')} {k}{s[1]} 있습니다. {J(s[2],'은는')} 모두 몇 {s[3]}일까요?",
                 f"1000이 {k}개 → {1000*k}", f"{N(1000*k)}{s[3]}", "몇천")
    return P(f"{J(s[0],'이가')} {10*k}{s[1]} 있습니다. {J(s[2],'은는')} 모두 몇 {s[3]}일까요?",
             f"100이 {10*k}개 → {1000*k}", f"{N(1000*k)}{s[3]}", "몇천")


def g22_1_5(r):
    ns = nm(r, 3); v = [(r.randint(1, 5), r.randint(0, 9), r.randint(0, 9)) for _ in range(3)]
    k = r.randrange(3); n = 1000 * v[k][0] + 100 * v[k][1] + 10 * v[k][2]
    return P(f"친구들이 모은 돈을 표로 나타냈습니다. {J(ns[k],'이가')} 모은 돈은 모두 얼마일까요?",
             f"1000이 {v[k][0]}, 100이 {v[k][1]}, 10이 {v[k][2]} → {n}", f"{N(n)}원", "표 읽기",
             table_html(["이름", "1000원", "100원", "10원"], [[ns[i], f"{v[i][0]}장", f"{v[i][1]}개", f"{v[i][2]}개"] for i in range(3)]))


def g22_1_6(r):
    d = r.sample(range(0, 10), 4)
    while d.count(0) and sorted(d)[1] == 0:
        d = r.sample(range(0, 10), 4)
    big = r.random() < 0.5
    if big:
        n = int("".join(map(str, sorted(d, reverse=True))))
    else:
        s = sorted(d)
        if s[0] == 0:
            s[0], s[1] = s[1], s[0]
        n = int("".join(map(str, s)))
    return P(f"수 카드 {d[0]}, {d[1]}, {d[2]}, {J(d[3],'을를')} 한 번씩 써서 네 자리 수를 만들려고 합니다. 가장 {'큰' if big else '작은'} 수는 얼마일까요?",
             f"{'큰' if big else '작은'} 숫자부터 천의 자리에 → {n}" + ("" if big or 0 not in d else " (0은 천의 자리에 못 옴)"), f"{n}", "수 카드")


# ---------- Part 2 네 자리 수 (뛰어 세기·크기 비교) ----------
def g22_2_1(r):
    d = r.choice([10, 100, 1000]); k = r.randint(3, 5)
    s = r.randint(1000, 9999 - d * k)
    seq = [s + d * i for i in range(k + 1)]
    return P(f"{s}에서부터 {d}씩 {k}번 뛰어 세면 얼마가 될까요?",
             " → ".join(map(str, seq)), f"{seq[-1]}", "뛰어 세기")


def g22_2_2(r):
    a = nm(r); s = r.randrange(1000, 5000, 100); d = r.choice([100, 1000]); k = r.randint(3, 5)
    seq = [s + d * i for i in range(k + 1)]
    return P(f"{a}의 통장에 {N(s)}원이 있습니다. 한 달에 {N(d)}원씩 {k}달 동안 더 저금하면 모두 얼마가 될까요?",
             " → ".join(map(str, seq)), f"{N(seq[-1])}원", "뛰어 세기")


def g22_2_3(r):
    a, b = nm(r, 2); x, y = r.sample(range(1001, 9999), 2)
    s = r.choice([("하루 걸음 수", "걸음"), ("한 달 줄넘기", "번"), ("모은 포인트", "점")])
    w = a if x > y else b
    return P(f"{s[0]} 기록이 {J(a,'은는')} {x}{s[1]}, {J(b,'은는')} {y}{s[1]}입니다. 누구의 기록이 더 많을까요?",
             f"{x}{'>' if x>y else '<'}{y}", w, "크기 비교")


def g22_2_4(r):
    v = r.sample(range(1000, 10000), 3)
    big = r.random() < 0.5
    s = r.choice([("산책로", "길이", "m", "긴", "짧은"), ("다리", "길이", "m", "긴", "짧은"), ("자전거 길", "길이", "m", "긴", "짧은")])
    t = max(v) if big else min(v)
    return P(f"{s[1]}가 {', '.join(f'{x}{s[2]}' for x in v)}인 {s[0]} 세 곳이 있습니다. 가장 {s[3] if big else s[4]} {J(s[0],'은는')} 몇 {s[2]}일까요?",
             ">".join(map(str, sorted(v, reverse=True))), f"{t}{s[2]}", "가장 큰 수")


def g22_2_5(r):
    st = r.randint(1, 8) * 1000 + r.randint(0, 9) * 100
    d = r.choice([10, 100]) if st < 8500 else 10
    cells = [st + d * i for i in range(5)]
    k = r.randrange(1, 5)
    show = [str(x) if i != k else "?" for i, x in enumerate(cells)]
    return P("뛰어 센 수를 표에 썼습니다. ?에 알맞은 수는 얼마일까요?",
             f"{d}씩 뛰어 세기 → {cells[k]}", f"{cells[k]}", "뛰어 세기(표)", table_rows_html([["수"] + show]))


def g22_2_6(r):
    a, b, c = r.randint(1, 9), r.randint(0, 9), r.randint(0, 9); t = r.randint(1, 8)
    base = 1000 * a + 100 * b + 10 * c
    ds = list(range(t + 1, 10))
    return P(f"네 자리 수 {a}{b}{c}□는 {base+t}보다 큽니다. □ 안에 들어갈 수 있는 숫자는 모두 몇 개일까요?",
             f"□: {', '.join(map(str, ds))} → {len(ds)}개", f"{len(ds)}개", "□ 안의 수")


# ---------- Part 3 곱셈구구 (2·5·3·6단) ----------
def g22_3_1(r):
    a = r.choice([2, 3, 5, 6]); b = r.randint(2, 9); (i, u) = it(r)
    s = r.choice(["한 봉지에", "한 상자에", "한 접시에"]); c = s.split()[1][:-1]
    return P(f"{s} {i} {a}{u}씩 들어 있습니다. {b}{c}에 든 {J(i,'은는')} 모두 몇 {u}일까요?",
             f"{a}×{b}={a*b}", f"{a*b}{u}", "곱셈구구")


def g22_3_2(r):
    s = r.choice([("자전거", "바퀴", 2, "대"), ("세발자전거", "바퀴", 3, "대"), ("오리", "다리", 2, "마리"),
                  ("개미", "다리", 6, "마리"), ("불가사리", "팔", 5, "마리")])
    b = r.randint(2, 9)
    return P(f"{s[0]} {b}{s[3]}의 {J(s[1],'은는')} 모두 몇 개일까요?",
             f"{s[2]}×{b}={s[2]*b}", f"{s[2]*b}개", "곱셈구구")


def g22_3_3(r):
    a = r.choice([2, 3, 5, 6]); k = r.randint(2, 9)
    ns = nm(r, 2); (i, u) = it(r)
    return P(f"{J(ns[0],'은는')} {i} {K(a,u,'을를')} 가지고 있고, {J(ns[1],'은는')} {ns[0]}의 {k}배를 가지고 있습니다. {J(ns[1],'은는')} 몇 {u}일까요?",
             f"{a}×{k}={a*k}", f"{a*k}{u}", "몇 배")


def g22_3_4(r):
    a = r.choice([2, 3, 5, 6]); b = r.randint(2, 9)
    return P(f"{a}×□={a*b}입니다. □ 안에 알맞은 수는 얼마일까요?",
             f"{a}×{b}={a*b} → □={b}", f"{b}", "□ 구하기")


def g22_3_5(r):
    a = r.choice([2, 3, 5, 6]); b = r.randint(2, 7)
    return P(f"바둑돌을 그림처럼 한 줄에 {a}개씩 놓았습니다. 바둑돌은 모두 몇 개일까요?",
             f"{a}×{b}={a*b}", f"{a*b}개", "배열", grid_svg(b, a, r.choice([GREEN, BLUE, PURP])))


def g22_3_6(r):
    a, c = r.sample([2, 3, 5, 6], 2); b, d = r.randint(2, 9), r.randint(2, 9)
    while a * b == c * d:
        d = r.randint(2, 9)
    ns = nm(r, 2)
    w = ns[0] if a * b > c * d else ns[1]
    return P(f"{J(ns[0],'은는')} 쿠키를 {a}개씩 {b}봉지, {J(ns[1],'은는')} {c}개씩 {d}봉지 샀습니다. 누가 몇 개 더 많이 샀을까요?",
             f"{a}×{b}={a*b}, {c}×{d}={c*d}, {max(a*b,c*d)}-{min(a*b,c*d)}={abs(a*b-c*d)}", f"{w}, {abs(a*b-c*d)}개", "곱 비교")


# ---------- Part 4 곱셈구구 (4·8·7·9단) ----------
def g22_4_1(r):
    s = r.choice([("강아지", "다리", 4, "마리"), ("네잎클로버", "잎", 4, "장"), ("문어", "다리", 8, "마리"),
                  ("거미", "다리", 8, "마리")])
    b = r.randint(2, 9)
    return P(f"{s[0]} {b}{s[3]}의 {J(s[1],'은는')} 모두 몇 개일까요?",
             f"{s[2]}×{b}={s[2]*b}", f"{s[2]*b}개", "곱셈구구")


def g22_4_2(r):
    k = r.randint(2, 9); a = nm(r)
    if r.random() < 0.5:
        return P(f"1주일은 7일입니다. {J(a,'은는')} {k}주일 동안 매일 일기를 썼습니다. 일기를 쓴 날은 모두 며칠일까요?",
                 f"7×{k}={7*k}", f"{7*k}일", "7단")
    return P(f"야구 한 팀은 9명입니다. 야구 대회에 {k}팀이 나왔습니다. 대회에 나온 선수는 모두 몇 명일까요?",
             f"9×{k}={9*k}", f"{9*k}명", "9단")


def g22_4_3(r):
    a = r.choice([4, 7, 8, 9]); b = r.randint(2, 9)
    if r.random() < 0.5:
        return P(f"{a}×□={a*b}입니다. □ 안에 알맞은 수는 얼마일까요?", f"{a}×{b}={a*b} → □={b}", f"{b}", "□ 구하기")
    return P(f"□×{b}={a*b}입니다. □ 안에 알맞은 수는 얼마일까요?", f"{a}×{b}={a*b} → □={a}", f"{a}", "□ 구하기")


def g22_4_4(r):
    a = r.choice([4, 7, 8, 9]); b = r.randint(2, 9); c = r.randint(1, a - 1)
    (i, u) = it(r)
    return P(f"{i} {a}{u}씩 {b}묶음과 낱개 {c}{u}{'이' if has_bat(u) else '가'} 있습니다. {J(i,'은는')} 모두 몇 {u}일까요?",
             f"{a}×{b}={a*b}, {a*b}+{c}={a*b+c}", f"{a*b+c}{u}", "곱셈과 덧셈")


def g22_4_5(r):
    a = r.choice([4, 7, 8, 9])
    labs = r.sample(["1모둠", "2모둠", "3모둠", "4모둠"], 3)
    v = r.sample(range(2, 10), 3); k = r.randrange(3)
    return P(f"모둠별로 상자를 받았습니다. 한 상자에 공이 {a}개씩 들어 있습니다. {labs[k]}이 받은 공은 모두 몇 개일까요?",
             f"{a}×{v[k]}={a*v[k]}", f"{a*v[k]}개", "표 읽기",
             table_html(["모둠"] + labs, [["상자 수"] + v]))


def g22_4_6(r):
    a = r.choice([4, 7, 8, 9]); b = r.randint(3, 9)
    n = r.randint(a * b - a + 1, a * b - 1)
    return P(f"강당에 의자를 한 줄에 {a}개씩 {b}줄 놓았습니다. 학생 {n}명이 한 명씩 앉으면 빈 의자는 몇 개일까요?",
             f"{a}×{b}={a*b}, {a*b}-{n}={a*b-n}", f"{a*b-n}개", "곱셈과 뺄셈")


# ---------- Part 5 곱셈구구 (1단·0의 곱·곱셈표) ----------
def g22_5_1(r):
    pts = [3, 1, 0]; v = [r.randint(0, 5) for _ in range(3)]
    while sum(v) == 0 or v[2] == 0:
        v = [r.randint(0, 5) for _ in range(3)]
    tot = sum(p * c for p, c in zip(pts, v))
    return P(f"{J(nm(r),'은는')} 과녁 맞히기를 했습니다. 맞힌 횟수를 표로 나타냈습니다. 얻은 점수는 모두 몇 점일까요?",
             f"3×{v[0]}={3*v[0]}, 1×{v[1]}={v[1]}, 0×{v[2]}=0, {3*v[0]}+{v[1]}+0={tot}", f"{tot}점", "0과 1의 곱",
             table_html(["점수", "3점", "1점", "0점"], [["횟수(번)"] + v]))


def g22_5_2(r):
    b = r.randint(2, 9)
    if r.random() < 0.5:
        return P(f"꽃병 {b}개에 꽃을 1송이씩 꽂았습니다. 꽂은 꽃은 모두 몇 송이일까요?", f"1×{b}={b}", f"{b}송이", "1의 곱")
    return P(f"접시 {b}개가 있습니다. 접시마다 쿠키가 하나도 없습니다. 접시에 있는 쿠키는 모두 몇 개일까요?", f"0×{b}=0", "0개", "0의 곱")


def g22_5_3(r):
    a = r.randint(2, 9); k = r.randrange(9)
    cells = [str(a * (j + 1)) if j != k else "?" for j in range(9)]
    return P(f"{a}단 곱셈구구의 곱을 차례로 썼습니다. ?에 알맞은 수는 얼마일까요?",
             f"{a}×{k+1}={a*(k+1)}", f"{a*(k+1)}", "곱셈표",
             table_rows_html([["×"] + [str(j + 1) for j in range(9)], [str(a)] + cells]))


def g22_5_4(r):
    n = r.choice([6, 8, 12, 16, 18, 24, 36])
    pairs = [(a, b) for a in range(1, 10) for b in range(1, 10) if a * b == n]
    return P(f"곱셈표(1단~9단)에서 곱이 {n}인 칸은 모두 몇 개일까요?",
             ", ".join(f"{a}×{b}" for a, b in pairs) + f" → {len(pairs)}개", f"{len(pairs)}개", "곱셈표")


def g22_5_5(r):
    a = r.randint(3, 9)
    x = r.randint(2, 9); s = x + a
    return P(f"어떤 수에 {J(a,'을를')} 곱해야 할 것을 잘못하여 더했더니 {J(s,'이가')} 되었습니다. 바르게 계산하면 얼마일까요?",
             f"□+{a}={s}, □={x}, {x}×{a}={x*a}", f"{x*a}", "잘못 계산한 식")


def g22_5_6(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return P(f"곱셈표에서 {a}×{J(b,'과와')} 곱이 같은 칸은 {b}×{a}입니다. {b}×{a}의 곱은 얼마일까요?",
             f"{a}×{b}={b}×{a}={a*b}", f"{a*b}", "곱셈표의 규칙")


# ---------- Part 6 길이 재기 (m와 cm) ----------
def g22_6_1(r):
    c = r.choice([x for x in range(101, 500) if x % 100])
    th = r.choice(["끈", "철사", "리본", "털실"])
    if r.random() < 0.5:
        return P(f"{th}의 길이가 {c}cm입니다. 몇 m 몇 cm일까요?", f"{c}cm={mcm(c)}", mcm(c), "단위 바꾸기")
    return P(f"{th}의 길이가 {mcm(c)}입니다. 몇 cm일까요?", f"{mcm(c)}={c}cm", f"{c}cm", "단위 바꾸기")


def g22_6_2(r):
    while True:
        a, b = r.randint(110, 350), r.randint(110, 350)
        if a % 100 + b % 100 < 100 and a % 100 and b % 100:
            break
    s = r.choice(["빨간 테이프", "노란 끈"]), r.choice(["파란 테이프", "초록 끈"])
    return P(f"{J(s[0],'은는')} {mcm(a)}, {J(s[1],'은는')} {mcm(b)}입니다. 두 개를 겹치지 않게 이으면 모두 몇 m 몇 cm일까요?",
             f"{mcm(a)}+{mcm(b)}={mcm(a+b)}", mcm(a + b), "길이의 합")


def g22_6_3(r):
    while True:
        a, b = r.randint(150, 480), r.randint(105, 300)
        if a > b and a % 100 >= b % 100 and (a - b) % 100 and a - b >= 100:
            break
    s = r.choice(["끈", "리본", "철사"])
    return P(f"{s} {mcm(a)} 중에서 {mcm(b)}를 잘라 썼습니다. 남은 {J(s,'은는')} 몇 m 몇 cm일까요?",
             f"{mcm(a)}-{mcm(b)}={mcm(a-b)}", mcm(a - b), "길이의 차")


def g22_6_4(r):
    k = r.randint(3, 9)
    th = r.choice(["교실 긴 쪽", "복도", "칠판 긴 쪽", "운동장 한쪽"])
    return P(f"{nm(r)}의 양팔을 벌린 길이가 약 1m입니다. {th}의 길이가 양팔을 벌린 길이로 {k}번쯤이라면, 약 몇 m일까요?",
             f"1m가 {k}번 → 약 {k}m", f"약 {k}m", "어림하기")


def g22_6_5(r):
    ns = nm(r, 3)
    while True:
        v = r.sample(range(101, 250), 3)
        if max(v) % 100 >= min(v) % 100 and all(x % 100 for x in v):
            break
    return P("멀리뛰기 기록을 표로 나타냈습니다. 가장 멀리 뛴 사람은 가장 가까이 뛴 사람보다 몇 cm 더 멀리 뛰었을까요?",
             f"{mcm(max(v))}-{mcm(min(v))}={mcm(max(v)-min(v))}", mcm(max(v) - min(v)), "표 읽기",
             table_html(["이름", "기록"], [[ns[i], mcm(v[i])] for i in range(3)]))


def g22_6_6(r):
    while True:
        h, c = r.randint(115, 140), r.randint(30, 60)
        if h % 100 + c < 100:
            break
    a = nm(r)
    return P(f"{a}의 키는 {mcm(h)}입니다. 높이가 {c}cm인 의자 위에 올라서면 바닥에서 머리 끝까지는 몇 m 몇 cm일까요?",
             f"{mcm(h)}+{c}cm={mcm(h+c)}", mcm(h + c), "길이의 합")


# ---------- Part 7 시각 (몇 시 몇 분) ----------
def g22_7_1(r):
    h, m = r.randint(1, 12), r.randrange(5, 60, 5)
    s = r.choice(["학교에 도착한", "점심을 먹은", "공원에 간", "숙제를 끝낸"])
    return P(f"{J(nm(r),'이가')} {s} 시각을 시계에 나타냈습니다. 몇 시 몇 분일까요?",
             f"짧은바늘 {J(h,'과와')} {h%12+1} 사이, 긴바늘 {m//5} → {h}시 {m}분", f"{h}시 {m}분", "시각 읽기", clock_svg(h, m))


def g22_7_2(r):
    h = r.randint(1, 12); m = r.choice([x for x in range(1, 60) if x % 5])
    return P("시계가 가리키는 시각은 몇 시 몇 분일까요? (긴바늘이 가리키는 작은 눈금까지 세어 보세요.)",
             f"긴바늘 {m//5}에서 작은 눈금 {m%5}칸 더 → {m}분", f"{h}시 {m}분", "시각 읽기", clock_svg(h, m))


def g22_7_3(r):
    h = r.randint(1, 12); k = r.randint(1, 11)
    s = r.choice(["영화가 시작했습니다", "기차가 출발했습니다", "수영 수업이 끝났습니다"])
    return P(f"짧은바늘이 {J(h,'과와')} {h%12+1} 사이를, 긴바늘이 {J(k,'을를')} 가리킬 때 {s}. 몇 시 몇 분일까요?",
             f"긴바늘 {k} → 5×{k}={5*k}분", f"{h}시 {5*k}분", "시각 읽기")


def g22_7_4(r):
    h = r.randint(1, 11); m = r.choice([40, 45, 50, 55])
    return P(f"{J(nm(r),'은는')} {h}시 {m}분에 집을 나섰습니다. 이 시각은 {h+1}시 몇 분 전일까요?",
             f"60-{m}={60-m} → {h+1}시 {60-m}분 전", f"{h+1}시 {60-m}분 전", "몇 분 전")


def g22_7_5(r):
    cls = ["1교시", "2교시", "3교시", "4교시"]
    st = r.choice([(9, 0), (8, 50), (9, 10)])
    ts = []; t = st[0] * 60 + st[1]
    gap = r.choice([50, 55])
    for _ in range(4):
        ts.append(divmod(t, 60)); t += gap
    k = r.randrange(1, 4)
    h, m = ts[k]
    return P(f"우리 반 수업 시간표입니다. {J(cls[k],'이가')} 시작할 때 시계의 긴바늘은 어떤 숫자를 가리킬까요?",
             f"{tm(h, m)} → 긴바늘 {m//5 if m else 12}", f"{m//5 if m else 12}", "표 읽기",
             table_html(["수업", "시작"], [[cls[i], tm(*ts[i])] for i in range(4)]))


def g22_7_6(r):
    ns = nm(r, 3); h = r.randint(7, 8)
    ms = r.sample(range(5, 60, 5), 3)
    k = ms.index(min(ms))
    return P(f"아침에 학교에 도착한 시각입니다. {J(ns[0],'은는')} {h}시 {ms[0]}분, {J(ns[1],'은는')} {h}시 {ms[1]}분, {J(ns[2],'은는')} {h}시 {ms[2]}분입니다. 가장 먼저 도착한 사람은 누구일까요?",
             f"{h}시 {min(ms)}분이 가장 빠름", ns[k], "시각 비교")


# ---------- Part 8 시간 (걸린 시간·하루·달력) ----------
def g22_8_1(r):
    h, m = r.randint(1, 2), r.randrange(10, 60, 5)
    if r.random() < 0.5:
        return P(f"{J(nm(r),'은는')} {h}시간 {m}분 동안 책을 읽었습니다. 몇 분 동안 읽었을까요?",
                 f"{h}시간 {m}분={60*h}+{m}={60*h+m}분", f"{60*h+m}분", "1시간=60분")
    return P(f"놀이공원에서 {60*h+m}분 동안 놀았습니다. 몇 시간 몇 분 동안 놀았을까요?",
             f"{60*h+m}분=60×{h}+{m} → {h}시간 {m}분", f"{h}시간 {m}분", "1시간=60분")


def g22_8_2(r):
    sh, sm = r.randint(1, 10), r.randrange(0, 60, 10); d = r.randrange(20, 130, 10)
    t = sh * 60 + sm + d; eh, em = divmod(t, 60)
    s = r.choice(["축구를 했습니다", "피아노 연습을 했습니다", "그림을 그렸습니다", "도서관에 있었습니다"])
    return P(f"{J(nm(r),'은는')} {tm(sh, sm)}부터 {tm(eh, em)}까지 {s}. 걸린 시간은 몇 시간 몇 분(또는 몇 분)일까요?",
             f"{tm(sh, sm)} → {tm(eh, em)}: {d}분", dur(d), "걸린 시간")


def g22_8_3(r):
    a, b = r.randint(7, 11), r.randint(1, 6)
    s = r.choice(["놀이공원에 있었습니다", "할머니 댁에 있었습니다", "캠핑장에서 놀았습니다"])
    return P(f"{J(nm(r),'은는')} 오전 {a}시부터 오후 {b}시까지 {s}. 모두 몇 시간일까요?",
             f"(12-{a})+{b}={12-a+b}", f"{12-a+b}시간", "오전과 오후")


def g22_8_4(r):
    a, b = r.randint(1, 4), r.randint(1, 6)
    s = r.choice(["여름 방학", "할머니 댁에 머문 기간", "캠프 기간"])
    return P(f"{J(s,'은는')} {a}주일 {b}일입니다. 모두 며칠일까요?",
             f"7×{a}+{b}={7*a+b}", f"{7*a+b}일", "1주일=7일")


def g22_8_5(r):
    st = r.randrange(7); days = r.choice([30, 31])
    wd = r.randrange(7); k = r.randint(2, 4)
    first = (wd - st) % 7 + 1
    date = first + 7 * (k - 1)
    rows = []; d = 1 - st
    while d <= days:
        rows.append([str(x) if 1 <= x <= days else "" for x in range(d, d + 7)])
        d += 7
    rows = rows[:3]
    tab = table_html(DAYS, rows, first_col_head=False).replace("<td></td>", "<td>&nbsp;</td>")
    return P(f"어느 달 달력의 앞부분입니다. 이달의 {ORD[k]} {DAYS[wd]}요일은 며칠일까요?",
             f"첫째 {DAYS[wd]}요일 {first}일 → {first}+7×{k-1}={date}", f"{date}일", "달력", tab)


def g22_8_6(r):
    sh, sm = r.randint(1, 10), r.randrange(0, 60, 5); d = r.randrange(15, 100, 5)
    eh, em = divmod(sh * 60 + sm + d, 60)
    s = r.choice(["영화", "연극", "수영 수업", "독서 모임"])
    return P(f"{J(s,'이가')} {tm(sh, sm)}에 시작하여 {dur(d)} 동안 했습니다. 끝난 시각은 몇 시 몇 분일까요?",
             f"{tm(sh, sm)}+{d}분 → {tm(eh, em)}", tm(eh, em), "끝난 시각")


def g22_8_7(r):
    ms = r.sample([1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 2)
    dd = {1: 31, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
    return P(f"{J(nm(r),'은는')} {ms[0]}월 1일부터 {ms[0]}월 마지막 날까지, 그리고 {ms[1]}월 한 달 내내 줄넘기를 했습니다. 줄넘기를 한 날은 모두 며칠일까요?",
             f"{dd[ms[0]]}+{dd[ms[1]]}={dd[ms[0]]+dd[ms[1]]}", f"{dd[ms[0]]+dd[ms[1]]}일", "달의 날수")


# ---------- Part 9 표와 그래프 ----------
SURV = [("좋아하는 계절", ["봄", "여름", "가을", "겨울"]), ("좋아하는 간식", ["떡볶이", "피자", "과자", "과일"]),
        ("배우고 싶은 악기", ["피아노", "기타", "드럼", "바이올린"]), ("좋아하는 동물", ["강아지", "고양이", "토끼", "햄스터"])]


def g22_9_1(r):
    t, labs = r.choice(SURV); v = [r.randint(2, 9) for _ in range(4)]
    return P(f"우리 반 친구들이 {J(t,'을를')} 조사하여 표로 나타냈습니다. 조사한 친구는 모두 몇 명일까요?",
             f"{'+'.join(map(str, v))}={sum(v)}", f"{sum(v)}명", "표의 합계",
             table_html(["종류"] + labs + ["합계"], [["학생 수(명)"] + v + ["?"]]))


def g22_9_2(r):
    t, labs = r.choice(SURV); v = [r.randint(2, 9) for _ in range(4)]; k = r.randrange(4)
    cells = [str(x) if i != k else "?" for i, x in enumerate(v)]
    rest = sum(v) - v[k]
    return P(f"{J(t,'을를')} 조사하여 표로 나타냈습니다. {J(labs[k],'을를')} 좋아하는 학생은 몇 명일까요?" if t != "배우고 싶은 악기" else
             f"{J(t,'을를')} 조사하여 표로 나타냈습니다. {J(labs[k],'을를')} 배우고 싶은 학생은 몇 명일까요?",
             f"{sum(v)}-{rest}={v[k]}", f"{v[k]}명", "표의 빈칸",
             table_html(["종류"] + labs + ["합계"], [["학생 수(명)"] + cells + [str(sum(v))]]))


def g22_9_3(r):
    t, labs = r.choice(SURV); v = r.sample(range(1, 8), 4)
    big = r.random() < 0.5
    k = v.index(max(v) if big else min(v))
    return P(f"{J(t,'을를')} 조사하여 ○ 그래프로 나타냈습니다. 가장 {'많은' if big else '적은'} 학생이 고른 것은 무엇이고 몇 명일까요?",
             f"○가 가장 {'많은' if big else '적은'} 것 → {labs[k]} {v[k]}명", f"{labs[k]}, {v[k]}명", "○ 그래프",
             circle_graph(labs, v, t))


def g22_9_4(r):
    t, labs = r.choice(SURV); v = r.sample(range(1, 8), 4)
    i, j = r.sample(range(4), 2)
    if v[i] < v[j]:
        i, j = j, i
    return P(f"{J(t,'을를')} 조사하여 ○ 그래프로 나타냈습니다. {J(labs[i],'은는')} {labs[j]}보다 몇 명 더 많을까요?",
             f"{v[i]}-{v[j]}={v[i]-v[j]}", f"{v[i]-v[j]}명", "○ 그래프",
             circle_graph(labs, v, t))


def g22_9_5(r):
    t, labs = r.choice(SURV[:2] + SURV[3:]); labs = labs[:3]
    while True:
        L = [r.choice(labs) for _ in range(r.randint(8, 10))]
        c = [L.count(x) for x in labs]
        if min(c) > 0:
            break
    k = r.randrange(3)
    return P(f"친구들이 {J(t,'을를')} 조사했습니다. {', '.join(L)}. 표로 나타낼 때 {labs[k]} 칸에 쓸 수는 얼마일까요?",
             f"{labs[k]} 세기 → {c[k]}", f"{c[k]}", "자료를 표로")


def g22_9_6(r):
    cls = ["1반", "2반", "3반"]
    v = [[r.randint(8, 15), r.randint(8, 15)] for _ in range(3)]
    q = r.randrange(2)
    if q == 0:
        k = r.randrange(3); ans = sum(v[k]); qq = f"{cls[k]} 학생은 모두"; eq = f"{v[k][0]}+{v[k][1]}={ans}"
    else:
        g = r.randrange(2); ans = sum(x[g] for x in v); qq = f"세 반의 {['남학생', '여학생'][g]}은 모두"
        eq = "+".join(str(x[g]) for x in v) + f"={ans}"
    return P(f"반별 남학생과 여학생 수를 표로 나타냈습니다. {qq} 몇 명일까요?", eq, f"{ans}명", "표 읽기",
             table_html(["반", "남학생", "여학생"], [[cls[i]] + v[i] for i in range(3)]))


def g22_9_7(r):
    t, labs = r.choice(SURV); v = [r.randint(2, 9) for _ in range(4)]; k = r.randrange(4)
    others = [f"{labs[i]} {v[i]}명" for i in range(4) if i != k]
    return P(f"우리 반 {sum(v)}명이 {J(t,'을를')} 조사했습니다. {', '.join(others)}입니다. 나머지는 모두 {J(labs[k],'을를')} 골랐다면 {J(labs[k],'을를')} 고른 학생은 몇 명일까요?",
             f"{sum(v)}-" + "-".join(str(v[i]) for i in range(4) if i != k) + f"={v[k]}", f"{v[k]}명", "표의 빈칸")


def g22_9_8(r):
    t, labs = r.choice(SURV); v = r.sample(range(2, 9), 4)
    k = v.index(max(v))
    return P(f"{J(t,'을를')} 조사했더니 {', '.join(f'{a} {b}명' for a, b in zip(labs, v))}이었습니다. ○ 그래프로 나타낼 때 ○를 가장 높이 쌓는 것은 무엇이고, ○는 몇 개일까요?",
             f"{max(v)}명이 가장 많음 → {labs[k]}", f"{labs[k]}, {max(v)}개", "○ 그래프")


# ---------- Part 10 규칙 찾기 ----------
def g22_10_1(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    rh, ch = [a, a + 1, a + 2], [b, b + 1, b + 2, b + 3]
    st = (r.randrange(3), r.randrange(4))
    v = rh[st[0]] + ch[st[1]]
    return P("덧셈표의 일부분입니다. 오른쪽으로 갈수록, 아래로 갈수록 1씩 커집니다. ★에 알맞은 수는 얼마일까요?",
             f"{rh[st[0]]}+{ch[st[1]]}={v}", f"{v}", "덧셈표", grid_table(rh, ch, lambda x, y: x + y, st))


def g22_10_2(r):
    a, b = r.randint(2, 7), r.randint(2, 7)
    rh, ch = [a, a + 1, a + 2], [b, b + 1, b + 2]
    st = (r.randrange(3), r.randrange(3))
    v = rh[st[0]] * ch[st[1]]
    return P(f"곱셈표의 일부분입니다. ★에 알맞은 수는 얼마일까요? ({rh[st[0]]}단에서는 곱이 {rh[st[0]]}씩 커져요.)",
             f"{rh[st[0]]}×{ch[st[1]]}={v}", f"{v}", "곱셈표", grid_table(rh, ch, lambda x, y: x * y, st))


def g22_10_3(r):
    s0, d = r.randint(1, 3), r.randint(2, 4); k = r.randint(5, 7)
    seq = [s0 + d * i for i in range(4)]
    return P(f"쌓기나무를 규칙에 따라 {', '.join(map(str, seq))}개, …로 쌓고 있습니다. {['', '', '', '', '', '다섯째', '여섯째', '일곱째'][k]}에는 쌓기나무가 몇 개 필요할까요?",
             f"{d}개씩 늘어남 → {s0}+{d}×{k-1}={s0+d*(k-1)}", f"{s0+d*(k-1)}개", "쌓기나무 규칙")


def g22_10_4(r):
    d = r.choice([3, 4, 5, 9, 100, 1000]); n = 6
    s = r.randint(1, 50) if d < 100 else r.randint(1000, 9999 - d * n)
    seq = [s + d * i for i in range(n)]; k = r.randrange(1, n)
    show = [str(x) if i != k else "□" for i, x in enumerate(seq)]
    return P(f"규칙에 따라 수를 늘어놓았습니다. □에 알맞은 수는 얼마일까요? {', '.join(show)}",
             f"{d}씩 커지는 규칙 → {seq[k]}", f"{seq[k]}", "수의 규칙")


def g22_10_5(r):
    d = r.randint(1, 7); wd = r.randrange(7); k = r.randint(1, 3)
    return P(f"어느 달 {d}일은 {DAYS[wd]}요일입니다. 달력에서 같은 요일은 7일마다 돌아옵니다. {d}일부터 세어 {k}주일 뒤의 {DAYS[wd]}요일은 며칠일까요?",
             f"{d}+7×{k}={d+7*k}", f"{d+7*k}일", "달력 규칙")


def g22_10_6(r):
    pool = r.choice([["○", "△", "□"], ["빨강", "노랑", "파랑"], ["사과", "배", "귤"]])
    L = r.choice([3, 4])
    unit = [r.choice(pool) for _ in range(L)]
    while len(set(unit)) == 1:
        unit = [r.choice(pool) for _ in range(L)]
    shown = [unit[i % L] for i in range(L * 2)]
    k = r.randint(15, 25)
    ans = unit[(k - 1) % L]
    return P(f"규칙에 따라 늘어놓았습니다. {', '.join(shown)}, … 처음부터 세어 {k}째에 오는 것은 무엇일까요?",
             f"{L}개씩 반복, {k}째는 묶음 안에서 {(k-1)%L+1}째 → {ans}", ans, "모양의 규칙")


UNITS = [
    ("네 자리 수 (천·자리값)", "1000이 ■개, 100이 ▲개, 10이 ●개 …", [g22_1_1, g22_1_2, g22_1_3, g22_1_4, g22_1_5, g22_1_6]),
    ("네 자리 수 (뛰어 세기·크기 비교)", "천의 자리부터 차례로 비교해요.", [g22_2_1, g22_2_2, g22_2_3, g22_2_4, g22_2_5, g22_2_6]),
    ("곱셈구구 (2·5·3·6단)", "■단은 ■씩 커져요!", [g22_3_1, g22_3_2, g22_3_3, g22_3_4, g22_3_5, g22_3_6]),
    ("곱셈구구 (4·8·7·9단)", "'■씩 ▲묶음', '■의 ▲배'는 ■×▲", [g22_4_1, g22_4_2, g22_4_3, g22_4_4, g22_4_5, g22_4_6]),
    ("곱셈구구 (1단·0의 곱·곱셈표)", "1×■=■, 0×■=0, ■×▲=▲×■", [g22_5_1, g22_5_2, g22_5_3, g22_5_4, g22_5_5, g22_5_6]),
    ("길이 재기 (m와 cm)", "1m=100cm! m는 m끼리, cm는 cm끼리 계산해요.", [g22_6_1, g22_6_2, g22_6_3, g22_6_4, g22_6_5, g22_6_6]),
    ("시각 (몇 시 몇 분)", "긴바늘이 가리키는 숫자 × 5 = 분!", [g22_7_1, g22_7_2, g22_7_3, g22_7_4, g22_7_5, g22_7_6]),
    ("시간 (걸린 시간·하루·달력)", "1시간=60분, 하루=24시간, 1주일=7일", [g22_8_1, g22_8_2, g22_8_3, g22_8_4, g22_8_5, g22_8_6, g22_8_7]),
    ("표와 그래프", "표는 수를 세기 쉽고, 그래프는 많고 적음이 한눈에!", [g22_9_1, g22_9_2, g22_9_3, g22_9_4, g22_9_5, g22_9_6, g22_9_7, g22_9_8]),
    ("규칙 찾기", "얼마씩 커지는지, 무엇이 되풀이되는지 찾아요.", [g22_10_1, g22_10_2, g22_10_3, g22_10_4, g22_10_5, g22_10_6]),
]
