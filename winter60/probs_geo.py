# 기하 문장제 템플릿 (2022 개정, 이차곡선·평면벡터·공간도형과 공간좌표)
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


def eqfrac(v, d):
    """x²/9 꼴 HTML (d=1 이면 x²)"""
    return f"{v}²" if d == 1 else frac(f"{v}²", d)


def vec(s):
    """벡터 표기 (화살표)"""
    return f'<span style="position:relative">{s}<span style="position:absolute;left:0;right:0;top:-0.75em;font-size:0.7em;text-align:center">→</span></span>'


def lin(cs, vs="xy"):
    """일차식 문자열: lin([2,-1,3]) → 2x-y+3"""
    out = ""
    for c, v in zip(cs, list(vs) + [""]):
        c = Fraction(c)
        if c == 0:
            continue
        a = abs(c)
        co = Fp(a) if (a != 1 or v == "") else ""
        out += ("-" if c < 0 else ("+" if out else "")) + co + v
    return out or "0"


def pt(*c):
    return "(" + ", ".join(fr(x) for x in c) + ")"


def ptp(*c):
    return "(" + ", ".join(Fp(x) for x in c) + ")"


def ell_fig(a, b, foci=None):
    """타원/쌍곡선 그래프"""
    A, B = math.sqrt(a), math.sqrt(b)
    cur = [(lambda x: B * math.sqrt(max(0, 1 - x * x / a)), -A, A), (lambda x: -B * math.sqrt(max(0, 1 - x * x / a)), -A, A)]
    lim = max(A, B) + 1
    pts = [(f, 0) for f in (foci or [])]
    st = max(1, int(lim // 4))
    return plot(cur, xr=(-lim, lim), yr=(-lim * 0.8, lim * 0.8), pts=pts, xt=st, yt=st)


# ======================================================================
# Part 1 포물선
# ======================================================================
def dish_svg():
    return (f'<svg viewBox="0 0 90 70" class="fig" style="width:26mm">'
            f'<path d="M60,5 Q-10,35 60,65" fill="none" stroke="{DEEP}" stroke-width="1.8"/>'
            f'<line x1="25" y1="35" x2="85" y2="35" stroke="{CHAR}" stroke-width="0.5" stroke-dasharray="2,1.5"/>'
            f'<line x1="60" y1="5" x2="60" y2="65" stroke="{RED}" stroke-width="0.6" stroke-dasharray="2,1.5"/>'
            f'<circle cx="38" cy="35" r="1.8" fill="{RED}"/><text x="35" y="31" font-size="6" fill="{RED}">F</text>'
            f'<text x="63" y="20" font-size="6">지름</text><text x="35" y="45" font-size="6">깊이</text></svg>')


def geo_1_1(r):
    p, k = r.randint(1, 5), r.randint(1, 3)
    d = p * k * k; D = 4 * p * k
    what, unit, dev = r.choice([("파라볼라 안테나", "cm", "수신기"), ("손전등 반사경", "cm", "전구"), ("태양열 조리기 반사판", "cm", "냄비")])
    if unit == "cm" and what == "파라볼라 안테나":
        d, D = d * 10, D * 10; p = p * 10
    ck(f"solve(({D}/2)**2-4*x*{d},x)[0]", p)
    return P(f"{J(what, '은는')} 단면이 포물선이고, 지름 {D}{unit}, 깊이 {d}{unit}입니다. {dev}(초점 위치)는 꼭짓점에서 몇 {unit} 떨어진 곳에 두어야 할까요?",
             f"y²=4px에 ({d}, {D // 2}) 대입: {(D // 2) ** 2}=4x×{d}", f"{p}{unit}", "포물선의 초점", dish_svg(), "초점 거리 p를 x")


def geo_1_2(r):
    p, a = r.randint(1, 6), r.randint(1, 9)
    ck(f"sqrt(({a}-{p})**2+4*{p}*{a})", a + p)
    if r.random() < 0.5:
        return P(f"포물선 y²={4 * p}x 위의 점 P의 x좌표가 {a}일 때, P와 초점 F 사이의 거리를 구하세요.",
                 f"초점 ({p}, 0), 준선 x=-{p} → PF={a}+{p}", f"{a + p}", "포물선의 정의")
    ck(f"sqrt(({a}-{p})**2+4*{p}*{a})", a + p)
    return P(f"포물선 x²={4 * p}y 위의 점 P의 y좌표가 {a}일 때, P와 초점 F 사이의 거리를 구하세요.",
             f"초점 (0, {p}), 준선 y=-{p} → PF={a}+{p}", f"{a + p}", "포물선의 정의")


def geo_1_3(r):
    a, b, p = r.randint(-4, 4), r.randint(-4, 4), r.choice([-3, -2, -1, 1, 2, 3])
    ck(f"{a}+{p}+{b}", a + p + b)
    yb = f"(y{sg(-b)})²" if b else "y²"
    xa = f"({xm(a)})" if a else "x"
    if r.random() < 0.5:
        return P(f"포물선 {yb}={4 * p}{xa}의 초점의 좌표를 (m, n)이라 할 때, m+n의 값을 구하세요.",
                 f"y²={4 * p}x를 x축 {a}, y축 {b}만큼 평행이동 → 초점 ({p}+{S(a)}, {b})", f"{a + p + b}", "포물선의 평행이동")
    ck(f"{a}-({p})", a - p)
    return P(f"포물선 {yb}={4 * p}{xa}의 준선의 방정식을 구하세요.",
             f"y²={4 * p}x의 준선 x={-p}를 평행이동", f"x={a - p}", "포물선의 평행이동")


def geo_1_4(r):
    p = r.randint(1, 5); q = 2 * r.randint(1, 6)
    y = Fraction(q * q, 4 * p)
    what = r.choice(["다리 아치", "분수의 물줄기 단면", "자동차 전조등 반사경 단면"])
    ck(f"Rational({q * q},4*{p})", y)
    return P(f"{J(what, '이가')} 초점 F(0, {p}), 준선 y=-{p}인 포물선 모양입니다. 이 포물선 위에서 x좌표가 {q}인 점의 y좌표를 구하세요.",
             f"x²=4×{p}y, {q * q}={4 * p}y", fr(y), "포물선의 방정식")


def geo_1_5(r):
    p = r.randint(1, 6); s = r.choice([1, -1])
    eqs = r.choice([f"y²={4 * p * s}x", f"x²={4 * p * s}y"])
    if r.random() < 0.5:
        ck(f"2*sqrt(4*{p}*{p})", 4 * p)
        return P(f"포물선 {eqs}의 초점을 지나고 축에 수직인 직선이 포물선과 만나는 두 점 사이의 거리를 구하세요.",
                 f"초점까지 거리 {p}, y²=4×{p}×{p}", f"{4 * p}", "포물선과 현")
    ck(f"Rational(1,2)*4*{p}*{p}", 2 * p * p)
    return P(f"포물선 {eqs}의 초점을 지나고 축에 수직인 직선이 포물선과 만나는 두 점을 A, B라 할 때, 삼각형 OAB(O는 원점)의 넓이는?",
             f"AB={4 * p}, 높이 {p}", f"{2 * p * p}", "포물선과 현")


# ======================================================================
# Part 2 타원
# ======================================================================
def geo_2_1(r):
    while True:
        a2, b2 = r.randint(4, 40), r.randint(1, 30)
        if a2 > b2:
            break
    v = 2 * rt(a2 - b2)
    ck(f"2*sqrt({a2}-{b2})", v)
    vert = r.random() < 0.4
    e = f"{eqfrac('x', b2)}+{eqfrac('y', a2)}=1" if vert else f"{eqfrac('x', a2)}+{eqfrac('y', b2)}=1"
    return P(f"타원 {e}의 두 초점 사이의 거리를 구하세요.",
             f"c²={a2}-{b2}={a2 - b2}", fr(v), "타원의 초점", ell_fig(b2 if vert else a2, a2 if vert else b2))


def geo_2_2(r):
    c, b, a = r.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (6, 8, 10), (8, 6, 10), (8, 15, 17)])
    k = r.choice([1, 2]) if a < 13 else 1
    c, b, a = c * k, b * k, a * k
    what = r.choice(["타원 모양 화단", "타원 모양 식탁", "타원 모양 연못"])
    ck(f"2*sqrt(({2 * a}/2)**2-({2 * c}/2)**2)", 2 * b)
    return P(f"{2 * c}dm 떨어진 두 못에 길이 {2 * a}dm인 끈의 양 끝을 묶고 끈을 팽팽히 당기며 {J(what, '을를')} 그렸습니다. 이 타원의 단축의 길이는?",
             f"2a={2 * a}, 2c={2 * c}, b²={a * a}-{c * c}", f"{2 * b}dm", "타원의 정의")


