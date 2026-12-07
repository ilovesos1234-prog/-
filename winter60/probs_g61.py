# 초등 6-1 문장제 템플릿 (2022 개정)
from common import *


# ---------- 공용 도우미 ----------
def UJ(u, p):
    """단위 뒤 조사 (kg·g은 받침 있음)"""
    w = "램" if u.endswith("g") else (u if "가" <= u[-1] <= "힣" else "리")
    return u + J(w, p)[len(w):]


def FJ(fr, p):
    """분수 뒤 조사 (분자로 끝나게 읽음)"""
    fr = Fraction(fr)
    n = fr.numerator if fr.denominator == 1 else fr.numerator % fr.denominator
    return F(fr) + J(str(n), p)[len(str(n)):]


def DJ(x, p):
    """소수·수 뒤 조사"""
    return J(D(x), p)


def RO(w):
    """'으로/로' (ㄹ 받침, 숫자 0·3·6이 아닌 끝자리 뒤에는 '로')"""
    w = str(w); ch = w[-1]
    if ch.isdigit():
        return w + ("으로" if ch in "036" else "로")
    if "가" <= ch <= "힣":
        jong = (ord(ch) - 0xAC00) % 28
        return w + ("로" if jong in (0, 8) else "으로")
    return w + "로"


def lcm(a, b):
    return a * b // gcd(a, b)


def frac(r, lo=2, hi=12):
    """기약 진분수"""
    while True:
        b = r.randint(lo, hi); a = r.randint(1, b - 1)
        if gcd(a, b) == 1:
            return Fraction(a, b)


def dec(r, lo, hi, places):
    """lo~hi 사이 소수 (소수점 아래 places자리, 끝자리 0 아님)"""
    m = 10 ** places
    while True:
        v = r.randint(int(lo * m), int(hi * m))
        if v % 10 or places == 0:
            return Decimal(v) / m


def cuboid_svg(a, b, c):
    """직육면체 겨냥도: a 가로, b 세로(깊이), c 높이"""
    return (f'<svg viewBox="0 0 120 80" class="fig" style="width:32mm">'
            f'<polygon points="15,30 75,30 75,68 15,68" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<polygon points="15,30 35,14 95,14 75,30" fill="#E6EFCF" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<polygon points="75,30 95,14 95,52 75,68" fill="#DCE8BE" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<line x1="15" y1="68" x2="35" y2="52" stroke="{DEEP}" stroke-dasharray="2,2" stroke-width="0.8"/>'
            f'<line x1="35" y1="52" x2="95" y2="52" stroke="{DEEP}" stroke-dasharray="2,2" stroke-width="0.8"/>'
            f'<line x1="35" y1="52" x2="35" y2="14" stroke="{DEEP}" stroke-dasharray="2,2" stroke-width="0.8"/>'
            f'<text x="45" y="77" font-size="8" text-anchor="middle" fill="#222">{a}</text>'
            f'<text x="90" y="66" font-size="8" fill="#222">{b}</text>'
            f'<text x="97" y="36" font-size="8" fill="#222">{c}</text></svg>')


def pie_svg(parts):
    """원그래프 parts=[(이름, 퍼센트)]"""
    import math
    cols = [GREEN, BLUE, MAG, PURP, "#E39B1B"]
    s = [f'<svg viewBox="0 0 90 90" class="fig" style="width:30mm">']
    a = -math.pi / 2
    for i, (n, p) in enumerate(parts):
        b = a + 2 * math.pi * p / 100
        x0, y0, x1, y1 = 45 + 40 * math.cos(a), 45 + 40 * math.sin(a), 45 + 40 * math.cos(b), 45 + 40 * math.sin(b)
        big = 1 if p > 50 else 0
        s.append(f'<path d="M45,45 L{x0:.1f},{y0:.1f} A40,40 0 {big},1 {x1:.1f},{y1:.1f} Z" fill="{cols[i%5]}" stroke="#fff" stroke-width="1"/>')
        m = (a + b) / 2
        tx, ty = 45 + 25 * math.cos(m), 45 + 25 * math.sin(m)
        s.append(f'<text x="{tx:.1f}" y="{ty-1:.1f}" font-size="6" fill="#fff" text-anchor="middle" font-weight="700">{n}</text>')
        s.append(f'<text x="{tx:.1f}" y="{ty+6:.1f}" font-size="5.5" fill="#fff" text-anchor="middle">{p}%</text>')
        a = b
    s.append("</svg>")
    return "".join(s)


def pct_parts(r, k, n=None, step=5, lo=10, hi=45):
    """합이 100인 백분율 k개 (n명일 때 모두 자연수 명이 되도록)"""
    while True:
        p = [r.randrange(lo, hi + 1, step) for _ in range(k - 1)]
        rest = 100 - sum(p)
        if lo // 2 <= rest <= hi and (n is None or all(n * x % 100 == 0 for x in p + [rest])) and len(set(p + [rest])) == k:
            return p + [rest]


# ---------- Part 1 분수의 나눗셈 ① (자연수÷자연수) ----------
def g61_1_1(r):
    while True:
        a, b = r.randint(1, 9), r.randint(2, 9)
        if a < b and gcd(a, b) == 1:
            break
    s = r.choice([("피자", "판", "명이 똑같이 나누어 먹으면 한 명이 먹는 피자는 몇 판일까요?"),
                  ("케이크", "개", "명이 똑같이 나누어 먹으면 한 명이 먹는 케이크는 몇 개일까요?"),
                  ("주스", "L", "명이 똑같이 나누어 마시면 한 명이 마시는 주스는 몇 L일까요?")])
    return P(f"{s[0]} {a}{s[1]}를 {b}{s[2]}".replace("판를", "판을"),
             f"{a}÷{b}={a}/{b}", f"{F(Fraction(a,b))}{s[1]}", "몫을 분수로")


def g61_1_2(r):
    while True:
        a, b = r.randint(5, 20), r.randint(2, 9)
        if a > b and a % b:
            break
    v = Fraction(a, b)
    s = r.choice([("리본", "m", "도막으로 똑같이 자르면 한 도막은 몇 m일까요?"), ("쌀", "kg", "봉지에 똑같이 나누어 담으면 한 봉지는 몇 kg일까요?"),
                  ("물", "L", "병에 똑같이 나누어 담으면 한 병은 몇 L일까요?")])
    return P(f"{s[0]} {a}{UJ(s[1],'을를')} {b}{s[2]}", f"{a}÷{b}={Fp(v)}", f"{F(v)}{s[1]}", "몫을 분수로")


