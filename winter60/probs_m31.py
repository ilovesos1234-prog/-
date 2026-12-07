# 중3-1 문장제 템플릿 (2022 개정): 제곱근과 실수, 근호 계산, 다항식의 곱셈·인수분해, 이차방정식, 이차함수
from common import *


# ---------------- 도우미 ----------------
def surd(n):
    """n = a²·b (b는 제곱인수 없음) → (a, b)"""
    a, b, k = 1, n, 2
    while k * k <= b:
        while b % (k * k) == 0:
            b //= k * k
            a *= k
        k += 1
    return a, b


def rs(c, n):
    """c√n 을 간단히 한 문자열 (c 정수)"""
    a, b = surd(n)
    k = c * a
    if b == 1:
        return str(k)
    if k == 1:
        return f"√{b}"
    if k == -1:
        return f"-√{b}"
    return f"{k}√{b}"


def sqfree(n):
    return surd(n)[0] == 1


def issq(n):
    return n >= 0 and int(n ** 0.5 + 0.5) ** 2 == n


def lin(a, b, v="x"):
    """ax+b 표기"""
    if a == 0:
        return str(b)
    s = v if a == 1 else ("-" + v if a == -1 else f"{a}{v}")
    if b > 0:
        s += f"+{b}"
    elif b < 0:
        s += f"-{-b}"
    return s


def poly(a, b, c, v="x"):
    """ax²+bx+c 표기"""
    out = ""
    for co, p in ((a, f"{v}²"), (b, v), (c, "")):
        if co == 0:
            continue
        sgn = "-" if co < 0 else ("+" if out else "")
        m = abs(co)
        body = (p if m == 1 and p else f"{m}{p}")
        out += sgn + body
    return out or "0"


def par(v, a):
    """(x-a) 표기"""
    if a == 0:
        return v
    return f"({v}-{a})" if a > 0 else f"({v}+{-a})"


def vform(a, p, q, v="x"):
    """y=a(x-p)²+q"""
    sq = par(v, p) + "²" if p != 0 else f"{v}²"
    if isinstance(a, Fraction) and a.denominator != 1:
        head = f"{'-' if a < 0 else ''}{abs(a.numerator)}/{a.denominator}"
        if p == 0:
            head += ""
    else:
        a = int(a)
        head = "" if a == 1 else ("-" if a == -1 else str(a))
    s = f"y={head}{sq}"
    if q > 0:
        s += f"+{q}"
    elif q < 0:
        s += f"-{-q}"
    return s


def pf(n):
    """소인수분해 표기 2²×3×5"""
    out, k = [], 2
    while k * k <= n:
        e = 0
        while n % k == 0:
            n //= k
            e += 1
        if e:
            out.append(f"{k}²" if e == 2 else (f"{k}^{e}" if e > 2 else str(k)))
        k += 1
    if n > 1:
        out.append(str(n))
    return "×".join(out)


def rect_svg(w_lab, h_lab, square=False):
    """긴 글자도 잘리지 않는 직사각형 그림 (common.rect_svg 대신)"""
    W, H = 150, 72
    rw, rh = (48, 48) if square else (76, 42)
    x, y = 18, 8
    return (f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:36mm">'
            f'<rect x="{x}" y="{y}" width="{rw}" height="{rh}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<text x="{x+rw/2}" y="{y+rh+11}" font-size="8" text-anchor="middle" fill="#222">{w_lab}</text>'
            f'<text x="{x+rw+3}" y="{y+rh/2+3}" font-size="8" fill="#222">{h_lab}</text></svg>')


def numline_svg(a, p, q, right):
    """모눈 위 정사각형과 수직선. A=a, 변 벡터 (p,q). P = a ± √(p²+q²)"""
    u = 11
    xs = list(range(a - 4, a + 5))
    W, H = u * (len(xs) + 1), 70
    X = lambda t: u * (t - xs[0] + 1)
    Y = lambda t: 56 - u * t
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:40mm">']
    for t in xs:
        s.append(f'<line x1="{X(t)}" y1="{Y(0)}" x2="{X(t)}" y2="{Y(4.5):.0f}" stroke="#e3e3e3" stroke-width="0.5"/>')
        s.append(f'<text x="{X(t)}" y="{Y(0)+9}" font-size="6" text-anchor="middle">{t}</text>')
    for k in range(1, 5):
        s.append(f'<line x1="{X(xs[0])}" y1="{Y(k)}" x2="{X(xs[-1])}" y2="{Y(k)}" stroke="#e3e3e3" stroke-width="0.5"/>')
    s.append(f'<line x1="{X(xs[0])-6}" y1="{Y(0)}" x2="{X(xs[-1])+6}" y2="{Y(0)}" stroke="{CHAR}" stroke-width="0.9"/>')
    pts = [(a, 0), (a + p, q), (a + p - q, q + p), (a - q, p)]
    s.append('<polygon points="' + " ".join(f"{X(x)},{Y(y)}" for x, y in pts) +
             f'" fill="{LIGHT}" fill-opacity="0.7" stroke="{DEEP}" stroke-width="1.2"/>')
    R = u * (p * p + q * q) ** 0.5
    if right:
        ex = X(a) + R
        s.append(f'<path d="M{X(a+p)},{Y(q)} A{R:.1f},{R:.1f} 0 0 1 {ex:.1f},{Y(0)}" fill="none" stroke="{RED}" stroke-dasharray="2,1.5" stroke-width="0.9"/>')
    else:
        ex = X(a) - R
        s.append(f'<path d="M{X(a-q)},{Y(p)} A{R:.1f},{R:.1f} 0 0 0 {ex:.1f},{Y(0)}" fill="none" stroke="{RED}" stroke-dasharray="2,1.5" stroke-width="0.9"/>')
    s.append(f'<circle cx="{ex:.1f}" cy="{Y(0)}" r="1.6" fill="{RED}"/><text x="{ex:.1f}" y="{Y(0)-3}" font-size="7" fill="{RED}" text-anchor="middle">P</text>')
    s.append(f'<text x="{X(a)-2}" y="{Y(0)-2}" font-size="6.5" text-anchor="end">A</text>')
    lab = [("B", pts[1]), ("C", pts[2]), ("D", pts[3])]
    for nmx, (x, y) in lab:
        s.append(f'<text x="{X(x)+2}" y="{Y(y)-1}" font-size="6.5">{nmx}</text>')
    s.append("</svg>")
    return "".join(s)


def parab_svg(a, p, q, d):
    """y=a(x-p)²+q 그래프, 꼭짓점과 (p+d, ...) 점 표시"""
    W, H = 120, 100
    xs = [p - 3 + i * 0.25 for i in range(25)]
    ys = [a * (x - p) ** 2 + q for x in xs]
    ymin, ymax = min(ys + [0]), max(ys + [0])
    xmin, xmax = min(xs + [0]) - 0.5, max(xs + [0]) + 0.5
    sx = 100 / (xmax - xmin)
    sy = 80 / (ymax - ymin + 1)
    X = lambda x: 10 + (x - xmin) * sx
    Y = lambda y: 90 - (y - ymin + 0.5) * sy
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:34mm">']
    s.append(f'<line x1="6" y1="{Y(0):.1f}" x2="114" y2="{Y(0):.1f}" stroke="{CHAR}" stroke-width="0.7"/>')
    s.append(f'<line x1="{X(0):.1f}" y1="4" x2="{X(0):.1f}" y2="96" stroke="{CHAR}" stroke-width="0.7"/>')
    s.append(f'<text x="114" y="{Y(0)-2:.1f}" font-size="6" text-anchor="end">x</text><text x="{X(0)+2:.1f}" y="8" font-size="6">y</text>')
    s.append(f'<text x="{X(0)-2:.1f}" y="{Y(0)+7:.1f}" font-size="6" text-anchor="end">O</text>')
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in zip(xs, ys) if -2 <= Y(y) <= 102)
    s.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="1.4"/>')
    for (x, y) in ((p, q), (p + d, a * d * d + q)):
        s.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="1.7" fill="{RED}"/>')
        dy = 9 if a < 0 and (x, y) != (p, q) else -4
        if (x, y) == (p, q):
            dy = -4 if a < 0 else 9
        s.append(f'<text x="{X(x)+3:.1f}" y="{Y(y)+dy:.1f}" font-size="6.5" fill="{RED}">({x}, {y})</text>')
    s.append("</svg>")
    return "".join(s)


