# 고등 공통수학1 문장제 템플릿 (2022 개정)
from common import *

SUP = {2: "²", 3: "³", 4: "⁴"}


# ---------- 도우미 ----------
def pstr(cs, v="x"):
    """계수 리스트(높은 차수부터) -> 다항식 평문"""
    n = len(cs) - 1
    out = ""
    for i, c in enumerate(cs):
        d = n - i
        if c == 0:
            continue
        c = Fraction(c)
        a = abs(c)
        cs_ = Fp(a)
        if d > 0 and a == 1:
            cs_ = ""
        elif d > 0 and a.denominator != 1:
            cs_ = f"({cs_})"
        term = cs_ + (v + SUP.get(d, "") if d > 0 else "")
        if d > 1 and d not in SUP:
            term = cs_ + f"{v}^{d}"
        if out == "":
            out = ("-" if c < 0 else "") + term
        else:
            out += ("-" if c < 0 else "+") + term
    return out or "0"


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def padd(a, b):
    n = max(len(a), len(b))
    a = [0] * (n - len(a)) + list(a); b = [0] * (n - len(b)) + list(b)
    return [x + y for x, y in zip(a, b)]


def peval(cs, x):
    v = 0
    for c in cs:
        v = v * x + c
    return v


def lin(a, b, v="x"):
    """(ax+b) 평문"""
    return pstr([a, b], v)


def pdiv(num, den):
    """다항식 나눗셈 -> (몫, 나머지)"""
    num = [Fraction(c) for c in num]
    q = []
    while len(num) >= len(den):
        c = num[0] / den[0]
        q.append(c)
        for i in range(len(den)):
            num[i] -= c * den[i]
        num.pop(0)
    return q, num


def sqf(n):
    """√n = a√b"""
    a, b = 1, n
    k = 2
    while k * k <= b:
        while b % (k * k) == 0:
            b //= k * k; a *= k
        k += 1
    return a, b


def sq(n, c=1):
    """c√n 문자열"""
    a, b = sqf(n)
    a *= c
    if b == 1:
        return str(a)
    return ("" if a == 1 else str(a)) + f"√{b}"


def RO(w):
    """'으로/로' (ㄹ받침·모음 뒤는 '로')"""
    w = str(w); ch = w[-1]
    if ch.isdigit():
        return w + ("로" if ch in "1278" or not has_bat(ch) else "으로")
    if "가" <= ch <= "힣" and (ord(ch) - 0xAC00) % 28 == 8:
        return w + "로"
    return J(w, "으로")


def cstr(a, b):
    """복소수 a+bi"""
    a, b = Fraction(a), Fraction(b)
    if b == 0:
        return Fp(a)
    bi = ("" if abs(b) == 1 else Fp(abs(b))) + "i"
    if a == 0:
        return ("-" if b < 0 else "") + bi
    return f"{Fp(a)}{'-' if b < 0 else '+'}{bi}"


def frac_html(p, q):
    return f'<span class="fr"><span>{p}</span><span>{q}</span></span>'


def mat_svg(M, w=None, inline=False):
    """행렬 그림 (괄호 포함)"""
    rows, cols = len(M), len(M[0])
    cw = 22
    W, H = cols * cw + 10, rows * 13 + 6
    st = f"width:{w or (W * 0.27):.0f}mm" + (";display:inline-block;vertical-align:middle" if inline else "")
    s = [f'<svg viewBox="0 0 {W} {H}" class="{"" if inline else "fig"}" style="{st}">']
    for x, sgn in ((3, 1), (W - 3, -1)):
        s.append(f'<path d="M{x+3*sgn},2 L{x},2 L{x},{H-2} L{x+3*sgn},{H-2}" fill="none" stroke="{CHAR}" stroke-width="0.9"/>')
    for i in range(rows):
        for j in range(cols):
            s.append(f'<text x="{5 + cw*j + cw/2:.1f}" y="{3 + 13*i + 9.5}" font-size="8" text-anchor="middle">{M[i][j]}</text>')
    s.append("</svg>")
    return "".join(s)


def rect2_svg(w_lab, h_lab):
    """직사각형 (긴 식 이름표용)"""
    return (f'<svg viewBox="0 0 130 66" class="fig" style="width:34mm">'
            f'<rect x="6" y="6" width="74" height="40" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<text x="43" y="57" font-size="8" text-anchor="middle" fill="#222">{w_lab}</text>'
            f'<text x="83" y="29" font-size="8" fill="#222">{h_lab}</text></svg>')


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def parab_svg(lab=""):
    """아래로 볼록한 포물선 개형"""
    pts = " ".join(f"{60 + 40*(-1 + k/20):.1f},{70 - 50*(-1 + k/20)**2:.1f}" for k in range(41))
    return (f'<svg viewBox="0 0 120 85" class="fig" style="width:32mm">'
            f'<line x1="5" y1="60" x2="115" y2="60" stroke="{CHAR}" stroke-width="0.8"/>'
            f'<line x1="30" y1="80" x2="30" y2="5" stroke="{CHAR}" stroke-width="0.8"/>'
            f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="1.6"/>'
            f'<text x="112" y="70" font-size="7">x</text><text x="33" y="10" font-size="7">y</text>'
            f'<text x="62" y="82" font-size="6.5" fill="{BLUE}" text-anchor="middle">{lab}</text></svg>')


# ---------- Part 1 다항식의 연산 ----------
def c1_1_1(r):
    while True:
        a, b, c, d = r.randint(1, 4), r.randint(1, 9), r.randint(1, 3), r.randint(1, 9)
        if (a, b) != (c, d):
            break
    obj = r.choice(["텃밭", "액자", "현수막", "놀이터"])
    pr = pmul([a, b], [c, d])
    return P(f"가로가 ({lin(a, b)})m, 세로가 ({lin(c, d)})m인 직사각형 모양 {J(obj, '이가')} 있습니다. 이 {obj}의 넓이를 x에 대한 다항식으로 나타내세요.",
             f"({lin(a, b)})({lin(c, d)})={pstr(pr)}", f"({pstr(pr)})m²", "다항식의 곱",
             rect2_svg(f"({lin(a, b)})m", f"({lin(c, d)})m"))