def g61_1_3(r):
    k = r.choice([("정삼각형", 3), ("정오각형", 5), ("정육각형", 6), ("정팔각형", 8)])
    a = r.randint(7, 40)
    while a % k[1] == 0:
        a = r.randint(7, 40)
    v = Fraction(a, k[1])
    return P(f"길이가 {a}cm인 철사를 남김없이 사용하여 {k[0]}을 1개 만들었습니다. 한 변의 길이는 몇 cm일까요?",
             f"{a}÷{k[1]}={Fp(v)}", f"{F(v)}cm", "몫을 분수로")


def g61_1_4(r):
    while True:
        a, b = r.randint(3, 20), r.randint(3, 20)
        if a != b and a % b:
            break
    n1, n2 = nm(r, 2)
    v = Fraction(a, b)
    s = r.choice([("책을", "권"), ("딱지를", "장"), ("구슬을", "개")])
    return P(f"{J(n1,'은는')} {s[0]} {a}{s[1]}, {J(n2,'은는')} {b}{s[1]} 가지고 있습니다. {n1}의 {s[0][:-1]} 수는 {n2}의 몇 배일까요?",
             f"{a}÷{b}={Fp(v)}", f"{F(v)}배", "몇 배")


def g61_1_5(r):
    cl = ["1반", "2반", "3반"]
    area = [r.randint(10, 30) for _ in range(3)]; st = []
    for a in area:
        while True:
            n = r.randint(4, 9)
            if a % n:
                st.append(n); break
    i = r.randrange(3)
    v = Fraction(area[i], st[i])
    fig = table_html(["반", "텃밭 넓이", "가꾸는 학생"], [[c, f"{a}m²", f"{n}명"] for c, a, n in zip(cl, area, st)])
    return P(f"반별 텃밭 넓이와 가꾸는 학생 수입니다. {cl[i]}에서 한 명이 똑같이 나누어 가꾸는 넓이는 몇 m²일까요?",
             f"{area[i]}÷{st[i]}={Fp(v)}", f"{F(v)}m²", "표 읽기", fig)


def g61_1_6(r):
    while True:
        a, b, k = r.randint(2, 9), r.randint(2, 9), r.randint(2, 5)
        if gcd(a * k, b) == 1 or Fraction(a * k, b).denominator > 1:
            break
    v = Fraction(a * k, b)
    return P(f"우유 {a}L를 {b}명이 똑같이 나누어 마시려고 합니다. {k}명이 마시는 우유는 모두 몇 L일까요?",
             f"{a}÷{b}×{k}={Fp(v)}", f"{F(v)}L", "나눗셈·곱셈")


# ---------- Part 2 분수의 나눗셈 ② (분수÷자연수) ----------
def g61_2_1(r):
    f = frac(r, 2, 9); k = r.randint(2, 6)
    v = f / k
    s = r.choice([("주스", "L", "명이 똑같이 나누어 마시면 한 명이 마시는 주스는 몇 L일까요?"),
                  ("페인트", "L", "칸에 똑같이 나누어 칠하면 한 칸에 칠하는 페인트는 몇 L일까요?"),
                  ("설탕", "kg", "봉지에 똑같이 나누어 담으면 한 봉지는 몇 kg일까요?")])
    return P(f"{s[0]} {F(f)}{UJ(s[1],'을를')} {k}{s[2]}", f"{Fp(f)}÷{k}={Fp(v)}", f"{F(v)}{s[1]}", "진분수÷자연수")


def g61_2_2(r):
    f = r.randint(1, 5) + frac(r, 2, 6); k = r.randint(2, 7)
    v = f / k
    s = r.choice([("끈", "m", "도막으로 똑같이 자르면 한 도막은 몇 m일까요?"), ("고기", "kg", "명이 똑같이 나누면 한 명이 몇 kg씩 가질까요?"),
                  ("물", "L", "개의 병에 똑같이 나누어 담으면 한 병에 몇 L씩 담을까요?")])
    return P(f"{s[0]} {F(f)}{UJ(s[1],'을를')} {k}{s[2]}", f"{Fp(f)}÷{k}={Fp(v)}", f"{F(v)}{s[1]}", "대분수÷자연수")


def g61_2_3(r):
    f = r.randint(2, 9) + frac(r, 2, 5); k = r.randint(2, 6)
    v = f / k
    return P(f"넓이가 {F(f)}m²인 직사각형 모양 꽃밭의 가로가 {k}m입니다. 세로는 몇 m일까요?",
             f"{Fp(f)}÷{k}={Fp(v)}", f"{F(v)}m", "넓이→변", rect_svg(f"{k}m", "?"))


def g61_2_4(r):
    k = r.choice([("정삼각형", 3), ("정사각형", 4), ("정오각형", 5), ("정육각형", 6)])
    f = r.randint(1, 6) + frac(r, 2, 7)
    v = f / k[1]
    return P(f"둘레가 {F(f)}m인 {k[0]} 모양 화단이 있습니다. 이 화단의 한 변은 몇 m일까요?",
             f"{Fp(f)}÷{k[1]}={Fp(v)}", f"{F(v)}m", "분수÷자연수")


def g61_2_5(r):
    d = r.choice([3, 4, 5, 6, 7]); f = r.randint(2, 8) + frac(r, 2, 5)
    v = f / d
    s = r.choice([("강아지가", "kg의 사료를 먹었습니다. 하루에 먹은 사료는 몇 kg일까요?", "kg"),
                  ("우리 가족이", "kg의 쌀을 먹었습니다. 하루에 먹은 쌀은 몇 kg일까요?", "kg"),
                  ("화분에", "L의 물을 주었습니다. 하루에 준 물은 몇 L일까요?", "L")])
    return P(f"{s[0]} {d}일 동안 똑같이 {F(f)}{s[1]}", f"{Fp(f)}÷{d}={Fp(v)}", f"{F(v)}{s[2]}", "대분수÷자연수")


def g61_2_6(r):
    k = r.randint(3, 6); m = r.randint(2, k - 1); f = r.randint(2, 6) + frac(r, 2, 5)
    v = f / k * m
    return P(f"밀가루 {F(f)}kg을 {k}봉지에 똑같이 나누어 담았습니다. 그중에서 {m}봉지를 빵 만드는 데 썼다면 쓴 밀가루는 몇 kg일까요?",
             f"{Fp(f)}÷{k}×{m}={Fp(v)}", f"{F(v)}kg", "나눗셈·곱셈")


