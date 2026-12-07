# 고등 공통수학2 문장제 템플릿 (2022 개정)
from common import *

LB, RB = "&#123;", "&#125;"   # 집합 중괄호 { }
TRIPLES = [(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13)]


# ---------- 도우미 ----------
def sqf(n):
    a, b, k = 1, n, 2
    while k * k <= b:
        while b % (k * k) == 0:
            b //= k * k; a *= k
        k += 1
    return a, b


def sq(n, c=1):
    """c√n"""
    a, b = sqf(n)
    a *= c
    if b == 1:
        return str(a)
    return ("" if a == 1 else str(a)) + f"√{b}"


def fsq(num, s):
    """num/√s 를 유리화한 HTML"""
    a, b = sqf(s)
    c = Fraction(num, a * b) if b > 1 else Fraction(num, a)
    if b == 1:
        return F(c, False)
    top = ("" if c.numerator == 1 else str(c.numerator)) + f"√{b}"
    if c.denominator == 1:
        return top
    return f'<span class="fr"><span>{top}</span><span>{c.denominator}</span></span>'


def pt(x, y):
    return f"({Fp(x)}, {Fp(y)})"


def JP(w, p):
    """괄호·공백을 건너뛰고 마지막 글자로 조사 결정 (점, 식 뒤)"""
    w = str(w)
    k = w.rstrip(") ")
    if p == "으로":
        return w + RO(k)[len(k):]
    return w + J(k, p)[len(k):]


def RO(w):
    w = str(w); ch = w[-1]
    if ch.isdigit():
        return w + ("로" if ch in "1278" or not has_bat(ch) else "으로")
    if "가" <= ch <= "힣" and (ord(ch) - 0xAC00) % 28 == 8:
        return w + "로"
    return J(w, "으로")


def term(c, v, first=False, html=False):
    """계수 c, 문자 v 의 항 (부호 포함)"""
    c = Fraction(c)
    if c == 0:
        return ""
    sg = "-" if c < 0 else ("" if first else "+")
    a = abs(c)
    if v and a == 1:
        body = ""
    elif html and a.denominator != 1:
        body = F(a, False)
    else:
        body = Fp(a)
    return sg + body + v


def line_str(m, b, html=True):
    """y=mx+b"""
    s = term(m, "x", True, html) + term(b, "", m == 0, html)
    return "y=" + (s or "0")


def gen_line(a, b, c):
    """ax+by+c=0"""
    s = term(a, "x", True) + term(b, "y", a == 0) + term(c, "")
    return s + "=0"


def circ_str(a, b, r2):
    xs = "x²" if a == 0 else f"(x{'-' if a > 0 else '+'}{abs(a)})²"
    ys = "y²" if b == 0 else f"(y{'-' if b > 0 else '+'}{abs(b)})²"
    return f"{xs}+{ys}={r2}"


def coord_svg(pts, segs=(), circ=None, curve=None, vl=(), hl=(), dseg=(), w=34, box=None):
    """작은 좌표평면. pts=[(이름,x,y)], segs=[((x1,y1),(x2,y2))], circ=(a,b,r), curve=[(x,y)...]"""
    xs = [p[1] for p in pts] + [0]; ys = [p[2] for p in pts] + [0]
    if circ:
        a, b, rr = circ
        xs += [a - rr, a + rr]; ys += [b - rr, b + rr]
    xs += list(vl); ys += list(hl)
    if box:
        xs += [box[0], box[1]]; ys += [box[2], box[3]]
    x0, x1, y0, y1 = min(xs) - 1, max(xs) + 1, min(ys) - 1, max(ys) + 1
    span = max(x1 - x0, y1 - y0)
    x1, y1 = x0 + span, y0 + span
    S = 100 / span
    X = lambda v: 8 + (v - x0) * S
    Y = lambda v: 108 - (v - y0) * S
    st = 1 if span <= 14 else 2
    s = [f'<svg viewBox="0 0 116 116" class="fig" style="width:{w}mm">',
         '<defs><clipPath id="cb"><rect x="8" y="8" width="100" height="100"/></clipPath></defs>']
    for g in range(int(x0), int(x1) + 1):
        if g % st == 0:
            s.append(f'<line x1="{X(g):.1f}" y1="8" x2="{X(g):.1f}" y2="108" stroke="#e6e6e6" stroke-width="0.4"/>')
    for g in range(int(y0), int(y1) + 1):
        if g % st == 0:
            s.append(f'<line x1="8" y1="{Y(g):.1f}" x2="108" y2="{Y(g):.1f}" stroke="#e6e6e6" stroke-width="0.4"/>')
    s.append(f'<line x1="8" y1="{Y(0):.1f}" x2="110" y2="{Y(0):.1f}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<line x1="{X(0):.1f}" y1="110" x2="{X(0):.1f}" y2="6" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<text x="111" y="{Y(0)+2:.1f}" font-size="6">x</text><text x="{X(0)+2:.1f}" y="7" font-size="6">y</text>')
    s.append(f'<text x="{X(0)-5:.1f}" y="{Y(0)+6:.1f}" font-size="5.5">O</text>')
    tk = 2 if span <= 14 else 4
    for g in range(int(x0) + 1, int(x1)):
        if g and g % tk == 0:
            s.append(f'<text x="{X(g):.1f}" y="{Y(0)+6:.1f}" font-size="4.5" text-anchor="middle" fill="#777">{g}</text>')
    for g in range(int(y0) + 1, int(y1)):
        if g and g % tk == 0:
            s.append(f'<text x="{X(0)-2:.1f}" y="{Y(g)+1.5:.1f}" font-size="4.5" text-anchor="end" fill="#777">{g}</text>')
    for v in vl:
        s.append(f'<line x1="{X(v):.1f}" y1="8" x2="{X(v):.1f}" y2="108" stroke="{RED}" stroke-dasharray="2,1.5" stroke-width="0.7"/>')
    for v in hl:
        s.append(f'<line x1="8" y1="{Y(v):.1f}" x2="108" y2="{Y(v):.1f}" stroke="{RED}" stroke-dasharray="2,1.5" stroke-width="0.7"/>')
    if circ:
        a, b, rr = circ
        s.append(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="{rr*S:.1f}" fill="none" stroke="{BLUE}" stroke-width="1.2"/>')
    for (p, q) in segs:
        s.append(f'<line x1="{X(p[0]):.1f}" y1="{Y(p[1]):.1f}" x2="{X(q[0]):.1f}" y2="{Y(q[1]):.1f}" stroke="{GREEN}" stroke-width="1.1"/>')
    for (p, q) in dseg:
        s.append(f'<line x1="{X(p[0]):.1f}" y1="{Y(p[1]):.1f}" x2="{X(q[0]):.1f}" y2="{Y(q[1]):.1f}" stroke="{MAG}" stroke-dasharray="2,1.5" stroke-width="0.9"/>')
    if curve:
        for part in curve:
            pp = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in part)
            s.append(f'<polyline points="{pp}" fill="none" stroke="{BLUE}" stroke-width="1.3" clip-path="url(#cb)"/>')
    for (n, a, b) in pts:
        s.append(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="1.8" fill="{RED}"/>')
        s.append(f'<text x="{X(a)+2.5:.1f}" y="{Y(b)-2.5:.1f}" font-size="7" font-weight="700" fill="#222">{n}</text>')
    s.append("</svg>")
    return "".join(s)


def xm(v, c="x"):
    """x-v 꼴 (부호 정리)"""
    return c if v == 0 else f"{c}{'-' if v > 0 else '+'}{abs(v)}"


def rnd_pt(r, lo=-5, hi=7):
    return r.randint(lo, hi), r.randint(lo, hi)


def setstr(xs):
    return LB + ", ".join(map(str, sorted(xs))) + RB if xs else "∅"


# ---------- Part 1 두 점 사이의 거리 ----------
def c2_1_1(r):
    while True:
        (a1, b1), (a2, b2) = rnd_pt(r, -4, 6), rnd_pt(r, -4, 6)
        d2 = (a1 - a2) ** 2 + (b1 - b2) ** 2
        if d2 > 4 and a1 != a2 and b1 != b2:
            break
    st = r.choice([("집", "학교"), ("도서관", "공원"), ("캠핑장", "매점")])
    u = r.choice([("1 km", 1, "km"), ("100 m", 100, "m")])
    return P(f"지도에서 {st[0]}의 위치는 A{pt(a1, b1)}, {st[1]}의 위치는 B{pt(a2, b2)}입니다. 눈금 한 칸이 {u[0]}일 때, 두 곳 사이의 직선 거리를 구하세요.",
             f"AB²=({a2}-{S(a1)})²+({b2}-{S(b1)})²={d2}", f"{sq(d2, u[1])}{u[2]}", "두 점 사이 거리",
             coord_svg([("A", a1, b1), ("B", a2, b2)], segs=[((a1, b1), (a2, b2))]))


def c2_1_2(r):
    while True:
        (a1, b1), (a2, b2) = rnd_pt(r, -5, 7), rnd_pt(r, -5, 7)
        if a1 == a2 or b1 == 0 or b2 == 0:
            continue
        num = a2 * a2 + b2 * b2 - a1 * a1 - b1 * b1
        if num % (2 * (a2 - a1)) == 0:
            p = num // (2 * (a2 - a1))
            if abs(p) <= 9:
                break
    st = r.choice([("마을", "버스 정류장"), ("아파트", "놀이터"), ("집", "편의점")])
    return P(f"좌표평면에서 두 {st[0]} A{pt(a1, b1)}, {JP('B' + pt(a2, b2), '으로')}부터 같은 거리에 있는 x축 위의 {st[1]} P의 좌표를 구하세요.",
             f"({xm(a1)})²+{b1*b1}=({xm(a2)})²+{b2*b2}",
             f"P{pt(p, 0)}", "같은 거리인 점", xdef="P(x, 0)")


def c2_1_3(r):
    offs = [(5, 0), (-5, 0), (0, 5), (0, -5), (3, 4), (4, 3), (-3, 4), (-4, 3), (3, -4), (4, -3), (-3, -4), (-4, -3)]
    p, q = r.randint(-2, 3), r.randint(-2, 3)
    while True:
        o = r.sample(offs, 3)
        A, B, C = [(p + a, q + b) for a, b in o]
        if ((B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]) != 0
                and all(Q[0] != A[0] and Q[1] != A[1] for Q in (B, C))):
            break
    st = r.choice(["세 마을", "세 학교", "세 공원"])

    def e(P_):
        return f"({xm(P_[0])})²+({xm(P_[1], 'y')})²"
    return P(f"{st} A{pt(*A)}, B{pt(*B)}, C{pt(*C)}에서 같은 거리에 물탱크 P를 세우려고 합니다. P의 좌표를 구하세요.",
             f"{e(A)}={e(B)}, {e(A)}={e(C)}", f"P{pt(p, q)}", "외심(같은 거리)",
             coord_svg([("A", *A), ("B", *B), ("C", *C)]), xdef="P(x, y)")