def geo_2_3(r):
    q, Q = r.choice([(1, 9), (2, 8), (4, 9), (1, 4), (3, 12), (2, 18), (4, 16), (2, 6), (3, 5)])
    k = r.choice(["행성", "혜성", "인공위성"])
    if r.random() < 0.5:
        v = 2 * rt(q * Q)
        ck(f"2*sqrt(((({q}+{Q})/2)**2-(({Q}-{q})/2)**2))", v)
        return P(f"{k}의 궤도가 태양(지구)을 한 초점으로 하는 타원입니다. 초점에서 가장 가까울 때 {q}, 가장 멀 때 {Q}(억 km)일 때 단축의 길이는?",
                 f"a+c={Q}, a-c={q} → b²=a²-c²", f"{fr(v)} 억 km", "타원의 활용")
    ck(f"({Q}-{q})/2", Fraction(Q - q, 2))
    return P(f"{k}의 궤도가 한 초점에 태양(지구)이 있는 타원입니다. 초점에서 가장 가까울 때 {q}, 가장 멀 때 {Q}(억 km)일 때 타원의 중심과 초점 사이 거리는?",
             f"a+c={Q}, a-c={q}", f"{fr(Fraction(Q - q, 2))} 억 km", "타원의 활용")


def geo_2_4(r):
    while True:
        c, a = r.randint(1, 6), r.randint(2, 9)
        if a > c:
            break
    b2 = a * a - c * c
    ck(f"{a}**2-{c}**2", b2)
    ax = r.choice(["x", "y"])
    e = f"{eqfrac('x', a * a)}+{eqfrac('y', b2)}=1" if ax == "x" else f"{eqfrac('x', b2)}+{eqfrac('y', a * a)}=1"
    F_ = f"({c}, 0), (-{c}, 0)" if ax == "x" else f"(0, {c}), (0, -{c})"
    return P(f"두 초점이 {F_}이고 장축의 길이가 {2 * a}인 타원의 방정식을 구하세요.",
             f"a={a}, c={c}, b²={a * a}-{c * c}", e, "타원의 방정식")


def geo_2_5(r):
    c, b, a = r.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (6, 8, 10), (8, 6, 10), (2, 1, 0)])
    if a == 0:
        c, b, a = 4, 3, 5
    ck(f"2*{a}+2*sqrt({a * a}-{b * b})", 2 * a + 2 * c)
    return P(f"타원 {eqfrac('x', a * a)}+{eqfrac('y', b * b)}=1의 두 초점을 F, F'이라 하고 타원 위의 점 P에 대하여 삼각형 PF'F의 둘레의 길이를 구하세요.",
             f"PF+PF'=2×{a}, FF'=2√({a * a}-{b * b})", f"{2 * a + 2 * c}", "타원의 정의", ell_fig(a * a, b * b, [c, -c]))


# ======================================================================
# Part 3 쌍곡선
# ======================================================================
def geo_3_1(r):
    a2, b2 = r.randint(1, 30), r.randint(1, 30)
    v = 2 * rt(a2 + b2)
    ck(f"2*sqrt({a2}+{b2})", v)
    vert = r.random() < 0.4
    e = f"{eqfrac('x', a2)}-{eqfrac('y', b2)}=1" if not vert else f"{eqfrac('x', a2)}-{eqfrac('y', b2)}=-1"
    return P(f"쌍곡선 {e}의 두 초점 사이의 거리를 구하세요.",
             f"c²={a2}+{b2}={a2 + b2}", fr(v), "쌍곡선의 초점")


def geo_3_2(r):
    a, b, c = r.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (6, 8, 10), (8, 6, 10)])
    d = r.randint(c - a + 1, c + 10)
    ck(f"{d}+2*{a}", d + 2 * a)
    return P(f"쌍곡선 {eqfrac('x', a * a)}-{eqfrac('y', b * b)}=1의 오른쪽 가지 위의 점 P와 두 초점 F({c}, 0), F'(-{c}, 0)에 대하여 PF={d}일 때 PF'의 길이는?",
             f"PF'-PF=2×{a}", f"{d + 2 * a}", "쌍곡선의 정의")


def geo_3_3(r):
    a, b, c = r.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (6, 8, 10), (8, 6, 10), (1, 1, 0)])
    if c == 0:
        a, b, c = 3, 4, 5
    ck(f"{b}/{a}", Fraction(b, a))
    ck(f"{c * c}-{a * a}", b * b)
    return P(f"두 초점이 ({c}, 0), (-{c}, 0)이고 점근선의 기울기가 ±{fr(Fraction(b, a))}인 쌍곡선의 방정식을 구하세요.",
             f"b/a={Fp(Fraction(b, a))}, a²+b²={c * c}", f"{eqfrac('x', a * a)}-{eqfrac('y', b * b)}=1", "쌍곡선의 방정식")


def geo_3_4(r):
    a, b, c = r.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (6, 8, 10), (8, 6, 10)])
    k = r.choice([1, 2])
    a, b, c = a * k, b * k, c * k
    what = r.choice(["두 기지국", "두 관측소", "두 등대"])
    ck(f"{c}**2-{a}**2", b * b)
    return P(f"{2 * c}km 떨어진 {what} A(-{c}, 0), B({c}, 0)에서 보낸 신호로 계산하니 배까지의 거리 차가 {2 * a}km였습니다. 배가 있는 쌍곡선의 방정식은? (단위 km)",
             f"2a={2 * a}, c={c}, b²={c * c}-{a * a}", f"{eqfrac('x', a * a)}-{eqfrac('y', b * b)}=1", "쌍곡선의 활용")


def geo_3_5(r):
    a, b = r.randint(1, 5), r.randint(1, 6)
    ck(f"{b}/{a}", Fraction(b, a))
    fig = plot([(lambda x: b / a * x, -5, 5, RED), (lambda x: -b / a * x, -5, 5, RED),
                (lambda x: b * math.sqrt(x * x / a / a - 1) if abs(x) >= a else float("nan"), a, 6),
                (lambda x: -b * math.sqrt(x * x / a / a - 1) if abs(x) >= a else float("nan"), a, 6),
                (lambda x: b * math.sqrt(x * x / a / a - 1) if abs(x) >= a else float("nan"), -6, -a),
                (lambda x: -b * math.sqrt(x * x / a / a - 1) if abs(x) >= a else float("nan"), -6, -a)],
               xr=(-6, 6), yr=(-6, 6), xt=2, yt=2)
    if r.random() < 0.5:
        return P(f"쌍곡선 {eqfrac('x', a * a)}-{eqfrac('y', b * b)}=1의 두 점근선 중 기울기가 양수인 것의 기울기를 구하세요.",
                 f"y=±({b}/{a})x", fr(Fraction(b, a)), "점근선", fig)
    ck(f"2*{a}", 2 * a)
    return P(f"쌍곡선 {eqfrac('x', a * a)}-{eqfrac('y', b * b)}=1의 주축의 길이와 점근선 y=mx(m&gt;0)의 m을 차례로 구하세요.",
             f"주축 2×{a}, m={b}/{a}", f"{2 * a}, {fr(Fraction(b, a))}", "점근선", fig)