def c1_1_2(r):
    a, b = r.sample(range(1, 7), 2)
    obj = r.choice(["택배 상자", "수조", "보석함"])
    v = pmul(pmul([1, 0], [1, a]), [1, b])
    return P(f"{J(obj, '은는')} 높이가 x cm이고, 가로는 높이보다 {a}cm, 세로는 높이보다 {b}cm 깁니다. {obj}의 부피를 x에 대한 다항식으로 나타내세요.",
             f"x(x+{a})(x+{b})={pstr(v)}", f"({pstr(v)})cm³", "부피의 식")


def c1_1_3(r):
    a = r.randint(1, 5)
    s = r.choice(["정사각형 그림", "정사각형 화단", "정사각형 사진"])
    tl = pstr([4 * a, 4 * a * a])
    return P(f"한 변의 길이가 x cm인 {s}의 둘레에 폭이 {a}cm로 일정한 테두리를 둘렀습니다. 테두리 부분의 넓이를 x에 대한 다항식으로 나타내세요.",
             f"(x+{2*a})²-x²={tl}", f"({tl})cm²", "넓이의 차")


def c1_1_4(r):
    while True:
        x, y = r.randint(2, 12), r.randint(2, 12)
        if x != y:
            break
    s, p = x + y, x * y
    k = r.randint(0, 2)
    if k == 0:
        return P(f"두 정사각형의 한 변의 길이의 합이 {s}cm이고, 곱이 {p}입니다. 두 정사각형의 넓이의 합은 몇 cm²일까요?",
                 f"x+y={s}, xy={p} → x²+y²=(x+y)²-2xy", f"{s*s-2*p}cm²", "곱셈 공식 변형")
    if k == 1:
        return P(f"가로와 세로의 합이 {s}m이고 넓이가 {p}m²인 직사각형 모양 운동장이 있습니다. 대각선의 길이는 몇 m일까요?",
                 f"x+y={s}, xy={p} → x²+y²={s*s-2*p}", f"{sq(s*s-2*p)}m", "곱셈 공식 변형")
    d = abs(x - y)
    return P(f"두 수 x, y의 차가 {d}이고 곱이 {p}입니다. x²+y²의 값을 구하세요.",
             f"x²+y²=(x-y)²+2xy={d*d}+{2*p}", f"{d*d+2*p}", "곱셈 공식 변형")


def c1_1_5(r):
    a, b, c = r.sample(range(1, 7), 3)
    k = r.randint(0, 1)
    if k == 0:
        A = pmul([1, a], [1, b])
        return P(f"넓이가 ({pstr(A)})m²인 직사각형 모양 꽃밭의 가로가 (x+{a})m입니다. 세로의 길이를 x에 대한 식으로 나타내세요.",
                 f"({pstr(A)})÷(x+{a})=x+{b}", f"(x+{b})m", "다항식의 나눗셈")
    V = pmul(pmul([1, a], [1, b]), [1, c])
    base = pmul([1, a], [1, b])
    return P(f"부피가 ({pstr(V)})cm³인 직육면체 상자의 밑넓이가 ({pstr(base)})cm²입니다. 상자의 높이를 x에 대한 식으로 나타내세요.",
             f"({pstr(V)})÷({pstr(base)})=x+{c}", f"(x+{c})cm", "다항식의 나눗셈")


def c1_1_6(r):
    q = [1, r.randint(-5, 5), r.randint(-6, 6)]
    a = r.choice([-3, -2, -1, 1, 2, 3])
    rem = r.randint(1, 9)
    A = padd(pmul(q, [1, -a]), [rem])
    return P(f"다항식 {J(pstr(A), '을를')} {RO(lin(1, -a))} 나누었을 때의 몫과 나머지를 구하세요.",
             f"{pstr(A)}=({lin(1, -a)})({pstr(q)})+{rem}", f"몫 {pstr(q)}, 나머지 {rem}", "다항식의 나눗셈")


# ---------- Part 2 항등식과 나머지정리 ----------
def rnd_cubic(r):
    return [1] + [r.randint(-5, 5) for _ in range(3)]


def c1_2_1(r):
    f = rnd_cubic(r)
    a = r.choice([-3, -2, -1, 1, 2, 3])
    return P(f"다항식 f(x)={J(pstr(f), '을를')} {RO(lin(1, -a))} 나누었을 때의 나머지를 구하세요.",
             f"나머지=f({a})", f"{peval(f, a)}", "나머지정리")


def c1_2_2(r):
    while True:
        a = r.choice([-2, -1, 1, 2, 3]); k = r.randint(-6, 6); b = r.randint(-6, 6)
        c = -(a ** 3 + k * a * a + b * a)
        if c != 0 and k != 0 and b != 0 and abs(c) <= 40:
            break
    poly = f"x³+kx²{'+' if b >= 0 else '-'}{abs(b)}x{'+' if c > 0 else '-'}{abs(c)}"
    return P(f"다항식 {J(poly, '이가')} {RO(lin(1, -a))} 나누어떨어질 때, 상수 k의 값을 구하세요.",
             f"{a**3}+{'' if a*a == 1 else a*a}x{'+' if b*a >= 0 else '-'}{abs(b*a)}{'+' if c > 0 else '-'}{abs(c)}=0",
             f"{k}", "인수정리", xdef="k를 x로")


def c1_2_3(r):
    while True:
        a, b = r.sample([-3, -2, -1, 1, 2, 3, 4], 2)
        m, n = r.randint(-5, 5), r.randint(-6, 6)
        if m != 0:
            break
    p, q = m * a + n, m * b + n
    den = pstr(pmul([1, -a], [1, -b]))
    return P(f"다항식 f(x)를 {RO(lin(1, -a))} 나눈 나머지는 {p}, {RO(lin(1, -b))} 나눈 나머지는 {q}입니다. f(x)를 {RO(den)} 나눈 나머지를 구하세요.",
             f"{a}x+y={p}, {b}x+y={q}", f"{lin(m, n)}", "나머지정리", xdef="나머지 계수 x, y")


def c1_2_4(r):
    a, b, c = r.randint(1, 4), r.randint(-6, 6), r.randint(-6, 6)
    h = r.choice([1, 2, -1])
    # a(x-h)²+b(x-h)+c 전개
    E = padd(padd([a * x for x in pmul([1, -h], [1, -h])], [b, -b * h]), [c])
    return P(f"등식 {pstr(E)}=a(x{'-' if h > 0 else '+'}{abs(h)})²+b(x{'-' if h > 0 else '+'}{abs(h)})+c가 x에 대한 항등식일 때, 상수 a, b, c의 값을 구하세요.",
             f"x={h} 대입: c={c}, 계수 비교: a={a}", f"a={a}, b={b}, c={c}", "항등식")