def c2_1_4(r):
    while True:
        A = rnd_pt(r, -3, 4)
        v = (r.randint(-3, 3), r.randint(-3, 3))
        t = r.choice([1, 2])
        w = (-v[1] * t, v[0] * t) if r.random() < 0.5 else (v[1] * t, -v[0] * t)
        if v != (0, 0):
            break
    B = (A[0] + v[0], A[1] + v[1]); C = (A[0] + w[0], A[1] + w[1])
    ab, ac, bc = v[0] ** 2 + v[1] ** 2, w[0] ** 2 + w[1] ** 2, (v[0] - w[0]) ** 2 + (v[1] - w[1]) ** 2
    kind = "∠A=90°인 직각이등변삼각형" if ab == ac else "∠A=90°인 직각삼각형"
    return P(f"세 점 A{pt(*A)}, B{pt(*B)}, {JP('C' + pt(*C), '을를')} 꼭짓점으로 하는 삼각형 ABC는 어떤 삼각형인지 세 변의 길이를 구하여 말하세요.",
             f"AB²={ab}, AC²={ac}, BC²={bc} → AB²+AC²=BC²", kind, "삼각형의 모양")


def c2_1_5(r):
    dx, dy, d = r.choice(TRIPLES)
    a, b = r.randint(-3, 4), r.randint(-3, 4)
    sg = r.choice([1, -1])
    k = a + dx
    st = r.choice(["드론 A와 B", "두 지점 A, B", "두 기지국 A, B"])
    return P(f"좌표평면에서 {st}의 위치가 A{pt(a, b)}, B(k, {b + sg*dy})이고 거리가 {d}입니다. k&gt;{a}일 때, k의 값을 구하세요.",
             f"({xm(a)})²+{dy*dy}={d*d}", f"{k}", "거리 조건", xdef="k를 x로")


# ---------- Part 2 내분점·무게중심 ----------
def c2_2_1(r):
    while True:
        a, b = sorted(r.sample(range(0, 60), 2))
        m, n = r.sample(range(1, 5), 2)
        if b - a >= 5:
            break
    v = Fraction(m * b + n * a, m + n)
    st = r.choice([("직선 도로 위 두 정류장", "km 지점"), ("자전거 길 위 두 쉼터", "km 지점"), ("직선 철길 위 두 역", "km 지점")])
    return P(f"{st[0]} A, B가 각각 {a}{st[1]}, {b}{st[1]}에 있습니다. 선분 AB를 {RO(f'{m}:{n}')} 내분하는 곳에 편의점을 지을 때, 편의점은 몇 km 지점일까요?",
             f"x=({m}×{b}+{n}×{a})/({m}+{n})", f"{F(v)}km 지점", "수직선의 내분점")


def c2_2_2(r):
    m, n = r.sample(range(1, 4), 2)
    while True:
        Pp = rnd_pt(r, -3, 4); v = (r.randint(-2, 2), r.randint(-2, 2))
        if v[0] and v[1]:
            break
    A = (Pp[0] - m * v[0], Pp[1] - m * v[1]); B = (Pp[0] + n * v[0], Pp[1] + n * v[1])
    return P(f"두 점 A{pt(*A)}, {JP('B' + pt(*B), '을를')} 잇는 선분 AB를 {RO(f'{m}:{n}')} 내분하는 점 P의 좌표를 구하세요.",
             f"{m+n}x={m}×{S(B[0])}+{n}×{S(A[0])}, {m+n}y={m}×{S(B[1])}+{n}×{S(A[1])}",
             f"P{pt(*Pp)}", "좌표평면의 내분점", coord_svg([("A", *A), ("B", *B)], segs=[(A, B)]))


def c2_2_3(r):
    G = rnd_pt(r, -2, 4)
    while True:
        A, B = rnd_pt(r, -4, 6), rnd_pt(r, -4, 6)
        C = (3 * G[0] - A[0] - B[0], 3 * G[1] - A[1] - B[1])
        if abs(C[0]) <= 8 and abs(C[1]) <= 8 and (B[0]-A[0])*(C[1]-A[1]) != (B[1]-A[1])*(C[0]-A[0]):
            break
    st = r.choice(["세 마을", "세 아파트 단지", "세 학교"])
    return P(f"{st}의 위치가 A{pt(*A)}, B{pt(*B)}, C{pt(*C)}입니다. 삼각형 ABC의 무게중심에 도서관을 지을 때, 도서관의 위치를 구하세요.",
             f"(({S(A[0])}+{S(B[0])}+{S(C[0])})/3, ({S(A[1])}+{S(B[1])}+{S(C[1])})/3)", pt(*G), "무게중심",
             coord_svg([("A", *A), ("B", *B), ("C", *C)], segs=[(A, B), (B, C), (C, A)]))