# ======================================================================
# Part 4 이차곡선과 직선
# ======================================================================
def find_pts(sgn):
    """b²x²+sgn·a²y²=a²b² 위의 양의 정수점 (a², b², x, y)"""
    out = []
    for a2 in range(2, 41):
        for b2 in range(1, 41):
            if sgn > 0 and b2 >= a2:
                continue
            for x in range(1, 13):
                for y in range(1, 13):
                    if b2 * x * x + sgn * a2 * y * y == a2 * b2:
                        out.append((a2, b2, x, y))
    return out


ELL_PTS = find_pts(1)
HYP_PTS = find_pts(-1)


def geo_4_1(r):
    p, t = r.randint(1, 4), r.choice([-3, -2, -1, 1, 2, 3])
    x1, y1 = p * t * t, 2 * p * t
    if r.random() < 0.5:
        v = Fraction(2 * p, y1)
        ck(f"(-diff(y**2-4*{p}*x,x)/diff(y**2-4*{p}*x,y)).subs({{x:{x1},y:{y1}}})", v)
        return P(f"포물선 y²={4 * p}x 위의 점 ({x1}, {y1})에서의 접선의 기울기를 구하세요.",
                 f"접선 {y1}y={2 * p}(x+{x1})", fr(v), "포물선의 접선")
    ck(f"solve({y1}*0-{2 * p}*(x+{x1}),x)[0]", -x1)
    return P(f"포물선 y²={4 * p}x 위의 점 ({x1}, {y1})에서의 접선이 x축과 만나는 점의 x좌표를 구하세요.",
             f"접선 {y1}y={2 * p}(x+{x1}), y=0", f"{-x1}", "포물선의 접선")


def geo_4_2(r):
    a2, b2, x1, y1 = r.choice(ELL_PTS)
    area = Fraction(a2 * b2, 2 * x1 * y1)
    ck(f"Rational(1,2)*Rational({a2},{x1})*Rational({b2},{y1})", area)
    return P(f"타원 {eqfrac('x', a2)}+{eqfrac('y', b2)}=1 위의 점 ({x1}, {y1})에서의 접선과 x축, y축으로 둘러싸인 삼각형의 넓이를 구하세요.",
             f"접선 {x1}x/{a2}+{y1}y/{b2}=1 → x절편 {Fp(Fraction(a2, x1))}, y절편 {Fp(Fraction(b2, y1))}", fr(area), "타원의 접선",
             ell_fig(a2, b2))


def geo_4_3(r):
    while True:
        a2, b2, m = r.randint(2, 30), r.randint(1, 20), r.randint(1, 4)
        if a2 > b2 and math.isqrt(a2 * m * m + b2) ** 2 == a2 * m * m + b2:
            break
    v = math.isqrt(a2 * m * m + b2)
    ck(f"sqrt({a2}*{m}**2+{b2})", v)
    return P(f"기울기가 {m}이고 타원 {eqfrac('x', a2)}+{eqfrac('y', b2)}=1에 접하는 두 직선 중 y절편이 양수인 직선의 y절편을 구하세요.",
             f"y={m}x+k, k²={a2}×{m}²+{b2}", f"{v}", "기울기와 접선", xdef="y절편 k")


def geo_4_4(r):
    p, m = r.randint(1, 6), r.choice([1, 2, 3, Fraction(1, 2)])
    v = Fraction(p) / m
    ck(f"solve(({4 * p}-4*{m}*x),x)[0]", v)
    return P(f"직선 y={poly([m, 0])}+k가 포물선 y²={4 * p}x에 접할 때, 상수 k의 값을 구하세요.",
             f"({poly([m, 0])}+k)²={4 * p}x의 판별식 D=0", fr(v), "직선과 포물선", xdef="상수 k를 x")


def geo_4_5(r):
    a2, b2, x1, y1 = r.choice(HYP_PTS)
    if r.random() < 0.5:
        v = Fraction(a2, x1)
        ck(f"solve({x1}*x/{a2}-1,x)[0]", v)
        return P(f"쌍곡선 {eqfrac('x', a2)}-{eqfrac('y', b2)}=1 위의 점 ({x1}, {y1})에서의 접선이 x축과 만나는 점의 x좌표는?",
                 f"접선 {x1}x/{a2}-{y1}y/{b2}=1, y=0", fr(v), "쌍곡선의 접선")
    v = Fraction(b2 * x1, a2 * y1)
    ck(f"(-diff(x**2/{a2}-y**2/{b2},x)/diff(x**2/{a2}-y**2/{b2},y)).subs({{x:{x1},y:{y1}}})", v)
    return P(f"쌍곡선 {eqfrac('x', a2)}-{eqfrac('y', b2)}=1 위의 점 ({x1}, {y1})에서의 접선의 기울기를 구하세요.",
             f"접선 {x1}x/{a2}-{y1}y/{b2}=1", fr(v), "쌍곡선의 접선")


# ======================================================================
# Part 5 벡터의 연산
# ======================================================================
def geo_5_1(r):
    a, b = r.randint(2, 10), r.randint(2, 10)
    th, cs = r.choice([(60, Fraction(1, 2)), (90, 0), (120, Fraction(-1, 2))])
    v = rt(a * a + b * b + 2 * a * b * cs)
    ck(f"sqrt({a}**2+{b}**2+2*{a}*{b}*cos(pi*{th}/180))", v)
    who = r.choice(["두 사람이 수레를", "두 예인선이 배를", "두 줄로 상자를"])
    return P(f"{who} 크기가 {a}N, {b}N인 힘으로 끌고 있습니다. 두 힘 사이의 각이 {th}°일 때, 합력의 크기는 몇 N일까요?",
             f"|F|²={a}²+{b}²+2×{a}×{b}×cos{th}°", f"{fr(v)} N", "힘의 합성")


def geo_5_2(r):
    m, n = r.randint(1, 5), r.randint(1, 5)
    s, t = Fraction(n, m + n), Fraction(m, m + n)
    if r.random() < 0.5:
        ck(f"Rational({n},{m + n})-Rational({m},{m + n})", s - t)
        return P(f"선분 AB를 {m}:{J(n, '으로')} 내분하는 점 P에 대하여 {vec('OP')}=s{vec('OA')}+t{vec('OB')}일 때, s-t의 값을 구하세요.",
                 f"OP=({n}OA+{m}OB)/({m}+{n})", fr(s - t), "위치벡터")
    m2 = m + r.randint(1, 3)
    while m2 == n:
        m2 += 1
    s2, t2 = Fraction(-n, m2 - n), Fraction(m2, m2 - n)
    ck(f"Rational({-n},{m2 - n})*Rational({m2},{m2 - n})", s2 * t2)
    return P(f"선분 AB를 {m2}:{J(n, '으로')} 외분하는 점 Q에 대하여 {vec('OQ')}=s{vec('OA')}+t{vec('OB')}일 때, st의 값을 구하세요.",
             f"OQ=({m2}OB-{n}OA)/({m2}-{n})", fr(s2 * t2), "위치벡터")