def cross_svg(W_, H_):
    """직사각형 땅에 십자 모양 길"""
    return (f'<svg viewBox="0 0 110 74" class="fig" style="width:30mm">'
            f'<rect x="15" y="6" width="80" height="52" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<rect x="50" y="6" width="9" height="52" fill="#fff" stroke="{DEEP}" stroke-width="0.6"/>'
            f'<rect x="15" y="27" width="80" height="9" fill="#fff" stroke="{DEEP}" stroke-width="0.6"/>'
            f'<text x="55" y="68" font-size="7.5" text-anchor="middle">{W_}m</text>'
            f'<text x="98" y="35" font-size="7.5">{H_}m</text>'
            f'<text x="54.5" y="16" font-size="6" text-anchor="middle" fill="{RED}">x</text></svg>')


# ---------- Part 1 제곱근의 뜻 ----------
def m31_1_1(r):
    k = r.randint(3, 20)
    obj, u = r.choice([("텃밭", "m"), ("타일", "cm"), ("사진", "cm"), ("방석", "cm"), ("잔디밭", "m"), ("손수건", "cm")])
    S = k * k
    return P(f"넓이가 {S}{u}²인 정사각형 모양의 {J(obj,'이가')} 있습니다. 이 {obj}의 한 변의 길이는 몇 {u}일까요?",
             f"x²={S}, x>0", f"{k}{u}", "넓이→한 변", rect_svg(f"x {u}", f"x {u}", True), f"한 변 x {u}")


def m31_1_2(r):
    while True:
        A, B = r.randint(2, 30), r.randint(2, 30)
        if A != B and not issq(A + B) and sqfree(A + B):
            break
    obj = r.choice(["색종이", "타일", "꽃밭", "유리판"])
    u = "m" if obj == "꽃밭" else "cm"
    return P(f"넓이가 각각 {A}{u}², {B}{u}²인 정사각형 모양의 {obj} 두 개가 있습니다. 두 넓이의 합과 넓이가 같은 정사각형의 한 변의 길이를 근호를 사용하여 나타내세요.",
             f"x²={A}+{B}={A+B}, x>0", f"√{A+B}{u}", "제곱근 표현", None, f"한 변 x {u}")


def m31_1_3(r):
    while True:
        s, m = r.choice([2, 3, 5, 6, 7, 10, 11, 14, 15]), r.randint(2, 6)
        a = s * m * m
        if a <= 300:
            break
    if r.random() < 0.5:
        q = f"넓이가 ({a}×x)cm²인 정사각형의 한 변의 길이가 자연수가 되게 하려고 합니다. 가장 작은 자연수 x와 그때 한 변의 길이를 구하세요."
        ans = f"x={s}, 한 변 {m*s}cm"
    else:
        q = f"√({a}x)가 자연수가 되도록 하는 자연수 x 중에서 가장 작은 수를 구하세요. ({J(a,'을를')} 소인수분해해 보세요.)"
        ans = f"{s}"
    return P(q, f"{a}={pf(a)}, {a}×{s}={a*s}={m*s}²", ans, "자연수 만들기", None, "곱하는 자연수 x")


def m31_1_4(r):
    while True:
        Nn = r.randint(20, 150)
        if not issq(Nn):
            break
    k = int(Nn ** 0.5)
    if r.random() < 0.5:
        x = Nn - k * k
        return P(f"√({Nn}-x)가 자연수가 되도록 하는 자연수 x 중에서 가장 작은 수를 구하세요.",
                 f"{Nn}-x={k*k}", f"{x}", "자연수 만들기", None, "빼는 자연수 x")
    x = (k + 1) ** 2 - Nn
    return P(f"√({Nn}+x)가 자연수가 되도록 하는 자연수 x 중에서 가장 작은 수를 구하세요.",
             f"{Nn}+x={(k+1)**2}", f"{x}", "자연수 만들기", None, "더하는 자연수 x")


def m31_1_5(r):
    obj = r.choice(["피자", "꽃밭", "시계", "연못", "접시"])
    u = "m" if obj in ("꽃밭", "연못") else "cm"
    if r.random() < 0.5:
        k = r.randint(2, 15)
        return P(f"원 모양의 {obj}의 넓이가 {k*k}π{u}²입니다. 이 {obj}의 반지름의 길이는 몇 {u}일까요?",
                 f"πx²={k*k}π, x²={k*k}", f"{k}{u}", "넓이→반지름", None, f"반지름 x {u}")
    a, b, c = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17)])
    return P(f"넓이가 각각 {a*a}π{u}², {b*b}π{u}²인 원 모양의 {obj} 두 개의 넓이의 합과 넓이가 같은 원의 반지름의 길이를 구하세요.",
             f"x²={a*a}+{b*b}={c*c}", f"{c}{u}", "넓이→반지름", None, f"반지름 x {u}")


def m31_1_6(r):
    ks = r.sample(range(3, 16), 3)
    obj = r.choice(["타일", "색종이", "쿠션"])
    if r.random() < 0.5:
        return P(f"표는 정사각형 모양의 {obj} A, B, C의 넓이입니다. 세 {obj}의 한 변의 길이의 합은 몇 cm일까요?",
                 "+".join(f"√{k*k}" for k in ks) + "=" + "+".join(map(str, ks)) + f"={sum(ks)}", f"{sum(ks)}cm", "제곱근(표)",
                 table_rows_html([[obj, "A", "B", "C"], ["넓이(cm²)"] + [k * k for k in ks]]))
    i = r.randint(0, 2)
    return P(f"표는 정사각형 모양의 {obj} A, B, C의 넓이입니다. 한 변의 길이가 가장 긴 {obj}의 둘레는 몇 cm일까요?",
             f"√{max(ks)**2}={max(ks)}, 4×{max(ks)}={4*max(ks)}", f"{4*max(ks)}cm", "제곱근(표)",
             table_rows_html([[obj, "A", "B", "C"], ["넓이(cm²)"] + [k * k for k in ks]]))


def m31_1_7(r):
    k = r.randint(2, 15)
    who = nm(r)
    s = r.choice([f"{J(who,'이가')} 생각한 수를 제곱했더니 {J(k*k,'이가')} 되었습니다. 생각한 수가 될 수 있는 것을 모두 구하세요.",
                  f"어떤 수를 제곱하면 {J(k*k,'이가')} 됩니다. 어떤 수, 즉 {k*k}의 제곱근을 모두 구하세요."])
    return P(s, f"x²={k*k}", f"{k}, -{k}", "제곱근", None, "어떤 수 x")


# ---------- Part 2 제곱근의 대소와 무리수 ----------
def m31_2_1(r):
    while True:
        n = r.randint(5, 200)
        if not issq(n):
            break
    k = int(n ** 0.5)
    obj = r.choice(["꽃밭", "운동장", "텃밭", "주차장", "마당"])
    return P(f"넓이가 {n}m²인 정사각형 모양의 {J(obj,'이가')} 있습니다. 이 {obj}의 한 변의 길이는 몇 m와 몇 m 사이에 있는지 연속하는 두 자연수로 답하세요.",
             f"{k}²={k*k}, {k+1}²={(k+1)**2} → √{k*k}<√{n}<√{(k+1)**2}", f"{k}m와 {k+1}m 사이", "제곱근의 대소", None, "한 변 x m")