def c2_2_4(r):
    while True:
        A, B, C = rnd_pt(r, -3, 5), rnd_pt(r, -3, 5), rnd_pt(r, -3, 5)
        if (B[0]-A[0])*(C[1]-A[1]) != (B[1]-A[1])*(C[0]-A[0]):
            break
    D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
    return P(f"평행사변형 ABCD에서 A{pt(*A)}, B{pt(*B)}, C{pt(*C)}일 때, 꼭짓점 D의 좌표를 구하세요. (두 대각선의 중점이 같아요.)",
             f"{S(A[0])}+{S(C[0])}={S(B[0])}+x, {S(A[1])}+{S(C[1])}={S(B[1])}+y", f"D{pt(*D)}", "평행사변형", xdef="D(x, y)")


def c2_2_5(r):
    G = rnd_pt(r, -2, 4)
    A, B = rnd_pt(r, -4, 6), rnd_pt(r, -4, 6)
    C = (3 * G[0] - A[0] - B[0], 3 * G[1] - A[1] - B[1])
    return P(f"삼각형 ABC에서 A{pt(*A)}, B{pt(*B)}이고 무게중심이 G{pt(*G)}입니다. 꼭짓점 C의 좌표를 구하세요.",
             f"({S(A[0])}+{S(B[0])}+x)/3={G[0]}, ({S(A[1])}+{S(B[1])}+y)/3={G[1]}", f"C{pt(*C)}", "무게중심", xdef="C(x, y)")


# ---------- Part 3 직선의 방정식 ----------
def c2_3_1(r):
    while True:
        A, B = rnd_pt(r, -4, 5), rnd_pt(r, -4, 5)
        if A[0] != B[0]:
            m = Fraction(B[1] - A[1], B[0] - A[0])
            if m.denominator <= 3 and m != 0:
                break
    b = A[1] - m * A[0]
    return P(f"그림과 같이 두 점 A{pt(*A)}, {JP('B' + pt(*B), '을를')} 지나는 직선의 방정식을 y=mx+n 꼴로 구하세요.",
             f"기울기 ({S(B[1])}-{S(A[1])})/({S(B[0])}-{S(A[0])})={Fp(m)}", line_str(m, b), "두 점을 지나는 직선",
             coord_svg([("A", *A), ("B", *B)], segs=[(A, B)]))


def c2_3_2(r):
    m = r.choice([-3, -2, -1, 1, 2, 3]); c = r.randint(-5, 5)
    p, q = rnd_pt(r, -4, 5)
    k = r.randint(0, 1)
    if k == 0:
        mm, w = Fraction(m), "평행한"
    else:
        mm, w = Fraction(-1, m), "수직인"
    b = q - mm * p
    st = r.choice(["", "새 도로가 "])
    return P(f"{st}점 {JP(pt(p, q), '을를')} 지나고 직선 {line_str(m, c, False)}에 {w} 직선의 방정식을 구하세요." if not st else
             f"직선 도로 {line_str(m, c, False)}에 {w} 새 도로가 점 {JP(pt(p, q), '을를')} 지납니다. 새 도로를 나타내는 직선의 방정식을 구하세요.",
             f"기울기 {Fp(mm)}, y-{S(q)}={Fp(mm)}(x-{S(p)})", line_str(mm, b), "평행·수직인 직선")


def c2_3_3(r):
    a, b, _ = r.choice(TRIPLES + [(1, 1, 0), (1, 2, 0), (2, 1, 0), (1, 3, 0)])
    a *= r.choice([1, -1])
    c = r.randint(-8, 8)
    while True:
        p, q = rnd_pt(r, -4, 5)
        v = abs(a * p + b * q + c)
        if v:
            break
    st = r.choice([("공원", "직선 도로"), ("우리 집", "직선 철길"), ("등대", "직선 해안선")])
    return P(f"좌표평면에서 {st[0]}의 위치는 {pt(p, q)}이고, {J(st[1], '은는')} 직선 {gen_line(a, b, c)}입니다. {st[0]}에서 {st[1]}까지의 최단 거리를 구하세요.",
             f"|{a}×{S(p)}+{b}×{S(q)}+{S(c)}|/√({a*a}+{b*b})", fsq(v, a * a + b * b), "점과 직선 사이 거리")


def c2_3_4(r):
    while True:
        M = rnd_pt(r, -3, 4); v = (r.randint(-3, 3), r.randint(-3, 3))
        if v[0] and v[1]:
            break
    A = (M[0] - v[0], M[1] - v[1]); B = (M[0] + v[0], M[1] + v[1])
    m = Fraction(-v[0], v[1]); b = M[1] - m * M[0]
    st = r.choice(["두 집 A, B", "두 학교 A, B", "두 정류장 A, B"])
    return P(f"{st}의 위치가 A{pt(*A)}, B{pt(*B)}입니다. A, B에서 같은 거리에 있는 점들이 이루는 직선의 방정식을 구하세요.",
             f"중점 {pt(*M)}, 기울기 {Fp(m)}", line_str(m, b), "수직이등분선",
             coord_svg([("A", *A), ("B", *B)], dseg=[(A, B)]))


def c2_3_5(r):
    X0, Y0 = rnd_pt(r, -3, 4)
    while True:
        a1, b1, a2, b2 = [r.choice([-3, -2, -1, 1, 2, 3]) for _ in range(4)]
        if a1 * b2 != a2 * b1:
            break
    c1, c2 = a1 * X0 + b1 * Y0, a2 * X0 + b2 * Y0
    m = r.choice([-2, -1, 1, 2, 3])
    e1 = term(a1, "x", True) + term(b1, "y") + f"={c1}"
    e2 = term(a2, "x", True) + term(b2, "y") + f"={c2}"
    return P(f"두 직선 {e1}, {e2}의 교점을 지나고 기울기가 {m}인 직선의 방정식을 구하세요.",
             f"{e1}, {e2}", line_str(m, Y0 - m * X0), "교점을 지나는 직선")


def c2_3_6(r):
    st = r.choice([("택시 요금", "km", "원", (1000, 1500), (2500, 4500, 500)),
                   ("양초의 길이", "분", "cm", (-2, -1), (20, 40, 2)),
                   ("용수철의 길이", "g", "cm", (1, 3), (10, 20, 1))])
    a = r.choice(range(st[3][0], st[3][1] + 1, 100 if st[0] == "택시 요금" else 1))
    while a == 0:
        a = r.randint(*st[3])
    b = r.randrange(*st[4])
    x1, x2 = sorted(r.sample(range(1, 8), 2))
    x3 = r.randint(x2 + 1, 10)
    y1, y2, y3 = a * x1 + b, a * x2 + b, a * x3 + b
    if st[0] == "양초의 길이":
        x1, x2, x3 = x1 * 2, x2 * 2, x3 * 2
        a2 = Fraction(a, 2); y1, y2, y3 = a2 * x1 + b, a2 * x2 + b, a2 * x3 + b
        a = a2
    nm_ = "거리" if st[1] == "km" else ("시간" if st[1] == "분" else "무게")
    return P(f"{st[0]} {J('y' + st[2], '은는')} {nm_} x{st[1]}의 일차함수입니다. x={x1}일 때 y={N(int(y1))}, x={x2}일 때 y={N(int(y2))}입니다. x={x3}일 때 y의 값을 구하세요.",
             f"{x1}x+y={int(y1)}, {x2}x+y={int(y2)}", f"{N(int(y3))}{st[2]}", "직선의 방정식 활용", xdef="기울기 x, 절편 y")


