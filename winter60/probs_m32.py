# 중3-2 문장제 템플릿 (2022 개정): 삼각비, 원의 성질, 대푯값과 산포도, 상관관계
import math
from common import *


# ---------------- 도우미 ----------------
def surd(n):
    a, b, k = 1, n, 2
    while k * k <= b:
        while b % (k * k) == 0:
            b //= k * k
            a *= k
        k += 1
    return a, b


def rs(c, n):
    """c√n 간단히 (c 정수)"""
    a, b = surd(n)
    k = c * a
    if b == 1:
        return str(k)
    if k == 1:
        return f"√{b}"
    return f"{k}√{b}"


def lin(a, b, v="x"):
    s = v if a == 1 else f"{a}{v}"
    if b > 0:
        s += f"+{b}"
    elif b < 0:
        s += f"-{-b}"
    return s


def fr(x):
    return F(Fraction(x), mixed=False)


TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (12, 16, 20), (20, 21, 29)]

# 특수각 삼각비: (계수, 근호 안)
SP = {("sin", 30): (Fraction(1, 2), 1), ("sin", 45): (Fraction(1, 2), 2), ("sin", 60): (Fraction(1, 2), 3),
      ("cos", 30): (Fraction(1, 2), 3), ("cos", 45): (Fraction(1, 2), 2), ("cos", 60): (Fraction(1, 2), 1),
      ("tan", 30): (Fraction(1, 3), 3), ("tan", 45): (Fraction(1), 1), ("tan", 60): (Fraction(1), 3)}
SPS = {("sin", 30): "1/2", ("sin", 45): "√2/2", ("sin", 60): "√3/2", ("cos", 30): "√3/2", ("cos", 45): "√2/2",
       ("cos", 60): "1/2", ("tan", 30): "√3/3", ("tan", 45): "1", ("tan", 60): "√3"}


def sp_len(L, f, ang):
    """L×(특수각 삼각비) 를 a√b 꼴로. L은 계수 분모의 배수로 뽑을 것"""
    c, b = SP[(f, ang)]
    v = c * L
    assert v.denominator == 1
    return rs(int(v), b)


