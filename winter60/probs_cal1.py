# 미적분Ⅰ 문장제 템플릿 (2022 개정, 다항함수의 극한·미분·적분)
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


# ======================================================================
# Part 1 함수의 극한
# ======================================================================
def ca1_1_1(r):
    a = r.randint(1, 3)
    while True:
        L, R, c = r.randint(1, 4), r.randint(1, 4), r.randint(0, 5)
        if len({L, R, c}) == 3:
            break
    s1, s2 = r.choice([1, -1]), r.choice([1, -1, 0])
    fl = lambda x: L + s1 * (x - a)
    fr_ = lambda x: R + s2 * (x - a)
    fig = plot([(fl, a - 2, a), (fr_, a, a + 2)], xr=(-1, a + 2.5), yr=(-1.5, 6.5),
               pts=[(a, c)], opens=[(a, L), (a, R)])
    k = r.randint(0, 2)
    if k == 0:
        what, v = f"{LIM(f'x→{a}−')}f(x)+{LIM(f'x→{a}+')}f(x)", L + R
    elif k == 1:
        what, v = f"{LIM(f'x→{a}−')}f(x)-{LIM(f'x→{a}+')}f(x)+f({a})", L - R + c
    else:
        what, v = f"{LIM(f'x→{a}+')}f(x)×f({a})", R * c
    lf, rf = f"limit({L}+({s1})*(x-{a}),x,{a},'-')", f"limit({R}+({s2})*(x-{a}),x,{a},'+')"
    ck({0: f"{lf}+{rf}", 1: f"{lf}-{rf}+{c}", 2: f"{rf}*{c}"}[k], v)
    return P(f"함수 y=f(x)의 그래프가 그림과 같습니다. {what}의 값을 구하세요.",
             "그래프에서 왼쪽·오른쪽 극한과 함숫값 읽기", f"{v}", "그래프와 극한", fig)


def ca1_1_2(r):
    k = r.randint(1, 4)
    xs = [Decimal(k) - Decimal("0.1"), Decimal(k) - Decimal("0.01"), Decimal(k) + Decimal("0.01"), Decimal(k) + Decimal("0.1")]
    if r.random() < 0.5:
        b = r.choice([x for x in range(-3, 6) if x != -k and x != 0])
        ys = [x + b for x in xs]
        num = poly([1, b - k, -b * k])
        fig = table_html(["x", *[D(x) for x in xs]], [["f(x)", *[D(y) for y in ys]]])
        ck(f"limit((x**2+({b-k})*x-({b*k}))/(x-{k}),x,{k})", k + b)
        return P(f"함수 f(x)={frac(num, f'x-{k}')}에서 x가 {k}에 가까워질 때 f(x)의 값을 표로 나타냈습니다. {LIM(f'x→{k}')}f(x)를 구하세요.",
                 f"f(x)=x{sg(b)} (x≠{k}) → {k}{sg(b)}", f"{k + b}", "표와 극한", fig)
    c = r.randint(1, 5)
    who = r.choice(["자동차", "자전거", "썰매"])
    ys = [c * (x + k) for x in xs]
    fig = table_html(["t", *[D(x) for x in xs]], [["속력", *[D(y) for y in ys]]])
    ck(f"limit(({c}*t**2-{c}*{k}**2)/(t-{k}),t,{k})", 2 * c * k)
    return P(f"{who}가 출발 후 t초 동안 간 거리는 {c if c > 1 else ''}t² m입니다. 표는 {k}초부터 t초까지의 평균 속력입니다. t가 {k}에 가까워질 때 평균 속력이 가까워지는 값은?",
             f"({c}t²-{c * k * k})/(t-{k})={c}(t+{k}) → {2 * c * k}", f"{2 * c * k} m/s", "표와 극한", fig)


def ca1_1_3(r):
    a = r.randint(1, 5)
    k = r.randint(0, 2)
    if k == 0:
        b = r.choice([x for x in range(-4, 7) if x not in (0, -a)])
        num = poly([1, b - a, -a * b]); v = Fraction(a + b)
        q = f"{LIM(f'x→{a}')}{frac(num, f'x-{a}')}"
        eq = f"(x-{a})(x{sg(b)})/(x-{a})=x{sg(b)} → {a}{sg(b)}"
        ck(f"limit({psym([1, b - a, -a * b])}/(x-{a}),x,{a})", v)
    elif k == 1:
        num = f"x³-{a ** 3}"; v = Fraction(3 * a * a)
        q = f"{LIM(f'x→{a}')}{frac(num, f'x-{a}')}"
        eq = f"x³-{a ** 3}=(x-{a})(x²+{a}x+{a * a}) → {a * a}+{a * a}+{a * a}"
        ck(f"limit((x**3-{a ** 3})/(x-{a}),x,{a})", v)
    else:
        c = r.choice([x for x in range(-3, 6) if x not in (0, -a)])
        den = poly([1, c - a, -a * c]); v = Fraction(2 * a, a + c)
        q = f"{LIM(f'x→{a}')}{frac(f'x²-{a * a}', den)}"
        eq = f"(x-{a})(x+{a})/((x-{a})(x{sg(c)})) → {2 * a}/{a + c}"
        ck(f"limit((x**2-{a * a})/{psym([1, c - a, -a * c])},x,{a})", v)
    lead = r.choice(["분모가 0이 되는 극한입니다.", "x 대신 바로 대입하면 0/0 꼴이 됩니다.", "약분을 이용하는 극한입니다."])
    return P(f"{lead} {q}의 값을 구하세요.", eq, fr(v), "0/0 꼴 극한")


def ca1_1_4(r):
    while True:
        a, b = r.randint(-3, 5), r.randint(-4, 5)
        if a != b and a != 0:
            break
    p, q, L = -(a + b), a * b, a - b
    ask = r.choice(["p+q", "p×q", "p, q"])
    v = {"p+q": p + q, "p×q": p * q}.get(ask)
    ck(f"limit({psym([1, p, q])}/(x-({a})),x,{a})", L)
    if v is not None:
        ck(f"{p}{sg(q) if ask == 'p+q' else '*(' + str(q) + ')'}", v)
    ans = f"{v}" if v is not None else f"p={p}, q={q}"
    return P(f"{LIM(f'x→{a}')}{frac('x²+px+q', f'x-{S(a)}' if a > 0 else f'x+{-a}')}={L}일 때, 상수 {ask}의 값을 구하세요.",
             f"{a * a}+({a})p+q=0, 분자=({xm(a)})({xm(b)}) → {a}-({b})={L}", ans, "미정계수", xdef="상수 p, q")


def ca1_1_5(r):
    k = r.randint(0, 2)
    if k == 0:
        w = r.choice([100, 200, 300]); s = r.choice([5, 10, 20]); c = r.choice([15, 20, 25, 30])
        ck(f"limit(({s}+{c}*x/100)/({w}+x)*100,x,oo)", c)
        return P(f"물 {w - s}g에 소금 {s}g을 녹인 소금물에 농도 {c}%인 소금물 x g을 섞습니다. x를 한없이 크게 할 때 섞은 소금물의 농도는 몇 %에 가까워질까요?",
                 f"f(x)=({s}+{c}x/100)/({w}+x)×100 → x→∞", f"{c}%", "∞/∞ 꼴 극한")
    if k == 1:
        a = r.randrange(2000, 8001, 500); b = r.randrange(50000, 300001, 10000)
        thing = r.choice(["단체 티셔츠", "학급 문집", "동아리 배지"])
        ck(f"limit(({a}*x+{b})/x,x,oo)", a)
        return P(f"{J(thing, '을를')} x개 만드는 비용은 ({N(a)}x+{N(b)})원입니다. 만드는 개수 x를 한없이 늘리면 1개당 비용은 몇 원에 가까워질까요?",
                 f"({a}x+{b})/x={a}+{b}/x → {a}", f"{N(a)}원", "∞/∞ 꼴 극한")
    a, b = r.randint(2, 6), r.randint(2, 6)
    c, d = r.randint(1, 9), r.randint(1, 9)
    v = Fraction(a, b)
    ck(f"limit(({a}*x**2+{c}*x)/({b}*x**2+{d}),x,oo)", v)
    return P(f"x초 후 수조 A의 물의 양은 ({a}x²+{c}x)L, 수조 B는 ({b}x²+{d})L입니다. 시간이 한없이 흐를 때 (A의 양)÷(B의 양)이 가까워지는 값은?",
             f"({a}x²+{c}x)/({b}x²+{d}) → {a}/{b}", fr(v), "∞/∞ 꼴 극한")