# ---------- Part 4 원의 방정식 ----------
def c2_4_1(r):
    a, b = r.randint(-4, 4), r.randint(-4, 4)
    r2 = r.choice([1, 4, 9, 16, 25, 2, 5, 8, 10, 13])
    A, B, C = -2 * a, -2 * b, a * a + b * b - r2
    eq = "x²+y²" + term(A, "x") + term(B, "y") + term(C, "") + "=0"
    st = r.choice(["스프링클러가 물을 뿌리는 범위의 경계가", "원형 무대의 둘레가", "원형 분수대의 테두리가"])
    return P(f"좌표평면에서 {st} 원 {eq}입니다. 이 원의 중심의 좌표와 반지름의 길이를 구하세요.",
             circ_str(a, b, r2), f"중심 {pt(a, b)}, 반지름 {sq(r2)}", "원의 중심과 반지름")


def c2_4_2(r):
    while True:
        M = rnd_pt(r, -3, 3); v = (r.randint(-3, 3), r.randint(-3, 3))
        if v != (0, 0):
            break
    A = (M[0] - v[0], M[1] - v[1]); B = (M[0] + v[0], M[1] + v[1])
    r2 = v[0] ** 2 + v[1] ** 2
    return P(f"두 점 A{pt(*A)}, {JP('B' + pt(*B), '을를')} 지름의 양 끝점으로 하는 원의 방정식을 구하세요.",
             f"중심 {pt(*M)}, 반지름²={r2}", circ_str(M[0], M[1], r2), "지름이 주어진 원",
             coord_svg([("A", *A), ("B", *B)], segs=[(A, B)], circ=(M[0], M[1], r2 ** 0.5)))


def c2_4_3(r):
    while True:
        a, b = r.randint(-5, 5), r.randint(-5, 5)
        if a and b and abs(a) != abs(b):
            break
    ax = r.choice(["x축", "y축"])
    rr = abs(b) if ax == "x축" else abs(a)
    st = r.choice(["", "원형 분수대의 테두리가 "])
    q = (f"중심이 {pt(a, b)}이고 {ax}에 접하는 원의 방정식을 구하세요." if not st else
         f"좌표평면에서 {st}중심이 {pt(a, b)}이고 {ax}에 접하는 원입니다. 이 원의 방정식을 구하세요.")
    return P(q, f"반지름=|{'y' if ax == 'x축' else 'x'}좌표|={rr}", circ_str(a, b, rr * rr), "축에 접하는 원")


def c2_4_4(r):
    a, b, d = r.choice([(3, 4, 5), (4, 3, 5), (3, -4, 5), (4, -3, 5)])
    rr = r.randint(1, 4)
    st = r.choice(["레이더가 감지하는 범위의 경계", "등대 불빛이 닿는 범위의 경계", "스피커 소리가 들리는 범위의 경계"])
    k = r.randint(0, 1)
    line = term(a, "x", True) + term(b, "y") + "+k=0"
    if k == 0:
        return P(f"{st}가 원 x²+y²={rr*rr}입니다. 직선 {JP(line, '이가')} 이 원에 접할 때, 양수 k의 값을 구하세요.",
                 f"x/{d}={rr}", f"{d*rr}", "원과 직선(접선)", xdef="k를 x로")
    return P(f"{st}가 원 x²+y²={rr*rr}입니다. 직선 {JP(line, '이가')} 이 원과 서로 다른 두 점에서 만나도록 하는 정수 k의 개수를 구하세요.",
             f"|k|/{d}<{rr} → -{d*rr}<k<{d*rr}", f"{2*d*rr-1}개", "원과 직선의 위치")


def c2_4_5(r):
    dx, dy, d = r.choice([(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13), (1, 1, 0), (1, 2, 0), (2, 1, 0)])
    a, b = dx * r.choice([1, -1]), dy * r.choice([1, -1])
    r2 = a * a + b * b
    tl = term(a, "x", True) + term(b, "y") + f"={r2}"
    return P(f"원 x²+y²={r2} 위의 점 {pt(a, b)}에서 원에 그은 접선의 방정식을 구하세요.",
             f"{S(a)}x+{S(b)}y={r2}", tl, "원의 접선")


def c2_4_6(r):
    dx, dy, d = r.choice(TRIPLES)
    a, b = r.randint(-2, 2), r.randint(-2, 2)
    p, q = a + dx * r.choice([1, -1]), b + dy * r.choice([1, -1])
    rr = r.randint(1, d - 1)
    st = r.choice(["원형 호수의 산책로", "원형 공원의 울타리", "원형 트랙"])
    return P(f"{J(st, '이가')} 원 {circ_str(a, b, rr*rr)}이고, 집은 점 {pt(p, q)}에 있습니다. 집에서 {st} 위의 점까지 거리의 최솟값과 최댓값을 구하세요.",
             f"중심까지 거리 √({dx*dx}+{dy*dy})={d}, {d}-{rr}, {d}+{rr}", f"최솟값 {d-rr}, 최댓값 {d+rr}", "원 위의 점까지 거리",
             coord_svg([("집", p, q)], circ=(a, b, rr), dseg=[((a, b), (p, q))]))


# ---------- Part 5 도형의 이동 ----------
def c2_5_1(r):
    a, b = rnd_pt(r, -4, 5)
    m, n = r.randint(-5, 5), r.randint(-5, 5)
    while m == 0 or n == 0:
        m, n = r.randint(-5, 5), r.randint(-5, 5)
    k = r.randint(0, 1)
    if k == 0:
        st = r.choice(["로봇 청소기", "드론", "게임 캐릭터"])
        return P(f"{J(st, '이가')} 점 {pt(a, b)}에서 x축 방향으로 {m}만큼, y축 방향으로 {n}만큼 평행이동하였습니다. 이동한 뒤의 위치를 구하세요.",
                 f"({a}+{S(m)}, {b}+{S(n)})", pt(a + m, b + n), "점의 평행이동")
    c, d = rnd_pt(r, -4, 5)
    return P(f"점 {JP(pt(a, b), '을를')} 점 {JP(pt(a+m, b+n), '으로')} 옮기는 평행이동에 의하여 점 {JP(pt(c, d), '이가')} 옮겨지는 점의 좌표를 구하세요.",
             f"x축 {m}, y축 {n} 이동", pt(c + m, d + n), "점의 평행이동")


def c2_5_2(r):
    m, n = r.randint(-4, 4), r.randint(-4, 4)
    while m == 0 or n == 0:
        m, n = r.randint(-4, 4), r.randint(-4, 4)
    k = r.randint(0, 1)
    if k == 0:
        a, b = r.randint(-3, 3), r.randint(-3, 3); r2 = r.choice([1, 4, 9, 16, 5])
        return P(f"원 {JP(circ_str(a, b, r2), '을를')} x축 방향으로 {m}만큼, y축 방향으로 {n}만큼 평행이동한 원의 방정식을 구하세요.",
                 f"중심 {pt(a, b)} → {pt(a+m, b+n)}", circ_str(a + m, b + n, r2), "원의 평행이동")
    s, c = r.choice([-3, -2, -1, 1, 2, 3]), r.randint(-4, 4)
    return P(f"직선 {JP(line_str(s, c, False), '을를')} x축 방향으로 {m}만큼, y축 방향으로 {n}만큼 평행이동한 직선의 방정식을 구하세요.",
             f"y-{S(n)}={s}(x-{S(m)})+{S(c)}", line_str(s, c - s * m + n), "직선의 평행이동")


SYM = [("x축", lambda a, b: (a, -b)), ("y축", lambda a, b: (-a, b)), ("원점", lambda a, b: (-a, -b)), ("직선 y=x", lambda a, b: (b, a))]


