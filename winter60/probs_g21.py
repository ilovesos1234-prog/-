# 초등 2-1 문장제 템플릿 (2022 개정: 세 자리 수, 여러 가지 도형, 덧셈과 뺄셈, 길이 재기, 분류하기, 곱셈)
from common import *

ITEMS = [("사탕", "개"), ("구슬", "개"), ("색종이", "장"), ("스티커", "장"), ("공책", "권"),
         ("연필", "자루"), ("딱지", "장"), ("귤", "개"), ("쿠키", "개"), ("동화책", "권")]


def it(r):
    return r.choice(ITEMS)


def K(n, u, p):
    return J(f"{n}{u}", p)


def RO(w):
    w = str(w); ch = w[-1]
    if ch.isdigit():
        return w + ("으로" if ch in "036" else "로")
    if "가" <= ch <= "힣" and (ord(ch) - 0xAC00) % 28 == 8:
        return w + "로"
    return J(w, "으로")


def ruler_svg(s, e, n=12):
    W = 14 + 10 * n
    o = [f'<svg viewBox="0 0 {W} 44" class="fig" style="width:{min(42, W*0.27):.0f}mm">',
         f'<rect x="{7+10*s}" y="4" width="{10*(e-s)}" height="9" rx="2" fill="{GREEN}"/>',
         f'<rect x="3" y="17" width="{W-6}" height="22" fill="{LIGHT}" stroke="{DEEP}" stroke-width="0.8"/>']
    for k in range(n + 1):
        x = 7 + 10 * k
        o.append(f'<line x1="{x}" y1="17" x2="{x}" y2="25" stroke="#333" stroke-width="0.7"/>')
        o.append(f'<line x1="{x+5}" y1="17" x2="{x+5}" y2="21" stroke="#777" stroke-width="0.4"/>' if k < n else "")
        o.append(f'<text x="{x}" y="34" font-size="6.5" text-anchor="middle" fill="#333">{k}</text>')
    o.append("</svg>")
    return "".join(o)


def grid_svg(rows, cols, col=GREEN):
    W, H = 8 + 11 * cols, 8 + 11 * rows
    o = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:{min(36, W*0.3):.0f}mm">']
    for i in range(rows):
        for j in range(cols):
            o.append(f'<circle cx="{9.5+11*j}" cy="{9.5+11*i}" r="4" fill="{col}"/>')
    o.append("</svg>")
    return "".join(o)


# ---------- Part 1 세 자리 수 (백·몇백·자리값) ----------
def g21_1_1(r):
    a, b, c = r.randint(1, 9), r.randint(0, 9), r.randint(0, 9); n = 100 * a + 10 * b + c
    if r.random() < 0.5:
        return P(f"100원짜리 동전 {a}개, 10원짜리 동전 {b}개, 1원짜리 동전 {c}개는 모두 얼마일까요?",
                 f"100이 {a}, 10이 {b}, 1이 {c} → {n}", f"{n}원", "세 자리 수 만들기")
    return P(f"구슬이 100개씩 {a}상자, 10개씩 {b}봉지, 낱개 {c}개 있습니다. 구슬은 모두 몇 개일까요?",
             f"100이 {a}, 10이 {b}, 1이 {c} → {n}", f"{n}개", "세 자리 수 만들기")


def g21_1_2(r):
    while True:
        n = r.randint(100, 999); d = str(n)
        if len(set(d)) == 3 and "0" not in d:
            break
    k = r.randrange(3); val = int(d[k]) * 10 ** (2 - k)
    return P(f"수 {n}에서 숫자 {J(d[k],'은는')} 얼마를 나타낼까요?",
             f"{['백','십','일'][k]}의 자리 숫자 {d[k]} → {val}", f"{val}", "자리값")


def g21_1_3(r):
    k = r.randint(2, 9)
    if r.random() < 0.5:
        return P(f"한 상자에 100개씩 든 귤이 {k}상자 있습니다. 귤은 모두 몇 개일까요?",
                 f"100이 {k}개 → {100*k}", f"{100*k}개", "몇백")
    return P(f"10장씩 묶은 색종이가 {10*k}묶음 있습니다. 색종이는 모두 몇 장일까요?",
             f"10이 {10*k}개 → {100*k}", f"{100*k}장", "몇백")


