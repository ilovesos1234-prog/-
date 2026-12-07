# 중2-1 문장제 템플릿 (2022 개정)
from common import *

SUPS = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def sp(n):
    """평문 위첨자 (식 칸용)"""
    return str(n).translate(SUPS)


def pw(b, e):
    """HTML 거듭제곱"""
    return f"{b}<sup>{e}</sup>" if e != 1 else str(b)


def lin(a, b, v="x"):
    """ax+b 표기 (a, b: int/Fraction/Decimal)"""
    if a == 0:
        return D(b) if not isinstance(b, Fraction) else Fp(b)
    fa = Fp(a) if isinstance(a, Fraction) else D(a)
    if a == 1:
        s = v
    elif a == -1:
        s = "-" + v
    else:
        s = f"{fa}{v}"
    if b:
        fb = Fp(abs(b)) if isinstance(b, Fraction) else D(abs(b))
        s += ("+" if b > 0 else "-") + fb
    return s


def mono(c, ea, eb, va="a", vb="b", html=True):
    """단항식 c a^ea b^eb"""
    s = "" if c == 1 else ("-" if c == -1 else str(c))
    for v, e in ((va, ea), (vb, eb)):
        if e == 1:
            s += v
        elif e > 1:
            s += f"{v}<sup>{e}</sup>" if html else f"{v}{sp(e)}"
    if s in ("", "-"):
        s += "1"
    return s


def poly(terms, html=True, va="a", vb="b"):
    """terms = [(c, ea, eb), ...] 순서대로"""
    out = ""
    for c, ea, eb in terms:
        if c == 0:
            continue
        m = mono(abs(c), ea, eb, va, vb, html)
        out += ("-" if c < 0 else ("+" if out else "")) + m
    return out or "0"