def c2_5_3(r):
    while True:
        a, b = rnd_pt(r, -5, 6)
        if a and b and a != b:
            break
    k = r.randint(0, 1)
    if k == 0:
        n1, f1 = r.choice(SYM)
        return P(f"점 {JP(pt(a, b), '을를')} {n1}에 대하여 대칭이동한 점의 좌표를 구하세요.",
                 f"{n1} 대칭", pt(*f1(a, b)), "점의 대칭이동")
    (n1, f1), (n2, f2) = r.sample(SYM, 2)
    return P(f"점 {JP(pt(a, b), '을를')} {n1}에 대하여 대칭이동한 후, 다시 {n2}에 대하여 대칭이동한 점의 좌표를 구하세요.",
             f"{pt(a, b)} → {pt(*f1(a, b))} → {pt(*f2(*f1(a, b)))}", pt(*f2(*f1(a, b))), "점의 대칭이동")


def c2_5_4(r):
    while True:
        a1, b1 = r.randint(-4, 3), r.randint(1, 5)
        a2, b2 = r.randint(a1 + 1, 7), r.randint(1, 5)
        d2 = (a2 - a1) ** 2 + (b1 + b2) ** 2
        if a2 - a1 >= 2:
            break
    st = r.choice(["집 A에서 강가(x축)에 들렀다가 학교 B", "캠핑장 A에서 강가(x축)에서 물을 떠서 텐트 B", "A 지점에서 x축 위 도로의 한 점 P를 거쳐 B 지점"])
    return P(f"{RO(st)} 가려고 합니다. A{pt(a1, b1)}, B{pt(a2, b2)}일 때, 가장 짧은 거리를 구하세요.",
             f"A'({a1}, {-b1}) → A'B²=({a2}-{S(a1)})²+({b2}+{b1})²={d2}", sq(d2), "최단 거리",
             coord_svg([("A", a1, b1), ("B", a2, b2), ("A'", a1, -b1)], dseg=[((a1, -b1), (a2, b2))]))


def c2_5_5(r):
    m = r.choice([-3, -2, -1, 1, 2, 3, 4]); c = r.choice([-4, -3, -2, -1, 1, 2, 3, 5])
    n1 = r.choice(["직선 y=x", "x축", "y축", "원점"])
    res = {"직선 y=x": (Fraction(1, m), Fraction(-c, m)), "x축": (-m, -c), "y축": (-m, c), "원점": (m, -c)}[n1]
    how = {"직선 y=x": "x 대신 y, y 대신 x", "x축": "y 대신 -y", "y축": "x 대신 -x", "원점": "x 대신 -x, y 대신 -y"}[n1]
    return P(f"직선 {JP(line_str(m, c, False), '을를')} {n1}에 대하여 대칭이동한 직선의 방정식을 구하세요.",
             f"{how} 대입", line_str(*res), "직선의 대칭이동")


# ---------- Part 6 집합 ----------
def c2_6_1(r):
    st = r.choice([("축구", "농구", "좋아하는"), ("강아지", "고양이", "키우는"), ("수학 학원", "영어 학원", "다니는")])
    while True:
        N_ = r.randint(25, 36); a, b = r.randint(8, 22), r.randint(8, 22); c = r.randint(2, min(a, b) - 1)
        u = a + b - c
        if u < N_:
            break
    k = r.randint(0, 2)
    if k == 0:
        return P(f"한 반 {N_}명 중 {J(st[0], '을를')} {st[2]} 학생은 {a}명, {J(st[1], '을를')} {st[2]} 학생은 {b}명, 둘 다 {st[2]} 학생은 {c}명입니다. 둘 다 {st[2][:-1]}지 않는 학생은 몇 명일까요?",
                 f"n(A∪B)={a}+{b}-{c}={u}, {N_}-{u}", f"{N_-u}명", "원소의 개수")
    if k == 1:
        return P(f"한 반 {N_}명 중 {J(st[0], '을를')} {st[2]} 학생은 {a}명, {J(st[1], '을를')} {st[2]} 학생은 {b}명이고, 어느 것도 {st[2][:-1]}지 않는 학생은 {N_-u}명입니다. 둘 다 {st[2]} 학생은 몇 명일까요?",
                 f"{a}+{b}-x={u}", f"{c}명", "원소의 개수", xdef="둘 다 x명")
    return P(f"한 반 {N_}명 중 {J(st[0], '을를')} {st[2]} 학생은 {a}명, {J(st[1], '을를')} {st[2]} 학생은 {b}명, 둘 다 {st[2]} 학생은 {c}명입니다. 둘 중 하나만 {st[2]} 학생은 몇 명일까요?",
             f"({a}-{c})+({b}-{c})", f"{a+b-2*c}명", "원소의 개수")


def c2_6_2(r):
    st = r.choice([("A: 버스 이용", "B: 지하철 이용"), ("A: 수학 동아리", "B: 과학 동아리"), ("A: 아침 운동", "B: 저녁 운동")])
    while True:
        N_ = r.randint(30, 50); a, b = r.randint(10, 30), r.randint(10, 30); c = r.randint(3, min(a, b) - 2)
        if a + b - c < N_:
            break
    fig = table_rows_html([["전체 U", f"{N_}명"], [st[0], f"{a}명"], [st[1], f"{b}명"], ["A∩B", f"{c}명"]])
    k = r.randint(0, 2)
    if k == 0:
        return P("표는 학생들을 조사한 결과입니다. n(A-B)를 구하세요.", f"{a}-{c}", f"{a-c}", "원소의 개수(표)", fig)
    if k == 1:
        return P("표는 학생들을 조사한 결과입니다. n(A<sup>C</sup>∩B<sup>C</sup>)를 구하세요.",
                 f"{N_}-({a}+{b}-{c})", f"{N_-a-b+c}", "원소의 개수(표)", fig)
    return P("표는 학생들을 조사한 결과입니다. n(A∪B)를 구하세요.", f"{a}+{b}-{c}", f"{a+b-c}", "원소의 개수(표)", fig)


def c2_6_3(r):
    st = r.choice([("피자 토핑", "가지"), ("아이스크림 재료", "가지"), ("샌드위치 재료", "가지")])
    n = r.randint(5, 9); a = r.randint(1, 2); b = r.randint(0, 2)
    cnt = 2 ** (n - a - b)
    cond = f"그중 {a}가지는 반드시 넣고" + (f", {b}가지는 넣지 않으려고" if b else " 싶어")
    return P(f"서로 다른 {st[0]} {n}{st[1]}에서 몇 가지를 고르려고 합니다. {cond} 합니다. 고르는 방법의 수를 부분집합의 개수로 구하세요.",
             f"2^({n}-{a}{'-' + str(b) if b else ''})", f"{cnt}가지", "부분집합의 개수")


def c2_6_4(r):
    n = r.randint(10, 20)
    p, q = r.sample([2, 3, 4, 5], 2)
    U = range(1, n + 1)
    A = {x for x in U if x % p == 0}; B = {x for x in U if x % q == 0}
    k = r.randint(0, 2)
    nm_, res, how = [("A∩B", A & B, "공통인 원소"), ("A∪B", A | B, "모든 원소"), ("A-B", A - B, "A에만 있는 원소")][k]
    return P(f"1부터 {n}까지의 자연수 중 {p}의 배수의 집합을 A, {q}의 배수의 집합을 B라 할 때, 집합 {nm_}를 원소나열법으로 나타내세요.",
             f"{nm_}: {how}", setstr(res), "집합의 연산")