def g21_1_4(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(0, 9)
    n = 100 * a + 10 * b + c
    if r.random() < 0.5:
        return P(f"{J(nm(r),'은는')} 사탕 {n}개를 100개씩 상자에 담으려고 합니다. 100개짜리 상자는 몇 개까지 채울 수 있을까요?",
                 f"{n} → 100이 {a}개, 10이 {b}개, 1이 {c}개", f"{a}상자", "자리값")
    return P(f"{J(n,'은는')} 100이 {a}개, 10이 몇 개, 1이 {c}개인 수입니다. 10은 몇 개일까요?",
             f"{n} → 100이 {a}개, 10이 {b}개, 1이 {c}개", f"{b}개", "자리값")


def g21_1_5(r):
    ns = nm(r, 3); v = [(r.randint(1, 5), r.randint(0, 9)) for _ in range(3)]
    k = r.randrange(3); n = 100 * v[k][0] + 10 * v[k][1]
    return P(f"친구들이 저금통에 모은 동전을 표로 나타냈습니다. {J(ns[k],'이가')} 모은 돈은 모두 얼마일까요?",
             f"100이 {v[k][0]}, 10이 {v[k][1]} → {n}", f"{n}원", "표 읽기",
             table_html(["이름", "100원", "10원"], [[ns[i], f"{v[i][0]}개", f"{v[i][1]}개"] for i in range(3)]))


def g21_1_6(r):
    d = r.sample(range(1, 10), 3)
    big = r.random() < 0.5
    s = sorted(d, reverse=big)
    n = int("".join(map(str, s)))
    return P(f"수 카드 {d[0]}, {d[1]}, {J(d[2],'을를')} 한 번씩 써서 세 자리 수를 만들려고 합니다. 가장 {'큰' if big else '작은'} 수는 얼마일까요?",
             f"{'큰' if big else '작은'} 수부터 백, 십, 일의 자리에 → {n}", f"{n}", "수 카드")


# ---------- Part 2 세 자리 수 (뛰어 세기·크기 비교) ----------
def g21_2_1(r):
    d = r.choice([1, 10, 100]); k = r.randint(3, 5)
    s = r.randint(100, 999 - d * k)
    seq = [s + d * i for i in range(k + 1)]
    return P(f"{s}에서부터 {d}씩 {k}번 뛰어 세면 얼마가 될까요?",
             " → ".join(map(str, seq)), f"{seq[-1]}", "뛰어 세기")


def g21_2_2(r):
    a = nm(r); s = r.randrange(100, 500, 10); d = r.choice([10, 100]); k = r.randint(3, 5)
    seq = [s + d * i for i in range(k + 1)]
    return P(f"{a}의 저금통에 {s}원이 있습니다. 하루에 {d}원씩 {k}일 동안 더 넣으면 모두 얼마가 될까요?",
             " → ".join(map(str, seq)), f"{seq[-1]}원", "뛰어 세기")


def g21_2_3(r):
    a, b = nm(r, 2); x, y = r.sample(range(101, 999), 2)
    s = r.choice([("줄넘기", "번"), ("하루 걸음 수", "걸음"), ("모은 병뚜껑", "개")])
    w = a if x > y else b
    return P(f"{s[0]} 기록이 {J(a,'은는')} {x}{s[1]}, {J(b,'은는')} {y}{s[1]}입니다. 누구의 기록이 더 많을까요?",
             f"{x}{'>' if x>y else '<'}{y}", w, "크기 비교")


def g21_2_4(r):
    v = r.sample(range(100, 1000), 3)
    big = r.random() < 0.5
    t = max(v) if big else min(v)
    s = r.choice(["산", "건물", "탑"])
    names = r.sample(["가", "나", "다"], 3)
    return P(f"높이가 {', '.join(f'{x}m' for x in v)}인 {s} 세 곳이 있습니다. 가장 {'높은' if big else '낮은'} {J(s,'은는')} 몇 m일까요?",
             ">".join(map(str, sorted(v, reverse=True))), f"{t}m", "가장 큰 수")


def g21_2_5(r):
    a = r.randint(1, 9); b = r.randint(0, 9); t = r.randint(1, 7)
    big = r.random() < 0.5
    if big:
        ds = list(range(t + 1, 10))
        q = f"세 자리 수 {a}{b}□는 {100*a+10*b+t}보다 큽니다."
    else:
        ds = list(range(0, t))
        q = f"세 자리 수 {a}{b}□는 {100*a+10*b+t}보다 작습니다."
    return P(f"{q} □ 안에 들어갈 수 있는 숫자는 모두 몇 개일까요?",
             f"□: {', '.join(map(str, ds))} → {len(ds)}개", f"{len(ds)}개", "□ 안의 수")


def g21_2_6(r):
    st = r.randint(1, 8) * 100 + r.randint(0, 5) * 10
    d = r.choice([10, 100]) if st < 600 else 10
    cells = [st + d * i for i in range(5)]
    k = r.randrange(1, 5)
    show = [str(x) if i != k else "?" for i, x in enumerate(cells)]
    return P(f"뛰어 센 수를 표에 썼습니다. ?에 알맞은 수는 얼마일까요?",
             f"{d}씩 뛰어 세기 → {cells[k]}", f"{cells[k]}", "뛰어 세기(표)", table_rows_html([["수"] + show]))


# ---------- Part 3 여러 가지 도형 ----------
SHP = [("삼각형", 3), ("사각형", 4), ("오각형", 5), ("육각형", 6)]


def g21_3_1(r):
    (a, x), (b, y) = r.sample(SHP, 2)
    m, n = r.randint(1, 4), r.randint(1, 4)
    what = r.choice(["변", "꼭짓점"])
    return P(f"{a} {m}개와 {b} {n}개가 있습니다. {J(what,'은는')} 모두 몇 개일까요?",
             "+".join([str(x)] * m + [str(y)] * n) + f"={x*m+y*n}", f"{x*m+y*n}개", "변과 꼭짓점")


def g21_3_2(r):
    (a, x) = r.choice(SHP)
    what = r.choice(["변", "꼭짓점"])
    return P(f"곧은 선 {x}개로 둘러싸인 도형이 있습니다. 이 도형의 이름은 무엇이고, {J(what,'은는')} 몇 개일까요?",
             f"변 {x}개 → {a}", f"{a}, {x}개", "도형의 이름")


def g21_3_3(r):
    v = r.sample(range(2, 10), 3)
    k = r.randrange(3)
    labs = ["삼각형", "사각형", "원"]
    return P(f"칠교 놀이와 그림 그리기에 쓴 도형을 세어 표로 나타냈습니다. 쓴 도형은 모두 몇 개일까요?",
             f"{v[0]}+{v[1]}+{v[2]}={sum(v)}", f"{sum(v)}개", "표 읽기",
             table_html(["도형"] + labs, [["수(개)"] + v]))


def g21_3_4(r):
    a, b, c = r.randint(2, 5), r.randint(1, 4), r.randint(0, 3)
    n = nm(r)
    if c:
        return P(f"{J(n,'은는')} 쌓기나무로 모양을 만들었습니다. 1층에 {a}개, 2층에 {b}개, 3층에 {c}개를 쌓았습니다. 쌓기나무는 모두 몇 개일까요?",
                 f"{a}+{b}+{c}={a+b+c}", f"{a+b+c}개", "쌓기나무")
    return P(f"{J(n,'은는')} 쌓기나무로 모양을 만들었습니다. 1층에 {a}개, 2층에 {b}개를 쌓았습니다. 쌓기나무는 모두 몇 개일까요?",
             f"{a}+{b}={a+b}", f"{a+b}개", "쌓기나무")


def g21_3_5(r):
    k = r.randrange(4); (a, x) = SHP[k]
    n = r.randint(2, 5)
    return P(f"{J(nm(r),'은는')} 성냥개비로 {a} {n}개를 따로따로 만들려고 합니다. 성냥개비는 모두 몇 개 필요할까요?",
             "+".join([str(x)] * n) + f"={x*n}", f"{x*n}개", "도형 만들기")


def g21_3_6(r):
    k = r.choice([0, 1, 2, 3]); (a, x) = SHP[k]; (b, y) = r.choice([t for t in SHP if t[0] != a])
    if r.random() < 0.5:
        return P(f"{a}의 꼭짓점 수와 {b}의 변 수를 더하면 얼마일까요?", f"{x}+{y}={x+y}", f"{x+y}", "변과 꼭짓점")
    return P(f"{a}의 변 수와 원의 꼭짓점 수를 더하면 얼마일까요?", f"{x}+0={x}", f"{x}", "변과 꼭짓점")


# ---------- Part 4 덧셈 (받아올림 있음) ----------
def cadd2(r, lo=11, hi=89, total=None):
    while True:
        a, b = r.randint(lo, hi), r.randint(lo, hi)
        if a % 10 + b % 10 >= 10 and (total is None or (a + b < 100) == total):
            return a, b


def g21_4_1(r):
    a = nm(r); (i, u) = it(r)
    while True:
        x, y = r.randint(15, 89), r.randint(3, 9)
        if x % 10 + y >= 10:
            break
    return P(f"{J(a,'은는')} {i} {K(x,u,'을를')} 가지고 있었습니다. {K(y,u,'을를')} 더 샀습니다. {J(i,'은는')} 모두 몇 {u}일까요?",
             f"{x}+{y}={x+y}", f"{x+y}{u}", "늘어나기")


def g21_4_2(r):
    a, b = nm(r, 2); x, y = cadd2(r, 15, 60, True)
    s = r.choice([("딱지를", "장", "모았습니다"), ("동화책을", "쪽", "읽었습니다"), ("줄넘기를", "번", "했습니다")])
    return P(f"{s[0]} {J(a,'은는')} {x}{s[1]}, {J(b,'은는')} {y}{s[1]} {s[2]}. 두 사람의 기록을 더하면 모두 몇 {s[1]}일까요?",
             f"{x}+{y}={x+y}", f"{x+y}{s[1]}", "합치기")


def g21_4_3(r):
    x, y = cadd2(r, 45, 95, False)
    s = r.choice([("과수원에서 사과를 어제", "개, 오늘", "개 땄습니다", "딴 사과는", "개"),
                  ("공연장에 어른이", "명, 어린이가", "명 왔습니다", "온 사람은", "명"),
                  ("도서관에 동화책이", "권, 과학책이", "권 있습니다", "책은", "권")])
    return P(f"{s[0]} {x}{s[1]} {y}{s[2]}. {s[3]} 모두 몇 {s[4]}일까요?",
             f"{x}+{y}={x+y}", f"{x+y}{s[4]}", "합치기")


def g21_4_4(r):
    labs = ["1반", "2반", "3반", "4반"]
    while True:
        v = r.sample(range(15, 49), 4)
        i, j = r.sample(range(4), 2)
        if v[i] % 10 + v[j] % 10 >= 10:
            break
    return P(f"반별로 모은 우유갑의 수를 그래프로 나타냈습니다. {J(labs[i],'과와')} {labs[j]}에서 모은 우유갑은 모두 몇 개일까요?",
             f"{v[i]}+{v[j]}={v[i]+v[j]}", f"{v[i]+v[j]}개", "그래프 읽기", bar_svg(labs, v, "개", "모은 우유갑"))


def g21_4_5(r):
    x, y = cadd2(r, 25, 80)
    return P(f"{J(nm(r),'은는')} {x}보다 {y} 큰 수를 생각했습니다. 생각한 수는 얼마일까요?",
             f"{x}+{y}={x+y}", f"{x+y}", "더 큰 수")


def g21_4_6(r):
    x, y = cadd2(r, 15, 70, True)
    p = r.choice([("버스에", "명이 타고 있었습니다", "명이 더 탔습니다", "버스에 탄 사람은", "명"),
                  ("주차장에 자동차가", "대 있었습니다", "대가 더 들어왔습니다", "주차장의 자동차는", "대")])
    return P(f"{p[0]} {x}{p[1]}. 다음에 {y}{p[2]}. 지금 {p[3]} 모두 몇 {p[4]}일까요?",
             f"{x}+{y}={x+y}", f"{x+y}{p[4]}", "늘어나기")


# ---------- Part 5 뺄셈 (받아내림 있음) ----------
def csub2(r, one=False, tens=False):
    while True:
        a = r.randint(20, 99)
        if tens:
            a = r.randint(2, 9) * 10
        b = r.randint(2, 9) if one else r.randint(11, a - 1 if a > 12 else 12)
        if b < a and a % 10 < b % 10:
            return a, b


def g21_5_1(r):
    a = nm(r); (i, u) = it(r); x, y = csub2(r, one=True)
    return P(f"{J(a,'은는')} {i} {K(x,u,'을를')} 가지고 있었습니다. 그중 {K(y,u,'을를')} 친구에게 주었습니다. 남은 {J(i,'은는')} 몇 {u}일까요?",
             f"{x}-{y}={x-y}", f"{x-y}{u}", "덜어내기")


def g21_5_2(r):
    x, y = csub2(r, tens=True)
    s = r.choice([("색종이", "장", "썼습니다"), ("달걀", "개", "팔았습니다"), ("귤", "개", "나누어 주었습니다")])
    return P(f"{J(s[0],'이가')} {x}{s[1]} 있었습니다. 그중 {K(y,s[1],'을를')} {s[2]}. 남은 {J(s[0],'은는')} 몇 {s[1]}일까요?",
             f"{x}-{y}={x-y}", f"{x-y}{s[1]}", "(몇십)-(몇십몇)")


def g21_5_3(r):
    a, b = nm(r, 2); x, y = csub2(r)
    s = r.choice([("줄넘기를", "번", "했습니다", "했을까요"), ("동화책을", "쪽", "읽었습니다", "읽었을까요"), ("제기차기를", "번", "했습니다", "했을까요")])
    return P(f"{s[0]} {J(a,'은는')} {x}{s[1]}, {J(b,'은는')} {y}{s[1]} {s[2]}. {J(a,'은는')} {b}보다 몇 {s[1]} 더 많이 {s[3]}?",
             f"{x}-{y}={x-y}", f"{x-y}{s[1]}", "비교하기")


def g21_5_4(r):
    x, y = csub2(r)
    g = r.choice([("남학생", "여학생", "명", "체육관에 있는 학생은"), ("빨간 장미", "노란 장미", "송이", "꽃집의 장미는"),
                  ("어른", "어린이", "명", "수영장에 온 사람은")])
    return P(f"{g[3]} 모두 {x}{g[2]}입니다. 그중 {J(g[0],'이가')} {y}{g[2]}입니다. {J(g[1],'은는')} 몇 {g[2]}일까요?",
             f"{x}-{y}={x-y}", f"{x-y}{g[2]}", "부분 구하기")


def g21_5_5(r):
    labs = r.sample(["김밥", "샌드위치", "주먹밥", "떡"], 3)
    rows = []
    for l in labs:
        x, y = csub2(r)
        rows.append([l, x, y])
    k = r.randrange(3)
    return P(f"가게에서 아침에 만든 음식과 판 음식의 수를 표로 나타냈습니다. 남은 {J(labs[k],'은는')} 몇 개일까요?",
             f"{rows[k][1]}-{rows[k][2]}={rows[k][1]-rows[k][2]}", f"{rows[k][1]-rows[k][2]}개", "표 읽기",
             table_html(["음식", "만든 수", "판 수"], rows))


def g21_5_6(r):
    x, y = csub2(r)
    return P(f"{x}보다 {y} 작은 수는 얼마일까요?", f"{x}-{y}={x-y}", f"{x-y}", "더 작은 수")


# ---------- Part 6 세 수의 계산·□ 구하기 ----------
def g21_6_1(r):
    while True:
        a, b, c = r.randint(15, 45), r.randint(10, 35), r.randint(10, 30)
        if a + b + c < 100:
            break
    s = r.choice([("동화책을 월요일에", "쪽, 화요일에", "쪽, 수요일에", "쪽 읽었습니다", "읽은 동화책은", "쪽"),
                  ("밭에서 감자를 첫째 날", "개, 둘째 날", "개, 셋째 날", "개 캤습니다", "캔 감자는", "개")])
    return P(f"{s[0]} {a}{s[1]} {b}{s[2]} {c}{s[3]}. {s[4]} 모두 몇 {s[5]}일까요?",
             f"{a}+{b}+{c}={a+b+c}", f"{a+b+c}{s[5]}", "세 수의 덧셈")


def g21_6_2(r):
    while True:
        a, b, c = r.randint(40, 95), r.randint(10, 30), r.randint(10, 30)
        if a - b - c > 0:
            break
    return P(f"{J(nm(r),'은는')} 색종이 {a}장 중에서 종이학을 접는 데 {b}장, 꽃을 접는 데 {c}장을 썼습니다. 남은 색종이는 몇 장일까요?",
             f"{a}-{b}-{c}={a-b-c}", f"{a-b-c}장", "세 수의 뺄셈")


def g21_6_3(r):
    while True:
        a, b, c = r.randint(20, 50), r.randint(10, 30), r.randint(10, 40)
        if a - b + c < 100 and a > b:
            break
    return P(f"버스에 {a}명이 타고 있었습니다. 이번 정류장에서 {b}명이 내리고 {c}명이 탔습니다. 지금 버스에 탄 사람은 몇 명일까요?",
             f"{a}-{b}+{c}={a-b+c}", f"{a-b+c}명", "세 수의 계산")


def g21_6_4(r):
    x, a = r.randint(15, 60), r.randint(15, 39)
    return P(f"{J(nm(r),'은는')} 구슬을 몇 개 가지고 있었습니다. 친구에게 {a}개를 받았더니 {x+a}개가 되었습니다. 처음에 가진 구슬은 몇 개일까요?",
             f"□+{a}={x+a}, □={x+a}-{a}={x}", f"{x}개", "□ 구하기")


def g21_6_5(r):
    x, a = r.randint(30, 90), r.randint(12, 29)
    while x - a < 10:
        x = r.randint(30, 90)
    return P(f"어떤 수에서 {J(a,'을를')} 뺐더니 {J(x-a,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"□-{a}={x-a}, □={x-a}+{a}={x}", f"{x}", "□ 구하기")


def g21_6_6(r):
    x, a = r.randint(20, 70), r.randint(12, 29)
    return P(f"어떤 수에 {J(a,'을를')} 더해야 할 것을 잘못하여 뺐더니 {J(x-a,'이가')} 되었습니다. 바르게 계산하면 얼마일까요?" if x > a else
             f"어떤 수에 {J(a,'을를')} 더했더니 {J(x+a,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"□-{a}={x-a}, □={x}, {x}+{a}={x+a}" if x > a else f"□+{a}={x+a}, □={x}",
             f"{x+a}" if x > a else f"{x}", "잘못 계산한 식")


def g21_6_7(r):
    ns = nm(r, 3)
    while True:
        v = [r.randint(15, 40) for _ in range(3)]
        if sum(v) < 100:
            break
    return P("세 친구가 모은 빈 병의 수를 표로 나타냈습니다. 세 친구가 모은 빈 병은 모두 몇 개일까요?",
             f"{v[0]}+{v[1]}+{v[2]}={sum(v)}", f"{sum(v)}개", "표 읽기", table_html(["이름"] + ns, [["빈 병(개)"] + v]))


# ---------- Part 7 길이 재기 ----------
def g21_7_1(r):
    L = r.randint(3, 9); s = r.choice([0, 0, 1, 2, 3])
    s = min(s, 12 - L)
    th = r.choice(["지우개", "크레파스", "열쇠", "머리핀", "건전지"])
    return P(f"자로 {th}의 길이를 재었습니다. {J(th,'은는')} 몇 cm일까요?",
             f"{s+L}-{s}={L}" if s else f"0부터 {L}까지 → {L}", f"{L}cm", "자로 재기", ruler_svg(s, s + L))


def g21_7_2(r):
    a, b = nm(r, 2); x, y = r.sample(range(6, 13), 2)
    w = a if x < y else b
    return P(f"같은 책상의 긴 쪽을 {J(a,'은는')} 자기 뼘으로 {x}번, {J(b,'은는')} 자기 뼘으로 {y}번 재었습니다. 누구의 뼘이 더 길까요?",
             f"{min(x,y)}번 < {max(x,y)}번 → 잰 횟수가 적을수록 단위가 길다", w, "단위길이")


def g21_7_3(r):
    u = r.randint(2, 5); k = r.randint(3, 5)
    th = r.choice(["클립", "지우개", "블록"])
    return P(f"길이가 {u}cm인 {J(th,'을를')} {k}개 겹치지 않게 이어 놓았습니다. 이어 놓은 길이는 몇 cm일까요?",
             "+".join([str(u)] * k) + f"={u*k}", f"{u*k}cm", "이어 붙이기")


def g21_7_4(r):
    ns = nm(r, 2); real = r.randint(12, 40)
    e = r.sample([d for d in range(-6, 7) if d], 2)
    while abs(e[0]) == abs(e[1]):
        e = r.sample([d for d in range(-6, 7) if d], 2)
    th = r.choice(["필통", "실내화", "공책", "리코더"])
    w = ns[0] if abs(e[0]) < abs(e[1]) else ns[1]
    return P(f"{th}의 길이를 {J(ns[0],'은는')} {real+e[0]}cm, {J(ns[1],'은는')} {real+e[1]}cm로 어림했습니다. 실제 길이는 {real}cm입니다. 누가 더 가깝게 어림했을까요?",
             f"{abs(e[0])}cm, {abs(e[1])}cm 차이", w, "어림하기")


def g21_7_5(r):
    x, y = r.randint(5, 30), r.randint(5, 30)
    while x == y:
        y = r.randint(5, 30)
    a, b = r.sample(["빨간", "파란", "노란", "초록"], 2)
    if r.random() < 0.5:
        return P(f"{a} 끈은 {x}cm, {b} 끈은 {y}cm입니다. 두 끈을 겹치지 않게 이으면 몇 cm일까요?",
                 f"{x}+{y}={x+y}", f"{x+y}cm", "길이의 합")
    return P(f"{a} 끈은 {x}cm, {b} 끈은 {y}cm입니다. 어느 끈이 몇 cm 더 길까요?",
             f"{max(x,y)}-{min(x,y)}={abs(x-y)}", f"{a if x>y else b} 끈, {abs(x-y)}cm", "길이의 차")


def g21_7_6(r):
    real = r.randint(15, 60); e = r.randint(2, 8) * r.choice([-1, 1])
    th = r.choice(["우산", "줄넘기 손잡이", "필통", "책상 다리"])
    return P(f"{J(nm(r),'은는')} {th}의 길이를 약 {real+e}cm로 어림했습니다. 자로 재어 보니 {real}cm였습니다. 어림한 길이와 잰 길이의 차는 몇 cm일까요?",
             f"{max(real, real+e)}-{min(real, real+e)}={abs(e)}", f"{abs(e)}cm", "어림하기")


# ---------- Part 8 분류하기 ----------
POOLS = [("친구들이 좋아하는 과일", ["사과", "포도", "딸기", "귤"], "명"), ("친구들이 좋아하는 운동", ["축구", "야구", "수영", "줄넘기"], "명"),
         ("체육 창고에 있는 공", ["축구공", "야구공", "농구공", "배구공"], "개"), ("친구들이 학교에 오는 방법", ["버스", "자전거", "자동차", "걸어서"], "명")]


def lst(r, kinds, n):
    while True:
        L = [r.choice(kinds) for _ in range(n)]
        c = [L.count(k) for k in kinds]
        if len(set(c)) == len(c) and min(c) > 0:
            return L, c


def g21_8_1(r):
    t, kinds, u = r.choice(POOLS); kinds = kinds[:3]
    L, c = lst(r, kinds, r.randint(8, 10)); k = r.randrange(3)
    return P(f"{J(t,'을를')} 조사했습니다. {', '.join(L)}. 종류별로 분류하면 {J(kinds[k],'은는')} 몇 {u}일까요?",
             f"{kinds[k]} 세기 → {c[k]}", f"{c[k]}{u}", "분류하여 세기")


def g21_8_2(r):
    t, kinds, u = r.choice(POOLS); kinds = kinds[:3]
    L, c = lst(r, kinds, r.randint(8, 10))
    big = r.random() < 0.5
    k = c.index(max(c) if big else min(c))
    return P(f"{J(t,'을를')} 조사했습니다. {', '.join(L)}. 가장 {'많은' if big else '적은'} 것은 무엇일까요?",
             ", ".join(f"{a} {b}" for a, b in zip(kinds, c)), kinds[k], "분류하여 세기")


def g21_8_3(r):
    t, kinds, u = r.choice(POOLS)
    v = r.sample(range(2, 10), 4)
    return P(f"{J(t,'을를')} 조사하여 표로 나타냈습니다. {'조사한 친구는' if u == '명' else '공은'} 모두 몇 {u}일까요?",
             f"{'+'.join(map(str, v))}={sum(v)}", f"{sum(v)}{u}", "표 읽기",
             table_html(["종류"] + kinds, [[f"수({u})"] + v]))


def g21_8_4(r):
    t, kinds, u = r.choice(POOLS)
    v = r.sample(range(2, 12), 4)
    return P(f"{J(t,'을를')} 조사하여 표로 나타냈습니다. 가장 많은 것은 가장 적은 것보다 몇 {u} 더 많을까요?",
             f"{max(v)}-{min(v)}={max(v)-min(v)}", f"{max(v)-min(v)}{u}", "표 읽기",
             table_html(["종류"] + kinds, [[f"수({u})"] + v]))


def g21_8_5(r):
    v = [[r.randint(1, 9) for _ in range(2)] for _ in range(2)]
    q = r.randrange(4)
    cols = ["빨간색", "파란색"]; holes = ["구멍 2개", "구멍 4개"]
    if q < 2:
        ans = v[0][q] + v[1][q]; qq = f"{cols[q]} 단추"; eq = f"{v[0][q]}+{v[1][q]}={ans}"
    else:
        i = q - 2; ans = v[i][0] + v[i][1]; qq = f"{holes[i]}인 단추"; eq = f"{v[i][0]}+{v[i][1]}={ans}"
    return P(f"단추를 색깔과 구멍 수에 따라 분류하여 표로 나타냈습니다. {J(qq,'은는')} 모두 몇 개일까요?",
             eq, f"{ans}개", "두 기준 분류",
             table_html(["", "빨간색", "파란색"], [[holes[0]] + v[0], [holes[1]] + v[1]]))


def g21_8_6(r):
    legs = [("닭", 2), ("오리", 2), ("강아지", 4), ("고양이", 4), ("참새", 2), ("토끼", 4)]
    pick = r.sample(legs, 5)
    k = r.choice([2, 4])
    c = sum(1 for a, l in pick if l == k)
    while c == 0:
        pick = r.sample(legs, 5); c = sum(1 for a, l in pick if l == k)
    return P(f"{', '.join(a for a, _ in pick[:-1])}, {J(pick[-1][0],'을를')} 다리 수에 따라 분류하려고 합니다. 다리가 {k}개인 동물은 몇 종류일까요?",
             f"다리 {k}개: {', '.join(a for a, l in pick if l == k)} → {c}", f"{c}종류", "기준 정하기")


# ---------- Part 9 곱셈 (묶어 세기·몇씩 몇 묶음) ----------
def g21_9_1(r):
    (i, u) = it(r); a, b = r.randint(2, 5), r.randint(2, 5)
    return P(f"{i} {K(a*b,u,'을를')} {a}{u}씩 묶으면 몇 묶음이 될까요?",
             "+".join([str(a)] * b) + f"={a*b} → {b}묶음", f"{b}묶음", "묶어 세기")


def g21_9_2(r):
    (i, u) = it(r); a, b = r.randint(2, 9), r.randint(2, 5)
    s = r.choice(["한 봉지에", "한 상자에", "한 접시에"])
    c = s.split()[1][:-1]
    return P(f"{s} {i} {a}{u}씩 {b}{c}에 담았습니다. {J(i,'은는')} 모두 몇 {u}일까요?",
             f"{a}씩 {b}묶음 → {'+'.join([str(a)]*b)}={a*b}", f"{a*b}{u}", "몇씩 몇 묶음")


def g21_9_3(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    return P(f"사탕을 한 줄에 {a}개씩 {b}줄로 놓았습니다. 사탕은 모두 몇 개일까요?",
             f"{a}씩 {b}줄 → {a}×{b}={a*b}", f"{a*b}개", "배열", grid_svg(b, a, r.choice([GREEN, BLUE, MAG])))


def g21_9_4(r):
    n = r.choice([12, 16, 18, 20, 24]); ds = [d for d in (2, 3, 4, 5, 6) if n % d == 0]
    d = r.choice(ds)
    return P(f"구슬 {n}개를 {d}개씩 묶어 세려고 합니다. 몇 묶음이 될까요?",
             f"{'+'.join([str(d)]*(n//d))}={n} → {n//d}묶음", f"{n//d}묶음", "묶어 세기")


def g21_9_5(r):
    a, b = r.randint(2, 6), r.randint(2, 5)
    s = r.choice([("자전거", "바퀴", 2, "대"), ("세발자전거", "바퀴", 3, "대"), ("강아지", "다리", 4, "마리"), ("문어", "다리", 8, "마리")])
    b = r.randint(2, 5)
    return P(f"{s[0]} {b}{s[3]}의 {J(s[1],'은는')} 모두 몇 개일까요?",
             f"{s[2]}씩 {b}묶음 → {s[2]}×{b}={s[2]*b}", f"{s[2]*b}개", "몇씩 몇 묶음")


def g21_9_6(r):
    a, b = r.randint(2, 9), r.randint(2, 5)
    return P(f"{a}씩 {b}묶음을 덧셈식으로 나타내면 {'+'.join([str(a)]*b)}입니다. 곱셈식으로 나타내고 값을 구하세요.",
             f"{a}×{b}={a*b}", f"{a}×{b}={a*b}", "곱셈식")


# ---------- Part 10 곱셈 (몇의 몇 배·곱셈식) ----------
def g21_10_1(r):
    a, b = nm(r, 2); (i, u) = it(r); x, k = r.randint(2, 9), r.randint(2, 5)
    return P(f"{J(a,'은는')} {i} {K(x,u,'을를')} 가지고 있습니다. {J(b,'은는')} {a}의 {k}배만큼 가지고 있습니다. {J(b,'은는')} {i} 몇 {u}{J(u,'을를')[-1]} 가지고 있을까요?",
             f"{x}×{k}={x*k}", f"{x*k}{u}", "몇 배")


def g21_10_2(r):
    x, k = r.randint(2, 9), r.randint(2, 5)
    s = r.choice([("빨간 테이프", "파란 테이프"), ("동생의 줄", "형의 줄")])
    return P(f"{J(s[0],'은는')} {x}cm입니다. {J(s[1],'은는')} {s[0]}의 {k}배입니다. {J(s[1],'은는')} 몇 cm일까요?",
             f"{x}×{k}={x*k}", f"{x*k}cm", "몇 배")


def g21_10_3(r):
    x, k = r.randint(2, 6), r.randint(2, 5)
    th = r.choice([("연결 모형", "개"), ("바둑돌", "개"), ("블록", "개")])
    return P(f"{J(th[0],'이가')} 빨간색은 {x}개, 파란색은 {x*k}개 있습니다. 파란색은 빨간색의 몇 배일까요?",
             f"{x}×□={x*k}, □={k}", f"{k}배", "몇 배인지 구하기")


def g21_10_4(r):
    a, b, c, d = r.randint(2, 6), r.randint(2, 5), r.randint(2, 6), r.randint(2, 5)
    while a * b == c * d:
        d = r.randint(2, 5)
    ns = nm(r, 2)
    w = ns[0] if a * b > c * d else ns[1]
    return P(f"{J(ns[0],'은는')} 사탕을 {a}개씩 {b}묶음, {J(ns[1],'은는')} {c}개씩 {d}묶음 가지고 있습니다. 누가 몇 개 더 많이 가지고 있을까요?",
             f"{a}×{b}={a*b}, {c}×{d}={c*d}, {max(a*b,c*d)}-{min(a*b,c*d)}={abs(a*b-c*d)}", f"{w}, {abs(a*b-c*d)}개", "곱셈 비교")


def g21_10_5(r):
    rows, cols = r.randint(2, 5), r.randint(3, 6)
    s = r.choice([("의자를", "의자는", "개", "놓았습니다"), ("화분을", "화분은", "개", "놓았습니다"), ("학생들이", "학생은", "명", "섰습니다")])
    return P(f"{s[0]} 그림처럼 한 줄에 {cols}{s[2]}씩 {rows}줄로 {s[3]}. {s[1]} 모두 몇 {s[2]}일까요?",
             f"{cols}×{rows}={cols*rows}", f"{cols*rows}{s[2]}", "배열", grid_svg(rows, cols, BLUE))


def g21_10_6(r):
    x, k = r.randint(2, 9), r.randint(2, 5); a = nm(r)
    if 18 <= x * k <= 45 and r.random() < 0.5:
        return P(f"동생은 {x}살입니다. 삼촌의 나이는 동생 나이의 {k}배입니다. 삼촌은 몇 살일까요?",
                 f"{x}×{k}={x*k}", f"{x*k}살", "몇 배")
    return P(f"{J(a,'은는')} 하루에 동화책을 {x}쪽씩 읽습니다. {k}일 동안 읽으면 모두 몇 쪽일까요?",
             f"{x}×{k}={x*k}", f"{x*k}쪽", "몇 배")


UNITS = [
    ("세 자리 수 (백·자리값)", "100이 ■개, 10이 ▲개, 1이 ●개 → ■▲●", [g21_1_1, g21_1_2, g21_1_3, g21_1_4, g21_1_5, g21_1_6]),
    ("세 자리 수 (뛰어 세기·크기 비교)", "백의 자리부터 차례로 크기를 비교해요.", [g21_2_1, g21_2_2, g21_2_3, g21_2_4, g21_2_5, g21_2_6]),
    ("여러 가지 도형", "변: 곧은 선, 꼭짓점: 두 변이 만나는 점!", [g21_3_1, g21_3_2, g21_3_3, g21_3_4, g21_3_5, g21_3_6]),
    ("덧셈 (받아올림 있음)", "일의 자리 합이 10이 넘으면 십의 자리로 1 올려요.", [g21_4_1, g21_4_2, g21_4_3, g21_4_4, g21_4_5, g21_4_6]),
    ("뺄셈 (받아내림 있음)", "일의 자리끼리 뺄 수 없으면 십의 자리에서 10을 빌려요.", [g21_5_1, g21_5_2, g21_5_3, g21_5_4, g21_5_5, g21_5_6]),
    ("세 수의 계산과 □ 구하기", "앞에서부터 차례로! □는 덧셈과 뺄셈의 관계로 구해요.", [g21_6_1, g21_6_2, g21_6_3, g21_6_4, g21_6_5, g21_6_6, g21_6_7]),
    ("길이 재기", "자의 눈금 0에 맞추고, 끝 눈금을 읽어요.", [g21_7_1, g21_7_2, g21_7_3, g21_7_4, g21_7_5, g21_7_6]),
    ("분류하기", "기준을 정하고, 빠뜨리지 않게 표시하며 세요.", [g21_8_1, g21_8_2, g21_8_3, g21_8_4, g21_8_5, g21_8_6]),
    ("곱셈 (몇씩 몇 묶음)", "같은 수를 여러 번 더하면 곱셈!", [g21_9_1, g21_9_2, g21_9_3, g21_9_4, g21_9_5, g21_9_6]),
    ("곱셈 (몇의 몇 배)", "■의 ▲배는 ■×▲", [g21_10_1, g21_10_2, g21_10_3, g21_10_4, g21_10_5, g21_10_6]),
]
