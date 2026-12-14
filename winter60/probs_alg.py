# 고등 대수 문장제 템플릿 (2022 개정 '대수')
import math
from common import *


# ---------------- 공용 도우미 ----------------
def sup(x):
    return f"<sup>{x}</sup>"


def lg(b, x):
    """log_b x (HTML)"""
    return f"log<sub>{b}</sub>{x}"


def pj(x, y, p="을를"):
    """점 (x, y) + 조사 (y 읽는 소리 기준)"""
    w = J(y, p)
    return f"({x}, {y})" + w[len(str(y)):]


def fr(a, b=1):
    return F(Fraction(a, b), mixed=False)


def pif(q):
    """q×π 를 HTML로 (q: Fraction)"""
    q = Fraction(q)
    if q == 0:
        return "0"
    sg = "-" if q < 0 else ""
    q = abs(q)
    n, d = q.numerator, q.denominator
    top = ("" if n == 1 else str(n)) + "π"
    if d == 1:
        return sg + top
    return f'{sg}<span class="fr"><span>{top}</span><span>{d}</span></span>'


def pip(q):
    """q×π 평문"""
    q = Fraction(q)
    sg = "-" if q < 0 else ""
    q = abs(q)
    n, d = q.numerator, q.denominator
    top = ("" if n == 1 else str(n)) + "π"
    return sg + (top if d == 1 else f"{top}/{d}")


def surd(c, k):
    """c√k 간단히 → (계수 Fraction, 근호 안 k)"""
    c = Fraction(c)
    s = 2
    while s * s <= k:
        while k % (s * s) == 0:
            k //= s * s
            c *= s
        s += 1
    return c, k


def surd_s(c, k, html=True):
    c, k = surd(c, k)
    if k == 1:
        return (F(c, mixed=False) if html else Fp(c))
    if c == 1:
        return f"√{k}"
    return (F(c, mixed=False) if html else Fp(c)) + f"√{k}"


# sin 값: (유리수 계수, 근호 안)
SIN = {30: (Fraction(1, 2), 1), 45: (Fraction(1, 2), 2), 60: (Fraction(1, 2), 3), 90: (Fraction(1), 1),
       120: (Fraction(1, 2), 3), 135: (Fraction(1, 2), 2), 150: (Fraction(1, 2), 1)}


def sin6(j):
    """sin(jπ/6) 유리수일 때만 (아니면 None)"""
    j %= 12
    return {0: Fraction(0), 1: Fraction(1, 2), 3: Fraction(1), 5: Fraction(1, 2), 6: Fraction(0),
            7: Fraction(-1, 2), 9: Fraction(-1), 11: Fraction(-1, 2)}.get(j)


def cos6(j):
    return sin6(j + 3)


def curve_svg(f, xr, yr, xt=(), yt=(), pts=(), w=34):
    """간단한 곡선 그래프. f: float->float|None"""
    W, H = 130, 100
    xa, xb = xr
    ya, yb = yr
    X = lambda x: 14 + (x - xa) / (xb - xa) * 108
    Y = lambda y: 88 - (y - ya) / (yb - ya) * 78
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:{w}mm">']
    ox = X(0) if xa <= 0 <= xb else 14
    oy = Y(0) if ya <= 0 <= yb else 88
    s.append(f'<line x1="8" y1="{oy:.1f}" x2="126" y2="{oy:.1f}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<line x1="{ox:.1f}" y1="96" x2="{ox:.1f}" y2="4" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<text x="125" y="{oy-2:.1f}" font-size="6" text-anchor="end">x</text>')
    s.append(f'<text x="{ox+2:.1f}" y="8" font-size="6">y</text>')
    s.append(f'<text x="{ox-2:.1f}" y="{oy+7:.1f}" font-size="5.5" text-anchor="end">O</text>')
    for xv, lb in xt:
        s.append(f'<line x1="{X(xv):.1f}" y1="{oy-1.5:.1f}" x2="{X(xv):.1f}" y2="{oy+1.5:.1f}" stroke="{CHAR}" stroke-width="0.6"/>')
        s.append(f'<text x="{X(xv):.1f}" y="{oy+7.5:.1f}" font-size="5.5" text-anchor="middle">{lb}</text>')
    for yv, lb in yt:
        s.append(f'<line x1="{ox:.1f}" y1="{Y(yv):.1f}" x2="126" y2="{Y(yv):.1f}" stroke="#ccc" stroke-dasharray="2,1.5" stroke-width="0.5"/>')
        s.append(f'<text x="{ox-2:.1f}" y="{Y(yv)+2:.1f}" font-size="5.5" text-anchor="end">{lb}</text>')
    seg, path = [], []
    for i in range(161):
        x = xa + (xb - xa) * i / 160
        try:
            y = f(x)
        except (ValueError, ZeroDivisionError, OverflowError):
            y = None
        if y is None or not (ya - (yb - ya) * 0.05 <= y <= yb + (yb - ya) * 0.05):
            if len(seg) > 1:
                path.append(seg)
            seg = []
            continue
        seg.append(f"{X(x):.1f},{Y(y):.1f}")
    if len(seg) > 1:
        path.append(seg)
    for sg in path:
        s.append(f'<polyline points="{" ".join(sg)}" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
    for x, y, lb in pts:
        s.append(f'<line x1="{X(x):.1f}" y1="{Y(y):.1f}" x2="{X(x):.1f}" y2="{oy:.1f}" stroke="#999" stroke-dasharray="1.5,1.5" stroke-width="0.5"/>')
        s.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="1.8" fill="{RED}"/>')
        s.append(f'<text x="{X(x)+2.5:.1f}" y="{Y(y)-2.5:.1f}" font-size="5.5" fill="{RED}">{lb}</text>')
    s.append("</svg>")
    return "".join(s)


def tri_fig(a_lab="", b_lab="", c_lab="", A="", B="", C=""):
    """삼각형 ABC. a=BC, b=CA, c=AB 변 옆 글자, A/B/C 각 옆 글자"""
    W, H = 120, 78
    pA, pB, pC = (42, 10), (10, 64), (108, 64)
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:32mm">',
         f'<polygon points="{pA[0]},{pA[1]} {pB[0]},{pB[1]} {pC[0]},{pC[1]}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>',
         f'<text x="{pA[0]}" y="{pA[1]-2}" font-size="7.5" text-anchor="middle" font-weight="700">A</text>',
         f'<text x="{pB[0]-3}" y="{pB[1]+8}" font-size="7.5" font-weight="700">B</text>',
         f'<text x="{pC[0]-2}" y="{pC[1]+8}" font-size="7.5" font-weight="700">C</text>',
         f'<text x="59" y="74" font-size="7" text-anchor="middle" fill="{BLUE}">{a_lab}</text>',
         f'<text x="80" y="33" font-size="7" fill="{BLUE}">{b_lab}</text>',
         f'<text x="22" y="35" font-size="7" text-anchor="end" fill="{BLUE}">{c_lab}</text>',
         f'<text x="{pA[0]}" y="{pA[1]+13}" font-size="6.5" text-anchor="middle" fill="{RED}">{A}</text>',
         f'<text x="{pB[0]+12}" y="{pB[1]-3}" font-size="6.5" fill="{RED}">{B}</text>',
         f'<text x="{pC[0]-14}" y="{pC[1]-3}" font-size="6.5" text-anchor="end" fill="{RED}">{C}</text>',
         "</svg>"]
    return "".join(s)


# ---------- Part 1 지수 ----------
def alg1_1(r):
    k = r.choice([2, 3])
    t = r.choice([10, 15, 20, 30])
    n = r.randint(3, 6) if k == 2 else r.randint(2, 4)
    a = r.randint(2, 9) * r.choice([10, 100])
    st = r.choice([("어떤 세균은", "마리"), ("어떤 효모균은", "마리"), ("실험실의 미생물은", "마리")])
    if r.random() < 0.5:
        q = f"{st[0]} {t}분마다 {k}배로 늘어납니다. 처음에 {N(a)}{st[1]}였다면 {t*n}분 후에는 몇 {st[1]}가 될까요?"
    else:
        q = f"{st[0]} {t}분이 지날 때마다 수가 {k}배가 됩니다. 지금 {N(a)}{st[1]}일 때, {t*n}분 후의 수를 구하세요."
    return P(q, f"{a}×{k}^{n}", f"{N(a*k**n)}{st[1]}", "지수 증가")


def alg1_2(r):
    n = r.randint(2, 5)
    a = 2 ** n * r.randint(1, 9) * r.choice([1, 10])
    st = r.choice([("어떤 방사성 물질", "년", "g"), ("어떤 약의 성분이 몸속에서", "시간", "mg"),
                   ("실험실의 방사성 원소", "일", "g")])
    h = r.choice([2, 3, 5, 8]) if st[1] != "년" else r.choice([5, 10, 30, 50])
    q = f"{st[0]}의 양이 {h}{st[1]}마다 절반으로 줄어듭니다. 처음 양이 {N(a)}{st[2]}이었다면 {h*n}{st[1]} 후에 남은 양은 몇 {st[2]}일까요?"
    if st[1] == "시간":
        q = f"{st[0]} {h}시간마다 절반으로 줄어듭니다. 처음 {N(a)}mg이었다면 {h*n}시간 후에 남은 양은 몇 mg일까요?"
    return P(q, f"{a}×(1/2)^{n}", f"{N(a//2**n)}{st[2]}", "반감기")


