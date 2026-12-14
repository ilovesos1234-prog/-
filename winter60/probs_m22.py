# 중2-2 문장제 템플릿 (2022 개정)
import math
from common import *

TRIPLES = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20), (7, 24, 25), (15, 20, 25), (20, 21, 29), (9, 40, 41)]


def tri3(r, cmax=30):
    while True:
        a, b, c = r.choice(TRIPLES)
        k = r.choice([1, 1, 2, 3])
        if c * k <= cmax:
            return a * k, b * k, c * k


def lin(a, b, v="x"):
    s = v if a == 1 else ("-" + v if a == -1 else f"{a}{v}")
    if b:
        s += f"+{b}" if b > 0 else f"-{-b}"
    return s


def ND(fr):
    """Fraction -> 정수 또는 짧은 소수 문자열"""
    fr = Fraction(fr)
    if fr.denominator == 1:
        return N(fr.numerator)
    return D(Decimal(fr.numerator) / Decimal(fr.denominator))


def short(fr):
    """소수로 짧게 나타나는가(소수 둘째 자리 이내)"""
    return (Fraction(fr) * 100).denominator == 1


def svgt(s):
    """HTML 위첨자 -> SVG tspan"""
    return str(s).replace("<sup>", '<tspan baseline-shift="super" font-size="5.5">').replace("</sup>", "</tspan>")


def rect_fig(w_lab, h_lab, square=False):
    """직사각형(긴 글자도 잘리지 않게)"""
    rw, rh = (48, 48) if square else (70, 40)
    x, y = 10, 8
    return (f'<svg viewBox="0 0 130 {y+rh+14}" class="fig" style="width:34mm">'
            f'<rect x="{x}" y="{y}" width="{rw}" height="{rh}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<text x="{x+rw/2}" y="{y+rh+10}" font-size="8" text-anchor="middle" fill="#222">{svgt(w_lab)}</text>'
            f'<text x="{x+rw+3}" y="{y+rh/2+3}" font-size="8" fill="#222">{svgt(h_lab)}</text></svg>')


# ---------- 그림 도구 ----------
def svg(body, W=110, H=80, w=32):
    return f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:{w}mm">{body}</svg>'


def pg(pts, fill=LIGHT, col=DEEP):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="{col}" stroke-width="1.3"/>'


def sg(p, q, col=DEEP, dash=False, wd=1.1):
    d = ' stroke-dasharray="3,2"' if dash else ""
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{col}" stroke-width="{wd}"{d}/>'


def tx(x, y, s, size=7.5, col="#222", anc="middle", bold=False):
    b = ' font-weight="700"' if bold else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anc}" fill="{col}"{b}>{s}</text>'


def cc(x, y, rr, col=BLUE, fill="none"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{fill}" stroke="{col}" stroke-width="1"/>'


def dot(x, y, col=RED):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{col}"/>'


def mid(p, q, t=0.5):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def vlabels(pts, names, off=6):
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    out = ""
    for (x, y), n in zip(pts, names):
        dx, dy = x - cx, y - cy; L = math.hypot(dx, dy) or 1
        out += tx(x + dx / L * off, y + dy / L * off + 2.5, n, 7, CHAR, bold=True)
    return out


def iso_fig(at_a="", at_b="", base="", side="", bis=False):
    A, B, C = (55, 10), (15, 70), (95, 70)
    s = pg([A, B, C]) + vlabels([A, B, C], "ABC")
    if bis:
        Dp = (55, 70)
        s += sg(A, Dp, RED, True) + f'<rect x="55" y="64" width="6" height="6" fill="none" stroke="{RED}" stroke-width="0.7"/>' + tx(55, 79, "D", 7, CHAR, bold=True)
    if at_a:
        s += tx(55, 26, at_a, 7, RED)
    if at_b:
        s += tx(29, 66, at_b, 7, RED, "start")
    if base:
        s += tx(75 if bis else 55, 79 if not bis else 79, base, 7)
    if side:
        s += tx(28, 38, side, 7, "#222", "end")
    return svg(s, 110, 82)


def tri_pts():
    return (40, 10), (10, 72), (100, 72)


def circum_fig():
    O, R = (55, 42), 33
    angs = [100, 215, 330]
    P = [(O[0] + R * math.cos(math.radians(a)), O[1] - R * math.sin(math.radians(a))) for a in angs]
    s = cc(*O, R) + pg(P) + vlabels(P, "ABC", 7)
    for p in P:
        s += sg(O, p, RED, True, 0.8)
    s += dot(*O) + tx(O[0] + 5, O[1] + 3, "O", 7, RED)
    return svg(s, 110, 84)


def incircle(A, B, C):
    a, b, c = math.dist(B, C), math.dist(A, C), math.dist(A, B)
    p = a + b + c
    I = ((a * A[0] + b * B[0] + c * C[0]) / p, (a * A[1] + b * B[1] + c * C[1]) / p)
    s_ = p / 2
    area = abs((B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1])) / 2
    return I, area / s_


def in_fig(par=False, rlab=""):
    A, B, C = tri_pts()
    I, rr = incircle(A, B, C)
    s = pg([A, B, C]) + cc(*I, rr) + vlabels([A, B, C], "ABC") + dot(*I) + tx(I[0] + 4, I[1] - 2, "I", 7, RED)
    if par:
        t = (I[1] - A[1]) / (B[1] - A[1])
        Dp, Ep = mid(A, B, t), mid(A, C, t)
        s += sg(Dp, Ep, RED, False, 1.1) + tx(Dp[0] - 5, Dp[1] + 2, "D", 7, CHAR, bold=True) + tx(Ep[0] + 5, Ep[1] + 2, "E", 7, CHAR, bold=True)
    else:
        s += sg(I, (I[0], 72), RED, True, 0.8)
        if rlab:
            s += tx(I[0] + 3, I[1] + rr / 2 + 3, rlab, 6.5, RED, "start")
    return svg(s, 110, 82)


def para_fig(diag=False, lab=None, bis=False):
    A, B, C, Dp = (32, 10), (10, 66), (88, 66), (110, 10)
    s = pg([A, B, C, Dp]) + vlabels([A, B, C, Dp], "ABCD", 6)
    if diag:
        s += sg(A, C, BLUE, False, 0.9) + sg(B, Dp, BLUE, False, 0.9) + tx(60, 34, "O", 7, RED)
    if bis:
        E = (10 + 66 * 0.62, 66)
        s += sg(A, E, RED, True) + tx(E[0], 76, "E", 7, CHAR, bold=True)
    for (x, y, t) in (lab or []):
        s += tx(x, y, t, 7)
    return svg(s, 120, 80, 34)


def quad_fig(kind, labs=()):
    if kind == "rect":
        P = [(12, 10), (12, 66), (100, 66), (100, 10)]
    elif kind == "rhombus":
        P = [(56, 10), (16, 42), (56, 74), (96, 42)]
    elif kind == "square":
        P = [(25, 8), (25, 72), (89, 72), (89, 8)]
    else:  # trapezoid
        P = [(34, 12), (10, 66), (102, 66), (78, 12)]
    s = pg(P) + vlabels(P, "ABCD", 6)
    if kind in ("rect", "rhombus", "trap"):
        s += sg(P[0], P[2], BLUE, False, 0.9) + sg(P[1], P[3], BLUE, False, 0.9)
        O = ((P[0][0] + P[2][0]) / 2, (P[0][1] + P[2][1]) / 2) if kind != "trap" else (56, 39)
        s += tx(O[0] + (0 if kind == "trap" else 5), O[1] + (9 if kind == "trap" else -2), "O", 7, RED)
    if kind == "square":
        s += sg(P[0], P[2], RED, True)
    for (x, y, t) in labs:
        s += tx(x, y, t, 7)
    return svg(s, 112, 86)


def de_fig(ad="", db="", bc="", de="", ae="", ec=""):
    A, B, C = (45, 8), (10, 74), (100, 74)
    t = 0.45
    Dp, Ep = mid(A, B, t), mid(A, C, t)
    s = pg([A, B, C]) + sg(Dp, Ep, RED, False, 1.2) + vlabels([A, B, C], "ABC")
    s += tx(Dp[0] - 4, Dp[1] + 2, "D", 7, CHAR, "end", True) + tx(Ep[0] + 4, Ep[1] + 2, "E", 7, CHAR, "start", True)
    s += tx(mid(A, Dp)[0] - 3, mid(A, Dp)[1] + 2, ad, 6.5, "#222", "end") + tx(mid(Dp, B)[0] - 3, mid(Dp, B)[1] + 2, db, 6.5, "#222", "end")
    s += tx(mid(A, Ep)[0] + 3, mid(A, Ep)[1] + 2, ae, 6.5, "#222", "start") + tx(mid(Ep, C)[0] + 3, mid(Ep, C)[1] + 2, ec, 6.5, "#222", "start")
    s += tx(55, 83, bc, 6.5) + tx(mid(Dp, Ep)[0], Dp[1] - 2, de, 6.5, RED)
    return svg(s, 120, 86, 34)