def pick_L(r, f, ang, lo, hi):
    d = SP[(f, ang)][0].denominator
    return d * r.randint(max(1, lo // d), max(1, hi // d))


# 삼각비 표 (소수 둘째 자리까지)
TB = {}
for _a in (20, 25, 35, 40, 50, 55, 65, 70):
    _t = math.radians(_a)
    TB[_a] = tuple(Decimal(f"{v:.2f}") for v in (math.sin(_t), math.cos(_t), math.tan(_t)))


def trig_table(r, ang):
    angs = sorted(r.sample([a for a in TB if a != ang], 2) + [ang])
    return table_html(["각", "sin", "cos", "tan"], [[f"{a}°"] + [str(v) for v in TB[a]] for a in angs])


def rt_svg(ac="", bc="", ab="", ang=""):
    """∠C=90°인 직각삼각형: A 왼쪽 아래, C 오른쪽 아래, B 오른쪽 위"""
    return (f'<svg viewBox="0 0 120 80" class="fig" style="width:32mm">'
            f'<polygon points="14,64 96,64 96,14" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<polyline points="90,64 90,58 96,58" fill="none" stroke="{DEEP}" stroke-width="0.8"/>'
            f'<path d="M28,64 A14,14 0 0 0 26,57" fill="none" stroke="{RED}" stroke-width="0.9"/>'
            f'<text x="8" y="70" font-size="7.5">A</text><text x="98" y="72" font-size="7.5">C</text><text x="98" y="12" font-size="7.5">B</text>'
            f'<text x="31" y="61" font-size="6.5" fill="{RED}">{ang}</text>'
            f'<text x="55" y="75" font-size="7" text-anchor="middle">{ac}</text>'
            f'<text x="99" y="42" font-size="7">{bc}</text>'
            f'<text x="50" y="34" font-size="7" text-anchor="end">{ab}</text></svg>')


def tri2_svg(a_lab, b_lab, ang):
    """두 변과 끼인각"""
    obt = ang > 90
    top = "28,14" if obt else "48,12"
    return (f'<svg viewBox="0 0 120 78" class="fig" style="width:32mm">'
            f'<polygon points="{"40,62" if obt else "14,62"} 104,62 {"10,16" if obt else "48,12"}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<text x="{70 if obt else 59}" y="73" font-size="7" text-anchor="middle">{a_lab}</text>'
            f'<text x="{14 if obt else 20}" y="{44 if obt else 34}" font-size="7" text-anchor="end">{b_lab}</text>'
            f'<text x="{43 if obt else 19}" y="58" font-size="6.5" fill="{RED}">{ang}°</text></svg>')


def para2_svg(a_lab, b_lab, ang):
    """평행사변형: 밑변 a, 옆변 b, 끼인각 표시"""
    ob = ang > 90
    return (f'<svg viewBox="0 0 130 72" class="fig" style="width:34mm">'
            f'<polygon points="{"40,58 108,58 78,12 10,12" if ob else "12,58 80,58 110,12 42,12"}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<text x="{74 if ob else 46}" y="69" font-size="7.5" text-anchor="middle">{a_lab}</text>'
            f'<text x="{19 if ob else 23}" y="38" font-size="7.5" text-anchor="end">{b_lab}</text>'
            f'<text x="{44 if ob else 22}" y="54" font-size="6.5" fill="{RED}">{ang}°</text></svg>')


def chord_svg(r_lab="", d_lab="", ab_lab=""):
    return (f'<svg viewBox="0 0 110 86" class="fig" style="width:28mm">'
            f'<circle cx="55" cy="40" r="32" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<line x1="30" y1="60" x2="80" y2="60" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<line x1="55" y1="40" x2="55" y2="60" stroke="{RED}" stroke-dasharray="2,1.5" stroke-width="1"/>'
            f'<line x1="55" y1="40" x2="80" y2="60" stroke="{BLUE}" stroke-width="1"/>'
            f'<polyline points="55,55 60,55 60,60" fill="none" stroke="{RED}" stroke-width="0.7"/>'
            f'<circle cx="55" cy="40" r="1.4" fill="#222"/><text x="50" y="38" font-size="7">O</text>'
            f'<text x="24" y="66" font-size="7">A</text><text x="82" y="66" font-size="7">B</text><text x="53" y="69" font-size="6.5">M</text>'
            f'<text x="69" y="47" font-size="6.5" fill="{BLUE}">{r_lab}</text>'
            f'<text x="45" y="53" font-size="6.5" fill="{RED}" text-anchor="end">{d_lab}</text>'
            f'<text x="55" y="82" font-size="6.5" text-anchor="middle">{ab_lab}</text></svg>')


def tangent_svg(po="", r_lab="", pa="", ang=""):
    ox, oy, R, px = 34, 42, 20, 104
    d = px - ox
    c = R / d
    s = (1 - c * c) ** 0.5
    ax, ay = ox + R * c, oy - R * s
    bx, by = ox + R * c, oy + R * s
    return (f'<svg viewBox="0 0 118 84" class="fig" style="width:32mm">'
            f'<circle cx="{ox}" cy="{oy}" r="{R}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<line x1="{px}" y1="{oy}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{DEEP}" stroke-width="1.1"/>'
            f'<line x1="{px}" y1="{oy}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{DEEP}" stroke-width="1.1"/>'
            f'<line x1="{ox}" y1="{oy}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{BLUE}" stroke-width="1"/>'
            f'<line x1="{ox}" y1="{oy}" x2="{px}" y2="{oy}" stroke="{RED}" stroke-dasharray="2,1.5" stroke-width="0.9"/>'
            f'<circle cx="{ox}" cy="{oy}" r="1.4" fill="#222"/><text x="{ox-8}" y="{oy+3}" font-size="7">O</text>'
            f'<text x="{ax-3:.1f}" y="{ay-3:.1f}" font-size="7">A</text><text x="{bx-3:.1f}" y="{by+9:.1f}" font-size="7">B</text>'
            f'<text x="{px+2}" y="{oy+3}" font-size="7">P</text>'
            f'<text x="{(ox+ax)/2-9:.1f}" y="{(oy+ay)/2:.1f}" font-size="6.5" fill="{BLUE}">{r_lab}</text>'
            f'<text x="{(ax+px)/2:.1f}" y="{(ay+oy)/2-4:.1f}" font-size="6.5">{pa}</text>'
            f'<text x="{(ox+px)/2+6:.1f}" y="{oy+8}" font-size="6.5" fill="{RED}">{po}</text>'
            f'<text x="{px-16}" y="{oy+2.5}" font-size="6" fill="{RED}">{ang}</text></svg>')


def incircle_svg(labels):
    A, B, C = (40, 8), (8, 70), (108, 70)
    a = math.dist(B, C); b = math.dist(A, C); c = math.dist(A, B)
    p = a + b + c
    ix = (a * A[0] + b * B[0] + c * C[0]) / p
    iy = (a * A[1] + b * B[1] + c * C[1]) / p
    s = p / 2
    rr = math.sqrt((s - a) * (s - b) * (s - c) / s)
    out = [f'<svg viewBox="0 0 116 80" class="fig" style="width:32mm">',
           f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>',
           f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="{rr:.1f}" fill="#fff" stroke="{BLUE}" stroke-width="1"/>',
           f'<text x="{A[0]-3}" y="{A[1]-1}" font-size="7">A</text><text x="{B[0]-6}" y="{B[1]+4}" font-size="7">B</text><text x="{C[0]+1}" y="{C[1]+4}" font-size="7">C</text>']
    for (P1, P2, lab, dx, dy) in ((A, B, labels[0], -8, 0), (B, C, labels[1], 0, 9), (A, C, labels[2], 8, 0)):
        out.append(f'<text x="{(P1[0]+P2[0])/2+dx:.1f}" y="{(P1[1]+P2[1])/2+dy:.1f}" font-size="6.5" text-anchor="middle">{lab}</text>')
    out.append("</svg>")
    return "".join(out)


def arc_svg(kind, lab1, lab2):
    """원주각·중심각 그림. kind='c': 중심각/원주각, 'd': 지름 위 원주각"""
    cx, cy, R = 55, 42, 32
    pt = lambda deg: (cx + R * math.cos(math.radians(deg)), cy - R * math.sin(math.radians(deg)))
    s = [f'<svg viewBox="0 0 110 84" class="fig" style="width:28mm">',
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>',
         f'<circle cx="{cx}" cy="{cy}" r="1.4" fill="#222"/>']
    if kind == "c":
        A, B, Pp = pt(215), pt(325), pt(100)
        s.append(f'<polyline points="{A[0]:.1f},{A[1]:.1f} {Pp[0]:.1f},{Pp[1]:.1f} {B[0]:.1f},{B[1]:.1f}" fill="none" stroke="{DEEP}" stroke-width="1.1"/>')
        s.append(f'<polyline points="{A[0]:.1f},{A[1]:.1f} {cx},{cy} {B[0]:.1f},{B[1]:.1f}" fill="none" stroke="{BLUE}" stroke-width="1.1"/>')
        s.append(f'<text x="{A[0]-7:.1f}" y="{A[1]+5:.1f}" font-size="7">A</text><text x="{B[0]+2:.1f}" y="{B[1]+5:.1f}" font-size="7">B</text>'
                 f'<text x="{Pp[0]-3:.1f}" y="{Pp[1]-3:.1f}" font-size="7">P</text><text x="{cx+3}" y="{cy-1}" font-size="7">O</text>')
        s.append(f'<text x="{cx}" y="{cy+11}" font-size="6.5" fill="{BLUE}" text-anchor="middle">{lab1}</text>')
        s.append(f'<text x="{Pp[0]:.1f}" y="{Pp[1]+12:.1f}" font-size="6.5" fill="{RED}" text-anchor="middle">{lab2}</text>')
    else:
        A, B, C = pt(180), pt(0), pt(120)
        s.append(f'<polygon points="{A[0]:.1f},{A[1]:.1f} {B[0]:.1f},{B[1]:.1f} {C[0]:.1f},{C[1]:.1f}" fill="none" stroke="{DEEP}" stroke-width="1.1"/>')
        s.append(f'<text x="{A[0]-7:.1f}" y="{A[1]+3:.1f}" font-size="7">A</text><text x="{B[0]+2:.1f}" y="{B[1]+3:.1f}" font-size="7">B</text>'
                 f'<text x="{C[0]-4:.1f}" y="{C[1]-3:.1f}" font-size="7">C</text><text x="{cx-2}" y="{cy+9}" font-size="7">O</text>')
        s.append(f'<text x="{A[0]+9:.1f}" y="{A[1]-2:.1f}" font-size="6.5" fill="{RED}">{lab1}</text>')
        s.append(f'<text x="{B[0]-20:.1f}" y="{B[1]-2:.1f}" font-size="6.5" fill="{RED}">{lab2}</text>')
    s.append("</svg>")
    return "".join(s)


def scat_svg(pts, lo, hi, step, xlab, ylab):
    W, H = 124, 112
    x0, y0, w, h = 22, 94, 92, 82
    X = lambda v: x0 + w * (v - lo) / (hi - lo)
    Y = lambda v: y0 - h * (v - lo) / (hi - lo)
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:36mm">']
    for v in range(lo, hi + 1, step):
        s.append(f'<line x1="{X(v):.1f}" y1="{y0}" x2="{X(v):.1f}" y2="{y0-h}" stroke="#e4e4e4" stroke-width="0.5"/>')
        s.append(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x0+w}" y2="{Y(v):.1f}" stroke="#e4e4e4" stroke-width="0.5"/>')
        s.append(f'<text x="{X(v):.1f}" y="{y0+7}" font-size="5.5" text-anchor="middle">{v}</text>')
        s.append(f'<text x="{x0-2}" y="{Y(v)+2:.1f}" font-size="5.5" text-anchor="end">{v}</text>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+w+3}" y2="{y0}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-h-4}" stroke="{CHAR}" stroke-width="0.8"/>')
    for a, b in pts:
        s.append(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="2" fill="{BLUE}"/>')
    s.append(f'<text x="{x0+w}" y="{y0+14}" font-size="6" text-anchor="end">{xlab}</text>')
    s.append(f'<text x="{x0-18}" y="{y0-h-6}" font-size="6">{ylab}</text>')
    s.append("</svg>")
    return "".join(s)


# ---------- Part 1 삼각비의 뜻 ----------
def m32_1_1(r):
    a, b, c = r.choice(TRIPLES[:6])
    if r.random() < 0.5:
        a, b = b, a
    f = r.choice(["sin", "cos", "tan"])
    g = r.randint(0, 2)
    lab = [f"{b}", f"{a}", f"{c}"]  # AC, BC, AB
    if g == 0:
        given, miss = f"AC={b}, BC={a}", f"AB=√({b}²+{a}²)={c}"; lab[2] = "?"
    elif g == 1:
        given, miss = f"AB={c}, BC={a}", f"AC=√({c}²-{a}²)={b}"; lab[0] = "?"
    else:
        given, miss = f"AB={c}, AC={b}", f"BC=√({c}²-{b}²)={a}"; lab[1] = "?"
    v = {"sin": Fraction(a, c), "cos": Fraction(b, c), "tan": Fraction(a, b)}[f]
    fx = {"sin": f"BC/AB={a}/{c}", "cos": f"AC/AB={b}/{c}", "tan": f"BC/AC={a}/{b}"}[f]
    ctx = r.choice(["삼각자", "경사로의 옆면", "텐트의 옆면", "삼각형 모양 표지판"])
    return P(f"{ctx}을 본뜬 직각삼각형 ABC에서 ∠C=90°, {given}입니다. {f} A의 값을 구하세요.".replace(f"{ctx}을", J(ctx, "을를")),
             f"{miss}, {f} A={fx}", fr(v), "삼각비의 값", rt_svg(lab[0], lab[1], lab[2]), None)


def m32_1_2(r):
    a, b, c = r.choice(TRIPLES[:4])
    if r.random() < 0.5:
        a, b = b, a
    k = r.randint(1, 3)
    f = r.choice(["sin", "cos", "tan"])
    if f == "sin":
        v, giv, want, ans = Fraction(a, c), f"AB={c*k}", "BC", a * k
        eq = f"x/{c*k}={a}/{c}"
        fig = rt_svg("", "x", f"{c*k}")
    elif f == "cos":
        v, giv, want, ans = Fraction(b, c), f"AB={c*k}", "AC", b * k
        eq = f"x/{c*k}={b}/{c}"
        fig = rt_svg("x", "", f"{c*k}")
    else:
        v, giv, want, ans = Fraction(a, b), f"AC={b*k}", "BC", a * k
        eq = f"x/{b*k}={a}/{b}"
        fig = rt_svg(f"{b*k}", "x", "")
    u = r.choice(["cm", "m"])
    return P(f"∠C=90°인 직각삼각형 ABC에서 {f} A={Fp(v)}이고 {giv}{u}입니다. {want}의 길이를 구하세요.",
             eq, f"{ans}{u}", "변의 길이", fig, f"{want}=x {u}")


def m32_1_3(r):
    p, q = r.choice([(1, 12), (1, 10), (1, 8), (1, 5), (1, 4), (2, 5), (3, 4), (1, 6)])
    obj = r.choice(["휠체어 경사로", "자전거 경사로", "미끄럼틀", "공원 비탈길"])
    k = r.randint(1, 6)
    if r.random() < 0.5:
        d = q * k
        return P(f"{obj}의 경사각을 A라 할 때 tan A={p}/{q}입니다. 수평 거리가 {d}m일 때, 높이는 몇 m일까요?",
                 f"x/{d}={p}/{q}", f"{p*k}m", "경사로(tan)", rt_svg(f"{d}m", "x m", ""), "높이 x m")
    h = p * k
    return P(f"{obj}의 경사각을 A라 할 때 tan A={p}/{q}입니다. 높이가 {h}m가 되려면 수평 거리는 몇 m여야 할까요?",
             f"{h}/x={p}/{q}", f"{q*k}m", "경사로(tan)", rt_svg("x m", f"{h}m", ""), "수평 거리 x m")


def m32_1_4(r):
    a, b, c = r.choice(TRIPLES[:5])
    if r.random() < 0.5:
        a, b = b, a
    if r.random() < 0.5:
        return P(f"∠C=90°인 직각삼각형 ABC에서 sin A={Fp(Fraction(a,c))}일 때, cos A와 tan A의 값을 각각 구하세요. (AB={c}로 놓고 생각해 보세요.)",
                 f"BC={a}, AB={c} → AC=√({c}²-{a}²)={b}", f"cos A={Fp(Fraction(b,c))}, tan A={Fp(Fraction(a,b))}", "삼각비 사이", rt_svg("", f"{a}", f"{c}"), None)
    return P(f"∠C=90°인 직각삼각형 ABC에서 cos A={Fp(Fraction(b,c))}일 때, sin A와 tan A의 값을 각각 구하세요. (AB={c}로 놓고 생각해 보세요.)",
             f"AC={b}, AB={c} → BC=√({c}²-{b}²)={a}", f"sin A={Fp(Fraction(a,c))}, tan A={Fp(Fraction(a,b))}", "삼각비 사이", rt_svg(f"{b}", "", f"{c}"), None)


def m32_1_5(r):
    a, b, c = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15)])
    h, d = (a, b) if r.random() < 0.5 else (b, a)
    obj = r.choice(["사다리", "긴 막대", "널빤지"])
    f = r.choice(["sin", "tan"])
    v = Fraction(h, c) if f == "sin" else Fraction(h, d)
    return P(f"길이가 {c}m인 {J(obj,'을를')} 벽에 기대어 놓았더니 바닥에 닿은 끝이 벽에서 {d}m 떨어졌습니다. {obj}와 바닥이 이루는 각을 A라 할 때, {f} A의 값을 구하세요.".replace(f"{obj}와", J(obj, "과와")),
             f"높이=√({c}²-{d}²)={h}", fr(v), "삼각비의 값", rt_svg(f"{d}m", "", f"{c}m"), None)