def g61_2_7(r):
    ns = ["가", "나", "다"]
    fs = [r.randint(1, 4) + frac(r, 2, 5) for _ in range(3)]
    ks = [r.randint(2, 5) for _ in range(3)]
    i = r.randrange(3)
    v = fs[i] / ks[i]
    fig = table_html(["상자", "무게(kg)", "든 과일 수(개)"], [[n, F(f), k] for n, f, k in zip(ns, fs, ks)])
    return P(f"상자마다 같은 무게의 과일이 들어 있습니다. 상자의 무게는 생각하지 않을 때, {ns[i]} 상자에 든 과일 한 개의 무게는 몇 kg일까요?",
             f"{Fp(fs[i])}÷{ks[i]}={Fp(v)}", f"{F(v)}kg", "표 읽기", fig)


# ---------- Part 3 각기둥과 각뿔 ----------
PN = {3: "삼", 4: "사", 5: "오", 6: "육", 7: "칠", 8: "팔", 9: "구", 10: "십"}


def g61_3_1(r):
    n = r.randint(3, 10); w = r.choice([("꼭짓점", 2 * n, f"{n}×2"), ("면", n + 2, f"{n}+2"), ("모서리", 3 * n, f"{n}×3")])
    return P(f"{PN[n]}각기둥의 {w[0]}은 몇 개일까요?".replace("면은", "면은"),
             f"{w[2]}={w[1]}", f"{w[1]}개", "각기둥 구성")


def g61_3_2(r):
    n = r.randint(3, 10); w = r.choice([("꼭짓점", n + 1, f"{n}+1"), ("면", n + 1, f"{n}+1"), ("모서리", 2 * n, f"{n}×2")])
    return P(f"{PN[n]}각뿔의 {w[0]}은 몇 개일까요?", f"{w[2]}={w[1]}", f"{w[1]}개", "각뿔 구성")


def g61_3_3(r):
    n = r.randint(3, 10)
    if r.random() < 0.5:
        return P(f"모서리가 {3*n}개인 각기둥이 있습니다. 이 각기둥의 꼭짓점은 몇 개일까요?",
                 f"{3*n}÷3={n}({PN[n]}각기둥), {n}×2={2*n}", f"{2*n}개", "각기둥 구성")
    return P(f"모서리가 {2*n}개인 각뿔이 있습니다. 이 각뿔의 면은 몇 개일까요?",
             f"{2*n}÷2={n}({PN[n]}각뿔), {n}+1={n+1}", f"{n+1}개", "각뿔 구성")


def g61_3_4(r):
    n = r.randint(3, 8); a, h = r.randint(3, 12), r.randint(5, 20)
    return P(f"밑면이 한 변 {a}cm인 정{PN[n]}각형이고, 높이가 {h}cm인 각기둥이 있습니다. 이 각기둥의 모든 모서리 길이의 합은 몇 cm일까요?",
             f"{a}×{n}×2+{h}×{n}={2*a*n+h*n}", f"{2*a*n+h*n}cm", "모서리 길이 합")


def g61_3_5(r):
    n = r.randint(3, 8); a, b = r.randint(3, 12), r.randint(5, 18)
    return P(f"밑면이 한 변 {a}cm인 정{PN[n]}각형이고, 옆면의 모서리가 모두 {b}cm인 각뿔이 있습니다. 이 각뿔의 모든 모서리 길이의 합은 몇 cm일까요?",
             f"{a}×{n}+{b}×{n}={a*n+b*n}", f"{a*n+b*n}cm", "모서리 길이 합")


def g61_3_6(r):
    n = r.randint(7, 12)
    names = {7: "칠", 8: "팔", 9: "구", 10: "십", 11: "십일", 12: "십이"}
    w = r.choice([("꼭짓점의 수", lambda k: 2 * k, "×2"), ("면의 수", lambda k: k + 2, "+2"), ("모서리의 수", lambda k: 3 * k, "×3")])
    fig = table_rows_html([["입체도형", "삼각기둥", "사각기둥", "오각기둥"], ["한 밑면의 변의 수", 3, 4, 5],
                           [w[0]] + [w[1](k) for k in (3, 4, 5)]])
    return P(f"표를 보고 규칙을 찾아 {names[n]}각기둥의 {J(w[0],'은는')} 몇 개인지 구하세요.",
             f"{n}{w[2]}={w[1](n)}", f"{w[1](n)}개", "규칙 찾기(표)", fig)


def g61_3_7(r):
    n = r.randint(3, 8); a, h = r.randint(3, 10), r.randint(4, 15)
    return P(f"밑면이 한 변 {a}cm인 정{PN[n]}각형이고, 높이가 {h}cm인 각기둥의 전개도를 그렸습니다. 전개도에서 옆면 전체의 넓이는 몇 cm²일까요?",
             f"{a}×{n}×{h}={a*n*h}", f"{a*n*h}cm²", "전개도")


# ---------- Part 4 소수의 나눗셈 ① (소수÷자연수) ----------
def g61_4_1(r):
    k = r.randint(2, 9); q = dec(r, 1.1, 4.9, 1); a = q * k
    s = r.choice([("리본", "m", "명에게 똑같이 나누어 주면 한 명에게 몇 m씩 줄 수 있을까요?"),
                  ("밀가루", "kg", "봉지에 똑같이 나누어 담으면 한 봉지에 몇 kg씩 담을 수 있을까요?"),
                  ("물", "L", "개의 병에 똑같이 나누어 담으면 한 병에 몇 L씩 담을 수 있을까요?")])
    return P(f"{s[0]} {D(a)}{UJ(s[1],'을를')} {k}{s[2]}", f"{D(a)}÷{k}={D(q)}", f"{D(q)}{s[1]}", "소수÷자연수")


def g61_4_2(r):
    k = r.randint(3, 9); q = dec(r, 1.01, 3.99, 2); a = q * k
    return P(f"똑같은 책 {k}권의 무게가 {D(a)}kg입니다. 책 한 권의 무게는 몇 kg일까요?",
             f"{D(a)}÷{k}={D(q)}", f"{D(q)}kg", "소수÷자연수")


def g61_4_3(r):
    k = r.choice([("정삼각형", 3), ("정사각형", 4), ("정오각형", 5), ("정육각형", 6)])
    q = dec(r, 1.2, 9.8, 1); a = q * k[1]
    return P(f"둘레가 {D(a)}cm인 {k[0]}의 한 변은 몇 cm일까요?", f"{D(a)}÷{k[1]}={D(q)}", f"{D(q)}cm", "소수÷자연수")