def hex_svg():
    import math as m
    pts = [(40 + 30 * m.cos(m.pi * (180 + 60 * i) / 180), 38 - 30 * m.sin(m.pi * (180 + 60 * i) / 180)) for i in range(6)]
    lab = "ABCDEF"
    s = [f'<svg viewBox="0 0 80 76" class="fig" style="width:24mm">',
         '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1"/>']
    for (x, y), L in zip(pts, lab):
        dx, dy = (x - 40) * 0.22, (y - 38) * 0.22
        s.append(f'<text x="{x + dx - 2:.1f}" y="{y + dy + 2:.1f}" font-size="6.5">{L}</text>')
    s.append(f'<text x="38" y="41" font-size="6">O</text></svg>')
    return "".join(s)


def geo_5_3(r):
    # 꼭짓점을 (OA=u, OB=v) 좌표로: A=u, B=v, C=v-u, D=-u, E=-v, F=u-v
    V = {"A": (1, 0), "B": (0, 1), "C": (-1, 1), "D": (-1, 0), "E": (0, -1), "F": (1, -1)}
    tg = r.choice(["AC", "AD", "AE", "BD", "BE", "CE", "BF", "DF", "CF", "EC"])
    al = V[tg[1]][0] - V[tg[0]][0]; be = V[tg[1]][1] - V[tg[0]][1]
    s, t = -al, -(al + be)   # αu+βv = -α a -(α+β) b  (a=AB=v-u, b=AF=-v)
    ck(f"{s}+{t}", s + t)
    return P(f"정육각형 ABCDEF에서 {vec('AB')}={vec('a')}, {vec('AF')}={vec('b')}라 할 때, {vec(tg)}=s{vec('a')}+t{vec('b')}입니다. s+t의 값을 구하세요.",
             f"{tg}={lin([s, t], 'ab')}", f"{s + t}", "벡터의 분해", hex_svg())


def geo_5_4(r):
    m, n = r.randint(1, 6), r.randint(1, 6)
    p, q = r.randint(1, 4), r.choice([-3, -2, -1, 1, 2, 3])
    v = rt(p * p * m * m + q * q * n * n)
    ck(f"sqrt(({p}*{m})**2+({q}*{n})**2)", v)
    if r.random() < 0.5:
        return P(f"|{vec('a')}|={m}, |{vec('b')}|={n}이고 두 벡터가 서로 수직일 때, |{p if p > 1 else ''}{vec('a')}{sg(q)[0]}{abs(q) if abs(q) > 1 else ''}{vec('b')}|의 값을 구하세요.",
                 f"|pa+qb|²=({p}×{m})²+({q}×{n})²", fr(v), "벡터의 크기")
    v = rt(p * p * m * m + q * q * n * n)
    return P(f"드론이 동쪽으로 {p * m}km 날고, 이어서 {'북' if q > 0 else '남'}쪽으로 {abs(q) * n}km 날았습니다. 출발점에서 도착점까지의 변위의 크기는 몇 km일까요?",
             f"√({p * m}²+{abs(q) * n}²)", f"{fr(v)} km", "벡터의 크기")


def geo_5_5(r):
    while True:
        p, q = r.randint(1, 9), r.randint(1, 9)
        k = math.isqrt(p * q)
        if k * k == p * q:
            break
    ck(f"solve(x**2-{p * q},x)[1]", k)
    if r.random() < 0.5:
        return P(f"평행하지 않은 두 벡터 {vec('a')}, {vec('b')}에 대하여 {p if p > 1 else ''}{vec('a')}+k{vec('b')}와 k{vec('a')}+{q if q > 1 else ''}{vec('b')}가 평행할 때, 양수 k의 값은?",
                 f"{p}:x=x:{q} → x²={p * q}", f"{k}", "벡터의 평행", xdef="k를 x")
    ck(f"solve(x**2-{p * q},x)[0]*solve(x**2-{p * q},x)[1]", -p * q)
    return P(f"평행하지 않은 두 벡터 {vec('a')}, {vec('b')}에 대하여 {p if p > 1 else ''}{vec('a')}+k{vec('b')}와 k{vec('a')}+{q if q > 1 else ''}{vec('b')}가 평행하도록 하는 모든 실수 k의 곱은?",
             f"{p}:x=x:{q} → x²={p * q}", f"{-p * q}", "벡터의 평행", xdef="k를 x")


# ======================================================================
# Part 6 벡터의 성분
# ======================================================================
def arrow_svg(vs, lim=6):
    W = 90; c = W / 2; sc = (W / 2 - 6) / lim
    s = [f'<svg viewBox="0 0 {W} {W}" class="fig" style="width:26mm">',
         f'<line x1="3" y1="{c}" x2="{W-3}" y2="{c}" stroke="{CHAR}" stroke-width="0.5"/>',
         f'<line x1="{c}" y1="3" x2="{c}" y2="{W-3}" stroke="{CHAR}" stroke-width="0.5"/>',
         f'<defs><marker id="ah" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0,0 L5,2.5 L0,5 z" fill="{BLUE}"/></marker></defs>']
    for (x, y), L in vs:
        X2, Y2 = c + x * sc, c - y * sc
        s.append(f'<line x1="{c}" y1="{c}" x2="{X2:.1f}" y2="{Y2:.1f}" stroke="{BLUE}" stroke-width="1.2" marker-end="url(#ah)"/>')
        s.append(f'<text x="{X2 + 2:.1f}" y="{Y2 - 1:.1f}" font-size="6" fill="{DEEP}">{L}</text>')
    s.append("</svg>")
    return "".join(s)


def geo_6_1(r):
    a = (r.randint(-4, 4), r.randint(-4, 4)); b = (r.randint(-4, 4), r.randint(-4, 4))
    p, q = r.randint(1, 3), r.choice([-2, -1, 1, 2])
    w = (p * a[0] + q * b[0], p * a[1] + q * b[1])
    v = rt(w[0] ** 2 + w[1] ** 2)
    ck(f"sqrt(({p}*({a[0]})+({q})*({b[0]}))**2+({p}*({a[1]})+({q})*({b[1]}))**2)", v)
    return P(f"두 벡터 {vec('a')}={ptp(*a)}, {vec('b')}={ptp(*b)}에 대하여 |{p if p > 1 else ''}{vec('a')}{sg(q)[0]}{abs(q) if abs(q) > 1 else ''}{vec('b')}|의 값을 구하세요.",
             f"{lin([p, q], 'ab')}={ptp(*w)}", fr(v), "성분과 크기")


def geo_6_2(r):
    while True:
        k1, k2 = r.randint(1, 6), -r.randint(1, 6)
        rr = -(k1 + k2); N_ = -k1 * k2
        ds = [d for d in range(1, N_ + 1) if N_ % d == 0]
        p = r.choice(ds); q = N_ // p
        if rr != 0:
            break
    ck(f"[z for z in solve(x*(x+({rr}))-{N_},x) if z>0][0]", k1)
    return P(f"두 벡터 {vec('a')}=(k, {p}), {vec('b')}=({q}, k{sg(rr)})가 서로 평행할 때, 양수 k의 값을 구하세요.",
             f"x(x{sg(rr)})={p}×{q}", f"{k1}", "벡터의 평행", xdef="k를 x")