def alg1_3(r):
    c = r.randint(0, 2)
    if c == 0:
        s = r.randint(2, 12)
        q = f"부피가 {N(s**3)}cm³인 정육면체 모양의 상자가 있습니다. 이 상자의 한 모서리의 길이는 몇 cm일까요?"
        return P(q, f"x³={s**3} → x=∛{s**3}", f"{s}cm", "세제곱근", xdef="모서리 x cm")
    if c == 1:
        k, n = r.choice([(2, 3), (2, 4), (2, 5), (3, 3), (3, 4), (4, 3), (5, 3)])
        st = r.choice(["회원 수", "매출", "구독자 수"])
        q = f"어느 가게의 {J(st, '이가')} 매년 같은 비율로 늘어 {n}년 만에 처음의 {k**n}배가 되었습니다. {J(st, '은는')} 1년에 몇 배씩 늘었을까요?"
        return P(q, f"x^{n}={k**n} → x=" + {3: "∛", 4: "∜", 5: "⁵√"}[n] + f"{k**n}", f"{k}배", "거듭제곱근", xdef="1년에 x배")
    n = r.choice([3, 4])
    s = r.randint(2, 5)
    v = s ** n * r.choice([1, -1]) if n == 3 else s ** n
    nm_ = "세제곱근" if n == 3 else "네제곱근"
    if n == 3:
        q = f"{v}의 {nm_} 중에서 실수인 것을 구하세요."
        return P(q, f"x³={v}", f"{s if v > 0 else -s}", "거듭제곱근")
    q = f"{v}의 {nm_} 중에서 실수인 것을 모두 구하세요."
    return P(q, f"x⁴={v} → x=±{s}", f"{s}, -{s}", "거듭제곱근")


def alg1_4(r):
    while True:
        a, b = r.randint(1, 6), r.randint(6, 12)
        if a + b >= 11:
            break
    st = r.choice([("사진", "장", "MB", "GB"), ("동영상", "개", "MB", "GB"), ("음악 파일", "곡", "KB", "MB")])
    q = (f"크기가 2{sup(a)} {st[2]}인 {st[0]} 2{sup(b)}{J(st[1], '을를')} 저장하려고 합니다. "
         f"1{st[3]}=2{sup(10)}{st[2]}일 때, 필요한 저장 공간은 몇 {st[3]}일까요?")
    return P(q, f"2^{a}×2^{b}÷2^10=2^{a+b-10}", f"{N(2**(a+b-10))}{st[3]}", "지수법칙")


def alg1_5(r):
    k, qd = r.choice([(2, 2), (3, 2), (2, 3), (3, 3)])
    base = k ** qd
    p = r.choice([x for x in range(1, 2 * qd) if x % qd])
    if r.random() < 0.5:
        mins = 60 * p // qd
        st = r.choice(["어떤 세균", "어떤 곰팡이", "실험용 미생물"])
        q = f"{st}의 수가 1시간마다 {base}배로 늘어납니다. 늘어나는 비율이 일정할 때, {mins}분 후에는 처음의 몇 배가 될까요?"
        tt = f"{p}/{qd}"
    else:
        mon = 12 * p // qd
        q = f"어떤 나무의 키는 1년마다 {base}배가 되는 비율로 자란다고 합니다. 일정한 비율로 자랄 때, {mon}개월 후에는 처음의 몇 배가 될까요?"
        tt = f"{p}/{qd}"
    return P(q, f"{base}^({tt})={k}^{p}", f"{k**p}배", "유리수 지수")