def mid_fig(trap=False, top="", bot="", mn=""):
    if trap:
        A, B, C, Dp = (35, 10), (10, 70), (100, 70), (75, 10)
        s = pg([A, B, C, Dp]) + vlabels([A, B, C, Dp], "ABCD")
        M, Nn = mid(A, B), mid(Dp, C)
        s += sg(M, Nn, RED, False, 1.2) + tx(M[0] - 3, M[1] + 2, "M", 7, CHAR, "end", True) + tx(Nn[0] + 3, Nn[1] + 2, "N", 7, CHAR, "start", True)
        s += tx(55, 7, top, 6.5) + tx(55, 80, bot, 6.5) + tx(55, M[1] - 2, mn, 6.5, RED)
        return svg(s, 112, 84)
    A, B, C = (45, 8), (10, 74), (100, 74)
    M, Nn = mid(A, B), mid(A, C)
    s = pg([A, B, C]) + sg(M, Nn, RED, False, 1.2) + vlabels([A, B, C], "ABC")
    s += tx(M[0] - 3, M[1] + 2, "M", 7, CHAR, "end", True) + tx(Nn[0] + 3, Nn[1] + 2, "N", 7, CHAR, "start", True)
    s += tx(55, 83, bot, 6.5) + tx(mid(M, Nn)[0], M[1] - 2, mn, 6.5, RED)
    return svg(s, 112, 86)


def par3_fig(a, b, c, x):
    s = ""
    for y, n in ((12, "l"), (40, "m"), (72, "n")):
        s += sg((5, y), (105, y), CHAR, False, 0.9) + tx(108, y + 2, n, 7, CHAR)
    s += sg((20, 4), (42, 80), BLUE, False, 1.1) + sg((60, 4), (92, 80), MAG, False, 1.1)
    s += tx(24, 29, a, 6.5, BLUE, "end") + tx(31, 60, b, 6.5, BLUE, "end") + tx(76, 29, c, 6.5, MAG, "start") + tx(85, 60, x, 6.5, MAG, "start")
    return svg(s, 115, 82)


def shadow_fig(stick, sh1, sh2):
    s = sg((5, 70), (118, 70), CHAR, False, 0.9)
    s += sg((20, 70), (20, 44), DEEP, False, 2) + sg((20, 44), (44, 70), "#E39B1B", True, 0.8)
    s += tx(16, 58, stick, 6.5, "#222", "end") + tx(32, 78, sh1, 6.5)
    s += f'<rect x="68" y="30" width="5" height="40" fill="#8b6b3f"/><circle cx="70.5" cy="22" r="11" fill="{GREEN}"/>'
    s += sg((70, 12), (114, 70), "#E39B1B", True, 0.8) + tx(92, 78, sh2, 6.5) + tx(64, 50, "?", 8, RED, "end")
    return svg(s, 122, 82, 34)


def ladder_fig(L, a, h):
    s = f'<rect x="80" y="6" width="8" height="66" fill="#ddd" stroke="{CHAR}" stroke-width="0.6"/>' + sg((10, 72), (110, 72), CHAR, False, 1)
    s += sg((30, 72), (80, 14), "#E39B1B", False, 2.2)
    s += tx(50, 38, L, 7, "#222", "end") + tx(55, 80, a, 7) + tx(92, 46, h, 7, RED, "start")
    s += f'<rect x="74" y="66" width="6" height="6" fill="none" stroke="{RED}" stroke-width="0.7"/>'
    return svg(s, 115, 84)


def rt_fig(a_lab, b_lab, c_lab):
    A, B, C = (30, 8), (30, 68), (102, 68)
    s = pg([A, B, C]) + f'<rect x="30" y="62" width="6" height="6" fill="none" stroke="{RED}" stroke-width="0.7"/>'
    s += tx(26, 40, a_lab, 7, "#222", "end") + tx(66, 78, b_lab, 7) + tx(70, 33, c_lab, 7, RED, "start")
    return svg(s, 112, 82, 30)


def cards_fig(nums):
    s = ""
    for i, n in enumerate(nums):
        x = 4 + i * 18
        s += f'<rect x="{x}" y="6" width="15" height="21" rx="2" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1"/>' + tx(x + 7.5, 21, n, 10, CHAR, bold=True)
    return svg(s, 4 + 18 * len(nums), 32, min(42, 5 * len(nums) + 4))


def spin_fig(cols):
    n = len(cols)
    s = ""
    pal = {"빨강": RED, "파랑": BLUE, "초록": GREEN, "노랑": "#E3B81B"}
    for i, c in enumerate(cols):
        a1, a2 = 2 * math.pi * i / n - math.pi / 2, 2 * math.pi * (i + 1) / n - math.pi / 2
        x1, y1, x2, y2 = 40 + 30 * math.cos(a1), 38 + 30 * math.sin(a1), 40 + 30 * math.cos(a2), 38 + 30 * math.sin(a2)
        s += f'<path d="M40,38 L{x1:.1f},{y1:.1f} A30,30 0 0,1 {x2:.1f},{y2:.1f} Z" fill="{pal[c]}" stroke="#fff" stroke-width="1"/>'
    s += sg((40, 38), (40, 16), CHAR, False, 1.6) + '<circle cx="40" cy="38" r="2" fill="#333"/>'
    return svg(s, 80, 76, 24)


# ===================== Part 1 이등변삼각형의 성질 =====================
def m22_2_ctx(r):
    return r.choice(["지붕의 옆면", "텐트의 입구", "삼각형 모양의 표지판", "옷걸이"])


def m22_1_1(r):
    a = r.randrange(20, 141, 4)
    ctx = m22_2_ctx(r)
    return P(f"{J(ctx,'은는')} AB=AC인 이등변삼각형 ABC 모양입니다. ∠A={a}°일 때, ∠B의 크기를 구하세요.",
             f"x+x+{a}=180", f"{(180-a)//2}°", "밑각 구하기", iso_fig(at_a=f"{a}°"), xdef="∠B=∠C=x°")


def m22_1_2(r):
    if r.random() < 0.5:
        b = r.randint(25, 80)
        ctx = m22_2_ctx(r)
        return P(f"{J(ctx,'은는')} AB=AC인 이등변삼각형 ABC 모양입니다. ∠B={b}°일 때, 꼭지각 ∠A의 크기를 구하세요.",
                 f"x+{b}+{b}=180", f"{180-2*b}°", "꼭지각 구하기", iso_fig(at_b=f"{b}°"), xdef="∠A=x°")
    e = r.randint(95, 165)
    return P(f"AB=AC인 이등변삼각형 ABC에서 꼭짓점 C에서의 외각의 크기가 {e}°입니다. ∠A의 크기를 구하세요.",
             f"∠C=180-{e}={180-e}, x+{180-e}+{180-e}=180", f"{180-2*(180-e)}°", "외각과 꼭지각", xdef="∠A=x°")


def m22_1_3(r):
    m, h = r.randint(3, 12), r.randint(4, 15)
    ctx = r.choice(["텐트의 입구", "지붕의 옆면", "삼각형 깃발"])
    return P(f"{J(ctx,'은는')} AB=AC인 이등변삼각형 ABC 모양이고, ∠A의 이등분선이 BC와 만나는 점은 D입니다. BC={2*m}cm, AD={h}cm일 때 BD의 길이와 △ABC의 넓이를 구하세요.",
             f"BD={2*m}÷2={m}, 넓이={2*m}×{h}÷2={m*h}", f"BD={m}cm, {m*h}cm²", "꼭지각 이등분",
             iso_fig(bis=True), xdef="x 없이 수직이등분")


def m22_1_4(r):
    if r.random() < 0.5:
        x, b = r.randint(5, 20), r.randint(3, 15)
        if b >= 2 * x:
            b = x
        return P(f"∠B=∠C인 삼각형 ABC 모양의 꽃밭이 있습니다. BC={b}m이고 둘레가 {2*x+b}m일 때, AB의 길이를 구하세요.",
                 f"2x+{b}={2*x+b}", f"{x}m", "밑각이 같으면", iso_fig(base=f"{b}m"), xdef="AB=AC=x m")
    while True:
        p, q = r.randint(2, 4), r.randint(1, 6)
        x = r.randint(2, 9); c = (p - 1) * x + q
        if c > 0:
            break
    return P(f"삼각형 ABC에서 ∠B=∠C이고, AB=({p}x+{q})cm, AC=(x+{c})cm입니다. x의 값과 AB의 길이를 구하세요.",
             f"{p}x+{q}=x+{c}", f"x={x}, AB={p*x+q}cm", "밑각이 같으면", xdef="AB=AC로 식")


def m22_1_5(r):
    a = r.randint(40, 75); L = r.randint(5, 14)
    return P(f"폭이 일정한 종이테이프를 선분 BC를 따라 접었더니 ∠ACB={a}°였습니다. 겹쳐진 삼각형 ABC에서 ∠BAC의 크기를 구하고, AB={L}cm일 때 AC의 길이를 구하세요.",
             f"∠ABC=∠ACB={a}(접은 각, 엇각), x+{a}+{a}=180", f"∠BAC={180-2*a}°, AC={L}cm", "종이 접기", xdef="∠BAC=x°")