def m31_2_2(r):
    p, q = r.choice([(1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2)])
    a = r.randint(-3, 3)
    right = r.random() < 0.5
    n = p * p + q * q
    side = "오른쪽" if right else "왼쪽"
    ans = (f"{a}+√{n}" if a else f"√{n}") if right else (f"{a}-√{n}" if a else f"-√{n}")
    return P(f"그림은 모눈 한 칸이 1인 모눈 위에 정사각형 ABCD를 그린 것입니다. 점 A를 중심, AB를 반지름으로 하는 원이 수직선과 만나는 A의 {side} 점 P의 좌표를 구하세요.",
             f"AB²={p}²+{q}²={n}, AB=√{n}", ans, "수직선과 무리수", numline_svg(a, p, q, right), None)


def m31_2_3(r):
    a = r.randint(1, 6)
    b = a + r.randint(1, 3)
    if r.random() < 0.5:
        c = (b * b) - (a * a) - 1
        return P(f"√x가 {a}보다 크고 {b}보다 작게 되도록 하는 자연수 x는 모두 몇 개일까요?",
                 f"{a}²<x<{b}² → {a*a}<x<{b*b}", f"{c}개", "제곱근의 대소", None, "자연수 x")
    c = (b * b) - (a * a) + 1
    obj = r.choice(["화단", "텃밭", "놀이터"])
    return P(f"넓이가 x m²(x는 자연수)인 정사각형 모양의 {J(obj,'을를')} 만들려고 합니다. 한 변의 길이가 {a}m 이상 {b}m 이하가 되는 x는 모두 몇 개일까요?",
             f"{a}≤√x≤{b} → {a*a}≤x≤{b*b}", f"{c}개", "제곱근의 대소", None, "넓이 x m²")


def m31_2_4(r):
    while True:
        k = r.randint(3, 9)
        a, b = r.sample(range(max(2, (k - 2) ** 2), (k + 2) ** 2), 2)
        if a != k * k and b != k * k and not issq(a) and not issq(b):
            break
    ns = nm(r, 3)
    vals = [(a, f"√{a}m"), (k * k, f"{k}m"), (b, f"√{b}m")]
    r.shuffle(vals)
    obj = r.choice(["리본", "끈", "철사"])
    big = ns[max(range(3), key=lambda i: vals[i][0])]
    small = ns[min(range(3), key=lambda i: vals[i][0])]
    return P(f"{ns[0]}, {ns[1]}, {ns[2]}의 {obj} 길이는 각각 {vals[0][1]}, {vals[1][1]}, {vals[2][1]}입니다. {J(obj,'이가')} 가장 긴 사람과 가장 짧은 사람을 구하세요.",
             f"{k}=√{k*k} → √{a}, √{k*k}, √{b} 비교", f"가장 긴 사람 {big}, 가장 짧은 사람 {small}", "제곱근의 대소", None, None)


def m31_2_5(r):
    t = r.randint(2, 4)
    irr_pool = ["π"] + [f"√{n}" for n in (2, 3, 5, 7, 10, 11)] + [f"-√{n}" for n in (2, 3, 6)] + ["√2+1", "3-√5"]
    rat_pool = [f"√{k}" for k in (4, 9, 16, 25, 36)] + ["-√9", "0.5", "-3", "1/3", "0", "2.7", "-√4", "√0.04"]
    cards = r.sample(irr_pool, t) + r.sample(rat_pool, 6 - t)
    r.shuffle(cards)
    irr = [c for c in cards if c in irr_pool]
    return P("다음 6장의 카드 중 무리수가 적힌 카드는 몇 장일까요? (근호 안이 제곱수이면 근호를 없앨 수 있어요.)",
             "무리수: " + " ".join(irr), f"{t}장", "무리수 찾기",
             table_rows_html([["카드"] + cards]), None)


def m31_2_6(r):
    base = r.randint(2, 9)
    st = r.randint(0, 5)
    xs = [Decimal(base) + Decimal(st + i) / 10 for i in range(5)]
    vals = [x.sqrt().quantize(Decimal("0.001")) for x in xs]
    i, j = sorted(r.sample(range(5), 2))
    obj = r.choice(["정사각형 모양 카드", "정사각형 모양 손수건", "정사각형 모양 타일"])
    unit = "cm"
    if r.random() < 0.5:
        return P(f"넓이가 {D(xs[i])}{unit}²인 {obj}의 한 변의 길이를 아래 제곱근표를 이용하여 구하세요.",
                 f"x²={D(xs[i])}, x=√{D(xs[i])}", f"{vals[i]}{unit}", "제곱근표",
                 table_rows_html([["수"] + [D(x) for x in xs], ["√"] + [str(v) for v in vals]]), f"한 변 x {unit}")
    d = vals[j] - vals[i]
    return P(f"제곱근표를 이용하여 √{D(xs[j])}-√{D(xs[i])}의 값을 구하세요.",
             f"{vals[j]}-{vals[i]}", f"{D(d)}", "제곱근표",
             table_rows_html([["수"] + [D(x) for x in xs], ["√"] + [str(v) for v in vals]]), None)


# ---------- Part 3 근호를 포함한 식의 계산 ----------
def m31_3_1(r):
    while True:
        a, b = r.randint(2, 6), r.choice([2, 3, 5, 6, 7])
        if a * a * b <= 200:
            break
    S = a * a * b
    obj, u = r.choice([("꽃밭", "m"), ("액자", "cm"), ("마당", "m"), ("손수건", "cm")])
    if r.random() < 0.5:
        return P(f"넓이가 {S}{u}²인 정사각형 모양의 {obj}의 한 변의 길이를 a√b 꼴로 나타내세요. (b는 가장 작은 자연수)",
                 f"x²={S}, x=√{S}=√({a*a}×{b})", f"{rs(a,b)}{u}", "근호 간단히", None, f"한 변 x {u}")
    return P(f"넓이가 {S}{u}²인 정사각형 모양의 {obj} 둘레에 끈을 한 바퀴 두르려고 합니다. 필요한 끈의 길이를 a√b 꼴로 나타내세요.",
             f"√{S}={rs(a,b)}, 4×{rs(a,b)}", f"{rs(4*a,b)}{u}", "근호 간단히", None, f"한 변 x {u}")


def m31_3_2(r):
    while True:
        m, n = r.randint(2, 30), r.randint(2, 30)
        if m != n and not issq(m) and not issq(n) and surd(m * n)[0] > 1 and surd(m * n)[1] <= 30:
            break
    obj = r.choice(["카드", "사진", "게시판", "타일"])
    return P(f"가로의 길이가 √{m}cm, 세로의 길이가 √{n}cm인 직사각형 모양의 {obj}의 넓이를 a√b 꼴(또는 자연수)로 나타내세요.",
             f"√{m}×√{n}=√{m*n}", f"{rs(1,m*n)}cm²", "근호의 곱셈", rect_svg(f"√{m}cm", f"√{n}cm"), None)


def m31_3_3(r):
    if r.random() < 0.4:
        k = r.randint(2, 12)
        obj = r.choice(["정사각형 모양의 종이", "정사각형 모양의 땅", "정사각형 모양의 창문"])
        return P(f"한 변의 길이가 {k}cm인 {obj}에 대각선을 그었습니다. 대각선의 길이를 구하세요.",
                 f"x²={k}²+{k}²={2*k*k}", f"{rs(k,2)}cm", "대각선의 길이", rect_svg(f"{k}cm", f"{k}cm", True), "대각선 x cm")
    while True:
        a, b = r.randint(2, 12), r.randint(2, 12)
        if a != b and not issq(a * a + b * b) and surd(a * a + b * b)[0] > 1:
            break
    obj = r.choice(["휴대폰 화면", "직사각형 모양 액자", "직사각형 모양 책상", "직사각형 모양 화단"])
    return P(f"가로가 {a}cm, 세로가 {b}cm인 {obj}의 대각선의 길이를 a√b 꼴로 나타내세요.",
             f"x²={a}²+{b}²={a*a+b*b}", f"{rs(1,a*a+b*b)}cm", "대각선의 길이", rect_svg(f"{a}cm", f"{b}cm"), "대각선 x cm")