def g61_4_4(r):
    k = r.randint(2, 8); q = dec(r, 1.2, 9.8, 1); a = q * k
    s = r.choice(["직사각형", "직사각형 모양 텃밭", "직사각형 모양 거실"])
    return P(f"넓이가 {D(a)}m²인 {s}의 가로가 {k}m입니다. 세로는 몇 m일까요?",
             f"{D(a)}÷{k}={D(q)}", f"{D(q)}m", "넓이→변", rect_svg(f"{k}m", "?"))


def g61_4_5(r):
    k = r.choice([4, 5])
    while True:
        v = [dec(r, 2.0, 3.9, 1) for _ in range(k)]
        avg = sum(v) / k
        if avg == avg.quantize(Decimal("0.01")) and len(set(v)) == k:
            break
    days = ["1회", "2회", "3회", "4회", "5회"][:k]
    fig = table_rows_html([["회"] + days, ["기록(m)"] + [D(x) for x in v]])
    return P(f"{J(nm(r),'이가')} 멀리뛰기를 {k}번 한 기록입니다. 기록의 평균은 몇 m일까요?",
             f"({'+'.join(D(x) for x in v)})÷{k}={D(avg)}", f"{D(avg)}m", "평균(표)", fig)


def g61_4_6(r):
    d = r.choice([3, 4, 5, 6, 7]); q = dec(r, 0.2, 1.8, 1); a = q * d
    s = r.choice([("우유를", "L", "마셨습니다", "마신 우유는"), ("고양이에게 사료를", "kg", "주었습니다", "준 사료는"), ("화분에 물을", "L", "주었습니다", "준 물은")])
    return P(f"{d}일 동안 매일 같은 양씩 {s[0]} 모두 {D(a)}{s[1]} {s[2]}. 하루에 {s[3]} 몇 {s[1]}일까요?",
             f"{D(a)}÷{d}={D(q)}", f"{D(q)}{s[1]}", "소수÷자연수")


# ---------- Part 5 소수의 나눗셈 ② ----------
def g61_5_1(r):
    k = r.randint(2, 9); q = Decimal(r.randint(11, 99)) / 100
    while q % Decimal("0.1") == 0:
        q = Decimal(r.randint(11, 99)) / 100
    a = q * k
    s = r.choice([("주스", "L", "컵에 똑같이 나누어 담으면 한 컵에 몇 L씩 담을까요?"), ("철사", "m", "도막으로 똑같이 자르면 한 도막은 몇 m일까요?")])
    return P(f"{s[0]} {D(a)}{UJ(s[1],'을를')} {k}{s[2]}", f"{D(a)}÷{k}={D(q)}", f"{D(q)}{s[1]}", "몫이 1보다 작은")


def g61_5_2(r):
    k = r.randint(2, 9); q = Decimal(r.randint(1, 9)) + Decimal(r.randint(1, 9)) / 100; a = q * k
    s = r.choice([("고구마", "kg", "상자에 똑같이 나누어 담으면 한 상자에 몇 kg씩 담을까요?"), ("물", "L", "통에 똑같이 나누어 담으면 한 통에 몇 L씩 담을까요?")])
    return P(f"{s[0]} {D(a)}{UJ(s[1],'을를')} {k}{s[2]}", f"{D(a)}÷{k}={D(q)}", f"{D(q)}{s[1]}", "몫에 0이 있는")


def g61_5_3(r):
    while True:
        k = r.choice([2, 4, 5, 8]); a = r.randint(3, 30)
        if a % k:
            break
    q = Decimal(a) / Decimal(k)
    s = r.choice([("물", "L", "병에 똑같이 나누어 담으면 한 병에 몇 L씩 담을까요?"), ("통나무", "m", "도막으로 똑같이 자르면 한 도막은 몇 m일까요?"),
                  ("찰흙", "kg", "모둠에 똑같이 나누어 주면 한 모둠에 몇 kg씩 줄까요?")])
    return P(f"{s[0]} {a}{UJ(s[1],'을를')} {k}{s[2]}", f"{a}÷{k}={D(q)}", f"{D(q)}{s[1]}", "자연수÷자연수")


def g61_5_4(r):
    k = r.choice([2, 4, 5, 6, 8]); 
    while True:
        q = Decimal(r.randint(105, 995)) / 100
        a = q * k
        if a != a.quantize(Decimal("0.1")) or k in (2,):
            pass
        if a == a.quantize(Decimal("0.1")) and q != q.quantize(Decimal("0.1")):
            break
    return P(f"길이가 {D(a)}m인 색 테이프를 {k}도막으로 똑같이 자르려고 합니다. 한 도막은 몇 m일까요?",
             f"{D(a)}÷{k}={D(q)}", f"{D(q)}m", "0을 내려 계산")


def g61_5_5(r):
    k = r.randint(4, 9); b = dec(r, 0.2, 0.6, 1); q = dec(r, 0.15, 0.95, 2)
    W = q * k + b
    s = r.choice([("사과", "개"), ("배", "개"), ("멜론", "통")])
    return P(f"무게가 같은 {s[0]} {k}{s[1]}를 상자에 담아 무게를 재었더니 {D(W)}kg이었습니다. 빈 상자의 무게가 {D(b)}kg이라면 {s[0]} 한 {s[1]}의 무게는 몇 kg일까요?".replace("통를", "통을"),
             f"({D(W)}-{D(b)})÷{k}={D(q)}", f"{D(q)}kg", "두 단계")


def g61_5_6(r):
    ns = ["가", "나", "다"]
    ks = [r.randint(2, 8) for _ in range(3)]
    qs = [Decimal(r.randint(11, 99)) / 100 + r.randint(0, 2) for _ in range(3)]
    ls = [q * k for q, k in zip(qs, ks)]
    i = r.randrange(3)
    fig = table_html(["끈", "길이(m)", "자른 도막 수"], [[n, D(l), k] for n, l, k in zip(ns, ls, ks)])
    return P(f"끈의 길이와 똑같이 자른 도막 수입니다. {ns[i]} 끈의 한 도막은 몇 m일까요?",
             f"{D(ls[i])}÷{ks[i]}={D(qs[i])}", f"{D(qs[i])}m", "표 읽기", fig)


# ---------- Part 6 비와 비율 ----------
def g61_6_1(r):
    a, b = r.randint(8, 20), r.randint(8, 20)
    while a == b:
        b = r.randint(8, 20)
    s = r.choice([("남학생", "여학생", "명"), ("사과", "배", "개"), ("빨간 색종이", "파란 색종이", "장")])
    if r.random() < 0.5:
        return P(f"{s[0]} {a}{s[2]}, {s[1]} {b}{s[2]}이 있습니다. {s[1]} 수에 대한 {s[0]} 수의 비를 쓰세요.".replace("개이", "개가").replace("장이", "장이"),
                 f"(비교하는 양) : (기준량) = {a} : {b}", f"{a} : {b}", "비로 나타내기")
    return P(f"{s[0]} {a}{s[2]}, {s[1]} {b}{s[2]}이 있습니다. {s[0]} 수와 {s[1]} 수의 비를 쓰세요.".replace("개이", "개가"),
             f"{a} : {b}", f"{a} : {b}", "비로 나타내기")


