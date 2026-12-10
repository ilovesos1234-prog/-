# 중1-1 문장제 템플릿 (2022 개정)
from common import *

CITIES = ["철원", "대관령", "서울", "춘천", "평창", "대구", "파주", "홍천", "강릉", "제주"]
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def fac(n):
    """소인수분해 표기: 72 -> 2³×3²"""
    out, p = [], 2
    while n > 1:
        e = 0
        while n % p == 0:
            n //= p; e += 1
        if e:
            out.append(str(p) + (str(e).translate(SUP) if e > 1 else ""))
        p += 1
    return "×".join(out)


def fdict(n):
    d, p = {}, 2
    while n > 1:
        while n % p == 0:
            n //= p; d[p] = d.get(p, 0) + 1
        p += 1
    return d


def ndiv(n):
    k = 1
    for e in fdict(n).values():
        k *= e + 1
    return k


def lcm(a, b):
    return a * b // gcd(a, b)


def sg(x):
    """부호 붙인 수: +3, -2"""
    return f"+{x}" if x > 0 else str(x)


def lin(a, b, v="x"):
    s = v if a == 1 else ("-" + v if a == -1 else f"{a}{v}")
    if b > 0:
        s += f"+{b}"
    elif b < 0:
        s += f"-{-b}"
    return s


def rect2(w_lab, h_lab):
    """직사각형 그림 (긴 글자도 잘리지 않게)"""
    return (f'<svg viewBox="0 0 130 70" class="fig" style="width:32mm">'
            f'<rect x="10" y="8" width="78" height="42" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<text x="49" y="60" font-size="8" text-anchor="middle" fill="#222">{w_lab}</text>'
            f'<text x="92" y="32" font-size="8" fill="#222">{h_lab}</text></svg>')


def numline_svg(lo, hi, pts):
    """수직선: pts = [(이름, 값)]"""
    W, H = 160, 40
    x0, x1 = 10, 150
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:42mm">',
         f'<line x1="{x0-4}" y1="24" x2="{x1+6}" y2="24" stroke="{CHAR}" stroke-width="0.9"/>',
         f'<polygon points="{x1+6},24 {x1+2},22 {x1+2},26" fill="{CHAR}"/>']
    for v in range(lo, hi + 1):
        s.append(f'<line x1="{X(v):.1f}" y1="21.5" x2="{X(v):.1f}" y2="26.5" stroke="{CHAR}" stroke-width="0.6"/>')
        if v == 0 or v == lo or v == hi:
            s.append(f'<text x="{X(v):.1f}" y="35" font-size="6" text-anchor="middle">{v}</text>')
    for n, v in pts:
        s.append(f'<circle cx="{X(v):.1f}" cy="24" r="2.2" fill="{RED}"/>')
        s.append(f'<text x="{X(v):.1f}" y="15" font-size="7" text-anchor="middle" fill="{RED}" font-weight="700">{n}</text>')
    s.append("</svg>")
    return "".join(s)


def coord_svg(pts, m=5):
    """좌표평면 -m..m, pts = [(이름, x, y)]"""
    W = 120; c = W / 2; u = (W - 16) / (2 * m)
    s = [f'<svg viewBox="0 0 {W} {W}" class="fig" style="width:34mm">']
    for i in range(-m, m + 1):
        s.append(f'<line x1="{c+i*u:.1f}" y1="8" x2="{c+i*u:.1f}" y2="{W-8}" stroke="#e4e4e4" stroke-width="0.5"/>')
        s.append(f'<line x1="8" y1="{c+i*u:.1f}" x2="{W-8}" y2="{c+i*u:.1f}" stroke="#e4e4e4" stroke-width="0.5"/>')
    s.append(f'<line x1="5" y1="{c}" x2="{W-4}" y2="{c}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<line x1="{c}" y1="{W-5}" x2="{c}" y2="4" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<text x="{W-6}" y="{c-3}" font-size="6">x</text><text x="{c+3}" y="8" font-size="6">y</text>')
    s.append(f'<text x="{c-2}" y="{c+7}" font-size="5.5" text-anchor="end">O</text>')
    for i in (-m, m):
        s.append(f'<text x="{c+i*u:.1f}" y="{c+7}" font-size="5" text-anchor="middle">{i}</text>')
        s.append(f'<text x="{c-3}" y="{c-i*u+2:.1f}" font-size="5" text-anchor="end">{i}</text>')
    if len(pts) >= 3:
        poly = " ".join(f"{c+x*u:.1f},{c-y*u:.1f}" for _, x, y in pts)
        s.append(f'<polygon points="{poly}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1" fill-opacity="0.7"/>')
    for n, x, y in pts:
        s.append(f'<circle cx="{c+x*u:.1f}" cy="{c-y*u:.1f}" r="1.8" fill="{RED}"/>')
        s.append(f'<text x="{c+x*u+2.5:.1f}" y="{c-y*u-2.5:.1f}" font-size="7" fill="{RED}" font-weight="700">{n}</text>')
    s.append("</svg>")
    return "".join(s)


# ---------- Part 1 소인수분해 ----------
def _pick_n(r, lo=24, hi=400):
    while True:
        a, b, c = r.randint(1, 4), r.randint(0, 3), r.randint(0, 1)
        n = 2 ** a * 3 ** b * 5 ** c
        if lo <= n <= hi and b + c > 0:
            return n


def m11_1_1(r):
    n = _pick_n(r)
    d = fdict(n); k = ndiv(n)
    cnt = "×".join(f"({e}+1)" for e in d.values())
    ctx = r.choice([
        f"사탕 {n}개를 남김없이 봉지에 똑같이 나누어 담으려고 합니다. 봉지 수로 가능한 경우는 모두 몇 가지일까요? (1봉지도 포함)",
        f"{n}의 약수는 모두 몇 개일까요? 소인수분해를 이용하여 구하세요.",
        f"학생 {n}명을 남는 사람 없이 똑같은 인원의 모둠으로 나누려고 합니다. 모둠 수로 가능한 경우는 모두 몇 가지일까요? (1모둠도 포함)"])
    return P(ctx, f"{n}={fac(n)} → {cnt}={k}", f"{k}가지" if "가지" in ctx else f"{k}개", "약수의 개수")


def m11_1_2(r):
    while True:
        k = r.choice([2, 3, 5, 6, 10, 15, 7, 14, 21]); m = r.randint(2, 9)
        n = k * m * m
        if 40 <= n <= 600:
            break
    root = k * m
    if r.random() < 0.5:
        return P(f"{n}에 가장 작은 자연수를 곱하여 어떤 자연수의 제곱이 되게 하려고 합니다. 곱해야 할 가장 작은 자연수와 그때 제곱이 되는 수를 구하세요.",
                 f"{n}={fac(n)} → {n}×{k}={fac(n*k)}={root}²", f"{k}, {root}²", "제곱수 만들기")
    return P(f"넓이가 ({n}×a)cm²인 정사각형을 만들려고 합니다. 한 변의 길이가 자연수가 되게 하는 가장 작은 자연수 a와 그때 한 변의 길이를 구하세요.",
             f"{n}={fac(n)} → {n}×{k}={fac(n*k)}={root}²", f"a={k}, {root}cm", "제곱수 만들기")