def m22_1_6(r):
    d, L = r.randint(3, 12), r.randint(5, 20)
    if r.random() < 0.5:
        return P(f"∠XOY의 이등분선 위의 한 점 P에서 두 변 OX, OY에 내린 수선의 발을 각각 A, B라고 합니다. PA={d}cm, OA={L}cm일 때, PB와 OB의 길이를 구하세요.",
                 f"△AOP≡△BOP(RHA 합동), PB=PA={d}, OB=OA={L}", f"PB={d}cm, OB={L}cm", "직각삼각형 합동", xdef="x 없이 합동 찾기")
    a = r.randint(25, 70)
    return P(f"∠A=90°인 직각이등변삼각형 ABC 모양의 삼각자가 있습니다. 빗변 BC={2*L}cm일 때 ∠B의 크기와, 꼭짓점 A에서 BC에 내린 수선 AD의 길이를 구하세요.",
             f"∠B=(180-90)÷2=45, BD=DC=AD={L}", f"∠B=45°, AD={L}cm", "직각이등변삼각형", xdef="∠B=∠C=x°")


# ===================== Part 2 삼각형의 외심·내심 =====================
def m22_2_1(r):
    c = r.randint(5, 30) * 2 + r.choice([0, 1])
    ctx = r.choice(["직각삼각형 모양의 공원", "직각삼각형 모양의 운동장", "직각삼각형 모양의 텃밭"])
    st = r.choice(["분수대", "가로등", "스프링클러"])
    rr = Fraction(c, 2)
    return P(f"빗변의 길이가 {c}m인 {ctx}이 있습니다. 세 꼭짓점에서 같은 거리에 {J(st,'을를')} 세우려고 할 때, {st}에서 각 꼭짓점까지의 거리는?",
             f"외심=빗변의 중점, {c}÷2={ND(rr)}", f"{ND(rr)}m", "직각△의 외심", xdef="x 없이 외심")


def m22_2_2(r):
    while True:
        a, b = r.randint(10, 50), r.randint(10, 50)
        if a + b < 80:
            break
    return P(f"점 O는 △ABC의 외심입니다. ∠OAB={a}°, ∠OBC={b}°일 때, ∠OCA의 크기를 구하세요.",
             f"x+{a}+{b}=90", f"{90-a-b}°", "외심과 각", circum_fig(), xdef="∠OCA=x°")


def m22_2_3(r):
    a = r.randint(25, 85)
    if r.random() < 0.5:
        return P(f"점 O는 △ABC의 외심입니다. ∠A={a}°일 때, ∠BOC의 크기를 구하세요.",
                 f"x=2×{a}", f"{2*a}°", "외심과 각", circum_fig(), xdef="∠BOC=x°")
    return P(f"점 O는 △ABC의 외심입니다. ∠BOC={2*a}°일 때, ∠A의 크기를 구하세요.",
             f"2x={2*a}", f"{a}°", "외심과 각", circum_fig(), xdef="∠A=x°")


def m22_2_4(r):
    a = r.randrange(30, 121, 2)
    if r.random() < 0.5:
        return P(f"점 I는 △ABC의 내심입니다. ∠A={a}°일 때, ∠BIC의 크기를 구하세요.",
                 f"x=90+{a}/2", f"{90+a//2}°", "내심과 각", in_fig(), xdef="∠BIC=x°")
    return P(f"점 I는 △ABC의 내심입니다. ∠BIC={90+a//2}°일 때, ∠A의 크기를 구하세요.",
             f"{90+a//2}=90+x/2", f"{a}°", "내심과 각", in_fig(), xdef="∠A=x°")


def m22_2_5(r):
    a, b, c = tri3(r, 30)
    rr = Fraction(a + b - c, 2)
    ctx = r.choice(["꽃밭", "잔디밭", "공터"])
    st = r.choice(["원 모양의 연못", "원 모양의 분수대", "원 모양의 화단"])
    return P(f"세 변이 {a}m, {b}m, {c}m인 직각삼각형 모양의 {ctx}에 가장 큰 {J(st,'을를')} 만들려고 합니다. 이 원의 반지름은 몇 m일까요? (넓이 {a*b//2 if a*b%2==0 else D(Decimal(a*b)/2)}m²)",
             f"½×x×({a}+{b}+{c})={Fraction(a*b,2)}".replace("/", "÷"), f"{ND(rr)}m", "내접원 반지름", in_fig(rlab="r"), xdef="반지름 x m")


def m22_2_6(r):
    while True:
        b, c, a = r.randint(6, 15), r.randint(6, 15), r.randint(6, 15)
        if a < b + c and b < a + c and c < a + b:
            break
    if r.random() < 0.5:
        return P(f"점 I는 △ABC의 내심이고, 점 I를 지나고 BC에 평행한 직선이 AB, AC와 만나는 점을 D, E라 합니다. AB={c}cm, AC={b}cm, BC={a}cm일 때 △ADE의 둘레는?",
                 f"DI=DB, EI=EC, 둘레=AB+AC={c}+{b}", f"{b+c}cm", "내심과 평행선", in_fig(par=True), xdef="x 없이 이등변 찾기")
    while True:
        a, b, c = r.randint(6, 16), r.randint(6, 16), r.randint(6, 16)
        if a < b + c and b < a + c and c < a + b and (a + c - b) % 2 == 0 and a + c - b >= 4:
            break
    return P(f"△ABC의 내접원이 변 AB, BC, CA와 만나는 점을 각각 D, E, F라 합니다. AB={c}cm, BC={a}cm, CA={b}cm일 때, BE의 길이를 구하세요.",
             f"BD=BE=x, AD=AF={c}-x, CE=CF={a}-x, ({c}-x)+({a}-x)={b}", f"{(a+c-b)//2}cm", "내접원과 접선", in_fig(), xdef="BE=x cm")


# ===================== Part 3 평행사변형의 성질 =====================
def m22_3_1(r):
    if r.random() < 0.5:
        a = r.randint(50, 130)
        if a == 90:
            a = 70
        ctx = r.choice(["평행사변형 모양의 땅", "평행사변형 모양의 타일", "평행사변형 ABCD"])
        return P(f"{ctx} ABCD에서 ∠A={a}°입니다. ∠B와 ∠C의 크기를 각각 구하세요.".replace("ABCD ABCD", "ABCD"),
                 f"∠A+∠B=180, x={180-a}, ∠C=∠A", f"∠B={180-a}°, ∠C={a}°", "대각의 크기", para_fig(lab=[(36, 22, f"{a}°")]), xdef="∠B=x°")
    while True:
        p, q = r.randint(1, 5), r.randint(1, 5)
        if p != q and 180 % (p + q) == 0:
            break
    k = 180 // (p + q)
    return P(f"평행사변형 ABCD에서 ∠A:∠B={p}:{q}입니다. ∠C의 크기를 구하세요.",
             f"{lin(p,0)}+{lin(q,0)}=180", f"{p*k}°", "대각의 크기", para_fig(), xdef="비의 한 몫을 x")


def m22_3_2(r):
    a, x = r.randint(4, 15), r.randint(5, 20)
    ctx, u = r.choice([("평행사변형 모양의 화단", "m"), ("평행사변형 모양의 주차 칸", "m"), ("평행사변형 모양의 액자", "cm")])
    if r.random() < 0.5:
        return P(f"{ctx} ABCD의 둘레는 {2*(a+x)}{u}이고, AB={a}{u}입니다. BC의 길이를 구하세요.",
                 f"2({a}+x)={2*(a+x)}", f"{x}{u}", "대변의 길이", para_fig(lab=[(16, 38, f"{a}{u}")]), xdef=f"BC=x {u}")
    d = r.randint(1, 6)
    return P(f"{ctx} ABCD에서 BC는 AB보다 {d}{u} 길고, 둘레는 {2*(2*x+d)}{u}입니다. AB의 길이를 구하세요.",
             f"2{{x+(x+{d})}}={2*(2*x+d)}", f"{x}{u}", "대변의 길이", xdef=f"AB=x {u}")


def m22_3_3(r):
    if r.random() < 0.5:
        p, q = r.randint(3, 10), r.randint(4, 12)
        c = r.randint(abs(p - q) + 1, p + q - 1)
        return P(f"평행사변형 ABCD에서 두 대각선의 교점을 O라 합니다. AC={2*p}cm, BD={2*q}cm, AB={c}cm일 때, △OAB의 둘레를 구하세요.",
                 f"OA={2*p}÷2={p}, OB={2*q}÷2={q}, {p}+{q}+{c}", f"{p+q+c}cm", "대각선의 성질", para_fig(diag=True), xdef="x 없이 대각선 반")
    while True:
        a, b = r.randint(2, 4), r.randint(1, 8)
        x = r.randint(2, 8); c = (a - 1) * x - b
        if c > 0:
            break
    return P(f"평행사변형 ABCD의 두 대각선의 교점을 O라 합니다. OA=(x+{c})cm, OC=({a}x-{b})cm일 때, AC의 길이를 구하세요.",
             f"x+{c}={a}x-{b}", f"{2*(x+c)}cm", "대각선의 성질", para_fig(diag=True), xdef="OA=OC로 식")