# ---------- 순환소수 ----------
def rdec(fr):
    """(정수부, 비순환 숫자열, 순환 숫자열)"""
    fr = Fraction(fr)
    ip, rem, q = fr.numerator // fr.denominator, fr.numerator % fr.denominator, fr.denominator
    digs, seen = [], {}
    while rem and rem not in seen:
        seen[rem] = len(digs)
        rem *= 10
        digs.append(str(rem // q))
        rem %= q
    if not rem:
        return ip, "".join(digs), ""
    k = seen[rem]
    return ip, "".join(digs[:k]), "".join(digs[k:])


DOT = '<span style="position:relative;display:inline-block">{d}<i style="position:absolute;left:0;right:0;top:-0.62em;text-align:center;font-style:normal;font-size:0.9em;line-height:1">˙</i></span>'


def rhtml(fr):
    ip, a, b = rdec(fr)
    if not b:
        return f"{ip}.{a}" if a else str(ip)
    if len(b) == 1:
        rb = DOT.format(d=b)
    else:
        rb = DOT.format(d=b[0]) + b[1:-1] + DOT.format(d=b[-1])
    return f"{ip}.{a}{rb}"


def rplain(fr):
    ip, a, b = rdec(fr)
    if not b:
        return f"{ip}.{a}"
    if len(b) == 1:
        rb = b + "̇"
    else:
        rb = b[0] + "̇" + b[1:-1] + b[-1] + "̇"
    return f"{ip}.{a}{rb}"


def finite(fr):
    q = Fraction(fr).denominator
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return q == 1


def hm(t):
    t = Fraction(t)
    h = int(t); m = (t - h) * 60
    if m == 0:
        return f"{h}시간"
    return f"{h}시간 {int(m)}분" if h else f"{int(m)}분"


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


# ---------- 그림 ----------
def axes_svg(lines, xmax, ymax, xt, yt, xlab="x", ylab="y", names=None, w=38):
    """lines: [((x1,y1),(x2,y2)), ...] 1사분면 직선 그래프(여러 개)"""
    W, H = 142, 100
    x0, y0, gw, gh = 22, 84, 96, 72
    X = lambda v: x0 + gw * v / xmax
    Y = lambda v: y0 - gh * v / ymax
    cols = [BLUE, MAG, GREEN]
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:{w}mm">']
    for v in xt:
        s.append(f'<line x1="{X(v):.1f}" y1="{y0}" x2="{X(v):.1f}" y2="{y0-gh}" stroke="#e4e4e4" stroke-width="0.5"/>')
        s.append(f'<text x="{X(v):.1f}" y="{y0+8}" font-size="6" text-anchor="middle">{v}</text>')
    for v in yt:
        s.append(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x0+gw}" y2="{Y(v):.1f}" stroke="#e4e4e4" stroke-width="0.5"/>')
        s.append(f'<text x="{x0-3}" y="{Y(v)+2:.1f}" font-size="6" text-anchor="end">{v}</text>')
    for i, ((a, b), (c, d)) in enumerate(lines):
        if d < 0:  # x축 아래는 자르기
            c = a + (c - a) * b / (b - d); d = 0
        if d > ymax:
            c = a + (c - a) * (ymax - b) / (d - b); d = ymax
        s.append(f'<line x1="{X(a):.1f}" y1="{Y(b):.1f}" x2="{X(c):.1f}" y2="{Y(d):.1f}" stroke="{cols[i%3]}" stroke-width="1.6"/>')
        if names:
            s.append(f'<text x="{X(c)-2:.1f}" y="{Y(d)-3:.1f}" font-size="7" font-weight="700" text-anchor="end" fill="{cols[i%3]}">{names[i]}</text>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+gw+4}" y2="{y0}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-gh-6}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<text x="{x0+gw+5}" y="{y0+2}" font-size="6">{xlab}</text>')
    s.append(f'<text x="{x0+2}" y="{y0-gh-4}" font-size="6">{ylab}</text>')
    s.append(f'<text x="{x0-3}" y="{y0+8}" font-size="6" text-anchor="end">O</text>')
    s.append("</svg>")
    return "".join(s)


def box_svg(a_lab, b_lab, h_lab):
    """직육면체"""
    return (f'<svg viewBox="-22 0 150 78" class="fig" style="width:38mm">'
            f'<polygon points="15,30 70,30 70,66 15,66" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<polygon points="15,30 35,14 90,14 70,30" fill="#e6efcf" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<polygon points="70,30 90,14 90,50 70,66" fill="#d9e7b8" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<text x="42" y="75" font-size="7.5" text-anchor="middle">{svgt(a_lab)}</text>'
            f'<text x="83" y="64" font-size="7.5">{svgt(b_lab)}</text>'
            f'<text x="12" y="51" font-size="7.5" text-anchor="end">{svgt(h_lab)}</text></svg>')


# ===================== Part 1 유리수와 순환소수 =====================
def m21_1_1(r):
    while True:
        a, b = r.randint(1, 9), r.choice([3, 6, 7, 9, 11, 12, 15, 18, 22, 27, 33, 37])
        fr = Fraction(a, b)
        if not finite(fr) and fr.denominator > 2 and len(rdec(fr)[2]) <= 6 and len(rdec(fr)[1]) <= 2:
            break
    st = r.choice([("케이크 {a}판을 {b}명이", "판"), ("주스 {a}L를 컵 {b}개에", "L"), ("끈 {a}m를 {b}도막으로", "m")])
    who = "한 사람" if "명" in st[0] else ("컵 한 개" if "컵" in st[0] else "한 도막")
    ip, nr, rp = rdec(fr)
    return P(f"{st[0].format(a=a, b=b)} 똑같이 나누었습니다. {who}의 몫을 순환소수로 나타내고, 순환마디를 쓰세요.",
             f"{a}÷{b}={rplain(fr)}", f"{rhtml(fr)}{st[1]}, 순환마디 {rp}", "분수→순환소수", xdef="x 없이 나눗셈")


def m21_1_2(r):
    b = r.choice([7, 11, 13, 27, 37])
    while True:
        a = r.randint(1, b - 1)
        if gcd(a, b) == 1:
            break
    fr = Fraction(a, b)
    _, nr, rp = rdec(fr)
    n = r.randint(20, 99)
    k = (n - 1) % len(rp)
    who = nm(r)
    st = r.choice([f"{J(who,'은는')} 사물함 비밀번호를 정하려고 합니다.", f"{J(who,'은는')} 수학 퀴즈를 풀고 있습니다.", "보물 상자의 자물쇠 번호를 찾고 있습니다."])
    return P(f"{st} 분수 {F(fr, mixed=False)}{J(a,'을를')[-1]} 소수로 나타낼 때, 소수점 아래 {n}번째 자리의 숫자를 구하세요.",
             f"{a}/{b}={rplain(fr)}, 순환마디 {len(rp)}개, {n}÷{len(rp)}의 나머지 {(n-1)%len(rp)+1}", rp[k], "순환마디 활용",
             xdef="x 없이 규칙 찾기")


def m21_1_3(r):
    while True:
        m = r.choice([3, 7, 9, 11, 13, 21, 33])
        den = m * r.choice([2, 4, 5, 8, 10, 20, 25, 40])
        c = r.randint(1, den - 1)
        fr = Fraction(c, den)
        if not finite(fr):
            break
    need = fr.denominator
    for p in (2, 5):
        while need % p == 0:
            need //= p
    mode = r.choice([0, 1])
    if mode == 0:
        ask, ans = "가장 작은 자연수", need
    else:
        ask, ans = "가장 작은 두 자리 자연수", next(v for v in range(10, 100) if v % need == 0)
    return P(f"분수 <span class=\"fr\"><span>{c}</span><span>{den}</span></span>×x를 소수로 나타내면 유한소수가 됩니다. x가 될 수 있는 수 중 {ask}를 구하세요.",
             (f"{c}/{den}={Fp(fr)}, " if gcd(c, den) > 1 else "") + f"분모 {fr.denominator}에서 2, 5 말고 남는 {J(need,'을를')} 없애야 함", f"{ans}", "유한소수 조건",
             xdef="곱하는 수 x")


def m21_1_4(r):
    typ = r.choice(["a", "ab", "aB", "1a"])
    if typ == "a":
        d = r.randint(1, 8); fr = Fraction(d, 9); eq = f"10x-x={d}"
    elif typ == "ab":
        while True:
            d = r.randint(10, 98)
            if d % 11:
                break
        fr = Fraction(d, 99); eq = f"100x-x={d}"
    elif typ == "aB":
        a, b = r.randint(1, 8), r.randint(1, 8)
        if a == b:
            b = (b % 8) + 1
        fr = Fraction(10 * a + b - a, 90); eq = f"100x-10x={10*a+b-a}"
    else:
        i, d = r.randint(1, 3), r.randint(1, 8)
        fr = Fraction(9 * i + d, 9); eq = f"10x-x={10*i+d-i}"
    who = nm(r)
    ld = (rdec(fr)[2] or "0")[-1]
    st = r.choice([f"{J(who,'이가')} 계산기로 어떤 분수를 소수로 바꾸었더니 {rhtml(fr)}{J(ld,'이가')[-1]} 나왔습니다.",
                   f"칠판에 순환소수 {rhtml(fr)}{J(ld,'이가')[-1]} 적혀 있습니다.",
                   f"{J(who,'은는')} 리본 {rhtml(fr)}m를 받았습니다."])
    return P(f"{st} 이 수를 기약분수로 나타내세요.", f"x={rplain(fr)}, {eq}", F(fr, mixed=False), "순환소수→분수",
             xdef="순환소수를 x")


def m21_1_5(r):
    while True:
        den = r.choice([3, 6, 12, 15, 30])
        k = r.randint(1, 2 * den - 1)
        fr = Fraction(k, den)
        if fr.denominator == den and not finite(fr) and len(rdec(fr)[1]) <= 1:
            break
    mins = fr * 60
    act = r.choice(["자전거를 탔습니다", "책을 읽었습니다", "줄넘기 연습을 했습니다", "수영을 했습니다"])
    who = nm(r)
    ip, a, b = rdec(fr)
    if a:
        eq = f"x={rplain(fr)}, 100x-10x={int(fr*90)}, {Fp(fr)}×60={mins}"
    else:
        eq = f"x={rplain(fr)}, 10x-x={int(fr*9)}, {Fp(fr)}×60={mins}"
    return P(f"{J(who,'은는')} 어제 {rhtml(fr)}시간 동안 {act}. 이것은 몇 분일까요?",
             eq, f"{hm(fr)} ({int(mins)}분)" if mins >= 60 else f"{int(mins)}분", "순환소수와 시간", xdef="순환소수를 x")


def m21_1_6(r):
    if r.random() < 0.5:
        while True:
            den = r.choice([12, 15, 18, 24, 30, 35, 36, 45, 56, 60, 70, 75, 84, 90, 140])
            m = den
            for p in (2, 5):
                while m % p == 0:
                    m //= p
            if m > 1:
                break
        M = r.choice([20, 30, 40, 50])
        cnt = M // m
        return P(f"1부터 {M}까지의 자연수 n 중에서, 분수 <span class=\"fr\"><span>n</span><span>{den}</span></span>을 소수로 나타냈을 때 유한소수가 되는 n은 모두 몇 개일까요?",
                 f"{den}={den//m}×{m}, n은 {m}의 배수, {M}÷{m}의 몫 {cnt}", f"{cnt}개", "유한소수 개수", xdef="x 없이 배수 세기")
    while True:
        frs = [Fraction(r.randint(1, 20), r.choice([6, 8, 12, 14, 15, 16, 20, 21, 24, 25, 28, 40, 45, 50])) for _ in range(5)]
        if len(set(frs)) == 5 and all(f < 1 for f in frs):
            break
    cnt = sum(finite(f) for f in frs)
    return P("표에 있는 분수 5개 중에서 소수로 나타냈을 때 유한소수가 되는 것은 모두 몇 개일까요?",
             ", ".join(f"{Fp(f)}({'유한' if finite(f) else '순환'})" for f in frs), f"{cnt}개", "유한소수 판별",
             table_rows_html([["분수"] + [F(f, mixed=False) for f in frs]]), xdef="기약분수로 고치기")


# ===================== Part 2 지수법칙 활용 =====================
def m21_2_1(r):
    m, n = r.randint(2, 8), r.randint(3, 10)
    t = r.choice([10, 20, 30])
    st = r.choice([("세균", "마리"), ("세포", "개"), ("아메바", "마리")])
    return P(f"어떤 {st[0]}는 {t}분마다 그 수가 2배가 됩니다. 처음 {st[0]} 수가 {pw(2,m)}{st[1]}라면, {t*n}분 후에는 몇 {st[1]}가 될까요? (2의 거듭제곱으로)",
             f"2{sp(m)}×2{sp(n)}=2{sp(m+n)}", f"{pw(2,m+n)}{st[1]}", "지수법칙(×)", xdef="x 없이 지수법칙")


def m21_2_2(r):
    if r.random() < 0.5:
        a, m = r.choice([(2, r.randint(2, 4)), (3, r.randint(2, 3)), (5, 2)])
        st = r.choice(["정육면체 모양의 상자", "정육면체 모양의 얼음", "정육면체 모양의 나무 블록"])
        return P(f"한 모서리의 길이가 {pw(a,m)}cm인 {J(st,'이가')} 있습니다. 이 상자의 부피를 {a}의 거듭제곱으로 나타내세요.".replace("이 상자", "이것"),
                 f"({a}{sp(m)})³={a}{sp(3*m)}", f"{pw(a,3*m)}cm³", "지수법칙(괄호)", box_svg(f"{pw(a,m)}cm", "", ""), xdef="x 없이 지수법칙")
    p, q, s = r.randint(1, 5), r.randint(1, 5), r.randint(2, 6)
    return P(f"가로 {pw(2,p)}cm, 세로 {pw(2,q)}cm, 높이 {pw(2,s)}cm인 직육면체 모양의 수조가 있습니다. 이 수조의 부피를 2의 거듭제곱으로 나타내세요.",
             f"2{sp(p)}×2{sp(q)}×2{sp(s)}=2{sp(p+q+s)}", f"{pw(2,p+q+s)}cm³", "지수법칙(×)",
             box_svg(f"{pw(2,p)}cm", f"{pw(2,q)}cm", f"{pw(2,s)}cm"), xdef="x 없이 지수법칙")


def m21_2_3(r):
    p, q = r.randint(2, 6), r.randint(1, 4)
    st = r.choice([("USB", "사진"), ("메모리 카드", "노래 파일"), ("외장 하드", "영상 파일")])
    e = p + 10 - q
    return P(f"1GB는 {pw(2,10)}MB입니다. 용량이 {pw(2,p)}GB인 {st[0]}에 한 개가 {pw(2,q)}MB인 {st[1]}을 최대 몇 개 저장할 수 있을까요? (2의 거듭제곱으로)".replace("파일을", "파일을").replace("사진을", "사진을"),
             f"2{sp(p)}×2¹⁰÷2{sp(q)}=2{sp(e)}", f"{pw(2,e)}개", "지수법칙(×÷)", xdef="x 없이 지수법칙")


def m21_2_4(r):
    while True:
        c1, a1, b1 = r.randint(2, 5), r.randint(1, 3), r.randint(1, 2)
        c2, a2, b2 = r.randint(2, 4), r.randint(1, 2), r.randint(1, 3)
        if (a1, b1) != (a2, b2):
            break
    A = (c1 * c2, a1 + a2, b1 + b2)
    st = r.choice(["직사각형 모양의 꽃밭", "직사각형 모양의 액자", "직사각형 모양의 텃밭"])
    w, h = mono(c1, a1, b1), mono(c2, a2, b2)
    if r.random() < 0.5:
        return P(f"가로의 길이가 {w}, 세로의 길이가 {h}인 {J(st,'이가')} 있습니다. 이 {st.split()[-1]}의 넓이를 식으로 나타내세요.",
                 f"{mono(c1,a1,b1,html=False)}×{mono(c2,a2,b2,html=False)}={mono(*A,html=False)}", mono(*A), "단항식의 곱셈",
                 rect_fig(w, h), xdef="x 없이 식 계산")
    return P(f"넓이가 {mono(*A)}인 {st}의 가로의 길이가 {w}입니다. 세로의 길이를 식으로 나타내세요.",
             f"{mono(*A,html=False)}÷{mono(c1,a1,b1,html=False)}={mono(c2,a2,b2,html=False)}", h, "단항식의 나눗셈",
             rect_fig(w, "?"), xdef="x 없이 식 계산")


def m21_2_5(r):
    a, b = r.randint(5, 15), r.randint(5, 15)
    if a == b:
        b += 2
    k = r.choice([1, 1, 3, 7])
    n = pow(2, a) * pow(5, b) * k
    t = min(a, b)
    rest = (pow(2, a - t) * pow(5, b - t)) * k
    head = f"2{sp(a)}×5{sp(b)}" + (f"×{k}" if k > 1 else "")
    st = r.choice(["수학 퀴즈에 나온 수", "칠판에 적힌 수", "계산기로 계산하기 어려운 수"])
    last = str(k) if k > 1 else str(b)
    return P(f"{st} {pw(2,a)}×{pw(5,b)}{'×'+str(k) if k>1 else ''}{J(last,'은는')[-1]} 몇 자리 자연수일까요?",
             f"{head}={rest}×10{sp(t)}", f"{len(str(n))}자리", "자릿수 구하기", xdef="10의 거듭제곱 찾기")


def m21_2_6(r):
    if r.random() < 0.5:
        a = r.randint(6, 12); b = r.randint(2, a - 2)
        who = nm(r)
        return P(f"종이를 반으로 접으면 겹쳐진 종이는 2장이 됩니다. {J(who,'은는')} 종이를 {a}번, 동생은 {b}번 접었습니다. {who}의 종이 겹 수는 동생의 몇 배일까요?",
                 f"2{sp(a)}÷2{sp(b)}=2{sp(a-b)}={2**(a-b)}", f"{pw(2,a-b)}={2**(a-b)}배", "지수법칙(÷)", xdef="x 없이 지수법칙")
    n = r.randint(3, 8)
    st = r.choice(["정사각형 모양의 종이를", "정사각형 모양의 땅을", "정사각형 모양의 타일을"])
    return P(f"{st} 4개의 작은 정사각형으로 나누고, 나누어진 정사각형을 다시 4개씩 나누는 일을 반복합니다. {n}번 나누면 작은 정사각형은 2의 몇 제곱 개일까요?",
             f"4{sp(n)}=(2²){sp(n)}=2{sp(2*n)}", f"{pw(2,2*n)}개", "지수법칙(괄호)", xdef="x 없이 지수법칙")


# ===================== Part 3 다항식의 계산 =====================
def m21_3_1(r):
    p, q, s, t = r.randint(1, 5), r.randint(1, 4), r.randint(1, 4), r.randint(1, 4)
    a, b = r.randint(2, 9), r.randint(1, 6)
    W, H = poly([(p, 1, 0), (q, 0, 1)]), poly([(s, 1, 0), (-t, 0, 1)])
    if s * a - t * b <= 0:
        H = poly([(s, 1, 0), (t, 0, 1)]); t = -t
    per = [(2 * (p + s), 1, 0), (2 * (q - t), 0, 1)]
    val = 2 * (p * a + q * b + s * a - t * b)
    st = r.choice(["꽃밭", "액자", "운동장", "게시판"])
    return P(f"가로의 길이가 ({W})m, 세로의 길이가 ({H})m인 직사각형 모양의 {J(st,'이가')} 있습니다. 둘레를 식으로 나타내고, a={a}, b={b}일 때의 값을 구하세요.",
             f"2{{({poly([(p,1,0),(q,0,1)],False)})+({poly([(s,1,0),(-t,0,1)],False)})}}={poly(per,False)}", f"({poly(per)})m, {val}m", "다항식 덧셈",
             rect_fig(f"({W})m", f"({H})m"), xdef="x 없이 식 계산")


def m21_3_2(r):
    k, s, t = r.randint(2, 5), r.randint(1, 4), r.randint(1, 5)
    a, b = r.randint(2, 6), r.randint(1, 5)
    A = [(k * s, 2, 0), (k * t, 1, 1)]
    st = r.choice(["텃밭", "화단", "주차장", "수영장 바닥"])
    return P(f"가로의 길이가 {k}a cm, 세로의 길이가 ({poly([(s,1,0),(t,0,1)])})cm인 직사각형 모양의 {st}의 넓이를 식으로 나타내고, a={a}, b={b}일 때의 값을 구하세요.",
             f"{k}a×({poly([(s,1,0),(t,0,1)],False)})={poly(A,False)}", f"({poly(A)})cm², {k*a*(s*a+t*b)}cm²", "단항식×다항식",
             rect_fig(f"{k}a", f"{poly([(s,1,0),(t,0,1)])}"), xdef="x 없이 식 계산")


def m21_3_3(r):
    while True:
        B = (r.randint(-5, 5), r.randint(-5, 5), r.randint(-6, 6))
        W = (r.randint(-6, 6), r.randint(-6, 6), r.randint(-8, 8))
        if 0 not in B[:2] and 0 not in W[:2]:
            break
    tB = [(B[0], 1, 0), (B[1], 0, 1), (B[2], 0, 0)]
    tW = [(W[0], 1, 0), (W[1], 0, 1), (W[2], 0, 0)]
    if r.random() < 0.5:
        C = [(W[i] + 2 * B[i], *tB[i][1:]) for i in range(3)]
        q = f"어떤 식에 {J(poly(tB,va='x',vb='y'),'을를')} 더해야 할 것을 잘못하여 뺐더니 {J(poly(tW,va='x',vb='y'),'이가')} 되었습니다. 바르게 계산한 식을 구하세요."
        eq = f"어떤 식=({poly(tW,False,'x','y')})+({poly(tB,False,'x','y')}), 바른 식=어떤 식+({poly(tB,False,'x','y')})"
    else:
        C = [(W[i] - 2 * B[i], *tB[i][1:]) for i in range(3)]
        q = f"어떤 식에서 {J(poly(tB,va='x',vb='y'),'을를')} 빼야 할 것을 잘못하여 더했더니 {J(poly(tW,va='x',vb='y'),'이가')} 되었습니다. 바르게 계산한 식을 구하세요."
        eq = f"어떤 식=({poly(tW,False,'x','y')})-({poly(tB,False,'x','y')}), 바른 식=어떤 식-({poly(tB,False,'x','y')})"
    return P(q, eq, poly(C, va="x", vb="y"), "잘못 계산한 식", xdef="어떤 식을 A")


def m21_3_4(r):
    a, b = r.randint(2, 6), r.randint(1, 5)
    if r.random() < 0.5:
        p, q, h = 2 * r.randint(1, 3), 2 * r.randint(1, 3), r.randint(2, 5)
        base = poly([(p, 1, 0), (q, 0, 1)])
        A = [(p * h // 2, 2, 0), (q * h // 2, 1, 1)]
        st = r.choice(["삼각형 모양의 깃발", "삼각형 모양의 꽃밭", "삼각형 모양의 표지판"])
        return P(f"밑변의 길이가 ({base})cm, 높이가 {h}a cm인 {st}이 있습니다. 넓이를 식으로 나타내고, a={a}, b={b}일 때의 값을 구하세요.",
                 f"½×({poly([(p,1,0),(q,0,1)],False)})×{h}a={poly(A,False)}", f"({poly(A)})cm², {(p*a+q*b)*h*a//2}cm²", "넓이 식",
                 tri_svg(f"({base})cm", f"{h}a cm"), xdef="x 없이 식 계산")
    p, q, h = r.randint(1, 4), r.randint(1, 4), 2 * r.randint(1, 3)
    A = [(h // 2 * (p + q), 1, 1), (h // 2, 0, 2)]
    return P(f"윗변 {mono(p,1,0)} cm, 아랫변 ({poly([(q,1,0),(1,0,1)])})cm, 높이 {h}b cm인 사다리꼴 모양의 땅의 넓이를 식으로 나타내고, a={a}, b={b}일 때의 값을 구하세요.",
             f"½×{{{mono(p,1,0)}+({poly([(q,1,0),(1,0,1)],False)})}}×{h}b={poly(A,False)}", f"({poly(A)})cm², {(p*a+q*a+b)*h*b//2}cm²", "넓이 식", xdef="x 없이 식 계산")


def m21_3_5(r):
    k = r.choice([0, 1, 2])
    if k == 0:
        L, x = r.randrange(20, 61, 2), r.randint(3, 9)
        if L // 2 - x <= 0:
            L = 2 * x + 10
        return P(f"둘레의 길이가 L cm인 직사각형의 가로가 x cm일 때, 세로 y cm를 L, x의 식으로 나타내세요. 또 L={L}, x={x}일 때 y의 값을 구하세요.",
                 f"L=2(x+y), y=L/2-x, y={L}/2-{x}", f"y=<span class=\"fr\"><span>L</span><span>2</span></span>-x, {L//2-x}cm", "등식의 변형", xdef="세로를 y")
    if k == 1:
        C = r.choice([5, 10, 15, 20, 25, 30, 35, 40])
        Fh = 9 * C // 5 + 32
        return P(f"화씨온도 F℉와 섭씨온도 C℃ 사이에는 F=1.8C+32인 관계가 있습니다. C를 F의 식으로 나타내고, 화씨 {Fh}℉는 섭씨 몇 ℃인지 구하세요.",
                 f"1.8C=F-32, C=5(F-32)/9, {Fh}=1.8x+32", f"C=<span class=\"fr\"><span>5(F-32)</span><span>9</span></span>, {C}℃", "등식의 변형", xdef="섭씨온도를 x")
    h, a, b = r.choice([2, 4, 6]), r.randint(3, 9), r.randint(4, 12)
    S = (a + b) * h // 2
    if (a + b) * h % 2:
        h = 4; S = (a + b) * 2
    return P(f"사다리꼴의 넓이 S는 S=<span class=\"fr\"><span>1</span><span>2</span></span>(a+b)h입니다. b를 S, a, h의 식으로 나타내고, S={S}, a={a}, h={h}일 때 b의 값을 구하세요.",
             f"b=2S/h-a, {S}=1/2×({a}+x)×{h}", f"b=<span class=\"fr\"><span>2S</span><span>h</span></span>-a, {b}", "등식의 변형", xdef="아랫변을 x")


def m21_3_6(r):
    p, q, s, t = r.randint(1, 4), r.randint(1, 4), r.randint(1, 3), r.randint(1, 3)
    a, b = r.randint(2, 5), r.randint(1, 4)
    V = [(p * q * s, 2, 1), (p * q * t, 1, 2)]
    H = poly([(s, 1, 0), (t, 0, 1)])
    st = r.choice(["직육면체 모양의 상자", "직육면체 모양의 수조", "직육면체 모양의 물통"])
    return P(f"부피가 ({poly(V)})cm³인 {st}의 밑면의 가로는 {mono(p,1,0)} cm, 세로는 {mono(q,0,1)} cm입니다. 높이를 식으로 나타내고, a={a}, b={b}일 때의 값을 구하세요.",
             f"({poly(V,False)})÷({p}a×{q}b)={poly([(s,1,0),(t,0,1)],False)}".replace("(1a×", "(a×").replace("×1b)", "×b)"), f"({H})cm, {s*a+t*b}cm", "다항식÷단항식",
             box_svg(f"{mono(p,1,0)}cm", f"{mono(q,0,1)}cm", "?"), xdef="x 없이 식 계산")


# ===================== Part 4 일차부등식 활용 ① =====================
def m21_4_1(r):
    while True:
        st = r.choice([("초콜릿", "개", "포장 상자", 500, 3000), ("장미", "송이", "포장비", 1000, 4000), ("공책", "권", "배송비", 2000, 4000)])
        a = r.randrange(800, 2501, 100); c = r.randrange(st[3], st[4] + 1, 500); T = r.randrange(10000, 30001, 1000)
        n = (T - c) // a
        if 3 <= n <= 30:
            break
    return P(f"1{st[1]}에 {N(a)}원인 {st[0]}을 사고, {st[2]} {N(c)}원을 더 내려고 합니다. 전체 금액이 {N(T)}원 이하가 되게 하려면 {st[0]}은 최대 몇 {st[1]} 살 수 있을까요?".replace("장미을", "장미를").replace("장미은", "장미는"),
             f"{a}x+{c}≤{T}", f"{n}{st[1]}", "최대 개수", xdef=f"{st[0]} x{st[1]}")


def m21_4_2(r):
    while True:
        st = r.choice([("엘리베이터", "사람", 55, 80, "상자", 15, 30, [500, 600, 700]),
                       ("트럭", "운전기사", 60, 90, "쌀 포대", 20, 40, [1000, 1500, 2000]),
                       ("보트", "사람", 50, 75, "짐", 10, 25, [300, 400, 500])])
        W, w, b = r.choice(st[7]), r.randint(st[2], st[3]), r.randint(st[5], st[6])
        n = (W - w) // b
        if (W - w) % b:
            break
    return P(f"최대 {W}kg까지 실을 수 있는 {st[0]}에 몸무게 {w}kg인 {J(st[1],'이가')} 한 개에 {b}kg인 {J(st[4],'을를')} 싣고 타려고 합니다. {J(st[4],'은는')} 최대 몇 개까지 실을 수 있을까요?",
             f"{w}+{b}x≤{W}", f"{n}개", "최대 개수", xdef=f"{st[4]} x개")


def m21_4_3(r):
    while True:
        st = r.choice([("어른", "어린이", "명", "공연 표", 10000, 20000, 4000, 9000),
                       ("배", "사과", "개", "과일", 2000, 3500, 800, 1500),
                       ("볼펜", "연필", "자루", "필기구", 1000, 2000, 300, 800)])
        a, b = r.randrange(st[4], st[5] + 1, 500), r.randrange(st[6], st[7] + 1, 100)
        n = r.randint(8, 20); T = r.randrange(b * n + a, a * n, 1000) if a * n - b * n > 2000 else 0
        if T <= 0:
            continue
        x = (T - b * n) // (a - b)
        if 1 <= x < n:
            break
    A, B = st[0], st[1]
    return P(f"{J(A,'은는')} 1{st[2]}에 {N(a)}원, {J(B,'은는')} 1{st[2]}에 {N(b)}원입니다. {J(A,'과와')} {J(B,'을를')} 합하여 {n}{st[2]}를 사는데 {N(T)}원 이하로 사려면 {J(A,'은는')} 최대 몇 {st[2]}일까요?".replace("명를", "명을"),
             f"{a}x+{b}({n}-x)≤{T}", f"{x}{st[2]}", "예산 안 개수", xdef=f"{st[0]} x{st[2]}")


def m21_4_4(r):
    if r.random() < 0.5:
        while True:
            a, b = r.randrange(5000, 20001, 1000), r.randrange(2000, 6001, 1000)
            c, d = r.randrange(20000, 50001, 1000), r.randrange(500, 2001, 500)
            if c > a and b > d and (c - a) % (b - d):
                break
        x = (c - a) // (b - d) + 1
        e, y = nm(r, 2)
        return P(f"현재 {J(e,'은는')} {N(a)}원, {J(y,'은는')} {N(c)}원을 저금했습니다. 앞으로 매주 {J(e,'은는')} {N(b)}원, {J(y,'은는')} {N(d)}원씩 저금하면 몇 주 후부터 {e}의 저금액이 더 많아질까요?",
                 f"{a}+{b}x>{c}+{d}x", f"{x}주 후", "저금(비교)", xdef="x주 후")
    while True:
        a, b, T = r.randrange(5000, 30001, 1000), r.randrange(3000, 10001, 1000), r.randrange(80000, 200001, 10000)
        if T > a and (T - a) % b:
            break
    x = (T - a) // b + 1
    who = nm(r)
    goal = r.choice(["자전거", "운동화", "태블릿 펜", "게임기"])
    return P(f"{J(who,'은는')} 현재 {N(a)}원이 있고, 매달 {N(b)}원씩 저금합니다. {N(T)}원짜리 {J(goal,'을를')} 사려면 저금액이 {N(T)}원 이상이어야 합니다. 몇 달 후부터 살 수 있을까요?",
             f"{a}+{b}x≥{T}", f"{x}달 후", "저금(목표)", xdef="x달 후")


def m21_4_5(r):
    if r.random() < 0.5:
        a, Pp = r.randint(2, 8), r.randrange(40, 121, 2)
        x = (Pp - 2 * a) // 4
        st = r.choice(["직사각형 모양의 꽃밭", "직사각형 모양의 울타리", "직사각형 모양의 액자"])
        return P(f"가로의 길이가 세로의 길이보다 {a}m 긴 {st}을 만들려고 합니다. 둘레가 {Pp}m 이하가 되게 하려면 세로의 길이는 최대 몇 m일까요? (자연수)".replace("울타리을", "울타리를").replace("액자을", "액자를"),
                 f"2{{x+(x+{a})}}≤{Pp}", f"{x}m", "도형(둘레)", rect_fig("(x+" + str(a) + ")m", "x m"), xdef="세로 x m")
    S = r.randint(40, 150)
    k = r.choice(["짝수", "홀수", "자연수"])
    if k == "자연수":
        x = (S - 3) // 3
        return P(f"연속하는 세 자연수의 합이 {S} 이하일 때, 이러한 세 자연수 중 가장 큰 세 수를 구하세요.",
                 f"x+(x+1)+(x+2)≤{S}", f"{x}, {x+1}, {x+2}", "연속하는 수", xdef="가장 작은 수 x")
    x = (S - 6) // 3
    want = 0 if k == "짝수" else 1
    while x % 2 != want:
        x -= 1
    return P(f"연속하는 세 {k}의 합이 {S} 이하일 때, 이러한 세 {k} 중 가장 큰 세 수를 구하세요.",
             f"x+(x+2)+(x+4)≤{S}", f"{x}, {x+2}, {x+4}", "연속하는 수", xdef=f"가장 작은 {k} x")


def m21_4_6(r):
    while True:
        a, b, n = r.randrange(1000, 3001, 500), r.randrange(300, 1001, 100), r.randint(3, 8)
        T = r.randrange(10000, 30001, 1000)
        x = (T - a * n) // b
        if x >= 2 and T > a * n:
            break
    who = nm(r)
    st = r.choice([("떡볶이", "인분", "튀김", "개"), ("김밥", "줄", "어묵", "개"), ("햄버거", "개", "감자튀김", "봉지")])
    return P(f"{J(who,'은는')} {N(T)}원으로 1{st[1]}에 {N(a)}원인 {J(st[0],'을를')} {n}{st[1]} 사고, 남은 돈으로 {N(b)}원짜리 {J(st[2],'을를')} 사려고 합니다. {J(st[2],'은는')} 최대 몇 {st[3]} 살 수 있을까요?",
             f"{a}×{n}+{b}x≤{T}", f"{x}{st[3]}", "예산 안 개수", xdef=f"{st[2]} x{st[3]}")


# ===================== Part 5 일차부등식 활용 ② =====================
def m21_5_1(r):
    if r.random() < 0.5:
        while True:
            base, b, c = r.randrange(5000, 15001, 1000), r.randint(5, 20) * 10, r.randint(25, 50) * 10
            if c > b and base % (c - b):
                break
        x = base // (c - b) + 1
        return P(f"요금제 A는 기본요금 {N(base)}원에 1분당 {b}원, 요금제 B는 기본요금 없이 1분당 {c}원입니다. 한 달에 몇 분 이상 통화해야 A가 더 저렴할까요? (자연수)",
                 f"{base}+{b}x<{c}x", f"{x}분", "요금 비교", xdef="통화 시간 x분")
    while True:
        a, M, b = r.randrange(5000, 12001, 1000), r.randrange(20000, 60001, 5000), r.randrange(1000, 4001, 1000)
        if a > b and M % (a - b):
            break
    x = M // (a - b) + 1
    st = r.choice(["수영장", "헬스장", "볼링장", "탁구장"])
    return P(f"{st}의 1회 이용료는 {N(a)}원입니다. 한 달 회원권은 {N(M)}원이고, 회원은 1회 이용료로 {N(b)}원만 냅니다. 한 달에 몇 번 이상 이용하면 회원권이 더 유리할까요?",
             f"{a}x>{M}+{b}x", f"{x}번", "요금 비교", xdef="이용 횟수 x번")


def m21_5_2(r):
    while True:
        a = r.randrange(1500, 5001, 100); b = a - r.randrange(200, 1001, 100); c = r.choice([2500, 3000, 3500, 4000])
        if c % (a - b):
            break
    x = c // (a - b) + 1
    st = r.choice(["생수 한 묶음", "휴지 한 팩", "공책 한 권", "라면 한 봉지"])
    return P(f"{st}이 동네 가게에서는 {N(a)}원, 인터넷 쇼핑몰에서는 {N(b)}원입니다. 인터넷으로 사면 배송비 {N(c)}원이 듭니다. 몇 개 이상 사야 인터넷이 더 저렴할까요?".replace("권이", "권이").replace("묶음이", "묶음이").replace("봉지이", "봉지가"),
             f"{b}x+{c}<{a}x", f"{x}개", "가격 비교", xdef="사는 개수 x개")


def m21_5_3(r):
    k = r.choice([3, 4])
    while True:
        s = [r.randint(60, 95) for _ in range(k)]; m = r.choice([75, 80, 85, 90])
        need = (k + 1) * m - sum(s)
        if 60 < need <= 100:
            break
    who = nm(r)
    st = r.choice(["수학 시험", "영어 단어 시험", "줄넘기 기록 평가"])
    return P(f"{J(who,'은는')} {st}에서 {', '.join(str(v)+'점' for v in s)}을 받았습니다. 다음 시험까지 {k+1}번의 평균이 {m}점 이상이 되려면 다음 시험에서 몇 점 이상 받아야 할까요?",
             f"({'+'.join(map(str,s))}+x)/{k+1}≥{m}", f"{need}점", "평균", table_rows_html([["회"] + [str(i+1) for i in range(k)] + [str(k+1)], ["점수"] + [str(v) for v in s] + ["?"]]),
             xdef="다음 점수 x점")


def m21_5_4(r):
    while True:
        T, m, a = r.choice([30, 40, 50, 60]), r.choice([10, 15, 20]), r.choice([50, 60, 70, 80])
        if T > m:
            break
    x = a * (T - m) // 2
    who = nm(r)
    st = r.choice(["기차역", "버스 터미널", "공항"])
    shop = r.choice(["편의점", "빵집", "서점"])
    return P(f"{J(who,'은는')} {st}에서 출발까지 {T}분이 남아, 분속 {a}m로 걸어서 {shop}에 다녀오려고 합니다. 물건을 사는 데 {m}분이 걸린다면 {shop}까지의 거리는 최대 몇 m일까요?",
             f"x/{a}+{m}+x/{a}≤{T}", f"{N(x)}m", "거리(왕복)", xdef="편도 거리 x m")


def m21_5_5(r):
    while True:
        a, b = r.choice([(2, 3), (3, 4), (3, 6), (4, 6), (2, 4), (4, 5), (3, 5), (2, 6), (3, 5), (4, 8)])
        d = r.randint(2, 12)
        t = Fraction(d, a) + Fraction(d, b)
        if (t * 60).denominator == 1 and (t * 4).denominator == 1 and t <= 4:
            break
    st = r.choice([("등산을 하려고 합니다. 올라갈 때는", "내려올 때는"), ("산책을 하려고 합니다. 갈 때는", "돌아올 때는"),
                   ("자전거 길을 걸으려고 합니다. 갈 때는", "돌아올 때는")])
    return P(f"{st[0]} 시속 {a}km, {st[1]} 같은 길을 시속 {b}km로 걸어서 전체 {hm(t)} 이내로 다녀오려고 합니다. 최대 몇 km 지점까지 갔다 올 수 있을까요?",
             f"x/{a}+x/{b}≤{Fp(t)}", f"{d}km", "거리·속력·시간", xdef="갈 거리 x km")


def m21_5_6(r):
    while True:
        a, b, W = r.choice([8, 10, 12, 15, 20]), r.choice([4, 5, 6, 8, 10]), r.choice([100, 200, 300, 400, 500])
        if a > b and (a * W) % b == 0:
            break
    x = a * W // b - W
    return P(f"{a}%의 소금물 {W}g에 물을 더 넣어 농도가 {b}% 이하인 소금물을 만들려고 합니다. 물을 최소 몇 g 넣어야 할까요?",
             f"{a}/100×{W}≤{b}/100×({W}+x)", f"{x}g", "농도", xdef="넣는 물 x g")


# ===================== Part 6 연립일차방정식 활용 ① =====================
def m21_6_1(r):
    st = r.choice([("닭", "토끼", "마리", "다리", 2, 4), ("자전거", "세발자전거", "대", "바퀴", 2, 3), ("오토바이", "자동차", "대", "바퀴", 2, 4)])
    x, y = r.randint(3, 20), r.randint(3, 20)
    return P(f"{st[0]}와 {st[1]}가 모두 {x+y}{st[2]} 있고, {st[3]} 수의 합은 {st[4]*x+st[5]*y}개입니다. {st[0]}와 {st[1]}는 각각 몇 {st[2]}일까요?".replace("닭와", "닭과"),
             f"x+y={x+y}, {st[4]}x+{st[5]}y={st[4]*x+st[5]*y}", f"{st[0]} {x}{st[2]}, {st[1]} {y}{st[2]}", "다리·바퀴 수",
             xdef=f"{st[0][:3]} x, {st[1][:3]} y")


def m21_6_2(r):
    st = r.choice([("놀이공원 입장료", "어른", "어린이", 5000, 12000, 2000, 4000), ("박물관 입장료", "어른", "청소년", 3000, 6000, 1000, 2500),
                   ("영화 관람료", "어른", "어린이", 10000, 15000, 6000, 8000)])
    a, b = r.randrange(st[3], st[4] + 1, 500), r.randrange(st[5], st[6] + 1, 500)
    x, y = r.randint(2, 8), r.randint(2, 10)
    T = a * x + b * y
    return P(f"{st[0]}가 {J(st[1],'은는')} {N(a)}원, {J(st[2],'은는')} {N(b)}원입니다. {x+y}명이 입장하고 {N(T)}원을 냈다면 {J(st[1],'과와')} {J(st[2],'은는')} 각각 몇 명일까요?",
             f"x+y={x+y}, {a}x+{b}y={T}", f"{st[1]} {x}명, {st[2]} {y}명", "개수와 가격", xdef=f"{st[1]} x, {st[2]} y")


def m21_6_3(r):
    if r.random() < 0.5:
        x, y = r.randint(4, 15), r.randint(2, 9)
        who = nm(r)
        return P(f"농구 경기에서 {J(who,'은는')} 2점슛과 3점슛을 합하여 {x+y}골을 넣어 {2*x+3*y}점을 얻었습니다. 2점슛과 3점슛은 각각 몇 골일까요?",
                 f"x+y={x+y}, 2x+3y={2*x+3*y}", f"2점슛 {x}골, 3점슛 {y}골", "점수", xdef="2점 x, 3점 y")
    while True:
        a, b, n = r.choice([3, 4, 5, 10]), r.choice([1, 2]), r.choice([10, 15, 20])
        x = r.randint(n // 2, n); y = n - x
        S = a * x - b * y
        if y > 0 and S > 0:
            break
    who = nm(r)
    return P(f"퀴즈 대회에서 한 문제를 맞히면 {a}점을 얻고, 틀리면 {b}점을 잃습니다. {J(who,'은는')} {n}문제를 모두 풀어 {S}점을 얻었습니다. 맞힌 문제와 틀린 문제는 각각 몇 개일까요?",
             f"x+y={n}, {a}x-{'' if b == 1 else b}y={S}", f"맞힌 문제 {x}개, 틀린 문제 {y}개", "점수", xdef="맞힘 x, 틀림 y")


def m21_6_4(r):
    st = r.choice([("사과", "배", "개", 500, 1500, 800, 2500), ("김밥", "라면", "개", 2000, 4000, 3000, 5000), ("연필", "공책", "개", 300, 800, 1000, 2000)])
    while True:
        x, y = r.randrange(st[3], st[4] + 1, 100), r.randrange(st[5], st[6] + 1, 100)
        p, q, s, t = r.randint(1, 4), r.randint(1, 4), r.randint(1, 4), r.randint(1, 4)
        if p * t != q * s:
            break
    return P(f"{st[0]} {p}개와 {st[1]} {q}개의 값은 {N(p*x+q*y)}원이고, {st[0]} {s}개와 {st[1]} {t}개의 값은 {N(s*x+t*y)}원입니다. {st[0]} 1개와 {st[1]} 1개의 값을 각각 구하세요.",
             f"{lin(p,0)}+{q}y={p*x+q*y}, {lin(s,0)}+{t}y={s*x+t*y}".replace("+1y", "+y"), f"{st[0]} {N(x)}원, {st[1]} {N(y)}원", "가격",
             xdef=f"{st[0]} x원, {st[1]} y원"[:12])


def m21_6_5(r):
    c1, c2 = r.choice([(100, 500), (50, 100), (10, 100), (500, 1000)])
    x, y = r.randint(3, 20), r.randint(2, 12)
    return P(f"저금통에 {N(c1)}원짜리와 {N(c2)}원짜리 {'동전과 지폐' if c2 == 1000 else '동전'}{'가' if c2 == 1000 else '이'} 모두 {x+y}개 들어 있고, 금액은 {N(c1*x+c2*y)}원입니다. 각각 몇 개일까요?",
             f"x+y={x+y}, {c1}x+{c2}y={c1*x+c2*y}", f"{N(c1)}원 {x}개, {N(c2)}원 {y}개", "동전", xdef="각 개수 x, y")


def m21_6_6(r):
    if r.random() < 0.5:
        y, d = r.randint(40, 120), r.randint(2, 12)
        x = y + d
        st = r.choice(["어느 학년 학생", "어느 마을 주민", "어느 동아리 회원"])
        return P(f"{st}은 모두 {x+y}명이고, 남자는 여자보다 {d}명 많습니다. 남자와 여자는 각각 몇 명일까요?",
                 f"x+y={x+y}, x-y={d}", f"남자 {x}명, 여자 {y}명", "두 수", xdef="남 x명, 여 y명")
    while True:
        y, k, m = r.randint(5, 15), r.randint(2, 12), r.choice([2, 3])
        x = m * (y + k) - k
        if 25 <= x - y and x <= 55:
            break
    who = r.choice([("아버지", "아들"), ("어머니", "딸"), ("삼촌", "조카")])
    return P(f"현재 {J(who[0],'과와')} {who[1]}의 나이의 합은 {x+y}살입니다. {k}년 후에는 {who[0]}의 나이가 {who[1]} 나이의 {m}배가 됩니다. 현재 {who[0]}의 나이는 몇 살일까요?",
             f"x+y={x+y}, x+{k}={m}(y+{k})", f"{x}살", "나이", xdef=f"{who[0]} x, {who[1]} y")


# ===================== Part 7 연립일차방정식 활용 ② =====================
def m21_7_1(r):
    a = r.randint(1, 7); b = r.randint(a + 1, 9)
    if r.random() < 0.5:
        return P(f"두 자리 자연수가 있습니다. 각 자리 숫자의 합은 {a+b}이고, 십의 자리와 일의 자리 숫자를 바꾼 수는 처음 수보다 {9*(b-a)}만큼 큽니다. 처음 수를 구하세요.",
                 f"x+y={a+b}, (10y+x)-(10x+y)={9*(b-a)}", f"{10*a+b}", "자릿수", xdef="십의 자리 x, 일 y")
    a, b = b, a
    return P(f"두 자리 자연수가 있습니다. 십의 자리 숫자는 일의 자리 숫자보다 {a-b} 크고, 자리를 바꾼 수는 처음 수보다 {9*(a-b)}만큼 작습니다. 각 자리 숫자의 합이 {a+b}일 때 처음 수는?",
             f"x+y={a+b}, x-y={a-b}", f"{10*a+b}", "자릿수", xdef="십의 자리 x, 일 y")


def m21_7_2(r):
    a, b = r.choice([(3, 6), (4, 8), (4, 6), (3, 9), (2, 6), (4, 10), (2, 4)])
    while True:
        t1, t2 = r.choice([1, 2, Fraction(1, 2)]), r.choice([Fraction(1, 2), 1, Fraction(3, 2)])
        x, y = a * t1, b * t2
        if Fraction(x).denominator == 1 and Fraction(y).denominator == 1:
            x, y = int(x), int(y); break
    who = nm(r)
    st = r.choice([("걷다가", "뛰었더니", "걸은"), ("자전거를 타다가", "걸었더니", "자전거로 간")])
    if st[0].startswith("자전거"):
        a, b = max(a, b) * 2, min(a, b)
        while True:
            t1, t2 = r.choice([Fraction(1, 2), 1]), r.choice([Fraction(1, 2), 1])
            x, y = a * t1, b * t2
            if Fraction(x).denominator == 1 and Fraction(y).denominator == 1:
                x, y = int(x), int(y); break
    return P(f"{J(who,'은는')} {x+y}km 떨어진 곳까지 시속 {a}km로 {st[0]} 도중에 시속 {b}km로 {st[1]} 모두 {hm(t1+t2)}이 걸렸습니다. {st[2]} 거리는 몇 km일까요?",
             f"x+y={x+y}, x/{a}+y/{b}={Fp(Fraction(t1)+t2)}", f"{x}km", "거리·속력·시간", xdef=f"{st[2][:2]} x, 나중 y")


def m21_7_3(r):
    while True:
        a, b = r.randint(3, 8), r.randint(10, 16); x, y = r.randrange(100, 501, 100), r.randrange(100, 501, 100)
        if (a * x + b * y) % (x + y) == 0:
            break
    c = (a * x + b * y) // (x + y)
    st = r.choice(["소금물", "설탕물"])
    return P(f"{a}%의 {st}과 {b}%의 {st}을 섞어서 {c}%의 {st} {x+y}g을 만들었습니다. {a}%의 {st}과 {b}%의 {st}은 각각 몇 g 섞었을까요?",
             f"x+y={x+y}, {a}/100·x+{b}/100·y={c}/100×{x+y}", f"{a}%: {x}g, {b}%: {y}g", "농도", xdef="연한 x, 진한 y")


def m21_7_4(r):
    while True:
        p, q = r.choice([5, 10, 20]), r.choice([5, 10, 20])
        x, y = r.randrange(100, 401, 20), r.randrange(100, 401, 20)
        if (x * p) % 100 == 0 and (y * q) % 100 == 0 and x * p != y * q:
            break
    d = x * p // 100 - y * q // 100
    st = r.choice([("학생", "남학생", "여학생", "명"), ("회원", "남자 회원", "여자 회원", "명"), ("관람객", "어른", "어린이", "명")])
    ch = f"{d}{st[3]} 늘었습니다" if d > 0 else f"{-d}{st[3]} 줄었습니다"
    return P(f"작년 {st[0]}은 {x+y}{st[3]}이었습니다. 올해는 작년보다 {st[1]}이 {p}% 늘고 {st[2]}이 {q}% 줄어 전체가 {ch}. 올해 {st[1]} 수를 구하세요.".replace("어른이", "어른이").replace("어린이이", "어린이가"),
             f"x+y={x+y}, {p}/100·x-{q}/100·y={d}", f"{x + x*p//100}{st[3]}", "증가와 감소", xdef=f"작년 {st[1][:3]} x, y")


def m21_7_5(r):
    a, b = r.choice([(2, 3), (3, 4), (2, 4), (3, 5), (4, 6)])
    x, y = a * r.randint(1, 3), b * r.randint(1, 3)
    t1, t2 = Fraction(x, a), Fraction(y, b)
    if t1 + t2 > 5:
        x, y = a, b; t1, t2 = Fraction(1), Fraction(1)
    return P(f"등산을 할 때 올라갈 때는 시속 {a}km, 내려올 때는 다른 길로 시속 {b}km로 걸어서 모두 {hm(t1+t2)}이 걸렸습니다. 걸은 거리가 모두 {x+y}km일 때 올라간 거리는?",
             f"x+y={x+y}, x/{a}+y/{b}={Fp(t1+t2)}", f"{x}km", "거리·속력·시간", xdef="올라감 x, 내려옴 y")


def m21_7_6(r):
    while True:
        p, q = r.choice([10, 20, 30]), r.choice([10, 20, 25])
        x, y = r.randrange(10000, 40001, 1000), r.randrange(10000, 40001, 1000)
        if x * p % 100 == 0 and y * q % 100 == 0 and x != y:
            break
    S = x * (100 - p) // 100 + y * (100 - q) // 100
    st = r.choice([("티셔츠", "바지"), ("운동화", "가방"), ("모자", "점퍼")])
    return P(f"{st[0]}와 {st[1]}의 정가의 합은 {N(x+y)}원입니다. {st[0]}는 {p}%, {st[1]}는 {q}% 할인하여 두 개를 {N(S)}원에 샀습니다. {st[0]}의 정가는?".replace("가방는", "가방은").replace("점퍼는", "점퍼는").replace("운동화와", "운동화와"),
             f"x+y={x+y}, {100-p}/100·x+{100-q}/100·y={S}", f"{N(x)}원", "할인", xdef=f"{st[0]} x, {st[1]} y"[:12])


# ===================== Part 8 일차함수와 그래프 =====================
def m21_8_1(r):
    a, b = r.choice([-4, -3, -2, 2, 3, 4, 5]), r.randint(-6, 10)
    s = r.choice([1, 2])
    xs = [0, s, 2 * s, 3 * s]
    k = r.randint(5, 10)
    return P(f"표는 일차함수 y=ax+b에서 x의 값에 따른 y의 값을 나타낸 것입니다. 기울기 a와 y절편 b를 구하고, x={k}일 때 y의 값을 구하세요.",
             f"a=(y의 증가량)/(x의 증가량)={a*s}/{s}={a}, y={lin(a,b)}, y={a}×{k}+{S(b)}",
             f"a={a}, b={b}, y={a*k+b}", "기울기(표)", table_rows_html([["x"] + [str(v) for v in xs], ["y"] + [str(a * v + b) for v in xs]]),
             xdef="표에서 증가량 읽기")


def m21_8_2(r):
    if r.random() < 0.5:
        b = r.choice([2, 4, 6]); a = Fraction(r.choice([1, 2, 3]), r.choice([1, 2]))
        while (a * 4).denominator != 1:
            a = Fraction(1, 1)
        xs = [0, 2, 4]
        ys = [int(b + a * v) for v in xs]
        return P("그래프는 일차함수 y=ax+b의 그래프입니다. 이 그래프의 기울기와 y절편을 구하고, 일차함수의 식을 쓰세요.",
                 f"기울기=({ys[2]}-{ys[0]})/(4-0)={Fp(a)}", f"기울기 {F(a, mixed=False)}, y절편 {b}, y={F(a, mixed=False) if a != 1 else ''}x+{b}", "기울기(그래프)",
                 line_svg(xs, ys), xdef="두 점 읽기")
    p, q = r.choice([(2, 4), (3, 6), (4, 4), (2, 6), (4, 8), (3, 3), (6, 4)])
    xs, ys = [0, p], [q, 0]
    a = Fraction(-q, p)
    return P("그래프는 일차함수 y=ax+b의 그래프입니다. x절편, y절편과 기울기를 구하세요.",
             f"기울기=(0-{q})/({p}-0)={Fp(a)}", f"x절편 {p}, y절편 {q}, 기울기 {F(a, mixed=False)}", "절편과 기울기",
             line_svg(xs, ys), xdef="두 점 읽기")


def m21_8_3(r):
    p, q = r.randint(2, 8), r.randint(2, 8)
    if (p * q) % 2:
        q += 1
    a = Fraction(-q, p)
    st = r.choice(["일차함수", "좌표평면 위에서 일차함수"])
    return P(f"{st} y={F(a, mixed=False) if a != -1 else '-'}x+{q}의 그래프와 x축, y축으로 둘러싸인 삼각형의 넓이를 구하세요. (좌표 1칸은 1)".replace("+-", "-"),
             f"y=0일 때 {Fp(a)}x+{q}=0, x절편 {p}, y절편 {q}, 넓이 {p}×{q}÷2={p*q//2}", f"{p*q//2}",
             "절편과 넓이", axes_svg([((0, q), (p, 0))], 10, 10, [p], [q]), xdef="x절편: y=0 대입")


def m21_8_4(r):
    if r.random() < 0.5:
        while True:
            a, b, c = r.choice([10, 12, 15, 20, 24, 25]), r.randint(1, 4), r.choice([30, 40, 50, 60, 75, 100])
            if (b * c) % a == 0:
                break
        st = r.choice(["경사로", "자전거 도로", "계단 옆 비탈길"])
        sl = Fraction(b, a)
        return P(f"수평 거리로 {a}m 갈 때 높이가 {b}m 올라가는 {st}가 있습니다. 이 {st}의 기울기를 구하고, 수평 거리로 {c}m 갈 때 몇 m 올라가는지 구하세요.".replace("길가", "길이"),
                 f"기울기={b}/{a}={Fp(sl)}, y={Fp(sl)}x, y={Fp(sl)}×{c}", f"기울기 {F(sl, mixed=False)}, {b*c//a}m", "기울기의 뜻",
                 f'<svg viewBox="0 0 122 60" class="fig" style="width:32mm"><polygon points="10,50 100,50 100,15" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/><text x="55" y="58" font-size="8" text-anchor="middle">{a}m</text><text x="103" y="36" font-size="8">{b}m</text></svg>',
                 xdef="수평 x, 높이 y")
    a = r.choice([-3, -2, 2, 3, 4]); dx = r.randint(2, 5)
    px, py = r.randint(1, 4), r.randint(-5, 8)
    b = py - a * px
    k = r.randint(5, 10)
    return P(f"x의 값이 {dx}만큼 증가할 때 y의 값은 {abs(a*dx)}만큼 {'증가' if a>0 else '감소'}하는 일차함수의 그래프가 점 ({px}, {py}){J(py,'을를')[-1]} 지납니다. x={k}일 때 y의 값을 구하세요.",
             f"기울기 {a*dx}/{dx}={a}, {py}={a}×{px}+x, y={lin(a,b)}".replace("+(-", "-"), f"{a*k+b}", "기울기의 뜻", xdef="y절편을 x")


def m21_8_5(r):
    while True:
        x1, x2 = r.randint(-3, 2), r.randint(3, 6)
        a, b = r.choice([-3, -2, -1, 1, 2, 3]), r.randint(-5, 6)
        if b != 0:
            break
    y1, y2 = a * x1 + b, a * x2 + b
    k = r.randint(7, 10)
    ask = r.choice(["y절편", f"x={k}일 때 y의 값"])
    ans = b if ask == "y절편" else a * k + b
    return P(f"일차함수의 그래프가 두 점 ({x1}, {y1}), ({x2}, {y2}){J(y2,'을를')[-1]} 지납니다. 이 일차함수의 식을 구하고, {ask}을 구하세요.".replace("값을", "값을"),
             f"기울기=({y2}-{S(y1)})/({x2}-{S(x1)})={a}, {y2}={a}×{x2}+x", f"y={lin(a,b)}, {ans}", "두 점 → 식", xdef="y절편을 x")


def m21_8_6(r):
    a, b = r.choice([-3, -2, 2, 3, 4, 5]), r.choice([-6, -4, -3, -2, 2, 3, 5, 7])
    k = r.randint(1, 5); m = a * k + b
    if r.random() < 0.5:
        return P(f"일차함수 y={a}x의 그래프를 y축의 방향으로 {b}만큼 평행이동한 그래프가 점 ({k}, m)을 지날 때, m의 값을 구하세요.",
                 f"y={lin(a,b)}, x={a}×{k}+{S(b)}", f"{m}", "평행이동", xdef="m을 x로")
    return P(f"일차함수 y={a}x의 그래프를 y축의 방향으로 p만큼 평행이동한 그래프가 점 ({k}, {m}){J(m,'을를')[-1]} 지날 때, p의 값을 구하세요.",
             f"y={a}x+p, {m}={a}×{k}+x", f"{b}", "평행이동", xdef="p를 x로")


# ===================== Part 9 일차함수의 활용 =====================
def m21_9_1(r):
    while True:
        a, b, s = r.randint(10, 25), r.randint(3, 8), r.choice([1, 2])
        T = r.randrange(40, 101, 5)
        if (T - a) % b == 0 and (T - a) // b > 4:
            break
    xs = [0, s, 2 * s, 3 * s]
    return P(f"표는 물을 데우기 시작한 지 x분 후 물의 온도 y℃를 나타낸 것입니다. y를 x의 식으로 나타내고, 물의 온도가 {T}℃가 되는 것은 몇 분 후인지 구하세요.",
             f"y={b}x+{a}, {T}={b}x+{a}", f"y={b}x+{a}, {(T-a)//b}분 후", "일차함수(표)",
             table_rows_html([["x(분)"] + [str(v) for v in xs], ["y(℃)"] + [str(a + b * v) for v in xs]]), xdef="x분 후 y℃")


def m21_9_2(r):
    b = r.choice([1, 2, 3]); L = b * r.choice([10, 12, 15, 20, 25, 30])
    t = L // b
    xs = [0, t // 5 * 1, t // 5 * 2]
    if xs[1] == 0:
        xs = [0, 1, 2]
    ys = [L - b * v for v in xs]
    st = r.choice(["양초", "향", "모기향"])
    return P(f"그래프는 {st}에 불을 붙인 지 x분 후 남은 {st}의 길이 y cm를 나타낸 것입니다. y를 x의 식으로 나타내고, {st}가 모두 타는 데 걸리는 시간을 구하세요.".replace("향가", "향이"),
             f"y=-{b}x+{L}, 0=-{b}x+{L}".replace("-1x", "-x"), f"y={lin(-b,L)}, {t}분", "그래프 읽기",
             line_svg(xs, ys, "x(분)", "y(cm)"), xdef="x분 후 y cm")


def m21_9_3(r):
    st = r.choice(["추", "물건", "공"])
    a = r.randint(10, 25); g = r.choice([5, 10, 20]); d = r.choice([1, 2, 3])
    sl = Fraction(d, g)
    k = g * r.randint(3, 10)
    L = a + d * k // g
    return P(f"길이가 {a}cm인 용수철에 무게가 {g}g인 {J(st,'을를')} 달 때마다 길이가 {d}cm씩 늘어납니다. 용수철의 길이가 {L}cm일 때 매단 {st}의 무게는 몇 g일까요?",
             f"y={Fp(sl)}x+{a}, {L}={Fp(sl)}x+{a}", f"{k}g", "일차함수", xdef="무게 x g, 길이 y")


def m21_9_4(r):
    k = r.choice([0, 1, 2])
    if k == 0:
        base, d, per = r.choice([4800, 5000, 5200]), r.choice([100, 200]), r.choice([100, 200])
        x = r.randint(3, 15)
        km = Fraction(x * d, 1000)
        fee = base + per * x
        km0 = r.choice([1, 2])
        return P(f"어느 택시의 요금은 기본요금 {N(base)}원이고, 기본 거리 {km0}km를 넘으면 {d}m마다 {per}원씩 올라갑니다. 요금이 {N(fee)}원일 때 탄 거리는 몇 km일까요?",
                 f"{base}+{per}x={fee}, {km0}+{D(Decimal(d)/1000)}×{x}={D(Decimal(km0) + Decimal(x * d) / 1000)}", f"{D(Decimal(km0) + Decimal(x * d) / 1000)}km", "택시 요금", xdef=f"{d}m씩 x번")
    if k == 1:
        a = r.randint(15, 30); h = r.randint(2, 5)
        return P(f"지면의 기온이 {a}℃이고, 높이가 1km 높아질 때마다 기온이 6℃씩 내려갑니다. 기온이 {a-6*h}℃인 곳의 높이는 지면에서 몇 km일까요?",
                 f"y={a}-6x, {a-6*h}={a}-6x", f"{h}km", "일차함수(기온)", xdef="높이 x km, y℃")
    t = r.randint(5, 30)
    v = Decimal(331) + Decimal("0.6") * t
    return P(f"공기 중에서 소리의 속력은 기온이 0℃일 때 초속 331m이고, 기온이 1℃ 오를 때마다 초속 0.6m씩 빨라집니다. 기온이 {t}℃일 때 소리의 속력은?",
             f"y=0.6x+331, y=0.6×{t}+331", f"초속 {D(v)}m", "일차함수(소리)", xdef="기온 x℃, 속력 y")


def m21_9_5(r):
    b = r.choice([2, 3, 4, 5]); V = b * r.randint(12, 30)
    xs = [0, 4, 8]
    ys = [V - b * v for v in xs]
    c = b * r.randint(2, V // b - 2)
    st = r.choice(["물탱크", "욕조", "수족관"])
    return P(f"그래프는 물이 가득 든 {st}에서 물을 빼기 시작한 지 x분 후 남은 물의 양 y L를 나타낸 것입니다. 남은 물이 {c}L가 되는 것은 몇 분 후일까요?",
             f"y=-{b}x+{V}, {c}=-{b}x+{V}", f"{(V-c)//b}분 후", "그래프 읽기", line_svg(xs, ys, "x(분)", "y(L)"), xdef="x분 후 y L")


def m21_9_6(r):
    k = r.randint(10, 16); L = r.choice([40, 45, 50, 60])
    while True:
        x = r.randrange(k, 30 * k, k)
        if L - x // k > 0 and x // k >= 3:
            break
    st = r.choice(["자동차", "트럭", "승합차"])
    return P(f"연료 1L로 {k}km를 가는 {st}에 연료가 {L}L 들어 있습니다. x km를 달린 후 남은 연료를 y L라 할 때 y를 x의 식으로 나타내고, 남은 연료가 {L-x//k}L일 때 달린 거리를 구하세요.",
             f"y={L}-x/{k}, {L-x//k}={L}-x/{k}", f"y={L}-<span class=\"fr\"><span>x</span><span>{k}</span></span>, {x}km", "일차함수(연료)", xdef="x km 후 y L")


# ===================== Part 10 일차함수와 일차방정식 =====================
def m21_10_1(r):
    while True:
        a, b, d = r.choice([60, 70, 80, 100, 120]), r.choice([40, 50, 60, 70]), r.choice([200, 300, 400, 600])
        if a > b and d % (a - b) == 0:
            break
    x = d // (a - b)
    e, y = nm(r, 2)
    return P(f"{J(e,'은는')} 집에서 분속 {a}m로, {J(y,'은는')} {e}의 집에서 {d}m 앞의 지점에서 분속 {b}m로 같은 방향으로 동시에 출발했습니다. 두 사람이 만나는 것은 몇 분 후일까요?",
             f"y={a}x, y={b}x+{d} → {a}x={b}x+{d}", f"{x}분 후 ({N(a*x)}m 지점)", "두 그래프 교점", xdef="x분 후 거리 y m")


def m21_10_2(r):
    while True:
        A, p, B, q = r.choice([60, 80, 100, 120]), r.choice([2, 3, 4, 5]), r.choice([0, 10, 20]), r.choice([1, 2, 3])
        if (A - B) % (p + q) == 0 and A > B:
            break
    x = (A - B) // (p + q)
    y = A - p * x
    tmax = x + max(2, x // 2)
    fig = axes_svg([((0, A), (tmax, A - p * tmax)), ((0, B), (tmax, B + q * tmax))], tmax, A, [x], [A, y] + ([B] if B else []),
                   "x(분)", "y(L)", ["A", "B"])
    return P(f"물이 {A}L 든 물통 A에서는 1분에 {p}L씩 물이 빠지고, 물이 {B}L 든 물통 B에는 1분에 {q}L씩 물을 넣습니다. 두 물통의 물의 양이 같아지는 것은 몇 분 후일까요?".replace("물이 0L 든", "빈"),
             f"y={A}-{p}x, y={B}+{q}x → {A}-{p}x={B}+{q}x", f"{x}분 후 ({y}L)", "두 그래프 교점", fig, xdef="x분 후 y L")


def m21_10_3(r):
    st = r.choice([("요금제 A", "요금제 B", "통화", "분"), ("헬스장 A", "헬스장 B", "이용", "회")])
    while True:
        if st[3] == "회":
            a, p, b, q = r.randrange(20000, 60001, 5000), r.choice([1000, 2000]), r.randrange(0, 15001, 5000), r.choice([3000, 4000, 5000])
        else:
            a, p, b, q = r.randrange(10000, 20001, 1000), r.choice([100, 200]), r.randrange(0, 8001, 2000), r.choice([300, 400, 500])
        if q > p and (a - b) % (q - p) == 0 and a > b and 3 <= (a - b) // (q - p) <= 60:
            break
    x = (a - b) // (q - p)
    y = a + p * x
    return P(f"{st[0]}는 기본요금 {N(a)}원에 1{st[3]}당 {N(p)}원, {st[1]}는 기본요금 {N(b)}원에 1{st[3]}당 {N(q)}원입니다. 두 요금이 같아지는 것은 몇 {st[3]} {st[2]}할 때일까요?".replace("기본요금 0원에", "기본요금 없이"),
             f"y={lin(p,a)}, y={lin(q,b)} → {lin(p,a)}={lin(q,b)}", f"{x}{st[3]} ({N(y)}원)", "두 그래프 교점", xdef=f"x{st[3]}일 때 y원")


def eq2(a, b, c, va="x"):
    """a·va + b·y = c 표기"""
    s = lin(a, 0, va) if a else ""
    if b:
        s += ("+" if b > 0 and s else ("-" if b < 0 else "")) + ("" if abs(b) == 1 else str(abs(b))) + "y"
    return f"{s}={c}"


def m21_10_4(r):
    while True:
        p, q = r.randint(-4, 6), r.randint(-4, 6)
        a, b = r.choice([1, 2, 3]), r.choice([-2, -1, 1, 2])
        c, d = r.choice([1, 2]), r.choice([-3, -1, 1, 3])
        if a * d - b * c != 0 and p != 0 and q != 0:
            break
    e1, e2 = eq2(a, b, a * p + b * q), eq2(c, d, c * p + d * q)
    if r.random() < 0.5:
        st = r.choice(["두 일차방정식", "좌표평면 위의 두 직선"])
        return P(f"{st} {e1}, {e2}의 그래프가 만나는 점의 좌표를 구하세요.",
                 f"{e1}, {e2}", f"({p}, {q})", "교점의 좌표", xdef="연립방정식 풀기")
    return P(f"두 일차방정식 {eq2(1, b, a*p+b*q, 'k').replace('k', 'kx', 1)}, {e2}의 그래프의 교점의 x좌표가 {p}일 때, 상수 k의 값을 구하세요.",
             f"{c*p}{'+' if d>0 else '-'}{'' if abs(d)==1 else abs(d)}y={c*p+d*q}, {lin(p, b*q)}={a*p+b*q}", f"{a}", "교점과 상수", xdef="k를 x로")


def m21_10_5(r):
    while True:
        a, b = r.choice([(300, 500), (500, 800), (400, 600), (700, 1000), (200, 500), (500, 1000)])
        T = r.randrange(3000, 10001, 100)
        sols = [(x, (T - a * x) // b) for x in range(1, T // a + 1) if (T - a * x) > 0 and (T - a * x) % b == 0]
        if 2 <= len(sols) <= 5:
            break
    st = r.choice([("연필", "볼펜", "자루"), ("사탕", "초콜릿", "개"), ("스티커", "엽서", "장")])
    return P(f"한 {st[2]}에 {a}원인 {st[0]} x{st[2]}과 {b}원인 {st[1]} y{st[2]}을 사고 {N(T)}원을 냈습니다. 두 가지를 모두 1{st[2]} 이상 샀을 때, 살 수 있는 방법은 모두 몇 가지일까요?",
             f"{a}x+{b}y={T}, " + ", ".join(f"({x},{y})" for x, y in sols), f"{len(sols)}가지", "일차방정식의 해", xdef=f"{st[0]} x, {st[1]} y"[:12])


def m21_10_6(r):
    while True:
        A, p, B, q = r.choice([20, 24, 30, 36]), r.choice([2, 3, 4]), r.choice([12, 15, 16, 18]), r.choice([1, 2])
        if A > B and p > q and (A - B) % (p - q) == 0 and A - p * ((A - B) // (p - q)) > 0:
            break
    x = (A - B) // (p - q); y = A - p * x
    st = r.choice(["양초", "향초"])
    return P(f"길이가 {A}cm인 {st} A는 1분에 {p}cm씩, 길이가 {B}cm인 {st} B는 1분에 {q}cm씩 짧아집니다. 동시에 불을 붙일 때 두 {st}의 길이가 같아지는 것은 몇 분 후일까요?",
             f"y={A}-{p}x, y={B}-{q}x → {A}-{p}x={B}-{q}x".replace("-1x", "-x"), f"{x}분 후 ({y}cm)", "두 그래프 교점",
             axes_svg([((0, A), (x + 1, A - p * (x + 1))), ((0, B), (x + 1, B - q * (x + 1)))], x + 1, A, [x], [A, B, y], "x(분)", "y(cm)", ["A", "B"]),
             xdef="x분 후 y cm")


UNITS = [
    ("유리수와 순환소수", "분모를 소인수분해! 2와 5뿐이면 유한소수예요.", [m21_1_1, m21_1_2, m21_1_3, m21_1_4, m21_1_5, m21_1_6]),
    ("지수법칙 활용", "곱하면 지수끼리 더하고, 나누면 지수끼리 빼요.", [m21_2_1, m21_2_2, m21_2_3, m21_2_4, m21_2_5, m21_2_6]),
    ("다항식의 계산", "괄호를 풀고 같은 문자끼리(동류항) 모아요.", [m21_3_1, m21_3_2, m21_3_3, m21_3_4, m21_3_5, m21_3_6]),
    ("일차부등식 활용 ①", "'이하'는 ≤, '이상'은 ≥! 답은 범위 안 자연수로.", [m21_4_1, m21_4_2, m21_4_3, m21_4_4, m21_4_5, m21_4_6]),
    ("일차부등식 활용 ②", "더 싸다 → 작다(<), 시간 = 거리 ÷ 속력", [m21_5_1, m21_5_2, m21_5_3, m21_5_4, m21_5_5, m21_5_6]),
    ("연립일차방정식 활용 ①", "모르는 것 2개면 x, y! 식도 2개 세워요.", [m21_6_1, m21_6_2, m21_6_3, m21_6_4, m21_6_5, m21_6_6]),
    ("연립일차방정식 활용 ②", "두 자리 수는 10x+y, 소금 양 = 농도/100 × 소금물", [m21_7_1, m21_7_2, m21_7_3, m21_7_4, m21_7_5, m21_7_6]),
    ("일차함수와 그래프", "기울기 = y 증가량 ÷ x 증가량, y절편은 x=0일 때!", [m21_8_1, m21_8_2, m21_8_3, m21_8_4, m21_8_5, m21_8_6]),
    ("일차함수의 활용", "처음 값이 y절편, 1만큼 변할 때 바뀌는 양이 기울기!", [m21_9_1, m21_9_2, m21_9_3, m21_9_4, m21_9_5, m21_9_6]),
    ("일차함수와 일차방정식", "두 그래프가 만나는 점 = 연립방정식의 해!", [m21_10_1, m21_10_2, m21_10_3, m21_10_4, m21_10_5, m21_10_6]),
]