def c1_2_5(r):
    q = [1, r.randint(-4, 4), r.randint(-5, 5)]
    a = r.choice([-2, -1, 1, 2, 3]); rem = r.randint(-5, 8)
    A = padd(pmul(q, [1, -a]), [rem])
    return P(f"조립제법을 이용하여 {J(pstr(A), '을를')} {RO(lin(1, -a))} 나눈 몫과 나머지를 구하세요.",
             f"조립제법: {a} | " + " ".join(str(c) for c in A), f"몫 {pstr(q)}, 나머지 {rem}", "조립제법")


def c1_2_6(r):
    while True:
        a, b = r.sample([-3, -2, -1, 1, 2, 3], 2)
        m, n = r.randint(-4, 5), r.randint(-6, 6)
        if m != 0:
            break
    den = pstr(pmul([1, -a], [1, -b]))
    return P(f"다항식 f(x)를 {RO(den)} 나눈 나머지가 {lin(m, n)}입니다. f(x)를 {RO(lin(1, -a))} 나눈 나머지를 구하세요.",
             f"f(x)=({den})Q(x)+({lin(m, n)}) → f({a})={m*a+n}", f"{m*a+n}", "나머지정리")


# ---------- Part 3 인수분해 활용 ----------
def c1_3_1(r):
    a, b = sorted(r.sample(range(1, 10), 2))
    obj = r.choice(["직사각형 모양 텃밭", "직사각형 모양 게시판", "직사각형 모양 타일"])
    A = pstr(pmul([1, a], [1, b]))
    return P(f"넓이가 ({A})m²인 {obj}의 가로, 세로의 길이가 x의 계수가 1인 일차식입니다. 가로가 세로보다 길 때, 가로와 세로의 길이를 구하세요.",
             f"{A}=(x+{a})(x+{b})", f"가로 (x+{b})m, 세로 (x+{a})m", "인수분해")


def c1_3_2(r):
    a, b, c = sorted(r.sample(range(1, 7), 3))
    V = pstr(pmul(pmul([1, a], [1, b]), [1, c]))
    obj = r.choice(["직육면체 상자", "직육면체 수조", "직육면체 블록"])
    return P(f"부피가 ({V})cm³인 {obj}의 가로, 세로, 높이가 x의 계수가 1인 일차식입니다. 이 {obj}의 모든 모서리의 길이의 합을 구하세요.",
             f"{V}=(x+{a})(x+{b})(x+{c})", f"({pstr([12, 4*(a+b+c)])})cm", "인수정리 활용")


def c1_3_3(r):
    while True:
        a, b = r.randint(21, 99), r.randint(3, 40)
        if a > b and (a + b) % 10 == 0:
            break
    k = r.randint(0, 1)
    if k == 0:
        return P(f"한 변의 길이가 {a}m인 정사각형 모양 땅에서 한 변의 길이가 {b}m인 정사각형 모양 연못을 파냈습니다. 남은 땅의 넓이를 인수분해를 이용하여 구하세요.",
                 f"{a}²-{b}²=({a}+{b})({a}-{b})", f"{N((a+b)*(a-b))}m²", "수의 계산")
    return P(f"인수분해 공식을 이용하여 {a}²-{b}²의 값을 구하세요.",
             f"{a}²-{b}²=({a}+{b})({a}-{b})", f"{N((a+b)*(a-b))}", "수의 계산")


def c1_3_4(r):
    a, b = sorted(r.sample(range(1, 5), 2))
    E = pstr([1, 0, -(a * a + b * b), 0, a * a * b * b])
    return P(f"x²=X로 치환하여 다항식 {J(E, '을를')} 인수분해하세요.",
             f"X²-{a*a+b*b}X+{a*a*b*b}=(X-{a*a})(X-{b*b})",
             f"(x+{a})(x-{a})(x+{b})(x-{b})", "치환 인수분해")


def c1_3_5(r):
    a = r.randint(1, 5)
    k = r.randint(0, 1)
    if k == 0:
        return P(f"한 모서리의 길이가 x cm인 정육면체 나무토막에서 한 모서리의 길이가 {a}cm인 정육면체를 잘라 냈습니다. 남은 부피 (x³-{a**3})cm³를 인수분해하세요.",
                 f"x³-{a**3}=(x-{a})(x²+{a}x+{a*a})", f"(x-{a})({pstr([1, a, a*a])})", "세제곱 공식")
    return P(f"부피가 (x³+{a**3})cm³인 물건이 있습니다. 이 식을 두 다항식의 곱으로 인수분해하세요.",
             f"x³+{a**3}=(x+{a})(x²-{a}x+{a*a})", f"(x+{a})({pstr([1, -a, a*a])})", "세제곱 공식")


def c1_3_6(r):
    n = r.choice([99, 98, 101, 102, 999, 49, 51])
    k = r.randint(0, 1)
    if k == 0:
        return P(f"인수분해를 이용하여 {n}²+2×{n}+1의 값을 구하세요.",
                 f"{n}²+2×{n}+1=({n}+1)²", f"{N((n+1)**2)}", "수의 계산")
    return P(f"인수분해를 이용하여 {n}²-2×{n}+1의 값을 구하세요.",
             f"{n}²-2×{n}+1=({n}-1)²", f"{N((n-1)**2)}", "수의 계산")


# ---------- Part 4 복소수 ----------
def c1_4_1(r):
    a, b, c, d = [r.choice([-4, -3, -2, -1, 1, 2, 3, 4, 5]) for _ in range(4)]
    re_, im = a * c - b * d, a * d + b * c
    return P(f"두 복소수 z={cstr(a, b)}, w={cstr(c, d)}에 대하여 zw를 a+bi(a, b는 실수) 꼴로 나타내세요.",
             f"({cstr(a, b)})({cstr(c, d)}), i²=-1",
             cstr(re_, im), "복소수의 곱")