def m22_3_4(r):
    S = r.randrange(40, 201, 4)
    if r.random() < 0.5:
        return P(f"넓이가 {S}cm²인 평행사변형 ABCD에서 두 대각선의 교점을 O라 합니다. △OAB의 넓이를 구하세요.",
                 f"{S}÷4={S//4}", f"{S//4}cm²", "평행사변형 넓이", para_fig(diag=True), xdef="x 없이 4등분")
    u = r.randint(5, S // 2 - 5)
    return P(f"넓이가 {S}cm²인 평행사변형 ABCD의 내부에 한 점 P가 있습니다. △PAB의 넓이가 {u}cm²일 때, △PCD의 넓이를 구하세요.",
             f"x+{u}={S}÷2", f"{S//2-u}cm²", "평행사변형 넓이", xdef="△PCD=x cm²")


def m22_3_5(r):
    a = r.randint(5, 12); b = a + r.randint(2, 8)
    return P(f"평행사변형 ABCD에서 ∠A의 이등분선이 BC와 만나는 점을 E라 합니다. AB={a}cm, AD={b}cm일 때, EC의 길이를 구하세요.",
             f"∠BAE=∠DAE=∠BEA(엇각), BE=AB={a}, x={b}-{a}", f"{b-a}cm", "각의 이등분선", para_fig(bis=True), xdef="EC=x cm")


def m22_3_6(r):
    while True:
        p, q, x = r.randint(2, 4), r.randint(1, 6), r.randint(2, 9)
        c = (p - 1) * x + q
        d = r.randint(3, 15)
        if c > 0:
            break
    return P(f"평행사변형 ABCD에서 AB=({p}x+{q})cm, CD=(x+{c})cm, AD={d}cm입니다. x의 값과 평행사변형 ABCD의 둘레를 구하세요.",
             f"{p}x+{q}=x+{c}", f"x={x}, {2*(p*x+q+d)}cm", "대변의 길이", xdef="AB=CD로 식")


# ===================== Part 4 여러 가지 사각형 =====================
def m22_4_1(r):
    while True:
        a, b, c = r.randint(1, 8), r.randint(2, 4), r.randint(1, 8)
        x = Fraction(a + c, b - 1)
        if x.denominator == 1 and x > 0:
            x = int(x); break
    st, u = r.choice([("직사각형 모양의 운동장", "m"), ("직사각형 모양의 창문", "cm"), ("직사각형", "cm")])
    return P(f"{st} ABCD에서 두 대각선의 교점을 O라 합니다. OA=(x+{a}){u}, OB=({b}x-{c}){u}일 때, 대각선 BD의 길이를 구하세요.",
             f"x+{a}={b}x-{c}", f"{2*(x+a)}{u}", "직사각형 대각선", quad_fig("rect"), xdef="OA=OB로 식")


def m22_4_2(r):
    p, q = r.randint(3, 15) * 2, r.randint(3, 15) * 2
    st = r.choice(["마름모 모양의 연", "마름모 모양의 타일", "마름모 모양의 창문"])
    if r.random() < 0.5:
        return P(f"두 대각선의 길이가 {p}cm, {q}cm인 {J(st,'이가')} 있습니다. 이 마름모의 넓이를 구하세요.",
                 f"{p}×{q}÷2={p*q//2}", f"{p*q//2}cm²", "마름모 넓이", quad_fig("rhombus"), xdef="x 없이 넓이")
    return P(f"넓이가 {p*q//2}cm²인 {st}의 한 대각선의 길이가 {p}cm입니다. 다른 대각선의 길이를 구하세요.",
             f"{p}×x÷2={p*q//2}", f"{q}cm", "마름모 넓이", quad_fig("rhombus"), xdef="대각선 x cm")


def m22_4_3(r):
    a = r.randint(20, 70)
    return P(f"마름모 ABCD의 두 대각선의 교점을 O라 합니다. ∠ABO={a}°일 때, ∠BAO와 ∠BAD의 크기를 구하세요.",
             f"∠AOB=90, x+{a}+90=180, ∠BAD=2x", f"∠BAO={90-a}°, ∠BAD={180-2*a}°", "마름모 대각선", quad_fig("rhombus"), xdef="∠BAO=x°")


def m22_4_4(r):
    d = r.randint(3, 20) * 2
    st = r.choice(["정사각형 모양의 손수건", "정사각형 모양의 텃밭", "정사각형 모양의 색종이"])
    if r.random() < 0.5:
        return P(f"대각선의 길이가 {d}cm인 {J(st,'이가')} 있습니다. 이 정사각형의 넓이를 구하세요.",
                 f"{d}×{d}÷2={d*d//2}", f"{d*d//2}cm²", "정사각형 대각선", quad_fig("square"), xdef="x 없이 마름모처럼")
    a = r.randint(15, 40)
    return P(f"정사각형 ABCD의 대각선 AC 위에 한 점 P가 있습니다. ∠ABP={a}°일 때, ∠ADP의 크기를 구하세요.",
             f"AB=AD, ∠BAP=∠DAP=45, AP 공통 → △ABP≡△ADP(SAS), ∠ADP=∠ABP={a}", f"{a}°", "정사각형 성질", quad_fig("square"), xdef="x 없이 합동")


def m22_4_5(r):
    a = r.randint(50, 80)
    if r.random() < 0.5:
        return P(f"AD∥BC인 등변사다리꼴 ABCD 모양의 화분 받침이 있습니다. ∠B={a}°일 때, ∠C와 ∠D의 크기를 구하세요.",
                 f"∠C=∠B={a}, x+{a}=180", f"∠C={a}°, ∠D={180-a}°", "등변사다리꼴", quad_fig("trap"), xdef="∠D=x°")
    t, b = r.randint(4, 10), r.randint(12, 20)
    x = r.randint(5, 12)
    return P(f"AD∥BC인 등변사다리꼴 ABCD에서 AD={t}cm, BC={b}cm이고 둘레가 {t+b+2*x}cm입니다. AB의 길이를 구하세요.",
             f"{t}+{b}+2x={t+b+2*x}", f"{x}cm", "등변사다리꼴", quad_fig("trap"), xdef="AB=CD=x cm")


def m22_4_6(r):
    while True:
        u, v = r.randint(4, 30), r.randint(10, 60)
        if v > u:
            break
    if r.random() < 0.5:
        return P(f"AD∥BC인 사다리꼴 ABCD에서 두 대각선의 교점을 O라 합니다. △ABC의 넓이가 {u+v}cm², △OBC의 넓이가 {v}cm²일 때, △DOC의 넓이를 구하세요.",
                 f"△DBC=△ABC={u+v}, x={u+v}-{v}", f"{u}cm²", "평행선과 넓이", quad_fig("trap"), xdef="△DOC=x cm²")
    return P(f"AD∥BC인 사다리꼴 ABCD에서 두 대각선의 교점을 O라 합니다. △ABO의 넓이가 {u}cm²일 때, △DOC의 넓이를 구하세요.",
             f"△ABC=△DBC, △ABO=△ABC-△OBC=△DOC", f"{u}cm²", "평행선과 넓이", quad_fig("trap"), xdef="x 없이 넓이 비교")


# ===================== Part 5 도형의 닮음 =====================
def m22_5_1(r):
    while True:
        a, b = r.randint(3, 12), r.randint(3, 12)
        k = Fraction(r.choice([2, 3, 4, 5]), r.choice([1, 2]))
        if a != b and (a * k).denominator == 1 and (b * k).denominator == 1 and k > 1:
            break
    c, d = int(a * k), int(b * k)
    st = r.choice([("사진", "확대"), ("포스터 도안", "확대"), ("그림", "확대")])
    return P(f"가로 {a}cm, 세로 {b}cm인 {J(st[0],'을를')} 닮은 모양으로 {st[1]}하여 가로를 {c}cm로 만들었습니다. 세로는 몇 cm일까요?",
             f"{a}:{b}={c}:x → {a}x={b*c}", f"{d}cm", "닮음비", rect_fig(f"{a}cm", f"{b}cm"), xdef="세로 x cm")


def m22_5_2(r):
    s = r.choice([10000, 20000, 25000, 50000, 100000])
    a = r.randint(2, 12)
    real = a * s  # cm
    km = Fraction(real, 100000)
    if short(km) and km >= 1:
        ans = f"{ND(km)}km"
    else:
        ans = f"{N(real//100)}m" if real % 100 == 0 else f"{N(real)}cm"
    who = nm(r)
    return P(f"{J(who,'은는')} 축척이 1:{N(s)}인 지도를 보고 있습니다. 지도에서 집과 학교 사이의 거리가 {a}cm일 때, 실제 거리는 얼마일까요?".replace("집과 학교", r.choice(["집과 학교", "역과 공원", "학교와 도서관"])),
             f"{a}×{s}={real}(cm)", ans, "축척", xdef="실제 거리 x")


def m22_5_3(r):
    while True:
        h, s1 = r.choice([1, 2]), r.choice([Fraction(1, 2), Fraction(3, 2), Fraction(4, 5), Fraction(6, 5), Fraction(5, 2), 2, 3])
        s2 = r.randint(3, 20)
        H = Fraction(h) * s2 / s1
        if (H * 10).denominator == 1 and 2 < H < 40:
            break
    st = r.choice(["나무", "가로등", "건물", "국기 게양대"])
    return P(f"길이가 {h}m인 막대의 그림자 길이가 {ND(s1)}m일 때, 같은 시각에 {st}의 그림자 길이는 {s2}m였습니다. {st}의 높이는 몇 m일까요?",
             f"{h}:{ND(s1)}=x:{s2} → {ND(s1)}x={h*s2}", f"{ND(H)}m", "높이 재기", shadow_fig(f"{h}m", f"{ND(s1)}m", f"{s2}m"), xdef="높이 x m")


def m22_5_4(r):
    while True:
        a, b = r.randint(2, 9), r.randint(2, 12)
        p = r.randint(10, 40)
        if a != b and (p * b) % a == 0:
            break
    st = r.choice(["삼각형", "사각형", "오각형"])
    return P(f"닮은 두 {st}에서 대응하는 변의 길이가 각각 {a}cm, {b}cm입니다. 작은 쪽의 둘레가 {p}cm일 때, 다른 {st}의 둘레를 구하세요.".replace("작은 쪽", "첫 번째 " + st),
             f"{a}:{b}={p}:x → {a}x={b*p}", f"{p*b//a}cm", "닮음비와 둘레", xdef="둘레 x cm")


def m22_5_5(r):
    while True:
        h = r.choice([Fraction(3, 2), Fraction(8, 5), Fraction(17, 10), Fraction(7, 5)])
        d1, d2 = r.randint(2, 5), r.randint(6, 30)
        H = h * d2 / d1
        if short(H):
            break
    who = nm(r)
    return P(f"{J(who,'은는')} 바닥에 거울을 놓고, 거울에서 {d1}m 떨어진 곳에 서서 거울에 비친 건물 꼭대기를 보았습니다. 눈높이가 {ND(h)}m이고 거울에서 건물까지 {d2}m일 때, 건물의 높이는?",
             f"{ND(h)}:{d1}=x:{d2} → {d1}x={ND(h*d2)}", f"{ND(H)}m", "거울로 높이", xdef="건물 높이 x m")


def m22_5_6(r):
    s = r.choice([50, 100, 200, 500])
    a = r.randint(2, 40)
    real = a * s
    st = r.choice(["건물", "다리", "배", "탑"])
    if r.random() < 0.5:
        return P(f"실제 높이가 {N(real//100) if real%100==0 else ND(Fraction(real,100))}m인 {J(st,'을를')} {J('1:'+str(s),'으로')} 줄인 모형을 만들려고 합니다. 모형의 높이는 몇 cm로 만들어야 할까요?",
                 f"{real}÷{s}={a}", f"{a}cm", "축도", xdef="모형 높이 x cm")
    return P(f"{J('1:'+str(s),'으로')} 줄인 {st} 모형의 높이가 {a}cm입니다. 실제 {st}의 높이는 몇 m일까요?",
             f"{a}×{s}={real}(cm)", f"{ND(Fraction(real,100))}m", "축도", xdef="실제 높이 x")


# ===================== Part 6 평행선과 선분의 길이의 비 =====================
def m22_6_1(r):
    while True:
        a, b, c = r.randint(2, 12), r.randint(2, 12), r.randint(6, 30)
        if (a * c) % (a + b) == 0:
            break
    x = a * c // (a + b)
    return P(f"△ABC에서 DE∥BC이고, 점 D는 AB 위, 점 E는 AC 위에 있습니다. AD={a}cm, DB={b}cm, BC={c}cm일 때, DE의 길이를 구하세요.",
             f"{a}:{a+b}=x:{c} → {a+b}x={a*c}", f"{x}cm", "삼각형과 평행선", de_fig(f"{a}", f"{b}", f"{c}", "x"), xdef="DE=x cm")


def m22_6_2(r):
    while True:
        a, b, e = r.randint(2, 12), r.randint(2, 12), r.randint(2, 15)
        if (e * b) % a == 0 and a != b:
            break
    x = e * b // a
    st = r.choice(["삼각형 모양의 공원 안에 밑변과 평행한 산책로 DE가 있습니다.", "△ABC에서 DE∥BC입니다.", "삼각형 모양의 텃밭을 밑변과 평행한 선 DE로 나누었습니다."])
    return P(f"{st} AD={a}m, DB={b}m, AE={e}m일 때, EC의 길이를 구하세요.",
             f"{a}:{b}={e}:x → {a}x={b*e}", f"{x}m", "삼각형과 평행선", de_fig(f"{a}", f"{b}", "", "", f"{e}", "x"), xdef="EC=x m")


def m22_6_3(r):
    b = r.randint(4, 20) * 2
    if r.random() < 0.5:
        return P(f"△ABC에서 AB, AC의 중점을 각각 M, N이라 합니다. BC={b}cm일 때, MN의 길이를 구하세요.",
                 f"x={b}÷2", f"{b//2}cm", "중점연결정리", mid_fig(bot=f"{b}cm", mn="x"), xdef="MN=x cm")
    st = r.choice(["삼각형 모양의 지붕 틀", "삼각형 모양의 텐트 입구"])
    return P(f"{st}에서 두 변의 중점을 잇는 막대 MN의 길이가 {b//2}cm입니다. 밑변 BC의 길이를 구하세요.",
             f"x÷2={b//2}", f"{b}cm", "중점연결정리", mid_fig(mn=f"{b//2}cm", bot="x"), xdef="BC=x cm")


def m22_6_4(r):
    while True:
        a, b, c = r.randint(6, 20) * 2, r.randint(6, 20) * 2, r.randint(6, 20) * 2
        if a < b + c and b < a + c and c < a + b:
            break
    if r.random() < 0.5:
        return P(f"세 변의 길이가 {a}cm, {b}cm, {c}cm인 삼각형에서 세 변의 중점을 이어 만든 삼각형의 둘레를 구하세요.",
                 f"({a}+{b}+{c})÷2", f"{(a+b+c)//2}cm", "중점연결정리", xdef="x 없이 반")
    p = a + b + c
    return P(f"둘레가 {p//2}cm인 삼각형이 있습니다. 이 삼각형은 어떤 큰 삼각형의 세 변의 중점을 이어 만든 것입니다. 큰 삼각형의 둘레를 구하세요.",
             f"x÷2={p//2}", f"{p}cm", "중점연결정리", xdef="큰 둘레 x cm")


def m22_6_5(r):
    while True:
        a, b = r.randint(4, 16), r.randint(10, 30)
        if b > a and (a + b) % 2 == 0:
            break
    st = r.choice(["사다리꼴 ABCD", "사다리꼴 모양의 선반 ABCD", "사다리꼴 모양의 화단 ABCD"])
    return P(f"AD∥BC인 {st}에서 AB, DC의 중점을 각각 M, N이라 합니다. AD={a}cm, BC={b}cm일 때, MN의 길이를 구하세요.",
             f"x=({a}+{b})÷2", f"{(a+b)//2}cm", "사다리꼴 중점", mid_fig(True, f"{a}", f"{b}", "x"), xdef="MN=x cm")


def m22_6_6(r):
    while True:
        a, b, c = r.randint(2, 12), r.randint(2, 12), r.randint(2, 15)
        if (b * c) % a == 0 and a != b:
            break
    st = r.choice(["평행한 세 직선 l, m, n이 두 직선과 만납니다.", "평행한 세 도로 l, m, n이 두 직선 도로와 만납니다."])
    u = "m" if "도로" in st else "cm"
    return P(f"{st} 한 직선 위에서 잘린 선분의 길이가 {a}{u}, {b}{u}이고, 다른 직선 위에서 {c}{u}, x {u}일 때 x의 값을 구하세요.",
             f"{a}:{b}={c}:x → {a}x={b*c}", f"{b*c//a}", "평행선과 비", par3_fig(f"{a}", f"{b}", f"{c}", "x"), xdef="문제의 x")


# ===================== Part 7 닮은 도형의 넓이비·부피비 =====================
def m22_7_1(r):
    while True:
        a, b = r.choice([(20, 30), (20, 40), (24, 36), (30, 45), (25, 35), (20, 50)])
        p = r.randrange(5000, 15001, 500)
        q = Fraction(p * b * b, a * a)
        if q.denominator == 1 and q % 100 == 0:
            break
    st = r.choice(["피자", "케이크", "부침개"])
    return P(f"지름이 {a}cm인 원 모양 {st}의 가격은 {N(p)}원입니다. 넓이에 비례하여 가격을 정한다면, 같은 두께로 지름이 {b}cm인 {st}의 가격은 얼마일까요?",
             f"넓이의 비 {a}²:{b}²={a*a}:{b*b}, {a*a}x={b*b}×{p}", f"{N(int(q))}원", "넓이의 비", xdef="큰 것 가격 x원")


def m22_7_2(r):
    k = r.choice([2, 2, 3])
    t = r.choice([2, 3, 4, 5, 6]) if k == 2 else r.choice([1, 2])
    st = r.choice(["원뿔 모양의 그릇", "원뿔 모양의 깔때기", "원뿔 모양의 컵"])
    return P(f"{st}에 일정한 빠르기로 물을 넣고 있습니다. 물의 높이가 그릇 높이의 {F(Fraction(1, k))}이 될 때까지 {t}분이 걸렸다면, 그릇을 가득 채우려면 몇 분 더 걸릴까요?",
             f"부피의 비 1³:{k}³=1:{k**3}, {t}×{k**3}-{t}", f"{t*k**3-t}분", "부피의 비",
             svg(pg([(10, 8), (90, 8), (50, 72)], "#fff") + pg([(50 - 40 / k, 72 - 64 / k), (50 + 40 / k, 72 - 64 / k), (50, 72)], "#bfe3f2", BLUE), 100, 80, 26),
             xdef="더 걸리는 x분")


def m22_7_3(r):
    while True:
        m, n = r.randint(1, 5), r.randint(2, 7)
        S = r.randint(3, 40) * m * m
        if m < n and gcd(m, n) == 1:
            break
    st = r.choice(["닮은 두 삼각형", "닮은 두 사각형 모양의 텃밭", "닮은 두 오각형 모양의 타일"])
    return P(f"{st}의 닮음비가 {m}:{n}입니다. 작은 도형의 넓이가 {S}cm²일 때, 큰 도형의 넓이를 구하세요.",
             f"{m*m}:{n*n}={S}:x → {lin(m*m,0)}={n*n*S}", f"{S*n*n//(m*m)}cm²", "넓이의 비", xdef="큰 넓이 x cm²")


def m22_7_4(r):
    while True:
        m, n = r.randint(1, 3), r.randint(2, 5)
        V = r.randint(2, 30) * m ** 3
        if m < n and gcd(m, n) == 1:
            break
    st = r.choice([("닮은 두 컵", "작은 컵에는 물이", "mL", "큰 컵에는 물이 몇 mL 들어갈까요?"),
                   ("같은 재료로 만든 닮은 두 인형", "작은 인형의 무게가", "g", "큰 인형의 무게는 몇 g일까요?"),
                   ("닮은 두 직육면체 모양 상자", "작은 상자의 부피가", "cm³", "큰 상자의 부피는 몇 cm³일까요?")])
    return P(f"{st[0]}의 닮음비가 {m}:{n}입니다. {st[1]} {V}{st[2]}{' 들어갈 때' if 'mL' in st[2] else '일 때'}, {st[3]}",
             f"{m**3}:{n**3}={V}:x → {lin(m**3,0)}={n**3*V}", f"{N(V*n**3//m**3)}{st[2]}", "부피의 비", xdef="큰 쪽 x")


def m22_7_5(r):
    while True:
        m, n = r.randint(1, 4), r.randint(2, 5)
        V = r.randint(2, 20) * m ** 3
        if m < n and gcd(m, n) == 1:
            break
    st = r.choice(["닮은 두 원기둥", "닮은 두 정육면체", "닮은 두 직육면체"])
    return P(f"{st}의 겉넓이의 비가 {m*m}:{n*n}입니다. 작은 입체도형의 부피가 {V}cm³일 때, 큰 입체도형의 부피를 구하세요.",
             f"닮음비 {m}:{n}, 부피비 {m**3}:{n**3}, {lin(m**3,0)}={n**3*V}", f"{N(V*n**3//m**3)}cm³", "겉넓이와 부피", xdef="큰 부피 x cm³")


def m22_7_6(r):
    while True:
        m, n = r.randint(1, 3), r.randint(2, 6)
        p = r.randint(1, 6) * 100 * m * m
        if m < n and gcd(m, n) == 1:
            break
    st = r.choice(["닮은 두 상자", "닮은 두 조각상", "닮은 두 의자"])
    return P(f"{st}의 닮음비가 {m}:{n}입니다. 작은 것의 겉면을 칠하는 데 페인트 {N(p)}mL가 들었다면, 큰 것의 겉면을 칠하는 데는 몇 mL가 필요할까요?",
             f"{m*m}:{n*n}={p}:x → {lin(m*m,0)}={n*n*p}", f"{N(p*n*n//(m*m))}mL", "넓이의 비", xdef="페인트 x mL")


# ===================== Part 8 피타고라스 정리 활용 =====================
def m22_8_1(r):
    a, b, c = tri3(r, 50)
    st = r.choice([("직사각형 모양의 운동장", "m", "대각선의 길이"), ("직사각형 모양의 TV 화면", "cm", "대각선의 길이"),
                   ("직사각형 모양의 공원", "m", "대각선으로 가로지르는 길의 길이")])
    return P(f"가로가 {b}{st[1]}, 세로가 {a}{st[1]}인 {st[0]}이 있습니다. {st[2]}는 몇 {st[1]}일까요?",
             f"x²={b}²+{a}²={c*c}", f"{c}{st[1]}", "대각선의 길이", rect_fig(f"{b}{st[1]}", f"{a}{st[1]}"), xdef="대각선 x")


def m22_8_2(r):
    a, b, c = tri3(r, 30)
    if r.random() < 0.5:
        return P(f"길이가 {c}m인 사다리를 벽에 기대어 세웠습니다. 사다리의 아래 끝이 벽에서 {a}m 떨어져 있을 때, 사다리의 위 끝은 바닥에서 몇 m 높이에 있을까요?",
                 f"x²+{a}²={c}²", f"{b}m", "사다리", ladder_fig(f"{c}m", f"{a}m", "x"), xdef="높이 x m")
    return P(f"높이가 {b}m인 벽의 꼭대기에 사다리를 걸쳤더니 사다리의 아래 끝이 벽에서 {a}m 떨어졌습니다. 사다리의 길이는 몇 m일까요?",
             f"x²={a}²+{b}²", f"{c}m", "사다리", ladder_fig("x", f"{a}m", f"{b}m"), xdef="사다리 x m")


def m22_8_3(r):
    a, b, c = tri3(r, 60)
    a, b, c = a * 10, b * 10, c * 10
    if c > 500:
        a, b, c = a // 10 * 5, b // 10 * 5, c // 10 * 5
    st = r.choice(["직사각형 모양의 공원", "직사각형 모양의 운동장", "직사각형 모양의 광장"])
    return P(f"가로 {b}m, 세로 {a}m인 {st}의 한 꼭짓점에서 맞은편 꼭짓점까지 갈 때, 가장자리를 따라가지 않고 대각선으로 가로질러 가면 몇 m 덜 걷게 될까요?",
             f"x²={b}²+{a}², x={c}, {a}+{b}-{c}", f"{a+b-c}m", "지름길", rect_fig(f"{b}m", f"{a}m"), xdef="대각선 x m")


def m22_8_4(r):
    a, b, c = tri3(r, 30)
    if r.random() < 0.5:
        a, b = b, a
    st = r.choice([("배가 항구에서 동쪽으로", "북쪽으로", "km", "항구"), ("드론이 출발점에서 동쪽으로", "북쪽으로", "m", "출발점"),
                   ("{n} 집에서 동쪽으로", "북쪽으로", "km", "집")])
    who = nm(r)
    s0 = st[0].replace("{n}", J(who, "은는"))
    return P(f"{s0} {a}{st[2]}, 다시 {st[1]} {b}{st[2]} 이동했습니다. 지금 위치에서 {st[3]}까지의 직선 거리는 몇 {st[2]}일까요?",
             f"x²={a}²+{b}²", f"{c}{st[2]}", "직선 거리", rt_fig(f"{b}", f"{a}", "x"), xdef="거리 x")


def m22_8_5(r):
    a = r.randint(2, 12)
    k = r.choice([0, 1, 2])
    if k == 0:
        st = r.choice(["정사각형 모양의 손수건", "정사각형 모양의 타일", "정사각형 모양의 색종이"])
        return P(f"한 변의 길이가 {a}cm인 {st}의 대각선의 길이를 구하세요. (근호를 사용하여 나타내세요.)",
                 f"x²={a}²+{a}²={2*a*a}, x={a}√2", f"{a}√2cm", "대각선(근호)", rect_fig(f"{a}cm", "", True), xdef="대각선 x cm")
    if k == 1:
        return P(f"두 변의 길이가 {a}cm로 같은 직각이등변삼각형 모양의 삼각자가 있습니다. 빗변의 길이를 구하세요. (근호를 사용하여 나타내세요.)",
                 f"x²={a}²+{a}²={2*a*a}, x={a}√2", f"{a}√2cm", "빗변(근호)", rt_fig(f"{a}cm", f"{a}cm", "x"), xdef="빗변 x cm")
    return P(f"가로가 {2*a}cm, 세로가 {a}cm인 직사각형 모양의 사진의 대각선의 길이를 구하세요. (근호를 사용하여 나타내세요.)",
             f"x²={2*a}²+{a}²={5*a*a}, x={a if a>1 else ''}√5", f"{a if a>1 else ''}√5cm", "대각선(근호)", rect_fig(f"{2*a}cm", f"{a}cm"), xdef="대각선 x cm")


def m22_8_6(r):
    a, b, c = tri3(r, 30)
    if r.random() < 0.5:
        a, b = b, a
    st = r.choice(["나무", "대나무", "전봇대"])
    return P(f"높이가 {a+c}m인 {J(st,'이가')} 바람에 꺾여서, 꺾인 끝이 밑동에서 {b}m 떨어진 땅에 닿았습니다. 꺾인 곳은 땅에서 몇 m 높이일까요?",
             f"x²+{b}²=({a+c}-x)²", f"{a}m", "꺾인 나무", rt_fig("x", f"{b}m", f"{a+c}-x"), xdef="꺾인 높이 x m")


# ===================== Part 9 경우의 수 =====================
def m22_9_1(r):
    if r.random() < 0.5:
        return _m22_9_1b(r)
    a, b, c = r.randint(2, 6), r.randint(2, 5), r.randint(1, 4)
    st = r.choice([("버스", "지하철", "기차", "할머니 댁에 가는 교통편을"), ("만화책", "소설책", "잡지", "읽을 책을"), ("김밥", "떡볶이", "라면", "점심 메뉴를")])
    return P(f"{st[3]} {st[0]} {a}가지, {st[1]} {b}가지, {st[2]} {c}가지 중에서 한 가지만 고르려고 합니다. 고르는 방법은 모두 몇 가지일까요?",
             f"{a}+{b}+{c}={a+b+c}", f"{a+b+c}가지", "합의 법칙", xdef="x 없이 세기")


def _m22_9_1b(r):
    while True:
        n = r.choice([15, 20, 25, 30])
        p, q = r.choice([(3, 5), (4, 7), (3, 7), (5, 7), (4, 9), (6, 7)])
        if p * q > n:
            break
    c = n // p + n // q
    return P(f"1부터 {n}까지의 자연수가 하나씩 적힌 카드 {n}장 중에서 한 장을 뽑을 때, {p}의 배수 또는 {q}의 배수가 나오는 경우는 몇 가지일까요?",
             f"{n//p}+{n//q}={c}", f"{c}가지", "합의 법칙", xdef="x 없이 세기")


def m22_9_2(r):
    a, b, c = r.randint(2, 5), r.randint(2, 4), r.randint(2, 4)
    st = r.choice([("빵", "음료", "디저트", "세트 메뉴를"), ("티셔츠", "바지", "모자", "옷을"), ("주먹밥", "국", "반찬", "도시락을")])
    if r.random() < 0.5:
        return P(f"{st[0]} {a}종류, {st[1]} {b}종류, {st[2]} {c}종류 중에서 각각 한 가지씩 골라 {st[3]} 만드는 방법은 모두 몇 가지일까요?".replace("옷을 만드는", "옷을 입는"),
                 f"{a}×{b}×{c}={a*b*c}", f"{a*b*c}가지", "곱의 법칙",
                 table_html([st[0], st[1], st[2]], [[f"{a}종류", f"{b}종류", f"{c}종류"]], False), xdef="x 없이 세기")
    m, n = r.randint(2, 4), r.randint(2, 4)
    return P(f"집에서 공원까지 가는 길은 {m}가지, 공원에서 도서관까지 가는 길은 {n}가지입니다. 집에서 공원을 거쳐 도서관까지 가는 방법은 모두 몇 가지일까요?",
             f"{m}×{n}={m*n}", f"{m*n}가지", "곱의 법칙", xdef="x 없이 세기")


def m22_9_3(r):
    n = r.randint(4, 6)
    k = r.choice([0, 1, 2])
    if k == 0:
        return P(f"학생 {n}명이 한 줄로 서서 사진을 찍으려고 합니다. 줄을 서는 방법은 모두 몇 가지일까요?",
                 "×".join(str(i) for i in range(n, 0, -1)) + f"={factorial(n)}", f"{factorial(n)}가지", "한 줄로 세우기", xdef="x 없이 세기")
    a, b = nm(r, 2)
    if k == 1:
        return P(f"{a}, {J(b,'을를')} 포함한 학생 {n}명이 한 줄로 설 때, {J(a,'과와')} {J(b,'이가')} 이웃하여 서는 방법은 모두 몇 가지일까요?",
                 f"{factorial(n-1)}×2={factorial(n-1)*2}", f"{factorial(n-1)*2}가지", "이웃하여 서기", xdef="x 없이 묶어 세기")
    return P(f"{J(a,'을를')} 포함한 학생 {n}명이 한 줄로 설 때, {J(a,'이가')} 맨 앞에 서는 방법은 모두 몇 가지일까요?",
             f"{factorial(n-1)}", f"{factorial(n-1)}가지", "한 줄로 세우기", xdef="x 없이 세기")


def m22_9_4(r):
    n = r.randint(4, 9)
    st = r.choice(["반 회장 후보", "동아리 회원", "봉사 활동 지원자"])
    if r.random() < 0.5:
        return P(f"{st} {n}명 중에서 회장 1명, 부회장 1명을 뽑는 방법은 모두 몇 가지일까요?",
                 f"{n}×{n-1}={n*(n-1)}", f"{n*(n-1)}가지", "회장·부회장", xdef="x 없이 세기")
    return P(f"{st} {n}명 중에서 대표 2명을 뽑는 방법은 모두 몇 가지일까요?",
             f"{n}×{n-1}÷2={n*(n-1)//2}", f"{n*(n-1)//2}가지", "대표 뽑기", xdef="x 없이 세기")


def m22_9_5(r):
    n = r.randint(4, 6)
    if r.random() < 0.5:
        nums = list(range(0, n))
        return P(f"0부터 {n-1}까지의 숫자가 하나씩 적힌 카드 {n}장 중에서 2장을 뽑아 두 자리 자연수를 만들 때, 만들 수 있는 수는 모두 몇 개일까요?",
                 f"{n-1}×{n-1}={(n-1)**2}", f"{(n-1)**2}개", "자연수 만들기", cards_fig([str(v) for v in nums]), xdef="x 없이 세기")
    nums = list(range(1, n + 1))
    if r.random() < 0.5:
        return P(f"1부터 {n}까지의 숫자가 하나씩 적힌 카드 {n}장 중에서 3장을 뽑아 세 자리 자연수를 만들 때, 만들 수 있는 수는 모두 몇 개일까요?",
                 f"{n}×{n-1}×{n-2}={n*(n-1)*(n-2)}", f"{n*(n-1)*(n-2)}개", "자연수 만들기", cards_fig([str(v) for v in nums]), xdef="x 없이 세기")
    ev = n // 2
    return P(f"1부터 {n}까지의 숫자가 하나씩 적힌 카드 {n}장 중에서 2장을 뽑아 두 자리 자연수를 만들 때, 짝수는 모두 몇 개일까요?",
             f"일의 자리 {ev}가지 × 십의 자리 {n-1}가지={ev*(n-1)}", f"{ev*(n-1)}개", "자연수 만들기", cards_fig([str(v) for v in nums]), xdef="x 없이 세기")


def m22_9_6(r):
    k = r.choice([0, 1, 2])
    if k == 0:
        s1, s2 = r.sample([4, 5, 6, 8, 9, 10], 2)
        c = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j in (s1, s2))
        return P(f"서로 다른 두 주사위를 동시에 던질 때, 나오는 눈의 수의 합이 {s1} 또는 {s2}인 경우는 모두 몇 가지일까요?",
                 f"합 {s1}: {sum(1 for i in range(1,7) for j in range(1,7) if i+j==s1)}가지, 합 {s2}: {sum(1 for i in range(1,7) for j in range(1,7) if i+j==s2)}가지", f"{c}가지", "주사위",
                 xdef="x 없이 표로 세기")
    if k == 1:
        n = r.randint(2, 4); h = r.randint(1, n - 1)
        return P(f"동전 {n}개를 동시에 던질 때, 앞면이 {h}개 나오는 경우는 모두 몇 가지일까요?",
                 f"{n}개 중 앞면이 될 {h}개 고르기={comb(n,h)}", f"{comb(n,h)}가지", "동전", xdef="x 없이 세기")
    a, b = r.randint(1, 3), r.randint(1, 2)
    return P(f"동전 {a}개와 주사위 {b}개를 동시에 던질 때, 일어나는 모든 경우의 수를 구하세요.",
             "×".join(["2"] * a + ["6"] * b) + f"={2**a*6**b}", f"{2**a*6**b}가지", "곱의 법칙", xdef="x 없이 세기")