def m31_3_4(r):
    b = r.choice([2, 3, 5, 6, 7])
    a, c = r.sample(range(1, 6), 2)
    A, C = a * a * b, c * c * b
    obj = r.choice(["색종이", "타일", "정사각형 모양 화단"])
    if r.random() < 0.5:
        return P(f"넓이가 {A}cm², {C}cm²인 정사각형 모양의 {obj} 두 개를 옆으로 나란히 붙였습니다. 전체 가로의 길이를 a√b 꼴로 나타내세요.",
                 f"√{A}+√{C}={rs(a,b)}+{rs(c,b)}", f"{rs(a+c,b)}cm", "근호의 덧셈", None, None)
    big, small = max(a, c), min(a, c)
    return P(f"넓이가 {big*big*b}cm²인 정사각형과 {small*small*b}cm²인 정사각형이 있습니다. 두 정사각형의 한 변의 길이의 차를 a√b 꼴로 나타내세요.",
             f"√{big*big*b}-√{small*small*b}={rs(big,b)}-{rs(small,b)}", f"{rs(big-small,b)}cm", "근호의 뺄셈", None, None)


def m31_3_5(r):
    m = r.choice([2, 3, 5, 6, 7])
    c = r.randint(2, 8)
    k = c * m
    obj = r.choice(["직사각형 모양 텃밭", "직사각형 모양 현수막", "직사각형 모양 거울"])
    u = "m" if "텃밭" in obj or "현수막" in obj else "cm"
    return P(f"넓이가 {k}{u}²인 {obj}의 가로의 길이가 √{m}{u}입니다. 세로의 길이를 분모를 유리화하여 a√b 꼴로 나타내세요.",
             f"√{m}×x={k}, x={k}/√{m}={k}√{m}/{m}", f"{rs(c,m)}{u}", "분모의 유리화", rect_svg(f"√{m}{u}", f"x {u}"), f"세로 x {u}")


def m31_3_6(r):
    a, s = r.choice([(2, Decimal("1.414")), (3, Decimal("1.732")), (5, Decimal("2.236"))])
    k = r.choice([2, 3, 4, 5, 10, 20, 100])
    n = k * k * a
    v = s * k
    obj = r.choice(["정사각형 모양의 땅", "정사각형 모양의 운동장", "정사각형 모양의 수영장"])
    return P(f"넓이가 {N(n)}m²인 {obj}의 한 변의 길이를 √{a}={s}로 계산하여 구하세요.",
             f"√{n}={rs(1,n)}={k}×{s}", f"{D(v)}m", "근삿값", None, f"한 변 x m")


def m31_3_7(r):
    b = r.choice([2, 3, 5, 6])
    p, q = r.sample(range(1, 6), 2)
    obj = r.choice(["직사각형 모양 액자", "직사각형 모양 게시판", "직사각형 모양 화단"])
    return P(f"가로가 √{p*p*b}cm, 세로가 √{q*q*b}cm인 {obj}의 둘레의 길이를 a√b 꼴로 나타내세요.",
             f"2×({rs(p,b)}+{rs(q,b)})", f"{rs(2*(p+q),b)}cm", "근호의 덧셈", rect_svg(f"√{p*p*b}cm", f"√{q*q*b}cm"), None)


# ---------- Part 4 다항식의 곱셈 ----------
def m31_4_1(r):
    a = r.randint(1, 9)
    obj = r.choice(["정사각형 모양 꽃밭", "정사각형 모양 텃밭", "정사각형 모양 사진"])
    u = "cm" if "사진" in obj else "m"
    if r.random() < 0.5:
        return P(f"한 변의 길이가 x {u}인 {obj}의 가로와 세로를 모두 {a}{u}씩 늘렸습니다. 늘린 {obj}의 넓이를 x의 식으로 나타내세요.",
                 f"(x+{a})²={poly(1,2*a,a*a)}", f"({poly(1,2*a,a*a)}){u}²", "곱셈 공식", rect_svg(f"(x+{a}){u}", f"(x+{a}){u}", True), f"처음 한 변 x {u}")
    return P(f"한 변의 길이가 x {u}인 {obj}의 가로와 세로를 모두 {a}{u}씩 줄였습니다. 줄인 {obj}의 넓이를 x의 식으로 나타내세요. (x>{a})",
             f"(x-{a})²={poly(1,-2*a,a*a)}", f"({poly(1,-2*a,a*a)}){u}²", "곱셈 공식", rect_svg(f"(x-{a}){u}", f"(x-{a}){u}", True), f"처음 한 변 x {u}")


def m31_4_2(r):
    while True:
        a, b = r.randint(1, 9), r.randint(1, 9)
        if a != b:
            break
    obj = r.choice(["정사각형 모양 종이", "정사각형 모양 땅", "정사각형 모양 텃밭"])
    return P(f"한 변의 길이가 x m인 {obj}의 가로는 {a}m 늘리고, 세로는 {b}m 줄여서 직사각형을 만들었습니다. 이 직사각형의 넓이를 x의 식으로 나타내세요.",
             f"(x+{a})(x-{b})={poly(1,a-b,-a*b)}", f"({poly(1,a-b,-a*b)})m²", "곱셈 공식", rect_svg(f"(x+{a})m", f"(x-{b})m"), "처음 한 변 x m")


def m31_4_3(r):
    base = r.choice([100, 100, 50, 200, 1000])
    a = r.randint(1, 9)
    t = r.randint(0, 2)
    if t == 0:
        n = base + a
        return P(f"한 변의 길이가 {n}m인 정사각형 모양의 땅이 있습니다. 곱셈 공식을 이용하여 이 땅의 넓이를 구하세요.",
                 f"({base}+{a})²={base}²+2×{base}×{a}+{a}²", f"{N(n*n)}m²", "수의 계산", None, None)
    if t == 1:
        n = base - a
        return P(f"한 변의 길이가 {n}cm인 정사각형 모양의 판이 있습니다. 곱셈 공식을 이용하여 이 판의 넓이를 구하세요.",
                 f"({base}-{a})²={base}²-2×{base}×{a}+{a}²", f"{N(n*n)}cm²", "수의 계산", None, None)
    return P(f"가로가 {base+a}m, 세로가 {base-a}m인 직사각형 모양의 주차장이 있습니다. 곱셈 공식을 이용하여 넓이를 구하세요.",
             f"({base}+{a})({base}-{a})={base}²-{a}²", f"{N((base+a)*(base-a))}m²", "수의 계산", rect_svg(f"{base+a}m", f"{base-a}m"), None)


def m31_4_4(r):
    a = r.randint(1, 9)
    who = nm(r)
    return P(f"{J(who,'은는')} 한 변이 x cm인 정사각형의 가로를 {a}cm 늘리고 세로를 {a}cm 줄여 직사각형을 만들었습니다. 처음 정사각형보다 넓이가 몇 cm² 줄었을까요? (x>{a})",
             f"(x+{a})(x-{a})=x²-{a*a}", f"{a*a}cm²", "넓이의 변화", rect_svg(f"(x+{a})cm", f"(x-{a})cm"), "처음 한 변 x cm")


def m31_4_5(r):
    a = r.randint(1, 4)
    obj = r.choice(["연못", "수영장", "꽃밭", "분수대"])
    return P(f"한 변의 길이가 x m인 정사각형 모양의 {obj} 둘레에 폭이 {a}m인 길을 만들었습니다. 길의 넓이를 x의 식으로 나타내세요.",
             f"(x+{2*a})²-x²={poly(0,4*a,4*a*a)}", f"({poly(0,4*a,4*a*a)})m²", "길의 넓이", None, f"{obj} 한 변 x m")