def c1_4_2(r):
    while True:
        p, q = r.randint(-4, 4), r.randint(-4, 4)
        c, d = r.randint(1, 3), r.choice([-2, -1, 1, 2])
        if q != 0:
            break
    num_re, num_im = p * c - q * d, p * d + q * c
    return P(f"({cstr(num_re, num_im)})÷({cstr(c, d)})를 a+bi(a, b는 실수) 꼴로 나타내세요.",
             f"분모의 켤레 {cstr(c, -d)}를 분자·분모에 곱하기", cstr(p, q), "복소수의 나눗셈")


def c1_4_3(r):
    x, y = r.randint(-6, 6), r.randint(-6, 6)
    a, b = r.randint(1, 5), r.randint(-5, 5)
    c, d = r.randint(2, 3), r.choice([-4, -3, -2, -1, 1, 2, 3, 4])
    R, I = x + a, c * y + d
    return P(f"등식 (x+{a})+({c}y{'+' if d >= 0 else '-'}{abs(d)})i={J(cstr(R, I), '을를')} 만족시키는 실수 x, y의 값을 구하세요.",
             f"x+{a}={R}, {c}y{'+' if d >= 0 else '-'}{abs(d)}={I}", f"x={x}, y={y}", "복소수의 상등")


def c1_4_4(r):
    n = r.randint(5, 40)
    k = r.randint(0, 1)
    if k == 0:
        v = [1, 0, -1, 0][n % 4], [0, 1, 0, -1][n % 4]
        return P(f"i²=-1임을 이용하여 i<sup>{n}</sup>의 값을 구하세요.",
                 f"i⁴=1, {n}={n//4}×4+{n%4}", cstr(*v), "i의 거듭제곱")
    s = [sum([1, 0, -1, 0][k % 4] for k in range(1, n + 1)), sum([0, 1, 0, -1][k % 4] for k in range(1, n + 1))]
    return P(f"i+i²+i³+…+i<sup>{n}</sup>의 값을 구하세요.",
             f"연속한 4개의 합은 0, {n}={n//4}×4+{n%4}", cstr(*s), "i의 거듭제곱")


def c1_4_5(r):
    a, b = r.randint(-5, 6), r.choice([-4, -3, -2, -1, 1, 2, 3, 4])
    k = r.randint(0, 1)
    if k == 0:
        return P(f"복소수 z={cstr(a, b)}의 켤레복소수를 z̄라 할 때, z+z̄와 zz̄의 값을 구하세요.",
                 f"z̄={cstr(a, -b)}", f"z+z̄={2*a}, zz̄={a*a+b*b}", "켤레복소수")
    return P(f"z={cstr(a, b)}일 때, z̄를 구하고 z-z̄를 계산하세요.",
             f"z̄={cstr(a, -b)}", f"z̄={cstr(a, -b)}, z-z̄={cstr(0, 2*b)}", "켤레복소수")


def c1_4_6(r):
    a, b = r.sample(range(1, 8), 2)
    k = r.randint(0, 1)
    if k == 0:
        return P(f"√-{a*a} × √-{b*b}의 값을 구하세요. (음수의 제곱근에 주의하세요.)",
                 f"√-{a*a}={a}i, √-{b*b}={b}i → {a*b}i²", f"{-a*b}", "음수의 제곱근")
    return P(f"√-{a*a} + {J('√-'+str(b*b), '을를')} a+bi 꼴로 나타내세요.",
             f"{a}i+{b}i", cstr(0, a + b), "음수의 제곱근")


# ---------- Part 5 판별식·근과 계수의 관계 ----------
def c1_5_1(r):
    m = r.randint(1, 7) * r.choice([1, -1])
    return P(f"이차방정식 x²{'-' if m > 0 else '+'}{2*abs(m)}x+k=0이 중근을 가질 때, 상수 k의 값과 그 중근을 구하세요.",
             f"{m*m}-x=0", f"k={m*m}, 중근 x={m}", "판별식", xdef="k를 x로")


def c1_5_2(r):
    m = r.randint(2, 6)
    b = 2 * m
    return P(f"이차방정식 x²+{b}x+k=0이 서로 다른 두 실근을 갖도록 하는 자연수 k의 개수를 구하세요.",
             f"{b*b}-4x>0", f"{m*m-1}개", "판별식", xdef="k를 x로")