def m22_9_7(r):
    n = r.randint(4, 10)
    st = r.choice([("축구 리그전에", "팀", "다른 팀과 한 번씩 경기를 하면", "경기"), ("모임에", "명", "다른 사람과 한 번씩 악수를 하면", "악수"),
                   ("탁구 대회에", "명", "다른 사람과 한 번씩 경기를 하면", "경기")])
    return P(f"{st[0]} {n}{st[1]}이 참가했습니다. 모두 서로 {st[2]}, {st[3]}는 모두 몇 번 하게 될까요?".replace("팀이", "팀이").replace("명이", "명이"),
             f"{n}×{n-1}÷2={n*(n-1)//2}", f"{n*(n-1)//2}번", "리그전·악수", xdef="x 없이 세기")


# ===================== Part 10 확률 =====================
def Fq(fr):
    return F(Fraction(fr), mixed=False)


def m22_10_1(r):
    if r.random() < 0.5:
        a, b, c = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6)
        col = r.choice(["빨간", "파란", "노란"])
        k = {"빨간": a, "파란": b, "노란": c}[col]
        return P(f"주머니에 빨간 구슬 {a}개, 파란 구슬 {b}개, 노란 구슬 {c}개가 들어 있습니다. 구슬 1개를 꺼낼 때 {col} 구슬이 나올 확률을 구하세요.",
                 f"{k}/{a+b+c}", Fq(Fraction(k, a + b + c)), "기본 확률", xdef="x 없이 세기")
    cols = r.choice([["빨강", "파랑", "초록", "노랑"], ["빨강", "빨강", "파랑", "초록"], ["빨강", "파랑", "파랑", "노랑", "초록", "파랑"],
                     ["노랑", "파랑", "노랑", "초록", "노랑", "빨강", "파랑", "초록"]])
    c = r.choice(sorted(set(cols)))
    k = cols.count(c)
    return P(f"그림과 같이 똑같은 크기로 {len(cols)}칸으로 나누어진 회전판을 돌릴 때, 바늘이 {c} 칸을 가리킬 확률을 구하세요. (경계선은 가리키지 않음)",
             f"{k}/{len(cols)}", Fq(Fraction(k, len(cols))), "기본 확률", spin_fig(cols), xdef="x 없이 세기")