def m31_4_6(r):
    p, q, s_, t = r.randint(1, 3), r.randint(1, 6), r.randint(1, 3), r.randint(1, 6)
    if p == 1 and s_ == 1:
        p = 2
    k = r.randint(2, 5)
    A, B, C = p * s_, p * t + q * s_, q * t
    obj = r.choice(["직사각형 모양 포스터", "직사각형 모양 상자 뚜껑", "직사각형 모양 화단"])
    return P(f"가로가 ({lin(p,q)})cm, 세로가 ({lin(s_,t)})cm인 {obj}의 넓이를 x의 식으로 나타내고, x={k}일 때의 넓이를 구하세요.",
             f"({lin(p,q)})({lin(s_,t)})={poly(A,B,C)}", f"({poly(A,B,C)})cm², {A*k*k+B*k+C}cm²", "다항식의 곱셈",
             rect_svg(f"({lin(p,q)})cm", f"({lin(s_,t)})cm"), None)


# ---------- Part 5 인수분해 ----------
def m31_5_1(r):
    while True:
        a, b = r.randint(1, 9), r.randint(1, 9)
        if a != b:
            break
    obj = r.choice(["직사각형 모양 텃밭", "직사각형 모양 현수막", "직사각형 모양 운동장"])
    return P(f"넓이가 ({poly(1,a+b,a*b)})m²인 {obj}의 세로의 길이가 (x+{a})m입니다. 가로의 길이를 x의 식으로 나타내세요.",
             f"{poly(1,a+b,a*b)}=(x+{a})(x+{b})", f"(x+{b})m", "인수분해", rect_svg("? m", f"(x+{a})m"), None)


def m31_5_2(r):
    a = r.randint(1, 9)
    sg = r.choice([1, -1])
    obj = r.choice(["정사각형 모양 꽃밭", "정사각형 모양 액자", "정사각형 모양 매트"])
    sd = f"x+{a}" if sg > 0 else f"x-{a}"
    pe = f"4x+{4*a}" if sg > 0 else f"4x-{4*a}"
    return P(f"넓이가 ({poly(1,2*a*sg,a*a)})cm²인 {J(obj,'이가')} 있습니다. 한 변의 길이와 둘레의 길이를 x의 식으로 나타내세요." + (f" (x>{a})" if sg < 0 else ""),
             f"{poly(1,2*a*sg,a*a)}=({sd})²", f"한 변 ({sd})cm, 둘레 ({pe})cm", "완전제곱식", None, None)


def m31_5_3(r):
    while True:
        a, b = r.randint(21, 99), r.randint(11, 98)
        if a > b and (a + b) % 10 == 0:
            break
    obj = r.choice(["정사각형 모양 땅", "정사각형 모양 공원", "정사각형 모양 광장"])
    return P(f"한 변의 길이가 {a}m인 {J(obj,'과와')} {b}m인 {J(obj,'이가')} 있습니다. 인수분해 공식을 이용하여 두 넓이의 차를 구하세요.",
             f"{a}²-{b}²=({a}+{b})({a}-{b})={a+b}×{a-b}", f"{N((a+b)*(a-b))}m²", "수의 계산", None, None)


def m31_5_4(r):
    while True:
        a, b = r.randint(11, 98), r.randint(1, 9)
        sg = r.choice([1, -1])
        n = a + sg * b
        if n % 10 == 0:
            break
    if sg > 0:
        e = f"{a}²+2×{a}×{b}+{b}²"
    else:
        e = f"{a}²-2×{a}×{b}+{b}²"
    return P(f"{J(nm(r),'은는')} 수학 퀴즈에서 {e}의 값을 구해야 합니다. 인수분해 공식을 이용하여 값을 구하세요.",
             f"{e}=({a}{'+' if sg>0 else '-'}{b})²={n}²", f"{N(n*n)}", "수의 계산", None, None)


def m31_5_5(r):
    if r.random() < 0.5:
        a = r.randint(1, 9)
        return P(f"넓이가 (x²-{a*a})cm²인 직사각형 모양의 카드가 있습니다. 가로가 (x+{a})cm일 때, 세로의 길이와 둘레의 길이를 x의 식으로 나타내세요. (x>{a})",
                 f"x²-{a*a}=(x+{a})(x-{a})", f"세로 (x-{a})cm, 둘레 4x cm", "인수분해", rect_svg(f"(x+{a})cm", "?"), None)
    k, c = r.randint(2, 6), r.randint(1, 9)
    return P(f"넓이가 ({poly(k,k*c,0)})cm²인 직사각형 모양의 종이가 있습니다. 세로가 {k}x cm일 때, 가로의 길이를 x의 식으로 나타내세요.",
             f"{poly(k,k*c,0)}={k}x(x+{c})", f"(x+{c})cm", "공통인수", rect_svg("?", f"{k}x cm"), None)


def m31_5_6(r):
    while True:
        a, b = r.randint(1, 9), r.randint(1, 9)
        if a < b:
            break
    obj = r.choice(["직사각형 모양 꽃밭", "직사각형 모양 수영장", "직사각형 모양 놀이터"])
    return P(f"넓이가 ({poly(1,a+b,a*b)})m²인 {obj}의 가로, 세로의 길이는 x에 자연수를 더한 꼴입니다. 둘레의 길이를 x의 식으로 나타내세요.",
             f"{poly(1,a+b,a*b)}=(x+{a})(x+{b}) → 2{{(x+{a})+(x+{b})}}", f"(4x+{2*(a+b)})m", "인수분해", None, None)


# ---------- Part 6 이차방정식의 풀이 ----------
def m31_6_1(r):
    while True:
        x1, x2 = r.randint(3, 15), -r.randint(1, 10)
        k, c = x1 + x2, -x1 * x2
        if k >= 1:
            break
    kk = "" if k == 1 else str(k)
    who = nm(r)
    tm = f"그 수의 {k}배보다" if k > 1 else "그 수보다"
    return P(f"{J(who,'이가')} 생각한 자연수를 제곱한 수는 {tm} {c}만큼 큽니다. 생각한 자연수를 구하세요.",
             f"x²={lin(k,c)}", f"{x1}", "어떤 수", None, "생각한 수 x")


def m31_6_2(r):
    n = r.randint(5, 40)
    if r.random() < 0.5:
        return P(f"연속하는 두 자연수의 곱이 {n*(n+1)}입니다. 두 자연수를 구하세요.",
                 f"x(x+1)={n*(n+1)}", f"{n}, {n+1}", "연속하는 수", None, "작은 수 x")
    n = r.randint(10, 60)
    return P(f"{J(nm(r),'이가')} 책을 펼쳤더니 펼쳐진 두 쪽의 쪽수의 곱이 {N(n*(n+1))}이었습니다. 두 쪽의 쪽수를 구하세요.",
             f"x(x+1)={n*(n+1)}", f"{n}쪽, {n+1}쪽", "연속하는 수", None, "작은 쪽수 x")


def m31_6_3(r):
    if r.random() < 0.5:
        n = r.randint(3, 15)
        S = n * n + (n + 1) ** 2
        return P(f"연속하는 두 자연수가 있습니다. 두 수의 제곱의 합이 {S}일 때, 두 자연수를 구하세요.",
                 f"x²+(x+1)²={S}", f"{n}, {n+1}", "연속하는 수", None, "작은 수 x")
    n = r.randrange(2, 40, 2)
    return P(f"연속하는 두 짝수가 있습니다. 두 짝수의 곱이 {n*(n+2)}일 때, 두 짝수를 구하세요.",
             f"x(x+2)={n*(n+2)}", f"{n}, {n+2}", "연속하는 수", None, "작은 짝수 x")