def g61_6_2(r):
    n = r.choice([10, 12, 15, 16, 18, 20, 24, 25, 30]); k = r.randint(2, n - 2)
    v = Fraction(k, n)
    s = r.choice([(f"우리 반 학생 {n}명 중에서 {k}명이 강아지를 키웁니다.", "반 학생 수에 대한 강아지를 키우는 학생 수의 비율"),
                  (f"화살을 {n}번 쏘아서 {k}번 맞혔습니다.", "쏜 횟수에 대한 맞힌 횟수의 비율")])
    return P(f"{s[0]} {s[1]}을 기약분수로 나타내세요.", f"{k}/{n}={Fp(v)}", F(v), "비율(분수)")


def g61_6_3(r):
    n = r.choice([10, 20, 25, 50]); k = r.randint(2, n - 2)
    v = Decimal(k) / Decimal(n)
    s = r.choice([(f"{J(nm(r),'은는')} 자유투를 {n}번 던져서 {k}번 넣었습니다.", "던진 횟수에 대한 넣은 횟수의 비율"),
                  (f"씨앗 {n}개를 심었더니 {k}개가 싹을 틔웠습니다.", "심은 씨앗 수에 대한 싹이 튼 씨앗 수의 비율")])
    return P(f"{s[0]} {s[1]}을 소수로 나타내세요.", f"{k}÷{n}={D(v)}", D(v), "비율(소수)")


def g61_6_4(r):
    while True:
        n1, n2 = r.choice([10, 20, 25]), r.choice([10, 20, 25, 50])
        k1, k2 = r.randint(3, n1 - 1), r.randint(3, n2 - 1)
        if Fraction(k1, n1) != Fraction(k2, n2):
            break
    a, b = r.sample(NAMES, 2)
    win = a if Fraction(k1, n1) > Fraction(k2, n2) else b
    fig = table_html(["이름", "던진 횟수", "넣은 횟수"], [[a, n1, k1], [b, n2, k2]])
    return P("두 사람의 농구 슛 기록입니다. 던진 횟수에 대한 넣은 횟수의 비율이 더 높은 사람은 누구일까요?",
             f"{k1}÷{n1}={D(Decimal(k1)/n1)}, {k2}÷{n2}={D(Decimal(k2)/n2)}", win, "비율 비교(표)", fig)


def g61_6_5(r):
    n = r.choice([20, 40, 50, 60, 80, 100, 200]); rt = r.choice([Decimal("0.2"), Decimal("0.25"), Decimal("0.3"), Decimal("0.4"), Decimal("0.35"), Decimal("0.6"), Decimal("0.75")])
    while (n * rt) != int(n * rt):
        n = r.choice([20, 40, 60, 80, 100, 200])
    v = int(n * rt)
    s = r.choice([(f"전교생 {n}명", "안경을 쓴 학생", "명"), (f"사탕 {n}개", "딸기 맛 사탕", "개")])
    return P(f"{s[0]} 중에서 {s[1]}의 비율이 {D(rt)}입니다. {J(s[1],'은는')} 몇 {s[2]}일까요?",
             f"{n}×{D(rt)}={v}", f"{v}{s[2]}", "비교하는 양")


def g61_6_6(r):
    while True:
        w, h = r.randint(4, 30), r.randint(4, 30)
        if w != h and gcd(w, h) > 1:
            break
    v = Fraction(w, h)
    s = r.choice(["액자가", "사진이", "공책이"])
    return P(f"가로 {w}cm, 세로 {h}cm인 직사각형 모양 {s} 있습니다. 세로에 대한 가로의 비율을 기약분수로 나타내세요.",
             f"{w}/{h}={Fp(v)}", F(v, mixed=False), "비율(분수)")


def g61_6_7(r):
    while True:
        a1, t1 = r.randrange(20, 101, 10), r.randrange(200, 501, 50)
        a2, t2 = r.randrange(20, 101, 10), r.randrange(200, 501, 50)
        if Fraction(a1, t1) != Fraction(a2, t2):
            break
    win = "가" if Fraction(a1, t1) > Fraction(a2, t2) else "나"
    return P(f"가 컵은 매실 원액 {a1}mL를 넣어 매실 주스 {t1}mL를, 나 컵은 원액 {a2}mL를 넣어 {t2}mL를 만들었습니다. 주스 양에 대한 원액 양의 비율이 더 높은 컵은 어느 것일까요?",
             f"가: {a1}/{t1}={Fp(Fraction(a1,t1))}, 나: {a2}/{t2}={Fp(Fraction(a2,t2))}", f"{win} 컵", "비율 비교")


# ---------- Part 7 비율이 사용되는 경우 (백분율) ----------
def g61_7_1(r):
    rt = r.choice([10, 15, 20, 25, 30, 40, 50]); p = r.randrange(8000, 60001, 2000)
    d = p * rt // 100
    i = r.choice(["가방", "운동화", "장난감", "겨울 외투"])
    return P(f"{N(p)}원짜리 {J(i,'을를')} {rt}% 할인해서 샀습니다. 얼마를 냈을까요?",
             f"{p}×{rt}/100={d}, {p}-{d}={p-d}", f"{N(p-d)}원", "할인")


def g61_7_2(r):
    n = r.choice([20, 25, 40, 50, 200]); k = r.randint(3, n - 3)
    while k * 100 % n:
        k = r.randint(3, n - 3)
    s = r.choice([(f"우리 학년 학생 {n}명 중에서 {k}명이 수학을 좋아합니다.", "수학을 좋아하는 학생은 전체의 몇 %"),
                  (f"씨앗 {n}개를 심었더니 {k}개가 싹이 났습니다.", "싹이 난 씨앗은 심은 씨앗의 몇 %")])
    return P(f"{s[0]} {s[1]}일까요?", f"{k}/{n}×100={k*100//n}", f"{k*100//n}%", "백분율")