def m22_10_2(r):
    if r.random() < 0.5:
        n = r.randint(2, 4)
        return P(f"동전 {n}개를 동시에 던질 때, 적어도 한 개는 앞면이 나올 확률을 구하세요.",
                 f"1-(모두 뒷면)=1-1/{2**n}", Fq(1 - Fraction(1, 2 ** n)), "여사건", xdef="x 없이 반대로")
    while True:
        b, g = r.randint(2, 6), r.randint(2, 6)
        if b + g <= 9:
            break
    pall = Fraction(comb(b, 2), comb(b + g, 2))
    return P(f"남학생 {b}명, 여학생 {g}명 중에서 대표 2명을 뽑을 때, 적어도 한 명은 여학생이 뽑힐 확률을 구하세요.",
             f"1-(둘 다 남학생)=1-{comb(b,2)}/{comb(b+g,2)}", Fq(1 - pall), "여사건", xdef="x 없이 반대로")


def m22_10_3(r):
    if r.random() < 0.5:
        s1, s2 = r.sample([3, 4, 5, 6, 8, 9, 10, 11], 2)
        c1 = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s1)
        c2 = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s2)
        return P(f"서로 다른 두 주사위를 동시에 던질 때, 나오는 눈의 수의 합이 {s1} 또는 {s2}일 확률을 구하세요.",
                 f"{c1}/36+{c2}/36", Fq(Fraction(c1 + c2, 36)), "확률의 덧셈", xdef="x 없이 더하기")
    while True:
        n = r.choice([10, 12, 15, 20])
        p, q = r.choice([(3, 4), (3, 5), (4, 5), (4, 7), (5, 6), (3, 7)])
        if p * q > n:
            break
    c = n // p + n // q
    return P(f"1부터 {n}까지의 자연수가 하나씩 적힌 카드 {n}장 중에서 한 장을 뽑을 때, {p}의 배수 또는 {q}의 배수가 나올 확률을 구하세요.",
             f"{n//p}/{n}+{n//q}/{n}", Fq(Fraction(c, n)), "확률의 덧셈", xdef="x 없이 더하기")