def ca1_1_6(r):
    k = r.randint(0, 2)
    if k == 0:
        a = r.randint(1, 6)
        v = Fraction(1, 2 * a)
        ck(f"limit((sqrt(x+{a * a})-{a})/x,x,0)", v)
        q = f"{LIM('x→0')}{frac(f'√(x+{a * a})-{a}', 'x')}"
        eq = f"분자·분모에 √(x+{a * a})+{a} 곱하기 → 1/({a}+{a})"
    elif k == 1:
        b = r.randint(1, 9)
        v = Fraction(b, 2)
        ck(f"limit(sqrt(x**2+{b}*x)-x,x,oo)", v)
        q = f"{LIM('x→∞')}(√(x²+{b if b > 1 else ''}x)-x)"
        eq = f"{b}x/(√(x²+{b}x)+x) → {b}/2"
    else:
        m = r.randint(2, 6); a = m * m
        v = Fraction(1, 2 * m)
        ck(f"limit((sqrt(x)-{m})/(x-{a}),x,{a})", v)
        q = f"{LIM(f'x→{a}')}{frac(f'√x-{m}', f'x-{a}')}"
        eq = f"x-{a}=(√x-{m})(√x+{m}) → 1/({m}+{m})"
    return P(f"근호가 있는 함수의 극한 {q}의 값을 구하세요.", eq, fr(v), "유리화 극한")


# ======================================================================
# Part 2 함수의 연속
# ======================================================================
def ca1_2_1(r):
    k = r.randint(0, 2)
    if k == 0:
        t = r.choice([30, 60]); base = r.randrange(1000, 3001, 500); m = r.choice([20, 30, 40, 50])
        b = base - m * t
        ck(f"solve({m}*{t}+x-{base},x)[0]", b)
        return P(f"주차 요금 f(x)원은 x분 주차할 때 0&lt;x≤{t}이면 {N(base)}원, x&gt;{t}이면 ({m}x+b)원입니다. f(x)가 x={t}에서 연속이 되도록 b를 정하세요.",
                 f"{m}×{t}+x={base}", N(b), "요금 함수 연속", xdef="상수 b를 x")
    if k == 1:
        w = r.randint(2, 5); base = r.randrange(3000, 6001, 500); m = r.choice([500, 1000])
        b = base - m * w
        ck(f"solve({m}*{w}+x-{base},x)[0]", b)
        return P(f"택배 요금은 무게 x kg일 때 0&lt;x≤{w}이면 {N(base)}원, x&gt;{w}이면 ({m}x+b)원입니다. 요금 함수가 x={w}에서 연속일 때 상수 b의 값은?",
                 f"{m}×{w}+x={base}", N(b), "요금 함수 연속", xdef="상수 b를 x")
    k1 = r.choice([100, 200, 300]); a1 = r.choice([90, 100, 120]); a2 = a1 + r.choice([60, 80, 100])
    c = (a2 - a1) * k1
    ck(f"solve({a2}*{k1}-x-{a1}*{k1},x)[0]", c)
    return P(f"전기 요금은 사용량 x kWh일 때 x≤{k1}이면 {a1}x원, x&gt;{k1}이면 ({a2}x-c)원입니다. 요금이 x={k1}에서 연속이려면 상수 c는?",
             f"{a2}×{k1}-x={a1}×{k1}", N(c), "요금 함수 연속", xdef="상수 c를 x")


def ca1_2_2(r):
    a = r.randint(1, 5)
    b = r.choice([x for x in range(-4, 6) if x not in (0, -a)])
    num = poly([1, b - a, -a * b])
    if r.random() < 0.5:
        v = a + b
        ck(f"limit({psym([1, b - a, -a * b])}/(x-{a}),x,{a})", v)
        return P(f"함수 f(x)가 x≠{a}일 때 f(x)={frac(num, f'x-{a}')}, x={a}일 때 f(x)=k입니다. f(x)가 x={a}에서 연속일 때 상수 k의 값은?",
                 f"k={LIM(f'x→{a}')}(x{sg(b)})".replace("<sub>", "_").replace("</sub>", ""), f"{v}", "연속 조건", xdef="상수 k")
    v = a + b
    ck(f"limit({psym([1, b - a, -a * b])}/(x-{a}),x,{a})", v)
    return P(f"모든 실수 x에 대하여 (x-{a})f(x)={J(num, '을를')} 만족하는 함수 f(x)가 연속일 때, f({a})의 값을 구하세요.",
             f"x≠{a}이면 f(x)=x{sg(b)}, f({a})={a}{sg(b)}", f"{v}", "연속 조건")


def step_svg(xs, ys, xmax, ymax, xl, yl):
    W, H, L, B = 130, 90, 18, 12
    sx = lambda x: L + x / xmax * (W - L - 6)
    sy = lambda y: H - B - y / ymax * (H - B - 8)
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:38mm">']
    s.append(f'<line x1="{L}" y1="{H-B}" x2="{W-3}" y2="{H-B}" stroke="{CHAR}" stroke-width="0.7"/>'
             f'<line x1="{L}" y1="{H-B}" x2="{L}" y2="4" stroke="{CHAR}" stroke-width="0.7"/>')
    s.append(f'<text x="{W-3}" y="{H-B+9}" font-size="5.5" text-anchor="end">{xl}</text>'
             f'<text x="{L+2}" y="8" font-size="5.5">{yl}</text>')
    prev = 0
    for x, y in zip(xs, ys):
        s.append(f'<line x1="{sx(prev):.1f}" y1="{sy(y):.1f}" x2="{sx(x):.1f}" y2="{sy(y):.1f}" stroke="{BLUE}" stroke-width="1.3"/>')
        s.append(f'<circle cx="{sx(prev):.1f}" cy="{sy(y):.1f}" r="1.5" fill="#fff" stroke="{BLUE}" stroke-width="0.8"/>')
        s.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="1.5" fill="{BLUE}"/>')
        s.append(f'<text x="{sx(x):.1f}" y="{H-B+7}" font-size="5" text-anchor="middle">{x}</text>')
        s.append(f'<text x="{L-2}" y="{sy(y)+1.8:.1f}" font-size="4.6" text-anchor="end">{y}</text>')
        prev = x
    s.append("</svg>")
    return "".join(s)