def geo_6_3(r):
    a, b, c = r.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (6, 8, 10)])
    m = r.randint(1, 3); sa, sb = r.choice([1, -1]), r.choice([1, -1])
    u = (Fraction(sa * a, c), Fraction(sb * b, c))
    ck(f"({sa * a * m})/sqrt({(a * m) ** 2 + (b * m) ** 2})", u[0])
    ck(f"({sb * b * m})/sqrt({(a * m) ** 2 + (b * m) ** 2})", u[1])
    return P(f"벡터 {vec('a')}=({sa * a * m}, {sb * b * m})와 방향이 같은 단위벡터를 성분으로 나타내세요.",
             f"|a|=√({a * m}²+{b * m}²)={c * m}, a/|a|", pt(*u), "단위벡터", arrow_svg([((sa * a / c * 5, sb * b / c * 5), "a")]))


def geo_6_4(r):
    F1 = (r.randint(-5, 5), r.randint(1, 6)); F2 = (r.randint(-6, 6), r.randint(-5, 5))
    F3 = (-(F1[0] + F2[0]), -(F1[1] + F2[1]))
    v = rt(F3[0] ** 2 + F3[1] ** 2)
    ck(f"sqrt(({F1[0]}+({F2[0]}))**2+({F1[1]}+({F2[1]}))**2)", v)
    who, obj = r.choice([("세 사람이 줄로 고리 하나를", "고리"), ("세 마리 강아지가 장난감 하나를", "장난감"), ("세 개의 밧줄이 상자 하나를", "상자")])
    return P(f"{who} 당기는데 {J(obj, '이가')} 움직이지 않습니다. 두 힘이 {vec('F₁')}={ptp(*F1)}, {vec('F₂')}={ptp(*F2)}일 때, 세 번째 힘의 크기는?",
             f"F₃=-(F₁+F₂)={ptp(*F3)}", fr(v), "힘의 평형", arrow_svg([(F1, "F₁"), (F2, "F₂")], 7))


def geo_6_5(r):
    while True:
        a = (r.randint(-3, 3), r.randint(-3, 3)); b = (r.randint(-3, 3), r.randint(-3, 3))
        if a[0] * b[1] - a[1] * b[0] != 0:
            break
    s, t = r.randint(-3, 4), r.randint(-3, 4)
    c = (s * a[0] + t * b[0], s * a[1] + t * b[1])
    ck(f"solve([{a[0]}*x+({b[0]})*y-({c[0]}),{a[1]}*x+({b[1]})*y-({c[1]})],[x,y])[x]+solve([{a[0]}*x+({b[0]})*y-({c[0]}),{a[1]}*x+({b[1]})*y-({c[1]})],[x,y])[y]", s + t)
    e1 = f"{lin([a[0], b[0]])}={c[0]}"
    e2 = f"{lin([a[1], b[1]])}={c[1]}"
    return P(f"세 벡터 {vec('a')}={ptp(*a)}, {vec('b')}={ptp(*b)}, {vec('c')}={ptp(*c)}에 대하여 {vec('c')}=s{vec('a')}+t{vec('b')}일 때, s+t의 값은?",
             f"{e1}, {e2}", f"{s + t}", "벡터의 분해", xdef="s를 x, t를 y")


# ======================================================================
# Part 7 벡터의 내적
# ======================================================================
def geo_7_1(r):
    F_ = (r.randint(1, 10), r.randint(-5, 8)); d = (r.randint(1, 10), r.randint(-3, 5))
    W = F_[0] * d[0] + F_[1] * d[1]
    ck(f"Matrix([{F_[0]},{F_[1]}]).dot(Matrix([{d[0]},{d[1]}]))", W)
    what = r.choice(["썰매를", "상자를", "쇼핑 카트를"])
    return P(f"힘 {vec('F')}={ptp(*F_)}(N)로 {what} 끌어 변위 {vec('s')}={ptp(*d)}(m)만큼 옮겼습니다. 이 힘이 한 일 W={vec('F')}·{vec('s')}는 몇 J일까요?",
             f"{F_[0]}×{S(d[0])}+{F_[1]}×{S(d[1])}", f"{W}J", "일과 내적")


def geo_7_2(r):
    p, q = r.randint(1, 6), r.randint(1, 6)
    th, cs = r.choice([(60, Fraction(1, 2)), (90, 0), (120, Fraction(-1, 2))])
    if r.random() < 0.5:
        n2 = p * p + q * q + 2 * p * q * cs; lab = "+"
    else:
        n2 = p * p + q * q - 2 * p * q * cs; lab = "-"
    w = rt(n2)
    ck(f"acos(({n2}-{p * p}-{q * q})/(({1 if lab == '+' else -1})*2*{p}*{q}))*180/pi", th)
    return P(f"|{vec('a')}|={p}, |{vec('b')}|={q}, |{vec('a')}{lab}{vec('b')}|={fr(w)}일 때, 두 벡터 {vec('a')}, {vec('b')}가 이루는 각의 크기를 구하세요.",
             f"{n2}={p * p}{lab}2a·b+{q * q} → cosθ={Fp(cs)}", f"{th}°", "내적과 각")


def geo_7_3(r):
    while True:
        p, q, s_ = r.randint(-4, 5), r.randint(1, 5), r.randint(-5, 6)
        if p + q != 0 and p != 0:
            break
    k = Fraction(p * s_, p + q)
    ck(f"solve({q}*x+({p})*(x-({s_})),x)[0]", k)
    return P(f"두 벡터 {vec('a')}=(k, {p}), {vec('b')}=({q}, k{sg(-s_) if s_ else ''})가 서로 수직일 때, k의 값을 구하세요.",
             f"{q}x+{S(p)}(x{sg(-s_) if s_ else ''})=0", fr(k), "벡터의 수직", xdef="k를 x")


def geo_7_4(r):
    while True:
        p, q, rr = r.randint(1, 6), r.randint(1, 6), r.randint(1, 8)
        if abs(p - q) < rr < p + q:
            break
    ab = Fraction(p * p + q * q - rr * rr, 2)
    n2 = 4 * p * p + q * q + 4 * ab
    v = rt(n2)
    ck(f"sqrt(4*{p * p}+{q * q}+4*({ab}))", v)
    return P(f"|{vec('a')}|={p}, |{vec('b')}|={q}, |{vec('a')}-{vec('b')}|={rr}일 때, |2{vec('a')}+{vec('b')}|의 값을 구하세요.",
             f"{rr * rr}={p * p}-2a·b+{q * q} → a·b={Fp(ab)}, |2a+b|²=4×{p * p}+4a·b+{q * q}", fr(v), "내적과 크기")


def geo_7_5(r):
    s = r.randint(1, 6)
    k = r.randint(0, 2)
    if k == 0:
        V = {"A": (X.of(0), X.of(0)), "B": (X.of(s), X.of(0)), "C": (X.of(Fraction(s, 2)), rt(3) * Fraction(s, 2))}
        name = f"한 변이 {s}인 정삼각형 ABC"
    elif k == 1:
        V = {"A": (X.of(0), X.of(0)), "B": (X.of(s), X.of(0)), "C": (X.of(s), X.of(s)), "D": (X.of(0), X.of(s))}
        name = f"한 변이 {s}인 정사각형 ABCD"
    else:
        V = {L: (X.of(s) * c, X.of(s) * d) for L, (c, d) in zip("ABCDEF", [(X.of(1), X.of(0)), (X.of(Fraction(1, 2)), H3G), (X.of(Fraction(-1, 2)), H3G),
                                                                       (X.of(-1), X.of(0)), (X.of(Fraction(-1, 2)), -H3G), (X.of(Fraction(1, 2)), -H3G)])}
        name = f"한 변이 {s}인 정육각형 ABCDEF"
    u = ["A", r.choice([L for L in V if L != "A"])]
    while True:
        w = r.sample(list(V), 2)
        if w != u:
            break
    uv = (V[u[1]][0] - V[u[0]][0], V[u[1]][1] - V[u[0]][1]); wv = (V[w[1]][0] - V[w[0]][0], V[w[1]][1] - V[w[0]][1])
    d = uv[0] * wv[0] + uv[1] * wv[1]
    ck(f"({uv[0].sym()})*({wv[0].sym()})+({uv[1].sym()})*({wv[1].sym()})", d)
    return P(f"{name}에서 {vec(u[0] + u[1])}·{vec(w[0] + w[1])}의 값을 구하세요.",
             "|a||b|cosθ 또는 좌표로 계산", fr(d), "도형과 내적")