def c2_6_5(r):
    while True:
        N_ = r.randint(25, 40); a, b = r.randint(12, 30), r.randint(12, 30)
        if a + b > N_ and a < N_ and b < N_:
            break
    st = r.choice([("체험 학습 A", "체험 학습 B", "신청한"), ("사과", "배", "좋아하는"), ("방과후 수업 A", "방과후 수업 B", "듣는")])
    return P(f"학생 {N_}명 중 {J(st[0], '을를')} {st[2]} 학생은 {a}명, {J(st[1], '을를')} {st[2]} 학생은 {b}명입니다. 둘 다 {st[2]} 학생 수의 최댓값과 최솟값을 구하세요.",
             f"최대 min({a}, {b}), 최소 {a}+{b}-{N_}", f"최댓값 {min(a, b)}명, 최솟값 {a+b-N_}명", "원소 개수의 최대·최소")


# ---------- Part 7 명제 ----------
def c2_7_1(r):
    a, b = sorted(r.sample(range(-3, 9), 2))
    k = r.randint(0, 1)
    if k == 0:
        return P(f"명제 '{a}≤x≤{b}이면 x≤k이다.'가 참이 되도록 하는 정수 k의 최솟값을 구하세요. (진리집합의 포함 관계를 생각하세요.)",
                 f"P⊂Q → {b}≤k", f"{b}", "진리집합")
    s, p = a + b, a * b
    poly = "x²" + term(-s, "x") + term(p, "")
    return P(f"명제 '{poly}≤0이면 x≥k이다.'가 참이 되도록 하는 정수 k의 최댓값을 구하세요.",
             f"{poly}≤0", f"{a}", "진리집합")


def c2_7_2(r):
    a, b = r.sample(range(1, 9), 2)
    k = r.randint(0, 3)
    if k == 0:
        p, q = f"x&gt;{a}", f"x&gt;{b}"
        ans = "충분조건" if a > b else "필요조건"
        why = f"{'p⇒q' if a > b else 'q⇒p'}"
    elif k == 1:
        p, q = f"x={a}", f"x²={a*a}"
        ans, why = "충분조건", "p⇒q, q⇏p (x=-" + str(a) + ")"
    elif k == 2:
        p, q = f"x²={a*a}", f"x={a}"
        ans, why = "필요조건", "q⇒p"
    else:
        p, q = f"|x|&lt;{a}", f"-{a}&lt;x&lt;{a}"
        ans, why = "필요충분조건", "p⇔q"
    return P(f"두 조건 p: {p}, q: {q}에 대하여 p는 q이기 위한 무슨 조건인지 쓰세요. (충분조건, 필요조건, 필요충분조건 중)",
             why, ans, "필요·충분조건")


LIFE = [("비가 오면", "운동장이 젖는다", "운동장이 젖지 않으면", "비가 오지 않는다"),
        ("서울에 살면", "한국에 산다", "한국에 살지 않으면", "서울에 살지 않는다"),
        ("정사각형이면", "직사각형이다", "직사각형이 아니면", "정사각형이 아니다"),
        ("6의 배수이면", "3의 배수이다", "3의 배수가 아니면", "6의 배수가 아니다"),
        ("감기에 걸리면", "열이 난다", "열이 나지 않으면", "감기에 걸리지 않은 것이다")]


def c2_7_3(r):
    k = r.randint(0, 2)
    if k == 0:
        p, q, nq, np_ = r.choice(LIFE)
        return P(f"명제 '{p} {q}.'의 대우를 쓰세요.", "대우: ~q이면 ~p", f"{nq} {np_}.", "대우")
    a = r.randint(1, 9)
    if k == 1:
        return P(f"명제 'x={a}이면 x²={a*a}이다.'의 대우를 쓰고, 참·거짓을 판별하세요.",
                 "대우: ~q이면 ~p, 원래 명제와 참·거짓이 같다", f"x²≠{a*a}이면 x≠{a}이다. (참)", "대우")
    b = r.randint(a + 1, 12)
    return P(f"명제 'x&gt;{b}이면 x&gt;{a}이다.'의 대우를 쓰고, 참·거짓을 판별하세요.",
             "대우: ~q이면 ~p", f"x≤{a}이면 x≤{b}이다. (참)", "대우")


def c2_7_4(r):
    while True:
        s, t = r.randint(1, 3), r.randint(1, 3)
        L, R = r.randint(-5, 0), r.randint(2, 8)
        lo, hi = L + s, R - t
        if lo <= hi:
            break
    return P(f"두 조건 p: a-{s}≤x≤a+{t}, q: {L}≤x≤{R}에 대하여 p가 q이기 위한 충분조건이 되도록 하는 실수 a의 값의 범위를 구하세요.",
             f"x-{s}≥{L}, x+{t}≤{R}", f"{lo}≤a≤{hi}", "충분조건과 범위", xdef="a를 x로")


def c2_7_5(r):
    k = r.randint(2, 12)
    t = r.randint(0, 1)
    if t == 0:
        st = r.choice(["직사각형 모양 꽃밭", "직사각형 모양 텃밭", "직사각형 모양 주차장"])
        return P(f"넓이가 {k*k}m²인 {st}의 둘레에 울타리를 치려고 합니다. 산술평균과 기하평균의 관계를 이용하여 울타리 길이의 최솟값을 구하세요.",
                 f"x+{k*k}/x≥2√{k*k}={2*k}", f"{4*k}m", "산술·기하평균")
    return P(f"x&gt;0일 때, x+{k*k}/x의 최솟값과 그때의 x의 값을 구하세요. (산술평균과 기하평균의 관계 이용)",
             f"x+{k*k}/x≥2√(x×{k*k}/x)={2*k}", f"최솟값 {2*k}, x={k}", "산술·기하평균")


def c2_7_6(r):
    n = r.randint(4, 8); m = r.randint(n + 1, n + 10)
    k = r.randint(0, 1)
    U = setstr(range(1, n + 1))
    if k == 0:
        return P(f"전체집합 U={U}에서 명제 '모든 x에 대하여 x+k≤{m}이다.'가 참이 되도록 하는 정수 k의 최댓값을 구하세요.",
                 f"{n}+x≤{m}", f"{m-n}", "모든·어떤", xdef="k를 x로")
    return P(f"전체집합 U={U}에서 명제 '어떤 x에 대하여 x+k&gt;{m}이다.'가 참이 되도록 하는 정수 k의 최솟값을 구하세요.",
             f"{n}+x>{m}", f"{m-n+1}", "모든·어떤", xdef="k를 x로")


# ---------- Part 8 함수 ----------
def c2_8_1(r):
    k = r.randint(0, 2)
    if k == 0:
        n, m = r.randint(2, 4), r.randint(2, 4)
        return P(f"학생 {n}명이 동아리 {m}개 중 각각 한 곳에 가입하려고 합니다. 학생마다 동아리를 하나씩 정하는 방법(함수)의 수를 구하세요.",
                 f"{m}^{n}", f"{m**n}가지", "함수의 개수")
    if k == 1:
        n = r.randint(2, 4); m = r.randint(n + 1, 6)
        return P(f"학생 {n}명이 자리 {m}개 중 서로 다른 자리에 하나씩 앉는 방법(일대일함수)의 수를 구하세요.",
                 f"{m}P{n}", f"{perm(m, n)}가지", "일대일함수의 개수")
    n = r.randint(3, 6)
    return P(f"원소가 {n}개인 두 집합 X, Y에 대하여 X에서 Y로의 일대일대응의 개수를 구하세요.",
             f"{n}!", f"{factorial(n)}개", "일대일대응의 개수")