# ---------- Part 2 특수각의 삼각비 ----------
def m32_2_1(r):
    ang = r.choice([30, 45, 60])
    L = pick_L(r, "sin", ang, 4, 40)
    obj = r.choice(["비탈길", "미끄럼틀", "에스컬레이터", "케이블카 줄"])
    return P(f"길이가 {L}m인 {J(obj,'이가')} 지면과 {ang}°를 이룹니다. 이 {obj}의 꼭대기는 지면에서 몇 m 높이에 있을까요?",
             f"x={L}×sin {ang}°={L}×{SPS[('sin',ang)]}", f"{sp_len(L,'sin',ang)}m", "특수각(sin)", rt_svg("", "x m", f"{L}m", f"{ang}°"), "높이 x m")


def m32_2_2(r):
    ang = r.choice([30, 45, 60])
    L = pick_L(r, "cos", ang, 2, 20)
    obj = r.choice(["사다리", "연줄", "밧줄"])
    if obj == "사다리":
        q = f"길이가 {L}m인 사다리를 벽에 기대어 놓았더니 사다리와 바닥이 이루는 각이 {ang}°였습니다. 사다리의 아래 끝은 벽에서 몇 m 떨어져 있을까요?"
    elif obj == "연줄":
        q = f"{J(nm(r),'이가')} 날린 연의 줄 길이는 {L}m이고, 줄이 지면과 {ang}°를 이룹니다. 손에서 연까지의 수평 거리는 몇 m일까요?"
    else:
        q = f"길이가 {L}m인 밧줄을 기둥 꼭대기에서 땅에 팽팽하게 고정했더니 땅과 {ang}°를 이루었습니다. 기둥에서 고정한 곳까지의 거리는?"
    return P(q, f"x={L}×cos {ang}°={L}×{SPS[('cos',ang)]}", f"{sp_len(L,'cos',ang)}m", "특수각(cos)", rt_svg("x m", "", f"{L}m", f"{ang}°"), "수평 거리 x m")


def m32_2_3(r):
    ang = r.choice([30, 45, 60])
    s = pick_L(r, "tan", ang, 3, 30)
    obj = r.choice(["나무", "가로등", "깃대", "건물"])
    return P(f"태양이 지면과 {ang}°를 이루며 비칠 때, {obj}의 그림자 길이가 {s}m였습니다. {obj}의 높이는 몇 m일까요?",
             f"x={s}×tan {ang}°={s}×{SPS[('tan',ang)]}", f"{sp_len(s,'tan',ang)}m", "특수각(tan)", rt_svg(f"{s}m", "x m", "", f"{ang}°"), "높이 x m")


def m32_2_4(r):
    T = [("sin 30°", Fraction(1, 2)), ("cos 60°", Fraction(1, 2)), ("tan 45°", Fraction(1)),
         ("sin 45°×cos 45°", Fraction(1, 2)), ("sin 60°×cos 30°", Fraction(3, 4)), ("tan 30°×tan 60°", Fraction(1)),
         ("sin 30°×cos 60°", Fraction(1, 4)), ("cos 30°×tan 30°", Fraction(1, 2)), ("sin 60°×tan 60°", Fraction(3, 2)),
         ("tan 60°×tan 60°", Fraction(3))]
    (t1, v1), (t2, v2) = r.sample(T, 2)
    who = nm(r)
    if r.random() < 0.5:
        return P(f"{J(who,'이가')} 뽑은 두 카드에 '{t1}'와 '{t2}'가 적혀 있습니다. 두 카드의 값의 합을 구하세요.",
                 f"{Fp(v1)}+{Fp(v2)}", fr(v1 + v2), "특수각 계산", None, None)
    if v1 < v2:
        (t1, v1), (t2, v2) = (t2, v2), (t1, v1)
    return P(f"{J(who,'이가')} 뽑은 두 카드에 '{t1}'와 '{t2}'가 적혀 있습니다. 큰 값에서 작은 값을 뺀 값을 구하세요.",
             f"{Fp(v1)}-{Fp(v2)}", fr(v1 - v2), "특수각 계산", None, None)


def m32_2_5(r):
    if r.random() < 0.5:
        a = 2 * r.randint(2, 12)
        obj = r.choice(["정삼각형 모양의 표지판", "정삼각형 모양의 샌드위치", "정삼각형 모양의 깃발"])
        return P(f"한 변의 길이가 {a}cm인 {obj}이 있습니다. sin 60°를 이용하여 이 정삼각형의 높이를 구하세요.".replace(f"{obj}이", J(obj, "이가")),
                 f"x={a}×sin 60°={a}×√3/2", f"{rs(a//2,3)}cm", "정삼각형 높이", tri_svg(f"{a}cm", "x"), "높이 x cm")
    a = r.randint(3, 15)
    obj = r.choice(["정사각형 모양의 타일", "정사각형 모양의 손수건", "정사각형 모양의 텃밭"])
    return P(f"한 변의 길이가 {a}cm인 {J(obj,'이가')} 있습니다. 대각선과 한 변이 이루는 각이 45°임을 이용하여 대각선의 길이를 구하세요.",
             f"{a}/x=cos 45°=√2/2", f"{rs(a,2)}cm", "대각선 길이", rect_svg(f"{a}cm", f"{a}cm", True), "대각선 x cm")