def m22_10_4(r):
    a, b, c, d = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5), r.randint(1, 5)
    if r.random() < 0.5:
        return P(f"주머니 A에는 흰 공 {a}개, 검은 공 {b}개, 주머니 B에는 흰 공 {c}개, 검은 공 {d}개가 있습니다. 각 주머니에서 공을 1개씩 꺼낼 때, 두 공이 모두 흰 공일 확률은?",
                 f"{a}/{a+b}×{c}/{c+d}", Fq(Fraction(a, a + b) * Fraction(c, c + d)), "확률의 곱셈", xdef="x 없이 곱하기")
    n = r.choice([2, 3, 4, 5, 6])
    return P(f"동전 1개와 주사위 1개를 동시에 던질 때, 동전은 앞면이 나오고 주사위는 {n}의 약수의 눈이 나올 확률을 구하세요.",
             f"1/2×{sum(1 for i in range(1,7) if n % i == 0)}/6", Fq(Fraction(1, 2) * Fraction(sum(1 for i in range(1, 7) if n % i == 0), 6)), "확률의 곱셈", xdef="x 없이 곱하기")


def m22_10_5(r):
    a, n = r.randint(2, 5), r.randint(7, 12)
    st = r.choice([("제비", "당첨 제비"), ("카드", "별 모양 카드"), ("쿠폰", "당첨 쿠폰")])
    if r.random() < 0.5:
        return P(f"{n}개의 {st[0]} 중 {J(st[1],'이가')} {a}개 있습니다. 한 개를 뽑아 확인하고 다시 넣지 않은 채 한 개를 더 뽑을 때, 두 개 모두 {st[1]}일 확률은?".replace("카드가", "카드가"),
                 f"{a}/{n}×{a-1}/{n-1}", Fq(Fraction(a, n) * Fraction(a - 1, n - 1)), "안 넣고 뽑기", xdef="x 없이 곱하기")
    return P(f"{n}개의 {st[0]} 중 {J(st[1],'이가')} {a}개 있습니다. 한 개를 뽑아 확인하고 다시 넣은 후 한 개를 더 뽑을 때, 두 개 모두 {st[1]}일 확률은?",
             f"{a}/{n}×{a}/{n}", Fq(Fraction(a, n) ** 2), "넣고 다시 뽑기", xdef="x 없이 곱하기")