def alg1_6(r):
    if r.random() < 0.55:
        k = r.choice([2, 3])
        a = r.randint(2, 9) * 10
        n = r.randint(5, 7) if k == 2 else r.randint(4, 5)
        st = r.choice(["세균 수", "효모 수", "미생물 수"])
        fig = table_rows_html([["시간(시간)", 0, 1, 2, 3, n], [st + "(마리)", a, a * k, a * k * k, N(a * k ** 3), "?"]])
        q = f"표는 일정한 비율로 늘어나는 {st}를 조사한 것입니다. {n}시간 후의 {st}는 몇 마리일까요?"
        return P(q, f"{a}×{k}^{n}", f"{N(a*k**n)}마리", "표 읽기", fig)
    n = r.randint(4, 6)
    m = r.randint(1, 5)
    a = m * 2 ** n
    st, u = r.choice([("약 성분", "mg"), ("방사성 물질", "g")])
    fig = table_rows_html([["시간(시간)", 0, 1, 2, 3, n], [f"양({u})", N(a), N(a // 2), N(a // 4), N(a // 8), "?"]])
    q = f"표는 일정한 비율로 줄어드는 {st}의 양을 1시간마다 잰 것입니다. {n}시간 후의 {st}의 양을 구하세요."
    return P(q, f"{a}×(1/2)^{n}", f"{m}{u}", "표 읽기", fig)


# ---------- Part 2 로그 ----------
def alg2_1(r):
    c = r.randint(0, 2)
    if c == 0:
        k = r.choice([2, 3]); n = r.randint(5, 10) if k == 2 else r.randint(3, 6)
        q = f"세포 1개가 한 번 분열할 때마다 {k}개로 나누어집니다. 세포 1개가 {N(k**n)}개가 되려면 몇 번 분열해야 할까요?"
        return P(q, f"{k}^x={k**n} → x=log{k} {k**n}", f"{n}번", "로그의 뜻", xdef="분열 x번")
    if c == 1:
        n = r.randint(4, 10)
        T = Decimal("0.1") * 2 ** n
        q = f"두께가 0.1mm인 종이를 반으로 접을 때마다 두께가 2배가 됩니다. 두께가 {D(T)}mm가 되려면 몇 번 접어야 할까요?"
        return P(q, f"0.1×2^x={D(T)} → x=log2 {2**n}", f"{n}번", "로그의 뜻", xdef="접은 횟수 x")
    k = r.choice([2, 3, 5]); n = r.randint(2, 5) if k != 5 else r.randint(2, 4)
    q = f"{lg(k, N(k**n))}의 값과 {lg(k, '1')}의 값의 합을 구하세요."
    return P(q, f"log{k} {k**n}+log{k} 1={n}+0", f"{n}", "로그의 뜻")


def alg2_2(r):
    if r.random() < 0.6:
        while True:
            a = r.choice([2, 3, 5]); k = r.randint(1, 4); z = r.randint(2, 9)
            M = a ** k * z
            ds = [d for d in range(2, M) if M % d == 0 and d not in (z, M // z)
                  and all(d != a ** i for i in range(8)) and all(M // d != a ** i for i in range(8))]
            if ds:
                x = r.choice(ds); y = M // x
                break
        q = f"{lg(a, x)}+{lg(a, y)}-{lg(a, z)}의 값을 구하세요."
        return P(q, f"log{a}({x}×{y}÷{z})=log{a} {a**k}", f"{k}", "로그의 성질")
    a = r.choice([2, 3]); b = r.choice([x for x in (3, 5, 6, 7) if x != a]); k = r.randint(2, 5)
    q = f"{lg(a, b)}×{lg(b, N(a**k))}의 값을 구하세요."
    return P(q, f"(log{b}/log{a})×(log{a**k}/log{b})={k}", f"{k}", "밑 변환")


def alg2_3(r):
    while True:
        p, qq, s = r.randint(0, 3), r.randint(0, 2), r.randint(0, 1)
        c = r.randint(-1, 2)
        m = 2 ** p * 3 ** qq * 5 ** s
        if m > 1 and m % 10 and m <= 90:
            break
    v = Decimal(m) * Decimal(10) ** c
    L = p * Decimal("0.301") + qq * Decimal("0.477") + s * Decimal("0.699") + c
    q = f"log 2=0.301, log 3=0.477, log 5=0.699일 때, log {D(v)}의 값을 구하세요."
    parts = []
    if p: parts.append(f"{p}log2" if p > 1 else "log2")
    if qq: parts.append(f"{qq}log3" if qq > 1 else "log3")
    if s: parts.append("log5")
    eq = "+".join(parts) + (f"+{c}" if c > 0 else (f"{c}" if c < 0 else ""))
    return P(q, f"log {D(v)}={eq}", D(L), "상용로그")


def alg2_4(r):
    d = r.choice([1, 2, 3, 4])
    if d == 1:
        d = 2
    if d == 3:
        d = 4
    M2 = r.randint(3, 5) + r.choice([0, Decimal("0.5")])
    M1 = M2 + d
    ratio = 10 ** (3 * d // 2)
    if r.random() < 0.5:
        q = f"규모 M인 지진의 에너지 E는 log E=4.8+1.5M을 만족합니다. 규모 {D(M1)}인 지진의 에너지는 규모 {D(M2)}인 지진의 몇 배일까요?"
        return P(q, f"log E1-log E2=1.5×{d}={3*d//2}", f"{N(ratio)}배", "지진 규모")
    q = f"규모 M인 지진의 에너지 E는 log E=4.8+1.5M을 만족합니다. 에너지가 규모 {D(M2)}인 지진의 {N(ratio)}배인 지진의 규모를 구하세요."
    return P(q, f"1.5(x-{D(M2)})={3*d//2}", D(M1), "지진 규모", xdef="규모 x")


def alg2_5(r):
    c = r.randint(0, 2)
    if c == 0:
        a = r.randint(2, 6); b = a + r.randint(1, 4)
        st = r.choice([("레몬즙", "우유"), ("식초", "수돗물"), ("탄산음료", "빗물")])
        q = f"수소 이온 농도가 x일 때 pH=-log x입니다. pH가 {a}인 {st[0]}의 수소 이온 농도는 pH가 {b}인 {st[1]}의 몇 배일까요?"
        return P(q, f"10^(-{a})÷10^(-{b})=10^{b-a}", f"{N(10**(b-a))}배", "pH")
    m = r.choice([2, 3])
    k = r.randint(3, 9)
    lv = {2: Decimal("0.301"), 3: Decimal("0.477")}[m]
    st = r.choice(["어떤 용액", "빗물", "호수의 물"])
    q = f"수소 이온 농도가 x일 때 pH=-log x입니다. {st}의 수소 이온 농도가 {m}×10{sup('-'+str(k))}일 때, pH를 구하세요. (log {m}={lv})"
    return P(q, f"pH=-(log{m}-{k})={k}-{lv}", D(k - lv), "pH")


def alg2_6(r):
    c = r.randint(0, 2)
    if c == 0:
        k = r.randint(1, 4)
        st = r.choice(["도서관", "교실", "공사장"])
        q = f"소리의 세기가 I배가 되면 소리의 크기는 10 log I(dB)만큼 커집니다. {st} 소리의 세기가 {N(10**k)}배가 되면 소리의 크기는 몇 dB 커질까요?"
        return P(q, f"10×log {10**k}=10×{k}", f"{10*k}dB", "소리(dB)")
    if c == 1:
        m = r.randint(1, 4)
        q = f"소리의 세기가 I배가 되면 소리의 크기는 10 log I(dB)만큼 커집니다. 같은 스피커를 1대에서 {2**m}대로 늘리면 몇 dB 커질까요? (log 2=0.301)"
        return P(q, f"10×log {2**m}=10×{m}×0.301", f"{D(Decimal('3.01')*m)}dB", "소리(dB)")
    a = r.randint(4, 9) * 10; d = r.randint(1, 3) * 10
    q = f"소리의 세기가 I배가 되면 소리의 크기는 10 log I(dB)만큼 커집니다. {a+d}dB인 소리의 세기는 {a}dB인 소리의 세기의 몇 배일까요?"
    return P(q, f"10 log I={d} → I=10^{d//10}", f"{N(10**(d//10))}배", "소리(dB)")


def alg2_7(r):
    while True:
        k = r.choice([2, 3])
        n = r.randint(15, 60)
        lv = {2: Decimal("0.301"), 3: Decimal("0.477")}[k]
        v = n * lv
        dig = int(v) + 1
        if dig == len(str(k ** n)) and Decimal("0.03") < v - int(v) < Decimal("0.97"):
            break
    if r.random() < 0.5:
        q = f"log {k}={lv}일 때, {k}{sup(n)}은 몇 자리 자연수일까요?"
    else:
        q = f"세균 1마리가 1시간마다 {k}배가 됩니다. {n}시간 후 세균 수는 몇 자리 수일까요? (log {k}={lv})"
    return P(q, f"log {k}^{n}={n}×{lv}={D(v)}", f"{dig}자리", "자릿수")


# ---------- Part 3 지수함수 ----------
def alg3_1(r):
    if r.random() < 0.6:
        a, b = r.randint(2, 5), r.choice([2, 3])
        n = r.randint(3, 5) if b == 2 else r.randint(3, 4)
        st = r.choice(["x주 후 어떤 식물의 잎의 수 y", "x시간 후 세균 수 y(만 마리)", "x일 후 어떤 영상의 조회 수 y(천 회)"])
        f = lambda x: a * b ** x
        fig = curve_svg(f, (-0.6, 2.4), (-0.5, a * b * b * 1.05), pts=[(0, a, f"(0, {a})"), (1, a * b, f"(1, {a*b})")])
        q = f"그래프는 {st} 사이의 관계 y=a×b{sup('x')}를 나타낸 것입니다. x=0, 1일 때의 점이 그림과 같을 때, x={n}일 때 y의 값은?"
        return P(q, f"a={a}, b={b} → y={a}×{b}^{n}", f"{N(a*b**n)}", "지수함수 그래프", fig)
    m = r.randint(3, 5); c = r.randint(1, 3); a = c * 2 ** m
    n = r.randint(2, m)
    f = lambda x: a * 0.5 ** x
    fig = curve_svg(f, (-0.6, 3.4), (-0.5 * a / 8, a * 1.15), pts=[(0, a, f"(0, {a})"), (1, a / 2, f"(1, {a//2})")])
    q = f"그래프는 x시간 후 약 성분의 양 y(mg)의 관계 y=a×b{sup('x')}를 나타낸 것입니다. 그림을 보고 {n}시간 후의 약 성분의 양을 구하세요."
    return P(q, f"a={a}, b=1/2 → y={a}×(1/2)^{n}", f"{a//2**n}mg", "지수함수 그래프", fig)


def alg3_2(r):
    k = r.choice([2, 3, "1/2", "1/3"])
    kv = {2: 2, 3: 3, "1/2": Fraction(1, 2), "1/3": Fraction(1, 3)}[k]
    p, qv = r.randint(-2, 3), r.randint(-5, 5)
    m = r.randint(2, 4) if k in (2, "1/2") else r.randint(2, 3)
    if kv > 1:
        x1, x2 = p, p + m
    else:
        x1, x2 = p - m, p
    lo_s = r.randint(0, 1)
    x1 += lo_s if kv > 1 else 0
    x2 -= 0 if kv > 1 else lo_s
    f = lambda x: Fraction(kv) ** (x - p) + qv
    vals = [f(x1), f(x2)]
    mx, mn = max(vals), min(vals)
    base = f"({k})" if isinstance(k, str) else str(k)
    expo = f"x-{p}" if p > 0 else (f"x+{-p}" if p < 0 else "x")
    qs = f"{qv:+d}" if qv else ""
    fn = f"y={base}{sup(expo)}{qs}"
    c = r.randint(0, 2)
    ask, ans = [("최댓값", mx), ("최솟값", mn), ("최댓값과 최솟값의 합", mx + mn)][c]
    q = f"{x1}≤x≤{x2}에서 함수 {fn}의 {ask}을 구하세요."
    return P(q, f"밑 {k} → {'증가' if kv > 1 else '감소'}함수, x={x1}, x={x2} 대입", F(ans, mixed=False), "최대·최소")


def alg3_3(r):
    k = r.choice([2, 3]); m, n = r.randint(-3, 4), r.randint(-5, 6)
    j = r.randint(1, 4) if k == 2 else r.randint(1, 3)
    a = m + j
    b = k ** j + n
    ms = f"x축의 방향으로 {m}만큼, y축의 방향으로 {n}만큼"
    if r.random() < 0.5:
        q = f"함수 y={k}{sup('x')}의 그래프를 {ms} 평행이동한 그래프가 점 ({a}, t)를 지날 때, t의 값을 구하세요."
        return P(q, f"t={k}^({a}-({m}))+({n})", f"{b}", "평행이동")
    q = f"함수 y={k}{sup('x')}의 그래프를 x축의 방향으로 {m}만큼, y축의 방향으로 t만큼 평행이동한 그래프가 점 {pj(a, b)} 지날 때, t의 값은?"
    return P(q, f"{b}={k**j}+t", f"{n}", "평행이동")


def alg3_4(r):
    k = r.choice([2, 3])
    while True:
        es = [Fraction(r.randint(1, 9), r.choice([2, 3, 4])) for _ in range(3)]
        if len(set(es)) == 3:
            break
    forms = []
    for e, pw in zip(es, r.sample([1, 2, 3], 3)):
        f = e / pw
        base = k ** pw
        forms.append((e, f"{base}{sup(Fp(f))}"))
    big = max(forms)[1]
    small = min(forms)[1]
    ask = r.choice(["가장 큰 수", "가장 작은 수"])
    q = f"세 수 {', '.join(x[1] for x in forms)} 중에서 {ask}를 구하세요."
    eq = ", ".join(f"{k}^({Fp(x[0])})" for x in forms)
    return P(q, f"밑을 {J(k, '으로')} → {eq}", big if ask == "가장 큰 수" else small, "대소 비교")


def alg3_5(r):
    c = r.randint(0, 2)
    n = r.randint(2, 4)
    if c == 0:
        m = r.randint(1, 4)
        a = m * 5 ** n
        st = r.choice(["자동차", "노트북", "전동 킥보드"])
        q = f"{st}의 중고 가격은 해마다 20%씩 내려갑니다. 지금 {N(a)}만 원인 {st}의 {n}년 후 중고 가격은 몇 만 원일까요?"
        return P(q, f"{a}×0.8^{n}", f"{N(m*4**n)}만 원", "지수 감소")
    if c == 1:
        m = r.randint(1, 9)
        a = m * 10 ** n
        q = f"호수의 오염 물질을 정화하면 1년마다 오염 물질의 10%가 없어집니다. 지금 오염 물질이 {N(a)}kg이면 {n}년 후에는 몇 kg이 남을까요?"
        return P(q, f"{a}×0.9^{n}", f"{N(m*9**n)}kg", "지수 감소")
    m = r.randint(1, 5)
    a = m * 4 ** n
    q = f"빛이 특수 유리판 한 장을 지날 때마다 밝기가 처음의 3/4이 됩니다. 밝기가 {N(a)}인 빛이 유리판 {n}장을 지난 후의 밝기는?"
    return P(q, f"{a}×(3/4)^{n}", f"{N(m*3**n)}", "지수 감소")


def alg3_6(r):
    a = r.randint(1, 5) * r.choice([1, -1]); b = r.randint(-6, 6)
    c, d = a + b, 2 * a + b
    f = lambda x: a * 2 ** x + b
    lo, hi = min(b, c, d, 0) - 1, max(b, c, d, 0) + 1
    fig = curve_svg(f, (-3, 1.8), (lo, hi), pts=[(0, c, f"(0, {c})"), (1, d, f"(1, {d})")])
    ask = r.choice(["점근선", "ab"])
    if ask == "점근선":
        q = f"함수 y=a×2{sup('x')}+b의 그래프가 그림과 같이 두 점 (0, {c}), {pj(1, d)} 지납니다. 이 그래프의 점근선의 방정식을 구하세요."
        ans = f"y={b}"
    else:
        q = f"함수 y=a×2{sup('x')}+b의 그래프가 그림과 같이 두 점 (0, {c}), {pj(1, d)} 지날 때, 상수 a, b의 곱 ab의 값을 구하세요."
        ans = f"{a*b}"
    return P(q, f"x+y={c}, 2x+y={d}", ans, "점근선", fig, xdef="a를 x, b를 y")


# ---------- Part 4 로그함수 ----------
def alg4_1(r):
    k = r.choice([2, 3]); p, qv = r.randint(-3, 4), r.randint(-4, 4)
    m = r.randint(1, 5) if k == 2 else r.randint(1, 3)
    x = p + k ** m; y = m + qv
    xin = f"x-{p}" if p > 0 else (f"x+{-p}" if p < 0 else "x")
    fn = f"y={lg(k, '(' + xin + ')')}" + (f"{qv:+d}" if qv else "")
    if r.random() < 0.5:
        q = f"함수 {fn}의 그래프가 점 ({x}, t)를 지날 때, t의 값을 구하세요."
        return P(q, f"t=log{k} {k**m}+({qv})", f"{y}", "로그함수 값")
    q = f"함수 {fn}의 그래프가 점 {pj('t', y)} 지날 때, t의 값을 구하세요."
    return P(q, f"log{k}(t-({p}))={m} → t-({p})={k**m}", f"{x}", "로그함수 값")


def alg4_2(r):
    k = r.choice([2, 3, "1/2"])
    kv = {2: 2, 3: 3, "1/2": 2}[k]
    p = r.randint(-2, 3)
    s = r.randint(0, 2); t = s + r.randint(1, 3)
    x1, x2 = p + kv ** s, p + kv ** t
    qv = r.randint(-3, 4)
    if k == "1/2":
        vals = (-s + qv, -t + qv)
    else:
        vals = (s + qv, t + qv)
    mx, mn = max(vals), min(vals)
    xin = f"x-{p}" if p > 0 else (f"x+{-p}" if p < 0 else "x")
    fn = f"y={lg(k, '(' + xin + ')')}" + (f"{qv:+d}" if qv else "")
    c = r.randint(0, 2)
    ask, ans = [("최댓값", mx), ("최솟값", mn), ("최댓값과 최솟값의 합", mx + mn)][c]
    q = f"{x1}≤x≤{x2}에서 함수 {fn}의 {ask}을 구하세요."
    return P(q, f"밑 {k} → {'감소' if k == '1/2' else '증가'}함수, x={x1}, x={x2} 대입", f"{ans}", "최대·최소")


def alg4_3(r):
    k = r.choice([2, 3]); qv = r.randint(-3, 4)
    m = r.randint(1, 4) if k == 2 else r.randint(1, 3)
    a = m + qv
    b = k ** m
    fn = f"y={lg(k, 'x')}" + (f"{qv:+d}" if qv else "")
    if r.random() < 0.5:
        q = f"함수 {fn}의 역함수의 그래프가 점 ({a}, t)를 지날 때, t의 값을 구하세요."
        return P(q, f"(t, {a})가 원래 그래프 위 → {a}=log{k} t+({qv})", f"{b}", "역함수")
    q = f"함수 {fn}의 그래프와 직선 y=x에 대하여 대칭인 그래프가 점 ({a}, t)를 지날 때, t의 값은?"
    return P(q, f"y={k}^(x-({qv})) → t={k}^{m}", f"{b}", "역함수")


def alg4_4(r):
    c = r.randint(0, 2)
    pre = "두 별의 등급이 m₁, m₂, 밝기가 L₁, L₂일 때 m₁-m₂=-2.5 log(L₁/L₂)입니다."
    j = r.randint(1, 3)
    if c == 0:
        q = f"{pre} 별 A가 별 B보다 {N(100**j)}배 밝을 때, 두 별의 등급 차는?"
        return P(q, f"-2.5×log {100**j}=-2.5×{2*j}", f"{5*j}등급", "별의 등급")
    if c == 1:
        m2 = r.randint(3, 6) + 5 * j; m1 = m2 - 5 * j
        q = f"{pre} {m1}등급인 별은 {m2}등급인 별보다 몇 배 밝을까요?"
        return P(q, f"{m1}-{m2}=-2.5 log x → log x={2*j}", f"{N(100**j)}배", "별의 등급", xdef="밝기 비 x")
    j = r.randint(1, 4)
    q = f"{pre} 별 A가 별 B보다 {N(10**j)}배 밝을 때, 두 별의 등급 차는?"
    return P(q, f"-2.5×log {10**j}=-2.5×{j}", f"{D(Decimal('2.5')*j)}등급", "별의 등급")


def alg4_5(r):
    a = r.choice([2, 3]); p = r.randint(0, 3)
    m = r.randint(2, 4) if a == 2 else r.randint(2, 3)
    f = lambda x: math.log(x - p, a) if x > p else None
    X2 = p + a
    fig = curve_svg(f, (-0.6, p + a * a + 0.5), (-2.2, 2.6), pts=[(p + 1, 0, f"({p+1}, 0)"), (X2, 1, f"({X2}, 1)")])
    xin = f"x-{p}" if p else "x"
    q = f"그림은 함수 y={lg('a', '(' + xin + ')') if p else lg('a', 'x')}의 그래프입니다. 그래프가 두 점 ({p+1}, 0), ({X2}, 1)을 지날 때, x={p + a**m}에서 y의 값은?"
    return P(q, f"log a {a}=1 → a={a}, y=log{a} {a**m}", f"{m}", "로그함수 그래프", fig)


def alg4_6(r):
    c = r.randint(0, 2)
    pre = "소리가 나는 곳에서 거리가 d배가 되면 소리의 크기는 20 log d(dB)만큼 작아집니다."
    if c == 0:
        k = r.randint(1, 2); L = r.randint(8, 12) * 10
        st = r.choice(["공사장", "공연장 스피커", "비행장"])
        q = f"{pre} {st}에서 1m 떨어진 곳의 소리가 {L}dB일 때, {N(10**k)}m 떨어진 곳의 소리는 몇 dB일까요?"
        return P(q, f"{L}-20×log {10**k}", f"{L-20*k}dB", "소리 감쇠")
    if c == 1:
        m = r.randint(1, 3)
        q = f"{pre} 소리 나는 곳에서의 거리가 {2**m}배가 되면 소리의 크기는 몇 dB 작아질까요? (log 2=0.301)"
        return P(q, f"20×log {2**m}=20×{m}×0.301", f"{D(Decimal('6.02')*m)}dB", "소리 감쇠")
    k = r.randint(1, 3)
    q = f"{pre} 소리의 크기가 {20*k}dB 작아지려면 거리가 처음의 몇 배가 되어야 할까요?"
    return P(q, f"20 log d={20*k} → d=10^{k}", f"{N(10**k)}배", "소리 감쇠")


# ---------- Part 5 지수·로그 방정식과 부등식 ----------
def alg5_1(r):
    if r.random() < 0.5:
        k = r.choice([2, 3]); h = r.choice([10, 15, 20, 30]); m = r.randint(3, 7) if k == 2 else r.randint(2, 4)
        a = r.randint(1, 9) * 100
        st = r.choice(["세균", "녹조 세포", "효모"])
        q = f"어떤 {st}의 수는 {h}분마다 {k}배가 됩니다. 처음 {N(a)}마리가 {N(a*k**m)}마리가 되는 것은 몇 분 후일까요?"
        return P(q, f"{a}×{k}^x={a*k**m} → x={m}, {h}×{m}", f"{h*m}분 후", "지수방정식", xdef=f"{h}분이 x번")
    h = r.choice([5, 10, 20, 30]); m = r.randint(2, 6)
    q = f"어떤 방사성 물질은 {h}년마다 양이 절반이 됩니다. 남은 양이 처음 양의 1/{2**m}이 되는 것은 몇 년 후일까요?"
    return P(q, f"(1/2)^x=1/{2**m} → x={m}, {h}×{m}", f"{h*m}년 후", "지수방정식", xdef="반감기 x번")


def alg5_2(r):
    if r.random() < 0.5:
        while True:
            k = r.choice([2, 3]); a = r.randint(1, 9) * 10; b = r.randint(10, 300) * 100
            n = 0
            while a * k ** n < b:
                n += 1
            if 3 <= n <= 10 and a * k ** (n - 1) < b:
                break
        if r.random() < 0.5:
            q = f"세균이 1시간마다 {k}배로 늘어납니다. 지금 {N(a)}마리일 때, 처음으로 {N(b)}마리 이상이 되는 것은 최소 몇 시간 후일까요?"
            return P(q, f"{a}×{k}^x≥{b}", f"{n}시간 후", "지수부등식", xdef="x시간 후")
        q = f"어떤 동영상의 조회 수가 하루마다 {k}배로 늘어납니다. 지금 {N(a)}회일 때, 처음으로 {N(b)}회 이상이 되는 것은 최소 며칠 후일까요?"
        return P(q, f"{a}×{k}^x≥{b}", f"{n}일 후", "지수부등식", xdef="x일 후")
    while True:
        a = r.randint(2, 20) * 50; b = r.randint(1, 40) * 2
        n = 0
        while Fraction(a, 2 ** n) > b:
            n += 1
        if 3 <= n <= 9 and b * 2 ** n != a:
            break
    q = f"몸속의 약 성분이 1시간마다 절반으로 줄어듭니다. 처음 {N(a)}mg이었을 때, 처음으로 {b}mg 이하가 되는 것은 최소 몇 시간 후일까요?"
    return P(q, f"{a}×(1/2)^x≤{b}", f"{n}시간 후", "지수부등식", xdef="x시간 후")


L2, L3 = Decimal("0.3010"), Decimal("0.4771")
RATES = [("12", 2 * L2 + L3 - 1, Fraction(6, 5), "20% 늘어", "1.2"),
         ("15", L3 - L2, Fraction(3, 2), "50% 늘어", "1.5"),
         ("8", 3 * L2 - 1, Fraction(4, 5), "20% 줄어", "0.8"),
         ("9", 2 * L3 - 1, Fraction(9, 10), "10% 줄어", "0.9"),
         ("6", L2 + L3 - 1, Fraction(3, 5), "40% 줄어", "0.6")]


def alg5_3(r):
    while True:
        _, lr, fr_, txt, dv = r.choice(RATES)
        if fr_ > 1:
            tgt = r.choice([(2, L2), (3, L3), (4, 2 * L2), (6, L2 + L3), (9, 2 * L3), (10, Decimal(1))])
            need = tgt[1] / lr
            ex = next(n for n in range(1, 200) if fr_ ** n >= tgt[0])
            tw = f"처음의 {tgt[0]}배 이상"
            sym = "≥"
        else:
            tgt = r.choice([(2, L2), (3, L3), (4, 2 * L2), (10, Decimal(1))])
            need = -tgt[1] / lr
            ex = next(n for n in range(1, 200) if fr_ ** n <= Fraction(1, tgt[0]))
            tw = f"처음의 1/{tgt[0]} 이하"
            sym = "≤"
        n = int(need) + (0 if need == int(need) else 1)
        if n == ex and 2 <= n <= 25:
            break
    st = r.choice(["어느 도시의 인구", "어느 회사의 매출", "어떤 저수지의 물고기 수"] if fr_ > 1
                  else ["어떤 물질의 양", "어느 마을의 인구", "물속 빛의 세기"])
    fig = table_rows_html([["log 2", "0.3010"], ["log 3", "0.4771"]])
    q = f"{J(st, '이가')} 해마다 {txt}듭니다. {tw}가 되는 것은 최소 몇 년 후일까요? (표의 값 이용)"
    if txt.endswith("늘어"):
        q = q.replace("늘어듭니다", "늘어납니다")
    return P(q, f"{dv}^n{sym}{tgt[0] if fr_ > 1 else '1/' + str(tgt[0])} → n≥{D(need.quantize(Decimal('0.01')))}",
             f"{n}년 후", "로그 활용", fig, xdef="n년 후")


def alg5_4(r):
    a = r.choice([2, 3])
    while True:
        i = r.randint(1, 5 if a == 2 else 3); j = r.randint(0, i - 1)
        x, y = a ** i, a ** j
        if x != y:
            break
    d = x - y
    k = i + j
    if r.random() < 0.5:
        q = f"방정식 {lg(a, 'x')}+{lg(a, '(x-' + str(d) + ')')}={k}의 해를 구하세요."
    else:
        q = f"가로가 세로보다 {d}m 긴 직사각형 모양의 땅에서 (가로)=x m일 때, {lg(a, 'x')}+{lg(a, '(x-' + str(d) + ')')}={k}입니다. 가로의 길이를 구하세요."
    return P(q, f"x(x-{d})={a**k}", f"x={x}" if "방정식" in q else f"{x}m", "로그방정식", xdef="x>" + str(d))


def alg5_5(r):
    c = r.random() < 0.5
    if c:
        j = r.randint(0, 3)
        H = 10 ** j
        need = Decimal(j + 4) / Decimal("0.301")
        n = int(need) + 1
        assert 2 ** n >= 10 ** (j + 4) > 2 ** (n - 1)
        q = f"두께가 0.1mm인 종이를 반으로 계속 접을 때, 두께가 처음으로 {N(H)}m 이상이 되려면 최소 몇 번 접어야 할까요? (log 2=0.301)"
        return P(q, f"0.1×2^n≥{N(H*1000)} → 2^n≥10^{j+4} → n≥{j+4}/0.301", f"{n}번", "로그 활용", xdef="n번 접기")
    k = r.randint(3, 8)
    need = Decimal(k) / Decimal("0.301")
    n = int(need) + 1
    assert 2 ** n >= 10 ** k > 2 ** (n - 1)
    st = r.choice(["소문을 들은 사람 수", "컴퓨터 바이러스에 감염된 파일 수"])
    q = f"{st}가 1시간마다 2배가 됩니다. 처음 1에서 시작하여 {N(10**k)} 이상이 되는 것은 최소 몇 시간 후일까요? (log 2=0.301)"
    return P(q, f"2^n≥10^{k} → n≥{k}/0.301", f"{n}시간 후", "로그 활용", xdef="n시간 후")


def alg5_6(r):
    k = r.choice([2, 3])
    while True:
        i, j = r.randint(0, 4), r.randint(0, 4)
        if i < j:
            break
    p, q_ = k ** i, k ** j
    s, m = p + q_, p * q_
    pre = f"{k}{sup('2x')}-{s}×{k}{sup('x')}+{m}=0"
    q = f"방정식 {pre}의 모든 실근의 합을 구하세요. ({k}{sup('x')}=t로 놓아 보세요.)"
    return P(q, f"t²-{s}t+{m}=0", f"{i+j}", "지수방정식", xdef=f"{k}^x=t")


def alg5_7(r):
    c = r.randint(0, 2)
    if c == 0:
        k = r.choice([2, 3]); a, b = r.randint(1, 3), r.randint(4, 7) if k == 2 else r.randint(4, 5)
        q = f"부등식 {k**a}≤{k}{sup('x')}≤{N(k**b)}을 만족하는 정수 x의 개수를 구하세요."
        return P(q, f"{a}≤x≤{b}", f"{b-a+1}개", "지수부등식")
    if c == 1:
        k = r.randint(3, 8)
        q = f"부등식 (1/2){sup('x')}>1/{2**k}을 만족하는 자연수 x의 개수를 구하세요."
        return P(q, f"x<{k}", f"{k-1}개", "지수부등식")
    a = r.choice([2, 3]); m = r.randint(2, 4) if a == 2 else r.randint(1, 3); p = r.randint(0, 4)
    q = f"부등식 {lg(a, '(x-' + str(p) + ')') if p else lg(a, 'x')}<{m}을 만족하는 정수 x의 개수를 구하세요."
    return P(q, f"{p}<x<{p + a**m}", f"{a**m-1}개", "로그부등식")


# ---------- Part 6 삼각함수의 뜻 ----------
def alg6_1(r):
    c = r.randint(0, 2)
    if c == 0:
        m = r.choice([5, 10, 15, 20, 25, 40, 45, 50])
        q = f"시계의 분침이 {m}분 동안 회전한 각의 크기를 호도법으로 나타내면 몇 라디안일까요?"
        return P(q, f"6×{m}=" + str(6 * m) + f"° → {6*m}×π/180", pif(Fraction(6 * m, 180)), "호도법")
    if c == 1:
        d = r.choice([15, 18, 36, 45, 72, 120, 135, 150, 210, 225, 240, 270, 300, 315, 330])
        st = r.choice(["회전문이", "풍차의 날개가", "자전거 바퀴가"])
        q = f"{st} {d}°만큼 회전했습니다. 회전한 각의 크기를 호도법으로 나타내세요."
        return P(q, f"{d}×π/180", pif(Fraction(d, 180)), "호도법")
    t = Fraction(r.choice([1, 2, 3, 4, 5, 7, 11]), r.choice([3, 4, 6, 12]))
    return P(f"{pif(t)} 라디안은 몇 도일까요?", f"{pip(t)}×180/π", f"{t*180}°", "호도법")


def alg6_2(r):
    rr = r.randint(2, 12)
    th = Fraction(r.choice([1, 2, 3, 5]), r.choice([2, 3, 4, 6]))
    if th >= 2:
        th = Fraction(th.numerator, th.denominator * 2)
    st = r.choice(["부채", "피자 한 조각", "자동차 와이퍼가 닦는 부분"])
    if r.random() < 0.5:
        q = f"{st}의 모양이 반지름 {rr}cm, 중심각 {pif(th)}인 부채꼴입니다. 이 부채꼴의 호의 길이를 구하세요."
        return P(q, f"l={rr}×{pip(th)}", pif(rr * th) + "cm", "호의 길이")
    q = f"{st}의 모양이 반지름 {rr}cm, 중심각 {pif(th)}인 부채꼴입니다. 이 부채꼴의 넓이를 구하세요."
    return P(q, f"S=1/2×{rr}²×{pip(th)}", pif(Fraction(rr * rr, 2) * th) + "cm²", "부채꼴 넓이")


def alg6_3(r):
    L = 4 * r.randint(3, 15)
    st = r.choice(["철사", "울타리", "끈"])
    rad = L // 4
    if r.random() < 0.5:
        q = f"길이 {L}m인 {st}로 부채꼴 모양의 화단 둘레를 만들려고 합니다. 화단의 넓이가 가장 클 때, 넓이는 몇 m²일까요?"
        return P(q, f"y=1/2×x×({L}-2x)=-(x-{rad})²+{rad*rad}", f"{rad*rad}m²", "넓이의 최대", xdef="반지름 x m")
    q = f"둘레의 길이가 {L}cm인 부채꼴의 넓이가 가장 클 때, 반지름의 길이와 중심각의 크기를 구하세요."
    return P(q, f"y=1/2×x×({L}-2x)=-(x-{rad})²+{rad*rad}", f"반지름 {rad}cm, 중심각 2(라디안)", "넓이의 최대", xdef="반지름 x cm")


def alg6_4(r):
    while True:
        a = r.randint(10, 350)
        if a % 90 and a % 5 == 0:
            break
    n = r.choice([-2, -1, 1, 2, 3, 4])
    d = 360 * n + a
    quad = a // 90 + 1
    st = r.choice(["놀이 기구의 회전 팔이", "회전 의자가", ""])
    if st:
        q = f"{st} 회전한 각을 일반각으로 나타내면 {d}°입니다(시곗바늘 반대 방향이 +). 이 각의 동경은 제몇 사분면에 있을까요?"
    else:
        q = f"{d}°를 360°×n+α (0°≤α<360°, n은 정수) 꼴로 나타낼 때, α의 값과 동경이 있는 사분면을 구하세요."
    return P(q, f"{d}°=360°×{S(n)}+{a}°", f"α={a}°, 제{quad}사분면" if not st else f"제{quad}사분면", "일반각")


TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (6, 8, 10), (7, 24, 25)]


def alg6_5(r):
    a, b, c = r.choice(TRIPLES)
    if r.random() < 0.5:
        a, b = b, a
    x, y = a * r.choice([1, -1]), b * r.choice([1, -1])
    sn, cs, tn = Fraction(y, c), Fraction(x, c), Fraction(y, x)
    ask, v = r.choice([("sinθ", sn), ("cosθ", cs), ("tanθ", tn), ("sinθ+cosθ", sn + cs), ("sinθ×cosθ", sn * cs)])
    W = 70
    sx, sy = 35 + 25 * (1 if x > 0 else -1), 35 - 25 * (1 if y > 0 else -1)
    fig = (f'<svg viewBox="0 0 {W} {W}" class="fig" style="width:22mm">'
           f'<line x1="4" y1="35" x2="66" y2="35" stroke="{CHAR}" stroke-width="0.7"/><line x1="35" y1="66" x2="35" y2="4" stroke="{CHAR}" stroke-width="0.7"/>'
           f'<line x1="35" y1="35" x2="{sx}" y2="{sy}" stroke="{BLUE}" stroke-width="1.3"/><circle cx="{sx}" cy="{sy}" r="1.8" fill="{RED}"/>'
           f'<text x="{sx}" y="{sy + (7 if y < 0 else -3)}" font-size="6" text-anchor="middle" fill="{RED}">P({x}, {y})</text>'
           f'<text x="32" y="42" font-size="5.5" text-anchor="end">O</text></svg>')
    q = f"원점 O와 점 P{pj(x, y)} 이은 동경 OP가 나타내는 각을 θ라 할 때, {ask}의 값을 구하세요."
    return P(q, f"OP=√({S(x)}²+{S(y)}²)={c}", F(v, mixed=False), "삼각함수 뜻", fig)


def alg6_6(r):
    a, b, c = r.choice(TRIPLES)
    g = gcd(a, c); a2, b2, c2 = a // g, b // g, c // g
    quad = r.choice([1, 2, 3, 4])
    sx = 1 if quad in (1, 4) else -1
    sy = 1 if quad in (1, 2) else -1
    sn, cs = Fraction(sy * a2, c2), Fraction(sx * b2, c2)
    rng = {1: "0<θ<" + pif(Fraction(1, 2)), 2: pif(Fraction(1, 2)) + "<θ<π",
           3: "π<θ<" + pif(Fraction(3, 2)), 4: pif(Fraction(3, 2)) + "<θ<2π"}[quad]
    if r.random() < 0.5:
        q = f"{rng}이고 sinθ={F(sn, mixed=False)}일 때, cosθ의 값을 구하세요."
        return P(q, f"cos²θ=1-({Fp(sn)})²", F(cs, mixed=False), "삼각함수 관계")
    q = f"{rng}이고 cosθ={F(cs, mixed=False)}일 때, tanθ의 값을 구하세요."
    return P(q, f"sin²θ=1-({Fp(cs)})², tanθ=sinθ/cosθ", F(sn / cs, mixed=False), "삼각함수 관계")


def alg6_7(r):
    while True:
        k = Fraction(r.randint(-6, 6), r.choice([2, 3, 4, 5]))
        if k * k < 2 and k * k != 1 and k != 0:
            break
    if r.random() < 0.5:
        q = f"sinθ+cosθ={F(k, mixed=False)}일 때, sinθcosθ의 값을 구하세요."
        return P(q, f"1+2sinθcosθ=({Fp(k)})²", F((k * k - 1) / 2, mixed=False), "삼각함수 관계")
    q = f"sinθ-cosθ={F(k, mixed=False)}일 때, sinθcosθ의 값을 구하세요."
    return P(q, f"1-2sinθcosθ=({Fp(k)})²", F((1 - k * k) / 2, mixed=False), "삼각함수 관계")


# ---------- Part 7 삼각함수의 그래프 ----------
def alg7_1(r):
    R = 2 * r.randint(5, 30); c = R + r.randint(2, 10); T = r.choice([12, 16, 20, 24, 30])
    while True:
        j = r.randint(1, 11)
        if (T * j) % 12 == 0 and cos6(j) is not None:
            break
    t = T * j // 12
    h = c - R * cos6(j)
    st = r.choice([("대관람차", "탑승 칸"), ("놀이공원 회전 그네", "의자"), ("물레방아", "날개 끝")])
    q = f"{st[0]}의 {st[1]} 높이는 t분 후 h(t)={c}-{R}cos(2πt/{T}) (m)입니다. {t}분 후 {st[1]}의 높이는 몇 m일까요?"
    return P(q, f"h({t})={c}-{R}cos({pip(Fraction(2*t, T))})", f"{F(h)}m", "대관람차")


def alg7_2(r):
    a = 2 * r.randint(1, 4); b = r.randint(a + 1, 12)
    c = r.randint(0, 2)
    pre = f"어느 항구의 해수면 높이는 t시간 후 h(t)={a}sin(πt/6)+{b} (m)입니다."
    if c == 0:
        q = f"{pre} 만조(가장 높을 때)와 간조(가장 낮을 때)의 높이 차는 몇 m일까요?"
        return P(q, f"최대 {a+b}, 최소 {b-a}", f"{2*a}m", "조수 간만")
    if c == 1:
        q = f"{pre} 만조가 된 뒤 다음 만조가 될 때까지 몇 시간이 걸릴까요?"
        return P(q, "주기 2π÷(π/6)=12", "12시간", "조수 간만")
    while True:
        t = r.randint(1, 11)
        if sin6(t) is not None:
            break
    q = f"{pre} {t}시간 후 해수면의 높이는 몇 m일까요?"
    return P(q, f"h({t})={a}sin({pip(Fraction(t, 6))})+{b}", f"{F(a*sin6(t)+b)}m", "조수 간만")


def alg7_3(r):
    a = r.randint(1, 5) * r.choice([1, -1]); b = r.randint(1, 4); c = r.randint(-4, 5)
    fn = r.choice(["sin", "cos", "tan"])
    bx = "x" if b == 1 else f"{b}x"
    A = "" if abs(a) == 1 else str(abs(a))
    sg = "-" if a < 0 else ""
    cs = f"{c:+d}" if c else ""
    expr = f"y={sg}{A}{fn} {bx}{cs}"
    if fn == "tan":
        q = f"함수 {expr}의 주기를 구하세요."
        return P(q, f"주기 π÷{b}", pif(Fraction(1, b)), "주기")
    if r.random() < 0.5:
        q = f"함수 {expr}의 최댓값, 최솟값, 주기를 차례로 구하세요."
        return P(q, f"최대 |{a}|+({c}), 최소 -|{a}|+({c}), 주기 2π÷{b}",
                 f"{abs(a)+c}, {-abs(a)+c}, {pif(Fraction(2, b))}", "최대·최소·주기")
    q = f"함수 {expr}의 최댓값을 M, 최솟값을 m이라 할 때, M-m의 값을 구하세요."
    return P(q, f"M={abs(a)+c}, m={-abs(a)+c}", f"{2*abs(a)}", "최대·최소")


def alg7_4(r):
    a, b, c = r.randint(1, 4), r.randint(1, 4), r.randint(0, 3)
    per = Fraction(2, b)
    f = lambda x: a * math.sin(b * x) + c
    pv = 2 * math.pi / b
    xt = [(pv / 4, ""), (pv / 2, pip(per / 2)), (pv, pip(per))]
    yt = [(a + c, str(a + c))] + ([(c - a, str(c - a))] if c - a != 0 else [])
    fig = curve_svg(f, (-0.15 * pv, 1.15 * pv), (min(c - a, 0) - 0.5, a + c + 0.8), xt=xt, yt=yt)
    q = f"그림은 함수 y=a sin bx+c (a>0, b>0)의 그래프입니다. 최댓값 {a+c}, 최솟값 {c-a}, 주기가 {pif(per)}일 때, a+b+c의 값을 구하세요."
    return P(q, f"x+y={a+c}, -x+y={c-a}, 2π/b={pip(per)}", f"{a+b+c}", "그래프 해석", fig, xdef="a를 x, c를 y")


def alg7_5(r):
    R = 2 * r.randint(5, 30); c = R + r.randint(2, 10); T = 6 * r.randint(2, 6)
    opt = r.randint(0, 3)
    lev, frac = [(c + R // 2, Fraction(1, 3)), (c, Fraction(1, 2)), (c - R // 2, Fraction(2, 3)), (c - R // 2, Fraction(1, 3))][opt]
    word = "이하" if opt == 3 else "이상"
    q = f"대관람차의 탑승 칸 높이는 t분 후 h(t)={c}-{R}cos(2πt/{T}) (m)입니다. 한 바퀴 도는 동안 높이가 {lev}m {word}인 시간은 몇 분일까요?"
    cv = {0: "-1/2", 1: "0", 2: "1/2", 3: "1/2"}[opt]
    return P(q, f"cos(2πt/{T}){'≤' if opt < 3 else '≥'}{cv} → 한 주기의 {Fp(frac)}", f"{T*frac}분", "삼각부등식")


def alg7_6(r):
    A = 2 * r.randint(1, 6)
    k = r.choice([2, 6])
    while True:
        t = r.randint(1, 12)
        j = 6 * t // k
        if (6 * t) % k == 0 and sin6(j) is not None and sin6(j) != 0:
            break
    v = A * sin6(j)
    st = r.choice(["용수철에 매달린 추", "물 위에 뜬 부표", "놀이공원 바이킹의 끝"])
    q = f"{st}의 t초 후 위치는 기준점에서 y={A}sin(πt/{k}) (cm)입니다(위쪽이 +). {t}초 후의 위치 y는 몇 cm일까요?"
    return P(q, f"y={A}sin({pip(Fraction(t, k))})", f"{F(v)}cm", "삼각함수 값")


# ---------- Part 8 사인법칙·코사인법칙 ----------
def cos_tri(r):
    while True:
        a, b = r.randint(2, 15), r.randint(2, 15)
        ang = r.choice([60, 120])
        c2 = a * a + b * b + (a * b if ang == 120 else -a * b)
        c = math.isqrt(c2)
        if c * c == c2 and a != b:
            return a, b, c, ang


def alg8_1(r):
    a, b, c, ang = cos_tri(r)
    k = r.choice([1, 10, 100]) if ang == 60 else r.choice([1, 10])
    st = r.choice([("호수의 양 끝 A, B", "C 지점"), ("강 양쪽의 두 나무 A, B", "C 지점"), ("두 건물 A, B", "관찰 지점 C")])
    q = f"{st[0]} 사이의 거리를 재려고 {st[1]}에서 측정했더니 CA={N(a*k)}m, CB={N(b*k)}m, ∠C={ang}°였습니다. 두 지점 A, B 사이의 거리는?"
    fig = tri_fig(f"{N(b*k)}m", f"{N(a*k)}m", "?", "", "", f"{ang}°")
    sg = "-" if ang == 60 else "+"
    return P(q, f"x²={a*k}²+{b*k}²{sg}{a*k}×{b*k}", f"{N(c*k)}m", "코사인법칙", fig, xdef="AB=x m")


def alg8_2(r):
    ang = r.choice([30, 150, 60, 120, 45, 135, 90])
    R = r.randint(2, 20)
    cf, kk = SIN[ang]
    # a = 2R sinA
    a_c, a_k = surd(2 * R * cf, kk)
    a_s = surd_s(2 * R * cf, kk)
    st = r.choice(["삼각형 모양 공원의 세 꼭짓점을 지나는 원형 산책로", "세 나무를 모두 지나는 원 모양 울타리",
                   "삼각형 모양 땅의 외접원 모양 분수대 둘레"])
    q = f"삼각형 ABC에서 BC={a_s}m, ∠A={ang}°입니다. {st}의 반지름은 몇 m일까요?"
    return P(q, f"{a_s}/sin{ang}°=2R", f"{R}m", "사인법칙", tri_fig(f"{a_s}m", "", "", f"{ang}°"), xdef="반지름 R")


def alg8_3(r):
    angs = [30, 45, 60, 90, 120, 135]
    while True:
        B, C = r.choice(angs), r.choice(angs)
        A = 180 - B - C
        if A in SIN and B + C < 180:
            break
    cA, kA = SIN[A]; cC, kC = SIN[C]
    # AB = BC * sinC / sinA = BC * (cC/cA) * √(kC*kA)/kA
    coef = cC / cA / kA
    rad = kC * kA
    c0, k0 = surd(coef, rad)
    while True:
        a = r.randint(2, 30) * r.choice([1, 10])
        if (a * c0).denominator == 1:
            break
    ab = surd_s(a * c0, k0)
    st = r.choice(["강 건너편의 나무 A", "호수 건너편의 바위 A", "산 너머의 송전탑 A"])
    q = f"{st}까지의 거리를 재려고 강 이쪽에 두 지점 B, C를 잡았더니 BC={a}m, ∠B={B}°, ∠C={C}°였습니다. AB의 길이는?"
    return P(q, f"x/sin{C}°={a}/sin{A}°", f"{ab}m", "사인법칙", tri_fig(f"{a}m", "", "?", "", f"{B}°", f"{C}°"), xdef="AB=x m")


def alg8_4(r):
    ang = r.choice([30, 150, 90, 60, 120, 45, 135])
    cf, kk = SIN[ang]
    while True:
        a, b = r.randint(2, 20), r.randint(2, 20)
        if ((a * b * cf) / 2).denominator == 1 or r.random() < 0.0:
            break
    shape = r.choice(["삼각형", "평행사변형"])
    if shape == "삼각형":
        area = Fraction(a * b) * cf / 2
        st = r.choice(["텃밭", "꽃밭", "공원"])
        q = f"삼각형 모양의 {st} ABC에서 AB={a}m, AC={b}m, ∠A={ang}°입니다. 이 {st}의 넓이는 몇 m²일까요?"
        eq = f"1/2×{a}×{b}×sin{ang}°"
        fig = tri_fig("", f"{b}m", f"{a}m", f"{ang}°")
    else:
        area = Fraction(a * b) * cf
        q = f"이웃한 두 변의 길이가 {a}m, {b}m이고 그 끼인각이 {ang}°인 평행사변형 모양 주차장의 넓이는 몇 m²일까요?"
        eq = f"{a}×{b}×sin{ang}°"
        fig = None
    return P(q, eq, surd_s(area, kk) + "m²", "삼각형 넓이", fig)


def alg8_5(r):
    a, b, c, ang = cos_tri(r)
    sides = [a, b, c]
    st = r.choice(["삼각형 모양의 정원", "삼각형 모양의 땅", "세 마을을 잇는 삼각형 모양의 길"])
    q = f"{st}의 세 변의 길이가 {a}km, {b}km, {c}km입니다. 가장 긴 변의 맞은편 각의 크기를 구하세요." if ang == 120 else \
        f"{st}의 세 변의 길이가 {a}m, {b}m, {c}m입니다. 길이가 {c}m인 변의 맞은편 각의 크기를 구하세요."
    if ang == 120:
        q = q.replace("km", "m")
    cv = Fraction(a * a + b * b - c * c, 2 * a * b)
    return P(q, f"cosθ=({a}²+{b}²-{c}²)/(2×{a}×{b})={Fp(cv)}", f"{ang}°", "코사인법칙")


def alg8_6(r):
    pairs = [(Fraction(3, 5), Fraction(4, 5)), (Fraction(4, 5), Fraction(3, 5)),
             (Fraction(5, 13), Fraction(12, 13)), (Fraction(12, 13), Fraction(5, 13))]
    cv, sv = r.choice(pairs)
    cv *= r.choice([1, -1])
    while True:
        a, b = r.randint(2, 20), r.randint(2, 20)
        area = Fraction(a * b) * sv / 2
        if area.denominator == 1:
            break
    st = r.choice(["삼각형 모양의 잔디밭", "삼각형 모양의 텃밭", "삼각형 모양의 광장"])
    q = f"{st} ABC에서 AB={a}m, AC={b}m이고 cos A={F(cv, mixed=False)}입니다. 이 땅의 넓이는 몇 m²일까요?"
    return P(q, f"sinA=√(1-({Fp(cv)})²)={Fp(sv)}, 1/2×{a}×{b}×{Fp(sv)}", f"{area}m²", "삼각형 넓이",
             tri_fig("", f"{b}m", f"{a}m", "A"))


# ---------- Part 9 등차수열과 등비수열 ----------
def alg9_1(r):
    c = r.randint(0, 2)
    n = r.randint(10, 30)
    if c == 0:
        a, d = r.randrange(1000, 5001, 500), r.randrange(500, 2001, 500)
        lab, u, unit = "주", "저금액(원)", "원"
        st = f"{nm(r)}는 첫째 주에 {N(a)}원을 저금하고, 다음 주부터 매주 {N(d)}원씩 더 늘려 저금합니다. {n}째 주에 저금하는 돈은?"
    elif c == 1:
        a, d = r.randint(10, 30), r.randint(2, 5)
        lab, u, unit = "일", "운동 시간(분)", "분"
        st = f"첫날 {a}분 운동하고, 다음 날부터 매일 {d}분씩 운동 시간을 늘립니다. {n}일째 되는 날의 운동 시간은 몇 분일까요?"
    else:
        a, d = r.randint(12, 30), r.randint(2, 4)
        lab, u, unit = "줄", "좌석 수(석)", "석"
        st = f"공연장의 첫째 줄은 {a}석이고 뒷줄로 갈수록 {d}석씩 늘어납니다. {n}번째 줄의 좌석은 몇 석일까요?"
    fig = table_rows_html([[lab, 1, 2, 3, "…", n], [u, N(a), N(a + d), N(a + 2 * d), "…", "?"]])
    return P(st, f"a{n}={a}+({n}-1)×{d}", f"{N(a+(n-1)*d)}{unit}", "등차 일반항", fig)


def alg9_2(r):
    a, d = r.randint(5, 30), r.randint(2, 6)
    i, j = r.randint(2, 6), r.randint(8, 15)
    n = r.randint(16, 30)
    ai, aj = a + (i - 1) * d, a + (j - 1) * d
    st = r.choice([("공연장", "줄", "좌석", "석"), ("계단식 꽃 진열대", "단", "화분", "개"), ("체육관 관람석", "줄", "의자", "개")])
    q = (f"{st[0]}의 각 {st[1]}에 놓인 {st[2]} 수가 등차수열을 이룹니다. {i}번째 {st[1]}에 {ai}{st[3]}, {j}번째 {st[1]}에 {aj}{st[3]}일 때, "
         f"{n}번째 {st[1]}의 {J(st[2], '은는')} 몇 {st[3]}일까요?")
    return P(q, f"x+{i-1}y={ai}, x+{j-1}y={aj}", f"{a+(n-1)*d}{st[3]}", "등차수열", xdef="첫째항 x, 공차 y")


def alg9_3(r):
    rn, rd = r.choice([(1, 2), (2, 3), (3, 4), (3, 5)])
    n = r.randint(2, 4)
    h = rd ** n * r.randint(1, 3) * (1 if rd ** n > 30 else r.choice([1, 2]))
    v = Fraction(h * rn ** n, rd ** n)
    st = r.choice(["공", "탱탱볼", "고무공"])
    q = f"{h}m 높이에서 떨어뜨린 {st}이 땅에 닿을 때마다 직전 높이의 {F(Fraction(rn, rd), mixed=False)}만큼 튀어 오릅니다. {n}번째로 튀어 오른 높이는 몇 m일까요?"
    if h > 300:
        q = q.replace("m 높이", "cm 높이").replace("몇 m", "몇 cm")
        return P(q, f"{h}×({rn}/{rd})^{n}", f"{F(v)}cm", "등비 일반항")
    return P(q, f"{h}×({rn}/{rd})^{n}", f"{F(v)}m", "등비 일반항")


def alg9_4(r):
    k = r.choice([2, 3]); a = r.randint(1, 9) * r.choice([1, 10])
    i = r.randint(1, 3); j = i + r.randint(2, 3)
    n = j + r.randint(1, 2)
    ai, aj = a * k ** (i - 1), a * k ** (j - 1)
    st = r.choice(["세균 수", "행사 참가자 수", "인터넷 카페 회원 수"])
    u = "마리" if st == "세균 수" else "명"
    q = f"{st}가 매일 일정한 비율로 늘어납니다. {i}일째 {N(ai)}{u}, {j}일째 {N(aj)}{u}일 때, {n}일째 {st}는 몇 {u}일까요?"
    return P(q, f"r^{j-i}={aj}÷{ai}={k**(j-i)} → r={k}", f"{N(a*k**(n-1))}{u}", "등비수열", xdef="공비 r")


def alg9_5(r):
    if r.random() < 0.5:
        a = r.randint(1, 30); d = r.randint(1, 15)
        b = a + 2 * d
        st = r.choice([f"세 달 동안 어떤 물건의 가격이 {a*100}원, x원, {b*100}원으로 등차수열을 이루었습니다",
                       f"세 수 {a}, x, {J(b, '이가')} 이 순서대로 등차수열을 이룹니다"])
        if "가격" in st:
            return P(f"{st}. x의 값을 구하세요.", f"2x={a*100}+{b*100}", f"{(a+d)*100}", "등차중항", xdef="가운데 수 x")
        return P(f"{st}. x의 값을 구하세요.", f"2x={a}+{b}", f"{a+d}", "등차중항", xdef="가운데 수 x")
    while True:
        a, k = r.randint(1, 10), r.randint(2, 5)
        if a * k * k <= 300:
            break
    b = a * k * k
    st = r.choice([f"세 양수 {a}, x, {J(b, '이가')} 이 순서대로 등비수열을 이룹니다",
                   f"세균 수가 1일째 {a}만, 2일째 x만, 3일째 {b}만 마리로 등비수열을 이루었습니다"])
    return P(f"{st}. x의 값을 구하세요.", f"x²={a}×{b}", f"{a*k}", "등비중항", xdef="가운데 수 x")


def alg9_6(r):
    while True:
        a, d = r.randint(100, 600), r.randint(7, 25)
        k = r.randint(0, 50)
        n = (a - k) // d + 1
        if a - n * d < k <= a - (n - 1) * d and 5 <= n <= 40:
            break
    st = r.choice([("물탱크", "물", "L", "사용"), ("쌀통", "쌀", "kg", "사용"), ("주유 탱크", "기름", "L", "사용")])
    if st[0] == "쌀통":
        while True:
            a, d, k = r.randint(20, 80), r.randint(1, 5), r.randint(0, 10)
            n = (a - k) // d + 1
            if a - n * d < k <= a - (n - 1) * d and 5 <= n <= 60:
                break
    q = f"{st[0]}에 {J(st[1], '이가')} {a}{st[2]} 있습니다. 매일 {d}{st[2]}씩 {st[3]}하면, 남은 {st[1]}이 처음으로 {k}{st[2]} 미만이 되는 것은 며칠 후일까요?"
    q = q.replace(f"{st[1]}이 처음", f"{J(st[1], '이가')} 처음")
    return P(q, f"{a}-{d}n<{k}", f"{n}일 후", "등차 부등식", xdef="n일 후")


# ---------- Part 10 수열의 합과 수학적 귀납법 ----------
def sig(body, n, k="k"):
    return f"∑<sub>{k}=1</sub><sup>{n}</sup>({body})"


def alg10_1(r):
    a, b, n = r.randint(1, 5), r.randint(-3, 6), r.randint(5, 20)
    tot = a * n * (n + 1) // 2 + b * n
    bs = f"{b:+d}" if b else ""
    body = f"{a if a > 1 else ''}k{bs}"
    if r.random() < 0.5:
        q = f"{sig(body, n)}의 값을 구하세요."
    else:
        q = f"계단 모양으로 블록을 쌓습니다. k번째 칸에는 블록 ({body})개가 필요할 때, 1번째부터 {n}번째 칸까지 필요한 블록은 모두 몇 개일까요?"
        q = q.replace(f"({body})개", f"{body}개")
    return P(q, f"{a}×{n}×{n+1}/2+{b}×{n}" if b >= 0 else f"{a}×{n}×{n+1}/2-{-b}×{n}", f"{N(tot)}" + ("개" if "블록" in q else ""), "∑ 계산")


def alg10_2(r):
    n = r.randint(4, 15)
    tot = n * (n + 1) * (2 * n + 1) // 6
    st = r.choice(["오렌지", "상자", "공"])
    if r.random() < 0.6:
        q = f"{st}를 맨 위층에 1개, 둘째 층에 2²개, 셋째 층에 3²개, …와 같이 정사각형 모양으로 쌓았습니다. {n}층까지 쌓으면 {st}는 모두 몇 개일까요?"
        q = q.replace("공를", "공을")
        return P(q, f"∑k²={n}×{n+1}×{2*n+1}/6", f"{N(tot)}개", "∑k²")
    q = f"1²+2²+3²+…+{n}²의 값을 구하세요."
    return P(q, f"{n}×{n+1}×{2*n+1}/6", f"{N(tot)}", "∑k²")


SUPD = {5: "⁵", 10: "¹⁰"}
SAVE = [(5, 10, "1.6"), (2, 10, "1.2"), (4, 10, "1.5"), (3, 10, "1.3"), (10, 5, "1.6")]


def alg10_3(r):
    rate, n, apx = r.choice(SAVE)
    a = r.choice([10, 20, 50, 100])
    R = 1 + Decimal(rate) / 100
    A = Decimal(apx)
    begin = r.random() < 0.5
    tot = a * (A - 1) / (R - 1) * (R if begin else 1)
    when = "초" if begin else "말"
    q = f"매년 {when}에 {a}만 원씩 연이율 {rate}%, 1년마다 복리로 {n}년 동안 적립합니다. {n}년 말의 원리합계는 몇 만 원일까요? ({D(R)}{SUPD[n]}={apx})"
    eq = (f"{a}×{D(R)}×({apx}-1)/({D(R)}-1)" if begin else f"{a}×({apx}-1)/({D(R)}-1)")
    tv = N(int(tot)) if tot == int(tot) else D(tot)
    return P(q, eq, f"{tv}만 원", "적금(등비합)")


def alg10_4(r):
    c = r.randint(0, 2)
    if c == 0:
        n = r.randint(5, 10)
        fig = table_rows_html([["원판 수", 1, 2, 3, 4], ["최소 이동", 1, 3, 7, 15]])
        q = f"하노이 탑에서 원판 n개를 옮기는 최소 횟수 aₙ은 aₙ₊₁=2aₙ+1을 만족합니다. 표를 보고 원판 {n}개를 옮기는 최소 횟수를 구하세요."
        return P(q, f"aₙ=2^n-1 → 2^{n}-1", f"{N(2**n-1)}번", "규칙 찾기", fig)
    if c == 1:
        n = r.randint(6, 20)
        fig = table_rows_html([["직선 수", 1, 2, 3, 4], ["영역 수", 2, 4, 7, 11]])
        q = f"평면에 어느 두 직선도 평행하지 않고 어느 세 직선도 한 점에서 만나지 않게 직선을 그립니다. 직선 {n}개로 나뉘는 영역은 몇 개일까요?"
        return P(q, f"aₙ₊₁=aₙ+(n+1) → aₙ=1+n(n+1)/2", f"{1 + n*(n+1)//2}개", "규칙 찾기", fig)
    n = r.randint(6, 20)
    fig = table_rows_html([["단계", 1, 2, 3, 4], ["바둑돌 수", 1, 4, 9, 16]])
    q = f"바둑돌을 정사각형 모양으로 늘어놓고, 단계마다 (2n+1)개씩 더합니다. 표와 같이 늘어날 때 {n}단계의 바둑돌은 몇 개일까요?"
    return P(q, f"aₙ=1+3+5+…+(2n-1)=n² → {n}²", f"{n*n}개", "규칙 찾기", fig)


def alg10_5(r):
    n = r.randint(5, 30)
    if r.random() < 0.5:
        q = f"1/(1×2)+1/(2×3)+1/(3×4)+…+1/({n}×{n+1})의 값을 구하세요."
        return P(q, f"∑(1/k-1/(k+1))=1-1/{n+1}", F(Fraction(n, n + 1), mixed=False), "부분분수")
    q = f"1/(1×3)+1/(3×5)+1/(5×7)+…+1/({2*n-1}×{2*n+1})의 값을 구하세요."
    return P(q, f"1/2∑(1/(2k-1)-1/(2k+1))=1/2(1-1/{2*n+1})", F(Fraction(n, 2 * n + 1), mixed=False), "부분분수")


IND = [("1+2+3+…+n=n(n+1)/2", "k+1"),
       ("1+3+5+…+(2n-1)=n²", "2k+1"),
       ("1²+2²+…+n²=n(n+1)(2n+1)/6", "(k+1)²"),
       ("1×2+2×3+…+n(n+1)=n(n+1)(n+2)/3", "(k+1)(k+2)"),
       ("1+2+2²+…+2ⁿ⁻¹=2ⁿ-1", "2ᵏ"),
       ("2+4+6+…+2n=n(n+1)", "2(k+1)")]


def alg10_6(r):
    s, t = r.choice(IND)
    q = f"모든 자연수 n에 대하여 {s}임을 수학적 귀납법으로 증명합니다. n=k일 때 성립한다고 가정하고 n=k+1일 때 좌변에 더해지는 항을 구하세요."
    return P(q, "n=k+1번째 항", t, "귀납법")


def alg10_7(r):
    n = r.randint(5, 20)
    A, B = r.randint(5, 60), r.randint(5, 60)
    p, qq, c = r.randint(1, 4), r.randint(-3, 3), r.randint(-3, 5)
    if qq == 0:
        qq = 2
    tot = p * A + qq * B + c * n
    body = f"{p if p > 1 else ''}aₖ{qq:+d}bₖ".replace("+1bₖ", "+bₖ").replace("-1bₖ", "-bₖ") + (f"{c:+d}" if c else "")
    q = f"∑<sub>k=1</sub><sup>{n}</sup>aₖ={A}, ∑<sub>k=1</sub><sup>{n}</sup>bₖ={B}일 때, {sig(body, n)}의 값을 구하세요."
    return P(q, f"{p}×{A}+({qq})×{B}+({c})×{n}", f"{tot}", "∑의 성질")


UNITS = [
    ("지수", "aᵐ×aⁿ=aᵐ⁺ⁿ, (aᵐ)ⁿ=aᵐⁿ! 몇 번 곱했는지 세기", [alg1_1, alg1_2, alg1_3, alg1_4, alg1_5, alg1_6]),
    ("로그", "aˣ=N ⇔ x=logₐN, 곱은 더하기·나누기는 빼기", [alg2_1, alg2_2, alg2_3, alg2_4, alg2_5, alg2_6, alg2_7]),
    ("지수함수", "밑이 1보다 크면 증가, 0과 1 사이면 감소!", [alg3_1, alg3_2, alg3_3, alg3_4, alg3_5, alg3_6]),
    ("로그함수", "y=logₐx는 y=aˣ의 역함수, (1, 0)을 지나요", [alg4_1, alg4_2, alg4_3, alg4_4, alg4_5, alg4_6]),
    ("지수·로그 방정식과 부등식", "밑을 같게 맞추기! 안 되면 양변에 상용로그", [alg5_1, alg5_2, alg5_3, alg5_4, alg5_5, alg5_6, alg5_7]),
    ("삼각함수의 뜻", "180°=π, 호의 길이 l=rθ, 넓이 S=½r²θ", [alg6_1, alg6_2, alg6_3, alg6_4, alg6_5, alg6_6, alg6_7]),
    ("삼각함수의 그래프", "y=a sin bx+c: 최대 |a|+c, 주기 2π/|b|", [alg7_1, alg7_2, alg7_3, alg7_4, alg7_5, alg7_6]),
    ("사인법칙과 코사인법칙", "각과 마주 보는 변은 사인법칙, 끼인각은 코사인법칙", [alg8_1, alg8_2, alg8_3, alg8_4, alg8_5, alg8_6]),
    ("등차수열과 등비수열", "등차는 더하기 d, 등비는 곱하기 r!", [alg9_1, alg9_2, alg9_3, alg9_4, alg9_5, alg9_6]),
    ("수열의 합과 수학적 귀납법", "∑k=n(n+1)/2, ∑k²=n(n+1)(2n+1)/6", [alg10_1, alg10_2, alg10_3, alg10_4, alg10_5, alg10_6, alg10_7]),
]