def m32_2_6(r):
    k = r.randint(2, 15)
    t = r.randint(0, 2)
    obj = r.choice(["경사로", "비탈길", "미끄럼틀"])
    if t == 0:
        q, ans, eq = f"길이가 {2*k}m인 {J(obj,'이가')} 높이 {k}m인 곳까지 비스듬히 놓여 있습니다. {J(obj,'이가')} 지면과 이루는 각의 크기는?", "30°", f"sin x={k}/{2*k}=1/2"
    elif t == 1:
        q, ans, eq = f"{J(obj,'이가')} 수평 거리 {k}m를 가는 동안 높이가 {k}m 올라갑니다. {J(obj,'이가')} 지면과 이루는 각의 크기는?", "45°", f"tan x={k}/{k}=1"
    else:
        q, ans, eq = f"길이가 {2*k}m인 {J(obj,'이가')} 비스듬히 놓여 있고, 수평 거리는 {k}m입니다. {J(obj,'이가')} 지면과 이루는 각의 크기는?", "60°", f"cos x={k}/{2*k}=1/2"
    return P(q, eq, ans, "각 구하기", None, None)


# ---------- Part 3 삼각비의 활용 ① (높이·거리) ----------
def m32_3_1(r):
    ang = r.choice([a for a in TB if a <= 55])
    d = r.randrange(10, 61, 10)
    e = r.choice([Decimal("1.5"), Decimal("1.6"), Decimal("1.4")])
    h = d * TB[ang][2] + e
    obj = r.choice(["건물", "나무", "탑", "시계탑"])
    who = nm(r)
    return P(f"{J(who,'이가')} {obj}에서 {d}m 떨어진 곳에서 {obj} 꼭대기를 올려본각이 {ang}°였습니다. 눈높이가 {D(e)}m일 때, {obj}의 높이를 표를 이용하여 구하세요.",
             f"x={d}×tan {ang}°+{D(e)}={d}×{TB[ang][2]}+{D(e)}", f"{D(h)}m", "높이 재기(표)", trig_table(r, ang), f"{obj} 높이 x m")


def m32_3_2(r):
    ang = r.choice(list(TB))
    L = r.randrange(10, 101, 10)
    obj = r.choice(["연", "드론", "풍선"])
    h = L * TB[ang][0]
    return P(f"{J(obj,'을를')} 매단 줄의 길이가 {L}m이고, 줄이 지면과 이루는 각이 {ang}°입니다. 줄이 팽팽할 때, 지면에서 {obj}까지의 높이를 표를 이용해 구하세요. (손 높이는 무시)",
             f"x={L}×sin {ang}°={L}×{TB[ang][0]}", f"{D(h)}m", "높이 재기(표)", trig_table(r, ang), "높이 x m")


def m32_3_3(r):
    ang = r.choice(list(TB))
    d = r.randrange(10, 101, 10)
    w = d * TB[ang][2]
    obj = r.choice(["강", "호수", "계곡"])
    return P(f"{obj}의 폭 AB를 재려고 B에서 {obj}을 따라 수직으로 {d}m 떨어진 C를 잡았더니 ∠BCA={ang}°였습니다. {obj}의 폭을 표를 이용해 구하세요.".replace(f"{obj}을", J(obj, "을를")),
             f"x={d}×tan {ang}°={d}×{TB[ang][2]}", f"{D(w)}m", "거리 재기(표)", trig_table(r, ang), "폭 x m")


def m32_3_4(r):
    ang = r.choice([a for a in TB if a <= 40])
    L = r.randrange(50, 501, 50)
    obj = r.choice(["산길", "비탈길", "스키 슬로프"])
    if r.random() < 0.5:
        v = L * TB[ang][0]
        return P(f"경사각이 {ang}°인 {obj}을 따라 {L}m를 올라갔습니다. 처음보다 몇 m 높아졌는지 표를 이용하여 구하세요.".replace(f"{obj}을", J(obj, "을를")),
                 f"x={L}×sin {ang}°={L}×{TB[ang][0]}", f"{D(v)}m", "비탈길(표)", trig_table(r, ang), "높이 x m")
    v = L * TB[ang][1]
    return P(f"경사각이 {ang}°인 {obj}을 따라 {L}m를 올라갔습니다. 움직인 수평 거리는 몇 m인지 표를 이용하여 구하세요.".replace(f"{obj}을", J(obj, "을를")),
             f"x={L}×cos {ang}°={L}×{TB[ang][1]}", f"{D(v)}m", "비탈길(표)", trig_table(r, ang), "수평 거리 x m")


def m32_3_5(r):
    d = 2 * r.randint(5, 40)
    obj = r.choice(["탑", "산꼭대기 송신탑", "빌딩", "등대"])
    return P(f"{obj} 쪽으로 똑바로 걸어가며 꼭대기를 올려보았더니 A 지점에서는 30°, {d}m 더 가까운 B 지점에서는 60°였습니다. {obj}의 높이를 구하세요.",
             f"x√3-x/√3={d} → x=({d}√3)/2", f"{rs(d//2,3)}m", "두 지점 측량", None, f"{obj} 높이 x m")