H3G = rt(3) / 2


# ======================================================================
# Part 8 직선과 원의 벡터방정식
# ======================================================================
def geo_8_1(r):
    A = (r.randint(-4, 4), r.randint(-4, 4)); u = (r.choice([1, 2, 3, -1, -2]), r.randint(-4, 4))
    yi = A[1] - Fraction(u[1], u[0]) * A[0]
    ck(f"solve((0-({A[0]}))*({u[1]})-(y-({A[1]}))*({u[0]}),y)[0]", yi)
    return P(f"점 A{ptp(*A)}를 지나고 방향벡터가 {vec('u')}={ptp(*u)}인 직선의 y절편을 구하세요.",
             f"(x{sg(-A[0]) if A[0] else ''})/{S(u[0])}=(y{sg(-A[1]) if A[1] else ''})/{S(u[1])}" if u[1] else f"y={A[1]}", fr(yi), "직선의 벡터방정식")


def geo_8_2(r):
    A = (r.randint(-4, 4), r.randint(-4, 4)); n_ = (r.randint(-4, 4), r.choice([1, 2, 3, -1, -2, -3]))
    yi = Fraction(n_[0] * A[0] + n_[1] * A[1], n_[1])
    ck(f"solve({n_[0]}*(0-({A[0]}))+({n_[1]})*(y-({A[1]})),y)[0]", yi)
    return P(f"점 A{ptp(*A)}를 지나고 법선벡터가 {vec('n')}={ptp(*n_)}인 직선의 y절편을 구하세요.",
             f"{n_[0]}(x{sg(-A[0]) if A[0] else ''}){sg(n_[1])}(y{sg(-A[1]) if A[1] else ''})=0", fr(yi), "직선의 벡터방정식")


def geo_8_3(r):
    u = (r.randint(1, 4), r.randint(-3, 4))
    if r.random() < 0.5:
        v_ = (u[0] - u[1], u[0] + u[1]) if r.random() < 0.5 else (-u[1], u[0])
        ang = 45 if v_ == (u[0] - u[1], u[0] + u[1]) else 90
        ck(f"acos(Abs({u[0]}*({v_[0]})+({u[1]})*({v_[1]}))/sqrt(({u[0]}**2+({u[1]})**2)*(({v_[0]})**2+({v_[1]})**2)))*180/pi", ang)
        return P(f"방향벡터가 각각 {ptp(*u)}, {ptp(*v_)}인 두 직선이 이루는 각의 크기 θ(0°≤θ≤90°)를 구하세요.",
                 f"cosθ=|u·v|/(|u||v|)", f"{ang}°", "두 직선의 각")
    while True:
        v_ = (r.randint(-3, 4), r.randint(1, 4))
        dt = abs(u[0] * v_[0] + u[1] * v_[1])
        if dt and u[0] * v_[1] - u[1] * v_[0]:
            break
    N_ = (u[0] ** 2 + u[1] ** 2) * (v_[0] ** 2 + v_[1] ** 2)
    c = rt(N_) * Fraction(dt, N_)
    ck(f"Abs({u[0]}*({v_[0]})+({u[1]})*({v_[1]}))/sqrt({N_})", c)
    return P(f"방향벡터가 각각 {ptp(*u)}, {ptp(*v_)}인 두 직선이 이루는 예각의 크기를 θ라 할 때, cosθ의 값을 구하세요.",
             f"cosθ={dt}/√({u[0] ** 2 + u[1] ** 2}×{v_[0] ** 2 + v_[1] ** 2})", fr(c), "두 직선의 각")