def m31_6_4(r):
    n = r.randint(4, 16)
    G = n * (n - 1) // 2
    sp_ = r.choice(["축구", "탁구", "배드민턴", "농구", "피구"])
    unit, who = ("팀", "팀") if sp_ in ("축구", "농구", "피구") else ("명", "선수")
    return P(f"{sp_} 대회에서 모든 {J(who,'이가')} 서로 한 번씩 경기를 하는 리그전을 했더니 경기 수가 모두 {G}경기였습니다. 참가한 {J(who,'은는')} 몇 {unit}일까요?",
             f"x(x-1)/2={G}", f"{n}{unit}", "경기 수", None, f"참가 수 x{unit}")


def m31_6_5(r):
    a, b = r.randint(1, 12), r.randint(2, 9)
    if r.random() < 0.5:
        return P(f"어떤 수에서 {J(a,'을를')} 뺀 다음 제곱했더니 {J(b*b,'이가')} 되었습니다. 어떤 수를 모두 구하세요.",
                 f"(x-{a})²={b*b}", f"{a-b}, {a+b}", "제곱근 이용", None, "어떤 수 x")
    return P(f"어떤 수에 {J(a,'을를')} 더한 다음 제곱했더니 {J(b*b,'이가')} 되었습니다. 어떤 수를 모두 구하세요.",
             f"(x+{a})²={b*b}", f"{-a-b}, {-a+b}", "제곱근 이용", None, "어떤 수 x")


def m31_6_6(r):
    while True:
        a, c = r.randint(1, 5), r.randint(2, 30)
        D_ = a * a + c
        if not issq(D_):
            break
    sq = rs(1, D_)
    if r.random() < 0.5:
        return P(f"어떤 양수를 제곱한 수는 그 수의 {2*a}배보다 {c}만큼 큽니다. 근의 공식을 이용하여 어떤 양수를 구하세요.",
                 f"x²={2*a}x+{c} → {poly(1,-2*a,-c)}=0", f"{a}+{sq}", "근의 공식", None, "어떤 양수 x")
    return P(f"가로가 세로보다 {2*a}cm 긴 직사각형의 넓이가 {c}cm²입니다. 근의 공식을 이용하여 세로의 길이를 구하세요.",
             f"x(x+{2*a})={c} → {poly(1,2*a,-c)}=0", f"({sq}-{a})cm", "근의 공식", None, "세로 x cm")


# ---------- Part 7 이차방정식의 활용 ----------
def m31_7_1(r):
    while True:
        W, H, x = r.randint(12, 30), r.randint(10, 24), r.randint(1, 4)
        if W != H:
            break
    A = (W - x) * (H - x)
    return P(f"가로 {W}m, 세로 {H}m인 직사각형 모양의 땅에 폭이 같은 길을 그림처럼 가로, 세로로 냈더니 남은 땅의 넓이가 {A}m²였습니다. 길의 폭은 몇 m일까요?",
             f"({W}-x)({H}-x)={A}", f"{x}m", "길 내기", cross_svg(W, H), "길의 폭 x m")


def m31_7_2(r):
    t1 = r.randint(1, 3)
    t2 = t1 + r.randint(1, 4)
    v = 5 * (t1 + t2)
    H = 5 * t1 * t2
    obj = r.choice(["공", "물 로켓", "배드민턴 셔틀콕", "축구공"])
    if r.random() < 0.6:
        return P(f"지면에서 똑바로 위로 쏘아 올린 {obj}의 t초 후 높이는 ({v}t-5t²)m입니다. 높이가 처음으로 {H}m가 되는 것은 몇 초 후일까요?",
                 f"{v}t-5t²={H} → {poly(1,-(t1+t2),t1*t2,'t')}=0", f"{t1}초 후", "공의 높이", None, "t초 후")
    return P(f"지면에서 똑바로 위로 쏘아 올린 {obj}의 t초 후 높이는 ({v}t-5t²)m입니다. {J(obj,'이가')} 다시 지면에 떨어지는 것은 몇 초 후일까요?",
             f"{v}t-5t²=0", f"{t1+t2}초 후", "공의 높이", None, "t초 후")


def m31_7_3(r):
    n = r.randint(5, 15)
    d = n * (n - 3) // 2
    s = r.choice(["모든 대각선을 그었더니", "모든 대각선에 끈을 연결했더니", "꼭짓점끼리 대각선으로 길을 모두 냈더니"])
    return P(f"n각형의 대각선의 개수는 n(n-3)/2개입니다. 어떤 다각형에서 {s} 대각선이 {d}개였습니다. 이 다각형은 몇 각형일까요?",
             f"n(n-3)/2={d}", f"{n}각형", "다각형 대각선", None, "n각형")


def m31_7_4(r):
    while True:
        a, b, x = r.randint(1, 8), r.randint(1, 6), r.randint(5, 20)
        if x > b and a != b:
            break
    A = (x + a) * (x - b)
    obj = r.choice(["정사각형 모양 꽃밭", "정사각형 모양 텃밭", "정사각형 모양 화단"])
    return P(f"{obj}의 가로를 {a}m 늘리고 세로를 {b}m 줄였더니 넓이가 {A}m²인 직사각형이 되었습니다. 처음 {obj}의 한 변의 길이를 구하세요.",
             f"(x+{a})(x-{b})={A}", f"{x}m", "넓이 활용", rect_svg(f"(x+{a})m", f"(x-{b})m"), "처음 한 변 x m")


def m31_7_5(r):
    a, s = r.randint(2, 5), r.randint(3, 10)
    V = a * s * s
    x = s + 2 * a
    return P(f"정사각형 모양 종이의 네 귀퉁이에서 한 변이 {a}cm인 정사각형을 잘라 내고 접어서 뚜껑 없는 상자를 만들었더니 부피가 {V}cm³였습니다. 처음 종이의 한 변의 길이는?",
             f"{a}(x-{2*a})²={V}", f"{x}cm", "상자 만들기", None, "종이 한 변 x cm")


def m31_7_6(r):
    x, k = r.randint(6, 20), r.randint(1, 5)
    if r.random() < 0.5:
        T = x * (x + k)
        return P(f"반 학생들에게 사탕을 나누어 주는데, 한 명에게 (학생 수보다 {k}개 많은) 개수만큼 주었더니 모두 {T}개가 필요했습니다. 학생은 몇 명일까요?",
                 f"x(x+{k})={T}", f"{x}명", "나누어 주기", None, "학생 수 x명")
    x = r.randint(k + 3, 20)
    T = x * (x - k)
    return P(f"모임 회원들이 각자 (회원 수보다 {k}개 적은) 개수만큼 카드를 만들었더니 모두 {T}장이 되었습니다. 회원은 몇 명일까요?",
             f"x(x-{k})={T}", f"{x}명", "나누어 주기", None, "회원 수 x명")


def m31_7_7(r):
    W, H, x = r.randint(10, 30), r.randint(8, 25), r.randint(1, 4)
    A = (W + 2 * x) * (H + 2 * x)
    obj = r.choice(["사진", "그림", "자수 작품"])
    return P(f"가로 {W}cm, 세로 {H}cm인 {obj} 둘레에 폭이 일정한 테두리를 둘렀더니 전체 넓이가 {A}cm²가 되었습니다. 테두리의 폭은 몇 cm일까요?",
             f"({W}+2x)({H}+2x)={A}", f"{x}cm", "넓이 활용", None, "테두리 폭 x cm")