def ca1_2_3(r):
    k = r.randint(0, 2)
    if k == 0:
        first, u, base, add, unit, what, yl = r.choice([20, 30]), 10, r.choice([1000, 1500]), r.choice([500, 1000]), "분", "주차 요금", "(원)"
    elif k == 1:
        first, u, base, add, unit, what, yl = 2, 1, r.choice([3000, 4000]), 1000, "kg", "택배 요금", "(원)"
    else:
        first, u, base, add, unit, what, yl = 1, 1, r.choice([5000, 8000]), r.choice([2000, 3000]), "GB", "데이터 요금", "(원)"
    T = first + u * r.randint(2, 5)
    xs = list(range(first, T + 1, u)) if first + u <= T else [first]
    xs = [first] + [first + u * i for i in range(1, (T - first) // u + 1)]
    ys = [base + add * i for i in range(len(xs))]
    cnt = sum(1 for x in xs if 0 < x < T)
    ck(f"{len([x for x in xs if x < T])}", cnt)
    fig = step_svg(xs, ys, T, ys[-1], unit, yl)
    return P(f"{J(what, '은는')} 처음 {first}{unit}까지 {N(base)}원이고, {u if u > 1 else ''}{unit}마다 {N(add)}원씩 늘어납니다(그래프). 0&lt;x&lt;{T}에서 요금 함수가 불연속인 x는 몇 개일까요?",
             "그래프가 끊어지는 곳 세기", f"{cnt}개", "불연속점 찾기", fig)


def ca1_2_4(r):
    while True:
        p = r.randint(1, 9); q = r.randint(5, 80)
        n = 0
        while (n + 1) ** 3 + p * (n + 1) < q:
            n += 1
        if n >= 1 and n ** 3 + p * n < q < (n + 1) ** 3 + p * (n + 1):
            break
    ck(f"floor(real_roots(x**3+{p}*x-{q})[0])", n)
    story = r.choice([f"어느 공장에서 x톤을 만드는 데 드는 비용이 (x³+{p}x)만 원입니다. 비용이 {q}만 원이 되는 x는",
                      f"방정식 x³+{p}x-{q}=0의 실근은 하나뿐입니다. 이 실근은",
                      f"한 모서리가 x cm인 정육면체 상자의 부피와 x cm 막대 {p}개 길이의 합이 {q}입니다. x는"])
    return P(f"{story} 자연수 n에 대하여 n&lt;x&lt;n+1에 있습니다. 사잇값 정리로 n을 구하세요.",
             f"f(x)=x³+{p}x-{q}, f({n})={n ** 3 + p * n - q}&lt;0, f({n + 1})={(n + 1) ** 3 + p * (n + 1) - q}&gt;0".replace("&lt;", "<").replace("&gt;", ">"),
             f"{n}", "사잇값 정리")


def ca1_2_5(r):
    k = r.randint(1, 4); m = r.randint(-3, 5); c = r.randint(-5, 6)
    if r.random() < 0.5:
        a = m * k + c - k * k
        ck(f"solve({k * k}+x-({m * k + c}),x)[0]", a)
        return P(f"함수 f(x)가 x&lt;{k}일 때 x²+a, x≥{k}일 때 {poly([m, c])}입니다. f(x)가 실수 전체에서 연속일 때, 상수 a의 값은?",
                 f"{k * k}+x={m * k + c}", f"{a}", "연속 조건", xdef="상수 a를 x")
    a = Fraction(m * k + c - k ** 3, k)
    ck(f"solve({k ** 3}+{k}*x-({m * k + c}),x)[0]", a)
    return P(f"함수 f(x)가 x&lt;{k}일 때 x³+ax, x≥{k}일 때 {poly([m, c])}입니다. f(x)가 x={k}에서 연속일 때, 상수 a의 값은?",
             f"{k ** 3}+{k}x={m * k + c}", fr(a), "연속 조건", xdef="상수 a를 x")


# ======================================================================
# Part 3 미분계수
# ======================================================================
def ca1_3_1(r):
    h0, v = r.choice([0, 5, 10, 20]), 5 * r.randint(4, 8)
    a = r.randint(0, 2); b = a + r.randint(1, 3)
    avg = v - 5 * (a + b)
    what = r.choice(["공을", "물로켓을", "작은 공을"])
    hs = poly([-5, v, h0], "t")
    ck(f"(({psym([-5, v, h0], 't')}).subs(t,{b})-({psym([-5, v, h0], 't')}).subs(t,{a}))/({b}-{a})", avg)
    return P(f"{'지면' if h0 == 0 else f'높이 {h0}m인 곳'}에서 {what} 위로 쏘아 올렸더니 t초 후 높이가 ({hs})m였습니다. t={a}에서 t={b}까지의 평균 속도는?",
             f"(h({b})-h({a}))/({b}-{a})", f"{avg} m/s", "평균변화율")


def ca1_3_2(r):
    k = r.randint(0, 2)
    if k == 0:
        v = 5 * r.randint(4, 8); a = r.randint(1, 3)
        val = v - 10 * a
        ck(f"diff({v}*t-5*t**2,t).subs(t,{a})", val)
        return P(f"지면에서 쏘아 올린 공의 t초 후 높이는 ({v}t-5t²)m입니다. {a}초 후 공의 순간 속도는 몇 m/s일까요?",
                 f"h'(t)={v}-10t → h'({a})", f"{val} m/s", "순간변화율")
    if k == 1:
        c = r.randint(2, 6); d = r.randint(1, 9); a = r.randint(2, 6)
        val = 2 * c * a + d
        ck(f"diff({c}*t**2+{d}*t,t).subs(t,{a})", val)
        who = r.choice(["자동차", "기차", "자전거"])
        return P(f"직선 도로에서 출발한 {who}가 t초 동안 간 거리는 ({c}t²+{d}t)m입니다. 출발 후 {a}초일 때 {who}의 순간 속력은?",
                 f"s'(t)={2 * c}t+{d} → s'({a})", f"{val} m/s", "순간변화율")
    c = r.randint(1, 5); d = r.randint(10, 50); a = r.randint(2, 8)
    val = 2 * c * a + d
    ck(f"diff({c}*x**2+{d}*x+100,x).subs(x,{a})", val)
    return P(f"빵 x개를 만드는 데 드는 비용이 ({poly([c, d, 100])})백 원입니다. x={a}에서 비용의 순간변화율을 구하세요.",
             f"C'(x)={2 * c}x+{d} → C'({a})", f"{val}", "순간변화율")


def ca1_3_3(r):
    if r.random() < 0.6:
        p, q = r.randint(1, 4), r.randint(-5, 5)
        a = r.randint(-2, 3); b = a + r.randint(1, 5)
        c = Fraction(a + b, 2)
        ck(f"solve(diff({p}*x**2+({q})*x,x)-(({p}*({b})**2+({q})*({b}))-({p}*({a})**2+({q})*({a})))/({b}-({a})),x)[0]", c)
        return P(f"함수 f(x)={poly([p, q, 0])}에서 x가 {a}에서 {b}까지 변할 때의 평균변화율과 x=c에서의 미분계수가 같습니다. c의 값은?",
                 f"{2 * p}x{sg(q)}={p * (a + b) + q}", fr(c), "평균값 정리", xdef="c를 x")
    b = r.randint(1, 4)
    c = rt(3) * Fraction(b, 3)
    ck(f"solve(3*x**2-{b}**2,x)[1]", c)
    return P(f"함수 f(x)=x³에서 x가 0에서 {b}까지 변할 때의 평균변화율과 x=c에서의 미분계수가 같습니다. 0&lt;c&lt;{b}일 때, c의 값은?",
             f"3x²={b * b}", fr(c), "평균값 정리", xdef="c를 x")


def ca1_3_4(r):
    cs = [r.randint(1, 3), r.randint(-4, 4), r.randint(-5, 5)]
    if r.random() < 0.5:
        cs = [r.choice([1, -1])] + cs
    a = r.randint(-2, 3); m, n = r.randint(1, 4), r.randint(1, 3)
    f1 = pv(pd(cs), a)
    v = (m + n) * f1
    ck(f"limit(({psym(cs).replace('x', '(x)')}.subs(x,{a}+{m}*h)-{psym(cs)}.subs(x,{a}-{n}*h))/h,h,0)", v)
    top = f"f({a}+{m if m > 1 else ''}h)-f({a}-{n if n > 1 else ''}h)"
    return P(f"함수 f(x)={poly(cs)}에 대하여 {LIM('h→0')}{frac(top, 'h')}의 값을 구하세요.",
             f"({m}+{n})f'({a}), f'(x)={poly(pd(cs))}", fr(v), "미분계수의 정의")


def ca1_3_5(r):
    c = r.randint(1, 5)
    ts = [0, 1, 2, 3, 4]
    fig = table_html(["t(초)", *ts], [["s(t)(m)", *[c * t * t for t in ts]]])
    if r.random() < 0.5:
        a = r.randint(1, 6); val = 2 * c * a
        ck(f"diff({c}*t**2,t).subs(t,{a})", val)
        return P(f"표는 자동차가 출발 후 t초 동안 달린 거리 s(t)입니다. s(t)=kt²(k는 상수)일 때, 출발 후 {a}초일 때의 순간 속도를 구하세요.",
                 f"k={c}, s'(t)={2 * c}t → s'({a})", f"{val} m/s", "표와 미분계수", fig)
    a = r.randint(0, 3); b = r.randint(a + 1, 4); val = c * (a + b)
    ck(f"({c}*{b}**2-{c}*{a}**2)/({b}-{a})", val)
    return P(f"표는 공이 경사면을 굴러 내려간 t초 동안의 거리 s(t)입니다. t={a}초부터 t={b}초까지 공의 평균 속도를 구하세요.",
             f"({c * b * b}-{c * a * a})/({b}-{a})", f"{val} m/s", "평균변화율", fig)


# ======================================================================
# Part 4 도함수
# ======================================================================
def ca1_4_1(r):
    cs = [r.randint(1, 3), r.randint(-5, 5), r.randint(-6, 6), r.randint(-9, 9)]
    k = r.randint(-2, 3)
    v = pv(pd(cs), k)
    ck(f"diff({psym(cs)},x).subs(x,{k})", v)
    if r.random() < 0.5:
        return P(f"함수 f(x)={poly(cs)}에 대하여 f'({k})의 값을 구하세요.",
                 f"f'(x)={poly(pd(cs))} → f'({k})", f"{v}", "도함수 계산")
    cs[0] = abs(cs[0]); cs[-1] = abs(cs[-1]) + 10
    k = abs(k) + 1; v = pv(pd(cs), k)
    ck(f"diff({psym(cs)},x).subs(x,{k})", v)
    return P(f"어떤 물탱크에 t분 동안 채운 물의 양이 ({poly(cs, 't')})L입니다. t={k}분일 때 물이 채워지는 순간 속도(L/분)는?",
             f"V'(t)={poly(pd(cs), 't')} → V'({k})", f"{v} L/분", "도함수 계산")


def ca1_4_2(r):
    a, b, c = r.randint(-4, 5), r.randint(1, 4), r.randint(-5, 5)
    k = r.randint(-2, 3)
    v = 2 * k * (b * k + c) + b * (k * k + a)
    ck(f"diff((x**2+({a}))*({b}*x+({c})),x).subs(x,{k})", v)
    return P(f"함수 f(x)=(x²{sg(a) if a else ''})({poly([b, c])})에 대하여 f'({k})의 값을 구하세요. (곱의 미분법)",
             f"f'(x)=2x({poly([b, c])})+{b}(x²{sg(a) if a else ''}) → f'({k})", f"{v}", "곱의 미분법")


def ca1_4_3(r):
    a, b, n = r.randint(1, 3), r.randint(-4, 4), r.randint(2, 4)
    if b == 0:
        b = 1
    k = r.randint(-1, 2)
    v = n * a * (a * k + b) ** (n - 1)
    ck(f"diff(({a}*x+({b}))**{n},x).subs(x,{k})", v)
    return P(f"함수 f(x)=({poly([a, b])}){sup(n)}에 대하여 f'({k})의 값을 구하세요.",
             f"f'(x)={n}({poly([a, b])}){sup(n - 1) if n > 2 else ''}×{a} → f'({k})", f"{v}", "거듭제곱 미분")


def ca1_4_4(r):
    a, b = r.randint(-4, 4), r.randint(-6, 6)
    p = 3 + 2 * a + b; q = 12 + 4 * a + b
    ask = r.choice(["a+b", "ab", "a, b"])
    ck(f"solve([3+2*x+y-({p}),12+4*x+y-({q})],[x,y])[x]", a)
    ck(f"solve([3+2*x+y-({p}),12+4*x+y-({q})],[x,y])[y]", b)
    ans = {"a+b": f"{a + b}", "ab": f"{a * b}", "a, b": f"a={a}, b={b}"}[ask]
    return P(f"함수 f(x)=x³+ax²+bx+5에 대하여 f'(1)={p}, f'(2)={q}일 때, 상수 {ask}의 값을 구하세요.",
             f"f'(x)=3x²+2ax+b, 2x+y={p - 3}, 4x+y={q - 12}", ans, "미분계수 조건", xdef="a를 x, b를 y")


def ca1_4_5(r):
    k = r.randint(1, 3); m = r.randint(2 * k - 3, 2 * k + 4)
    a, b = m - 2 * k, k * k
    fig = plot([(lambda x: x * x + a * x + b, k - 2.5, k), (lambda x: m * x, k, k + 1.5, MAG)], xr=(min(0, k - 2.5) - 0.5, k + 2), yr=(min(0, (k - 2.5) ** 2 + a * (k - 2.5) + b, -a * a / 4 + b) - 1, m * (k + 1.5) + 1), pts=[(k, m * k)], yt=max(1, m * (k + 2) // 5))
    what = r.choice(["곡선 도로 y=x²+ax+b(x&lt;{k})와 직선 도로 y={m}x(x≥{k})",
                     "미끄럼틀 곡선 y=x²+ax+b(x&lt;{k})와 직선 부분 y={m}x(x≥{k})",
                     "롤러코스터 레일 y=x²+ax+b(x&lt;{k})와 y={m}x(x≥{k})"]).format(k=k, m=m)
    ck(f"solve([{k * k}+{k}*x+y-{m * k},{2 * k}+x-{m}],[x,y])[x]+solve([{k * k}+{k}*x+y-{m * k},{2 * k}+x-{m}],[x,y])[y]", a + b)
    return PF(fig, f"{what}가 x={k}에서 끊기거나 꺾이지 않고 매끄럽게(미분가능하게) 이어집니다. a+b의 값을 구하세요.",
             f"연속: {k}x+y={m * k - k * k}, 미분계수: {2 * k}+x={m}", f"{a + b}", "미분가능성", xdef="a를 x, b를 y")


# ======================================================================
# Part 5 접선의 방정식
# ======================================================================
def ca1_5_1(r):
    if r.random() < 0.5:
        cs = [1, r.randint(-3, 3), r.randint(-4, 4), r.randint(-3, 5)]
    else:
        cs = [r.choice([1, -1, 2]), r.randint(-4, 4), r.randint(-5, 5)]
    a = r.randint(-2, 2)
    m = pv(pd(cs), a); n = pv(cs, a) - m * a
    ask = r.choice(["y절편", "m+n"])
    v = n if ask == "y절편" else m + n
    ck(f"diff({psym(cs)},x).subs(x,{a})*(0-({a}))+{psym(cs)}.subs(x,{a})" + ("" if ask == "y절편" else f"+diff({psym(cs)},x).subs(x,{a})"), v)
    q = (f"곡선 y={poly(cs)} 위의 점 ({a}, {pv(cs, a)})에서의 접선의 y절편을 구하세요." if ask == "y절편" else
         f"곡선 y={poly(cs)} 위의 x={a}인 점에서의 접선이 y=mx+n일 때, m+n의 값을 구하세요.")
    return P(q, f"y'={poly(pd(cs))}, 기울기 {m} → y={m}({xm(a)}){sg(pv(cs, a))}", f"{v}", "접선의 방정식")


def ca1_5_2(r):
    if r.random() < 0.5:
        b, c = r.randint(-4, 4), r.randint(-3, 6)
        x0 = r.randint(-2, 3); m = 2 * x0 + b
        n = x0 * x0 + b * x0 + c - m * x0
        ck(f"solve(2*x+({b})-({m}),x)[0]**2+({b})*solve(2*x+({b})-({m}),x)[0]+({c})-({m})*solve(2*x+({b})-({m}),x)[0]", n)
        return P(f"곡선 y={poly([1, b, c])}에 접하고 기울기가 {m}인 직선의 y절편을 구하세요.",
                 f"2x{sg(b) if b else ''}={m}", f"{n}", "기울기와 접선", xdef="접점의 x좌표 x")
    x0 = r.randint(1, 3); m = 3 * x0 * x0 - 3
    n = -2 * x0 ** 3
    ck(f"({x0})**3-3*({x0})-({m})*({x0})", n)
    return P(f"곡선 y=x³-3x에 접하고 기울기가 {m}인 직선은 2개입니다. 접점의 x좌표가 양수인 접선의 y절편을 구하세요.",
             f"3x²-3={m}", f"{n}", "기울기와 접선", xdef="접점의 x좌표 x")


def ca1_5_3(r):
    while True:
        t1, t2 = r.randint(-4, 3), r.randint(-3, 5)
        if t1 < t2 and (t1 + t2) % 2 == 0 and t1 * t2 != 0:
            break
    p, q = (t1 + t2) // 2, t1 * t2
    ask = r.choice(["합", "곱"])
    v = 2 * t1 + 2 * t2 if ask == "합" else 4 * t1 * t2
    ck(("+" if ask == "합" else "*").join(f"(2*({t}))" for t in solve_int2(-2 * p, q)), v)
    return P(f"점 ({p}, {q})에서 곡선 y=x²에 그은 두 접선의 기울기의 {ask}을 구하세요.",
             f"접점 (t, t²): {q}=2t×{S(p)}-t² → t²{sg(-2 * p) if p else ''}t{sg(q)}=0".replace("+0t", "").replace("-0t", ""),
             f"{v}", "곡선 밖의 점", xdef="접점의 x좌표 t")


def solve_int2(b, c):
    """x²+bx+c=0 의 정수근 두 개"""
    d = b * b - 4 * c
    s = math.isqrt(d)
    return [(-b - s) // 2, (-b + s) // 2]


def ca1_5_4(r):
    k = r.randint(2, 4); a = r.randint(1, k - 1)
    area = Fraction((a * a + k * k) ** 2, 4 * a)
    ck(f"Rational(1,2)*({a * a + k * k})*({a * a + k * k})/(2*{a})", area)
    story = r.choice([f"포물선 모양 터널 y={k * k}-x²의 지붕 위 점 ({a}, {k * k - a * a})에 판자를 접하게 기대었습니다.",
                      f"곡선 y=-x²+{k * k} 위의 점 ({a}, {k * k - a * a})에서 접선을 그었습니다.",
                      f"언덕 단면 y=-x²+{k * k} 위 점 ({a}, {k * k - a * a})에서 언덕에 접하는 직선 경사로를 만들었습니다."])
    fig = plot([(lambda x: k * k - x * x, -k - 0.3, k + 0.3), (lambda x: -2 * a * x + a * a + k * k, -0.5, (a * a + k * k) / (2 * a) + 0.5, RED)],
               xr=(-k - 0.5, (a * a + k * k) / (2 * a) + 1), yr=(-1, a * a + k * k + 1), pts=[(a, k * k - a * a)], xt=1 if k < 3 else 2, yt=max(2, (a * a + k * k) // 5))
    return P(f"{story} 이 접선과 x축, y축으로 둘러싸인 삼각형의 넓이를 구하세요.",
             f"y={-2 * a}x+{a * a + k * k}, x절편 {Fp(Fraction(a * a + k * k, 2 * a))}", fr(area), "접선과 넓이", fig)


def ca1_5_5(r):
    if r.random() < 0.5:
        b = r.randint(-3, 3); a = r.choice([x for x in range(-2, 3) if x != 0])
        cs = [1, b, r.randint(-3, 3), r.randint(-3, 3)]
        xo = -2 * a - b
        ck(f"[s for s in solve({psym(cs)}-(diff({psym(cs)},x).subs(x,{a})*(x-({a}))+{psym(cs)}.subs(x,{a})),x) if s!={a}][0]", xo)
        return P(f"곡선 y={poly(cs)} 위의 x={a}인 점에서 그은 접선이 이 곡선과 다시 만나는 점의 x좌표를 구하세요.",
                 f"(곡선)-(접선)=({xm(a)})²(x-α), 근과 계수: 2×({a})+α={-b}", f"{xo}", "접선과 곡선")
    while True:
        cs = [r.choice([1, -1]), r.randint(-4, 4), r.randint(-4, 6)]
        a = r.randint(-2, 3); m = pv(pd(cs), a)
        if m != 0:
            break
    xo = a - pv(cs, a) / m
    ck(f"solve(diff({psym(cs)},x).subs(x,{a})*(x-({a}))+{psym(cs)}.subs(x,{a}),x)[0]", xo)
    return P(f"곡선 y={poly(cs)} 위의 점 ({a}, {pv(cs, a)})에서 접선 방향으로 공을 굴렸습니다. 이 접선이 x축과 만나는 점의 x좌표는?",
             f"y={m}({xm(a)}){sg(pv(cs, a))}=0", fr(xo), "접선의 방정식")


# ======================================================================
# Part 6 함수의 증가·감소와 극값
# ======================================================================
def cub(p, q, c, s=1):
    """f'(x)=3s(x-p)(x-q) 인 삼차함수 계수"""
    return [s, Fraction(-3 * s * (p + q), 2), 3 * s * p * q, c]


def pick_pq(r, lo=-3, hi=4):
    while True:
        p, q = r.randint(lo, hi), r.randint(lo, hi)
        if p < q and (p + q) % 2 == 0:
            return p, q


def ca1_6_1(r):
    p, q = pick_pq(r); c = r.randint(-5, 5); s = r.choice([1, 1, -1])
    cs = cub(p, q, c, s)
    mx, mn = (pv(cs, p), pv(cs, q)) if s > 0 else (pv(cs, q), pv(cs, p))
    k = r.randint(0, 2)
    what, v = [("극댓값", mx), ("극솟값", mn), ("극댓값과 극솟값의 차", mx - mn)][k]
    fs = psym(cs)
    ck({0: f"Max(*[{fs}.subs(x,z) for z in solve(diff({fs},x),x)])",
        1: f"Min(*[{fs}.subs(x,z) for z in solve(diff({fs},x),x)])",
        2: f"Max(*[{fs}.subs(x,z) for z in solve(diff({fs},x),x)])-Min(*[{fs}.subs(x,z) for z in solve(diff({fs},x),x)])"}[k], v)
    d = pd(cs)
    return P(f"함수 f(x)={poly(cs)}의 {J(what, '을를')} 구하세요.",
             f"f'(x)={poly(d)}, {poly(d)}=0", fr(v), "극값 구하기")


def ca1_6_2(r):
    p, q = pick_pq(r); c = r.randint(-5, 5)
    cs = cub(p, q, c)
    d = pd(cs)
    ck(f"solve(diff({psym(cs)},x),x)[1]-solve(diff({psym(cs)},x),x)[0]+1", q - p + 1)
    if r.random() < 0.5:
        return P(f"함수 f(x)={J(poly(cs), '이가')} 감소하는 구간에 속하는 정수 x는 모두 몇 개일까요?",
                 f"f'(x)={poly(d)}≤0", f"{q - p + 1}개", "증가와 감소")
    return P(f"함수 f(x)={J(poly(cs), '이가')} 감소하는 x의 값의 범위를 구하세요.",
             f"f'(x)={poly(d)}≤0", f"{p}≤x≤{q}", "증가와 감소")


def ca1_6_3(r):
    if r.random() < 0.6:
        k = r.randint(1, 12)
        cnt = 2 * math.isqrt(9 * k) + 1
        ck(f"len([a for a in range(-50,51) if 4*a**2-4*3*{3 * k}<=0])", cnt)
        sgn = r.choice([1, -1])
        f_ = f"x³+ax²+{3 * k}x+1" if sgn > 0 else f"-x³+ax²-{3 * k}x+2"
        word = "증가" if sgn > 0 else "감소"
        return P(f"함수 f(x)={J(f_, '이가')} 실수 전체에서 {word}하도록 하는 정수 a의 개수를 구하세요.",
                 f"f'(x)의 판별식 D/4=a²-{9 * k}≤0, x²≤{9 * k}", f"{cnt}개", "항상 증가 조건", xdef="a를 x")
    k = r.randint(1, 4)
    cnt = 3 * k + 1
    ck(f"len([a for a in range(-50,51) if a**2-3*{k}*a<=0])", cnt)
    return P(f"함수 f(x)=x³+ax²+{k}ax-3이 실수 전체에서 증가하도록 하는 정수 a의 개수를 구하세요.",
             f"D/4=a²-{3 * k}a≤0, x²-{3 * k}x≤0", f"{cnt}개", "항상 증가 조건", xdef="a를 x")


def ca1_6_4(r):
    while True:
        p, q = r.randint(-3, 2), r.randint(-2, 4)
        if p < q:
            break
    a, b = -3 * (p + q), 6 * p * q
    M = r.randint(-5, 15)
    c = M - (2 * p ** 3 + a * p * p + b * p)
    ck(f"solve(2*({p})**3+({a})*({p})**2+({b})*({p})+x-({M}),x)[0]+({a})+({b})", a + b + c)
    return P(f"함수 f(x)=2x³+ax²+bx+c가 x={p}, x={q}에서 극값을 갖고 극댓값이 {M}입니다. a+b+c의 값을 구하세요.",
             f"f'(x)=6({xm(p)})({xm(q)}), a={a}, b={b}, f({p})={M}", f"{a + b + c}", "극값과 미정계수")


def ca1_6_5(r):
    p, q = pick_pq(r, -2, 4)
    while (q - p) % 2:
        p, q = pick_pq(r, -2, 4)
    M = r.randint(2, 20)
    m = M - Fraction((q - p) ** 3, 2)
    fig = table_html(["x", "…", p, "…", q, "…"], [["f'(x)", "+", "0", "−", "0", "+"], ["f(x)", "↗", "극대", "↘", "극소", "↗"]])
    cs = cub(p, q, 0); c = M - pv(cs, p); cs[3] = c
    ck(f"{psym(cs)}.subs(x,{q})", m)
    return P(f"삼차함수 f(x)=x³+ax²+bx+c의 증감표가 오른쪽과 같고 극댓값이 {M}입니다. 극솟값을 구하세요.",
             f"f'(x)=3({xm(p)})({xm(q)}), f({p})={M}", fr(m), "증감표와 극값", fig)


# ======================================================================
# Part 7 최댓값·최솟값 활용
# ======================================================================
def box_svg():
    c = "".join(f'<rect x="{x}" y="{y}" width="14" height="14" fill="#fff" stroke="{RED}" stroke-dasharray="2,1.5" stroke-width="0.8"/>'
                for x, y in ((12, 8), (74, 8), (12, 60), (74, 60)))
    return (f'<svg viewBox="0 0 100 82" class="fig" style="width:26mm">'
            f'<rect x="12" y="8" width="76" height="66" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1"/>{c}'
            f'<line x1="26" y1="22" x2="74" y2="22" stroke="{DEEP}" stroke-width="0.5" stroke-dasharray="1.5,1.5"/>'
            f'<line x1="26" y1="60" x2="74" y2="60" stroke="{DEEP}" stroke-width="0.5" stroke-dasharray="1.5,1.5"/>'
            f'<line x1="26" y1="22" x2="26" y2="60" stroke="{DEEP}" stroke-width="0.5" stroke-dasharray="1.5,1.5"/>'
            f'<line x1="74" y1="22" x2="74" y2="60" stroke="{DEEP}" stroke-width="0.5" stroke-dasharray="1.5,1.5"/>'
            f'<text x="19" y="18" font-size="7" text-anchor="middle" fill="{RED}">x</text></svg>')


def ca1_7_1(r):
    a = r.randint(1, 6); L = 6 * a
    mat = r.choice(["종이", "철판", "두꺼운 판지"])
    V = 16 * a ** 3
    ck(f"Max(*[(x*({L}-2*x)**2).subs(x,z) for z in solve(diff(x*({L}-2*x)**2,x),x) if 0<z<{L}/2])", V)
    if r.random() < 0.5:
        return P(f"한 변이 {L}cm인 정사각형 {mat}의 네 귀퉁이에서 한 변이 x cm인 정사각형을 잘라 내고 접어 뚜껑 없는 상자를 만듭니다. 상자 부피의 최댓값은?",
                 f"V=x({L}-2x)², V'=12x²-{8 * L}x+{L * L}=0", f"{N(V)}cm³", "상자 부피 최대", box_svg())
    ck(f"[z for z in solve(diff(x*({L}-2*x)**2,x),x) if 0<z<{L}/2][0]", a)
    return P(f"한 변이 {L}cm인 정사각형 {mat}의 네 귀퉁이를 같은 크기로 잘라 접어 뚜껑 없는 상자를 만들 때, 부피가 최대가 되려면 잘라 낼 정사각형 한 변은?",
             f"V=x({L}-2x)², V'=12x²-{8 * L}x+{L * L}=0", f"{a}cm", "상자 부피 최대", box_svg())


def ca1_7_2(r):
    k = r.randint(1, 5)
    if r.random() < 0.5:
        V = 4 * k ** 3 * PI
        ck(f"(pi*x**2*({3 * k}-x)).subs(x,{2 * k})", V)
        ck(f"solve(diff(x**2*({3 * k}-x),x),x)[1]", 2 * k)
        what = r.choice(["원기둥 모양 통", "원기둥 모양 저금통", "원기둥 모양 화분"])
        return P(f"밑면의 반지름과 높이의 합이 {3 * k}cm인 {what}을 만듭니다. 부피가 최대일 때의 부피를 구하세요.",
                 f"V=πx²({3 * k}-x), {6 * k}x-3x²=0", f"{fr(V)} cm³", "부피의 최대", xdef="반지름 x cm")
    V = Fraction(4 * k ** 3, 3) * PI
    ck(f"(pi*x**2*({3 * k}-x)/3).subs(x,{2 * k})", V)
    return P(f"밑면의 반지름과 높이의 합이 {3 * k}cm인 원뿔 모양 고깔모자를 만듭니다. 부피가 최대일 때의 부피를 구하세요.",
             f"V=(1/3)πx²({3 * k}-x), {6 * k}x-3x²=0", f"{fr(V)} cm³", "부피의 최대", xdef="반지름 x cm")


def ca1_7_3(r):
    while True:
        m, s = r.randint(3, 8), r.randint(1, 5)
        d = r.randint(5, 40)
        if (m - s) % 2 == 0:
            cs = [-1, Fraction(3 * (m - s), 2), 3 * m * s, -d]
            if pv(cs, m) > 0:
                break
    v = pv(cs, m)
    ck(f"{psym(cs)}.subs(x,[z for z in solve(diff({psym(cs)},x),x) if z>0][0])", v)
    what = r.choice(["과자", "인형", "텀블러"])
    return P(f"{J(what, '을를')} x백 개(x&gt;0) 생산하여 팔 때 이익이 ({poly(cs)})만 원입니다. 이익이 최대일 때의 이익을 구하세요.",
             f"P'(x)={poly(pd(cs))}=0", f"{fr(v)} 만 원", "이익의 최대", xdef="생산량 x백 개")


def ca1_7_4(r):
    p, q = pick_pq(r, -2, 3); c = r.randint(-4, 6)
    cs = cub(p, q, c)
    lo = p - r.randint(1, 2); hi = q + r.randint(0, 2)
    vals = [pv(cs, x) for x in (lo, p, q, hi)]
    M, m = max(vals), min(vals)
    ck(f"Max(*[{psym(cs)}.subs(x,z) for z in [{lo},{hi}]+solve(diff({psym(cs)},x),x)])+Min(*[{psym(cs)}.subs(x,z) for z in [{lo},{hi}]+solve(diff({psym(cs)},x),x)])", M + m)
    return P(f"닫힌구간 {lo}≤x≤{hi}에서 함수 f(x)={poly(cs)}의 최댓값을 M, 최솟값을 m이라 할 때, M+m의 값을 구하세요.",
             f"f'(x)={poly(pd(cs))}=0, f({lo}), f({p}), f({q}), f({hi}) 비교", fr(M + m), "구간의 최대·최소")


def ca1_7_5(r):
    m = r.randint(1, 2); k = 3 * m
    A = 12 * m ** 3 * rt(3)
    ck(f"(2*x*({k * k}-x**2)).subs(x,sqrt(3)*{m})", A)
    what = r.choice(["터널 입구", "포물선 모양 아치 문", "비닐하우스 단면"])
    fig = plot([(lambda x: k * k - x * x, -k, k)], xr=(-k - 1, k + 1), yr=(-1, k * k + 1),
               fill=[(-math.sqrt(3) * m, 0), (math.sqrt(3) * m, 0), (math.sqrt(3) * m, 6 * m * m), (-math.sqrt(3) * m, 6 * m * m)],
               xt=m * 3, yt=k * k // 3)
    return P(f"{J(what, '이가')} 곡선 y={k * k}-x²와 x축으로 둘러싸인 모양입니다. 그림처럼 밑변이 x축 위에 있는 직사각형 간판의 넓이의 최댓값은? (단위 m)",
             f"S=2x({k * k}-x²), S'={2 * k * k}-6x²=0", f"{fr(A)} m²", "넓이의 최대", fig, xdef="꼭짓점 (x, y)")


def ca1_7_6(r):
    n = r.randint(2, 10)
    if r.random() < 0.5:
        L = 12 * n; A = Fraction(L * L, 24)
        ck(f"(x*({L}-3*x)/2).subs(x,solve(diff(x*({L}-3*x)/2,x),x)[0])", A)
        return P(f"길이 {L}m인 울타리로 직사각형 모양 밭을 두르고, 가운데에 울타리 하나를 더 세워 두 칸으로 나눕니다. 전체 넓이의 최댓값은?",
                 f"3x+2y={L}, S=x({L}-3x)/2, {L}-6x=0", f"{fr(A)} m²", "울타리 넓이 최대", xdef="칸막이 방향 x m")
    L = 6 * n; A = Fraction(L * L, 12)
    ck(f"(x*({L}-3*x)).subs(x,solve(diff(x*({L}-3*x),x),x)[0])", A)
    return P(f"한쪽이 담장인 곳에 길이 {L}m 철망으로 직사각형 우리를 만들고, 담장에 수직인 칸막이 하나로 두 칸을 만듭니다. 넓이의 최댓값은?",
             f"S=x({L}-3x), {L}-6x=0", f"{fr(A)} m²", "울타리 넓이 최대", xdef="담장에 수직인 쪽 x m")


# ======================================================================
# Part 8 속도와 가속도
# ======================================================================
def ca1_8_1(r):
    p, q = pick_pq(r, 1, 7)
    cs = cub(p, q, 0)
    if r.random() < 0.5:
        v = pv(cs, q)
        ck(f"{psym(cs, 't')}.subs(t,{q})", v)
        return P(f"수직선 위를 움직이는 점 P의 시각 t에서의 위치가 x={poly(cs, 't')}입니다. P가 두 번째로 운동 방향을 바꾸는 순간의 위치는?",
                 f"v={poly(pd(cs), 't')}, {poly(pd(cs), 't')}=0", fr(v), "운동 방향 전환")
    ck(f"solve(diff({psym(cs, 't')},t),t)[0]+solve(diff({psym(cs, 't')},t),t)[1]", p + q)
    return P(f"수직선 위를 움직이는 점 P의 시각 t에서의 위치가 x={poly(cs, 't')}입니다. P가 운동 방향을 바꾸는 모든 시각의 합을 구하세요.",
             f"v={poly(pd(cs), 't')}, {poly(pd(cs), 't')}=0", f"{p + q}", "운동 방향 전환")


def ca1_8_2(r):
    p, q = pick_pq(r, 1, 7)
    cs = cub(p, q, r.randint(0, 5))
    acc = 6 * p - 3 * (p + q)
    ck(f"diff({psym(cs, 't')},t,2).subs(t,solve(diff({psym(cs, 't')},t),t)[0])", acc)
    who = r.choice(["점 P", "장난감 자동차", "로봇"])
    if r.random() < 0.5:
        return P(f"직선 위를 움직이는 {who}의 시각 t에서의 위치가 x={poly(cs, 't')}입니다. 속도가 처음으로 0이 되는 순간의 가속도를 구하세요.",
                 f"v={poly(pd(cs), 't')}=0, a=v'={poly(pd(pd(cs)), 't')}", f"{acc}", "가속도")
    t0 = r.randint(1, 5); a2 = pv(pd(pd(cs)), t0)
    ck(f"diff({psym(cs, 't')},t,2).subs(t,{t0})", a2)
    return P(f"직선 위를 움직이는 {who}의 시각 t에서의 위치가 x={poly(cs, 't')}입니다. t={t0}일 때의 가속도를 구하세요.",
             f"v={poly(pd(cs), 't')}, a={poly(pd(pd(cs)), 't')}", fr(a2), "가속도")


def ca1_8_3(r):
    v = 10 * r.randint(1, 4); T = v // 5 + r.randint(1, 3)
    h0 = 5 * T * T - v * T
    fig = plot([(lambda t: h0 + v * t - 5 * t * t, 0, T)], xr=(-0.5, T + 0.8), yr=(-5, h0 + v * v / 20 + 8), xt=1, yt=max(5, int((h0 + v * v / 20) // 4)), axl=("t", "h"))
    what = r.choice(["건물 옥상", "절벽 위", "다리 위"])
    hs = poly([-5, v, h0], "t")
    if r.random() < 0.5:
        H = h0 + v * v // 20
        ck(f"(-5*t**2+{v}*t+{h0}).subs(t,{Fraction(v, 10)})", H)
        return PF(fig, f"높이 {h0}m인 {what}에서 공을 위로 던졌더니 t초 후 지면으로부터의 높이가 ({hs})m였습니다. 공이 가장 높이 올라갔을 때의 높이는?",
                 f"v={v}-10t=0", f"{H}m", "최고 높이")
    sp_ = 10 * T - v
    ck(f"Abs(diff(-5*t**2+{v}*t+{h0},t).subs(t,[z for z in solve(-5*t**2+{v}*t+{h0},t) if z>0][0]))", sp_)
    return PF(fig, f"높이 {h0}m인 {what}에서 공을 위로 던졌더니 t초 후 높이가 ({hs})m였습니다. 공이 지면에 닿는 순간의 속력은?",
             f"{h0}+{v}t-5t²=0", f"{sp_} m/s", "속도와 위치", xdef="땅에 닿는 시각 t")


def ca1_8_4(r):
    while True:
        a, b, T = r.randint(1, 4), r.randint(1, 4), r.randint(2, 5)
        c = 3 * T * T - 2 * (a + b) * T
        if c > 0:
            break
    ck(f"[z for z in solve(diff(t**3-{a}*t**2,t)-diff({b}*t**2+{c}*t,t),t) if z>0][0]", T)
    return P(f"두 점 P, Q의 시각 t에서의 위치가 각각 {poly([1, -a, 0, 0], 't')}, {poly([b, c, 0], 't')}입니다. t&gt;0에서 두 점의 속도가 같아지는 시각을 구하세요.",
             f"3t²-{2 * a}t={2 * b}t+{c}", f"t={T}", "속도 비교")


def ca1_8_5(r):
    k = r.randint(1, 5); m = r.randint(2, 8); v0 = 2 * k * m
    d = k * m * m
    who = r.choice(["자동차", "자전거", "썰매", "킥보드"])
    ck(f"({v0}*t-{k}*t**2).subs(t,solve({v0}-{2 * k}*t,t)[0])", d)
    if r.random() < 0.5:
        return P(f"달리던 {who}가 브레이크를 밟은 지 t초 후까지 간 거리가 ({v0}t-{k if k > 1 else ''}t²)m입니다. 브레이크를 밟은 뒤 정지할 때까지 간 거리는?",
                 f"v={v0}-{2 * k}t=0", f"{d}m", "제동 거리")
    ck(f"solve({v0}-{2 * k}*t,t)[0]", m)
    return P(f"달리던 {who}가 브레이크를 밟은 지 t초 후까지 간 거리가 ({v0}t-{k if k > 1 else ''}t²)m입니다. 브레이크를 밟은 지 몇 초 후에 정지할까요?",
             f"v={v0}-{2 * k}t=0", f"{m}초 후", "제동 거리")


# ======================================================================
# Part 9 부정적분과 정적분
# ======================================================================
def ca1_9_1(r):
    a, b, c, T = 2 * r.randint(1, 5), r.randint(1, 20), r.randrange(10, 201, 10), r.randint(3, 10)
    tot = c + a * T * T // 2 + b * T
    fig = line_svg([0, T], [b, a * T + b], "t", "속도")
    k = r.randint(0, 2)
    ck(f"{c}+integrate({a}*t+{b},(t,0,{T}))", tot)
    if k == 0:
        return PF(fig, f"물이 {c}L 들어 있는 물탱크에 t분 후 ({a}t+{b})L/분의 속도로 물을 넣습니다. {T}분 후 물탱크의 물은 몇 L일까요?",
                 f"{c}+∫(0→{T})({a}t+{b})dt", f"{N(tot)}L", "변화율과 총량")
    if k == 1:
        return PF(fig, f"공연장에 관객 {c}명이 있고, 지금부터 t분 후에는 ({a}t+{b})명/분의 빠르기로 관객이 더 들어옵니다. {T}분 후 관객은 모두 몇 명일까요?",
                 f"{c}+∫(0→{T})({a}t+{b})dt", f"{N(tot)}명", "변화율과 총량")
    return PF(fig, f"눈이 {c}mm 쌓여 있었는데 t시간 후 ({a}t+{b})mm/시간의 빠르기로 눈이 더 쌓입니다. {T}시간 후 쌓인 눈의 높이는?",
             f"{c}+∫(0→{T})({a}t+{b})dt", f"{N(tot)}mm", "변화율과 총량")


def ca1_9_2(r):
    p, q, s = 3 * r.randint(-1, 2), 2 * r.randint(-3, 3), r.randint(-5, 5)
    if p == 0:
        p = 3
    d = r.randint(-5, 10); k = r.randint(1, 3)
    cs = [Fraction(p, 3), Fraction(q, 2), s, d]
    v = pv(cs, k)
    ck(f"{d}+integrate({p}*x**2+({q})*x+({s}),(x,0,{k}))", v)
    if r.random() < 0.5:
        return P(f"함수 f(x)에 대하여 f'(x)={poly([p, q, s])}이고 f(0)={d}일 때, f({k})의 값을 구하세요.",
                 f"f(x)={poly(cs[:-1] + [0])}+C, C={d}", fr(v), "부정적분")
    p, q = abs(p), abs(q); d = abs(d) + 10
    cs = [Fraction(p, 3), Fraction(q, 2), abs(s), d]; v = pv(cs, k)
    ck(f"{d}+integrate({p}*x**2+({q})*x+({abs(s)}),(x,0,{k}))", v)
    return P(f"높이 {d}cm인 식물의 키는 x주 후 ({poly([p, q, abs(s)])})cm/주의 빠르기로 자랍니다. {k}주 후 식물의 키는 몇 cm일까요?",
             f"h(x)={poly(cs[:-1] + [0])}+{d}", f"{fr(v)} cm", "부정적분")


def ca1_9_3(r):
    if r.random() < 0.5:
        cs = [r.randint(-2, 3), r.randint(-4, 4), r.randint(-5, 5)]
        if r.random() < 0.5:
            cs = [r.choice([1, -1, 4])] + cs
        a = r.randint(-1, 1); b = a + r.randint(1, 3)
        Fc = pint(cs); v = pv(Fc, b) - pv(Fc, a)
        ck(f"integrate({psym(cs)},(x,{a},{b}))", v)
        return P(f"정적분 ∫<sub>{a}</sub><sup>{b}</sup>({poly(cs)})dx의 값을 구하세요.",
                 f"F(x)={poly(Fc)}, F({b})-F({a})", fr(v), "정적분 계산")
    a = r.randint(1, 3); cs = [r.randint(-3, 3), r.randint(-3, 3), r.randint(-5, 5), r.randint(-5, 5)]
    v = 2 * (Fraction(cs[1], 3) * a ** 3 + cs[3] * a)
    ck(f"integrate({psym(cs)},(x,{-a},{a}))", v)
    return P(f"정적분 ∫<sub>{-a}</sub><sup>{a}</sup>({poly(cs)})dx의 값을 구하세요. (홀수 차수 항의 적분은 0)",
             f"2∫(0→{a})({poly([cs[1], 0, cs[3]])})dx", fr(v), "정적분 계산")


def ca1_9_4(r):
    c = r.choice([1, 2, -1]); a = r.randint(-4, 4); k = r.randint(-2, 3)
    if r.random() < 0.5:
        b = -c * c - a * c
        v = 2 * k + a
        ck(f"diff(x**2+({a})*x+({b}),x).subs(x,{k})", v)
        return P(f"모든 실수 x에 대하여 ∫<sub>{c}</sub><sup>x</sup>f(t)dt=x²+ax{sg(b) if b else ''}일 때, f({k})의 값을 구하세요. (a는 상수)",
                 f"x={c} 대입: {poly([c, c * c + b])}=0, f(x)=2x+a", f"{v}", "적분과 미분의 관계", xdef="상수 a를 x")
    b = c ** 3 + a * c
    v = 3 * k * k + a
    ck(f"diff(x**3+({a})*x-({b}),x).subs(x,{k})", v)
    return P(f"모든 실수 x에 대하여 ∫<sub>{c}</sub><sup>x</sup>f(t)dt=x³+ax{sg(-b) if b else ''}일 때, f({k})의 값을 구하세요. (a는 상수)",
             f"x={c} 대입: {poly([c, c ** 3 - b])}=0, f(x)=3x²+a", f"{v}", "적분과 미분의 관계", xdef="상수 a를 x")


def ca1_9_5(r):
    p, q, Fx, n = 2 * r.randint(1, 5), r.randint(5, 30), r.randrange(50, 501, 50), r.randint(5, 20)
    tot = Fx + p * n * n // 2 + q * n
    ck(f"{Fx}+integrate({p}*x+{q},(x,0,{n}))", tot)
    if r.random() < 0.5:
        thing = r.choice(["모자", "컵", "필통"])
        return P(f"{J(thing, '을를')} x개 만들 때 비용의 변화율이 ({p}x+{q})천 원/개이고, 고정비는 {Fx}천 원입니다. {n}개 만들 때의 총비용은?",
                 f"C(x)={Fx}+∫(0→x)({p}t+{q})dt", f"{N(tot)}천 원", "변화율과 총량")
    return P(f"어느 마을의 인구는 지금 {Fx}명이고, x년 후 인구의 증가 속도는 ({p}x+{q})명/년입니다. {n}년 후 인구는 몇 명일까요?",
             f"{Fx}+∫(0→{n})({p}x+{q})dx", f"{N(tot)}명", "변화율과 총량")


# ======================================================================
# Part 10 정적분의 활용
# ======================================================================
def ca1_10_1(r):
    while True:
        p, q = r.randint(-2, 2), r.randint(1, 5)
        if q - p >= 2:
            break
    a = r.choice([1, 1, 2, -1])
    cs = [-a, a * (p + q), -a * p * q]
    area = Fraction(abs(a) * (q - p) ** 3, 6)
    ck(f"absint({psym(cs)},x,{p},{q})", area)
    top = max(pv(cs, Fraction(p + q, 2)), 0)
    fig = plot([(lambda x: float(pv(cs, Fraction(x).limit_denominator(1000))), p - 0.7, q + 0.7)],
               xr=(min(p, 0) - 1, q + 1), yr=(min(0, float(pv(cs, Fraction(p + q, 2)))) - 1, float(top) + 1),
               fill=[(p + (q - p) * i / 30, float(pv(cs, Fraction(p) + Fraction(q - p) * i / 30))) for i in range(31)])
    story = r.choice(["곡선과 x축으로 둘러싸인 부분의 넓이를 구하세요.",
                      "모양의 화단(곡선과 x축 사이, 단위 m)의 넓이를 구하세요.",
                      "모양의 창문(곡선과 x축 사이, 단위 m)의 넓이를 구하세요."])
    return P(f"y={poly(cs)} {story}", f"{poly(cs)}=0, ∫({p}→{q})|y|dx", fr(area), "곡선과 x축 넓이", fig)


def ca1_10_2(r):
    if r.random() < 0.5:
        while True:
            p, q = r.randint(-3, 1), r.randint(0, 4)
            if q - p >= 2:
                break
        m, n = p + q, -p * q
        area = Fraction((q - p) ** 3, 6)
        ck(f"integrate({m}*x+({n})-x**2,(x,{p},{q}))", area)
        return P(f"곡선 y=x²과 직선 y={J(poly([m, n]), '으로')} 둘러싸인 부분의 넓이를 구하세요.",
                 f"x²={poly([m, n])} → x²{sg(-m) + 'x' if m else ''}{sg(-n) if n else ''}=0", fr(area), "두 그래프 사이 넓이")
    s = r.randint(1, 3)
    area = Fraction(8 * s ** 3, 3)
    ck(f"integrate({2 * s * s}-2*x**2,(x,{-s},{s}))", area)
    fig = plot([(lambda x: x * x, -s - 0.6, s + 0.6), (lambda x: 2 * s * s - x * x, -s - 0.6, s + 0.6, MAG)],
               xr=(-s - 1, s + 1), yr=(-1, 2 * s * s + 1), fill=[(-s + 2 * s * i / 30, (-s + 2 * s * i / 30) ** 2) for i in range(31)] +
               [(s - 2 * s * i / 30, 2 * s * s - (s - 2 * s * i / 30) ** 2) for i in range(31)], yt=max(1, s * s))
    what = r.choice(["두 곡선", "나뭇잎 모양 무늬의 두 곡선", "렌즈 모양 두 곡선"])
    return P(f"{what} y=x², y={2 * s * s}-x²로 둘러싸인 부분의 넓이를 구하세요.",
             f"x²={2 * s * s}-x² → 2x²-{2 * s * s}=0", fr(area), "두 그래프 사이 넓이", fig)


def ca1_10_3(r):
    a, b, x0, T = r.randint(2, 8), r.randint(1, 3), r.randint(-5, 10), r.randint(2, 6)
    pos = x0 + Fraction(a * T * T, 2) - Fraction(b * T ** 3, 3)
    ck(f"{x0}+integrate({a}*t-{b}*t**2,(t,0,{T}))", pos)
    who = r.choice(["점 P", "드론", "로봇 청소기"])
    return P(f"수직선 위의 {J(who, '이가')} 시각 t=0일 때 위치 {x0}에서 출발하여, 시각 t의 속도가 v(t)={poly([-b, a, 0], 't')}입니다. t={T}일 때의 위치를 구하세요.",
             f"x({T})={x0}+∫(0→{T})({poly([-b, a, 0], 't')})dt", fr(pos), "위치와 정적분")


def ca1_10_4(r):
    p = r.randint(1, 4); T = p + r.randint(1, 3)
    Fc = [Fraction(1, 3), Fraction(-p, 2), 0, 0]
    dist = pv(Fc, T) - 2 * pv(Fc, p)
    disp = pv(Fc, T)
    if r.random() < 0.5:
        ck(f"absint(t**2-{p}*t,t,0,{T})", dist)
        return P(f"수직선 위를 움직이는 점 P의 시각 t에서의 속도가 v(t)={poly([1, -p, 0], 't')}입니다. t=0부터 t={T}까지 P가 실제로 움직인 거리를 구하세요.",
                 f"∫(0→{T})|t²-{p}t|dt, t²-{p}t=0", fr(dist), "움직인 거리")
    ck(f"integrate(t**2-{p}*t,(t,0,{T}))", disp)
    return P(f"수직선 위를 움직이는 점 P의 시각 t에서의 속도가 v(t)={poly([1, -p, 0], 't')}입니다. t=0부터 t={T}까지 위치의 변화량을 구하세요.",
             f"∫(0→{T})(t²-{p}t)dt", fr(disp), "위치의 변화량")


def ca1_10_5(r):
    if r.random() < 0.5:
        a = r.randint(1, 5); m = r.randint(2, 8); v0 = a * m
        d = Fraction(v0 * m, 2)
        ck(f"integrate({v0}-{a}*t,(t,0,solve({v0}-{a}*t,t)[0]))", d)
        who = r.choice(["자동차", "열차", "스케이트보드"])
        fig = line_svg([0, m], [v0, 0], "t", "v")
        return P(f"달리던 {who}가 브레이크를 밟은 지 t초 후의 속도가 v(t)=({v0}-{a if a > 1 else ''}t)m/s입니다. 정지할 때까지 움직인 거리는?",
                 f"{v0}-{a}t=0, ∫(0→{m})({v0}-{a}t)dt", f"{fr(d)} m", "정지 거리", fig)
    k, T = r.randint(1, 3), r.randint(2, 5)
    d = Fraction(2 * k * T ** 3, 3)
    ck(f"integrate({k}*({T * T}-t**2),(t,0,{T}))", d)
    return P(f"엘리베이터가 움직이기 시작해서 t초 후의 속도가 v(t)={k if k > 1 else ''}({T * T}-t²)m/s입니다. 속도가 0이 될 때까지 움직인 거리는?",
             f"{T * T}-t²=0, ∫(0→{T}){k if k > 1 else ''}({T * T}-t²)dt", f"{fr(d)} m", "정지 거리")


UNITS = [
    ("함수의 극한", "바로 대입해서 0/0이면 인수분해·약분, ∞/∞이면 최고차항으로 나누기!", [ca1_1_1, ca1_1_2, ca1_1_3, ca1_1_4, ca1_1_5, ca1_1_6]),
    ("함수의 연속", "연속 = 함숫값·좌극한·우극한이 모두 같다!", [ca1_2_1, ca1_2_2, ca1_2_3, ca1_2_4, ca1_2_5]),
    ("미분계수", "평균변화율은 기울기, 순간변화율은 그 극한 f'(a)!", [ca1_3_1, ca1_3_2, ca1_3_3, ca1_3_4, ca1_3_5]),
    ("도함수", "(xⁿ)'=nxⁿ⁻¹, 곱은 앞 미분×뒤 + 앞×뒤 미분", [ca1_4_1, ca1_4_2, ca1_4_3, ca1_4_4, ca1_4_5]),
    ("접선의 방정식", "접점 (a, f(a)), 기울기 f'(a) → y=f'(a)(x-a)+f(a)", [ca1_5_1, ca1_5_2, ca1_5_3, ca1_5_4, ca1_5_5]),
    ("증가·감소와 극값", "f'(x)=0인 x를 찾고 부호가 +→−면 극대, −→+면 극소", [ca1_6_1, ca1_6_2, ca1_6_3, ca1_6_4, ca1_6_5]),
    ("최댓값·최솟값 활용", "식 세우기 → 미분해서 0 → 범위 안의 값과 끝값 비교!", [ca1_7_1, ca1_7_2, ca1_7_3, ca1_7_4, ca1_7_5, ca1_7_6]),
    ("속도와 가속도", "위치를 미분하면 속도, 속도를 미분하면 가속도", [ca1_8_1, ca1_8_2, ca1_8_3, ca1_8_4, ca1_8_5]),
    ("부정적분과 정적분", "변화율을 적분하면 늘어난 양! 처음 양을 꼭 더하기", [ca1_9_1, ca1_9_2, ca1_9_3, ca1_9_4, ca1_9_5]),
    ("정적분의 활용", "넓이는 (위-아래) 적분, 움직인 거리는 |속도| 적분", [ca1_10_1, ca1_10_2, ca1_10_3, ca1_10_4, ca1_10_5]),
]