def geo_8_4(r):
    A = (r.randint(-4, 3), r.randint(-4, 3)); B = (A[0] + r.randint(-5, 6), A[1] + r.randint(1, 6))
    d2 = (B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2
    if r.random() < 0.5:
        v = PI * Fraction(d2, 4)
        ck(f"pi*(({B[0]}-({A[0]}))**2+({B[1]}-({A[1]}))**2)/4", v)
        return P(f"두 점 A{ptp(*A)}, B{ptp(*B)}에 대하여 ({vec('p')}-{vec('a')})·({vec('p')}-{vec('b')})=0을 만족하는 점 P가 그리는 도형의 넓이는?",
                 f"AB를 지름으로 하는 원, 반지름² ={d2}/4", fr(v), "원의 벡터방정식")
    cx, cy = Fraction(A[0] + B[0], 2), Fraction(A[1] + B[1], 2)
    ck(f"({A[0]}+{B[0]})/2+({A[1]}+{B[1]})/2", cx + cy)
    return P(f"두 점 A{ptp(*A)}, B{ptp(*B)}에 대하여 ({vec('p')}-{vec('a')})·({vec('p')}-{vec('b')})=0이 나타내는 원의 중심을 (m, n)이라 할 때 m+n은?",
             "AB를 지름으로 하는 원 → 중심은 AB의 중점", fr(cx + cy), "원의 벡터방정식")


def geo_8_5(r):
    a, b = r.choice([(3, 4), (4, 3), (5, 12), (12, 5), (1, 1), (1, 2), (2, 1), (1, 3)])
    a, b = a * r.choice([1, -1]), b
    c = r.randint(-10, 10); x0, y0 = r.randint(-5, 5), r.randint(-5, 5)
    num = abs(a * x0 + b * y0 + c)
    while num == 0:
        c += 1; num = abs(a * x0 + b * y0 + c)
    v = rt(a * a + b * b) * Fraction(num, a * a + b * b)
    ck(f"Abs({a}*({x0})+{b}*({y0})+({c}))/sqrt({a * a + b * b})", v)
    what = r.choice(["로봇 청소기", "공", "드론의 그림자"])
    return P(f"{J(what, '이가')} 점 ({x0}, {y0})에 있습니다. 직선 모양의 벽 {lin([a, b, c])}=0까지의 최단 거리를 구하세요.",
             f"|{a}×{S(x0)}+{b}×{S(y0)}{sg(c)}|/√({S(a)}²+{b}²)", fr(v), "점과 직선 거리")


# ======================================================================
# Part 9 공간도형
# ======================================================================
def geo_9_1(r):
    th, cs = r.choice([(30, rt(3) / 2), (45, rt(2) / 2), (60, X.of(Fraction(1, 2)))])
    k = r.randint(0, 2)
    if k == 0:
        S_ = r.randint(2, 20) * 2
        v = cs * S_; what = f"넓이가 {S_}cm²인 삼각형 모양 판"
        ck(f"{S_}*cos(pi*{th}/180)", v)
    elif k == 1:
        s = r.randint(2, 10)
        v = cs * (s * s); what = f"한 변이 {s}cm인 정사각형 판"
        ck(f"{s * s}*cos(pi*{th}/180)", v)
    else:
        rr = r.randint(1, 6)
        v = cs * (rr * rr) * PI; what = f"반지름이 {rr}cm인 원판"
        ck(f"pi*{rr * rr}*cos(pi*{th}/180)", v)
    return P(f"{J(what, '을를')} 바닥과 {th}°를 이루도록 기울여 놓고 바로 위에서 빛을 비췄습니다. 바닥에 생긴 그림자(정사영)의 넓이는?",
             f"S'=S×cos{th}°", f"{fr(v)} cm²", "정사영의 넓이")


def geo_9_2(r):
    a, b = r.randint(2, 12), r.randint(2, 12)
    v = rt(a * a + b * b)
    ck(f"sqrt({a}**2+{b}**2)", v)
    what = r.choice(["깃대", "전봇대", "가로등"])
    return P(f"평평한 땅에 높이 {a}m인 {J(what, '이가')} 수직으로 서 있고, 그 밑에서 직선 도로까지 수직 거리는 {b}m입니다. {what} 꼭대기에서 도로까지의 거리는?",
             f"삼수선 정리: √({a}²+{b}²)", f"{fr(v)} m", "삼수선 정리")


SOLIDS = {
    "정육면체 ABCD-EFGH": ({"A": (0, 0, 0), "B": (2, 0, 0), "C": (2, 2, 0), "D": (0, 2, 0), "E": (0, 0, 2), "F": (2, 0, 2), "G": (2, 2, 2), "H": (0, 2, 2)},
                        ["AB", "BC", "CD", "DA", "EF", "FG", "GH", "HE", "AE", "BF", "CG", "DH"]),
    "삼각기둥 ABC-DEF": ({"A": (0, 0, 0), "B": (2, 0, 0), "C": (0, 2, 0), "D": (0, 0, 2), "E": (2, 0, 2), "F": (0, 2, 2)},
                     ["AB", "BC", "CA", "DE", "EF", "FD", "AD", "BE", "CF"]),
    "사각뿔 O-ABCD": ({"A": (0, 0, 0), "B": (2, 0, 0), "C": (2, 2, 0), "D": (0, 2, 0), "O": (1, 1, 2)},
                   ["AB", "BC", "CD", "DA", "OA", "OB", "OC", "OD"]),
}


def _rel(V, e, f):
    import itertools
    p, q = V[e[0]], V[e[1]]; s, t = V[f[0]], V[f[1]]
    u = [q[i] - p[i] for i in range(3)]; w = [t[i] - s[i] for i in range(3)]
    cr = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
    if cr == [0, 0, 0]:
        return "평행"
    d = [s[i] - p[i] for i in range(3)]
    if sum(d[i] * cr[i] for i in range(3)) == 0:
        return "만남"
    return "꼬인"


def geo_9_3(r):
    name = r.choice(list(SOLIDS)); V, E = SOLIDS[name]
    e = r.choice(E)
    kind = r.choice(["꼬인", "평행", "만남"] if name != "사각뿔 O-ABCD" else ["꼬인", "만남"])
    cnt = sum(1 for f in E if f != e and _rel(V, e, f) == kind)
    if kind == "평행" and cnt == 0:
        kind = "꼬인"; cnt = sum(1 for f in E if f != e and _rel(V, e, f) == kind)
    ck(f"{cnt}", cnt)
    word = {"꼬인": "꼬인 위치에 있는", "평행": "평행한", "만남": "한 점에서 만나는"}[kind]
    return P(f"{name}에서 모서리 {e}를 포함하는 직선과 {word} 모서리는 모두 몇 개일까요?",
             "평행·한 점에서 만남·꼬인 위치 나누어 세기", f"{cnt}개", "두 직선의 위치")


def cuboid_svg():
    return (f'<svg viewBox="0 0 90 70" class="fig" style="width:26mm">'
            f'<polygon points="10,25 55,25 55,65 10,65" fill="{LIGHT}" stroke="{DEEP}" stroke-width="0.9"/>'
            f'<polygon points="10,25 30,8 75,8 55,25" fill="{LIGHT}" stroke="{DEEP}" stroke-width="0.9"/>'
            f'<polygon points="55,25 75,8 75,48 55,65" fill="{LIGHT}" stroke="{DEEP}" stroke-width="0.9"/>'
            f'<line x1="10" y1="65" x2="75" y2="8" stroke="{RED}" stroke-width="1"/>'
            f'<text x="4" y="69" font-size="6">A</text><text x="77" y="8" font-size="6">G</text></svg>')


def geo_9_4(r):
    a, b, c, d = r.choice([(1, 2, 2, 3), (2, 1, 2, 3), (2, 3, 6, 7), (3, 2, 6, 7), (2, 6, 3, 7), (1, 4, 8, 9), (4, 4, 7, 9), (2, 6, 9, 11), (6, 6, 7, 11), (6, 2, 9, 11)])
    k = r.choice([1, 2])
    a, b, c, d = a * k, b * k, c * k, d * k
    if r.random() < 0.5:
        v = Fraction(c, d)
        ck(f"{c}/sqrt({a}**2+{b}**2+{c}**2)", v)
        return P(f"가로 {a}, 세로 {b}, 높이 {c}인 직육면체 ABCD-EFGH에서 대각선 AG와 밑면 ABCD가 이루는 각을 θ라 할 때, sinθ의 값은?",
                 f"AG=√({a}²+{b}²+{c}²)={d}, sinθ={c}/{d}", fr(v), "직선과 평면의 각", cuboid_svg())
    ck(f"sqrt({a}**2+{b}**2+{c}**2)", d)
    return P(f"가로 {a}m, 세로 {b}m, 높이 {c}m인 직육면체 모양 창고의 한 꼭짓점에서 가장 먼 꼭짓점까지 줄을 팽팽하게 걸었습니다. 줄의 길이는?",
             f"√({a}²+{b}²+{c}²)", f"{d}m", "직육면체 대각선", cuboid_svg())


def geo_9_5(r):
    th, cs = r.choice([(30, rt(3) / 2), (45, rt(2) / 2), (60, X.of(Fraction(1, 2)))])
    L = 2 * r.randint(1, 8)
    if r.random() < 0.5:
        v = cs * L
        ck(f"{L}*cos(pi*{th}/180)", v)
        what = r.choice(["막대", "사다리", "장대"])
        return P(f"길이 {L}m인 {J(what, '이가')} 바닥과 {th}°를 이루도록 비스듬히 놓여 있습니다. 바로 위에서 비춘 빛에 의한 그림자(정사영)의 길이는?",
                 f"{L}×cos{th}°", f"{fr(v)} m", "정사영의 길이")
    v = L * 2
    ck(f"{L}/cos(pi/3)", v)
    return P(f"평면과 60°를 이루는 선분 AB의 평면 위로의 정사영의 길이가 {L}일 때, 선분 AB의 길이를 구하세요.",
             f"AB×cos60°={L}", f"{v}", "정사영의 길이")


# ======================================================================
# Part 10 공간좌표
# ======================================================================
def geo_10_1(r):
    A = tuple(r.randint(-5, 5) for _ in range(3)); B = tuple(r.randint(-5, 5) for _ in range(3))
    while A == B:
        B = tuple(r.randint(-5, 5) for _ in range(3))
    d2 = sum((A[i] - B[i]) ** 2 for i in range(3))
    v = rt(d2)
    ck(f"sqrt({d2})", v)
    if r.random() < 0.5:
        A = (A[0], A[1], abs(A[2]) + 1); B = (B[0], B[1], abs(B[2]) + 1)
        d2 = sum((A[i] - B[i]) ** 2 for i in range(3)); v = rt(d2)
        ck(f"sqrt({d2})", v)
        return P(f"두 드론이 공간의 점 A{ptp(*A)}, B{ptp(*B)}에 떠 있습니다(단위 m). 두 드론 사이의 거리는?",
                 f"√(({B[0]}-{S(A[0])})²+({B[1]}-{S(A[1])})²+({B[2]}-{S(A[2])})²)", f"{fr(v)} m", "두 점 사이 거리")
    return P(f"좌표공간의 두 점 A{ptp(*A)}, B{ptp(*B)} 사이의 거리를 구하세요.",
             f"√(({B[0]}-{S(A[0])})²+({B[1]}-{S(A[1])})²+({B[2]}-{S(A[2])})²)", fr(v), "두 점 사이 거리")


def geo_10_2(r):
    m, n = r.randint(1, 4), r.randint(1, 4)
    A = tuple(r.randint(-5, 5) for _ in range(3))
    if r.random() < 0.6:
        B = tuple(A[i] + (m + n) * r.randint(-2, 2) for i in range(3))
        Pp = tuple(Fraction(m * B[i] + n * A[i], m + n) for i in range(3))
        ck(f"({m}*({B[0]})+{n}*({A[0]}))/({m}+{n})", Pp[0])
        return P(f"두 점 A{ptp(*A)}, B{ptp(*B)}에 대하여 선분 AB를 {m}:{J(n, '으로')} 내분하는 점의 좌표를 구하세요.",
                 f"(({m}×x₂+{n}×x₁)/{m + n}, …)", pt(*Pp), "내분점")
    while m == n:
        n = r.randint(1, 4)
    B = tuple(A[i] + (m - n) * r.randint(-2, 2) for i in range(3))
    Q = tuple(Fraction(m * B[i] - n * A[i], m - n) for i in range(3))
    ck(f"({m}*{B[1]}-{n}*({A[1]}))/({m}-{n})", Q[1])
    return P(f"두 점 A{ptp(*A)}, B{ptp(*B)}에 대하여 선분 AB를 {m}:{J(n, '으로')} 외분하는 점의 좌표를 구하세요.",
             f"(({m}×x₂-{n}×x₁)/({m}-{n}), …)", pt(*Q), "외분점")


def geo_10_3(r):
    c = tuple(r.randint(-4, 4) for _ in range(3)); R = r.randint(1, 7)
    d = sum(x * x for x in c) - R * R
    terms = ""
    for v_, ci in zip("xyz", c):
        if ci:
            terms += f"{sg(-2 * ci)}{v_}"
    e = f"x²+y²+z²{terms}{sg(d) if d else ''}=0"
    if r.random() < 0.5:
        ck(f"sqrt({sum(x * x for x in c)}-({d}))", R)
        return P(f"구 {e}의 반지름의 길이를 구하세요.", "완전제곱식으로 고치기", f"{R}", "구의 방정식")
    ck(f"{c[0]}+{c[1]}+{c[2]}", sum(c))
    return P(f"구 {e}의 중심의 좌표를 (a, b, c)라 할 때, a+b+c의 값은?", "완전제곱식으로 고치기", f"{sum(c)}", "구의 방정식")


def geo_10_4(r):
    c = (r.randint(-3, 3), r.randint(-3, 3), r.randint(-4, 4)); R = r.randint(abs(c[2]) + 1, abs(c[2]) + 5)
    pl, idx = r.choice([("xy평면", 2), ("yz평면", 0), ("zx평면", 1)])
    while abs(c[idx]) >= R:
        R += 1
    v = PI * (R * R - c[idx] ** 2)
    ck(f"pi*({R}**2-({c[idx]})**2)", v)
    cen = f"({xm(c[0])})²+({xm(c[1], 'y')})²+({xm(c[2], 'z')})²".replace("(x)", "x").replace("(y)", "y").replace("(z)", "z")
    return P(f"구 {cen}={J(R * R, '과와')} {pl}이 만나서 생기는 원의 넓이를 구하세요.",
             f"반지름²={R * R}-{c[idx] ** 2}", fr(v), "구와 평면")


def geo_10_5(r):
    Ps = [tuple(r.randint(-5, 6) for _ in range(3)) for _ in range(3)]
    G = tuple(Fraction(sum(p[i] for p in Ps), 3) for i in range(3))
    ck(f"({Ps[0][0]}+{Ps[1][0]}+{Ps[2][0]})/3", G[0])
    if r.random() < 0.5:
        return P(f"세 점 A{ptp(*Ps[0])}, B{ptp(*Ps[1])}, C{ptp(*Ps[2])}을 꼭짓점으로 하는 삼각형 ABC의 무게중심의 좌표를 구하세요.",
                 "((x₁+x₂+x₃)/3, (y₁+y₂+y₃)/3, (z₁+z₂+z₃)/3)", pt(*G), "무게중심")
    ck(f"({sum(sum(p) for p in Ps)})/3", sum(G))
    return P(f"세 지점 A{ptp(*Ps[0])}, B{ptp(*Ps[1])}, C{ptp(*Ps[2])}에 놓인 무게가 같은 세 공의 무게중심 G(a, b, c)에서 a+b+c는?",
             "G는 삼각형 ABC의 무게중심", fr(sum(G)), "무게중심")


def geo_10_6(r):
    a, b, c = r.randint(1, 6), r.randint(-5, 5), r.randint(1, 6)
    v = 2 * rt(a * a + c * c)
    ck(f"sqrt((2*{a})**2+(2*{c})**2)", v)
    return P(f"점 P({a}, {b}, {c})를 xy평면에 대하여 대칭이동한 점을 Q, yz평면에 대하여 대칭이동한 점을 R이라 할 때, 선분 QR의 길이는?",
             f"Q({a}, {b}, {-c}), R({-a}, {b}, {c})", fr(v), "대칭이동")


UNITS = [
    ("포물선", "포물선 위의 점은 초점까지 거리 = 준선까지 거리! y²=4px의 초점 (p, 0)", [geo_1_1, geo_1_2, geo_1_3, geo_1_4, geo_1_5]),
    ("타원", "두 초점까지 거리의 합 = 장축 2a, c²=a²-b²", [geo_2_1, geo_2_2, geo_2_3, geo_2_4, geo_2_5]),
    ("쌍곡선", "두 초점까지 거리의 차 = 주축 2a, c²=a²+b²", [geo_3_1, geo_3_2, geo_3_3, geo_3_4, geo_3_5]),
    ("이차곡선과 직선", "접점 (x₁, y₁)이면 x²→x₁x, y²→y₁y로 바꿔 접선!", [geo_4_1, geo_4_2, geo_4_3, geo_4_4, geo_4_5]),
    ("벡터의 연산", "화살표 이어 붙이기! 내분점은 (n·a+m·b)/(m+n)", [geo_5_1, geo_5_2, geo_5_3, geo_5_4, geo_5_5]),
    ("벡터의 성분", "성분끼리 더하고 빼기, 크기는 √(x²+y²)", [geo_6_1, geo_6_2, geo_6_3, geo_6_4, geo_6_5]),
    ("벡터의 내적", "a·b=|a||b|cosθ=x₁x₂+y₁y₂, 수직이면 0!", [geo_7_1, geo_7_2, geo_7_3, geo_7_4, geo_7_5]),
    ("직선과 원의 벡터방정식", "방향벡터는 직선 방향, 법선벡터는 직선에 수직!", [geo_8_1, geo_8_2, geo_8_3, geo_8_4, geo_8_5]),
    ("공간도형", "정사영 넓이 = 원래 넓이 × cosθ, 삼수선은 직각 두 번!", [geo_9_1, geo_9_2, geo_9_3, geo_9_4, geo_9_5]),
    ("공간좌표", "거리는 √(Δx²+Δy²+Δz²), 구는 중심과 반지름 찾기", [geo_10_1, geo_10_2, geo_10_3, geo_10_4, geo_10_5, geo_10_6]),
]