def m22_10_6(r):
    p, q = Fraction(r.randint(1, 9), 10), Fraction(r.randint(1, 9), 10)
    a, b = nm(r, 2)
    st = r.choice([("자유투를 성공할", "적어도 한 명은 성공할"), ("과녁을 맞힐", "적어도 한 명은 맞힐"), ("문제를 맞힐", "적어도 한 명은 맞힐")])
    if r.random() < 0.6:
        return P(f"{J(a,'이가')} {st[0]} 확률은 {Fq(p)}, {J(b,'이가')} {st[0]} 확률은 {Fq(q)}입니다. 두 사람이 한 번씩 할 때, {st[1]} 확률을 구하세요.",
                 f"1-(1-{Fp(p)})×(1-{Fp(q)})", Fq(1 - (1 - p) * (1 - q)), "여사건과 곱셈", xdef="x 없이 반대로")
    return P(f"{J(a,'이가')} {st[0]} 확률은 {Fq(p)}, {J(b,'이가')} {st[0]} 확률은 {Fq(q)}입니다. 두 사람이 한 번씩 할 때, 두 사람 모두 {st[0]} 확률은?",
             f"{Fp(p)}×{Fp(q)}", Fq(p * q), "확률의 곱셈", xdef="x 없이 곱하기")


def m22_10_7(r):
    p, q = Fraction(r.randint(1, 9), 10), Fraction(r.randint(1, 9), 10)
    if r.random() < 0.5:
        return P(f"일기예보에서 내일 비가 올 확률은 {Fq(p)}, 모레 비가 올 확률은 {Fq(q)}{'이라고' if has_bat(q.numerator) else '라고'} 합니다. 내일과 모레 이틀 모두 비가 오지 않을 확률을 구하세요.",
                 f"(1-{Fp(p)})×(1-{Fp(q)})", Fq((1 - p) * (1 - q)), "여사건과 곱셈", xdef="x 없이 곱하기")
    return P(f"일기예보에서 내일 비가 올 확률은 {Fq(p)}, 모레 비가 올 확률은 {Fq(q)}{'이라고' if has_bat(q.numerator) else '라고'} 합니다. 내일은 비가 오고, 모레는 비가 오지 않을 확률을 구하세요.",
             f"{Fp(p)}×(1-{Fp(q)})", Fq(p * (1 - q)), "여사건과 곱셈", xdef="x 없이 곱하기")


UNITS = [
    ("이등변삼각형의 성질", "두 밑각의 크기는 같고, 꼭지각의 이등분선은 밑변을 수직이등분!", [m22_1_1, m22_1_2, m22_1_3, m22_1_4, m22_1_5, m22_1_6]),
    ("삼각형의 외심과 내심", "외심은 꼭짓점까지, 내심은 변까지 거리가 같아요.", [m22_2_1, m22_2_2, m22_2_3, m22_2_4, m22_2_5, m22_2_6]),
    ("평행사변형의 성질", "대변·대각은 같고, 대각선은 서로를 이등분해요.", [m22_3_1, m22_3_2, m22_3_3, m22_3_4, m22_3_5, m22_3_6]),
    ("여러 가지 사각형", "마름모 넓이 = 대각선 × 대각선 ÷ 2", [m22_4_1, m22_4_2, m22_4_3, m22_4_4, m22_4_5, m22_4_6]),
    ("도형의 닮음", "대응하는 변의 길이의 비(닮음비)로 비례식을 세워요.", [m22_5_1, m22_5_2, m22_5_3, m22_5_4, m22_5_5, m22_5_6]),
    ("평행선과 선분의 길이의 비", "평행선이 있으면 길이의 비가 같아요. 중점을 이으면 절반!", [m22_6_1, m22_6_2, m22_6_3, m22_6_4, m22_6_5, m22_6_6]),
    ("닮은 도형의 넓이와 부피", "닮음비 m:n → 넓이비 m²:n², 부피비 m³:n³", [m22_7_1, m22_7_2, m22_7_3, m22_7_4, m22_7_5, m22_7_6]),
    ("피타고라스 정리 활용", "직각삼각형에서 (빗변)² = (한 변)² + (다른 변)²", [m22_8_1, m22_8_2, m22_8_3, m22_8_4, m22_8_5, m22_8_6]),
    ("경우의 수", "'또는'은 더하기, '그리고(동시에)'는 곱하기!", [m22_9_1, m22_9_2, m22_9_3, m22_9_4, m22_9_5, m22_9_6, m22_9_7]),
    ("확률", "(확률) = (그 경우의 수) ÷ (모든 경우의 수), '적어도'는 1에서 빼요.", [m22_10_1, m22_10_2, m22_10_3, m22_10_4, m22_10_5, m22_10_6, m22_10_7]),
]