def g61_7_3(r):
    while True:
        v = [r.randint(20, 150) for _ in range(3)]
        T = sum(v)
        if T in (200, 250, 300, 400, 500) or (T * 0 == 0 and all(x * 100 % T == 0 for x in v)):
            if all(x * 100 % T == 0 for x in v):
                break
    i = r.randrange(3); cs = ["가", "나", "다"]
    fig = table_rows_html([["후보"] + cs, ["득표수(표)"] + v])
    return P(f"회장 선거의 후보별 득표수입니다. 무효표는 없습니다. {cs[i]} 후보의 득표율은 몇 %일까요?",
             f"{v[i]}/{T}×100={v[i]*100//T}", f"{v[i]*100//T}%", "득표율(표)", fig)


def g61_7_4(r):
    t = r.randint(2, 5); sp = r.randint(4, 90)
    s = r.choice([("자동차", 60, 90), ("자전거", 10, 20), ("걸어서", 3, 6)])
    sp = r.randint(s[1], s[2])
    who = "자동차로" if s[0] == "자동차" else "자전거로" if s[0] == "자전거" else "걸어서"
    return P(f"{who} {sp*t}km를 가는 데 {t}시간이 걸렸습니다. 걸린 시간에 대한 간 거리의 비율(속력)은 얼마일까요?",
             f"{sp*t}÷{t}={sp}", f"{sp} (1시간에 {sp}km)", "속력")


def g61_7_5(r):
    while True:
        a = r.randint(2, 30); d = r.randrange(50, 1001, 10)
        if True:
            break
    s = r.choice(["가 마을", "나 마을", "다 도시"])
    return P(f"넓이가 {a}km²인 {s}에 {N(a*d)}명이 삽니다. 넓이에 대한 인구의 비율(인구 밀도)은 얼마일까요?",
             f"{a*d}÷{a}={d}", f"{d} (1km²에 {d}명)", "인구 밀도")


def g61_7_6(r):
    p = r.randrange(10000, 200001, 10000); rt = r.choice([2, 3, 4, 5])
    i = p * rt // 100
    return P(f"은행에 {N(p)}원을 예금했더니 1년 뒤 이자가 {N(i)}원 생겼습니다. 예금한 돈에 대한 이자의 비율(이자율)은 몇 %일까요?",
             f"{i}/{p}×100={rt}", f"{rt}%", "이자율")


def g61_7_7(r):
    rt = r.choice([10, 20, 25, 30, 40]); p = r.randrange(10000, 50001, 2000)
    s = p - p * rt // 100
    i = r.choice(["모자", "필통", "축구공", "책가방"])
    return P(f"정가가 {N(p)}원인 {J(i,'을를')} {N(s)}원에 팔고 있습니다. 정가의 몇 %를 할인한 것일까요?",
             f"({p}-{s})/{p}×100={rt}", f"{rt}%", "할인율")


# ---------- Part 8 그림그래프와 띠그래프 ----------
def g61_8_1(r):
    big, small = r.choice([(100, 10), (1000, 100), (10, 1)])
    towns = r.sample(["가 마을", "나 마을", "다 마을", "라 마을"], 3)
    vs = [(r.randint(1, 4), r.randint(0, 5)) for _ in range(3)]
    unit, what = r.choice([("상자", "사과 생산량"), ("kg", "쌀 생산량"), ("마리", "기르는 닭의 수")])
    rows = [[t, "●" * b + "○" * s_] for t, (b, s_) in zip(towns, vs)]
    fig = table_html(["마을", f"{what}"], rows) + f'<div style="font-size:8pt">●{N(big)}{unit} ○{N(small)}{unit}</div>'
    tot = sum(b * big + s_ * small for b, s_ in vs)
    if r.random() < 0.5:
        return P(f"마을별 {J(what,'을를')} 그림그래프로 나타냈습니다. 세 마을의 {J(what,'은는')} 모두 몇 {unit}일까요?",
                 "+".join(str(b * big + s_ * small) for b, s_ in vs) + f"={tot}", f"{N(tot)}{unit}", "그림그래프", fig)
    i = r.randrange(3)
    v = vs[i][0] * big + vs[i][1] * small
    return P(f"마을별 {J(what,'을를')} 그림그래프로 나타냈습니다. {towns[i]}의 {J(what,'은는')} 몇 {unit}일까요?",
             f"{big}×{vs[i][0]}+{small}×{vs[i][1]}={v}", f"{N(v)}{unit}", "그림그래프", fig)


def g61_8_2(r):
    n = r.choice([40, 60, 80, 100, 120, 200, 300])
    items, topic = r.choice([(["사과", "포도", "딸기", "기타"], "좋아하는 과일"), (["축구", "야구", "농구", "기타"], "좋아하는 운동"),
                             (["버스", "도보", "자전거", "기타"], "등교 방법")])
    p = pct_parts(r, 4, n)
    parts = list(zip(items, p)); i = r.randrange(3)
    return P(f"학생 {n}명의 {J(topic,'을를')} 조사하여 띠그래프로 나타냈습니다. {items[i]}에 해당하는 학생은 몇 명일까요?",
             f"{n}×{p[i]}/100={n*p[i]//100}", f"{n*p[i]//100}명", "띠그래프", strip_svg(parts))


def g61_8_3(r):
    while True:
        p = pct_parts(r, 4)
        i, j = r.sample(range(4), 2)
        if p[i] % p[j] == 0 and p[i] > p[j]:
            break
    items, topic = r.choice([(["독서", "운동", "게임", "기타"], "취미"), (["한식", "중식", "양식", "기타"], "좋아하는 음식")])
    return P(f"학생들의 {J(topic,'을를')} 띠그래프로 나타냈습니다. {J(items[i],'은는')} {items[j]}의 몇 배일까요?",
             f"{p[i]}÷{p[j]}={p[i]//p[j]}", f"{p[i]//p[j]}배", "띠그래프", strip_svg(list(zip(items, p))))


def g61_8_4(r):
    while True:
        v = [r.randint(5, 40) for _ in range(4)]
        T = sum(v)
        if T in (50, 80, 100, 40, 60) or all(x * 100 % T == 0 for x in v):
            if all(x * 100 % T == 0 for x in v):
                break
    items = r.choice([["봄", "여름", "가을", "겨울"], ["빨강", "파랑", "노랑", "초록"]])
    i = r.randrange(4)
    fig = table_rows_html([["항목"] + items + ["합계"], ["학생 수(명)"] + v + [T]])
    return P(f"좋아하는 것을 조사한 표입니다. 띠그래프로 나타낼 때 {J(items[i],'은는')} 전체의 몇 %일까요?",
             f"{v[i]}/{T}×100={v[i]*100//T}", f"{v[i]*100//T}%", "백분율(표)", fig)