def m32_3_6(r):
    ang = r.choice([30, 45, 60])
    if ang == 60:
        h = 3 * r.randint(3, 20)
        ans, eq = rs(h // 3, 3), f"x={h}/tan 60°={h}/√3"
    elif ang == 45:
        h = r.randint(10, 80)
        ans, eq = str(h), f"x={h}/tan 45°"
    else:
        h = r.randint(5, 40)
        ans, eq = rs(h, 3), f"x={h}/tan 30°={h}×√3"
    top = r.choice(["등대", "절벽", "전망대"])
    tgt = r.choice(["배", "보트", "부표"])
    return P(f"높이가 {h}m인 {top} 꼭대기에서 바다 위의 {J(tgt,'을를')} 내려본각이 {ang}°였습니다. {top} 아래에서 {tgt}까지의 거리는 몇 m일까요?",
             eq, f"{ans}m", "내려본각", rt_svg("x m", f"{h}m", "", ""), "거리 x m")


# ---------- Part 4 삼각비의 활용 ② (넓이) ----------
def _area(ab4, ang):
    """(ab/4)×(sinθ 근호부분)"""
    th = ang if ang <= 90 else 180 - ang
    if th == 30:
        return str(ab4)
    return rs(ab4, 2 if th == 45 else 3)


def m32_4_1(r):
    ang = r.choice([30, 45, 60])
    while True:
        a, b = r.randint(3, 16), r.randint(3, 16)
        if (a * b) % 4 == 0:
            break
    obj = r.choice(["삼각형 모양의 땅", "삼각형 모양의 꽃밭", "삼각형 모양의 돛"])
    u = "m" if "돛" not in obj else "m"
    th = SPS[("sin", ang)]
    return P(f"두 변의 길이가 {a}{u}, {b}{u}이고 그 끼인각이 {ang}°인 {obj}의 넓이를 구하세요.",
             f"1/2×{a}×{b}×sin {ang}°=1/2×{a}×{b}×{th}", f"{_area(a*b//4,ang)}{u}²", "삼각형 넓이", tri2_svg(f"{a}{u}", f"{b}{u}", ang), None)


def m32_4_2(r):
    ang = r.choice([120, 135, 150])
    while True:
        a, b = r.randint(3, 16), r.randint(3, 16)
        if (a * b) % 4 == 0:
            break
    th = 180 - ang
    obj = r.choice(["삼각형 모양의 텃밭", "삼각형 모양의 공원", "삼각형 모양의 광장"])
    return P(f"{obj}의 두 변의 길이가 {a}m, {b}m이고 그 끼인각이 {ang}°입니다. 이 땅의 넓이를 구하세요. (sin {ang}°는 sin {th}°와 같아요.)",
             f"1/2×{a}×{b}×sin {th}°=1/2×{a}×{b}×{SPS[('sin',th)]}", f"{_area(a*b//4,ang)}m²", "둔각 삼각형", tri2_svg(f"{a}m", f"{b}m", ang), None)


def m32_4_3(r):
    ang = r.choice([30, 45, 60, 120, 135, 150])
    while True:
        a, b = r.randint(3, 15), r.randint(3, 15)
        if (a * b) % 2 == 0 and a != b:
            break
    th = ang if ang < 90 else 180 - ang
    obj = r.choice(["평행사변형 모양의 주차 구역", "평행사변형 모양의 타일", "평행사변형 모양의 화단"])
    u = "cm" if "타일" in obj else "m"
    return P(f"이웃하는 두 변의 길이가 {a}{u}, {b}{u}이고 그 끼인각이 {ang}°인 {obj}의 넓이를 구하세요.",
             f"{a}×{b}×sin {th}°={a}×{b}×{SPS[('sin',th)]}", f"{_area(a*b//2,ang)}{u}²", "평행사변형 넓이", para2_svg(f"{a}{u}", f"{b}{u}", ang), None)


def m32_4_4(r):
    ang = r.choice(list(TB))
    while True:
        a, b = r.randint(4, 20), r.randint(4, 20)
        if (a * b) % 2 == 0:
            break
    v = Decimal(a * b) / 2 * TB[ang][0]
    obj = r.choice(["삼각형 모양의 땅", "삼각형 모양의 텃밭", "삼각형 모양의 천"])
    u = "cm" if "천" in obj else "m"
    return P(f"두 변의 길이가 {a}{u}, {b}{u}이고 그 끼인각이 {ang}°인 {obj}의 넓이를 표를 이용하여 구하세요.",
             f"1/2×{a}×{b}×sin {ang}°=1/2×{a}×{b}×{TB[ang][0]}", f"{D(v)}{u}²", "넓이(표)", trig_table(r, ang), None)


def m32_4_5(r):
    a = 2 * r.randint(2, 10)
    if r.random() < 0.5:
        obj = r.choice(["정삼각형 모양의 깃발", "정삼각형 모양의 타일", "정삼각형 모양의 쿠키"])
        return P(f"한 변의 길이가 {a}cm인 {obj}의 넓이를 삼각비를 이용하여 구하세요.",
                 f"1/2×{a}×{a}×sin 60°", f"{rs(a*a//4,3)}cm²", "정삼각형 넓이", tri_svg(f"{a}cm", ""), None)
    ang = r.choice([60, 120])
    obj = r.choice(["마름모 모양의 창문", "마름모 모양의 연", "마름모 모양의 타일"])
    return P(f"한 변의 길이가 {a}cm이고 한 내각의 크기가 {ang}°인 {obj}의 넓이를 구하세요.",
             f"{a}×{a}×sin 60°", f"{rs(a*a//2,3)}cm²", "마름모 넓이", None, None)


# ---------- Part 5 원과 현 ----------
def _tri(r):
    a, b, c = r.choice(TRIPLES[:7])
    if r.random() < 0.5:
        a, b = b, a
    return a, b, c  # a: 중심~현 거리, b: 현의 절반, c: 반지름


def m32_5_1(r):
    d, h, R = _tri(r)
    obj = r.choice(["원 모양의 피자를 칼로 한 번 곧게 잘랐습니다", "원 모양의 연못에 곧은 다리를 놓았습니다", "원 모양의 탁자 위에 곧은 막대를 걸쳐 놓았습니다"])
    return P(f"반지름이 {R}cm인 {obj}. 원의 중심에서 이 선분(현)까지의 거리가 {d}cm일 때, 현의 길이를 구하세요.",
             f"AM=√({R}²-{d}²)={h}, AB=2×{h}", f"{2*h}cm", "현의 길이", chord_svg(f"{R}", f"{d}", "AB=?"), "AM=x cm")


def m32_5_2(r):
    d, h, R = _tri(r)
    obj, u = r.choice([("원 모양의 시계", "cm"), ("둥근 접시", "cm"), ("원 모양의 호수", "m")])
    return P(f"{obj}에서 길이가 {2*h}{u}인 현 AB와 원의 중심 O 사이의 거리가 {d}{u}입니다. 이 원의 반지름의 길이를 구하세요.",
             f"x²={h}²+{d}²={R*R}", f"{R}{u}", "반지름 구하기", chord_svg("x", f"{d}", f"AB={2*h}"), "반지름 x cm")


def m32_5_3(r):
    d, h, R = _tri(r)
    obj = r.choice(["원 모양의 운동장", "원 모양의 광장", "원 모양의 정원"])
    return P(f"반지름이 {R}m인 {obj}을 가로지르는 길이 {2*h}m의 곧은 길(현)이 있습니다. 원의 중심에서 이 길까지의 거리를 구하세요.".replace(f"{obj}을", J(obj, "을를")),
             f"x²={R}²-{h}²={d*d}", f"{d}m", "중심과 현의 거리", chord_svg(f"{R}", "x", f"AB={2*h}"), "거리 x m")


def m32_5_4(r):
    while True:
        R, hh = r.randint(5, 30), r.randint(1, 12)
        if hh >= R:
            continue
        a2 = 2 * R * hh - hh * hh
        a = int(a2 ** 0.5 + 0.5)
        if a * a == a2 and a > 1:
            break
    obj = r.choice(["깨진 원 모양 접시", "부서진 원형 바퀴", "깨진 원 모양 거울"])
    return P(f"{obj} 조각에서 현 AB의 길이는 {2*a}cm이고, AB의 중점 M에서 수직으로 그은 선이 원과 만나는 점까지의 길이가 {hh}cm입니다. 처음 원의 반지름은?",
             f"x²={a}²+(x-{hh})²", f"{R}cm", "원 복원하기", None, "반지름 x cm")


def m32_5_5(r):
    while True:
        a, c = r.randint(2, 6), r.randint(1, 4)
        x = r.randint(2, 10)
        b = r.randint(-5, 10)
        L = a * x + b
        d = L - c * x
        if a != c and 4 <= L <= 40 and d != 0 and b != 0:
            break
    return P(f"한 원에서 두 현 AB, CD는 원의 중심으로부터 같은 거리에 있습니다. AB=({lin(a,b)})cm, CD=({lin(c,d)})cm일 때, x의 값과 현 AB의 길이를 구하세요.",
             f"{lin(a,b)}={lin(c,d)}", f"x={x}, AB={L}cm", "같은 거리의 현", None, "x")


# ---------- Part 6 원의 접선 ----------
def m32_6_1(r):
    R, t, d = r.choice(TRIPLES[:6])
    if r.random() < 0.5:
        R, t = t, R
    if r.random() < 0.5:
        return P(f"반지름이 {R}cm인 원 O 밖의 점 P에서 원에 접선을 그어 접점을 A라 했습니다. PO={d}cm일 때, 접선 PA의 길이를 구하세요.",
                 f"x²={d}²-{R}²", f"{t}cm", "접선의 길이", tangent_svg(f"{d}", f"{R}", "x"), "PA=x cm")
    return P(f"원 O 밖의 점 P에서 그은 접선의 접점이 A입니다. PA={t}cm, PO={d}cm일 때, 원 O의 반지름의 길이를 구하세요.",
             f"x²={d}²-{t}²", f"{R}cm", "접선의 길이", tangent_svg(f"{d}", "x", f"{t}"), "반지름 x cm")


def m32_6_2(r):
    th = r.randrange(30, 141, 2)
    if r.random() < 0.5:
        return P(f"원 O 밖의 점 P에서 그은 두 접선의 접점을 A, B라 하면 ∠APB={th}°입니다. ∠AOB의 크기를 구하세요.",
                 f"x+90+90+{th}=360", f"{180-th}°", "접선과 각", tangent_svg("", "", "", f"{th}°"), "∠AOB=x°")
    return P(f"원 O 밖의 점 P에서 그은 두 접선의 접점을 A, B라 하면 ∠AOB={180-th}°입니다. ∠APB의 크기를 구하세요.",
             f"x+90+90+{180-th}=360", f"{th}°", "접선과 각", tangent_svg(), "∠APB=x°")


def m32_6_3(r):
    while True:
        x, y, z = r.randint(2, 12), r.randint(2, 12), r.randint(2, 12)
        if len({x, y, z}) == 3:
            break
    AB, BC, CA = x + y, y + z, z + x
    return P(f"삼각형 ABC의 내접원이 AB, BC, CA와 각각 점 D, E, F에서 접합니다. AB={AB}cm, BC={BC}cm, CA={CA}cm일 때, AD의 길이를 구하세요.",
             f"BD=BE={AB}-x, CF=CE={BC}-({AB}-x), x+{BC}-({AB}-x)={CA}", f"{x}cm", "내접원", incircle_svg([f"{AB}", f"{BC}", f"{CA}"]), "AD=x cm")


def m32_6_4(r):
    p, q, s, t = [r.randint(2, 9) for _ in range(4)]
    AB, BC, CD, DA = p + q, q + s, s + t, t + p
    ask = r.choice(["AB", "BC", "CD", "DA"])
    vals = {"AB": AB, "BC": BC, "CD": CD, "DA": DA}
    giv = ", ".join(f"{k}={v}cm" for k, v in vals.items() if k != ask)
    pair = {"AB": "CD", "CD": "AB", "BC": "DA", "DA": "BC"}
    eq = f"x+{vals[pair[ask]]}={BC}+{DA}" if ask in ("AB", "CD") else f"x+{vals[pair[ask]]}={AB}+{CD}"
    return P(f"사각형 ABCD의 네 변이 모두 한 원에 접합니다. {giv}일 때, {ask}의 길이를 구하세요. (마주 보는 두 변의 길이의 합은 같아요.)",
             eq, f"{vals[ask]}cm", "외접사각형", None, f"{ask}=x cm")


def m32_6_5(r):
    a, b, c = r.choice(TRIPLES[:7])
    rr = (a + b - c) // 2
    obj = r.choice(["직각삼각형 모양의 나무판", "직각삼각형 모양의 종이", "직각삼각형 모양의 땅"])
    return P(f"세 변의 길이가 {a}cm, {b}cm, {c}cm인 {obj}에서 오려 낼 수 있는 가장 큰 원(내접원)의 반지름의 길이를 구하세요.",
             f"({a}-x)+({b}-x)={c}", f"{rr}cm", "내접원 반지름", None, "반지름 x cm")


def m32_6_6(r):
    th = r.randrange(20, 141, 2)
    return P(f"원 O 밖의 점 P에서 그은 두 접선의 접점을 A, B라 하면 ∠APB={th}°입니다. 삼각형 PAB에서 ∠PAB의 크기를 구하세요. (PA=PB예요.)",
             f"2x+{th}=180", f"{(180-th)//2}°", "접선과 각", tangent_svg("", "", "", f"{th}°"), "∠PAB=x°")


# ---------- Part 7 원주각 ----------
def m32_7_1(r):
    th = r.randrange(40, 181, 4)
    obj = r.choice(["원 모양의 공연장", "원 모양의 시계판", "원 모양의 운동장"])
    return P(f"{obj}을 원 O로 나타냈습니다. 호 AB에 대한 중심각 ∠AOB가 {th}°일 때, 원주각 ∠APB의 크기를 구하세요.".replace(f"{obj}을", J(obj, "을를")),
             f"x={th}÷2", f"{th//2}°", "원주각", arc_svg("c", f"{th}°", "?"), "∠APB=x°")


def m32_7_2(r):
    al = r.randint(15, 85)
    if r.random() < 0.5:
        return P(f"원 O에서 호 AB에 대한 원주각 ∠APB가 {al}°입니다. 중심각 ∠AOB의 크기를 구하세요.",
                 f"x=2×{al}", f"{2*al}°", "중심각", arc_svg("c", "?", f"{al}°"), "∠AOB=x°")
    return P(f"원 위의 두 점 P, Q가 호 AB에 대하여 같은 쪽에 있습니다. ∠APB={al}°일 때, ∠AQB의 크기를 구하세요. (같은 호에 대한 원주각이에요.)",
             f"∠AQB=∠APB={al}°", f"{al}°", "같은 호 원주각", None, None)


def m32_7_3(r):
    al = r.randint(15, 75)
    obj = r.choice(["반원 모양의 무대", "원 모양의 정원", "원 모양의 접시"])
    return P(f"{obj}을 원으로 나타냈습니다. AB는 지름이고 점 C는 원 위의 점입니다. ∠CAB={al}°일 때, ∠CBA의 크기를 구하세요.".replace(f"{obj}을", J(obj, "을를")),
             f"∠ACB=90°, x+{al}+90=180", f"{90-al}°", "지름과 원주각", arc_svg("d", f"{al}°", "?"), "∠CBA=x°")


def m32_7_4(r):
    while True:
        x = r.randint(5, 30)
        a, c = r.randint(2, 4), r.randint(1, 3)
        if a == c:
            continue
        b = r.randint(-10, 20)
        v = a * x + b
        d = v - c * x
        if 10 < v < 90 and d != 0:
            break
    if r.random() < 0.5:
        return P(f"원에서 같은 호 AB에 대한 두 원주각이 ∠APB=({lin(a,b)})°, ∠AQB=({lin(c,d)})°입니다. x의 값과 ∠APB의 크기를 구하세요.",
                 f"{lin(a,b)}={lin(c,d)}", f"x={x}, {v}°", "원주각 방정식", None, "x")
    e = 2 * v - 2 * c * x
    return P(f"원 O에서 호 AB에 대한 원주각 ∠APB=({lin(a,b)})°, 중심각 ∠AOB=({lin(2*c,e)})°입니다. x의 값과 ∠APB의 크기를 구하세요.",
             f"2({lin(a,b)})={lin(2*c,e)}", f"x={x}, {v}°", "원주각 방정식", None, "x")


def m32_7_5(r):
    while True:
        a, al = r.randint(2, 12), r.randint(10, 60)
        b = r.randint(2, 15)
        if a != b and (al * b) % a == 0 and al * b // a < 90:
            break
    return P(f"한 원에서 호 AB의 길이는 {a}cm이고 그 원주각 ∠APB는 {al}°입니다. 호 CD의 길이가 {b}cm일 때, 호 CD에 대한 원주각의 크기를 구하세요.",
             f"{a}:{b}={al}:x → {a}x={al*b}", f"{al*b//a}°", "호와 원주각", None, "원주각 x°")


def m32_7_6(r):
    while True:
        C = r.randrange(18, 121, 6)
        al = r.randrange(10, 81, 5)
        if (C * al) % 180 == 0:
            break
    obj = r.choice(["원 모양의 트랙", "원 모양의 호수 둘레길", "원 모양의 회전목마"])
    return P(f"둘레가 {C}m인 {obj}에서 호 AB에 대한 원주각의 크기가 {al}°입니다. 호 AB의 길이는 몇 m일까요? (원주각 180°일 때 호는 원 둘레 전체예요.)",
             f"x:{C}={al}:180 → 180x={C*al}", f"{C*al//180}m", "호의 길이", None, "호 AB x m")


# ---------- Part 8 대푯값 ----------
CTX8 = [("줄넘기 기록", "회", 40, 120), ("수학 점수", "점", 50, 100), ("독서 시간", "분", 20, 90), ("턱걸이 횟수", "회", 1, 20),
        ("하루 걸음 수(백 보)", "백 보", 30, 99)]


def m32_8_1(r):
    lab, u, lo, hi = r.choice(CTX8)
    n = r.randint(5, 7)
    while True:
        xs = [r.randint(lo, hi) for _ in range(n)]
        if sum(xs) % n == 0:
            break
    return P(f"표는 학생 {n}명의 {lab}입니다. {lab}의 평균을 구하세요.",
             f"({'+'.join(map(str,xs))})÷{n}={sum(xs)//n}", f"{sum(xs)//n}{u}", "평균",
             table_rows_html([["학생"] + [chr(65 + i) for i in range(n)], [f"{lab.split('(')[0]}({u})"] + xs]), None)


def m32_8_2(r):
    lab, u, lo, hi = r.choice(CTX8)
    n = r.choice([5, 6, 7, 8])
    while True:
        xs = r.sample(range(lo, hi + 1), n)
        s = sorted(xs)
        med = Fraction(s[n // 2]) if n % 2 else Fraction(s[n // 2 - 1] + s[n // 2], 2)
        if med.denominator == 1 or n % 2 == 0:
            break
    md = D(Decimal(med.numerator) / med.denominator)
    how = f"가운데 값 {s[n//2]}" if n % 2 else f"({s[n//2-1]}+{s[n//2]})÷2"
    return P(f"표는 학생 {n}명의 {lab}입니다. 이 자료의 중앙값을 구하세요.",
             f"{', '.join(map(str,s))} → {how}", f"{md}{u}", "중앙값",
             table_rows_html([["학생"] + [chr(65 + i) for i in range(n)], [f"{lab.split('(')[0]}({u})"] + xs]), None)


def m32_8_3(r):
    kind = r.choice([("신발 크기", "mm", list(range(220, 271, 5))), ("좋아하는 숫자", "", list(range(1, 10))),
                     ("가족 수", "명", list(range(2, 7))), ("티셔츠 크기", "", ["S", "M", "L", "XL"])])
    lab, u, pool = kind
    vals = r.sample(pool, min(4, len(pool)))
    cnt = [r.randint(1, 3) for _ in vals]
    m = r.randrange(len(vals))
    cnt[m] = max(cnt) + r.randint(1, 2)
    data = [v for v, c in zip(vals, cnt) for _ in range(c)]
    r.shuffle(data)
    return P(f"학생 {len(data)}명의 {lab}를 조사한 자료입니다. 이 자료의 최빈값을 구하세요.".replace(f"{lab}를", J(lab, "을를")),
             f"가장 많이 나온 값: {vals[m]} ({cnt[m]}번)", f"{vals[m]}{u}", "최빈값",
             table_rows_html([[lab] + data[:len(data) // 2 + len(data) % 2], [""] + data[len(data) // 2 + len(data) % 2:]]) if len(data) > 8 else
             table_rows_html([[lab] + data]), None)


def m32_8_4(r):
    lab, u, lo, hi = r.choice(CTX8[:3])
    n = r.randint(4, 6)
    while True:
        xs = [r.randint(lo, hi) for _ in range(n - 1)]
        m = r.randint(lo + 5, hi - 5)
        x = n * m - sum(xs)
        if lo <= x <= hi:
            break
    who = nm(r)
    yy = "이어야" if has_bat(u) else "여야"
    return P(f"{who}의 {lab} {n-1}번은 {', '.join(map(str,xs))}{u}입니다. {n}번째까지의 평균이 {J(f'{m}{u}','이가')} 되려면 {n}번째 기록은 몇 {u}{yy} 할까요?",
             f"({'+'.join(map(str,xs))}+x)/{n}={m}", f"{x}{u}", "평균 활용", None, f"{n}번째 x{u}")


def m32_8_5(r):
    while True:
        s = sorted(r.sample(range(10, 60), 5))
        x = r.randint(s[2] + 1, s[3] - 1) if s[3] - s[2] > 2 else None
        if x is not None and (s[2] + x) % 2 == 0:
            break
    med = (s[2] + x) // 2
    data = s[:3] + ["x"] + s[3:]
    lab = r.choice(["하루 운동 시간(분)", "줄넘기 기록(회)", "턱걸이 기록(회)"])
    return P(f"6명의 {lab.split('(')[0]}을 작은 값부터 나열한 표입니다. 중앙값이 {med}일 때, x의 값을 구하세요.",
             f"({s[2]}+x)/2={med}", f"{x}", "중앙값 활용", table_rows_html([[lab] + data]), "x")


def m32_8_6(r):
    while True:
        cnt = [r.randint(1, 8) for _ in range(5)]
        if sum(cnt) in (10, 20) and cnt.count(max(cnt)) == 1:
            break
    sc = [6, 7, 8, 9, 10]
    tot = sum(a * b for a, b in zip(sc, cnt))
    mean = Decimal(tot) / sum(cnt)
    mode = sc[cnt.index(max(cnt))]
    game = r.choice(["양궁", "다트", "사격", "고리 던지기"])
    return P(f"그래프는 학생 {sum(cnt)}명의 {game} 점수를 나타낸 것입니다. 점수의 평균과 최빈값을 각각 구하세요.",
             f"({'+'.join(f'{a}×{b}' for a,b in zip(sc,cnt))})÷{sum(cnt)}", f"평균 {D(mean)}점, 최빈값 {mode}점", "평균·최빈값",
             bar_svg([f"{v}점" for v in sc], cnt, "명", f"{game} 점수"), None)


# ---------- Part 9 산포도 ----------
def _devs(r, n, lim, need_sq=False):
    while True:
        dv = [r.randint(-lim, lim) for _ in range(n - 1)]
        last = -sum(dv)
        if abs(last) > lim:
            continue
        dv.append(last)
        ss = sum(d * d for d in dv)
        if ss % n == 0 and ss > 0:
            v = ss // n
            if need_sq is None or (need_sq == (int(v ** 0.5) ** 2 == v)):
                return dv, v


def m32_9_1(r):
    n = 5
    m = r.randint(60, 90)
    dv, _ = _devs(r, n, 8, None)
    k = r.randrange(n)
    show = [str(d) if i != k else "?" for i, d in enumerate(dv)]
    who = r.choice(["수학 점수(점)", "줄넘기 기록(회)", "키(cm)"])
    u = who.split("(")[1][:-1]
    w0 = who.split('(')[0]
    return P(f"표는 학생 5명의 {w0}의 편차입니다. 평균이 {m}{u}일 때, 학생 {chr(65+k)}의 {J(w0,'을를')} 구하세요.",
             f"편차의 합=0 → x={-(sum(dv)-dv[k])}, {m}+({dv[k]})", f"{m+dv[k]}{u}", "편차",
             table_rows_html([["학생"] + [chr(65 + i) for i in range(n)], ["편차"] + show]), f"{chr(65+k)}의 편차 x")


def m32_9_2(r):
    m = r.randint(10, 80)
    dv, v = _devs(r, 5, 6, None)
    xs = [m + d for d in dv]
    lab = r.choice(["하루 독서 시간(분)", "줄넘기 기록(회)", "수학 점수(점)", "턱걸이 기록(회)"])
    return P(f"표는 학생 5명의 {lab.split('(')[0]}입니다. 이 자료의 분산을 구하세요.",
             f"평균={m}, 편차 {', '.join(map(str,dv))}, ({'+'.join(f'{S(d)}²' for d in dv)})÷5", f"{v}", "분산",
             table_rows_html([["학생", "A", "B", "C", "D", "E"], [lab] + xs]), None)


def m32_9_3(r):
    m = r.randint(10, 80)
    sq = r.random() < 0.5
    dv, v = _devs(r, 5, 6, sq)
    xs = [m + d for d in dv]
    lab, u = r.choice([("키", "cm"), ("몸무게", "kg"), ("점수", "점"), ("기록", "회")])
    return P(f"학생 5명의 {lab}가 {', '.join(map(str,xs))}({u})입니다. 이 자료의 표준편차를 구하세요.".replace(f"{lab}가", J(lab, "이가")),
             f"평균={m}, 분산=({'+'.join(f'{S(d)}²' for d in dv)})÷5={v}", f"{rs(1,v)}{u}", "표준편차", None, None)


def m32_9_4(r):
    m = r.randint(6, 7)
    while True:
        d1, v1 = _devs(r, 5, 2, None)
        d2, v2 = _devs(r, 5, 3, None)
        if v1 != v2 and all(0 <= m + d <= 10 for d in d1 + d2):
            break
    ns = nm(r, 2)
    game = r.choice(["양궁", "사격", "다트"])
    best = ns[0] if v1 < v2 else ns[1]
    return P(f"표는 두 선수의 {game} 점수입니다. 두 선수의 평균은 같습니다. 분산을 구하여 점수가 더 고른 선수를 찾고, 그 선수의 분산을 구하세요.",
             f"평균 {m}, 분산 {ns[0]} {v1}, {ns[1]} {v2}", f"{best}, 분산 {min(v1,v2)}", "산포도 비교",
             table_rows_html([["회", 1, 2, 3, 4, 5], [ns[0]] + [m + d for d in d1], [ns[1]] + [m + d for d in d2]]), None)


def m32_9_5(r):
    dv, v = _devs(r, 5, 6, None)
    k = r.choice([i for i in range(5) if dv[i] != 0])
    show = [str(d) if i != k else "x" for i, d in enumerate(dv)]
    lab = r.choice(["몸무게", "키", "기록", "점수"])
    return P(f"표는 학생 5명의 {lab}에 대한 편차입니다. x의 값을 구하고 {lab}의 분산을 구하세요.",
             f"{'+'.join(S(d) if i != k else 'x' for i, d in enumerate(dv))}=0".replace("+-", "-"), f"x={dv[k]}, 분산 {v}", "편차와 분산",
             table_rows_html([["학생", "A", "B", "C", "D", "E"], ["편차"] + show]), "편차 x")


# ---------- Part 10 상관관계 ----------
def _pts(r, n, typ):
    vals = list(range(50, 101, 10))
    while True:
        pts = set()
        tries = 0
        while len(pts) < n and tries < 500:
            tries += 1
            x = r.choice(vals)
            if typ == "pos":
                y = x + r.choice([-10, 0, 0, 10])
            elif typ == "neg":
                y = 150 - x + r.choice([-10, 0, 0, 10])
            else:
                y = r.choice(vals)
            if 50 <= y <= 100:
                pts.add((x, y))
        if len(pts) < n:
            continue
        pts = sorted(pts)
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        mx, my = sum(xs) / n, sum(ys) / n
        sxy = sum((a - mx) * (b - my) for a, b in pts)
        sx = sum((a - mx) ** 2 for a in xs) ** 0.5
        sy = sum((b - my) ** 2 for b in ys) ** 0.5
        if sx == 0 or sy == 0:
            continue
        cr = sxy / (sx * sy)
        if (typ == "pos" and cr > 0.75) or (typ == "neg" and cr < -0.75) or (typ == "none" and abs(cr) < 0.2):
            return pts


SUBJ = [("수학", "과학"), ("국어", "영어"), ("1차", "2차"), ("필기", "실기")]


def m32_10_1(r):
    n = r.randint(10, 12)
    pts = _pts(r, n, r.choice(["pos", "none"]))
    a, b = r.choice(SUBJ)
    c = r.choice([70, 80, 90])
    k = sum(1 for x, y in pts if x >= c and y >= c)
    if k == 0:
        c = 70
        k = sum(1 for x, y in pts if x >= c and y >= c)
    return P(f"산점도는 학생 {n}명의 {a} 점수(x)와 {b} 점수(y)입니다. 두 점수가 모두 {c}점 이상인 학생은 몇 명일까요?",
             f"x≥{c}, y≥{c}인 점 세기", f"{k}명", "산점도 읽기", scat_svg(pts, 50, 100, 10, f"{a}(점)", f"{b}(점)"), None)


def m32_10_2(r):
    n = r.randint(10, 12)
    pts = _pts(r, n, r.choice(["pos", "none"]))
    a, b = r.choice(SUBJ)
    if r.random() < 0.5:
        k = sum(1 for x, y in pts if x > y)
        return P(f"산점도는 학생 {n}명의 {a} 점수(x)와 {b} 점수(y)입니다. {a} 점수가 {b} 점수보다 높은 학생은 몇 명일까요?",
                 "x>y인 점 세기 (대각선 아래)", f"{k}명", "산점도 읽기", scat_svg(pts, 50, 100, 10, f"{a}(점)", f"{b}(점)"), None)
    k = sum(1 for x, y in pts if x == y)
    if k == 0:
        k = sum(1 for x, y in pts if x < y)
        return P(f"산점도는 학생 {n}명의 {a} 점수(x)와 {b} 점수(y)입니다. {b} 점수가 {a} 점수보다 높은 학생은 몇 명일까요?",
                 "x<y인 점 세기 (대각선 위)", f"{k}명", "산점도 읽기", scat_svg(pts, 50, 100, 10, f"{a}(점)", f"{b}(점)"), None)
    return P(f"산점도는 학생 {n}명의 {a} 점수(x)와 {b} 점수(y)입니다. 두 과목 점수가 같은 학생은 몇 명일까요?",
             "x=y인 점 세기 (대각선 위의 점)", f"{k}명", "산점도 읽기", scat_svg(pts, 50, 100, 10, f"{a}(점)", f"{b}(점)"), None)


def m32_10_3(r):
    typ = r.choice(["pos", "neg", "none"])
    n = r.randint(10, 12)
    pts = _pts(r, n, typ)
    a, b = r.choice([("1학기 점수", "2학기 점수"), ("체력 검사 A", "체력 검사 B"), ("필기 점수", "실기 점수"), ("듣기 평가", "말하기 평가")])
    ans = {"pos": "양의 상관관계", "neg": "음의 상관관계", "none": "상관관계가 없다"}[typ]
    why = {"pos": "x가 커질 때 y도 커짐", "neg": "x가 커질 때 y는 작아짐", "none": "뚜렷한 경향 없음"}[typ]
    return P(f"산점도는 학생 {n}명의 {a}(x)와 {b}(y)를 나타낸 것입니다. x와 y 사이에는 어떤 상관관계가 있을까요?",
             why, ans, "상관관계 판단", scat_svg(pts, 50, 100, 10, "x", "y"), None)


def m32_10_4(r):
    pool = [("여름철 기온", "아이스크림 판매량", "양"), ("키", "몸무게", "양"), ("공부 시간", "시험 점수", "양"),
            ("자동차 주행 거리", "남은 연료량", "음"), ("산의 높이(고도)", "기온", "음"), ("겨울철 기온", "난방비", "음"),
            ("발의 크기", "수학 점수", "없"), ("키", "국어 점수", "없"), ("눈의 크기", "달리기 기록", "없"),
            ("운동량", "체지방률", "음"), ("가족 수", "한 달 식비", "양"), ("휴대폰 사용 시간", "수면 시간", "음")]
    t = r.choice(["양", "음", "없"])
    good = [p for p in pool if p[2] == t]
    a, b, _ = r.choice(good)
    word = {"양": "양의 상관관계", "음": "음의 상관관계", "없": "상관관계가 없다"}[t]
    return P(f"'{a}'와 '{b}' 사이에는 어떤 상관관계가 있을지 '양의 상관관계, 음의 상관관계, 상관관계가 없다' 중에서 고르세요.".replace(f"'{a}'와", f"'{a}'" + ("과" if has_bat(a.split('(')[0]) else "와")),
             {"양": "한쪽이 커지면 다른 쪽도 커짐", "음": "한쪽이 커지면 다른 쪽은 작아짐", "없": "서로 관계없음"}[t], word, "상관관계 판단", None, None)


def m32_10_5(r):
    n = 10
    pts = _pts(r, n, "pos")
    k = sum(1 for x, y in pts if y > x)
    if r.random() < 0.5:
        return P(f"산점도는 학생 10명의 1차 점수(x)와 2차 점수(y)입니다. 2차 점수가 1차 점수보다 오른 학생은 전체의 몇 %일까요?",
                 f"{k}÷10×100", f"{k*10}%", "산점도 비율", scat_svg(pts, 50, 100, 10, "1차(점)", "2차(점)"), None)
    k = sum(1 for x, y in pts if y < x)
    return P(f"산점도는 학생 10명의 1차 점수(x)와 2차 점수(y)입니다. 2차 점수가 1차 점수보다 떨어진 학생은 몇 명일까요?",
             "y<x인 점 세기 (대각선 아래)", f"{k}명", "산점도 읽기", scat_svg(pts, 50, 100, 10, "1차(점)", "2차(점)"), None)


UNITS = [
    ("삼각비의 뜻", "sin=높이/빗변, cos=밑변/빗변, tan=높이/밑변",
     [m32_1_1, m32_1_2, m32_1_3, m32_1_4, m32_1_5]),
    ("특수각의 삼각비", "30°·45°·60° 삼각비 표는 꼭 외워 두어요!",
     [m32_2_1, m32_2_2, m32_2_3, m32_2_4, m32_2_5, m32_2_6]),
    ("삼각비의 활용 ① 높이와 거리", "직각삼각형을 찾고, 아는 변과 구할 변으로 sin·cos·tan 고르기",
     [m32_3_1, m32_3_2, m32_3_3, m32_3_4, m32_3_5, m32_3_6]),
    ("삼각비의 활용 ② 넓이", "삼각형 넓이 = 1/2 × 두 변 × sin(끼인각)",
     [m32_4_1, m32_4_2, m32_4_3, m32_4_4, m32_4_5]),
    ("원과 현", "중심에서 현에 그은 수선은 현을 이등분! 반지름과 직각삼각형",
     [m32_5_1, m32_5_2, m32_5_3, m32_5_4, m32_5_5]),
    ("원의 접선", "접선 ⊥ 반지름, 밖의 한 점에서 그은 두 접선의 길이는 같아요.",
     [m32_6_1, m32_6_2, m32_6_3, m32_6_4, m32_6_5, m32_6_6]),
    ("원주각", "원주각 = 중심각의 1/2, 지름에 대한 원주각은 90°",
     [m32_7_1, m32_7_2, m32_7_3, m32_7_4, m32_7_5, m32_7_6]),
    ("대푯값", "평균=합÷개수, 중앙값=가운데 값, 최빈값=가장 많은 값",
     [m32_8_1, m32_8_2, m32_8_3, m32_8_4, m32_8_5, m32_8_6]),
    ("산포도", "편차=변량-평균, 분산=편차²의 평균, 표준편차=√분산",
     [m32_9_1, m32_9_2, m32_9_3, m32_9_4, m32_9_5]),
    ("상관관계", "같이 커지면 양, 반대로 움직이면 음, 흩어지면 없음",
     [m32_10_1, m32_10_2, m32_10_3, m32_10_4, m32_10_5]),
]