# ---------- Part 8 이차함수와 그래프 ----------
def m31_8_1(r):
    a = r.choice([5, 5, 2, 3])
    t = r.randint(2, 8)
    if a == 5:
        ctx, vb = "높은 곳에서 물체를 떨어뜨릴 때, x초 동안 떨어진 거리를 y m라 하면 y=5x²입니다.", "떨어진"
    else:
        ctx, vb = f"비탈길에서 공을 굴릴 때, x초 동안 굴러간 거리를 y m라 하면 y={a}x²입니다.", "굴러간"
    if r.random() < 0.5:
        return P(f"{ctx} {vb} 거리가 {a*t*t}m가 되는 것은 몇 초 후일까요?",
                 f"{a}x²={a*t*t}", f"{t}초 후", "y=ax² 활용", None, "x초 후")
    return P(f"{ctx} {t}초 동안 {vb} 거리는 몇 m일까요?",
             f"y={a}×{t}²", f"{a*t*t}m", "y=ax² 활용", None, None)


def m31_8_2(r):
    a = r.choice([-1, -2, -3, 1, 2, 3])
    p, q = r.randint(-5, 5), r.randint(-6, 9)
    ctx = r.choice(["분수대의 물줄기 모양", "다리의 아치 모양", "공이 날아간 길", "그릇의 단면 모양"])
    return P(f"{J(ctx,'을를')} 좌표평면에 나타냈더니 이차함수 {vform(a,p,q)}의 그래프가 되었습니다. 이 그래프의 꼭짓점의 좌표와 축의 방정식을 구하세요.",
             f"{vform(a,p,q)} → 꼭짓점 ({p}, {q})", f"꼭짓점 ({p}, {q}), 축 x={p}", "꼭짓점과 축", None, None)


def m31_8_3(r):
    a = r.choice([-3, -2, -1, 1, 2, 3, 4])
    p, q = r.choice([i for i in range(-5, 6) if i]), r.choice([i for i in range(-6, 7) if i])
    dx = f"x축의 방향으로 {p}만큼"
    dy = f"y축의 방향으로 {q}만큼"
    return P(f"{J(nm(r),'은는')} y={'' if a==1 else ('-' if a==-1 else a)}x²의 그래프를 {dx}, {dy} 평행이동하였습니다. 평행이동한 그래프의 식과 꼭짓점의 좌표를 구하세요.",
             f"{vform(a,p,q)}", f"{vform(a,p,q)}, 꼭짓점 ({p}, {q})", "평행이동", None, None)


def m31_8_4(r):
    while True:
        a = r.choice([Fraction(1, 2), Fraction(1, 4), Fraction(-1, 2), Fraction(-1, 4), Fraction(2), Fraction(3), Fraction(-1), Fraction(-2), Fraction(1, 3)])
        k = r.randint(1, 6)
        m = a * k * k
        if m.denominator == 1:
            m = int(m)
            break
    ctx = r.choice(["위성 안테나의 단면", "다리 아치의 모양", "그릇의 단면", "던진 공이 지나간 길"])
    return P(f"{J(ctx,'을를')} 꼭짓점이 원점이 되게 좌표평면에 놓았더니 y=ax²의 그래프가 되었고, 점 ({k}, {m})을 지났습니다. a의 값을 구하세요.",
             f"{m}=a×{k}², a={Fp(a)}", F(a, mixed=False), "식 구하기", None, None)


def m31_8_5(r):
    a = r.choice([-2, -1, 1, 2])
    p, q = r.randint(-2, 3), r.randint(-3, 4)
    d = r.choice([1, 2]) * r.choice([1, -1])
    if p + d == 0:
        d = -d
    return P(f"그림은 꼭짓점이 ({p}, {q})인 이차함수의 그래프입니다. 이 그래프가 나타내는 식을 y=a(x-p)²+q 꼴로 구하세요.",
             f"y=a{par('x',p)}²+{q}에 ({p+d}, {a*d*d+q}) 대입 → a={a}" if q >= 0 else f"y=a{par('x',p)}²{q}에 ({p+d}, {a*d*d+q}) 대입 → a={a}",
             vform(a, p, q), "그래프와 식", parab_svg(a, p, q, d), None)


def m31_8_6(r):
    k = r.randint(2, 5)
    m = r.randint(5, 9)
    return P(f"세로가 x cm이고 가로가 세로의 {k}배인 직사각형의 넓이를 y cm²라 할 때, 표를 보고 y를 x의 식으로 나타낸 뒤 x={m}일 때의 넓이를 구하세요.",
             f"y={k}x×x={k}x², y={k}×{m}²", f"y={k}x², {k*m*m}cm²", "y=ax²(표)",
             table_rows_html([["x(cm)", 1, 2, 3, 4], ["y(cm²)", k, 4 * k, 9 * k, 16 * k]]), None)


# ---------- Part 9 이차함수 y=a(x-p)²+q 활용 ----------
def m31_9_1(r):
    while True:
        p, q = r.randint(1, 4), r.randrange(20, 101, 5)
        if q - 5 * p * p >= 0:
            break
    obj = r.choice(["공", "물 로켓", "불꽃", "돌멩이"])
    return P(f"위로 쏘아 올린 {obj}의 x초 후 지면으로부터의 높이를 y m라 하면 y=-5(x-{p})²+{q}입니다. 가장 높이 올라갔을 때의 높이와 그때까지 걸린 시간을 구하세요.",
             f"y=-5(x-{p})²+{q} → 꼭짓점 ({p}, {q})", f"{p}초 후, {q}m", "최대 높이", None, None)


def m31_9_2(r):
    while True:
        a, p, s = r.choice([1, 1, 2]), r.randint(1, 4), r.randint(2, 4)
        if s >= p and a * s * s <= 20:
            break
    q = a * s * s
    obj = r.choice(["분수대 물줄기", "호스로 뿌린 물줄기", "멀리 던진 공", "물총 물줄기"])
    return P(f"{J(obj,'이가')} 수평 거리 x m인 곳에서 높이가 y m일 때, y=-{a if a>1 else ''}(x-{p})²+{q}입니다. 가장 높은 높이와 바닥(y=0)에 닿는 수평 거리를 구하세요.",
             f"-{a if a>1 else ''}(x-{p})²+{q}=0", f"최고 {q}m, 바닥 {p+s}m", "최대 높이", None, "수평 거리 x m")


def m31_9_3(r):
    v = r.choice([10, 20, 30, 40])
    h0 = r.choice([0, 5, 10, 15, 20, 25])
    p = v // 10
    q = h0 + 5 * p * p
    where = "지면에서" if h0 == 0 else f"높이 {h0}m인 곳에서"
    return P(f"{where} 위로 던진 공의 t초 후 높이 y m는 y={poly(-5,v,h0,'t')}입니다. y=-5(t-p)²+q 꼴로 바꾸어 공의 최고 높이를 구하세요.",
             f"y=-5(t-{p})²+{q}", f"{p}초 후, 최고 {q}m", "최대 높이", None, None)


def m31_9_4(r):
    a = r.choice([1, 2])
    p, q = r.randint(1, 4) * 10 if a == 1 else r.randint(1, 2) * 10, r.randint(5, 40)
    ctx = r.choice([("어느 공장에서 하루에 물건을 x개 만들 때 드는 비용", "만 원"), ("어느 농장에서 하루에 x상자를 포장할 때 드는 비용", "천 원"),
                    ("어느 빵집에서 하루에 빵을 x판 구울 때 드는 비용", "천 원")])
    b, c = -2 * a * p, a * p * p + q
    return P(f"{J(ctx[0],'을를')} y{ctx[1]}이라 하면 y={poly(a,b,c)}입니다. 비용이 가장 적을 때의 x의 값과 그때의 비용을 구하세요.",
             f"y={a if a>1 else ''}(x-{p})²+{q}", f"x={p}, {q}{ctx[1]}", "최솟값", None, None)