def g61_8_5(r):
    n = r.choice([40, 60, 80, 100, 200])
    p = pct_parts(r, 4, n)
    items = ["동물원", "박물관", "놀이공원", "과학관"]
    parts = [(items[k], p[k]) for k in range(3)] + [("?", p[3])]
    return P(f"학생 {n}명이 가고 싶은 체험 학습 장소를 띠그래프로 나타냈습니다. ?에 들어갈 {items[3]}에 가고 싶은 학생은 몇 명일까요?",
             f"100-{p[0]}-{p[1]}-{p[2]}={p[3]}, {n}×{p[3]}/100={n*p[3]//100}", f"{n*p[3]//100}명", "띠그래프", strip_svg(parts))


def g61_8_6(r):
    big, small = 100, 10
    towns = r.sample(["가 마을", "나 마을", "다 마을", "라 마을"], 3)
    while True:
        vs = [(r.randint(1, 4), r.randint(0, 5)) for _ in range(3)]
        vals = [b * big + s_ * small for b, s_ in vs]
        if len(set(vals)) == 3:
            break
    rows = [[t, "●" * b + "○" * s_] for t, (b, s_) in zip(towns, vs)]
    fig = table_html(["마을", "감자 생산량"], rows) + '<div style="font-size:8pt">●100상자 ○10상자</div>'
    hi, lo = max(vals), min(vals)
    return P("마을별 감자 생산량을 그림그래프로 나타냈습니다. 생산량이 가장 많은 마을은 가장 적은 마을보다 몇 상자 더 많을까요?",
             f"{hi}-{lo}={hi-lo}", f"{hi-lo}상자", "그림그래프", fig)


# ---------- Part 9 원그래프 ----------
def g61_9_1(r):
    n = r.choice([40, 60, 80, 100, 200, 400])
    items, topic = r.choice([(["강아지", "고양이", "햄스터", "기타"], "기르고 싶은 동물"), (["피아노", "태권도", "수영", "기타"], "배우고 싶은 것"),
                             (["봄", "여름", "가을", "겨울"], "좋아하는 계절")])
    p = pct_parts(r, 4, n); i = r.randrange(4)
    return P(f"학생 {n}명의 {J(topic,'을를')} 원그래프로 나타냈습니다. {J(items[i],'을를')} 고른 학생은 몇 명일까요?",
             f"{n}×{p[i]}/100={n*p[i]//100}", f"{n*p[i]//100}명", "원그래프", pie_svg(list(zip(items, p))))


def g61_9_2(r):
    n = r.choice([40, 60, 80, 100, 200, 500])
    items = ["한식", "양식", "중식", "기타"]
    p = pct_parts(r, 4, n)
    i, j = sorted(r.sample(range(4), 2), key=lambda k: -p[k])
    d = n * (p[i] - p[j]) // 100
    return P(f"학생 {n}명이 좋아하는 음식을 원그래프로 나타냈습니다. {J(items[i],'을를')} 좋아하는 학생은 {J(items[j],'을를')} 좋아하는 학생보다 몇 명 더 많을까요?",
             f"{n}×({p[i]}-{p[j]})/100={d}", f"{d}명", "원그래프", pie_svg(list(zip(items, p))))


def g61_9_3(r):
    n = r.choice([40, 60, 80, 100, 200])
    items = ["책", "옷", "간식", "저금"]
    p = pct_parts(r, 4, n)
    parts = [(items[k], p[k]) for k in range(3)] + [("저금", "?")]
    fig = pie_svg([(items[k], p[k]) for k in range(4)]).replace(f">{p[3]}%<", ">?%<")
    m = n * 100
    return P(f"{J(nm(r),'이가')} 한 달 용돈 {N(m)}원을 쓴 곳을 원그래프로 나타냈습니다. 저금한 돈은 얼마일까요?",
             f"100-{p[0]}-{p[1]}-{p[2]}={p[3]}, {m}×{p[3]}/100={m*p[3]//100}", f"{N(m*p[3]//100)}원", "원그래프", fig)


def g61_9_4(r):
    n = r.choice([40, 60, 80, 100, 200])
    items = ["버스", "도보", "자전거", "기타"]
    p = pct_parts(r, 4, n)
    i, j = r.sample(range(3), 2)
    v = n * (p[i] + p[j]) // 100
    return P(f"학생 {n}명의 등교 방법을 원그래프로 나타냈습니다. {J(items[i],'과와')} {items[j]}로 등교하는 학생은 모두 몇 명일까요?".replace("도보로", "걸어서"),
             f"{n}×({p[i]}+{p[j]})/100={v}", f"{v}명", "원그래프", pie_svg(list(zip(items, p))))


def g61_9_5(r):
    while True:
        p = pct_parts(r, 4)
        i, j = r.sample(range(4), 2)
        if p[i] > p[j] and p[i] % p[j] == 0:
            break
    items = ["논", "밭", "과수원", "기타"]
    return P(f"어느 마을의 땅 이용을 원그래프로 나타냈습니다. {items[i]}의 넓이는 {items[j]}의 넓이의 몇 배일까요?",
             f"{p[i]}÷{p[j]}={p[i]//p[j]}", f"{p[i]//p[j]}배", "원그래프", pie_svg(list(zip(items, p))))


def g61_9_6(r):
    n = r.choice([200, 300, 400, 500])
    p = pct_parts(r, 3, n, lo=15, hi=60)
    items = ["찬성", "반대", "모름"]
    hi = items[p.index(max(p))]
    return P(f"학생 {n}명에게 급식 메뉴 바꾸기에 대해 물어본 결과를 원그래프로 나타냈습니다. 가장 많은 의견은 무엇이고, 몇 명일까요?",
             f"{n}×{max(p)}/100={n*max(p)//100}", f"{hi}, {n*max(p)//100}명", "원그래프", pie_svg(list(zip(items, p))))


# ---------- Part 10 직육면체의 부피와 겉넓이 ----------
def g61_10_1(r):
    a, b, c = r.randint(3, 15), r.randint(3, 12), r.randint(2, 12)
    s = r.choice(["직육면체", "직육면체 모양 선물 상자", "직육면체 모양 필통"])
    return P(f"가로 {a}cm, 세로 {b}cm, 높이 {c}cm인 {s}의 부피는 몇 cm³일까요?",
             f"{a}×{b}×{c}={a*b*c}", f"{N(a*b*c)}cm³", "직육면체 부피", cuboid_svg(f"{a}cm", f"{b}cm", f"{c}cm"))