def c2_8_2(r):
    while True:
        a = r.choice([-3, -2, -1, 1, 2, 3]); b = r.randint(-5, 5)
        p = r.randint(-2, 2); q = p + r.randint(1, 4)
        if b != 0:
            break
    ys = sorted([a * p + b, a * q + b])
    y1 = a * p + b; y2 = a * q + b
    return P(f"X=｛x | {p}≤x≤{q}｝에서 Y=｛y | {ys[0]}≤y≤{ys[1]}｝로의 함수 f(x)=ax+b가 일대일대응이고 a{'&gt;' if a > 0 else '&lt;'}0일 때, 상수 a, b의 값을 구하세요.".replace("｛", LB).replace("｝", RB),
             f"{p}x+y={y1}, {q}x+y={y2}", f"a={a}, b={b}", "일대일대응", xdef="a를 x, b를 y로")


def c2_8_3(r):
    n = r.randint(5, 9); k = r.randint(3, 4)
    X = list(range(1, n + 1))
    st = r.choice(["나머지", "제곱의 일의 자리"])
    if st == "나머지":
        img = {x % k for x in X}
        return P(f"X={setstr(X)}에 대하여 함수 f(x)는 x를 {k}로 나눈 나머지입니다. f의 치역을 구하세요.",
                 f"f(1), f(2), …, f({n}) 계산", setstr(img), "치역")
    img = {(x * x) % 10 for x in X}
    return P(f"X={setstr(X)}에 대하여 함수 f(x)는 x²의 일의 자리 숫자입니다. f의 치역을 구하세요.",
             f"f(1), f(2), …, f({n}) 계산", setstr(img), "치역")


def c2_8_4(r):
    k = r.randint(0, 1)
    if k == 0:
        a, b = r.randrange(1000, 3001, 500), r.randrange(300, 1001, 100)
        t = 30 + 10 * r.randint(1, 9)
        return P(f"주차장 요금 f(t)는 처음 30분까지 {N(a)}원이고, 그 뒤로 10분마다 {N(b)}원씩 더해집니다. {t}분 주차했을 때 f({t})의 값을 구하세요.",
                 f"{a}+{b}×({t}-30)÷10", f"{N(a + b*(t-30)//10)}원", "함숫값 활용")
    a, b = r.randrange(3000, 5001, 500), r.randrange(500, 1501, 500)
    w = 2 + r.randint(1, 8)
    return P(f"택배 요금 f(x)는 무게가 2kg까지 {N(a)}원이고, 2kg을 넘으면 1kg마다 {N(b)}원씩 더해집니다. 무게가 {w}kg일 때 f({w})의 값을 구하세요.",
             f"{a}+{b}×({w}-2)", f"{N(a + b*(w-2))}원", "함숫값 활용")


def c2_8_5(r):
    while True:
        a = r.choice([-3, -2, 2, 3, 4, 5]); b = r.randint(-10, 20)
        p, q = r.sample(range(0, 6), 2); s = r.randint(6, 10)
        if b:
            break
    return P(f"일차함수 f(x)=ax+b에 대하여 f({p})={a*p+b}, f({q})={a*q+b}일 때, f({s})의 값을 구하세요.",
             f"{p}x+y={a*p+b}, {q}x+y={a*q+b}", f"{a*s+b}", "함숫값", xdef="a를 x, b를 y로")


# ---------- Part 9 합성함수와 역함수 ----------
def c2_9_1(r):
    Pr = r.randrange(20000, 60001, 5000); c = r.randrange(2000, 5001, 1000); p = r.choice([10, 20])
    gf = (Pr - c) * (100 - p) // 100; fg = Pr * (100 - p) // 100 - c
    st = r.choice(["운동화", "가방", "헤드폰"])
    return P(f"{st} 정가 x원에 대해 {N(c)}원 할인 쿠폰은 f(x)=x-{c}, {p}% 할인은 g(x)={Fp(Fraction(100-p, 100))}x입니다. 정가 {N(Pr)}원일 때 (g∘f)(x)와 (f∘g)(x)의 값을 구하세요.",
             f"g(f({Pr}))=g({Pr-c}), f(g({Pr}))=f({Pr*(100-p)//100})", f"(g∘f) {N(gf)}원, (f∘g) {N(fg)}원", "합성함수 활용")


def c2_9_2(r):
    a, b, c = r.choice([-2, -1, 2, 3]), r.randint(-4, 4), r.randint(-5, 5)
    k = r.randint(-3, 3)
    f = lambda x: a * x + b; g = lambda x: x * x + c
    fs = "f(x)=" + term(a, "x", True) + term(b, ""); gs = "g(x)=x²" + term(c, "")
    t = r.randint(0, 1)
    if t == 0:
        return P(f"두 함수 {fs}, {gs}에 대하여 (g∘f)({k})의 값을 구하세요.",
                 f"f({k})={f(k)} → g({f(k)})", f"{g(f(k))}", "합성함수")
    return P(f"두 함수 {fs}, {gs}에 대하여 (f∘g)({k})의 값을 구하세요.",
             f"g({k})={g(k)} → f({g(k)})", f"{f(g(k))}", "합성함수")


def c2_9_3(r):
    k = r.randint(0, 2)
    if k == 0:
        C = 5 * r.randint(-4, 8)
        Fv = 9 * C // 5 + 32
        return P(f"섭씨온도 x℃를 화씨온도로 바꾸는 함수는 f(x)=9/5x+32입니다. f<sup>-1</sup>({Fv})의 값, 즉 화씨 {Fv}°F는 섭씨 몇 ℃일까요?",
                 f"9/5x+32={Fv}", f"{C}℃", "역함수 활용")
    if k == 1:
        a, b = r.randrange(800, 1201, 100), r.randrange(3000, 4801, 200); d = r.randint(2, 15)
        return P(f"x km를 가는 택시 요금이 f(x)={a}x+{b}(원)입니다. f<sup>-1</sup>({a*d+b})의 값, 즉 요금이 {N(a*d+b)}원일 때 간 거리를 구하세요.",
                 f"{a}x+{b}={a*d+b}", f"{d}km", "역함수 활용")
    a = r.randrange(1200, 1501, 50); b = r.randrange(1000, 5001, 1000); d = 10 * r.randint(1, 30)
    return P(f"x달러로 바꾸는 데 필요한 돈이 f(x)={a}x+{b}(원)입니다. f<sup>-1</sup>({a*d+b})의 값, 즉 {N(a*d+b)}원으로 바꿀 수 있는 달러를 구하세요.",
             f"{a}x+{b}={a*d+b}", f"{d}달러", "역함수 활용")


def c2_9_4(r):
    a = r.choice([-4, -3, -2, 2, 3, 4, 5]); b = r.randint(-6, 6)
    while b == 0:
        b = r.randint(-6, 6)
    return P(f"함수 {line_str(a, b, False)}의 역함수를 y=mx+n 꼴로 구하세요.",
             f"x={a}y{'+' if b > 0 else '-'}{abs(b)} → y=(x{'-' if b > 0 else '+'}{abs(b)})/{S(a)}",
             line_str(Fraction(1, a), Fraction(-b, a)), "역함수 구하기")


def c2_9_5(r):
    p = r.choice([2, 3, -2]); q = r.choice([-3, -2, -1, 1, 2, 3])
    b = r.choice([-3, -2, 2, 3, 4]); a = r.randint(-5, 5)
    M, K = p * b, p * q + a
    fs = "f(x)=" + term(p, "x", True) + "+a"; gs = "g(x)=bx" + term(q, "")
    return P(f"두 함수 {fs}, {gs}에 대하여 (f∘g)(x)={term(M, 'x', True)}{term(K, '') or '+0'}일 때, 상수 a, b의 값을 구하세요.",
             f"{p}x={M}, {p*q}+y={K}", f"a={a}, b={b}", "합성함수의 조건", xdef="b를 x, a를 y로")