def m31_9_5(r):
    p = r.choice([2, 3])
    q = r.randrange(50, 101, 5)
    ts = [t for t in range(0, 2 * p + 1) if t != p]
    hs = [-5 * (t - p) ** 2 + q for t in ts]
    return P(f"표는 위로 던진 공의 t초 후 높이를 나타낸 것입니다. 높이는 y=-5(t-p)²+q 꼴입니다. 표를 보고 공이 가장 높을 때의 시간과 높이를 구하세요.",
             f"같은 높이의 가운데 → t={p}, y=-5(t-{p})²+{q}", f"{p}초 후, {q}m", "대칭축(표)",
             table_rows_html([["t(초)"] + ts, ["높이(m)"] + hs]), None)


def m31_9_6(r):
    p, q = r.randint(2, 5) * 10, r.randint(50, 300)
    c = p * p - q
    who = r.choice(["빵집", "꽃집", "문구점", "카페"])
    if c <= 0:
        cs = f"+{-c}" if c < 0 else ""
    else:
        cs = f"-{c}"
    return P(f"어느 {who}에서 하루에 물건을 x개 팔 때의 이익을 y천 원이라 하면 y=-x²+{2*p}x{cs}입니다. 이익이 가장 클 때의 판매량과 최대 이익을 구하세요.",
             f"y=-(x-{p})²+{q}", f"{p}개, {q}천 원", "최댓값", None, None)


# ---------- Part 10 이차함수 종합 활용 ----------
def m31_10_1(r):
    k = r.randint(3, 15)
    L = 4 * k
    obj = r.choice(["닭장", "텃밭", "강아지 놀이터", "토끼장"])
    return P(f"길이 {L}m인 울타리로 한 면이 벽인 직사각형 모양의 {J(obj,'을를')} 만들려고 합니다. 벽에 수직인 변을 x m라 할 때, 넓이가 최대가 되는 x와 최대 넓이를 구하세요.",
             f"y=x({L}-2x)=-2(x-{k})²+{2*k*k}", f"x={k}, {2*k*k}m²", "울타리", None, "벽에 수직인 변 x m")


def m31_10_2(r):
    k = r.randint(3, 20)
    L = 4 * k
    obj = r.choice(["화단", "텃밭", "운동장 구역", "체험장"])
    return P(f"길이가 {L}m인 끈으로 직사각형 모양의 {J(obj,'을를')} 둘러싸려고 합니다. 가로를 x m라 할 때, 넓이가 최대가 되는 가로의 길이와 최대 넓이를 구하세요.",
             f"y=x({2*k}-x)=-(x-{k})²+{k*k}", f"가로 {k}m, {k*k}m²", "울타리", None, "가로 x m")


def m31_10_3(r):
    while True:
        m, xs, p = r.randint(2, 10), r.randint(1, 10), r.randrange(500, 5001, 100)
        if (m * p) % 100 == 0:
            n = 2 * m * xs + m * p // 100
            if n <= 300:
                break
    price = p + 100 * xs
    R = price * (n - m * xs)
    item = r.choice(["떡볶이", "음료수", "핫도그", "샌드위치", "아이스크림"])
    return P(f"한 개 {N(p)}원인 {J(item,'을를')} 하루 {n}개 팝니다. 값을 100원 올릴 때마다 하루 판매량이 {m}개 줄어듭니다. 하루 판매액이 최대가 되는 가격과 그때 판매액은?",
             f"y=({p}+100x)({n}-{m}x)", f"{N(price)}원, {N(R)}원", "판매액 최대", None, "올리는 횟수 x")


def m31_10_4(r):
    if r.random() < 0.5:
        S = r.randrange(10, 61, 2)
        h = S // 2
        return P(f"합이 {S}인 두 수가 있습니다. 두 수의 곱이 가장 클 때, 두 수와 그 곱을 구하세요.",
                 f"y=x({S}-x)=-(x-{h})²+{h*h}", f"{h}, {h}, 곱 {h*h}", "곱의 최대", None, "한 수 x")
    d = r.randrange(4, 31, 2)
    h = d // 2
    return P(f"차가 {d}인 두 수가 있습니다. 두 수의 곱이 가장 작을 때, 두 수와 그 곱을 구하세요.",
             f"y=x(x+{d})=(x+{h})²-{h*h}", f"{-h}, {h}, 곱 -{h*h}", "곱의 최소", None, "작은 수 x")


def m31_10_5(r):
    k = r.randint(2, 12)
    S = 4 * k
    return P(f"직각을 낀 두 변의 길이의 합이 {S}cm인 직각삼각형 모양의 깃발을 만들려고 합니다. 넓이가 최대일 때 두 변의 길이와 최대 넓이를 구하세요.",
             f"y=x({S}-x)/2=-1/2(x-{2*k})²+{2*k*k}", f"{2*k}cm, {2*k}cm, {2*k*k}cm²", "넓이 최대", tri_svg(f"({S}-x)cm", "x cm"), "한 변 x cm")


def m31_10_6(r):
    while True:
        m, xs, p = r.randint(2, 10), r.randint(1, 8), r.randrange(1500, 8001, 100)
        if (m * p) % 100 == 0:
            n = m * p // 100 - 2 * m * xs
            if 20 <= n <= 300 and p - 100 * xs > 0:
                break
    price = p - 100 * xs
    R = price * (n + m * xs)
    item = r.choice(["필통", "양말", "머리끈", "공책 세트"])
    return P(f"한 개 {N(p)}원인 {J(item,'을를')} 하루 {n}개 팝니다. 값을 100원 내릴 때마다 하루 판매량이 {m}개 늘어납니다. 하루 판매액이 최대가 되는 가격과 그때 판매액은?",
             f"y=({p}-100x)({n}+{m}x)", f"{N(price)}원, {N(R)}원", "판매액 최대", None, "내리는 횟수 x")


UNITS = [
    ("제곱근의 뜻", "넓이가 S인 정사각형의 한 변은 √S! 제곱해서 S가 되는 수예요.",
     [m31_1_1, m31_1_2, m31_1_3, m31_1_4, m31_1_5, m31_1_6, m31_1_7]),
    ("제곱근의 대소와 무리수", "제곱해서 비교! √a<√b 이면 a<b예요.",
     [m31_2_1, m31_2_2, m31_2_3, m31_2_4, m31_2_5, m31_2_6]),
    ("근호를 포함한 식의 계산", "√(a²b)=a√b, 같은 √끼리만 더하고 빼요.",
     [m31_3_1, m31_3_2, m31_3_3, m31_3_4, m31_3_5, m31_3_6, m31_3_7]),
    ("다항식의 곱셈", "(a+b)²=a²+2ab+b², (a+b)(a-b)=a²-b²",
     [m31_4_1, m31_4_2, m31_4_3, m31_4_4, m31_4_5, m31_4_6]),
    ("인수분해", "넓이를 곱으로 쪼개면 가로·세로가 보여요!",
     [m31_5_1, m31_5_2, m31_5_3, m31_5_4, m31_5_5, m31_5_6]),
    ("이차방정식의 풀이", "식을 =0으로 → 인수분해 또는 근의 공식",
     [m31_6_1, m31_6_2, m31_6_3, m31_6_4, m31_6_5, m31_6_6]),
    ("이차방정식의 활용", "답이 2개 나오면 조건에 맞는 것만 골라요!",
     [m31_7_1, m31_7_2, m31_7_3, m31_7_4, m31_7_5, m31_7_6, m31_7_7]),
    ("이차함수와 그래프", "y=a(x-p)²+q의 꼭짓점은 (p, q), 축은 x=p",
     [m31_8_1, m31_8_2, m31_8_3, m31_8_4, m31_8_5, m31_8_6]),
    ("이차함수 y=a(x-p)²+q 활용", "꼭짓점이 바로 최고(최저) 지점이에요!",
     [m31_9_1, m31_9_2, m31_9_3, m31_9_4, m31_9_5, m31_9_6]),
    ("이차함수 종합 활용", "넓이·판매액을 식으로 → 꼴 바꾸기 → 꼭짓점",
     [m31_10_1, m31_10_2, m31_10_3, m31_10_4, m31_10_5, m31_10_6]),
]