def g61_10_2(r):
    a = r.randint(2, 15)
    s = r.choice(["정육면체", "정육면체 모양 주사위", "정육면체 모양 상자"])
    if r.random() < 0.5:
        return P(f"한 모서리의 길이가 {a}cm인 {s}의 겉넓이는 몇 cm²일까요?",
                 f"{a}×{a}×6={a*a*6}", f"{N(a*a*6)}cm²", "정육면체 겉넓이", cuboid_svg(f"{a}cm", f"{a}cm", f"{a}cm"))
    return P(f"한 모서리의 길이가 {a}cm인 {s}의 부피는 몇 cm³일까요?",
             f"{a}×{a}×{a}={a**3}", f"{N(a**3)}cm³", "정육면체 부피", cuboid_svg(f"{a}cm", f"{a}cm", f"{a}cm"))


def g61_10_3(r):
    a, b, c = r.randint(3, 15), r.randint(3, 12), r.randint(2, 12)
    v = (a * b + b * c + a * c) * 2
    s = r.choice(["직육면체", "직육면체 모양 상자", "직육면체 모양 지우개"])
    return P(f"가로 {a}cm, 세로 {b}cm, 높이 {c}cm인 {s}의 겉넓이는 몇 cm²일까요?",
             f"({a}×{b}+{b}×{c}+{a}×{c})×2={v}", f"{N(v)}cm²", "직육면체 겉넓이", cuboid_svg(f"{a}cm", f"{b}cm", f"{c}cm"))


def g61_10_4(r):
    a, b, c = r.randint(3, 15), r.randint(3, 12), r.randint(2, 12)
    return P(f"부피가 {N(a*b*c)}cm³인 직육면체의 가로가 {a}cm, 세로가 {b}cm입니다. 높이는 몇 cm일까요?",
             f"{a*b*c}÷({a}×{b})={c}", f"{c}cm", "부피→높이", cuboid_svg(f"{a}cm", f"{b}cm", "?"))


def g61_10_5(r):
    a, b = r.choice([100, 200, 300, 400]), r.choice([100, 200, 300])
    c = r.choice([100, 200, 50, 150, 250])
    A, B, C = Decimal(a) / 100, Decimal(b) / 100, Decimal(c) / 100
    v = A * B * C
    s = r.choice(["창고", "물탱크", "컨테이너"])
    return P(f"가로 {a}cm, 세로 {b}cm, 높이 {c}cm인 직육면체 모양 {s}의 부피는 몇 m³일까요?",
             f"{D(A)}×{D(B)}×{D(C)}={D(v)}", f"{D(v)}m³", "m³ 단위", cuboid_svg(f"{a}cm", f"{b}cm", f"{c}cm"))


def g61_10_6(r):
    k = r.choice([1, 2, 3])
    x, y, z = r.randint(2, 6), r.randint(2, 6), r.randint(2, 5)
    A, B, C = x * k, y * k, z * k
    return P(f"가로 {A}cm, 세로 {B}cm, 높이 {C}cm인 직육면체 모양 상자에 한 모서리가 {k}cm인 정육면체 모양 쌓기나무를 빈틈없이 넣으려고 합니다. 쌓기나무는 몇 개 들어갈까요?",
             f"({A}÷{k})×({B}÷{k})×({C}÷{k})={x*y*z}", f"{x*y*z}개", "부피 활용", cuboid_svg(f"{A}cm", f"{B}cm", f"{C}cm"))


def g61_10_7(r):
    a = r.randint(2, 12)
    return P(f"겉넓이가 {N(a*a*6)}cm²인 정육면체가 있습니다. 이 정육면체의 부피는 몇 cm³일까요?",
             f"{a*a*6}÷6={a*a}, {a}×{a}={a*a} → 한 모서리 {a}, {a}×{a}×{a}={a**3}", f"{N(a**3)}cm³", "겉넓이→부피")


def g61_10_8(r):
    a, b, h = r.randint(10, 30), r.randint(10, 25), r.randint(1, 5)
    return P(f"가로 {a}cm, 세로 {b}cm인 직육면체 모양 수조에 물이 들어 있습니다. 돌 한 개를 완전히 잠기게 넣었더니 물의 높이가 {h}cm 높아졌습니다. 돌의 부피는 몇 cm³일까요?",
             f"{a}×{b}×{h}={a*b*h}", f"{N(a*b*h)}cm³", "부피 활용")


UNITS = [
    ("분수의 나눗셈 ① (자연수÷자연수)", "○÷△의 몫은 분수 ○/△로 나타낼 수 있어요.", [g61_1_1, g61_1_2, g61_1_3, g61_1_4, g61_1_5, g61_1_6]),
    ("분수의 나눗셈 ② (분수÷자연수)", "÷자연수는 ×(1/자연수)로 바꾸어 계산해요.", [g61_2_1, g61_2_2, g61_2_3, g61_2_4, g61_2_5, g61_2_6, g61_2_7]),
    ("각기둥과 각뿔", "□각기둥: 꼭짓점 □×2, 면 □+2, 모서리 □×3", [g61_3_1, g61_3_2, g61_3_3, g61_3_4, g61_3_5, g61_3_6, g61_3_7]),
    ("소수의 나눗셈 ① (소수÷자연수)", "자연수처럼 나누고 소수점을 그대로 올려 찍어요.", [g61_4_1, g61_4_2, g61_4_3, g61_4_4, g61_4_5, g61_4_6]),
    ("소수의 나눗셈 ② (여러 가지 몫)", "나누어떨어지지 않으면 0을 내려 계속 나눠요.", [g61_5_1, g61_5_2, g61_5_3, g61_5_4, g61_5_5, g61_5_6]),
    ("비와 비율", "비율 = 비교하는 양 ÷ 기준량. '~에 대한'이 기준량!", [g61_6_1, g61_6_2, g61_6_3, g61_6_4, g61_6_5, g61_6_6, g61_6_7]),
    ("백분율과 비율의 활용", "백분율(%) = 비율 × 100", [g61_7_1, g61_7_2, g61_7_3, g61_7_4, g61_7_5, g61_7_6, g61_7_7]),
    ("그림그래프와 띠그래프", "띠그래프 한 칸의 %에 전체 수를 곱해요.", [g61_8_1, g61_8_2, g61_8_3, g61_8_4, g61_8_5, g61_8_6]),
    ("원그래프", "원그래프 전체는 100%! 모르는 칸은 100에서 빼요.", [g61_9_1, g61_9_2, g61_9_3, g61_9_4, g61_9_5, g61_9_6]),
    ("직육면체의 부피와 겉넓이", "부피 = 가로×세로×높이, 겉넓이 = 여섯 면의 넓이 합", [g61_10_1, g61_10_2, g61_10_3, g61_10_4, g61_10_5, g61_10_6, g61_10_7, g61_10_8]),
]