def c1_5_3(r):
    while True:
        s, p = r.randint(-6, 8), r.choice([-4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
        if s != 0:
            break
    eqs = f"x²{'-' if s > 0 else '+'}{abs(s)}x{'+' if p > 0 else '-'}{abs(p)}=0"
    k = r.randint(0, 2)
    if k == 0:
        return P(f"이차방정식 {eqs}의 두 근을 α, β라 할 때, α²+β²의 값을 구하세요.",
                 f"α+β={s}, αβ={p} → (α+β)²-2αβ", f"{s*s-2*p}", "근과 계수")
    if k == 1:
        return P(f"이차방정식 {eqs}의 두 근을 α, β라 할 때, 1/α+1/β의 값을 구하세요.",
                 f"α+β={s}, αβ={p} → (α+β)/αβ", F(Fraction(s, p), False), "근과 계수")
    return P(f"이차방정식 {eqs}의 두 근을 α, β라 할 때, (α+1)(β+1)의 값을 구하세요.",
             f"αβ+(α+β)+1={p}+{S(s)}+1", f"{p+s+1}", "근과 계수")


def c1_5_4(r):
    while True:
        s, p = r.randint(5, 16), r.randint(4, 40)
        if s * s > 4 * p:
            break
    obj = r.choice(["직사각형 모양 꽃밭", "직사각형 모양 카드", "직사각형 모양 창문"])
    k = r.randint(0, 1)
    eqs = f"x²-{s}x+{p}=0"
    if k == 0:
        return P(f"{obj}의 가로, 세로의 길이(m)가 이차방정식 {eqs}의 두 근입니다. 이 {obj}의 둘레와 넓이를 구하세요.",
                 f"두 근의 합 {s}, 곱 {p}", f"둘레 {2*s}m, 넓이 {p}m²", "근과 계수 활용")
    return P(f"{obj}의 가로, 세로의 길이(m)가 이차방정식 {eqs}의 두 근입니다. 대각선의 길이를 구하세요.",
             f"α²+β²=(α+β)²-2αβ={s*s-2*p}", f"{sq(s*s-2*p)}m", "근과 계수 활용")


def c1_5_5(r):
    a, b = r.sample([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7], 2)
    s, p = a + b, a * b
    return P(f"두 수 {a}, {J(b, '을를')} 근으로 하고 x²의 계수가 1인 이차방정식을 구하세요.",
             f"{pstr([1, -s, p])}=0", f"{pstr([1, -s, p])}=0", "이차방정식 만들기")


def c1_5_6(r):
    a, b = r.sample([-4, -3, -2, -1, 1, 2, 3, 4, 5, 6], 2)
    k, c = -(a + b), a * b
    return P(f"이차방정식 x²+kx{'+' if c > 0 else '-'}{abs(c)}=0의 한 근이 {a}일 때, 다른 한 근과 상수 k의 값을 구하세요.",
             f"{a}×β={c} → β={b}, {a}+{S(b)}=-k", f"다른 근 {b}, k={k}", "근과 계수")


# ---------- Part 6 이차방정식과 이차함수 ----------
def c1_6_1(r):
    a, b = sorted(r.sample(range(-5, 8), 2))
    f = pstr([1, -(a + b), a * b])
    return P(f"이차함수 y={f}의 그래프가 x축과 만나는 두 점 사이의 거리를 구하세요.",
             f"{f}=0", f"{b-a}", "x축과의 교점", parab_svg(f"y={f}"))


def c1_6_2(r):
    a, b = sorted(r.sample(range(-4, 6), 2))
    m, n = r.randint(-3, 3), r.randint(-4, 4)
    # x²+px+q = mx+n 의 두 근이 a, b
    p, q = -(a + b) + m, a * b + n
    f = pstr([1, p, q]); g = pstr([m, n]) if m or n else "0"
    return P(f"이차함수 y={f}의 그래프와 직선 y={g}의 두 교점의 x좌표를 구하세요.",
             f"{f}={g}", f"x={a}, x={b}", "직선과의 교점")


def c1_6_3(r):
    m = r.randint(1, 4) * r.choice([1, -1])
    c = r.randint(-5, 5)
    # y=x²+c 와 y=2mx+k 가 접함: x²-2mx+c-k=0, D/4=m²-c+k=0
    k = c - m * m
    return P(f"이차함수 y=x²{'+' if c >= 0 else '-'}{abs(c)}의 그래프와 직선 y={2*m}x+k가 접할 때, 상수 k의 값을 구하세요.",
             f"{m*m}{'-' if c >= 0 else '+'}{abs(c)}+x=0", f"{k}", "접할 조건", xdef="k를 x로")


def c1_6_4(r):
    p = r.randint(-2, 4); q = r.randint(-5, 5)
    lo = r.randint(p - 3, p); hi = r.randint(p + 1, p + 4)
    f = pstr([1, -2 * p, p * p + q])
    vals = [(x - p) ** 2 + q for x in (lo, hi)]
    return P(f"{lo}≤x≤{hi}에서 이차함수 y={f}의 최댓값과 최솟값을 구하세요.",
             f"y=(x{'-' if p > 0 else '+'}{abs(p)})²{'+' if q >= 0 else '-'}{abs(q)}" if p else f"y=x²{'+' if q >= 0 else '-'}{abs(q)}",
             f"최댓값 {max(vals)}, 최솟값 {q}", "범위가 있는 최대·최소")


def c1_6_5(r):
    while True:
        p, n, k = r.randrange(2000, 8001, 1000), r.randrange(100, 501, 20), r.randint(2, 10)
        num = 100 * n - k * p
        if num > 0 and num % (200 * k) == 0 and 1 <= num // (200 * k) <= 15:
            break
    x = num // (200 * k)
    st = r.choice([("체험 학습 입장권", "장"), ("수제 케이크", "개"), ("공연 티켓", "장")])
    return P(f"한 {st[1]}에 {N(p)}원인 {J(st[0], '이가')} 하루 {n}{st[1]} 팔립니다. 가격을 100원 올릴 때마다 판매량이 {k}{st[1]}씩 줄어든다면, 하루 판매액이 최대가 되는 가격은?",
             f"y=({p}+100x)({n}-{k}x), 꼭짓점 x={x}", f"{N(p+100*x)}원", "판매액의 최대", xdef="100원을 x번 올림")


def c1_6_6(r):
    t = r.randint(1, 5); c = r.randint(0, 3) * 5
    v = 10 * t
    k = r.randint(0, 1)
    if k == 0:
        return P(f"높이 {c}m인 곳에서 쏘아 올린 공의 t초 후 높이가 (-5t²+{v}t+{c})m입니다. 공이 가장 높을 때의 높이는 몇 m일까요?" if c else
                 f"지면에서 쏘아 올린 공의 t초 후 높이가 (-5t²+{v}t)m입니다. 공이 가장 높을 때의 높이는 몇 m일까요?",
                 f"h=-5(t-{t})²+{5*t*t+c}", f"{5*t*t+c}m", "높이의 최대")
    L = 4 * r.randint(4, 15)
    return P(f"길이 {L}m인 철망으로 직사각형 모양 우리를 만들려고 합니다. 우리의 넓이가 최대일 때 가로의 길이와 넓이를 구하세요.",
             f"y=x({L//2}-x)=-(x-{L//4})²+{(L//4)**2}", f"가로 {L//4}m, 넓이 {(L//4)**2}m²", "넓이의 최대")


# ---------- Part 7 여러 가지 방정식 ----------
def c1_7_1(r):
    x = r.randint(2, 8); a, b = r.sample(range(1, 6), 2)
    V = x * (x + a) * (x + b)
    obj = r.choice(["상자", "수조", "선물 상자"])
    return P(f"높이가 x cm, 가로가 높이보다 {a}cm, 세로가 높이보다 {b}cm 긴 직육면체 {obj}의 부피가 {V}cm³입니다. 높이는 몇 cm일까요?",
             f"x(x+{a})(x+{b})={V}", f"{x}cm", "삼차방정식 활용")


def c1_7_2(r):
    a, b = sorted(r.sample(range(1, 6), 2))
    E = pstr([1, 0, -(a * a + b * b), 0, a * a * b * b])
    return P(f"사차방정식 {E}=0의 해 중에서 양수인 해를 모두 구하세요.",
             f"x²=X → X²-{a*a+b*b}X+{a*a*b*b}=0", f"x={a} 또는 x={b}", "사차방정식")


def c1_7_3(r):
    while True:
        x, y = r.randint(3, 15), r.randint(3, 15)
        if x > y:
            break
    s = x + y
    k = r.randint(0, 1)
    if k == 0:
        return P(f"직사각형 모양 액자의 둘레가 {2*s}cm이고 대각선의 길이의 제곱이 {x*x+y*y}입니다. 가로가 세로보다 길 때, 가로의 길이를 구하세요.",
                 f"y={s}-x, x²+({s}-x)²={x*x+y*y}", f"{x}cm", "연립이차방정식")
    return P(f"두 정사각형의 둘레의 합이 {4*s}cm, 넓이의 합이 {x*x+y*y}cm²입니다. 큰 정사각형의 한 변의 길이를 구하세요.",
             f"y={s}-x, x²+({s}-x)²={x*x+y*y}", f"{x}cm", "연립이차방정식")


def c1_7_4(r):
    while True:
        x, y = r.randint(4, 20), r.randint(2, 15)
        if x > y:
            break
    d, p = x - y, x * y
    st = r.choice(["두 자연수", "형과 동생의 나이"])
    if st == "두 자연수":
        q = f"차가 {d}이고 곱이 {p}인 두 자연수 중 큰 수를 구하세요."
        a = f"{x}"
    else:
        q = f"형이 동생보다 {d}살 많고, 두 사람의 나이의 곱이 {p}입니다. 형의 나이를 구하세요."
        a = f"{x}살"
    return P(q, f"y=x-{d}, x(x-{d})={p}", a, "연립이차방정식")


def c1_7_5(r):
    a, b = sorted(r.sample([-4, -3, -2, 2, 3, 4, 5], 2))
    cs = pmul(pmul([1, -1], [1, -a]), [1, -b])
    return P(f"삼차방정식 {pstr(cs)}=0의 한 근이 1일 때, 나머지 두 근을 구하세요.",
             f"({pstr(cs)})=(x-1)({pstr(pdiv(cs, [1, -1])[0])})", f"x={a}, x={b}", "삼차방정식")


def c1_7_6(r):
    a, b, c = r.randint(20, 50), r.randint(20, 50), r.randint(20, 50)
    st = r.choice([("A, B, C 세 상자", "무게", "kg"), ("세 친구 A, B, C", "몸무게", "kg"), ("A, B, C 세 물통", "물의 양", "L")])
    return P(f"{st[0]} 중 두 개씩의 {st[1]}의 합이 A+B={a+b}{st[2]}, B+C={b+c}{st[2]}, C+A={c+a}{st[2]}입니다. A, B, C의 {J(st[1], '을를')} 각각 구하세요.",
             f"A+B+C=({a+b}+{b+c}+{c+a})÷2={a+b+c}", f"A {a}{st[2]}, B {b}{st[2]}, C {c}{st[2]}", "연립일차방정식")


# ---------- Part 8 여러 가지 부등식 ----------
def c1_8_1(r):
    st = r.choice([("과자", "사탕", "개"), ("어른 표", "어린이 표", "장"), ("공책", "연필", "개")])
    while True:
        a, b = r.randrange(800, 1501, 100), r.randrange(300, 701, 100); n = r.randint(8, 15)
        T1 = r.randrange(b * n, a * n, 500); T2 = T1 + r.randrange(1000, 3001, 500)
        xs = [x for x in range(0, n + 1) if T1 <= a * x + b * (n - x) <= T2]
        if len(xs) >= 2 and xs[0] > 0 and xs[-1] < n:
            break
    u = st[2]
    return P(f"한 {u}에 {N(a)}원인 {J(st[0], '과와')} {N(b)}원인 {J(st[1], '을를')} 합하여 {n}{u} 사려고 합니다. 전체 금액이 {N(T1)}원 이상 {N(T2)}원 이하일 때, {J(st[0], '은는')} 몇 {u} 이상 몇 {u} 이하일까요?",
             f"{a}x+{b}({n}-x)≥{T1}, {a}x+{b}({n}-x)≤{T2}", f"{xs[0]}{u} 이상 {xs[-1]}{u} 이하", "연립일차부등식", xdef=f"{st[0]} x{u}")


def c1_8_2(r):
    a, b = r.randint(18, 25), r.randint(1, 3)
    st = r.choice([("실내 온도를", "℃"), ("수족관 물의 온도를", "℃"), ("빵 반죽의 온도를", "℃")])
    return P(f"{st[0]} {a}{st[1]}로 맞추려고 하는데, 오차가 {b}{st[1]} 이하이면 괜찮습니다. 괜찮은 온도 x의 범위를 |x-{a}|≤{J(b, '을를')} 풀어 구하세요.",
             f"-{b}≤x-{a}≤{b}", f"{a-b}{st[1]} 이상 {a+b}{st[1]} 이하", "절댓값 부등식")


def c1_8_3(r):
    while True:
        r1 = r.randint(2, 12); r2 = r1 + r.randint(2, 12)
        if r1 + r2 <= 30:
            break
    s = r1 + r2
    obj = r.choice(["울타리로 직사각형 모양 텃밭", "끈으로 직사각형", "철사로 직사각형 틀"])
    return P(f"길이 {2*s}m인 {J(obj, '을를')} 만들려고 합니다. 넓이가 {r1*r2}m² 이상이 되게 할 때, 가로의 길이의 범위를 구하세요.",
             f"x({s}-x)≥{r1*r2}", f"{r1}m 이상 {r2}m 이하", "이차부등식 활용")


def c1_8_4(r):
    t1 = r.randint(1, 3); t2 = t1 + r.randint(1, 4)
    v, H = 5 * (t1 + t2), 5 * t1 * t2
    obj = r.choice(["공", "물 로켓", "분수의 물줄기"])
    return P(f"지면에서 쏘아 올린 {obj}의 t초 후 높이가 ({v}t-5t²)m입니다. 높이가 {H}m 이상인 시간은 몇 초 동안일까요?",
             f"{v}t-5t²≥{H}", f"{t2-t1}초", "이차부등식 활용")


def c1_8_5(r):
    a = r.randint(1, 6) * r.choice([1, -1])
    m = a * a
    return P(f"모든 실수 x에 대하여 이차부등식 x²{'+' if a > 0 else '-'}{2*abs(a)}x+k>0이 항상 성립하도록 하는 상수 k의 값의 범위를 구하세요.",
             f"{m}-x<0", f"k>{m}", "항상 성립", xdef="k를 x로")


def c1_8_6(r):
    while True:
        a = r.randint(1, 5); P_ = 2 * r.randint(10, 30); S_ = r.randint(30, 200)
        xs = [x for x in range(1, 40) if 2 * (2 * x + a) >= P_ and x * (x + a) <= S_]
        if 2 <= len(xs) <= 6:
            break
    return P(f"세로가 x m, 가로가 세로보다 {a}m 긴 직사각형 모양 화단의 둘레는 {P_}m 이상이고 넓이는 {S_}m² 이하입니다. 자연수 x의 값을 모두 구하세요.",
             f"2(2x+{a})≥{P_}, x(x+{a})≤{S_}", ", ".join(map(str, xs)), "연립이차부등식")


# ---------- Part 9 경우의 수·순열·조합 ----------
def c1_9_1(r):
    st = r.choice([("빵", "음료", "디저트"), ("상의", "하의", "모자"), ("주스", "샐러드", "샌드위치")])
    a, b, c = r.randint(2, 5), r.randint(2, 5), r.randint(2, 4)
    k = r.randint(0, 1)
    if k == 0:
        return P(f"가게에 {st[0]} {a}종류, {st[1]} {b}종류, {st[2]} {c}종류가 있습니다. 세 가지를 하나씩 골라 세트를 만드는 방법의 수를 구하세요.",
                 f"{a}×{b}×{c}", f"{a*b*c}가지", "곱의 법칙")
    return P(f"가게에 {st[0]} {a}종류, {st[1]} {b}종류, {st[2]} {c}종류가 있습니다. 이 중 한 가지만 고르는 방법의 수를 구하세요.",
             f"{a}+{b}+{c}", f"{a+b+c}가지", "합의 법칙")


def c1_9_2(r):
    n, k = r.randint(5, 9), r.randint(2, 4)
    st = r.choice([(f"후보 {n}명 중에서 {J(', '.join(['회장', '부회장', '총무', '서기'][:k]), '을를')} 1명씩 뽑는", "가지"),
                   (f"학생 {n}명 중에서 {k}명을 뽑아 이어달리기 순서를 정하는", "가지"),
                   (f"서로 다른 책 {n}권 중 {k}권을 골라 책꽂이에 한 줄로 꽂는", "가지")])
    return P(f"{st[0]} 방법의 수를 구하세요.",
             f"{n}P{k}=" + "×".join(str(n - i) for i in range(k)), f"{N(perm(n,k))}{st[1]}", "순열")


def c1_9_3(r):
    n = r.randint(4, 7)
    st = r.choice([("가족", "부모님 두 분"), ("학생", "단짝 두 명"), ("친구", "쌍둥이 두 명")])
    return P(f"{st[0]} {n}명이 한 줄로 서서 사진을 찍을 때, {st[1]}이 서로 이웃하여 서는 방법의 수를 구하세요.",
             f"{n-1}!×2!", f"{N(factorial(n-1)*2)}가지", "이웃하는 순열")


def c1_9_4(r):
    n, k = r.randint(5, 10), r.randint(2, 4)
    st = r.choice([(f"학생 {n}명 중에서 청소 당번 {k}명을", "가지"), (f"서로 다른 피자 토핑 {n}가지 중에서 {k}가지를", "가지"),
                   (f"서로 다른 과일 {n}종류 중에서 {k}종류를", "가지")])
    return P(f"{st[0]} 고르는 방법의 수를 구하세요.",
             f"{n}C{k}", f"{comb(n,k)}{st[1]}", "조합")


def c1_9_5(r):
    a, b = r.randint(3, 6), r.randint(3, 6)
    k = r.randint(0, 1)
    if k == 0:
        return P(f"남학생 {a}명, 여학생 {b}명 중에서 남학생 2명과 여학생 2명을 뽑아 봉사 모둠을 만드는 방법의 수를 구하세요.",
                 f"{a}C2×{b}C2", f"{comb(a,2)*comb(b,2)}가지", "조합")
    return P(f"남학생 {a}명, 여학생 {b}명 중에서 3명을 뽑을 때, 여학생이 적어도 1명 포함되는 방법의 수를 구하세요.",
             f"{a+b}C3-{a}C3", f"{comb(a+b,3)-comb(a,3)}가지", "적어도 조합")


def c1_9_6(r):
    n = r.randint(5, 10)
    k = r.randint(0, 2)
    if k == 0:
        return P(f"원 위에 서로 다른 점 {n}개가 있습니다. 이 중 3개를 꼭짓점으로 하는 삼각형의 개수를 구하세요.",
                 f"{n}C3", f"{comb(n,3)}개", "도형과 조합")
    if k == 1:
        return P(f"어느 세 점도 한 직선 위에 있지 않은 {n}개의 점이 있습니다. 두 점을 이어 만들 수 있는 직선의 개수를 구하세요.",
                 f"{n}C2", f"{comb(n,2)}개", "도형과 조합")
    a, b = r.randint(3, 6), r.randint(3, 6)
    return P(f"가로로 평행한 직선 {a}개와 세로로 평행한 직선 {b}개가 만나고 있습니다. 이 직선들로 만들 수 있는 평행사변형의 개수를 구하세요.",
             f"{a}C2×{b}C2", f"{comb(a,2)*comb(b,2)}개", "도형과 조합")


# ---------- Part 10 행렬 ----------
def c1_10_1(r):
    items = r.choice([("우유", "빵"), ("볼펜", "공책"), ("김밥", "라면")])
    pr = [r.randrange(500, 3001, 100), r.randrange(500, 3001, 100)]
    A = [[r.randint(2, 12), r.randint(2, 12)] for _ in range(2)]
    tot = [A[i][0] * pr[0] + A[i][1] * pr[1] for i in range(2)]
    fig = table_html(["가게", items[0], items[1]], [["A", A[0][0], A[0][1]], ["B", A[1][0], A[1][1]]])
    return P(f"표는 두 가게의 하루 판매량(개)입니다. {items[0]} 한 개 {N(pr[0])}원, {items[1]} 한 개 {N(pr[1])}원일 때, 행렬의 곱으로 가게별 판매액을 구하세요.",
             f"({A[0][0]} {A[0][1]}; {A[1][0]} {A[1][1]})×({pr[0]}; {pr[1]})", f"A {N(tot[0])}원, B {N(tot[1])}원", "행렬의 곱 활용", fig)


def c1_10_2(r):
    A = [[r.randint(-3, 6) for _ in range(2)] for _ in range(2)]
    B = [[r.randint(-3, 6) for _ in range(2)] for _ in range(2)]
    p, q = r.randint(1, 3), r.choice([1, -1, 2])
    C = [[p * A[i][j] + q * B[i][j] for j in range(2)] for i in range(2)]
    op = f"{'' if p == 1 else p}A{'+' if q > 0 else '-'}{'' if abs(q) == 1 else abs(q)}B"
    fig = f'<div style="display:flex;gap:1mm;align-items:center;font-size:8pt">A={mat_svg(A, 14, True)} B={mat_svg(B, 14, True)}</div>'
    return P(f"그림과 같은 두 행렬 A, B에 대하여 행렬 {J(op, '을를')} 구하세요.",
             f"{op}: 같은 위치의 성분끼리 계산", mat_svg(C, 14, True), "행렬의 연산", fig)


def c1_10_3(r):
    x, y = r.randint(-5, 6), r.randint(-5, 6)
    a, b = r.randint(1, 5), r.randint(1, 5)
    c = r.randint(2, 3)
    L = [[f"x+{a}", 3], [-1, f"{c}y-{b}"]]
    R = [[x + a, 3], [-1, c * y - b]]
    fig = f'<div style="display:flex;gap:1mm;align-items:center;font-size:8pt">{mat_svg(L, 18, True)} = {mat_svg(R, 14, True)}</div>'
    return P("그림의 두 행렬이 서로 같을 때, 실수 x, y의 값을 구하세요.",
             f"x+{a}={x+a}, {c}y-{b}={c*y-b}", f"x={x}, y={y}", "행렬의 상등", fig)


def c1_10_4(r):
    A = [[r.randint(-2, 4) for _ in range(2)] for _ in range(2)]
    B = [[r.randint(-2, 4) for _ in range(2)] for _ in range(2)]
    C = matmul(A, B)
    fig = f'<div style="display:flex;gap:1mm;align-items:center;font-size:8pt">A={mat_svg(A, 14, True)} B={mat_svg(B, 14, True)}</div>'
    return P("그림과 같은 두 행렬 A, B에 대하여 AB를 구하세요.",
             "(i, j) 성분 = A의 i행 × B의 j열", mat_svg(C, 15, True), "행렬의 곱", fig)


def c1_10_5(r):
    w = [r.randint(1, 4), r.randint(1, 4)]
    subj = r.choice([("수행평가", "지필평가"), ("실기", "필기"), ("발표", "보고서")])
    S_ = [[r.randint(6, 10) * 10 for _ in range(2)] for _ in range(2)]
    nm2 = nm(r, 2)
    tot = [S_[i][0] * w[0] + S_[i][1] * w[1] for i in range(2)]
    fig = table_html(["", subj[0], subj[1]], [[nm2[0], S_[0][0], S_[0][1]], [nm2[1], S_[1][0], S_[1][1]]])
    return P(f"표는 두 학생의 점수입니다. 총점은 {subj[0]} 점수의 {w[0]}배와 {subj[1]} 점수의 {w[1]}배의 합일 때, 행렬의 곱으로 두 학생의 총점을 구하세요.",
             f"({S_[0][0]} {S_[0][1]}; {S_[1][0]} {S_[1][1]})×({w[0]}; {w[1]})", f"{nm2[0]} {tot[0]}점, {nm2[1]} {tot[1]}점", "행렬의 곱 활용", fig)


def c1_10_6(r):
    A = [[r.randint(-2, 3) for _ in range(2)] for _ in range(2)]
    C = matmul(A, A)
    k = r.randint(0, 1)
    fig = f'<div style="display:flex;gap:1mm;align-items:center;font-size:8pt">A={mat_svg(A, 14, True)}</div>'
    if k == 0:
        return P("그림의 행렬 A에 대하여 A²의 모든 성분의 합을 구하세요.",
                 "A²=A×A", f"{sum(map(sum, C))}", "행렬의 거듭제곱", fig)
    return P("그림의 행렬 A에 대하여 A²을 구하세요.",
             "A²=A×A", mat_svg(C, 15, True), "행렬의 거듭제곱", fig)


UNITS = [
    ("다항식의 연산", "같은 차수끼리 모으고, 곱셈 공식을 떠올려요", [c1_1_1, c1_1_2, c1_1_3, c1_1_4, c1_1_5, c1_1_6]),
    ("항등식과 나머지정리", "x-a로 나눈 나머지는 f(a)! 0이 되는 값을 넣어요", [c1_2_1, c1_2_2, c1_2_3, c1_2_4, c1_2_5, c1_2_6]),
    ("인수분해 활용", "공통인수 → 공식 → 치환 순서로 묶어 봐요", [c1_3_1, c1_3_2, c1_3_3, c1_3_4, c1_3_5, c1_3_6]),
    ("복소수", "i²=-1! 실수부분끼리, 허수부분끼리 계산해요", [c1_4_1, c1_4_2, c1_4_3, c1_4_4, c1_4_5, c1_4_6]),
    ("판별식과 근과 계수의 관계", "D=b²-4ac 부호로 근 판단, 합은 -b/a, 곱은 c/a", [c1_5_1, c1_5_2, c1_5_3, c1_5_4, c1_5_5, c1_5_6]),
    ("이차방정식과 이차함수", "교점의 x좌표는 방정식의 해, 꼭짓점에서 최대·최소", [c1_6_1, c1_6_2, c1_6_3, c1_6_4, c1_6_5, c1_6_6]),
    ("여러 가지 방정식", "인수정리로 인수 찾기, 연립은 일차식부터 대입!", [c1_7_1, c1_7_2, c1_7_3, c1_7_4, c1_7_5, c1_7_6]),
    ("여러 가지 부등식", "연립은 공통 범위, 이차부등식은 두 근부터!", [c1_8_1, c1_8_2, c1_8_3, c1_8_4, c1_8_5, c1_8_6]),
    ("경우의 수·순열·조합", "순서가 있으면 nPr, 순서가 없으면 nCr", [c1_9_1, c1_9_2, c1_9_3, c1_9_4, c1_9_5, c1_9_6]),
    ("행렬", "행렬의 곱은 앞 행렬의 행 × 뒤 행렬의 열", [c1_10_1, c1_10_2, c1_10_3, c1_10_4, c1_10_5, c1_10_6]),
]
