# 미적분Ⅱ 문장제 템플릿 (2022 개정, 수열의 극한·미분법·적분법)
from common import *
import math

# ================= 이 모듈 전용 도우미 =================
CHECK = False   # 검산 모드: True 이면 LOG 에 (sympy 식, 답의 sympy 표현) 기록
LOG = []
SUPD = {"0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "-": "⁻"}


def ck(expr, val):
    """검산 기록 (CHECK 모드에서만)"""
    if CHECK:
        LOG.append((str(expr), val.sym() if isinstance(val, X) else f"({Fraction(val)})"))


def sup(k):
    return "".join(SUPD[c] for c in str(k))


def pw(v, k):
    return v if k == 1 else v + sup(k)


def sqf(n):
    """n = k²·m (m 제곱인수 없음) → (k, m)"""
    n = int(n); k, m, d = 1, n, 2
    while d * d <= m:
        while m % (d * d) == 0:
            m //= d * d; k *= d
        d += 1
    return k, m


def _mk(key):
    m, p, e, l = key
    return m, p, Fraction(e), tuple(sorted((Fraction(n), j) for n, j in l if j))


class X:
    """정확값 = Σ 유리수 × √m × π^p × e^q × Π(ln n)^j"""

    def __init__(self, d=None):
        self.d = {}
        for k, v in (d or {}).items():
            k = _mk(k)
            self.d[k] = self.d.get(k, 0) + Fraction(v)
        self.d = {k: v for k, v in self.d.items() if v}

    @staticmethod
    def of(v):
        return v if isinstance(v, X) else X({(1, 0, 0, ()): Fraction(v)})

    def __add__(self, o):
        o = X.of(o); d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return X(d)

    __radd__ = __add__

    def __neg__(self):
        return X({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-X.of(o))

    def __rsub__(self, o):
        return X.of(o) + (-self)

    def __mul__(self, o):
        o = X.of(o); d = {}
        for (m1, p1, e1, l1), v1 in self.d.items():
            for (m2, p2, e2, l2), v2 in o.d.items():
                k, m = sqf(m1 * m2)
                ld = {}
                for n, j in l1 + l2:
                    ld[n] = ld.get(n, 0) + j
                key = _mk((m, p1 + p2, e1 + e2, tuple(ld.items())))
                d[key] = d.get(key, 0) + v1 * v2 * k
        return X(d)

    __rmul__ = __mul__

    def __truediv__(self, o):
        return self * (1 / Fraction(o))

    def val(self):
        s = 0.0
        for (m, p, e, l), c in self.d.items():
            t = float(c) * math.sqrt(m) * math.pi ** p * math.exp(e)
            for n, j in l:
                t *= math.log(n) ** j
            s += t
        return s

    def sym(self):
        if not self.d:
            return "0"
        out = []
        for (m, p, e, l), c in self.d.items():
            t = f"({c.numerator})/({c.denominator})*sqrt({m})*pi**({p})*exp(Rational({e.numerator},{e.denominator}))"
            for n, j in l:
                t += f"*log(Rational({n.numerator},{n.denominator}))**({j})"
            out.append(t)
        return "+".join(out)

    def html(self):
        if not self.d:
            return "0"
        out = ""
        for (m, p, e, l), c in self.d.items():
            nu, de = [], []
            if m > 1:
                nu.append(f"√{m}")
            if p:
                (nu if p > 0 else de).append(pw("π", abs(p)))
            if e:
                q = abs(e)
                s = "e" if q == 1 else ("e" + sup(q) if q.denominator == 1 else f"e<sup>{Fp(q)}</sup>")
                (nu if e > 0 else de).append(s)
            for n, j in l:
                s = f"ln {Fp(n)}" if abs(j) == 1 else f"(ln {Fp(n)})" + sup(abs(j))
                (nu if j > 0 else de).append(s)
            a = abs(c)
            ns = ("" if (a.numerator == 1 and nu) else str(a.numerator)) + "".join(nu)
            ds = ("" if a.denominator == 1 else str(a.denominator)) + "".join(de)
            body = ns if not ds else f'<span class="fr"><span>{ns}</span><span>{ds}</span></span>'
            out += ("-" if c < 0 else ("+" if out else "")) + body
        return out

    __str__ = html


def rt(n):
    """√n (간단히)"""
    k, m = sqf(n)
    return X({(m, 0, 0, ()): k})


PI = X({(1, 1, 0, ()): 1})


def EX(q=1):
    return X({(1, 0, Fraction(q), ()): 1}) if q != 0 else X.of(1)


def LN(n):
    """ln n (정수 n=mᵏ 이면 k ln m)"""
    n = Fraction(n)
    if n == 1:
        return X.of(0)
    if n.denominator == 1:
        N_ = n.numerator
        for k in range(int(math.log2(N_)), 1, -1):
            m = round(N_ ** (1 / k))
            for mm in (m - 1, m, m + 1):
                if mm > 1 and mm ** k == N_:
                    return X({(1, 0, 0, ((Fraction(mm), 1),)): k})
    return X({(1, 0, 0, ((n, 1),)): 1})


def PF(fig, *a, **k):
    """그림 붙은 P"""
    return P(*a, fig=fig, **k)


def fr(v):
    """분수/정확값 HTML"""
    if isinstance(v, X):
        return v.html()
    return F(Fraction(v), mixed=False)


def frac(a, b):
    """임의 문자열 분수 HTML"""
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def LIM(s):
    return f"lim<sub>{s}</sub> "


def poly(cs, v="x"):
    """계수 리스트(높은 차수부터) → 'x³-6x²+9x+1'"""
    n = len(cs) - 1; out = ""
    for i, c in enumerate(cs):
        k = n - i; c = Fraction(c)
        if c == 0:
            continue
        a = abs(c)
        if k == 0:
            co = Fp(a)
        elif a == 1:
            co = ""
        else:
            co = Fp(a) if a.denominator == 1 else f"({Fp(a)})"
        out += ("-" if c < 0 else ("+" if out else "")) + co + (pw(v, k) if k else "")
    return out or "0"


def psym(cs, v="x"):
    n = len(cs) - 1
    return "(" + "+".join(f"({Fraction(c)})*{v}**{n-i}" for i, c in enumerate(cs)) + ")"


def pv(cs, x):
    s = Fraction(0)
    for c in cs:
        s = s * x + Fraction(c)
    return s


def pd(cs):
    n = len(cs) - 1
    return [Fraction(c) * (n - i) for i, c in enumerate(cs[:-1])] or [0]


def pint(cs):
    """부정적분 (상수 0)"""
    n = len(cs) - 1
    return [Fraction(c) / (n - i + 1) for i, c in enumerate(cs)] + [0]


def xm(a, v="x"):
    """x-a 꼴 (a<0 이면 x+|a|)"""
    return poly([1, -Fraction(a)], v)


def sg(v):
    """+3 / -3 꼴 (식 이어 쓰기용)"""
    v = Fraction(v)
    return f"+{Fp(v)}" if v >= 0 else f"-{Fp(-v)}"


def plot(curves=(), xr=(-1, 5), yr=(-1, 5), pts=(), opens=(), segs=(), labels=(), fill=None,
         xt=None, yt=None, w=34, axl=("x", "y")):
    """작은 좌표 그래프 SVG. curves=[(f, a, b, 색)], fill=[(x,y),...] 다각형"""
    W, H, L, R, T, B = 120, 96, 9, 7, 7, 9
    sx = lambda x: L + (x - xr[0]) / (xr[1] - xr[0]) * (W - L - R)
    sy = lambda y: H - B - (y - yr[0]) / (yr[1] - yr[0]) * (H - T - B)
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:{w}mm">']
    if fill:
        s.append('<polygon points="' + " ".join(f"{sx(a):.1f},{sy(b):.1f}" for a, b in fill)
                 + f'" fill="{LIGHT}" stroke="none"/>')
    xt = xt or max(1, math.ceil((xr[1] - xr[0]) / 8))
    yt = yt or max(1, math.ceil((yr[1] - yr[0]) / 7))
    ox, oy = sx(min(max(0, xr[0]), xr[1])), sy(min(max(0, yr[0]), yr[1]))
    s.append(f'<line x1="{L-3}" y1="{oy:.1f}" x2="{W-3}" y2="{oy:.1f}" stroke="{CHAR}" stroke-width="0.7"/>')
    s.append(f'<line x1="{ox:.1f}" y1="{H-3}" x2="{ox:.1f}" y2="3" stroke="{CHAR}" stroke-width="0.7"/>')
    s.append(f'<text x="{W-3}" y="{oy-2:.1f}" font-size="6" text-anchor="end">{axl[0]}</text>')
    s.append(f'<text x="{ox+2:.1f}" y="7" font-size="6">{axl[1]}</text>')
    s.append(f'<text x="{ox-2:.1f}" y="{oy+6:.1f}" font-size="5.5" text-anchor="end">O</text>')
    k = math.ceil(xr[0] / xt) * xt
    while k <= xr[1]:
        if k != 0:
            s.append(f'<line x1="{sx(k):.1f}" y1="{oy-1.2:.1f}" x2="{sx(k):.1f}" y2="{oy+1.2:.1f}" stroke="{CHAR}" stroke-width="0.5"/>'
                     f'<text x="{sx(k):.1f}" y="{oy+6.5:.1f}" font-size="5" text-anchor="middle" fill="#555">{k}</text>')
        k += xt
    k = math.ceil(yr[0] / yt) * yt
    while k <= yr[1]:
        if k != 0:
            s.append(f'<line x1="{ox-1.2:.1f}" y1="{sy(k):.1f}" x2="{ox+1.2:.1f}" y2="{sy(k):.1f}" stroke="{CHAR}" stroke-width="0.5"/>'
                     f'<text x="{ox-2.5:.1f}" y="{sy(k)+1.8:.1f}" font-size="5" text-anchor="end" fill="#555">{k}</text>')
        k += yt
    for (a, b), (c, d) in segs:
        s.append(f'<line x1="{sx(a):.1f}" y1="{sy(b):.1f}" x2="{sx(c):.1f}" y2="{sy(d):.1f}" stroke="{RED}" stroke-width="0.7" stroke-dasharray="2,1.5"/>')
    for cv in curves:
        f, a, b = cv[:3]; col = cv[3] if len(cv) > 3 else BLUE
        seg = []
        for i in range(121):
            xx = a + (b - a) * i / 120
            try:
                yy = float(f(xx))
            except (ValueError, ZeroDivisionError, OverflowError):
                yy = None
            if yy is not None and yr[0] - 0.3 <= yy <= yr[1] + 0.3:
                seg.append(f"{sx(xx):.1f},{sy(yy):.1f}")
            else:
                if len(seg) > 1:
                    s.append(f'<polyline points="{" ".join(seg)}" fill="none" stroke="{col}" stroke-width="1.3"/>')
                seg = []
        if len(seg) > 1:
            s.append(f'<polyline points="{" ".join(seg)}" fill="none" stroke="{col}" stroke-width="1.3"/>')
    for a, b in pts:
        s.append(f'<circle cx="{sx(a):.1f}" cy="{sy(b):.1f}" r="1.7" fill="{BLUE}"/>')
    for a, b in opens:
        s.append(f'<circle cx="{sx(a):.1f}" cy="{sy(b):.1f}" r="1.7" fill="#fff" stroke="{BLUE}" stroke-width="0.9"/>')
    for a, b, t in labels:
        s.append(f'<text x="{sx(a):.1f}" y="{sy(b):.1f}" font-size="6" fill="{DEEP}" font-weight="700">{t}</text>')
    s.append("</svg>")
    return "".join(s)


# 특수각: (p, q) → 각 pπ/q 의 (sin, cos)
H2, H3 = rt(2) / 2, rt(3) / 2
TRIG = {(1, 6): (X.of(Fraction(1, 2)), H3), (1, 4): (H2, H2), (1, 3): (H3, X.of(Fraction(1, 2))),
        (1, 2): (X.of(1), X.of(0)), (2, 3): (H3, X.of(Fraction(-1, 2))), (3, 4): (H2, -H2),
        (5, 6): (X.of(Fraction(1, 2)), -H3), (1, 1): (X.of(0), X.of(-1))}


def ang(p, q):
    return fr(PI * Fraction(p, q))


def asym(p, q):
    return f"(pi*{p}/{q})"


def epow(e):
    """e^(식) HTML"""
    return f"e<sup>{e}</sup>"


# ======================================================================
# Part 1 수열의 극한
# ======================================================================
def ca2_1_1(r):
    k = r.randint(0, 2)
    if k == 0:
        p, q, s, u = r.randint(1, 6), r.randint(1, 9), r.randint(1, 6), r.randint(1, 9)
        v = Fraction(p, s)
        ck(f"limit(({p}*n**2+{q}*n)/({s}*n**2+{u}),n,oo)", v)
        return P(f"n번째 주까지 A 도서관 방문자는 ({poly([p, q, 0], 'n')})명, B 도서관은 ({poly([s, 0, u], 'n')})명입니다. n→∞일 때 (A의 방문자)÷(B의 방문자)의 극한값은?",
                 f"분자·분모를 n²으로 나누기 → {p}/{s}", fr(v), "∞/∞ 꼴 극한")
    if k == 1:
        a = r.randint(1, 9)
        v = Fraction(a, 2)
        ck(f"limit(sqrt(n**2+{a}*n)-n,n,oo)", v)
        return P(f"수열 aₙ=√(n²+{a if a > 1 else ''}n)-n의 극한값 {LIM('n→∞')}aₙ을 구하세요.",
                 f"{a}n/(√(n²+{a}n)+n) → {a}/2", fr(v), "∞-∞ 꼴 극한")
    a, b = r.randint(2, 6), r.randint(1, 9)
    v = Fraction(a * a, 2)
    v = Fraction(a, 2)
    ck(f"limit(n*(sqrt(1+{a}/n)-1),n,oo)", v)
    return P(f"수열 aₙ=n(√(1+{frac(a, 'n')})-1)의 극한값 {LIM('n→∞')}aₙ을 구하세요.",
             f"n×({a}/n)/(√(1+{a}/n)+1) → {a}/2", fr(v), "유리화 극한")


def ca2_1_2(r):
    a, b = r.randint(-3, 5), r.randint(2, 6)
    if r.random() < 0.5:
        cnt = 2 * b
        ck(f"len([x for x in range(-60,60) if -1<Rational(x-({a}),{b})<=1])", cnt)
        return P(f"무한등비수열 ((x{sg(-a) if a else ''})/{b})ⁿ이 수렴하도록 하는 정수 x의 개수를 구하세요.",
                 f"-1&lt;(x{sg(-a) if a else ''})/{b}≤1 → {a - b}&lt;x≤{a + b}".replace("&lt;", "<"), f"{cnt}개", "무한등비수열 수렴")
    cnt = b
    ck(f"len([x for x in range(-60,60) if -1<Rational(2*x-({2 * a}),{b})<=1])", cnt)
    return P(f"공비가 (2x{sg(-2 * a) if a else ''})/{b}인 무한등비수열이 수렴하도록 하는 정수 x의 개수를 구하세요.",
             f"-1&lt;(2x{sg(-2 * a) if a else ''})/{b}≤1".replace("&lt;", "<"), f"{cnt}개", "무한등비수열 수렴")


def ca2_1_3(r):
    k = r.randint(0, 2)
    rr = r.choice([Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(2, 3), Fraction(3, 4)])
    if k == 0:
        d = r.choice([100, 200, 300, 400, 600])
        v = d / (1 - rr)
        ck(f"limit({d}*(1-({rr})**n)/(1-{rr}),n,oo)", v)
        return P(f"매일 아침 약 {d}mg을 먹는데, 하루가 지나면 몸속 약의 {fr(rr)} 만 남습니다. 약을 먹은 직후 몸속 약의 양은 날이 지날수록 몇 mg에 가까워질까요?",
                 f"aₙ={d}(1-({Fp(rr)})ⁿ)/(1-{Fp(rr)}) → {d}/(1-{Fp(rr)})", f"{fr(v)} mg", "수열의 극한")
    if k == 1:
        d = r.choice([60, 120, 240])
        v = d / (1 - rr)
        ck(f"limit({d}*(1-({rr})**n)/(1-{rr}),n,oo)", v)
        return P(f"연못에 매년 봄 물고기 {d}마리를 풀어 주는데, 1년이 지나면 물고기의 {fr(rr)} 만 남습니다. 풀어 준 직후 물고기 수는 몇 마리에 가까워질까요?",
                 f"aₙ={d}(1-({Fp(rr)})ⁿ)/(1-{Fp(rr)}) → {d}/(1-{Fp(rr)})", f"{fr(v)}마리", "수열의 극한")
    d = r.choice([10, 20, 30])
    v = d / (1 - rr)
    ck(f"limit({d}*(1-({rr})**n)/(1-{rr}),n,oo)", v)
    return P(f"호수에 매주 오염물질 {d}kg이 흘러들고, 한 주가 지나면 정화되어 {fr(rr)} 만 남습니다. 흘러든 직후 오염물질의 양은 몇 kg에 가까워질까요?",
             f"aₙ={d}(1-({Fp(rr)})ⁿ)/(1-{Fp(rr)}) → {d}/(1-{Fp(rr)})", f"{fr(v)} kg", "수열의 극한")


def ca2_1_4(r):
    while True:
        a, b = r.randint(2, 6), r.randint(2, 6)
        if a != b:
            break
    p = r.randint(1, 4)
    big = max(a, b)
    if a > b:
        v = Fraction(p * a)
        ck(f"limit(({p}*{a}**(n+1)+{b}**n)/({a}**n-{b}**n),n,oo)", v)
        q = f"{frac(f'{str(p) + '·' if p > 1 else chr(0)}{a}ⁿ⁺¹+{b}ⁿ'.replace(chr(0), ''), f'{a}ⁿ-{b}ⁿ')}"
    else:
        v = Fraction(1, p * b)
        ck(f"limit(({a}**n+{b}**(n+1))/({a}**(n+1)+{p}*{b}**(n+2)),n,oo)", Fraction(1, p * b))
        q = f"{frac(f'{a}ⁿ+{b}ⁿ⁺¹', f'{a}ⁿ⁺¹+{str(p) + '·' if p > 1 else chr(0)}{b}ⁿ⁺²'.replace(chr(0), ''))}"
    return P(f"수열의 극한 {LIM('n→∞')}{q}의 값을 구하세요.",
             f"분자·분모를 {big}ⁿ으로 나누기", fr(v), "지수 꼴 극한")


def stair_svg(nst=4):
    s = [f'<svg viewBox="0 0 90 80" class="fig" style="width:26mm">']
    s.append(f'<polygon points="10,70 80,70 10,0" fill="none" stroke="{CHAR}" stroke-width="0.8"/>')
    pts = "10,70 "
    for i in range(nst):
        x1 = 10 + 70 * i / nst; x2 = 10 + 70 * (i + 1) / nst; y = 70 * (i + 1) / nst
        pts += f"{x1:.1f},{y:.1f} {x2:.1f},{y:.1f} "
    pts += "80,70"
    s.append(f'<polygon points="{pts}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1"/>')
    s.append("</svg>")
    return "".join(s)


def ca2_1_5(r):
    a = r.randint(2, 8)
    v = Fraction(a * a, 2)
    ck(f"limit({a}**2*(n-1)/(2*n),n,oo)", v)
    what = r.choice(["직각이등변삼각형 모양 땅", "직각이등변삼각형 모양 종이", "삼각형 모양 텃밭"])
    return P(f"두 변이 {a}m인 {what} 안에 그림처럼 같은 폭의 n칸 계단 모양을 채웠더니 넓이가 {a * a}(n-1)/(2n) m²였습니다. n→∞일 때 넓이의 극한값은?",
             f"{a * a}(n-1)/(2n) → {a * a}/2", f"{fr(v)} m²", "도형과 극한", stair_svg())


# ======================================================================
# Part 2 급수
# ======================================================================
def ca2_2_1(r):
    rr = r.choice([Fraction(1, 2), Fraction(1, 3), Fraction(2, 3), Fraction(3, 4), Fraction(3, 5), Fraction(4, 5)])
    h = rr.denominator * r.randint(1, 5)
    tot = h * (1 + rr) / (1 - rr)
    what = r.choice(["공", "고무공", "탱탱볼"])
    ck(f"{h}+2*Sum({h}*({rr})**n,(n,1,oo)).doit()", tot)
    return P(f"{h}m 높이에서 떨어뜨린 {what}이 땅에 닿을 때마다 직전 높이의 {fr(rr)} 만큼 튀어 오릅니다. {what}이 멈출 때까지 움직인 거리의 총합은?",
             f"{h}+2×{Fp(h * rr)}/(1-{Fp(rr)})", f"{fr(tot)} m", "튀는 공 거리")


def nest_svg():
    s = [f'<svg viewBox="0 0 80 80" class="fig" style="width:24mm">']
    pts = [(5, 5), (75, 5), (75, 75), (5, 75)]
    for i in range(4):
        s.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="{LIGHT if i % 2 == 0 else "#fff"}" stroke="{DEEP}" stroke-width="0.8"/>')
        pts = [((pts[j][0] + pts[(j + 1) % 4][0]) / 2, (pts[j][1] + pts[(j + 1) % 4][1]) / 2) for j in range(4)]
    s.append("</svg>")
    return "".join(s)


def ca2_2_2(r):
    k = r.randint(0, 2)
    a = r.randint(2, 10)
    if k == 0:
        v = Fraction(2 * a * a)
        ck(f"Sum({a * a}*Rational(1,2)**n,(n,0,oo)).doit()", v)
        return P(f"한 변이 {a}cm인 정사각형의 각 변의 중점을 이어 정사각형을 그리는 일을 한없이 반복합니다. 그린 모든 정사각형의 넓이의 합은? (처음 정사각형 포함)",
                 f"{a * a}+{Fp(Fraction(a * a, 2))}+… = {a * a}/(1-1/2)", f"{fr(v)} cm²", "넓이의 합", nest_svg())
    if k == 1:
        v = 2 * a * a * PI
        ck(f"Sum(pi*{a * a}*Rational(1,2)**n,(n,0,oo)).doit()", v)
        return P(f"반지름 {a}cm인 원에 내접하는 정사각형, 그 정사각형에 내접하는 원을 계속 그립니다. 그린 모든 원의 넓이의 합은? (처음 원 포함)",
                 f"반지름² 비 1/2 → {a * a}π/(1-1/2)", f"{fr(v)} cm²", "넓이의 합", nest_svg())
    v = rt(3) * Fraction(a * a, 3)
    ck(f"Sum(sqrt(3)/4*{a * a}*Rational(1,4)**n,(n,0,oo)).doit()", v)
    return P(f"한 변이 {a}cm인 정삼각형의 세 변의 중점을 이어 정삼각형을 그리는 일을 한없이 반복합니다. 그린 모든 정삼각형의 넓이의 합은?",
             f"(√3/4)×{a * a}/(1-1/4)", f"{fr(v)} cm²", "넓이의 합", nest_svg())


def ca2_2_3(r):
    rr = r.choice([Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(4, 5), Fraction(1, 3)])
    if r.random() < 0.6:
        L = rr.denominator * r.randint(1, 6) * 10
        tot = L / (1 - rr)
        what, unit = r.choice([("그네가 처음 한 번 흔들릴 때 {L}cm를 움직이고", "cm"),
                               ("시계추가 처음 한 번 흔들릴 때 {L}cm를 움직이고", "cm"),
                               ("굴러가던 공이 첫 1초 동안 {L}cm를 가고", "cm")])
        ck(f"Sum({L}*({rr})**n,(n,0,oo)).doit()", tot)
        return P(f"{what.format(L=L)}, 그 뒤로는 바로 앞의 {fr(rr)}씩 움직입니다. 멈출 때까지 움직인 거리의 총합은?",
                 f"{L}/(1-{Fp(rr)})", f"{fr(tot)}{unit}", "무한등비급수")
    a = r.randint(1, 6); S_ = a * r.randint(2, 5)
    rv = 1 - Fraction(a, S_)
    ck(f"solve({a}/(1-x)-{S_},x)[0]", rv)
    return P(f"첫째항이 {a}인 무한등비급수의 합이 {S_}입니다. 공비를 구하세요.",
             f"{a}/(1-x)={S_} → {S_}(1-x)={a}", fr(rv), "무한등비급수", xdef="공비 x")


def ca2_2_4(r):
    d = r.randint(1, 3); c = d * r.randint(1, 4)
    v = Fraction(c, d) * sum(Fraction(1, i) for i in range(1, d + 1))
    ck(f"Sum({c}/(n*(n+{d})),(n,1,oo)).doit()", v)
    return P(f"급수 Σ<sub>n=1</sub><sup>∞</sup> {frac(c, f'n(n+{d})')}의 합을 구하세요. (부분분수로 나누어 보세요)",
             f"{c}/(n(n+{d}))={Fp(Fraction(c, d))}(1/n-1/(n+{d}))", fr(v), "부분분수 급수")


def ca2_2_5(r):
    if r.random() < 0.5:
        a, b = r.randint(0, 9), r.randint(0, 9)
        while a == b:
            b = r.randint(0, 9)
        v = Fraction(10 * a + b, 99)
        ck(f"Sum({10 * a + b}*Rational(1,100)**n,(n,1,oo)).doit()", v)
        return P(f"순환소수 0.{a}̇{b}̇는 첫째항 0.{a}{b}, 공비 {frac(1, 100)}인 무한등비급수의 합입니다. 이것을 분수로 나타내세요.",
                 f"({10 * a + b}/100)/(1-1/100)", fr(v), "순환소수와 급수")
    a, b = r.randint(1, 9), r.randint(0, 9)
    while a == b:
        b = r.randint(0, 9)
    v = Fraction(a, 10) + Fraction(b, 90)
    ck(f"Rational({a},10)+Sum({b}*Rational(1,10)**n,(n,2,oo)).doit()", v)
    return P(f"순환소수 0.{a}{b}̇를 무한등비급수 0.{a}+0.0{b}+0.00{b}+…로 보고 분수로 나타내세요.",
             f"{a}/10+({b}/100)/(1-1/10)", fr(v), "순환소수와 급수")


# ======================================================================
# Part 3 지수·로그함수의 극한과 미분
# ======================================================================
def ca2_3_1(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    k = r.randint(0, 3)
    v = Fraction(a, b)
    if k == 0:
        ck(f"limit((exp({a}*x)-1)/({b}*x),x,0)", v)
        q = frac(f"{epow(f'{a}x' if a > 1 else 'x')}-1", f"{b if b > 1 else ''}x")
    elif k == 1:
        ck(f"limit(log(1+{a}*x)/({b}*x),x,0)", v)
        q = frac(f"ln(1+{a if a > 1 else ''}x)", f"{b if b > 1 else ''}x")
    elif k == 2:
        ck(f"limit((exp({a}*x)-1)/log(1+{b}*x),x,0)", v)
        q = frac(f"{epow(f'{a}x' if a > 1 else 'x')}-1", f"ln(1+{b if b > 1 else ''}x)")
    else:
        c = r.choice([2, 3, 5])
        v = LN(c) / b
        ck(f"limit(({c}**x-1)/({b}*x),x,0)", v)
        q = frac(f"{c}<sup>x</sup>-1", f"{b if b > 1 else ''}x")
    return P(f"극한값 {LIM('x→0')}{q}를 구하세요.",
             "(eˣ-1)/x→1, ln(1+x)/x→1, (aˣ-1)/x→ln a 이용", fr(v), "지수·로그 극한")


def ca2_3_2(r):
    k = r.randint(0, 2)
    if k == 0:
        a, b = r.randint(1, 4), r.randint(1, 3)
        v = EX(a * b)
        ck(f"limit((1+{a}*x)**({b}/x),x,0)", v)
        return P(f"극한값 {LIM('x→0')}(1+{a if a > 1 else ''}x)<sup>{b}/x</sup>를 구하세요.",
                 f"((1+{a}x)^(1/({a}x)))^({a * b}) → e^{a * b}", fr(v), "e의 정의")
    if k == 1:
        a, b = r.randint(1, 3), r.randint(1, 3)
        v = EX(a * b)
        ck(f"limit((1+Rational({a},1)/n)**({b}*n),n,oo)", v)
        return P(f"극한값 {LIM('n→∞')}(1+{frac(a, 'n')})<sup>{b if b > 1 else ''}n</sup>을 구하세요.",
                 f"((1+{a}/n)^(n/{a}))^({a * b}) → e^{a * b}", fr(v), "e의 정의")
    A = r.choice([100, 200, 500, 1000]); rate = r.choice([2, 4, 5, 10])
    v = A * EX(Fraction(rate, 100))
    ck(f"limit({A}*(1+Rational({rate},100)/n)**n,n,oo)", v)
    return P(f"{A}만 원을 연이율 {rate}%로 1년 동안 맡깁니다. 1년을 n번 나누어 복리로 계산하면 {A}(1+{frac(D(Decimal(rate) / 100), 'n')})ⁿ만 원입니다. n→∞일 때 원리합계는?",
             f"{A}×((1+{rate}/(100n))^(100n/{rate}))^({rate}/100)", f"{fr(v)} 만 원", "연속 복리")


def ca2_3_3(r):
    k = r.randint(0, 2); x0 = r.randint(0, 2)
    if k == 0:
        a = r.randint(-3, 4)
        v = (x0 + a + 1) * EX(x0)
        ck(f"diff((x+({a}))*exp(x),x).subs(x,{x0})", v)
        return P(f"함수 f(x)={f'({xm(-a)})' if a else 'x'}{epow('x')}에 대하여 f'({x0})의 값을 구하세요.",
                 f"f'(x)={epow('x')}+({xm(-a)}){epow('x')}=(x{sg(a + 1) if a + 1 else ''}){epow('x')}".replace("<sup>", "^").replace("</sup>", ""), fr(v), "지수함수 미분")
    if k == 1:
        v = (x0 * x0 + 2 * x0) * EX(x0)
        x0 = x0 or 1; v = (x0 * x0 + 2 * x0) * EX(x0)
        ck(f"diff(x**2*exp(x),x).subs(x,{x0})", v)
        return P(f"함수 f(x)=x²{epow('x')}에 대하여 f'({x0})의 값을 구하세요.",
                 "f'(x)=2xe^x+x²e^x", fr(v), "지수함수 미분")
    a = r.randint(2, 4)
    v = a * EX(a * x0) + 1
    ck(f"diff(exp({a}*x)+x,x).subs(x,{x0})", v)
    return P(f"함수 f(x)={epow(f'{a}x')}+x에 대하여 f'({x0})의 값을 구하세요.",
             f"f'(x)={a}e^({a}x)+1", fr(v), "지수함수 미분")


def ca2_3_4(r):
    k = r.randint(0, 2)
    if k == 0:
        a, x0 = r.randint(1, 9), r.randint(1, 4)
        v = Fraction(2 * x0, x0 * x0 + a)
        ck(f"diff(log(x**2+{a}),x).subs(x,{x0})", v)
        return P(f"함수 f(x)=ln(x²+{a})에 대하여 f'({x0})의 값을 구하세요.",
                 f"f'(x)=2x/(x²+{a})", fr(v), "로그함수 미분")
    if k == 1:
        m = r.randint(1, 4)
        v = X.of(m + 1)
        ck(f"diff(x*log(x),x).subs(x,exp({m}))", v)
        return P(f"함수 f(x)=x ln x에 대하여 f'({fr(EX(m))})의 값을 구하세요.",
                 f"f'(x)=ln x+1 → {m}+1", fr(v), "로그함수 미분")
    c, x0 = r.choice([2, 3, 10]), r.randint(1, 5)
    v = X.of(Fraction(1, x0)) * X({(1, 0, 0, ((c, -1),)): 1})
    ck(f"diff(log(x,{c}),x).subs(x,{x0})", v)
    return P(f"함수 f(x)=log<sub>{c}</sub>x에 대하여 f'({x0})의 값을 구하세요.",
             f"f'(x)=1/(x ln {c})", fr(v), "로그함수 미분")


def ca2_3_5(r):
    T = r.choice([1, 2, 5, 10]); n = r.randint(1, 4)
    fig = plot([(lambda t: 4 * 2 ** (-t), 0, 5)], xr=(-0.4, 5.3), yr=(-0.4, 4.6), xt=10, yt=10, axl=("t", "양"))
    if r.random() < 0.5:
        M0 = 2 ** n * r.choice([1, 2, 5, 10])
        v = -Fraction(M0, T * 2 ** n) * LN(2)
        what = r.choice(["방사성 물질", "몸속 약 성분"])
        unit = "년" if what == "방사성 물질" else "시간"
        ck(f"diff({M0}*2**(-t/{T}),t).subs(t,{n * T})", v)
        return PF(fig, f"{what} {M0}g은 {T}{unit}마다 절반이 되어 t{unit} 후 {M0}×2<sup>-t/{T}</sup> g입니다. t={n * T}일 때 양의 순간변화율(g/{unit})은?",
                 f"m'(t)={M0}×2^(-t/{T})×(-ln 2/{T})", fr(v), "지수함수 미분")
    N0 = r.choice([10, 50, 100])
    v = Fraction(N0 * 2 ** n, T) * LN(2)
    ck(f"diff({N0}*2**(t/{T}),t).subs(t,{n * T})", v)
    return PF(fig, f"세균 {N0}마리가 {T}시간마다 2배가 되어 t시간 후 {N0}×2<sup>t/{T}</sup>마리입니다. t={n * T}일 때 세균 수의 순간변화율(마리/시간)은?",
             f"N'(t)={N0}×2^(t/{T})×(ln 2/{T})", fr(v), "지수함수 미분")


# ======================================================================
# Part 4 삼각함수의 극한과 미분
# ======================================================================
def ca2_4_1(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    k = r.randint(0, 2)
    A = f"{a}x" if a > 1 else "x"; B = f"{b}x" if b > 1 else "x"
    if k == 0:
        v = Fraction(a, b)
        ck(f"limit(sin({a}*x)/({b}*x),x,0)", v)
        q = frac(f"sin {A}", B)
    elif k == 1:
        v = Fraction(a, b)
        ck(f"limit(tan({a}*x)/sin({b}*x),x,0)", v)
        q = frac(f"tan {A}", f"sin {B}")
    else:
        v = Fraction(a * a, 2 * b)
        ck(f"limit((1-cos({a}*x))/({b}*x**2),x,0)", v)
        q = frac(f"1-cos {A}", f"{b if b > 1 else ''}x²")
    return P(f"극한값 {LIM('x→0')}{q}를 구하세요.", "sin x/x→1 이용", fr(v), "삼각함수 극한")


def ca2_4_2(r):
    p, q = r.choice(list(TRIG)); s, c = TRIG[(p, q)]
    k = r.randint(0, 1)
    if k == 0:
        a, b = r.randint(1, 5), r.randint(1, 5)
        v = a * c - b * s
        ck(f"diff({a}*sin(x)+{b}*cos(x),x).subs(x,{asym(p, q)})", v)
        return P(f"함수 f(x)={a if a > 1 else ''}sin x+{b if b > 1 else ''}cos x에 대하여 f'({ang(p, q)})의 값을 구하세요.",
                 f"f'(x)={a}cos x-{b}sin x", fr(v), "삼각함수 미분")
    v = s + PI * Fraction(p, q) * c
    ck(f"diff(x*sin(x),x).subs(x,{asym(p, q)})", v)
    return P(f"함수 f(x)=x sin x에 대하여 f'({ang(p, q)})의 값을 구하세요.",
             "f'(x)=sin x+x cos x", fr(v), "삼각함수 미분")


def ca2_4_3(r):
    if r.random() < 0.5:
        d = r.randint(2, 6) * 10
        h1 = r.randint(1, 4) * 10; h2 = h1 + r.randint(1, 5) * 10
        v = Fraction(Fraction(h2, d) - Fraction(h1, d), 1 + Fraction(h1 * h2, d * d))
        what = r.choice(["전광판", "건물 벽의 현수막", "절벽의 폭포"])
        ck(f"tan(atan(Rational({h2},{d}))-atan(Rational({h1},{d})))", v)
        return P(f"{what}의 아래 끝은 높이 {h1}m, 위 끝은 {h2}m입니다. {d}m 떨어진 땅 위에서 아래 끝과 위 끝을 바라본 각의 차를 θ라 할 때 tan θ는?",
                 f"tan(β-α)=({h2}/{d}-{h1}/{d})/(1+{h1}/{d}×{h2}/{d})", fr(v), "덧셈정리 활용")
    a, b = r.randint(1, 4), r.choice([Fraction(1, 2), Fraction(1, 3), Fraction(2, 3), Fraction(1, 4), Fraction(-1, 2)])
    if 1 - a * b == 0:
        b = Fraction(1, 5)
    v = (a + b) / (1 - a * b)
    ck(f"tan(atan({a})+atan(Rational({b.numerator},{b.denominator})))", v)
    return P(f"tan α={a}, tan β={fr(b)}일 때, tan(α+β)의 값을 구하세요.",
             f"({a}+({Fp(b)}))/(1-{a}×({Fp(b)}))", fr(v), "덧셈정리")


def ca2_4_4(r):
    k = r.choice([2, 3, 4, 6])
    t0 = r.choice([x for x in range(1, 2 * k) if (Fraction(x, k).numerator, Fraction(x, k).denominator) in TRIG])
    fq = Fraction(t0, k); s, c = TRIG[(fq.numerator, fq.denominator)]
    if r.random() < 0.5:
        A = r.randint(2, 10)
        v = PI * Fraction(A, k) * c
        ck(f"diff({A}*sin(pi*t/{k}),t).subs(t,{t0})", v)
        return P(f"용수철에 매달린 추의 t초 후 위치가 x={A}sin{frac('π', k)}t (cm)입니다. t={t0}일 때 추의 속도(cm/초)를 구하세요.",
                 f"v=({A}π/{k})cos(πt/{k})", fr(v), "삼각함수 미분")
    R, h = r.randint(5, 20), r.randint(25, 40)
    v = PI * Fraction(R, k) * s
    ck(f"diff({h}-{R}*cos(pi*t/{k}),t).subs(t,{t0})", v)
    return P(f"관람차 칸의 t분 후 높이가 ({h}-{R}cos{frac('π', k)}t)m입니다. t={t0}일 때 높이의 순간변화율(m/분)을 구하세요.",
             f"h'(t)=({R}π/{k})sin(πt/{k})", fr(v), "삼각함수 미분")


def sector_svg():
    import math as m
    th = 0.75
    P_ = (10 + 60 * m.cos(th), 70 - 60 * m.sin(th)); Hx = P_[0]
    return (f'<svg viewBox="0 0 80 80" class="fig" style="width:24mm">'
            f'<path d="M10,70 L70,70 A60,60 0 0,0 {P_[0]:.1f},{P_[1]:.1f} Z" fill="{LIGHT}" stroke="{DEEP}" stroke-width="0.9"/>'
            f'<line x1="{P_[0]:.1f}" y1="{P_[1]:.1f}" x2="{Hx:.1f}" y2="70" stroke="{RED}" stroke-dasharray="2,1.5" stroke-width="0.8"/>'
            f'<text x="6" y="77" font-size="6">O</text><text x="70" y="77" font-size="6">A</text>'
            f'<text x="{P_[0]:.1f}" y="{P_[1]-2:.1f}" font-size="6">P</text><text x="{Hx-2:.1f}" y="77" font-size="6">H</text>'
            f'<text x="20" y="66" font-size="6">θ</text></svg>')


def ca2_4_5(r):
    rr = r.randint(1, 8)
    k = r.randint(0, 2)
    base = f"반지름 {rr}인 부채꼴 OAP에서 ∠AOP=θ이고, P에서 OA에 내린 수선의 발을 H라 합니다."
    if k == 0:
        v = Fraction(rr, 2)
        ck(f"limit({rr}*(1-cos(x))/x**2,x,0)", v)
        return P(f"{base} {LIM('θ→0+')}{frac('AH', 'θ²')}의 값은?", f"AH={rr}(1-cos θ)", fr(v), "도형과 삼각 극한", sector_svg())
    if k == 1:
        v = Fraction(rr)
        ck(f"limit({rr}*sin(x)/x,x,0)", v)
        return P(f"{base} {LIM('θ→0+')}{frac('PH', 'θ')}의 값은?", f"PH={rr}sin θ", fr(v), "도형과 삼각 극한", sector_svg())
    v = Fraction(rr * rr, 12)
    ck(f"limit(({rr}**2*x/2-{rr}**2*sin(x)/2)/x**3,x,0)", v)
    return P(f"반지름 {rr}인 부채꼴 OAP(∠AOP=θ)에서 부채꼴의 넓이를 S(θ), 삼각형 OAP의 넓이를 T(θ)라 할 때 {LIM('θ→0+')}{frac('S(θ)-T(θ)', 'θ³')}은?",
             f"S-T={rr * rr}(θ-sin θ)/2", fr(v), "도형과 삼각 극한", sector_svg())


# ======================================================================
# Part 5 여러 가지 미분법
# ======================================================================
def ca2_5_1(r):
    k = r.randint(0, 2)
    if k == 0:
        while True:
            a, b, c, x0 = r.randint(1, 4), r.randint(-5, 5), r.randint(1, 5), r.randint(0, 3)
            if a * c != b:
                break
        v = Fraction(a * c - b, (x0 + c) ** 2)
        ck(f"diff(({a}*x+({b}))/(x+{c}),x).subs(x,{x0})", v)
        return P(f"함수 f(x)={frac(poly([a, b]), f'x+{c}')}에 대하여 f'({x0})의 값을 구하세요.",
                 f"f'(x)=({a}(x+{c})-({poly([a, b])}))/(x+{c})²", fr(v), "몫의 미분법")
    if k == 1:
        a, x0 = r.randint(1, 9), r.randint(1, 3)
        v = Fraction(a - x0 * x0, (x0 * x0 + a) ** 2)
        ck(f"diff(x/(x**2+{a}),x).subs(x,{x0})", v)
        return P(f"함수 f(x)={frac('x', f'x²+{a}')}에 대하여 f'({x0})의 값을 구하세요.",
                 f"f'(x)=({a}-x²)/(x²+{a})²", fr(v), "몫의 미분법")
    a, b, x0 = r.randint(1, 9), r.randint(-4, 4), r.randint(1, 3)
    v = 1 - Fraction(a, x0 * x0)
    ck(f"diff((x**2+({b})*x+{a})/x,x).subs(x,{x0})", v)
    return P(f"함수 f(x)={frac(poly([1, b, a]), 'x')}에 대하여 f'({x0})의 값을 구하세요.",
             f"f(x)=x{sg(b) if b else ''}+{a}/x, f'(x)=1-{a}/x²", fr(v), "몫의 미분법")


def ca2_5_2(r):
    k = r.randint(0, 2)
    if k == 0:
        a, n, x0 = r.randint(-2, 4), r.randint(2, 4), r.randint(1, 2)
        v = 2 * n * x0 * (x0 * x0 + a) ** (n - 1)
        ck(f"diff((x**2+({a}))**{n},x).subs(x,{x0})", v)
        return P(f"함수 f(x)=(x²{sg(a) if a else ''}){sup(n)}에 대하여 f'({x0})의 값을 구하세요.",
                 f"f'(x)={n}(x²{sg(a) if a else ''}){sup(n - 1) if n > 2 else ''}×2x", f"{v}", "합성함수 미분")
    if k == 1:
        x0, m = r.choice([(3, 5), (4, 5), (5, 13), (12, 13), (6, 10), (8, 10), (1, 2), (2, 3)])
        a = m * m - x0 * x0
        v = Fraction(x0, m)
        ck(f"diff(sqrt(x**2+{a}),x).subs(x,{x0})", v)
        return P(f"함수 f(x)=√(x²+{a})에 대하여 f'({x0})의 값을 구하세요.",
                 f"f'(x)=2x/(2√(x²+{a}))", fr(v), "합성함수 미분")
    a, x0 = r.randint(1, 4), r.randint(0, 3)
    v = (2 * x0 - a) * EX(x0 * x0 - a * x0)
    ck(f"diff(exp(x**2-{a}*x),x).subs(x,{x0})", v)
    return P(f"함수 f(x)={epow(f'x²-{a if a > 1 else chr(0)}x'.replace(chr(0), ''))}에 대하여 f'({x0})의 값을 구하세요.",
             f"f'(x)=(2x-{a})e^(x²-{a}x)", fr(v), "합성함수 미분")


def ca2_5_3(r):
    while True:
        a, b, k = r.randint(-3, 4), r.randint(-4, 6), r.randint(1, 3)
        if 2 * k + a != 0:
            break
    v = Fraction(3 * k * k + b, 2 * k + a)
    who = r.choice(["드론", "공", "로봇 팔 끝"])
    ck(f"(diff(t**3+({b})*t,t)/diff(t**2+({a})*t,t)).subs(t,{k})", v)
    return P(f"평면 위를 움직이는 {who}의 시각 t에서의 위치가 x={poly([1, a, 0], 't')}, y={poly([1, 0, b, 0], 't')}입니다. t={k}일 때 경로의 기울기 dy/dx는?",
             f"dx/dt=2t{sg(a) if a else ''}, dy/dt=3t²{sg(b) if b else ''} → (3t²{sg(b) if b else ''})/(2t{sg(a) if a else ''})", fr(v), "매개변수 미분")


def ca2_5_4(r):
    k = r.randint(0, 2)
    if k == 0:
        p, q, R = r.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (6, 8, 10), (8, 6, 10), (1, 1, 0)])
        p, q = p * r.choice([1, -1]), q * r.choice([1, -1])
        c = p * p + q * q
        v = Fraction(-p, q)
        ck(f"(-diff(x**2+y**2,x)/diff(x**2+y**2,y)).subs({{x:{p},y:{q}}})", v)
        return P(f"원 x²+y²={c} 위의 점 ({p}, {q})에서 dy/dx의 값을 구하세요. (음함수 미분)",
                 "2x+2y·y'=0 → y'=-x/y", fr(v), "음함수 미분")
    if k == 1:
        while True:
            p, q = r.randint(-3, 3), r.randint(-3, 3)
            if p + 2 * q != 0 and (p, q) != (0, 0):
                break
        c = p * p + p * q + q * q
        v = Fraction(-(2 * p + q), p + 2 * q)
        ck(f"(-diff(x**2+x*y+y**2,x)/diff(x**2+x*y+y**2,y)).subs({{x:{p},y:{q}}})", v)
        return P(f"곡선 x²+xy+y²={c} 위의 점 ({p}, {q})에서 dy/dx의 값을 구하세요.",
                 "2x+y+xy'+2yy'=0 → y'=-(2x+y)/(x+2y)", fr(v), "음함수 미분")
    p, q = r.randint(1, 3), r.randint(1, 3)
    c = p ** 3 + q ** 3
    v = Fraction(-p * p, q * q)
    ck(f"(-diff(x**3+y**3,x)/diff(x**3+y**3,y)).subs({{x:{p},y:{q}}})", v)
    return P(f"곡선 x³+y³={c} 위의 점 ({p}, {q})에서 접선의 기울기를 구하세요.",
             "3x²+3y²y'=0 → y'=-x²/y²", fr(v), "음함수 미분")


def ca2_5_5(r):
    a, b, k = r.randint(1, 6), r.randint(-5, 5), r.randint(-2, 2)
    c = k ** 3 + a * k + b
    v = Fraction(1, 3 * k * k + a)
    ck(f"1/diff(x**3+{a}*x+({b}),x).subs(x,solve(x**3+{a}*x+({b})-({c}),x)[0])", v)
    return P(f"함수 f(x)={poly([1, 0, a, b])}의 역함수를 g(x)라 할 때, g'({c})의 값을 구하세요.",
             f"f(x)={c}, {poly([1, 0, a, b - c])}=0 → x={k}, g'({c})=1/f'({k})", fr(v), "역함수 미분")


# ======================================================================
# Part 6 도함수의 활용 ① 접선·극값
# ======================================================================
def ca2_6_1(r):
    k = r.randint(0, 2)
    if k == 0:
        a = r.randint(-2, 3)
        v = Fraction(a - 1)
        ck(f"solve(exp({a})*(x-({a}))+exp({a}),x)[0]", v)
        return P(f"곡선 y={epow('x')} 위의 x={a}인 점에서의 접선이 x축과 만나는 점의 x좌표를 구하세요.",
                 f"y=e^({a})({xm(a)})+e^({a})=0", fr(v), "접선의 방정식")
    if k == 1:
        m = r.randint(1, 4)
        v = Fraction(m - 1)
        ck(f"(-exp(-{m})*exp({m})+{m})", v)
        return P(f"곡선 y=ln x 위의 점 ({fr(EX(m))}, {m})에서의 접선의 y절편을 구하세요.",
                 f"y'=1/x, y=(1/e^{m})(x-e^{m})+{m}", fr(v), "접선의 방정식")
    c = r.randint(2, 5)
    v = X.of(c) * EX(-1)
    ck(f"solve([log({c}*x)-y*x, 1/x-y],[x,y])[0][1]", v)
    return P(f"원점에서 곡선 y=ln {c}x에 그은 접선의 기울기를 구하세요.",
             f"접점 (t, ln {c}t): ln {c}t=1 → t=e/{c}, 기울기 1/t", fr(v), "접선의 방정식")


def ca2_6_2(r):
    k = r.randint(0, 2)
    if k == 0:
        a = r.randint(-3, 3)
        v = -EX(-a - 1)
        ck(f"((x+({a}))*exp(x)).subs(x,solve(diff((x+({a}))*exp(x),x),x)[0])", v)
        return P(f"함수 f(x)={f'({xm(-a)})' if a else 'x'}{epow('x')}의 극솟값을 구하세요.",
                 f"f'(x)=(x{sg(a + 1) if a + 1 else ''})e^x=0", fr(v), "극값")
    if k == 1:
        c = r.randint(2, 6)
        v = c - c * LN(c)
        ck(f"(x-{c}*log(x)).subs(x,{c})", v)
        return P(f"함수 f(x)=x-{c}ln x (x&gt;0)의 극솟값을 구하세요.",
                 f"f'(x)=1-{c}/x=0", fr(v), "극값")
    c = r.randint(1, 4)
    v = 4 * c * c * EX(-2)
    ck(f"(x**2*exp(-x/{c})).subs(x,{2 * c})", v)
    return P(f"함수 f(x)=x²{epow(f'-x/{c}' if c > 1 else '-x')}의 극댓값을 구하세요.",
             f"f'(x)=x(2-x/{c})e^(-x/{c})=0", fr(v), "극값")


def ca2_6_3(r):
    k = r.randint(0, 2)
    if k == 0:
        m = r.randint(1, 5)
        v = LN(2 * m * m)
        ck(f"log(x**2+{m * m}).subs(x,[z for z in solve(diff(log(x**2+{m * m}),x,2),x) if z>0][0])", v)
        return P(f"곡선 y=ln(x²+{m * m})의 변곡점 중 x좌표가 양수인 점의 y좌표를 구하세요.",
                 f"y''=2({m * m}-x²)/(x²+{m * m})²=0", fr(v), "변곡점")
    if k == 1:
        c = r.randint(1, 4)
        v = 2 * c * EX(-2)
        ck(f"(x*exp(-x/{c})).subs(x,solve(diff(x*exp(-x/{c}),x,2),x)[0])", v)
        return P(f"곡선 y=x{epow(f'-x/{c}' if c > 1 else '-x')}의 변곡점의 y좌표를 구하세요.",
                 f"y''=(x/{c * c}-2/{c})e^(-x/{c})=0", fr(v), "변곡점")
    a, b = r.randint(-3, 3), r.randint(-5, 5)
    cs = [1, -3 * a, 0, b]
    v = pv(cs, a)
    ck(f"{psym(cs)}.subs(x,solve(diff({psym(cs)},x,2),x)[0])", v)
    return P(f"곡선 y={poly(cs)}의 변곡점의 y좌표를 구하세요.",
             f"y''=6x{sg(-6 * a) if a else ''}=0", fr(v), "변곡점")


def ca2_6_4(r):
    p, q = r.choice([(1, 6), (1, 4), (1, 3), (1, 2), (2, 3), (1, 1)])
    s, c = TRIG[(p, q)]
    th = PI * Fraction(p, q)
    if r.random() < 0.5:
        v = s - th * c
        ck(f"(sin(x)-x*cos(x)).subs(x,{asym(p, q)})", v)
        return P(f"곡선 y=sin x 위의 x={ang(p, q)}인 점에서의 접선의 y절편을 구하세요.",
                 f"y'=cos x, y=cos a(x-a)+sin a (a={Fp(Fraction(p, q))}π)",
                 fr(v), "삼각함수 접선")
    v = c + th * s
    ck(f"(cos(x)+x*sin(x)).subs(x,{asym(p, q)})", v)
    return P(f"곡선 y=cos x 위의 x={ang(p, q)}인 점에서의 접선의 y절편을 구하세요.",
             f"y'=-sin x, y=-sin a(x-a)+cos a (a={Fp(Fraction(p, q))}π)", fr(v), "삼각함수 접선")


def ca2_6_5(r):
    a = r.randint(1, 4)
    fig = plot([(lambda x: math.exp(x), -2, 1.6), (lambda x: math.e * x, -0.5, 1.6, MAG)], xr=(-2, 2), yr=(-1, 4.5), pts=[(1, math.e)], axl=("x", "y"))
    if r.random() < 0.5:
        v = a * EX(1)
        ck(f"solve([exp({a}*x)-y*x, {a}*exp({a}*x)-y],[x,y])[0][1]", v)
        return PF(fig, f"곡선 y={epow(f'{a}x' if a > 1 else 'x')}와 직선 y=kx가 접할 때, 상수 k의 값을 구하세요.",
                 f"접점 t: e^({a}t)=kt, {a}e^({a}t)=k → t=1/{a}", fr(v), "접할 조건")
    v = X.of(a) * EX(-1)
    ck(f"solve([log({a}*x)-y*x, 1/x-y],[x,y])[0][1]", v)
    return PF(fig, f"곡선 y=ln {a if a > 1 else ''}x와 직선 y=kx가 접할 때, 상수 k의 값을 구하세요.",
             f"접점 t: ln {a}t=kt, 1/t=k → ln {a}t=1", fr(v), "접할 조건")


# ======================================================================
# Part 7 도함수의 활용 ② 최대·최소
# ======================================================================
def ca2_7_1(r):
    R = r.randint(1, 10); k = r.randint(0, 2)
    if k == 0:
        v = X.of(2 * R * R)
        ck(f"Max(*[(2*{R}**2*sin(2*x)).subs(x,z) for z in solve(diff(sin(2*x),x),x)])", v)
        return P(f"반지름이 {R}cm인 원 모양 나무판에서 원에 내접하는 직사각형 판을 잘라 냅니다. 직사각형의 넓이의 최댓값은?",
                 f"S=4×{R}cosθ×{R}sinθ={2 * R * R}sin2θ", f"{fr(v)} cm²", "넓이의 최대", xdef="중심각 θ")
    if k == 1:
        v = X.of(R * R)
        ck(f"({R}**2*sin(2*x)).subs(x,pi/4)", v)
        return P(f"반지름이 {R}m인 반원 모양 꽃밭 안에 한 변이 지름 위에 있는 직사각형 화단을 만듭니다. 화단 넓이의 최댓값은?",
                 f"S=2×{R}cosθ×{R}sinθ={R * R}sin2θ", f"{fr(v)} m²", "넓이의 최대", xdef="각 θ")
    v = rt(3) * Fraction(3 * R * R, 4)
    ck(f"({R}**2*sin(x)*(1+cos(x))).subs(x,pi/3)", v)
    return P(f"반지름 {R}cm인 원에 내접하는 이등변삼각형 중 넓이가 가장 큰 삼각형의 넓이를 구하세요.",
             f"S={R * R}sinθ(1+cosθ), S'=0 → cosθ=1/2", f"{fr(v)} cm²", "넓이의 최대", xdef="중심각 θ")


def ca2_7_2(r):
    a, c = r.randint(2, 10), r.randint(1, 4)
    v = X.of(a * c) * EX(-1)
    if r.random() < 0.5:
        ck(f"({a}*t*exp(-t/{c})).subs(t,solve(diff(t*exp(-t/{c}),t),t)[0])", v)
        return P(f"약을 먹은 지 t시간 후 혈액 속 약의 농도가 {a}t{epow(f'-t/{c}' if c > 1 else '-t')} mg/L입니다. 농도의 최댓값을 구하세요.",
                 f"C'(t)={a}(1-t/{c})e^(-t/{c})=0", f"{fr(v)} mg/L", "최댓값")
    ck(f"solve(diff(t*exp(-t/{c}),t),t)[0]", c)
    return P(f"광고를 시작한 지 t주 후 하루 방문자가 {a * 100}t{epow(f'-t/{c}' if c > 1 else '-t')}명입니다. 방문자가 가장 많은 것은 몇 주 후일까요?",
             f"y'={a * 100}(1-t/{c})e^(-t/{c})=0", f"{c}주 후", "최댓값")


def trap_svg():
    return (f'<svg viewBox="0 0 100 50" class="fig" style="width:28mm">'
            f'<polygon points="5,8 35,42 65,42 95,8" fill="{LIGHT}" stroke="none"/>'
            f'<polyline points="5,8 35,42 65,42 95,8" fill="none" stroke="{DEEP}" stroke-width="1.6"/>'
            f'<text x="50" y="49" font-size="6" text-anchor="middle">a</text><text x="13" y="30" font-size="6">a</text>'
            f'<text x="84" y="30" font-size="6">a</text><text x="68" y="38" font-size="6" fill="{RED}">θ</text></svg>')


def ca2_7_3(r):
    a = r.randint(1, 6) * 10
    if r.random() < 0.5:
        v = rt(3) * Fraction(3 * a * a, 4)
        ck(f"({a}**2*sin(x)*(1+cos(x))).subs(x,pi/3)", v)
        return P(f"폭 {a}cm인 판 3장으로 그림처럼 물길(밑면 {a}cm, 옆면 {a}cm, 벽과 바닥 연장선의 각 θ)을 만듭니다. 단면 넓이의 최댓값은?",
                 f"S={a * a}sinθ(1+cosθ), S'={a * a}(2cos²θ+cosθ-1)=0", f"{fr(v)} cm²", "넓이의 최대", trap_svg(), "각 θ")
    ck(f"[z for z in solve(2*x**2+x-1,x) if z>0][0]", Fraction(1, 2))
    return P(f"폭 {a}cm인 판 3장으로 단면이 그림과 같은 물길을 만듭니다. 단면 넓이가 최대가 되는 θ를 구하세요. (0&lt;θ&lt;π/2)",
             "S'∝2cos²θ+cosθ-1=0, 2x²+x-1=0", fr(PI / 3), "넓이의 최대", trap_svg(), "cosθ를 x")


def ca2_7_4(r):
    a = r.randint(1, 8)
    v = rt(4 * a - 1) / 2
    ck(f"sqrt(((x-{a})**2+x).subs(x,Rational({2 * a - 1},2)))", v)
    what = r.choice([f"강둑이 곡선 y=√x 모양이고, 매점이 점 ({a}, 0)에 있습니다. 매점에서 강둑까지의 최단 거리는?",
                     f"곡선 y=√x 위의 점과 점 ({a}, 0) 사이의 거리의 최솟값을 구하세요.",
                     f"산책로가 곡선 y=√x 모양이고, 분수대가 점 ({a}, 0)에 있습니다. 분수대에서 산책로까지 가장 가까운 거리는?"])
    return P(what, f"d²=(x-{a})²+x, 2(x-{a})+1=0", fr(v), "거리의 최소", xdef="곡선 위 점 (x, √x)")


def ca2_7_5(r):
    if r.random() < 0.5:
        a, m, b = r.randint(1, 5), r.randint(2, 10), r.randint(10, 50)
        c = a * m * m
        v = 2 * a * m + b
        ck(f"({a}*x+{b}+{c}/x).subs(x,{m})", v)
        thing = r.choice(["가방", "의자", "운동화"])
        return P(f"{J(thing, '을를')} x개 만드는 총비용이 ({poly([a, b, c])})만 원입니다. 1개당 평균 비용이 가장 적을 때, 평균 비용은 몇 만 원?",
                 f"평균 비용 {a}x+{b}+{c}/x, {a}-{c}/x²=0, {a}x²={c}", f"{v}만 원", "평균 비용 최소", xdef="개수 x개")
    m = r.randint(1, 6); V = 4 * m ** 3
    v = 12 * m * m
    ck(f"(x**2+4*{V}/x).subs(x,solve(diff(x**2+4*{V}/x,x),x)[0])", v)
    return P(f"부피가 {V}cm³이고 밑면이 정사각형인 뚜껑 없는 상자를 만듭니다. 겉넓이가 최소일 때의 겉넓이를 구하세요.",
             f"S=x²+{4 * V}/x, S'=2x-{4 * V}/x²=0", f"{v}cm²", "겉넓이 최소", xdef="밑면 한 변 x cm")


# ======================================================================
# Part 8 평면 위의 운동
# ======================================================================
def ca2_8_1(r):
    if r.random() < 0.5:
        p, q, k = r.randint(1, 3), r.randint(1, 8), r.randint(1, 3)
        v = rt(4 * p * p * k * k + q * q)
        ck(f"sqrt(diff({p}*t**2,t)**2+diff({q}*t,t)**2).subs(t,{k})", v)
        return P(f"좌표평면 위를 움직이는 점 P의 시각 t에서의 위치가 x={poly([p, 0, 0], 't')}, y={poly([q, 0], 't')}입니다. t={k}일 때 P의 속력은?",
                 f"속도 ({2 * p}t, {q}) → √({2 * p * k}²+{q}²)", fr(v), "평면 운동 속력")
    a, b, k = r.randint(1, 6), r.randint(1, 3), r.randint(1, 3)
    v = rt((3 * k * k - a) ** 2 + (2 * b * k) ** 2)
    ck(f"sqrt(diff(t**3-{a}*t,t)**2+diff({b}*t**2,t)**2).subs(t,{k})", v)
    return P(f"좌표평면 위를 움직이는 점 P의 시각 t에서의 위치가 x=t³-{a if a > 1 else ''}t, y={poly([b, 0, 0], 't')}입니다. t={k}일 때 P의 속력은?",
             f"속도 (3t²-{a}, {2 * b}t)", fr(v), "평면 운동 속력")


def ca2_8_2(r):
    R, k = r.randint(1, 10), r.choice([1, 2, 3, 4, 6])
    om = PI / k
    fig = plot([(lambda x: math.sqrt(max(0, 9 - x * x)), -3, 3), (lambda x: -math.sqrt(max(0, 9 - x * x)), -3, 3)], xr=(-4, 4), yr=(-4, 4), pts=[(3, 0)], xt=10, yt=10)
    what = r.choice(["회전목마 위의 말", "선풍기 날개 끝", "원 궤도의 장난감 기차"])
    if r.random() < 0.5:
        v = om * R
        ck(f"sqrt(diff({R}*cos(pi*t/{k}),t)**2+diff({R}*sin(pi*t/{k}),t)**2).subs(t,1)", v)
        return PF(fig, f"{what}의 시각 t에서의 위치가 x={R}cos{frac('π', k) if k > 1 else 'π'}t, y={R}sin{frac('π', k) if k > 1 else 'π'}t입니다. 이 물체의 속력은?",
                 f"속도 (-{R}(π/{k})sin(πt/{k}), {R}(π/{k})cos(πt/{k}))", fr(v), "원운동")
    v = om * om * R
    ck(f"sqrt(diff({R}*cos(pi*t/{k}),t,2)**2+diff({R}*sin(pi*t/{k}),t,2)**2).subs(t,1)", v)
    return PF(fig, f"{what}의 시각 t에서의 위치가 x={R}cos{frac('π', k) if k > 1 else 'π'}t, y={R}sin{frac('π', k) if k > 1 else 'π'}t입니다. 가속도의 크기를 구하세요.",
             f"가속도 (-{R}(π/{k})²cos(πt/{k}), -{R}(π/{k})²sin(πt/{k}))", fr(v), "원운동")


def ca2_8_3(r):
    a, b, k = r.randint(1, 6), r.randint(1, 5), r.randint(1, 3)
    v = rt((6 * k - 2 * a) ** 2 + (2 * b) ** 2)
    ck(f"sqrt(diff(t**3-{a}*t**2,t,2)**2+diff({b}*t**2,t,2)**2).subs(t,{k})", v)
    return P(f"좌표평면 위의 점 P의 시각 t에서의 위치가 x=t³-{a if a > 1 else ''}t², y={poly([b, 0, 0], 't')}입니다. t={k}일 때 P의 가속도의 크기를 구하세요.",
             f"가속도 (6t-{2 * a}, {2 * b})", fr(v), "가속도의 크기")


def ca2_8_4(r):
    m, a = r.randint(1, 3), r.randint(-3, 5)
    if r.random() < 0.5:
        v = 2 * m
        ck(f"diff(t**2+({a}),t).subs(t,[z for z in solve(diff(t**3-3*{m * m}*t,t),t) if z>0][0])", v)
        return P(f"점 P의 시각 t(t&gt;0)에서의 위치가 x=t²{sg(a) if a else ''}, y=t³-{3 * m * m}t입니다. P의 운동 방향이 x축과 평행한 순간의 속력은?",
                 f"dy/dt=3t²-{3 * m * m}=0", f"{v}", "속도 벡터", xdef="시각 t")
    ck(f"(t**2+({a})+t**3-3*{m * m}*t).subs(t,[z for z in solve(diff(t**3-3*{m * m}*t,t),t) if z>0][0])", m * m + a - 2 * m ** 3)
    return P(f"점 P의 시각 t(t&gt;0)에서의 위치가 x=t²{sg(a) if a else ''}, y=t³-{3 * m * m}t입니다. P의 운동 방향이 x축과 평행한 순간 P의 위치를 (p, q)라 할 때 p+q는?",
             f"dy/dt=3t²-{3 * m * m}=0", f"{m * m + a - 2 * m ** 3}", "속도 벡터", xdef="시각 t")


def ca2_8_5(r):
    k = r.randint(2, 6)
    if r.random() < 0.5:
        v = k * rt(2)
        ck(f"sqrt(diff(exp(t)*cos(t),t)**2+diff(exp(t)*sin(t),t)**2).subs(t,log({k}))", v)
        return P(f"점 P의 시각 t에서의 위치가 x={epow('t')}cos t, y={epow('t')}sin t입니다. t=ln {k}일 때 P의 속력을 구하세요.",
                 "속도 (eᵗ(cos t-sin t), eᵗ(sin t+cos t)), 속력 √2eᵗ", fr(v), "평면 운동 속력")
    v = X.of(k) + Fraction(1, k)
    ck(f"sqrt(diff(exp(t)+exp(-t),t)**2+diff(2*t,t)**2).subs(t,log({k}))", v)
    return P(f"점 P의 시각 t에서의 위치가 x={epow('t')}+{epow('-t')}, y=2t입니다. t=ln {k}일 때 P의 속력을 구하세요.",
             "속도 (eᵗ-e⁻ᵗ, 2), 속력 √((eᵗ-e⁻ᵗ)²+4)=eᵗ+e⁻ᵗ", fr(v), "평면 운동 속력")


# ======================================================================
# Part 9 여러 가지 적분법
# ======================================================================
def ca2_9_1(r):
    k = r.randint(0, 3)
    if k == 0:
        m = r.randint(1, 3)
        v = EX(m * m) - 1
        ck(f"integrate(2*x*exp(x**2),(x,0,{m}))", v)
        return P(f"정적분 ∫<sub>0</sub><sup>{m}</sup>2x{epow('x²')}dx의 값을 구하세요.", "x²=u로 치환", fr(v), "치환적분")
    if k == 1:
        m = r.randint(1, 4); c = r.choice([d for d in range(1, 10) if (m * m) % d == 0])
        v = LN(Fraction(m * m + c, c)) / 2
        ck(f"integrate(x/(x**2+{c}),(x,0,{m}))", v)
        return P(f"정적분 ∫<sub>0</sub><sup>{m}</sup>{frac('x', f'x²+{c}')}dx의 값을 구하세요.", f"x²+{c}=u로 치환", fr(v), "치환적분")
    if k == 2:
        n = r.randint(1, 6)
        v = Fraction(1, n + 1)
        ck(f"integrate(sin(x)*cos(x)**{n},(x,0,pi/2))", v)
        return P(f"정적분 ∫<sub>0</sub><sup>π/2</sup>sin x cos{sup(n) if n > 1 else ''}x dx의 값을 구하세요.", "cos x=u로 치환", fr(v), "치환적분")
    m, n = r.randint(1, 3), r.randint(1, 3)
    v = Fraction(m ** (n + 1), n + 1)
    ck(f"integrate(log(x)**{n}/x,(x,1,exp({m})))", v)
    return P(f"정적분 ∫<sub>1</sub><sup>{fr(EX(m))}</sup>{frac(f'(ln x){sup(n)}' if n > 1 else 'ln x', 'x')}dx의 값을 구하세요.", "ln x=u로 치환", fr(v), "치환적분")


def ca2_9_2(r):
    k = r.randint(0, 3)
    if k == 0:
        m = r.randint(1, 3)
        v = (m - 1) * EX(m) + 1
        ck(f"integrate(x*exp(x),(x,0,{m}))", v)
        return P(f"정적분 ∫<sub>0</sub><sup>{m}</sup>x{epow('x')}dx의 값을 구하세요.", "부분적분: (x-1)eˣ", fr(v), "부분적분")
    if k == 1:
        m = r.randint(1, 3)
        v = (m - 1) * EX(m) + 1
        ck(f"integrate(log(x),(x,1,exp({m})))", v)
        return P(f"정적분 ∫<sub>1</sub><sup>{fr(EX(m))}</sup>ln x dx의 값을 구하세요.", "부분적분: x ln x-x", fr(v), "부분적분")
    if k == 2:
        c = r.randint(1, 4)
        v = PI * c
        ck(f"integrate({c}*x*sin(x),(x,0,pi))", v)
        return P(f"정적분 ∫<sub>0</sub><sup>π</sup>{c if c > 1 else ''}x sin x dx의 값을 구하세요.", "부분적분: -x cos x+sin x", fr(v), "부분적분")
    c = r.randint(1, 4)
    v = c * (PI / 2 - 1)
    ck(f"integrate({c}*x*cos(x),(x,0,pi/2))", v)
    return P(f"정적분 ∫<sub>0</sub><sup>π/2</sup>{c if c > 1 else ''}x cos x dx의 값을 구하세요.", "부분적분: x sin x+cos x", fr(v), "부분적분")


def ca2_9_3(r):
    while True:
        a, b, k = r.randint(-2, 4), r.randint(1, 8), r.randint(1, 3)
        top = k * k + a * k + b
        if top % b == 0 and top > b and all(x * x + a * x + b > 0 for x in range(0, k + 1)):
            break
    v = LN(top // b)
    ck(f"integrate((2*x+({a}))/(x**2+({a})*x+{b}),(x,0,{k}))", v)
    return P(f"정적분 ∫<sub>0</sub><sup>{k}</sup>{frac(poly([2, a]), poly([1, a, b]))}dx의 값을 구하세요.",
             f"(분모)'=(분자) → ln|{poly([1, a, b])}|", fr(v), "f'/f 꼴 적분")


def ca2_9_4(r):
    a, c, m = r.randint(1, 10), r.choice([1, 2, 5, 10]), r.randint(1, 3)
    if r.random() < 0.5:
        v = a * c * (EX(m) - 1)
        what, unit = r.choice([("어느 도시 인구가 t년 후 {a}e^(t/{c})만 명/년", "만 명"),
                               ("세균 수가 t시간 후 {a}e^(t/{c})백 마리/시간", "백 마리"),
                               ("가게 매출이 t개월 후 {a}e^(t/{c})백만 원/월", "백만 원")])
        what = what.format(a=a, c=c).replace(f"e^(t/{c})", epow(f"t/{c}" if c > 1 else "t"))
        ck(f"integrate({a}*exp(t/{c}),(t,0,{m * c}))", v)
        return P(f"{what}의 빠르기로 늘어납니다. t=0부터 t={m * c}까지 늘어난 양은 몇 {unit}일까요?",
                 f"∫(0→{m * c}){a}e^(t/{c})dt", f"{fr(v)}{unit}", "변화율과 총량")
    v = a * c * (1 - EX(-m))
    ck(f"integrate({a}*exp(-t/{c}),(t,0,{m * c}))", v)
    return P(f"물탱크에서 t분 후 {a}{epow(f'-t/{c}' if c > 1 else '-t')} L/분의 빠르기로 물이 빠집니다. t=0부터 t={m * c}까지 빠진 물은 몇 L일까요?",
             f"∫(0→{m * c}){a}e^(-t/{c})dt", f"{fr(v)} L", "변화율과 총량")


def ca2_9_5(r):
    k = r.randint(0, 2)
    if k == 0:
        a, b = r.randint(1, 6), r.randint(1, 6)
        ck(f"integrate({a}*sin(x)+{b}*cos(x),(x,0,pi/2))", a + b)
        return P(f"정적분 ∫<sub>0</sub><sup>π/2</sup>({a if a > 1 else ''}sin x+{b if b > 1 else ''}cos x)dx의 값을 구하세요.",
                 f"-{a}cos x+{b}sin x", f"{a + b}", "삼각함수 적분")
    if k == 1:
        c = r.randint(1, 4)
        v = PI * Fraction(c, 2)
        ck(f"integrate({c}*sin(x)**2,(x,0,pi))", v)
        return P(f"정적분 ∫<sub>0</sub><sup>π</sup>{c if c > 1 else ''}sin²x dx의 값을 구하세요.",
                 "sin²x=(1-cos 2x)/2", fr(v), "삼각함수 적분")
    m, c = r.randint(2, 6), r.randint(1, 5)
    v = Fraction(2 * c, m)
    ck(f"integrate({c}*sin({m}*x),(x,0,pi/{m}))", v)
    return P(f"정적분 ∫<sub>0</sub><sup>π/{m}</sup>{c if c > 1 else ''}sin {m}x dx의 값을 구하세요.",
             f"{m}x=u로 치환", fr(v), "삼각함수 적분")


# ======================================================================
# Part 10 정적분의 활용
# ======================================================================
def ca2_10_1(r):
    k = r.randint(0, 2); m = r.randint(1, 3)
    if k == 0:
        v = EX(m) - 1
        ck(f"integrate(exp(x),(x,0,{m}))", v)
        fig = plot([(math.exp, -1, m + 0.4)], xr=(-1, m + 0.6), yr=(-0.5, math.exp(m) + 1), fill=[(0, 0)] + [(m * i / 30, math.exp(m * i / 30)) for i in range(31)] + [(m, 0)], yt=max(1, int(math.exp(m) // 4)))
        return P(f"곡선 y={epow('x')}와 x축, y축 및 직선 x={J(m, '으로')} 둘러싸인 부분의 넓이를 구하세요.",
                 f"∫(0→{m})eˣdx", fr(v), "곡선과 넓이", fig)
    if k == 1:
        fig = plot([(lambda x: 1 / x, 0.3, math.exp(m) + 0.3)], xr=(-0.5, math.exp(m) + 0.5), yr=(-0.5, 3.2), fill=[(1, 0)] + [(1 + (math.exp(m) - 1) * i / 30, 1 / (1 + (math.exp(m) - 1) * i / 30)) for i in range(31)] + [(math.exp(m), 0)], xt=max(1, int(math.exp(m) // 5)))
        ck(f"integrate(1/x,(x,1,exp({m})))", m)
        return P(f"곡선 y=1/x와 x축 및 두 직선 x=1, x={fr(EX(m))}로 둘러싸인 부분의 넓이를 구하세요.",
                 f"∫(1→e^{m})(1/x)dx", f"{m}", "곡선과 넓이", fig)
    c = r.randint(1, 4)
    fig = plot([(lambda x: c * math.sin(x), -0.3, 3.5)], xr=(-0.5, 3.6), yr=(-0.5, c + 0.5), fill=[(i * math.pi / 30, c * math.sin(i * math.pi / 30)) for i in range(31)])
    ck(f"integrate({c}*sin(x),(x,0,pi))", 2 * c)
    return P(f"곡선 y={c if c > 1 else ''}sin x (0≤x≤π)와 x축으로 둘러싸인 부분의 넓이를 구하세요.",
             f"∫(0→π){c}sin x dx", f"{2 * c}", "곡선과 넓이", fig)


def ca2_10_2(r):
    k = r.randint(0, 2)
    if k == 0:
        m = r.randint(1, 4)
        v = Fraction(m ** 3, 6)
        ck(f"integrate(sqrt(x)-x/{m},(x,0,{m * m}))", v)
        return P(f"곡선 y=√x와 직선 y={frac('x', m) if m > 1 else 'x'}로 둘러싸인 부분의 넓이를 구하세요.",
                 f"√x=x/{m} → x=0, {m * m}", fr(v), "두 곡선 사이 넓이")
    if k == 1:
        v = 2 * rt(2)
        ck(f"integrate(sin(x)-cos(x),(x,pi/4,5*pi/4))", v)
        return P(f"두 곡선 y=sin x, y=cos x로 둘러싸인 부분 중 {ang(1, 4)}≤x≤{ang(5, 4)}인 부분의 넓이를 구하세요.",
                 "sin x=cos x → x=π/4, 5π/4", fr(v), "두 곡선 사이 넓이")
    c = r.randint(2, 5)
    v = X.of(c) + Fraction(1, c) - 2
    ck(f"integrate(exp(x)-exp(-x),(x,0,log({c})))", v)
    return P(f"두 곡선 y={epow('x')}, y={epow('-x')}와 직선 x=ln {J(c, '으로')} 둘러싸인 부분의 넓이를 구하세요.",
             f"∫(0→ln {c})(eˣ-e⁻ˣ)dx", fr(v), "두 곡선 사이 넓이")


def ca2_10_3(r):
    k = r.randint(0, 3); a = r.randint(1, 4)
    base = f"0≤x≤{a}인 입체를 x축에 수직인 평면으로 자른 단면이"
    if k == 0:
        v = Fraction(a * a, 2)
        ck(f"integrate(x,(x,0,{a}))", v)
        return P(f"{base} 한 변의 길이가 √x인 정사각형입니다. 이 입체의 부피를 구하세요.", f"∫(0→{a})x dx", fr(v), "입체의 부피")
    if k == 1:
        v = EX(a) - 1
        ck(f"integrate(exp(x),(x,0,{a}))", v)
        return P(f"{base} 한 변의 길이가 {epow('x/2')}인 정사각형입니다. 이 입체의 부피를 구하세요.", f"∫(0→{a})eˣdx", fr(v), "입체의 부피")
    if k == 2:
        v = PI * Fraction(a * a, 4)
        ck(f"integrate(pi*x/2,(x,0,{a}))", v)
        return P(f"{base} 반지름이 √x인 반원입니다. 이 입체의 부피를 구하세요.", f"∫(0→{a})(π x/2)dx", fr(v), "입체의 부피")
    v = rt(3) * Fraction(a * a, 8)
    ck(f"integrate(sqrt(3)/4*x,(x,0,{a}))", v)
    return P(f"{base} 한 변의 길이가 √x인 정삼각형입니다. 이 입체의 부피를 구하세요.", f"∫(0→{a})(√3/4)x dx", fr(v), "입체의 부피")


def ca2_10_4(r):
    k = r.randint(0, 2)
    if k == 0:
        m = r.randint(2, 4)
        v = Fraction(2 * (m ** 3 - 1), 3)
        ck(f"integrate(sqrt(1+diff(Rational(2,3)*x**Rational(3,2),x)**2),(x,0,{m * m - 1}))", v)
        return P(f"곡선 y=(2/3)x√x (0≤x≤{m * m - 1})의 길이를 구하세요.", f"∫(0→{m * m - 1})√(1+x)dx", fr(v), "곡선의 길이")
    if k == 1:
        c = r.randint(2, 6)
        v = (X.of(c) - Fraction(1, c)) / 2
        ck(f"integrate((exp(x)+exp(-x))/2,(x,0,log({c})))", v)
        return P(f"현수선 모양 전깃줄 y={frac(epow('x') + '+' + epow('-x'), 2)} (0≤x≤ln {c})의 길이를 구하세요.",
                 f"√(1+y'²)=(eˣ+e⁻ˣ)/2, ∫(0→ln {c})", fr(v), "곡선의 길이")
    m = r.randint(1, 3)
    v = X.of(3 * m + m ** 3)
    ck(f"integrate(sqrt(diff(3*t**2,t)**2+diff(3*t-t**3,t)**2),(t,0,{m}))", v)
    return P(f"점 P의 시각 t에서의 위치가 x=3t², y=3t-t³입니다. t=0부터 t={m}까지 P가 움직인 거리를 구하세요.",
             "속력 √(36t²+(3-3t²)²)=3(1+t²)", fr(v), "움직인 거리")


def ca2_10_5(r):
    if r.random() < 0.5:
        k = r.randint(2, 6)
        v = (k - 1) * rt(2)
        ck(f"integrate(sqrt(2)*exp(t),(t,0,log({k})))", v)
        return P(f"점 P의 시각 t에서의 위치가 x={epow('t')}cos t, y={epow('t')}sin t입니다. t=0부터 t=ln {k}까지 P가 움직인 거리를 구하세요.",
                 f"속력 √2eᵗ, ∫(0→ln {k})√2eᵗdt", fr(v), "움직인 거리")
    R = r.randint(1, 5)
    v = X.of(8 * R)
    ck(f"integrate({R}*sqrt(2-2*cos(t)),(t,0,2*pi))", v)
    return P(f"반지름 {R}인 바퀴 위 한 점의 위치가 x={R if R > 1 else ''}(t-sin t), y={R if R > 1 else ''}(1-cos t)입니다. t=0부터 t=2π까지 이 점이 움직인 거리는?",
             f"속력 {R}√(2-2cos t)={2 * R}sin(t/2)", fr(v), "움직인 거리")


UNITS = [
    ("수열의 극한", "∞/∞는 최고차항으로 나누기, rⁿ은 -1<r≤1일 때 수렴!", [ca2_1_1, ca2_1_2, ca2_1_3, ca2_1_4, ca2_1_5]),
    ("급수", "무한등비급수의 합 = 첫째항 ÷ (1-공비) (|공비|<1)", [ca2_2_1, ca2_2_2, ca2_2_3, ca2_2_4, ca2_2_5]),
    ("지수·로그함수의 극한과 미분", "(eˣ)'=eˣ, (ln x)'=1/x, (eˣ-1)/x→1", [ca2_3_1, ca2_3_2, ca2_3_3, ca2_3_4, ca2_3_5]),
    ("삼각함수의 극한과 미분", "sin x/x→1, (sin x)'=cos x, (cos x)'=-sin x", [ca2_4_1, ca2_4_2, ca2_4_3, ca2_4_4, ca2_4_5]),
    ("여러 가지 미분법", "몫·합성·매개변수·음함수: 겉미분×속미분!", [ca2_5_1, ca2_5_2, ca2_5_3, ca2_5_4, ca2_5_5]),
    ("도함수의 활용 ①", "접선은 기울기 f'(a), 극값은 f'=0, 변곡점은 f''=0", [ca2_6_1, ca2_6_2, ca2_6_3, ca2_6_4, ca2_6_5]),
    ("도함수의 활용 ②", "구하는 양을 한 문자 식으로 → 미분해서 0인 곳 확인!", [ca2_7_1, ca2_7_2, ca2_7_3, ca2_7_4, ca2_7_5]),
    ("평면 위의 운동", "속도 (x', y'), 속력 √(x'²+y'²), 가속도 (x'', y'')", [ca2_8_1, ca2_8_2, ca2_8_3, ca2_8_4, ca2_8_5]),
    ("여러 가지 적분법", "속을 u로 치환하거나, 부분적분 ∫f g'=fg-∫f'g", [ca2_9_1, ca2_9_2, ca2_9_3, ca2_9_4, ca2_9_5]),
    ("정적분의 활용", "넓이·부피·길이 모두 '잘게 잘라 더하기'로 적분!", [ca2_10_1, ca2_10_2, ca2_10_3, ca2_10_4, ca2_10_5]),
]