# ---------- Part 10 유리함수와 무리함수 ----------
def c2_10_1(r):
    p, q = r.randint(-4, 4), r.randint(-4, 4)
    k = r.choice([-4, -3, -2, -1, 1, 2, 3, 5])
    num = term(q, "x", True) + term(k - p * q, "", q == 0) if (q or k - p * q) else "0"
    den = "x" + term(-p, "")
    return P(f"유리함수 y={frac_(num, den)}의 그래프의 점근선의 방정식을 구하세요.",
             f"y={k}/({den})+{S(q)}", f"x={p}, y={q}", "점근선")


def frac_(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def hyper_pts(k, p, q, lo, hi):
    parts = []
    for side in (-1, 1):
        ps = []
        for i in range(1, 80):
            dx = side * (0.05 + i * 0.12)
            x = p + dx; y = q + k / dx
            if lo - 3 <= y <= hi + 3 and lo - 3 <= x <= hi + 3:
                ps.append((x, y))
        parts.append(sorted(ps))
    return parts


def c2_10_2(r):
    k = r.randint(0, 1)
    if k == 0:
        while True:
            c, m = r.randrange(500, 3001, 500), r.randrange(1000, 5001, 500)
            C = r.randrange(100000, 1000001, 50000)
            if m > c:
                break
        n = -(-C // (m - c))
        st = r.choice(["티셔츠", "머그컵", "에코백"])
        return P(f"{st}를 만드는 데 기계 값 {N(C)}원과 한 개당 재료비 {N(c)}원이 듭니다. 한 개당 평균 비용 ({C}+{c}x)/x원이 {N(m)}원 이하가 되려면 최소 몇 개를 만들어야 할까요?",
                 f"{C}+{c}x≤{m}x", f"{N(n)}개", "유리함수 활용")
    s = r.choice([10, 20, 30]); p = r.choice([2, 4, 5])
    w = r.randrange(50, 100 * s // p - s - 10, 10)
    x = 100 * s // p - s - w
    return P(f"소금 {s}g이 녹은 소금물 {s+w}g에 물 x g을 더 넣으면 농도가 {100*s}/({s+w}+x)%입니다. 농도가 {p}% 이하가 되려면 물을 최소 몇 g 넣어야 할까요?",
             f"{100*s}≤{p}({s+w}+x)", f"{x}g", "유리함수 활용")


def c2_10_3(r):
    p, q = r.randint(-3, 3), r.randint(-3, 3)
    k = r.choice([-3, -2, -1, 1, 2, 3])
    lo, hi = min(p, q) - 4, max(p, q) + 4
    pt1 = (p + 1, q + k)
    fig = coord_svg([("P", *pt1)], vl=[p], hl=[q], curve=hyper_pts(k, p, q, lo, hi), box=(p - 4, p + 4, q - 4, q + 4))
    ans = f"y={'-' if k < 0 else ''}{frac_(abs(k), 'x' + term(-p, ''))}{term(q, '')}"
    return P(f"그림은 점근선이 x={p}, y={q}이고 점 {JP('P' + pt(*pt1), '을를')} 지나는 유리함수 y=k/(x-p)+q의 그래프입니다. 이 함수의 식을 구하세요.",
             f"{q+k}=x/({p+1}-{S(p)})+{S(q)}", ans, "유리함수의 식", fig, xdef="k를 x로")


def c2_10_4(r):
    a = r.choice([-3, -2, -1, 1, 2, 3]); b = r.randint(-6, 6); c = r.randint(-4, 4)
    sgn = r.choice([1, -1])
    inside = term(a, "x", True) + term(b, "")
    x0 = Fraction(-b, a)
    dom = f"x≥{Fp(x0)}" if a > 0 else f"x≤{Fp(x0)}"
    rng = f"y≥{c}" if sgn > 0 else f"y≤{c}"
    return P(f"무리함수 y={'' if sgn > 0 else '-'}√({inside}){term(c, '')}의 정의역과 치역을 구하세요.",
             f"{inside}≥0", f"정의역 {dom}, 치역 {rng}", "정의역과 치역")


def c2_10_5(r):
    k = r.randint(0, 1)
    if k == 0:
        t = r.randint(1, 6)
        st = r.choice(["공", "사과", "돌멩이"])
        return P(f"높이 h m에서 떨어뜨린 {st}가 땅에 닿을 때까지 걸리는 시간은 √(h/5)초입니다. {st}가 {t}초 만에 땅에 닿았다면 높이는 몇 m일까요?".replace("공가", "공이"),
                 f"x/5={t*t}", f"{5*t*t}m", "무리함수 활용", xdef="높이 x m")
    v = 10 * r.randint(1, 5)
    return P(f"높이 h m에서 떨어진 물체가 땅에 닿는 순간의 속력은 √(20h) m/s입니다. 속력이 {v} m/s였다면 높이는 몇 m일까요?",
             f"20x={v*v}", f"{v*v//20}m", "무리함수 활용", xdef="높이 x m")


def c2_10_6(r):
    a = r.randint(1, 4); m = r.randint(1, 3)
    p, q = r.choice([-3, -2, -1, 1, 2, 3]), r.choice([-3, -2, -1, 1, 2, 3])
    d = a * m * m
    s, t = p + d, q + a * m
    return P(f"y=√(ax)(a&gt;0)의 그래프를 x축 방향으로 {p}만큼, y축 방향으로 {q}만큼 평행이동하면 점 {JP(pt(s, t), '을를')} 지납니다. 상수 a의 값을 구하세요.",
             f"{t}=√(x({s}-{S(p)}))+{S(q)} → {d}x={(a*m)**2}", f"{a}", "무리함수의 이동", xdef="a를 x로")


UNITS = [
    ("두 점 사이의 거리", "√((x₂-x₁)²+(y₂-y₁)²), 같은 거리는 제곱해서 비교!", [c2_1_1, c2_1_2, c2_1_3, c2_1_4, c2_1_5]),
    ("선분의 내분점과 무게중심", "m:n 내분점은 (mx₂+nx₁)/(m+n), 무게중심은 평균", [c2_2_1, c2_2_2, c2_2_3, c2_2_4, c2_2_5]),
    ("직선의 방정식", "평행은 기울기 같게, 수직은 기울기 곱 -1", [c2_3_1, c2_3_2, c2_3_3, c2_3_4, c2_3_5, c2_3_6]),
    ("원의 방정식", "(x-a)²+(y-b)²=r², 중심~직선 거리와 r 비교", [c2_4_1, c2_4_2, c2_4_3, c2_4_4, c2_4_5, c2_4_6]),
    ("도형의 이동", "평행이동은 더하기, 대칭이동은 부호·자리 바꾸기", [c2_5_1, c2_5_2, c2_5_3, c2_5_4, c2_5_5]),
    ("집합", "n(A∪B)=n(A)+n(B)-n(A∩B), 벤다이어그램부터!", [c2_6_1, c2_6_2, c2_6_3, c2_6_4, c2_6_5]),
    ("명제", "p⇒q 참이면 p는 충분조건, q는 필요조건", [c2_7_1, c2_7_2, c2_7_3, c2_7_4, c2_7_5, c2_7_6]),
    ("함수", "일대일대응은 치역=공역, 서로 다른 x에 다른 y", [c2_8_1, c2_8_2, c2_8_3, c2_8_4, c2_8_5]),
    ("합성함수와 역함수", "(g∘f)(x)=g(f(x)), 역함수는 x와 y를 바꿔 풀기", [c2_9_1, c2_9_2, c2_9_3, c2_9_4, c2_9_5]),
    ("유리함수와 무리함수", "y=k/(x-p)+q 점근선 x=p, y=q / √ 안은 0 이상", [c2_10_1, c2_10_2, c2_10_3, c2_10_4, c2_10_5, c2_10_6]),
]