def m11_1_3(r):
    while True:
        n = _pick_n(r, 60, 900)
        mul = 1
        for p, e in fdict(n).items():
            if e % 2:
                mul *= p
        if mul > 1 and n // mul > 1:
            break
    root = int(round((n // mul) ** 0.5))
    return P(f"{J(nm(r),'은는')} {J(n,'을를')} 가장 작은 자연수로 나누어 어떤 자연수의 제곱이 되게 하려고 합니다. 나누어야 할 가장 작은 자연수와 그때 제곱이 되는 수를 구하세요.",
             f"{n}={fac(n)} → {n}÷{mul}={n//mul}={root}²", f"{mul}, {root}²", "제곱수 만들기")


def m11_1_4(r):
    a = r.randint(1, 4); x = r.randint(1, 4); p = r.choice([3, 5, 7])
    k = (a + 1) * (x + 1)
    return P(f"2{str(a).translate(SUP) if a > 1 else ''}×{p}ˣ의 약수의 개수가 {k}개일 때, 자연수 x의 값을 구하세요.",
             f"({a}+1)(x+1)={k}", f"x={x}", "약수의 개수", xdef=f"{p}의 지수 x")


def m11_1_5(r):
    a, b = r.randint(2, 3), r.choice([1, 2])
    n = 2 ** a * 3 ** b
    col = [2 ** i for i in range(a + 1)]; row = [3 ** j for j in range(b + 1)]
    ri, ci = r.randint(1, b), r.randint(1, a)
    rows = [[str(rv)] + ["㉠" if (j == ri and i == ci) else str(rv * cv) for i, cv in enumerate(col)] for j, rv in enumerate(row)]
    k = ndiv(n)
    return P(f"표는 {n}={fac(n)}의 약수를 구하는 표입니다. ㉠에 알맞은 수와 {n}의 약수의 개수를 구하세요.",
             f"㉠={row[ri]}×{col[ci]}={row[ri]*col[ci]}, ({a}+1)×({b}+1)={k}", f"㉠={row[ri]*col[ci]}, {k}개", "약수 표",
             table_html(["×"] + [str(c) for c in col], rows))


def m11_1_6(r):
    while True:
        n = r.randint(30, 200)
        d = fdict(n)
        if len(d) >= 2 and max(d) <= 13:
            break
    s = sum(d)
    ctx = r.choice([f"{J(n,'을를')} 소인수분해하고, {n}의 모든 소인수의 합을 구하세요.",
                    f"사물함 번호 {n}을 소인수분해한 결과를 쓰고, 소인수를 모두 더한 값을 구하세요."])
    return P(ctx, f"{n}={fac(n)}, " + "+".join(str(p) for p in d) + f"={s}",
             f"{n}={fac(n)}, 합 {s}", "소인수분해")


# ---------- Part 2 최대공약수·최소공배수 활용 ----------
def m11_2_1(r):
    while True:
        g = r.randint(4, 15); a, b = g * r.randint(2, 7), g * r.randint(2, 7)
        if gcd(a, b) == g and a != b:
            break
    it = r.choice([("사과", "귤", "학생", "명"), ("연필", "지우개", "학생", "명"), ("쿠키", "사탕", "봉지", "봉지")])
    to = f"{it[2]}에게" if it[3] == "명" else f"{it[2]}에"
    return P(f"{it[0]} {a}개와 {it[1]} {b}개를 최대한 많은 {to} 남김없이 똑같이 나누어 주려고 합니다. 최대 몇 {it[3]}에게 줄 수 있고, 이때 {J(it[0],'은는')} 몇 개씩일까요?".replace("봉지에게", "봉지에").replace("나누어 주려고", "나누어 주려고" if it[3]=="명" else "나누어 담으려고").replace("에 줄 수", "에 담을 수"),
             f"{a}={fac(a)}, {b}={fac(b)} → 최대공약수 {g}, {a}÷{g}={a//g}",
             f"{g}{it[3]}, {a//g}개씩", "최대공약수", xdef=None)


def m11_2_2(r):
    while True:
        g = r.choice([6, 8, 9, 10, 12, 15, 18, 20]); a, b = g * r.randint(2, 6), g * r.randint(2, 6)
        if gcd(a, b) == g and a != b:
            break
    w, h = max(a, b), min(a, b)
    return P(f"가로 {w}cm, 세로 {h}cm인 직사각형 벽면에 크기가 같은 정사각형 타일을 빈틈없이 붙이려고 합니다. 가장 큰 타일의 한 변의 길이와 필요한 타일 수를 구하세요.",
             f"최대공약수({w}, {h})={g}, ({w}÷{g})×({h}÷{g})={(w//g)*(h//g)}",
             f"{g}cm, {(w//g)*(h//g)}장", "최대공약수(타일)", rect2(f"{w}cm", f"{h}cm"))


def m11_2_3(r):
    while True:
        a, b = r.choice([6, 8, 9, 10, 12, 15, 18, 20]), r.choice([8, 12, 14, 15, 16, 20, 24, 25, 30])
        L = lcm(a, b)
        if a != b and L not in (a, b) and L <= 120:
            break
    h0 = r.randint(6, 9)
    t = h0 * 60 + L; h, mm = divmod(t, 60)
    tm = ("오전 " if h < 12 else "오후 ") + str(h if h <= 12 else h - 12) + "시" + (f" {mm}분" if mm else "")
    ctx = r.choice(["버스", "지하철", "셔틀버스"])
    return P(f"두 {ctx} A, B가 오전 {h0}시에 동시에 출발했습니다. A는 {a}분마다, B는 {b}분마다 출발한다면, 처음으로 다시 동시에 출발하는 시각은 언제일까요?",
             f"최소공배수({a}, {b})={L}", tm, "최소공배수", table_rows_html([[ctx, "A", "B"], ["출발 간격", f"{a}분", f"{b}분"]]))


def m11_2_4(r):
    while True:
        a, b = r.randint(12, 40), r.randint(12, 40)
        L = lcm(a, b)
        if a != b and L not in (a, b) and L <= 240:
            break
    return P(f"톱니 수가 {a}개인 톱니바퀴 A와 {b}개인 톱니바퀴 B가 맞물려 있습니다. 처음 맞물린 톱니가 다시 처음으로 맞물리는 것은 A가 몇 바퀴 돈 후일까요?",
             f"최소공배수({a}, {b})={L}, {L}÷{a}={L//a}", f"{L//a}바퀴", "최소공배수(톱니)")


def m11_2_5(r):
    while True:
        a, b = r.choice([4, 6, 8, 9, 10, 12, 15]), r.choice([6, 8, 9, 10, 12, 14, 16, 18])
        L = lcm(a, b)
        if a > b and L not in (a, b) and L <= 60:
            break
    n = (L // a) * (L // b)
    return P(f"가로 {a}cm, 세로 {b}cm인 직사각형 카드를 같은 방향으로 빈틈없이 늘어놓아 가장 작은 정사각형을 만들려고 합니다. 정사각형의 한 변의 길이와 필요한 카드 수를 구하세요.",
             f"최소공배수({a}, {b})={L}, ({L}÷{a})×({L}÷{b})={n}",
             f"{L}cm, {n}장", "최소공배수(카드)", rect2(f"{a}cm", f"{b}cm"))


def m11_2_6(r):
    while True:
        g = r.randint(5, 14); r1, r2 = r.randint(1, 4), r.randint(1, 4)
        a, b = g * r.randint(2, 6) + r1, g * r.randint(2, 6) + r2
        if gcd(a - r1, b - r2) == g and g > max(r1, r2):
            break
    return P(f"공책 {a}권과 연필 {b}자루를 최대한 많은 학생에게 똑같이 나누어 주었더니 공책은 {r1}권, 연필은 {r2}자루가 남았습니다. 학생은 최대 몇 명일까요?",
             f"{a}-{r1}={a-r1}, {b}-{r2}={b-r2} → 최대공약수 {g}", f"{g}명", "최대공약수(나머지)")


def m11_2_7(r):
    a, b = r.choice([(4, 6), (6, 8), (6, 9), (8, 12), (4, 10), (6, 10), (9, 12)])
    rem = r.randint(1, min(a, b) - 1)
    L = lcm(a, b)
    ctx = r.choice([f"어떤 자연수를 {J(a,'으로')} 나누어도, {J(b,'으로')} 나누어도 나머지가 {rem}입니다. 이러한 수 중 가장 작은 수를 구하세요. (단, {rem}보다 큰 수)",
                    f"구슬을 {a}개씩 묶어도, {b}개씩 묶어도 항상 {rem}개가 남습니다. 구슬은 적어도 몇 개일까요? (단, {rem}개보다 많음)"])
    return P(ctx, f"최소공배수({a}, {b})={L}, {L}+{rem}={L+rem}", f"{L+rem}" + ("개" if "구슬" in ctx else ""), "최소공배수(나머지)")


# ---------- Part 3 정수와 유리수 ----------
def m11_3_1(r):
    while True:
        a, b = r.randint(-9, 2), r.randint(-2, 9)
        if b - a >= 4 and (a + b) % 2 == 0:
            break
    m = (a + b) // 2
    return P("수직선 위의 두 점 A, B의 한가운데에 있는 점 M이 나타내는 수를 구하세요. 또, 두 점 A, B 사이의 거리를 구하세요.",
             f"({S(a)}+{S(b)})÷2={m}, {S(b)}-{S(a)}={b-a}", f"M: {m}, 거리 {b-a}", "수직선",
             numline_svg(min(a, -1) - 1, max(b, 1) + 1, [("A", a), ("B", b)]))


def m11_3_2(r):
    k = r.randint(2, 12)
    ctx = r.choice([
        (f"수직선에서 절댓값이 같고 부호가 반대인 두 수를 나타내는 두 점 사이의 거리가 {2*k}입니다. 두 수를 구하세요.", f"{k}, -{k}"),
        (f"해수면을 0m로 할 때, 갈매기와 잠수부는 해수면에서 같은 거리에 있고 둘 사이의 거리는 {2*k}m입니다. 갈매기와 잠수부의 위치를 각각 부호를 붙여 나타내세요.",
         f"갈매기 +{k}m, 잠수부 -{k}m")])
    return P(ctx[0], f"{2*k}÷2={k}", ctx[1], "절댓값")


def m11_3_3(r):
    cs = r.sample(CITIES, 5)
    while True:
        t = [Decimal(r.randint(-120, 60)) / 10 for _ in range(5)]
        if len(set(t)) == 5 and sum(1 for v in t if v < 0) >= 2:
            break
    lo, hi = min(t), max(t)
    return P("표는 어느 날 다섯 지역의 최저 기온입니다. 기온이 가장 낮은 지역과 가장 높은 지역을 차례로 쓰고, 두 기온의 차를 구하세요.",
             f"{D(hi)}-({D(lo)})={D(hi-lo)}", f"{cs[t.index(lo)]}, {cs[t.index(hi)]}, {D(hi-lo)}℃", "수의 대소",
             table_rows_html([["지역"] + cs, ["기온(℃)"] + [D(v) for v in t]]))


def m11_3_4(r):
    import math
    while True:
        a, b = r.randint(2, 4), r.randint(5, 23)
        c, d = r.randint(2, 4), r.randint(3, 19)
        if b % a and d % c:
            break
    lo, hi = Fraction(-b, a), Fraction(d, c)
    l, h = math.ceil(lo), math.floor(hi)
    n = h - l + 1
    return P(f"수직선에서 -{F(Fraction(b,a),mixed=False)}보다 크고 {F(Fraction(d,c),mixed=False)}보다 작은 정수는 모두 몇 개일까요?",
             f"-{b}/{a}=-{w(Fraction(b,a))}, {d}/{c}={w(hi)} → {l}부터 {h}까지", f"{n}개", "정수의 개수")


def w(fr):
    """대분수 평문: 23/4 -> 5와 3/4"""
    q, m = divmod(fr.numerator, fr.denominator)
    return f"{q}과 {m}/{fr.denominator}" if q else f"{m}/{fr.denominator}"


def m11_3_5(r):
    days = ["월", "화", "수", "목", "금"]
    while True:
        v = [r.choice([-1, 1]) * r.randint(2, 30) * 5 for _ in range(5)]
        a = [abs(x) for x in v]
        if a.count(max(a)) == 1 and any(x < 0 for x in v) and any(x > 0 for x in v):
            break
    i = a.index(max(a))
    return P("표는 어느 문구점의 요일별 손익(이익 +, 손해 -)입니다. 손익의 절댓값이 가장 큰 요일과 그 절댓값을 구하세요. (단위: 천 원)",
             f"|{sg(v[i])}|={a[i]}", f"{days[i]}요일, {a[i]}", "절댓값(표)",
             table_rows_html([["요일"] + days, ["손익"] + [sg(x) for x in v]]))


def m11_3_6(r):
    k = r.randint(2, 9); dist = r.randint(2, 9)
    ctx = r.choice(["점 P", "개미", "로봇"])
    return P(f"수직선 위에서 {J(ctx,'이가')} 절댓값이 {k}인 음수를 나타내는 점에서 출발하여 오른쪽으로 {dist}만큼 이동했습니다. 도착한 점이 나타내는 수를 구하세요.",
             f"(-{k})+{dist}={-k+dist}", f"{-k+dist}", "절댓값과 수직선",
             numline_svg(-k - 1, max(1, -k + dist) + 1, [("출발", -k)]))


# ---------- Part 4 정수·유리수의 덧셈과 뺄셈 ----------
def m11_4_1(r):
    a = Decimal(r.randint(5, 120)) / 10; b = Decimal(r.randint(5, 150)) / 10
    city = r.choice(CITIES)
    return P(f"어느 겨울날 {city}의 최고 기온은 {D(a)}℃, 최저 기온은 -{D(b)}℃였습니다. 이날의 일교차(최고 기온 - 최저 기온)는 몇 ℃일까요?",
             f"(+{D(a)})-(-{D(b)})={D(a+b)}", f"{D(a+b)}℃", "유리수의 뺄셈")


def m11_4_2(r):
    h, d = r.randrange(300, 1951, 50), r.randrange(50, 801, 10)
    ctx = r.choice([("산 정상", "바닷속 동굴"), ("비행기", "잠수함"), ("등대 꼭대기", "해저 탐사선")])
    return P(f"해수면을 0m로 할 때 {ctx[0]}의 높이는 +{N(h)}m, {ctx[1]}의 위치는 -{N(d)}m입니다. 두 곳의 높이 차는 몇 m일까요?",
             f"(+{h})-(-{d})={h+d}", f"{N(h+d)}m", "정수의 뺄셈")


def m11_4_3(r):
    s = r.randrange(10000, 50001, 5000)
    v = [r.choice([1, -1]) * r.randrange(2000, 20001, 1000) for _ in range(4)]
    while s + sum(v) <= 0:
        v = [abs(x) for x in v]
    f = s + sum(v)
    mon = ["1주", "2주", "3주", "4주"]
    return P(f"통장에 {N(s)}원이 있었습니다. 표는 한 달 동안 주마다 들어오고(+) 나간(-) 돈입니다. 한 달 후 통장에 남은 돈은 얼마일까요?",
             f"{s}" + "".join(f"+{S(x)}" for x in v) + f"={f}", f"{N(f)}원", "정수의 덧셈(표)",
             table_rows_html([["주"] + mon, ["변화(원)"] + [("+" if x > 0 else "") + N(x) for x in v]]))


def m11_4_4(r):
    st = r.randint(-6, 6); a, b = r.randint(3, 9), r.randint(4, 12)
    e = st + a - b
    ctx = r.choice(["점 P", "로봇", "말"])
    return P(f"수직선 위의 {J(st,'을를')} 나타내는 점에서 {J(ctx,'이가')} 오른쪽으로 {a}만큼, 다시 왼쪽으로 {b}만큼 움직였습니다. 도착한 점이 나타내는 수를 구하세요.",
             f"{S(st)}+(+{a})+(-{b})={e}", f"{e}", "정수의 덧셈")


def m11_4_5(r):
    while True:
        a, b, c = Fraction(r.randint(1, 7), 4), Fraction(r.randint(1, 5), 3), Fraction(r.randint(1, 5), 6)
        s = Fraction(r.randint(2, 4)) + a - b - c
        if s > 0 and a.denominator > 1 and b.denominator > 1:
            break
    s0 = s - a + b + c
    return P(f"물통에 물이 {F(s0)}L 있었습니다. 물을 {F(a)}L 더 넣은 후, {F(b)}L와 {F(c)}L를 차례로 사용했습니다. 남은 물은 몇 L일까요?",
             f"{Fp(s0)}+{Fp(a)}-{Fp(b)}-{Fp(c)}={Fp(s)}", f"{F(s)}L", "유리수의 덧셈과 뺄셈")


def m11_4_6(r):
    while True:
        a, x = r.randint(2, 15), r.randint(-15, 15)
        b = x + a
        if x != 0 and b != 0 and x - a != 0:
            break
    return P(f"어떤 정수에 -{J(a,'을를')} 더해야 할 것을 잘못하여 -{J(a,'을를')} 뺐더니 {J(b,'이가')} 되었습니다. 바르게 계산한 값을 구하세요.",
             f"x-(-{a})={b}, {S(x)}+(-{a})={x-a}", f"{x-a}", "잘못 계산한 식", xdef="어떤 정수 x")


def m11_4_7(r):
    while True:
        t = [r.randint(-10, 8) for _ in range(5)]
        if len(set(t)) >= 4 and any(x < 0 for x in t) and any(x > 0 for x in t):
            break
    hrs = ["6시", "9시", "12시", "15시", "18시"]
    i, j = r.sample(range(5), 2)
    i, j = min(i, j), max(i, j)
    d = t[j] - t[i]
    return P(f"표는 어느 날 시각별 기온입니다. {hrs[i]}에서 {hrs[j]}까지 기온은 몇 ℃ 변했을까요? (오르면 +, 내리면 -로 답하세요.)",
             f"{S(t[j])}-{S(t[i])}={d}", f"{sg(d)}℃" if d else "0℃", "정수의 뺄셈(표)",
             table_rows_html([["시각"] + hrs, ["기온(℃)"] + [str(x) for x in t]]))


# ---------- Part 5 정수·유리수의 곱셈과 나눗셈 ----------
def m11_5_1(r):
    p, q = r.randint(2, 5), r.randint(1, 4); k = r.randint(10, 20); c = r.randint(2, k - 2)
    v = c * p - (k - c) * q
    return P(f"퀴즈에서 맞히면 +{p}점, 틀리면 -{q}점입니다. {J(nm(r),'은는')} {k}문제 중 {c}문제를 맞히고 나머지는 틀렸습니다. 점수는 몇 점일까요? (처음 0점)",
             f"(+{p})×{c}+(-{q})×{k-c}={v}", f"{v}점", "정수의 곱셈")


def m11_5_2(r):
    a, b = r.randint(2, 4), r.randint(1, 3); n = r.randint(8, 15); w = r.randint(1, n - 1)
    v = w * a - (n - w) * b
    n1, n2 = nm(r, 2)
    return P(f"계단 가운데에서 가위바위보를 하여 이기면 {a}칸 올라가고, 지면 {b}칸 내려갑니다. {J(n1,'이가')} {n2}와 {n}번 하여 {w}번 이겼다면 처음 위치보다 몇 칸 위에 있을까요? (비긴 적 없음, 아래면 음수)",
             f"(+{a})×{w}+(-{b})×{n-w}={v}", f"{v}칸", "정수의 곱셈")


def m11_5_3(r):
    a, k = r.randint(8, 25), r.randint(2, 6)
    v = a + (-6) * k
    return P(f"지면의 기온이 {a}℃이고, 높이가 1km 높아질 때마다 기온이 6℃씩 내려갑니다. 지면에서 높이가 {k}km인 곳의 기온은 몇 ℃일까요?",
             f"{a}+(-6)×{k}={v}", f"{v}℃", "정수의 곱셈")


def m11_5_4(r):
    st = r.randint(5, 20); d = Decimal(r.choice([5, 15, 25, 35])) / 10; t = r.randint(4, 20)
    v = st - d * t
    return P(f"온도가 {st}℃인 음식을 냉동실에 넣었더니 1분마다 {D(d)}℃씩 내려갔습니다. {t}분 후 음식의 온도는 몇 ℃일까요?",
             f"{st}+(-{D(d)})×{t}={D(v)}", f"{D(v)}℃", "유리수의 곱셈")


def m11_5_5(r):
    n = r.randint(3, 7)
    while True:
        t = [r.randint(-12, 5) for _ in range(n)]
        if sum(t) % n == 0 and sum(1 for x in t if x < 0) >= 2:
            break
    avg = sum(t) // n
    city = r.choice(CITIES)
    days = ["월", "화", "수", "목", "금", "토", "일"][:n]
    return P(f"표는 {city}의 {n}일 동안 최저 기온입니다. 최저 기온의 평균은 몇 ℃일까요?",
             f"(" + "+".join(S(x) for x in t) + f")÷{n}={avg}", f"{avg}℃", "정수의 나눗셈(평균)",
             table_rows_html([["요일"] + days, ["기온(℃)"] + [str(x) for x in t]]))


def m11_5_6(r):
    a = Fraction(r.randint(1, 5), r.choice([2, 3, 4])); n = r.randint(3, 8)
    if a.denominator == 1:
        a += Fraction(1, 2)
    v = -a * n
    ctx = r.choice(["저수지의 수위", "호수의 물 높이"])
    return P(f"가뭄으로 {ctx}가 하루에 {F(a)}m씩 낮아졌습니다. 수위 변화를 부호를 써서 나타낼 때, {n}일 동안의 변화는 몇 m일까요?",
             f"(-{Fp(a)})×{n}={Fp(v)}", f"{F(v)}m", "유리수의 곱셈")


def m11_5_7(r):
    n = r.randint(3, 8)
    ctx, unit, lo, hi = r.choice([("몸무게가", "kg", 1, 2), ("수조의 물 높이가", "cm", 2, 9), ("기온이", "℃", 1, 3)])
    d = n * r.randint(lo, hi)
    return P(f"{n}일 동안 {ctx} 모두 {d}{unit} 줄었습니다. 매일 같은 양씩 줄었다면 하루 변화량을 부호를 써서 나타내세요.",
             f"(-{d})÷{n}={-d//n}", f"{-d//n}{unit}", "정수의 나눗셈")


# ---------- Part 6 문자와 식 ----------
def m11_6_1(r):
    a, b, k = r.randrange(500, 2001, 100), r.randrange(800, 2001, 100), r.randint(2, 6)
    it = r.choice([("빵", "우유"), ("공책", "필통"), ("김밥", "음료수")])
    return P(f"한 개에 {N(a)}원인 {it[0]} x개와 {N(b)}원짜리 {it[1]} 1개를 샀습니다. 전체 가격을 x를 사용한 식으로 나타내고, x={k}일 때의 값을 구하세요.",
             f"({a}x+{b})원 → {a}×{k}+{b}={a*k+b}", f"({a}x+{b})원, {N(a*k+b)}원", "식으로 나타내기", xdef=f"{it[0]} 수 x개")


def m11_6_2(r):
    while True:
        a, k = r.randrange(800, 2001, 100), r.randint(2, 5); T = r.choice([10000, 20000])
        if T - a * k > 0:
            break
    return P(f"{N(T)}원을 내고 한 권에 {N(a)}원인 공책 x권을 샀을 때의 거스름돈을 x를 사용한 식으로 나타내고, x={k}일 때의 값을 구하세요.",
             f"({T}-{a}x)원 → {T}-{a}×{k}={T-a*k}", f"({T}-{a}x)원, {N(T-a*k)}원", "식으로 나타내기", xdef="공책 수 x권")


def m11_6_3(r):
    rt = r.choice([10, 20, 25, 30, 40]); k = r.randrange(10000, 50001, 2000)
    c = Decimal(100 - rt) / 100
    it = r.choice(["옷", "운동화", "가방"])
    return P(f"정가가 x원인 {it}을 {rt}% 할인한 가격을 x를 사용한 식으로 나타내고, x={N(k)}일 때의 값을 구하세요.",
             f"x-x×{rt}/100={D(c)}x → {D(c)}×{k}={int(c*k)}", f"{D(c)}x원, {N(int(c*k))}원", "식으로 나타내기", xdef="정가 x원")


def _match_svg():
    s = [f'<svg viewBox="0 0 150 40" class="fig" style="width:40mm">']
    x = 6
    for n in (1, 2, 3):
        for i in range(n):
            s.append(f'<rect x="{x+i*12}" y="8" width="12" height="12" fill="none" stroke="{DEEP}" stroke-width="1.6"/>')
        s.append(f'<text x="{x+n*6}" y="32" font-size="6.5" text-anchor="middle">{n}개</text>')
        x += n * 12 + 14
    s.append("</svg>")
    return "".join(s)


def m11_6_4(r):
    k = r.randint(8, 30)
    ctx = r.choice(["성냥개비", "막대", "빨대"])
    return P(f"그림처럼 {ctx}로 정사각형을 이어 붙여 만들고 있습니다. 정사각형 x개를 만들 때 필요한 {ctx} 수를 x의 식으로 나타내고, 정사각형 {k}개일 때 필요한 수를 구하세요.",
             f"4+3(x-1)=3x+1 → 3×{k}+1={3*k+1}", f"(3x+1)개, {3*k+1}개", "규칙과 식", _match_svg(), "정사각형 x개")


def m11_6_5(r):
    c = r.choice([-20, -15, -10, -5, 0, 5, 10, 15, 25, 30, 35])
    f = Decimal("1.8") * c + 32
    return P(f"섭씨온도 x℃를 화씨온도로 바꾸는 식은 (1.8x+32)°F입니다. {c}℃는 화씨로 몇 °F일까요?",
             f"1.8×{S(c)}+32={D(f)}", f"{D(f)}°F", "식의 값")


def m11_6_6(r):
    a, b = r.randint(2, 6), r.randint(1, 9); c, d = r.randint(2, 6), r.randint(1, 9)
    k = r.randint(max(2, d // c + 1), 9)
    ctx = r.choice([("A 상자", "B 상자", "사과"), ("1반", "2반", "색종이"), ("첫째 날", "둘째 날", "판매한 빵")])
    ta, tb = a + c, b - d
    expr = lin(ta, tb)
    return P(f"{ctx[0]}에 {J(ctx[2],'이가')} ({a}x+{b})개, {ctx[1]}에 ({c}x-{d})개 있습니다. 모두 합한 개수를 간단한 식으로 나타내고, x={k}일 때 값을 구하세요.",
             f"({a}x+{b})+({c}x-{d})={expr}", f"{'(' + expr + ')' if tb else expr}개, {ta*k+tb}개", "일차식의 덧셈")


def m11_6_7(r):
    a = r.randint(3, 12); k = r.randint(4, 15)
    ctx = r.choice(["rect", "tri"])
    if ctx == "rect":
        return P(f"가로가 x cm, 세로가 {a}cm인 직사각형의 둘레를 x를 사용한 식으로 나타내고, x={k}일 때의 값을 구하세요.",
                 f"2(x+{a})=2x+{2*a} → 2×{k}+{2*a}={2*k+2*a}", f"(2x+{2*a})cm, {2*k+2*a}cm", "식으로 나타내기",
                 rect2("x cm", f"{a}cm"), "가로 x cm")
    a = a * 2 if a % 2 else a
    return P(f"밑변이 x cm, 높이가 {a}cm인 삼각형의 넓이를 x를 사용한 식으로 나타내고, x={k}일 때의 값을 구하세요.",
             f"x×{a}÷2={a//2}x → {a//2}×{k}={a//2*k}", f"{a//2 if a//2>1 else ''}x cm², {a//2*k}cm²", "식으로 나타내기",
             tri_svg("x cm", f"{a}cm"), "밑변 x cm")


# ---------- Part 7 일차방정식 활용 ① ----------
def m11_7_1(r):
    t = r.choice([2, 3])
    if t == 3:
        x = r.randint(8, 60); s = 3 * x + 3
        return P(f"연속하는 세 자연수의 합이 {s}입니다. 세 자연수 중 가장 작은 수를 구하세요.",
                 f"x+(x+1)+(x+2)={s}", f"{x}", "연속하는 수", xdef="가장 작은 수 x")
    x = r.randrange(5, 60, 2); s = 2 * x + 2
    w = r.choice(["홀수", "짝수"])
    if w == "짝수":
        x += 1; s = 2 * x + 2
    return P(f"연속하는 두 {w}의 합이 {s}입니다. 두 수 중 큰 수를 구하세요.",
             f"x+(x+2)={s}", f"{x+2}", "연속하는 수", xdef="작은 수 x")


def m11_7_2(r):
    while True:
        s, m = r.randint(5, 14), r.randint(32, 48)
        k = r.choice([2, 3])
        if (m - k * s) % (k - 1) == 0:
            x = (m - k * s) // (k - 1)
            if 1 <= x <= 20:
                break
    who = r.choice([("엄마", "아들"), ("아빠", "딸"), ("이모", "조카")])
    return P(f"현재 {who[0]}의 나이는 {m}살, {who[1]}의 나이는 {s}살입니다. 몇 년 후에 {who[0]}의 나이가 {who[1]} 나이의 {k}배가 될까요?",
             f"{m}+x={k}({s}+x)", f"{x}년 후", "나이", xdef="x년 후")


def m11_7_3(r):
    a, b = r.randrange(800, 1501, 100), r.randrange(1600, 3001, 100)
    n = r.randint(6, 15); x = r.randint(1, n - 1); T = a * x + b * (n - x)
    it = r.choice([("사과", "배"), ("아이스크림", "조각 케이크"), ("볼펜", "형광펜")])
    return P(f"한 개에 {N(a)}원인 {J(it[0],'과와')} {N(b)}원인 {J(it[1],'을를')} 합하여 {n}개 사고 {N(T)}원을 냈습니다. {J(it[0],'은는')} 몇 개 샀을까요?",
             f"{a}x+{b}({n}-x)={T}", f"{x}개", "개수와 가격", xdef=f"{it[0]} x개")


def m11_7_4(r):
    while True:
        x, a, c, b = r.randint(2, 15), r.randint(3, 7), r.randint(1, 2), r.randint(1, 12)
        d = (a - c) * x - b
        if d > 0:
            break
    cx = "x" if c == 1 else f"{c}x"
    return P(f"어떤 수의 {a}배에서 {J(b,'을를')} 뺀 수는 어떤 수의 {c}배에 {J(d,'을를')} 더한 수와 같습니다. 어떤 수를 구하세요.",
             f"{a}x-{b}={cx}+{d}", f"{x}", "어떤 수", xdef="어떤 수 x")


def m11_7_5(r):
    x, y = r.randint(3, 20), r.randint(2, 12)
    n = x + y; T = 100 * x + 500 * y
    return P(f"저금통에 100원짜리와 500원짜리 동전이 모두 {n}개 있고, 금액은 {N(T)}원입니다. 500원짜리 동전은 몇 개일까요?",
             f"100({n}-x)+500x={T}", f"{y}개", "동전", xdef="500원 동전 x개")


def m11_7_6(r):
    while True:
        n, d = r.randint(20, 80), r.randint(2, 14)
        if (n - d) % 2 == 0 and n > d:
            break
    x = (n - d) // 2
    a, b = r.choice([("형", "동생"), ("언니", "동생"), ("1모둠", "2모둠")])
    it = r.choice(["구슬", "딱지", "스티커"])
    return P(f"{it} {n}개를 {J(a,'과와')} {J(b,'이가')} 나누어 가지려고 합니다. {J(a,'이가')} {b}보다 {d}개 더 많이 가지려면 {J(b,'은는')} 몇 개를 가져야 할까요?",
             f"x+(x+{d})={n}", f"{x}개", "나누어 가지기", xdef=f"{b}의 몫 x개")


def m11_7_7(r):
    a = r.randint(2, 8); x = r.randint(4, 20); P_ = 2 * (x + x + a)
    return P(f"가로의 길이가 세로의 길이보다 {a}cm 긴 직사각형의 둘레가 {P_}cm입니다. 이 직사각형의 세로의 길이와 넓이를 구하세요.",
             f"2(x+x+{a})={P_}", f"세로 {x}cm, 넓이 {x*(x+a)}cm²", "도형", rect2(f"(x+{a})cm", "x cm"), "세로 x cm")


# ---------- Part 8 일차방정식 활용 ② ----------
def hm(t):
    t = Fraction(t)
    h = int(t); m = (t - h) * 60
    if m == 0:
        return f"{h}시간"
    return f"{h}시간 {int(m)}분" if h else f"{int(m)}분"


def m11_8_1(r):
    a, b = r.choice([(2, 3), (3, 4), (3, 6), (4, 6), (2, 4), (4, 5), (3, 5)])
    d = (a * b // gcd(a, b)) * r.randint(1, 2)
    t = Fraction(d, a) + Fraction(d, b)
    if t > 8:
        d //= 2; t /= 2
    return P(f"등산을 할 때 올라갈 때는 시속 {a}km, 내려올 때는 같은 길을 시속 {b}km로 걸었더니 모두 {hm(t)}이 걸렸습니다. 올라간 거리는 몇 km일까요?",
             f"x/{a}+x/{b}={Fp(t)}", f"{d}km", "거리·속력·시간", xdef="올라간 거리 x km")


def m11_8_2(r):
    while True:
        a, b, k = r.choice([50, 60, 70, 80]), r.choice([100, 120, 150, 180, 200]), r.randint(5, 20)
        if (a * k) % (b - a) == 0:
            break
    x = a * k // (b - a)
    p, q = r.choice([("동생", "형"), ("동생", "누나"), ("민지", "오빠")])
    return P(f"{J(p,'이가')} 집에서 분속 {a}m로 출발한 지 {k}분 후에 {J(q,'이가')} 같은 길을 분속 {b}m로 따라갔습니다. {J(q,'은는')} 출발한 지 몇 분 후에 {J(p,'을를')} 만날까요?",
             f"{a}({k}+x)={b}x", f"{x}분 후", "따라잡기", xdef=f"{q}가 간 x분" if q[-1] != "형" else "형이 간 x분")


def m11_8_3(r):
    a, b, x = r.choice([50, 60, 70, 80]), r.choice([60, 70, 80, 90, 100]), r.randint(5, 25)
    D_ = (a + b) * x
    return P(f"{N(D_)}m 떨어진 두 지점에서 {J(nm(r),'은는')} 분속 {a}m, 친구는 분속 {b}m로 서로를 향해 동시에 출발했습니다. 두 사람은 몇 분 후에 만날까요?",
             f"{a}x+{b}x={D_}", f"{x}분 후", "마주 보고 걷기", xdef="만날 때까지 x분")


def m11_8_4(r):
    while True:
        a = r.choice([20, 25, 30, 40, 50]); x = r.randrange(2000, 20001, 1000)
        mk = x * a // 100
        if x * a % 100 or mk <= 1000:
            continue
        b = r.randrange(500, mk, 500)
        if 0 < b < mk:
            break
    c = mk - b
    return P(f"어떤 물건의 원가에 {a}%의 이익을 붙여 정가를 정했습니다. 정가에서 {N(b)}원을 할인하여 팔았더니 {N(c)}원의 이익이 생겼습니다. 이 물건의 원가는 얼마일까요?",
             f"(1+{a}/100)x-{b}-x={c}", f"{N(x)}원", "원가와 정가", xdef="원가 x원")


def m11_8_5(r):
    while True:
        a = r.randint(3, 6); b = a + r.randint(1, 3); x = r.randint(6, 20); r1 = r.randint(2, 12); r2 = (b - a) * x - r1
        if r2 > 0:
            break
    it = r.choice(["사탕", "공책", "색연필", "초콜릿"])
    return P(f"학생들에게 {J(it,'을를')} {a}개씩 나누어 주면 {r1}개가 남고, {b}개씩 나누어 주면 {r2}개가 부족합니다. 학생 수와 {it} 수를 구하세요.",
             f"{a}x+{r1}={b}x-{r2}", f"{x}명, {a*x+r1}개", "과부족", xdef="학생 수 x명")


def m11_8_6(r):
    rt = r.choice([10, 20, 25, 30]); x = r.randrange(12000, 60001, 4000)
    s = x * (100 - rt) // 100
    it = r.choice(["패딩", "운동화", "책가방"])
    return P(f"{J(it,'을를')} 정가의 {rt}%를 할인하여 {N(s)}원에 샀습니다. 이 {it}의 정가는 얼마일까요?",
             f"x-{rt}/100·x={s}", f"{N(x)}원", "할인", xdef="정가 x원")


def m11_8_7(r):
    v, t = r.choice([20, 25, 30, 40]), r.randint(15, 40); L = r.randint(100, 300); T = v * t - L
    return P(f"초속 {v}m로 달리는 기차가 길이 {N(T)}m인 터널을 완전히 통과하는 데 {t}초가 걸렸습니다. 기차의 길이는 몇 m일까요?",
             f"{T}+x={v}×{t}", f"{L}m", "기차와 터널", xdef="기차 길이 x m")


# ---------- Part 9 좌표평면과 그래프 ----------
def m11_9_1(r):
    while True:
        pts = [(n, r.randint(-4, 4), r.randint(-4, 4)) for n in "ABC"]
        if all(x and y for _, x, y in pts) and len({(x, y) for _, x, y in pts}) == 3:
            break
    n, x, y = pts[r.randrange(3)]
    q = 1 if x > 0 and y > 0 else 2 if x < 0 < y else 3 if x < 0 and y < 0 else 4
    return P(f"좌표평면 위에 세 점 A, B, C가 있습니다. 점 {n}의 좌표를 쓰고, 점 {n}는 제몇 사분면 위에 있는지 구하세요.",
             f"{n}({x}, {y})", f"{n}({x}, {y}), 제{q}사분면", "좌표 읽기", coord_svg(pts))


def m11_9_2(r):
    while True:
        x1, x2 = sorted(r.sample(range(-4, 5), 2)); y1 = r.randint(-4, 4); y3 = r.randint(-4, 4); x3 = r.randint(-4, 4)
        if x2 - x1 >= 2 and abs(y3 - y1) >= 2 and ((x2 - x1) * abs(y3 - y1)) % 2 == 0:
            break
    area = (x2 - x1) * abs(y3 - y1) // 2
    pts = [("A", x1, y1), ("B", x2, y1), ("C", x3, y3)]
    return P(f"좌표평면 위의 세 점 A({x1}, {y1}), B({x2}, {y1}), C({x3}, {y3})를 꼭짓점으로 하는 삼각형 ABC의 넓이를 구하세요.",
             f"밑변 {x2}-{S(x1)}={x2-x1}, 높이 {abs(y3-y1)} → {x2-x1}×{abs(y3-y1)}÷2={area}", f"{area}", "좌표와 넓이", coord_svg(pts))


def m11_9_3(r):
    sa, sb = r.choice([(-1, 1), (1, -1), (-1, -1), (1, 1)])
    qn = {(1, 1): 1, (-1, 1): 2, (-1, -1): 3, (1, -1): 4}
    sgn = lambda v: "+" if v > 0 else "-"
    forms = [("b, -a", sb, -sa), ("-a, b", -sa, sb), ("a, -b", sa, -sb), ("-a, -b", -sa, -sb),
             ("ab, a", sa * sb, sa), ("b, a", sb, sa), ("-b, ab", -sb, sa * sb)]
    f, nx, ny = r.choice(forms)
    return P(f"점 P(a, b)가 제{qn[(sa, sb)]}사분면 위의 점일 때, 점 Q({f})는 제몇 사분면 위의 점일까요?",
             f"a{'>' if sa>0 else '<'}0, b{'>' if sb>0 else '<'}0 → Q의 부호 ({sgn(nx)}, {sgn(ny)})",
             f"제{qn[(nx, ny)]}사분면", "사분면")


def m11_9_4(r):
    v1 = r.choice([60, 80, 100]); t1 = r.choice([10, 15, 20]); rest = r.choice([5, 10, 15]); t2 = r.choice([10, 15, 20]); v2 = r.choice([50, 60, 80])
    d1 = v1 * t1; d2 = d1 + v2 * t2
    xs = [0, t1, t1 + rest, t1 + rest + t2]; ys = [0, d1, d1, d2]
    ask = r.choice(["rest", "total", "speed"])
    nmx = nm(r)
    q = f"그래프는 {J(nmx,'이가')} 집에서 출발하여 도서관까지 갈 때 걸린 시간 x분과 집에서 떨어진 거리 y m를 나타낸 것입니다. "
    if ask == "rest":
        return P(q + "도중에 멈춰 있었던 시간은 몇 분일까요?", f"{t1+rest}-{t1}={rest}", f"{rest}분", "그래프 읽기", line_svg(xs, ys, "x(분)", "y(m)"))
    if ask == "total":
        return P(q + "집에서 도서관까지의 거리는 몇 m이고, 몇 분 걸렸을까요?", f"y={d2}일 때 x={xs[-1]}", f"{N(d2)}m, {xs[-1]}분", "그래프 읽기", line_svg(xs, ys, "x(분)", "y(m)"))
    return P(q + "멈춘 뒤 다시 출발하여 도서관까지 가는 동안 1분에 몇 m씩 갔을까요?", f"({d2}-{d1})÷{t2}={v2}", f"{v2}m", "그래프 읽기", line_svg(xs, ys, "x(분)", "y(m)"))


def m11_9_5(r):
    while True:
        hs = [6, 9, 12, 15, 18]
        ts = [r.randint(0, 6)]
        for _ in range(4):
            ts.append(ts[-1] + r.randint(-3, 6))
        if len(set(ts)) == 5 and ts.count(max(ts)) == 1 and min(ts) >= 0:
            break
    i = ts.index(max(ts))
    j = r.randrange(4)
    return P(f"그래프는 어느 날 시각에 따른 기온을 나타낸 것입니다. 기온이 가장 높았던 시각과 그때의 기온을 구하고, {hs[j]}시부터 {hs[j+1]}시까지 기온의 변화를 구하세요.",
             f"{ts[j+1]}-{ts[j]}={ts[j+1]-ts[j]}", f"{hs[i]}시, {ts[i]}℃, {sg(ts[j+1]-ts[j])}℃" if ts[j+1] != ts[j] else f"{hs[i]}시, {ts[i]}℃, 0℃",
             "그래프 읽기", line_svg(hs, [t if t else 0 for t in ts], "시", "℃"))


def m11_9_6(r):
    b = r.choice([2, 3, 4, 5]); h0 = r.choice([0, 4, 6, 10]); xs = [0, 2, 4, 6, 8]
    ys = [h0 + b * x for x in xs]
    tgt = h0 + b * r.choice([3, 5, 7])
    ctx = r.choice(["수조", "물통"])
    if h0 == 0:
        ys = [b * x for x in xs]
    return P(f"그래프는 {ctx}에 물을 넣기 시작한 지 x분 후의 물의 높이 y cm를 나타낸 것입니다. 물의 높이는 1분에 몇 cm씩 높아지고, 높이가 {tgt}cm가 되는 것은 몇 분 후일까요?",
             f"({ys[1]}-{ys[0]})÷2={b}, {h0}+{b}x={tgt}" if h0 else f"{ys[1]}÷2={b}, {b}x={tgt}",
             f"{b}cm, {(tgt-h0)//b}분 후", "그래프 읽기", line_svg(xs, ys, "x(분)", "y(cm)"), "x분 후")


# ---------- Part 10 정비례와 반비례 ----------
def m11_10_1(r):
    a, k = r.randint(2, 9), r.randint(5, 20)
    return P(f"빈 물통에 1분마다 {a}L씩 물을 넣습니다. x분 동안 넣은 물의 양을 y L라 할 때, x와 y 사이의 관계식을 쓰고 {k}분 동안 넣은 물의 양을 구하세요.",
             f"y={a}x, y={a}×{k}", f"y={a}x, {a*k}L", "정비례", xdef="x분, 물 y L")


def m11_10_2(r):
    while True:
        a, b, c = r.randint(2, 8), r.randint(4, 15), r.randint(2, 12)
        if (a * b) % c == 0 and c != a:
            break
    ctx = r.choice(["어떤 일을", "담장 칠하기를", "도서관 책 정리를"])
    return P(f"{ctx} {a}명이 함께 하면 {b}일이 걸립니다. 같은 빠르기로 {c}명이 함께 하면 며칠이 걸릴까요?",
             f"xy={a*b}, {c}y={a*b}", f"{a*b//c}일", "반비례", xdef="x명, y일")


def m11_10_3(r):
    while True:
        a, b, c = r.choice([12, 15, 18, 20, 24, 30, 36]), r.randint(2, 10), r.choice([8, 9, 10, 12, 15, 18, 20, 24, 40, 45])
        if (a * b) % c == 0 and a != c:
            break
    return P(f"서로 맞물려 돌아가는 두 톱니바퀴 A, B가 있습니다. 톱니 수가 {a}개인 A가 {b}바퀴 도는 동안, 톱니 수가 {c}개인 B는 몇 바퀴 돌까요?",
             f"{a}×{b}={c}x", f"{a*b//c}바퀴", "반비례(톱니바퀴)", xdef="B의 회전 수 x")


def m11_10_4(r):
    a = r.choice([-4, -3, -2, 2, 3, 4, 5]); k = r.randint(6, 15)
    xs = [1, 2, 3, 4]
    return P(f"표는 x와 y가 정비례 관계일 때를 나타낸 것입니다. x와 y 사이의 관계식을 구하고, x={k}일 때 y의 값을 구하세요.",
             f"y=ax, {a}=a×1 → y={a}x, y={a}×{k}", f"y={a}x, y={a*k}", "정비례(표)", table_rows_html([["x"] + xs, ["y"] + [a * x for x in xs]]))


def m11_10_5(r):
    V = r.choice([60, 72, 120, 180, 240]); k = r.choice([d for d in range(2, 30) if V % d == 0])
    return P(f"{V}L 들이 물탱크에 1분에 x L씩 물을 넣어 가득 채우는 데 y분이 걸립니다. 관계식을 쓰고, 1분에 {k}L씩 넣으면 몇 분이 걸리는지 구하세요.",
             f"xy={V}, {k}y={V}", f"y={V}/x, {V//k}분", "반비례", xdef="1분에 x L")


def m11_10_6(r):
    w, m, k = r.randint(15, 60), r.randint(2, 4), r.randint(5, 12)
    it = r.choice(["철사", "리본", "전선"])
    return P(f"{it} {m}m의 무게가 {w*m}g입니다. {it}의 무게는 길이에 정비례할 때, 같은 {it} {k}m의 무게는 몇 g일까요?",
             f"y=ax, {w*m}={m}a → a={w}, y={w}×{k}", f"{w*k}g", "정비례", xdef="길이 x m, 무게 y g")


def m11_10_7(r):
    a = r.choice([1, 2, 3, 4]); b = r.choice([2, 3, 4])
    xs = [0, b, 2 * b, 3 * b]; ys = [0, a * b * 10, 2 * a * b * 10, 3 * a * b * 10]
    k = r.randint(4, 12)
    it = r.choice([("기계가", "장난감", "개"), ("프린터가", "인쇄한 종이", "장")])
    return P(f"그래프는 {it[0]} x분 동안 만든 {it[1]} {J('y'+it[2],'을를')} 나타낸 정비례 그래프입니다. 관계식을 구하고 {k}분 동안 만든 {it[1]} 수를 구하세요.".replace("만든 인쇄한", "인쇄한").replace("동안 만든 인쇄한 종이 수", "동안 인쇄한 종이 수"),
             f"y=ax, {ys[1]}=a×{b} → a={a*10}, y={a*10}×{k}", f"y={a*10}x, {a*10*k}{it[2]}", "정비례 그래프",
             line_svg(xs, ys, "x(분)", f"y({it[2]})"), f"x분, y{it[2]}")


def m11_10_8(r):
    k = r.choice([12, 18, 24, 36])
    divs = [d for d in range(2, k) if k % d == 0]
    xs = sorted(r.sample(divs, 3))
    q = r.choice([d for d in divs if d not in xs])
    ys = [k // x for x in xs]
    return P(f"그래프는 x와 y가 반비례 관계일 때 몇 개의 점을 나타낸 것입니다. 관계식을 구하고, x={q}일 때 y의 값을 구하세요.",
             f"xy={xs[0]}×{ys[0]}={k}, {q}y={k}", f"y={k}/x, y={k//q}", "반비례 그래프",
             line_svg(xs, ys, "x", "y"))


UNITS = [
    ("소인수분해", "소수로만 쪼개 거듭제곱으로! 약수 개수는 (지수+1)끼리 곱해요.", [m11_1_1, m11_1_2, m11_1_3, m11_1_4, m11_1_5, m11_1_6]),
    ("최대공약수·최소공배수 활용", "똑같이 나누기·가장 큰 → 최대공약수, 동시에·다시 만남 → 최소공배수", [m11_2_1, m11_2_2, m11_2_3, m11_2_4, m11_2_5, m11_2_6, m11_2_7]),
    ("정수와 유리수", "절댓값은 0에서의 거리! 수직선 오른쪽에 있을수록 큰 수예요.", [m11_3_1, m11_3_2, m11_3_3, m11_3_4, m11_3_5, m11_3_6]),
    ("정수·유리수의 덧셈과 뺄셈", "빼기는 부호를 바꿔 더하기로! 올라가면 +, 내려가면 -", [m11_4_1, m11_4_2, m11_4_3, m11_4_4, m11_4_5, m11_4_6, m11_4_7]),
    ("정수·유리수의 곱셈과 나눗셈", "음수가 짝수 개면 +, 홀수 개면 -! 부호 먼저 정해요.", [m11_5_1, m11_5_2, m11_5_3, m11_5_4, m11_5_5, m11_5_6, m11_5_7]),
    ("문자와 식", "숫자 자리에 x를 넣어 식을 만들고, x 대신 수를 넣어 계산!", [m11_6_1, m11_6_2, m11_6_3, m11_6_4, m11_6_5, m11_6_6, m11_6_7]),
    ("일차방정식 활용 ①", "구하는 것을 x로! → 같은 양 찾기 → 방정식 → 답 확인", [m11_7_1, m11_7_2, m11_7_3, m11_7_4, m11_7_5, m11_7_6, m11_7_7]),
    ("일차방정식 활용 ②", "거리 = 속력 × 시간, 시간 = 거리 ÷ 속력, 이익 = 판 값 - 원가", [m11_8_1, m11_8_2, m11_8_3, m11_8_4, m11_8_5, m11_8_6, m11_8_7]),
    ("좌표평면과 그래프", "(x좌표, y좌표) 순서 꼭! 그래프는 가로축·세로축이 뭔지 먼저 봐요.", [m11_9_1, m11_9_2, m11_9_3, m11_9_4, m11_9_5, m11_9_6]),
    ("정비례와 반비례", "정비례 y=ax (같이 늘어요), 반비례 xy=a (하나가 늘면 하나는 줄어요)", [m11_10_1, m11_10_2, m11_10_3, m11_10_4, m11_10_5, m11_10_6, m11_10_7, m11_10_8]),
]
