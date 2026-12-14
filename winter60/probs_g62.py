# 초등 6-2 문장제 템플릿 (2022 개정)
from common import *


# ---------- 공용 도우미 ----------
def UJ(u, p):
    """단위 뒤 조사 (kg·g은 받침 있음)"""
    w = "램" if u.endswith("g") else (u if "가" <= u[-1] <= "힣" else "리")
    return u + J(w, p)[len(w):]


def FJ(fr, p):
    """분수 뒤 조사 (분자로 끝나게 읽음)"""
    fr = Fraction(fr)
    n = fr.numerator if fr.denominator == 1 else fr.numerator % fr.denominator
    return F(fr) + J(str(n), p)[len(str(n)):]


def DJ(x, p):
    """소수·수 뒤 조사"""
    return J(D(x), p)


def RO(w):
    """'으로/로' (ㄹ 받침, 숫자 0·3·6이 아닌 끝자리 뒤에는 '로')"""
    w = str(w); ch = w[-1]
    if ch.isdigit():
        return w + ("으로" if ch in "036" else "로")
    if "가" <= ch <= "힣":
        jong = (ord(ch) - 0xAC00) % 28
        return w + ("로" if jong in (0, 8) else "으로")
    return w + "로"


def lcm(a, b):
    return a * b // gcd(a, b)


def frac(r, lo=2, hi=12):
    """기약 진분수"""
    while True:
        b = r.randint(lo, hi); a = r.randint(1, b - 1)
        if gcd(a, b) == 1:
            return Fraction(a, b)


def dec(r, lo, hi, places):
    """lo~hi 사이 소수 (소수점 아래 places자리, 끝자리 0 아님)"""
    m = 10 ** places
    while True:
        v = r.randint(int(lo * m), int(hi * m))
        if v % 10 or places == 0:
            return Decimal(v) / m


def cuboid_svg(a, b, c):
    """직육면체 겨냥도: a 가로, b 세로(깊이), c 높이"""
    return (f'<svg viewBox="0 0 120 80" class="fig" style="width:32mm">'
            f'<polygon points="15,30 75,30 75,68 15,68" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<polygon points="15,30 35,14 95,14 75,30" fill="#E6EFCF" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<polygon points="75,30 95,14 95,52 75,68" fill="#DCE8BE" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<line x1="15" y1="68" x2="35" y2="52" stroke="{DEEP}" stroke-dasharray="2,2" stroke-width="0.8"/>'
            f'<line x1="35" y1="52" x2="95" y2="52" stroke="{DEEP}" stroke-dasharray="2,2" stroke-width="0.8"/>'
            f'<line x1="35" y1="52" x2="35" y2="14" stroke="{DEEP}" stroke-dasharray="2,2" stroke-width="0.8"/>'
            f'<text x="45" y="77" font-size="8" text-anchor="middle" fill="#222">{a}</text>'
            f'<text x="90" y="66" font-size="8" fill="#222">{b}</text>'
            f'<text x="97" y="36" font-size="8" fill="#222">{c}</text></svg>')


from decimal import ROUND_HALF_UP, ROUND_CEILING

PI = Decimal("3.14")


def circle_svg(lab, kind="r"):
    """원: kind='r' 반지름, 'd' 지름 표시"""
    if kind == "r":
        ln = f'<line x1="40" y1="40" x2="74" y2="40" stroke="{RED}" stroke-width="1"/><text x="57" y="36" font-size="7.5" text-anchor="middle" fill="{RED}">{lab}</text>'
    else:
        ln = f'<line x1="6" y1="40" x2="74" y2="40" stroke="{RED}" stroke-width="1"/><text x="40" y="36" font-size="7.5" text-anchor="middle" fill="{RED}">{lab}</text>'
    return (f'<svg viewBox="0 0 80 80" class="fig" style="width:24mm">'
            f'<circle cx="40" cy="40" r="34" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<circle cx="40" cy="40" r="1.5" fill="#333"/>{ln}</svg>')


def cyl_svg(d_lab, h_lab):
    return (f'<svg viewBox="0 0 90 90" class="fig" style="width:26mm">'
            f'<path d="M15,18 L15,72 A28,8 0 0,0 71,72 L71,18" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<ellipse cx="43" cy="18" rx="28" ry="8" fill="#E6EFCF" stroke="{DEEP}" stroke-width="1.3"/>'
            f'<path d="M15,72 A28,8 0 0,1 71,72" fill="none" stroke="{DEEP}" stroke-dasharray="2,2" stroke-width="0.8"/>'
            f'<line x1="15" y1="18" x2="71" y2="18" stroke="{RED}" stroke-width="0.9"/>'
            f'<text x="43" y="15" font-size="7.5" text-anchor="middle" fill="{RED}">{d_lab}</text>'
            f'<text x="74" y="48" font-size="7.5" fill="#222">{h_lab}</text></svg>')


def grid_html(g):
    """쌓기나무: 위에서 본 모양에 층수를 쓴 칸"""
    body = ""
    for row in g:
        body += "<tr>" + "".join(f"<td>{v if v else ''}</td>" if v else '<td style="border:none"></td>' for v in row) + "</tr>"
    return f'<table class="ftab">{body}</table>'


def rand_grid(r, maxh=3):
    while True:
        g = [[r.choice([0, 1, 1, 2, 2, 3][: 6 if maxh >= 3 else 5]) for _ in range(3)] for _ in range(2)]
        g[1][0] = max(g[1][0], 1)
        flat = [v for row in g for v in row]
        if sum(flat) >= 6 and sum(1 for v in flat if v) >= 4 and max(flat) >= 2:
            return g


def rnd(x, q):
    return x.quantize(Decimal(q), rounding=ROUND_HALF_UP)


# ---------- Part 1 분수의 나눗셈 ① (분모가 같은 분수) ----------
def g62_1_1(r):
    while True:
        n = r.randint(5, 15); b = r.randint(1, 3); k = r.randint(2, 6); a = b * k
        if a < n * 2 and gcd(b, n) == 1 and gcd(a, n) == 1:
            break
    s = r.choice([("주스", "L", "컵에", "컵"), ("간장", "L", "병에", "병"), ("모래", "kg", "봉지에", "봉지")])
    A, B = Fraction(a, n), Fraction(b, n)
    return P(f"{s[0]} {F(A)}{UJ(s[1],'을를')} 한 {s[2]} {F(B)}{s[1]}씩 나누어 담으려고 합니다. 몇 {s[3]}에 담을 수 있을까요?",
             f"{a}/{n}÷{b}/{n}={a}÷{b}={k}", f"{k}{s[3]}", "분모 같은 ÷")


def g62_1_2(r):
    while True:
        n = r.randint(5, 15); a, b = r.randint(1, n - 1), r.randint(1, n - 1)
        if a % b and gcd(a, n) == 1 and gcd(b, n) == 1:
            break
    v = Fraction(a, b)
    s = r.choice([("넓이가", "m²인 직사각형의 세로가", "m입니다. 가로는 몇 m일까요?", "m"),
                  ("철근", "m의 무게가", "kg입니다. 이 철근 1m의 무게는 몇 kg일까요?", "kg")])
    if s[0] == "넓이가":
        return P(f"넓이가 {F(Fraction(a,n))}m²인 직사각형의 세로가 {F(Fraction(b,n))}m입니다. 가로는 몇 m일까요?",
                 f"{a}/{n}÷{b}/{n}={a}÷{b}={Fp(v)}", f"{F(v)}m", "분모 같은 ÷")
    return P(f"철근 {F(Fraction(b,n))}m의 무게가 {F(Fraction(a,n))}kg입니다. 이 철근 1m의 무게는 몇 kg일까요?",
             f"{a}/{n}÷{b}/{n}={a}÷{b}={Fp(v)}", f"{F(v)}kg", "분모 같은 ÷")


def g62_1_3(r):
    while True:
        n = r.randint(5, 15); a, b = r.randint(1, n - 1), r.randint(1, n - 1)
        if a != b and gcd(a, n) == 1 and gcd(b, n) == 1:
            break
    n1, n2 = nm(r, 2); v = Fraction(a, b)
    s = r.choice([("물을", "L", "마셨습니다"), ("리본을", "m", "썼습니다"), ("밀가루를", "kg", "썼습니다")])
    return P(f"{J(n1,'은는')} {s[0]} {F(Fraction(a,n))}{s[1]}, {J(n2,'은는')} {F(Fraction(b,n))}{s[1]} {s[2]}. {n1}의 양은 {n2}의 양의 몇 배일까요?",
             f"{a}/{n}÷{b}/{n}={a}÷{b}={Fp(v)}", f"{F(v)}배", "몇 배")


def g62_1_4(r):
    k = r.randint(2, 6); n = r.randint(3, 8)
    s = r.choice([("피자", "판", "한 명에게", "조각씩 나누어 주면 몇 명에게 줄 수 있을까요?"),
                  ("케이크", "개", "한 명에게", "씩 나누어 주면 몇 명에게 줄 수 있을까요?")])
    return P(f"{s[0]} {k}{s[1]}를 한 명에게 {F(Fraction(1,n))}{s[1]}씩 나누어 주려고 합니다. 몇 명에게 줄 수 있을까요?".replace("판를", "판을"),
             f"{k}÷1/{n}={k}×{n}={k*n}", f"{k*n}명", "자연수÷분수")


def g62_1_5(r):
    while True:
        n = r.randint(10, 15); b = r.choice([2, 3, 4]); a = r.randint(b * 2 + 1, n - 1)
        if gcd(b, n) == 1 and gcd(a, n) == 1 and a % b:
            break
    q, rem = divmod(a, b)
    s = r.choice([("설탕", "봉지"), ("소금", "통"), ("쌀", "자루")])
    return P(f"{s[0]} {F(Fraction(a,n))}kg을 한 {s[1]}에 {F(Fraction(b,n))}kg씩 담으려고 합니다. 몇 {s[1]}까지 담을 수 있고, 남는 {J(s[0],'은는')} 몇 kg일까요?",
             f"{a}÷{b}={q}…{rem}", f"{q}{s[1]}, {F(Fraction(rem,n))}kg", "몫과 나머지")


def g62_1_6(r):
    n = r.choice([6, 7, 8, 9, 10, 12]); b = r.choice([x for x in range(1, 4) if gcd(x, n) == 1])
    ns = ["빨강", "노랑", "파랑"]
    ks = [r.randint(2, 6) for _ in range(3)]
    fs = [Fraction(b * k, n) for k in ks]
    i = r.randrange(3)
    fig = table_rows_html([["리본"] + ns, ["길이(m)"] + [F(f) for f in fs]])
    return P(f"리본의 길이를 나타낸 표입니다. 리본 {F(Fraction(b,n))}m로 꽃 한 송이를 만들 때, {ns[i]} 리본으로는 꽃을 몇 송이 만들 수 있을까요?",
             f"{Fp(fs[i])}÷{b}/{n}={ks[i]}", f"{ks[i]}송이", "표 읽기", fig)


# ---------- Part 2 분수의 나눗셈 ② ----------
def g62_2_1(r):
    while True:
        f = frac(r, 2, 6); m = r.randint(2, 6)
        k = f.numerator * m
        if k <= 12:
            break
    v = Fraction(k) / f
    s = r.choice([("물", "L", "병에", "병"), ("우유", "L", "컵에", "컵"), ("쌀", "kg", "봉지에", "봉지")])
    return P(f"{s[0]} {k}{UJ(s[1],'을를')} 한 {s[2]} {F(f)}{s[1]}씩 나누어 담으면 몇 {s[3]}가 될까요?".replace("병가", "병이").replace("컵가", "컵이"),
             f"{k}÷{Fp(f)}={k}×{f.denominator}/{f.numerator}={v}", f"{v}{s[3]}", "자연수÷분수")


def g62_2_2(r):
    while True:
        a, b = frac(r, 2, 8), frac(r, 2, 8)
        if a.denominator != b.denominator:
            break
    v = a / b
    return P(f"벽 {F(a)}m²를 칠하는 데 페인트 {F(b)}L를 썼습니다. 페인트 1L로 칠할 수 있는 벽의 넓이는 몇 m²일까요?",
             f"{Fp(a)}÷{Fp(b)}={Fp(v)}", f"{F(v)}m²", "분수÷분수")


def g62_2_3(r):
    b = r.randint(1, 3) + frac(r, 2, 4); x = r.randint(1, 4) + frac(r, 2, 5)
    a = b * x
    s = r.choice(["직사각형 모양 꽃밭", "직사각형 모양 텃밭", "직사각형 모양 벽"])
    return P(f"넓이가 {F(a)}m²인 {s}의 세로가 {F(b)}m입니다. 가로는 몇 m일까요?",
             f"{Fp(a)}÷{Fp(b)}={Fp(x)}", f"{F(x)}m", "대분수÷대분수", rect_svg("?", f"{F(b)}m"))


def g62_2_4(r):
    t = frac(r, 2, 5); sp = r.randint(3, 15) + frac(r, 2, 3)
    d = sp * t
    s = r.choice(["걸어서", "자전거로", "킥보드로"])
    return P(f"{s} {F(d)}km를 가는 데 {F(t)}시간이 걸렸습니다. 같은 빠르기로 1시간 동안 가면 몇 km를 갈까요?",
             f"{Fp(d)}÷{Fp(t)}={Fp(sp)}", f"{F(sp)}km", "분수÷분수")


def g62_2_5(r):
    a, x = frac(r, 2, 7), frac(r, 2, 9) + r.randint(0, 2)
    c = x * a
    return P(f"어떤 수에 {FJ(a,'을를')} 곱했더니 {FJ(c,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"{Fp(c)}÷{Fp(a)}={Fp(x)}", F(x), "어떤 수")


def g62_2_6(r):
    while True:
        f = frac(r, 2, 5); unit = r.randrange(3000, 15001, 500)
        p = unit * f
        if p.denominator == 1 and p % 10 == 0:
            break
    i = r.choice(["소고기", "새우", "체리", "치즈"])
    return P(f"{i} {F(f)}kg의 값이 {N(int(p))}원입니다. {i} 1kg의 값은 얼마일까요?",
             f"{int(p)}÷{Fp(f)}={unit}", f"{N(unit)}원", "자연수÷분수")


def g62_2_7(r):
    a, b = r.randint(1, 4) + frac(r, 2, 5), frac(r, 2, 6)
    v = a / b
    s = r.choice([("수박", "멜론", "kg"), ("큰 물통", "작은 물통", "L")])
    return P(f"{J(s[0],'은는')} {F(a)}{s[2]}, {J(s[1],'은는')} {F(b)}{s[2]}입니다. {J(s[0],'은는')} {s[1]}의 몇 배일까요?",
             f"{Fp(a)}÷{Fp(b)}={Fp(v)}", f"{F(v)}배", "몇 배")


# ---------- Part 3 소수의 나눗셈 ① (소수÷소수) ----------
def g62_3_1(r):
    b = dec(r, 0.2, 0.9, 1); k = r.randint(3, 15); a = b * k
    s = r.choice([("리본", "m", "도막으로 자르면 몇 도막이 될까요?", "도막"), ("주스", "L", "컵에 나누어 담으면 몇 컵이 될까요?", "컵"),
                  ("설탕", "kg", "봉지에 나누어 담으면 몇 봉지가 될까요?", "봉지")])
    return P(f"{s[0]} {D(a)}{UJ(s[1],'을를')} {D(b)}{s[1]}씩 {s[2]}".replace("씩 도막으로", "씩 잘라 도막으로").replace("씩 컵에", "씩 컵에").replace("씩 봉지에", "씩 봉지에"),
             f"{D(a)}÷{D(b)}={k}", f"{k}{s[3]}", "소수÷소수")


def g62_3_2(r):
    b = Decimal(r.randint(11, 95)) / 100; k = r.randint(2, 9); a = b * k
    while b % Decimal("0.1") == 0:
        b = Decimal(r.randint(11, 95)) / 100; a = b * k
    return P(f"한 개의 무게가 {D(b)}kg인 통조림 몇 개의 무게를 재었더니 {D(a)}kg이었습니다. 통조림은 몇 개일까요?",
             f"{D(a)}÷{D(b)}={k}", f"{k}개", "소수÷소수")


def g62_3_3(r):
    while True:
        a, b = dec(r, 2.1, 4.8, 1), dec(r, 0.5, 2.5, 1)
        q = a / b
        if a > b and q == rnd(q, "0.01") and q != int(q):
            break
    s = r.choice([("수박의 무게", "멜론의 무게", "kg"), ("큰 물통의 들이", "작은 물통의 들이", "L"), ("긴 줄의 길이", "짧은 줄의 길이", "m")])
    return P(f"{J(s[0],'은는')} {D(a)}{s[2]}, {J(s[1],'은는')} {D(b)}{s[2]}입니다. {J(s[0],'은는')} {s[1]}의 몇 배일까요?",
             f"{D(a)}÷{D(b)}={D(q)}", f"{D(q)}배", "몇 배")


def g62_3_4(r):
    b = dec(r, 1.2, 4.5, 1); q = dec(r, 1.5, 9.5, 1); a = b * q
    return P(f"넓이가 {D(a)}m²인 직사각형 모양 벽의 세로가 {D(b)}m입니다. 가로는 몇 m일까요?",
             f"{D(a)}÷{D(b)}={D(q)}", f"{D(q)}m", "넓이→변", rect_svg("?", f"{D(b)}m"))


def g62_3_5(r):
    b = dec(r, 1.2, 3.5, 1); q = dec(r, 0.6, 1.6, 1); a = b * q
    s = r.choice([("식용유", "L", "kg", "무게는"), ("철사", "m", "kg", "무게는"), ("간장", "L", "kg", "무게는")])
    return P(f"{s[0]} {D(b)}{s[1]}의 무게가 {D(a)}kg입니다. {s[0]} 1{s[1]}의 {s[3]} 몇 kg일까요?",
             f"{D(a)}÷{D(b)}={D(q)}", f"{D(q)}kg", "소수÷소수")


def g62_3_6(r):
    ns = ["가", "나", "다"]
    cup = r.choice([Decimal("0.2"), Decimal("0.25"), Decimal("0.3"), Decimal("0.4"), Decimal("0.5")])
    ks = r.sample(range(4, 16), 3)
    vs = [cup * k for k in ks]
    i = r.randrange(3)
    fig = table_rows_html([["물통"] + ns, ["물의 양(L)"] + [D(v) for v in vs]])
    return P(f"물통에 든 물의 양입니다. {ns[i]} 물통의 물을 {D(cup)}L들이 컵에 가득 채워 나누어 담으면 몇 컵이 될까요?",
             f"{D(vs[i])}÷{D(cup)}={ks[i]}", f"{ks[i]}컵", "표 읽기", fig)


# ---------- Part 4 소수의 나눗셈 ② (자연수÷소수, 몫 어림, 나머지) ----------
def g62_4_1(r):
    while True:
        b = r.choice([Decimal("0.4"), Decimal("0.5"), Decimal("0.6"), Decimal("0.8"), Decimal("1.2"), Decimal("1.5"), Decimal("2.5"), Decimal("0.25"), Decimal("0.75")])
        k = r.randint(4, 20); a = b * k
        if a == int(a):
            break
    s = r.choice([("물", "L", "병", "병에 담으면"), ("철사", "m", "도막", "도막으로 자르면"), ("밀가루", "kg", "봉지", "봉지에 담으면")])
    return P(f"{s[0]} {int(a)}{UJ(s[1],'을를')} {D(b)}{s[1]}씩 {s[3]} 몇 {s[2]}가 될까요?".replace("병가", "병이").replace("막가", "막이").replace("지가", "지가"),
             f"{int(a)}÷{D(b)}={k}", f"{k}{s[2]}", "자연수÷소수")


def g62_4_2(r):
    while True:
        a, b = dec(r, 20.1, 60.9, 1), dec(r, 1.5, 4.9, 1)
        q = a / b
        if q != rnd(q, "0.1"):
            break
    v = rnd(q, "0.1")
    s = r.choice([("자동차가 휘발유", "L로", "km를 달렸습니다. 휘발유 1L로 달린 거리는 몇 km인지", "km"),
                  ("수도에서", "분 동안", "L의 물이 나왔습니다. 1분 동안 나온 물은 몇 L인지", "L")])
    if s[3] == "km":
        q_ = f"자동차가 휘발유 {D(b)}L로 {D(a)}km를 달렸습니다. 휘발유 1L로 달린 거리는 몇 km인지 반올림하여 소수 첫째 자리까지 구하세요."
    else:
        q_ = f"수도에서 {D(b)}분 동안 {D(a)}L의 물이 나왔습니다. 1분 동안 나온 물은 몇 L인지 반올림하여 소수 첫째 자리까지 구하세요."
    return P(q_, f"{D(a)}÷{D(b)}={D(rnd(q,'0.001'))}… → {D(v)}", f"약 {D(v)}{s[3]}", "몫 반올림")


def g62_4_3(r):
    while True:
        b = r.choice([Decimal("1.5"), Decimal("2.5"), Decimal("1.2"), Decimal("0.8"), Decimal("3"), Decimal("2")]); k = r.randint(3, 12)
        rem = dec(r, 0.1, float(b) - 0.1, 1)
        if rem < b:
            break
    a = b * k + rem
    s = r.choice([("설탕", "kg", "봉지에 담아", "봉지", "남는 설탕"), ("리본", "m", "도막으로 잘라", "도막", "남는 리본"), ("물", "L", "병에 담아", "병", "남는 물")])
    return P(f"{s[0]} {D(a)}{UJ(s[1],'을를')} {D(b)}{s[1]}씩 {s[2]} 나누어 주려고 합니다. 몇 {s[3]}까지 나누어 줄 수 있고, {J(s[4],'은는')} 몇 {s[1]}일까요?",
             f"{D(a)}÷{D(b)}={k}…{D(rem)}", f"{k}{s[3]}, {D(rem)}{s[1]}", "몫과 나머지")


def g62_4_4(r):
    while True:
        a, b = dec(r, 5.1, 40.9, 1), dec(r, 1.1, 4.9, 1)
        q = a / b
        if q != int(q) and q > 1:
            break
    v = rnd(q, "1")
    n1, n2 = r.choice([("빨간 테이프", "파란 테이프"), ("큰 나무", "작은 나무")])
    u = "m"
    return P(f"{J(n1,'은는')} {D(a)}{u}, {J(n2,'은는')} {D(b)}{u}입니다. {J(n1,'은는')} {n2}의 몇 배인지 반올림하여 일의 자리까지 구하세요.",
             f"{D(a)}÷{D(b)}={D(rnd(q,'0.01'))}… → {D(v)}", f"약 {D(v)}배", "몫 반올림")


def g62_4_5(r):
    while True:
        b = r.choice([Decimal("0.5"), Decimal("0.6"), Decimal("0.8"), Decimal("1.5"), Decimal("1.8")]); a = dec(r, 3.1, 15.9, 1)
        q = a / b
        if q != int(q):
            break
    c = int(q.to_integral_value(rounding=ROUND_CEILING))
    return P(f"물 {D(a)}L를 {D(b)}L들이 병에 모두 나누어 담으려고 합니다. 병은 적어도 몇 개 필요할까요?",
             f"{D(a)}÷{D(b)}={int(q)}…, {int(q)}+1={c}", f"{c}개", "몫 올림")


def g62_4_6(r):
    ns = ["가", "나"]
    while True:
        pk = [r.randrange(3000, 9001, 100) for _ in range(2)]
        ws = [dec(r, 0.5, 2.5, 1) for _ in range(2)]
        ps = [p * w for p, w in zip(pk, ws)]
        if all(p == int(p) for p in ps) and pk[0] != pk[1]:
            break
    cheap = ns[pk.index(min(pk))]
    fig = table_html(["상품", "무게(kg)", "가격(원)"], [[n, D(w), N(int(p))] for n, w, p in zip(ns, ws, ps)])
    return P(f"같은 종류의 고구마를 파는 두 상품입니다. 1kg의 값이 더 싼 상품은 어느 것이고, 1kg에 얼마일까요?",
             f"가: {int(ps[0])}÷{D(ws[0])}={pk[0]}, 나: {int(ps[1])}÷{D(ws[1])}={pk[1]}", f"{cheap}, {N(min(pk))}원", "표 읽기", fig)


# ---------- Part 5 공간과 입체 (쌓기나무) ----------
def g62_5_1(r):
    g = rand_grid(r)
    tot = sum(sum(row) for row in g)
    return P("위에서 본 모양의 각 칸에 그 자리에 쌓은 쌓기나무의 수를 썼습니다. 쌓기나무는 모두 몇 개일까요?",
             "+".join(str(v) for row in g for v in row if v) + f"={tot}", f"{tot}개", "위에서 본 모양", grid_html(g))


def g62_5_2(r):
    a, b, c = r.randint(5, 10), r.randint(2, 6), r.randint(1, 3); left = r.randint(1, 8)
    b = min(b, a); c = min(c, b)
    if r.random() < 0.5:
        return P(f"쌓기나무로 1층에 {a}개, 2층에 {b}개, 3층에 {c}개를 쌓아 모양을 만들었습니다. 사용한 쌓기나무는 모두 몇 개일까요?",
                 f"{a}+{b}+{c}={a+b+c}", f"{a+b+c}개", "층별로 세기")
    return P(f"쌓기나무로 1층에 {a}개, 2층에 {b}개, 3층에 {c}개를 쌓았더니 {left}개가 남았습니다. 처음에 있던 쌓기나무는 몇 개일까요?",
             f"{a}+{b}+{c}+{left}={a+b+c+left}", f"{a+b+c+left}개", "층별로 세기")


def g62_5_3(r):
    k = r.randint(3, 4); n = r.randint(k * k, k ** 3 - 3)
    return P(f"쌓기나무 {n}개로 모양을 만들었습니다. 쌓기나무를 더 쌓아서 한 모서리에 {k}개씩 놓인 정육면체 모양을 만들려면 쌓기나무는 몇 개 더 필요할까요?",
             f"{k}×{k}×{k}-{n}={k**3-n}", f"{k**3-n}개", "정육면체 만들기")


def g62_5_4(r):
    g = rand_grid(r)
    fl = r.choice([2, 3])
    cnt = sum(1 for row in g for v in row if v >= fl)
    if cnt == 0:
        fl = 2; cnt = sum(1 for row in g for v in row if v >= 2)
    return P(f"위에서 본 모양의 각 칸에 쌓은 쌓기나무의 수를 썼습니다. {fl}층에 놓인 쌓기나무는 몇 개일까요?",
             f"{fl} 이상인 칸의 수 = {cnt}", f"{cnt}개", "층별로 세기", grid_html(g))


def g62_5_5(r):
    g = rand_grid(r)
    tot = sum(sum(row) for row in g); cells = sum(1 for row in g for v in row if v)
    return P("위에서 본 모양의 각 칸에 쌓은 쌓기나무의 수를 썼습니다. 1층에 놓인 쌓기나무는 몇 개이고, 2층 이상에 놓인 쌓기나무는 몇 개일까요?",
             f"1층 {cells}개, {tot}-{cells}={tot-cells}", f"{cells}개, {tot-cells}개", "층별로 세기", grid_html(g))


def g62_5_6(r):
    g = rand_grid(r)
    tot = sum(sum(row) for row in g); w = r.randrange(10, 31, 5)
    return P(f"쌓기나무 한 개의 무게는 {w}g입니다. 위에서 본 모양의 각 칸에 쌓은 개수를 쓴 것과 같이 쌓았을 때 전체 무게는 몇 g일까요?",
             f"({'+'.join(str(v) for row in g for v in row if v)})×{w}={tot*w}", f"{tot*w}g", "개수 활용", grid_html(g))


# ---------- Part 6 비의 성질과 비례식 ----------
def g62_6_1(r):
    while True:
        a, b = r.randint(1, 9), r.randint(1, 9)
        if a != b and gcd(a, b) == 1:
            break
    k = r.choice([Decimal("0.1"), Decimal("0.2"), Decimal("0.3")])
    A, B = a * k, b * k
    s = r.choice([("물", "주스", "L", "양"), ("밀가루", "설탕", "kg", "무게"), ("빨간 끈", "파란 끈", "m", "길이")])
    mid = f" = {int(A*10)} : {int(B*10)}" if k != Decimal("0.1") else ""
    return P(f"{s[0]} {D(A)}{UJ(s[2],'과와')} {s[1]} {D(B)}{UJ(s[2],'이가')} 있습니다. {s[0]}의 {s[3]}와 {s[1]}의 {s[3]}의 비를 간단한 자연수의 비로 나타내세요.".replace("양와", "양과"),
             f"{D(A)} : {D(B)}{mid} = {a} : {b}", f"{a} : {b}", "간단한 비")


def g62_6_2(r):
    while True:
        p, q = frac(r, 2, 6), frac(r, 2, 6)
        if p != q:
            break
    L = lcm(p.denominator, q.denominator)
    a, b = p * L, q * L
    g = gcd(int(a), int(b)); a, b = int(a) // g, int(b) // g
    n1, n2 = nm(r, 2)
    return P(f"같은 일을 하는 데 {J(n1,'은는')} 하루에 전체의 {F(p)}, {J(n2,'은는')} 하루에 전체의 {F(q)}만큼 합니다. {J(n1,'과와')} {n2}의 하루 일한 양의 비를 간단한 자연수의 비로 나타내세요.",
             f"{Fp(p)} : {Fp(q)} = {a} : {b}", f"{a} : {b}", "간단한 비")


def g62_6_3(r):
    while True:
        a, b = r.randint(1, 5), r.randint(2, 7)
        if a != b and gcd(a, b) == 1:
            break
    k = r.randint(2, 9)
    s = r.choice([("설탕", "밀가루", "컵"), ("매실 원액", "물", "컵"), ("시멘트", "모래", "삽")])
    return P(f"{s[0]}과 {s[1]}을 {a} : {b}로 섞으려고 합니다. {s[1]}을 {b*k}{s[2]} 넣는다면 {s[0]}은 몇 {s[2]} 넣어야 할까요?".replace("설탕과", "설탕과").replace("원액과", "원액과").replace("시멘트과", "시멘트와").replace("물을", "물을").replace("밀가루을", "밀가루를").replace("모래을", "모래를").replace("시멘트은", "시멘트는").replace("설탕은", "설탕은"),
             f"{a} : {b} = □ : {b*k}, □={a}×{b*k}÷{b}={a*k}", f"{a*k}{s[2]}", "비례식")


def g62_6_4(r):
    while True:
        a, b = r.randint(2, 9), r.randint(2, 9)
        if a != b and gcd(a, b) == 1:
            break
    k = r.randint(2, 8)
    s = r.choice(["사진", "그림", "직사각형 모양 액자"])
    return P(f"가로와 세로의 비가 {a} : {b}인 {s}이 있습니다. 가로가 {a*k}cm라면 세로는 몇 cm일까요?".replace("사진이", "사진이").replace("그림이", "그림이").replace("액자이", "액자가"),
             f"{a} : {b} = {a*k} : □, □={b*k}", f"{b*k}cm", "비례식")


def g62_6_5(r):
    a, t = r.randint(2, 6), r.choice([10, 15, 20, 30]); m = t * r.randint(2, 5)
    v = Fraction(a * m, t)
    s = r.choice([("자전거로", "km를 갑니다", "km를 갈까요?", "km"), ("수도에서", "L의 물이 나옵니다", "L의 물이 나올까요?", "L")])
    if s[3] == "km":
        q = f"자전거로 {t}분 동안 {a}km를 갑니다. 같은 빠르기로 {m}분 동안 가면 몇 km를 갈까요?"
    else:
        q = f"수도에서 {t}분 동안 {a*10}L의 물이 나옵니다. 같은 빠르기로 {m}분 동안 몇 L의 물이 나올까요?"
        v = v * 10
    return P(q, f"{t} : {a if s[3]=='km' else a*10} = {m} : □, □={v}", f"{v}{s[3]}", "비례식")


def g62_6_6(r):
    base = r.choice([2, 3, 4]); m = r.choice([x for x in (4, 6, 8, 9, 12) if x != base and x % base == 0 or x == base * 2])
    ing = [("밀가루", r.randrange(100, 301, 50), "g"), ("우유", r.randrange(100, 401, 50), "mL"), ("달걀", r.randint(1, 3), "개")]
    i = r.randrange(3)
    v = Fraction(ing[i][1] * m, base)
    while v.denominator != 1:
        m += base; v = Fraction(ing[i][1] * m, base)
    fig = table_html([f"재료({base}인분)", "양"], [[n, f"{q}{u}"] for n, q, u in ing])
    return P(f"팬케이크 {base}인분을 만드는 데 필요한 재료입니다. 같은 비율로 {m}인분을 만들려면 {ing[i][0]}는 몇 {ing[i][2]} 필요할까요?".replace("우유는", "우유는").replace("밀가루는", "밀가루는").replace("달걀는", "달걀은"),
             f"{base} : {ing[i][1]} = {m} : □, □={v}", f"{v}{ing[i][2]}", "비례식(표)", fig)


def g62_6_7(r):
    while True:
        a, b, c = r.randint(2, 9), r.randint(2, 15), r.randint(2, 9)
        if (b * c) % a == 0 and len({a, b, c}) == 3:
            break
    x = b * c // a
    return P(f"비례식 {a} : {b} = {c} : □에서 □ 안에 알맞은 수를 구하세요. (외항의 곱과 내항의 곱은 같습니다.)",
             f"{a}×□={b}×{c}, □={b*c}÷{a}={x}", f"{x}", "비례식의 성질")


# ---------- Part 7 비례배분 ----------
def g62_7_1(r):
    while True:
        a, b = r.randint(1, 7), r.randint(1, 7)
        if a != b and gcd(a, b) == 1:
            break
    T = (a + b) * r.randint(3, 12)
    n1, n2 = nm(r, 2)
    s = r.choice([("구슬", "개"), ("사탕", "개"), ("색종이", "장")])
    return P(f"{s[0]} {T}{s[1]}를 {J(n1,'과와')} {J(n2,'이가')} {a} : {RO(b)} 나누어 가지려고 합니다. {J(n1,'은는')} 몇 {s[1]}를 가지게 될까요?".replace("장를", "장을"),
             f"{T}×{a}/({a}+{b})={T*a//(a+b)}", f"{T*a//(a+b)}{s[1]}", "비례배분")


def g62_7_2(r):
    while True:
        a, b = r.randint(1, 5), r.randint(1, 5)
        if a != b and gcd(a, b) == 1:
            break
    T = (a + b) * r.randrange(1000, 8001, 1000)
    return P(f"형과 동생이 용돈 {N(T)}원을 {a} : {RO(b)} 나누어 가지려고 합니다. 형과 동생은 각각 얼마씩 가지게 될까요?",
             f"{T}×{a}/{a+b}={T*a//(a+b)}, {T}×{b}/{a+b}={T*b//(a+b)}", f"형 {N(T*a//(a+b))}원, 동생 {N(T*b//(a+b))}원", "비례배분")


def g62_7_3(r):
    while True:
        a, b = r.randint(2, 7), r.randint(2, 7)
        if a != b and gcd(a, b) == 1:
            break
    T = (a + b) * r.randint(5, 20)
    return P(f"넓이가 {T}m²인 텃밭을 가 모둠과 나 모둠이 {a} : {RO(b)} 나누어 가꾸려고 합니다. 나 모둠이 가꾸는 넓이는 몇 m²일까요?",
             f"{T}×{b}/({a}+{b})={T*b//(a+b)}", f"{T*b//(a+b)}m²", "비례배분")


def g62_7_4(r):
    while True:
        a, b = r.randint(1, 7), r.randint(1, 7)
        if a != b and gcd(a, b) == 1:
            break
    k = r.randint(3, 12)
    n1, n2 = nm(r, 2)
    return P(f"{J(n1,'과와')} {J(n2,'이가')} 딱지를 {a} : {RO(b)} 나누어 가졌더니 {J(n1,'이가')} {a*k}장을 가졌습니다. 나누기 전 딱지는 모두 몇 장이었을까요?",
             f"{a} : {b} = {a*k} : □, □={b*k}, {a*k}+{b*k}={(a+b)*k}", f"{(a+b)*k}장", "전체 구하기")


def g62_7_5(r):
    while True:
        a, b = r.randint(2, 6), r.randint(2, 6)
        if a != b:
            break
    g = gcd(a, b); A, B = a // g, b // g
    T = (A + B) * r.randrange(2000, 10001, 1000)
    n1, n2 = nm(r, 2)
    return P(f"{J(n1,'은는')} {a}시간, {J(n2,'은는')} {b}시간 동안 함께 일하고 {N(T)}원을 받았습니다. 일한 시간의 비로 나누어 가지면 {J(n1,'은는')} 얼마를 가질까요?",
             (f"{a} : {b} = {A} : {B}, " if g > 1 else "") + f"{T}×{A}/{A+B}={T*A//(A+B)}", f"{N(T*A//(A+B))}원", "비례배분")


def g62_7_6(r):
    while True:
        a, b = r.randint(1, 7), r.randint(1, 7)
        if a > b and gcd(a, b) == 1:
            break
    k = r.randint(3, 12); T = (a + b) * k
    return P(f"귤 {T}개를 언니와 동생이 {a} : {RO(b)} 나누어 가지려고 합니다. 언니는 동생보다 귤을 몇 개 더 많이 가지게 될까요?",
             f"{T}×{a}/{a+b}={a*k}, {T}×{b}/{a+b}={b*k}, {a*k}-{b*k}={(a-b)*k}", f"{(a-b)*k}개", "비례배분")


def g62_7_7(r):
    n1, n2 = r.sample(NAMES, 2)
    while True:
        p1, p2 = r.randrange(2000, 10001, 1000), r.randrange(2000, 10001, 1000)
        g = gcd(p1, p2); A, B = p1 // g, p2 // g
        if p1 != p2 and A + B <= 12:
            break
    T = (A + B) * r.randrange(1000, 5001, 500)
    fig = table_html(["이름", "낸 돈"], [[n1, f"{N(p1)}원"], [n2, f"{N(p2)}원"]])
    return P(f"두 사람이 돈을 모아 레모네이드를 팔았더니 이익이 {N(T)}원 생겼습니다. 낸 돈의 비로 이익을 나누면 {J(n1,'은는')} 얼마를 받을까요?",
             f"{p1} : {p2} = {A} : {B}, {T}×{A}/{A+B}={T*A//(A+B)}", f"{N(T*A//(A+B))}원", "비례배분(표)", fig)


# ---------- Part 8 원주와 원주율 ----------
def g62_8_1(r):
    d = r.randint(3, 30)
    s = r.choice(["원", "원 모양 접시", "원 모양 시계"])
    return P(f"지름이 {d}cm인 {s}의 원주는 몇 cm일까요? (원주율: 3.14)",
             f"{d}×3.14={D(d*PI)}", f"{D(d*PI)}cm", "원주 구하기", circle_svg(f"{d}cm", "d"))


def g62_8_2(r):
    rr = r.randint(2, 20)
    s = r.choice(["원", "원 모양 호수", "원 모양 화단"])
    u = "cm" if s == "원" else "m"
    return P(f"반지름이 {rr}{u}인 {s}의 둘레는 몇 {u}일까요? (원주율: 3.14)",
             f"{rr}×2×3.14={D(rr*2*PI)}", f"{D(rr*2*PI)}{u}", "원주 구하기", circle_svg(f"{rr}{u}", "r"))


def g62_8_3(r):
    d = r.randint(3, 40)
    s = r.choice(["원", "원 모양 쟁반", "원 모양 거울"])
    return P(f"원주가 {D(d*PI)}cm인 {s}의 지름은 몇 cm일까요? (원주율: 3.14)",
             f"{D(d*PI)}÷3.14={d}", f"{d}cm", "지름 구하기")


def g62_8_4(r):
    d = r.randrange(40, 81, 10); k = r.randint(3, 20)
    v = d * PI * k
    s = r.choice(["자전거 바퀴", "굴렁쇠", "수레바퀴"])
    return P(f"지름이 {d}cm인 {J(s,'이가')} {k}바퀴 굴러갔습니다. 굴러간 거리는 몇 cm일까요? (원주율: 3.14)",
             f"{d}×3.14×{k}={D(v)}", f"{N(int(v)) if v == int(v) else D(v)}cm", "굴러간 거리")


def g62_8_5(r):
    objs = r.sample(["접시", "시계", "탬버린", "훌라후프", "CD"], 3)
    ds = [r.randint(8, 60) for _ in range(3)]
    i = r.randrange(3)
    fig = table_html(["물건", "원주(cm)", "지름(cm)"], [[o, D(d * PI), d] for o, d in zip(objs, ds)])
    return P(f"원 모양 물건의 원주와 지름을 재었습니다. {objs[i]}의 (원주)÷(지름)을 구하세요.",
             f"{D(ds[i]*PI)}÷{ds[i]}=3.14", "3.14", "원주율(표)", fig)


def g62_8_6(r):
    d = r.randrange(30, 101, 10); k = r.randint(5, 30)
    L = Decimal(d * 3 * k) / 100
    return P(f"지름이 {d}cm인 굴렁쇠를 굴렸더니 {D(L)}m를 갔습니다. 굴렁쇠는 몇 바퀴 굴렀을까요? (원주율: 3)",
             f"{d}×3={d*3}(cm), {D(L*100)}÷{d*3}={k}", f"{k}바퀴", "바퀴 수")


def g62_8_7(r):
    d = r.randrange(4, 41, 2)
    v = d * PI / 2 + d
    return P(f"지름이 {d}cm인 원을 반으로 자른 반원이 있습니다. 이 반원의 둘레는 몇 cm일까요? (원주율: 3.14)",
             f"{d}×3.14÷2+{d}={D(v)}", f"{D(v)}cm", "반원의 둘레")


# ---------- Part 9 원의 넓이 ----------
def g62_9_1(r):
    rr = r.randint(2, 15)
    s = r.choice(["원", "원 모양 피자", "원 모양 매트"])
    return P(f"반지름이 {rr}cm인 {s}의 넓이는 몇 cm²일까요? (원주율: 3.14)",
             f"{rr}×{rr}×3.14={D(rr*rr*PI)}", f"{D(rr*rr*PI)}cm²", "원의 넓이", circle_svg(f"{rr}cm", "r"))


def g62_9_2(r):
    d = r.randrange(4, 41, 2)
    s = r.choice(["원 모양 꽃밭", "원 모양 연못", "원 모양 무대"])
    v = (d // 2) ** 2 * 3
    return P(f"지름이 {d}m인 {s}의 넓이는 몇 m²일까요? (원주율: 3)",
             f"{d}÷2={d//2}, {d//2}×{d//2}×3={v}", f"{v}m²", "원의 넓이", circle_svg(f"{d}m", "d"))


def g62_9_3(r):
    rr = r.randint(2, 20)
    return P(f"원주가 {6*rr}cm인 원이 있습니다. 이 원의 넓이는 몇 cm²일까요? (원주율: 3)",
             f"{6*rr}÷3÷2={rr}, {rr}×{rr}×3={3*rr*rr}", f"{3*rr*rr}cm²", "원주→넓이")


def g62_9_4(r):
    a = r.randrange(4, 31, 2)
    v = a * a - (a // 2) ** 2 * PI
    return P(f"한 변이 {a}cm인 정사각형 안에 꼭 맞게 원을 그렸습니다. 정사각형에서 원을 뺀 부분의 넓이는 몇 cm²일까요? (원주율: 3.14)",
             f"{a}×{a}-{a//2}×{a//2}×3.14={D(v)}", f"{D(v)}cm²", "넓이의 차")


def g62_9_5(r):
    rr = r.randint(2, 20)
    A = rr * rr * PI
    return P(f"넓이가 {D(A)}cm²인 원이 있습니다. 이 원의 반지름은 몇 cm일까요? (원주율: 3.14)",
             f"{D(A)}÷3.14={rr*rr}, {rr}×{rr}={rr*rr}", f"{rr}cm", "반지름 구하기")


def g62_9_6(r):
    rr = r.randrange(2, 21, 2); k = r.choice([2, 4])
    v = rr * rr * PI / k
    s = "반원" if k == 2 else "원의 4분의 1 모양(부채꼴)"
    return P(f"반지름이 {rr}cm인 원을 똑같이 {k}조각으로 나눈 한 조각의 넓이는 몇 cm²일까요? (원주율: 3.14)",
             f"{rr}×{rr}×3.14÷{k}={D(v)}", f"{D(v)}cm²", "원의 일부")


def g62_9_7(r):
    R = r.randint(4, 20); rr = r.randint(1, R - 2)
    v = (R * R - rr * rr) * 3
    return P(f"반지름이 {R}cm인 원 안에 중심이 같고 반지름이 {rr}cm인 원을 오려 내어 고리 모양을 만들었습니다. 고리 모양의 넓이는 몇 cm²일까요? (원주율: 3)",
             f"{R}×{R}×3-{rr}×{rr}×3={v}", f"{v}cm²", "넓이의 차")


# ---------- Part 10 원기둥·원뿔·구 ----------
def g62_10_1(r):
    rr, h = r.randint(2, 10), r.randint(3, 20)
    w = rr * 2 * PI
    return P(f"밑면의 반지름이 {rr}cm, 높이가 {h}cm인 원기둥의 전개도를 그렸습니다. 옆면인 직사각형의 가로와 세로는 각각 몇 cm일까요? (원주율: 3.14)",
             f"가로={rr}×2×3.14={D(w)}, 세로={h}", f"가로 {D(w)}cm, 세로 {h}cm", "원기둥 전개도", cyl_svg(f"{2*rr}cm", f"{h}cm"))


def g62_10_2(r):
    rr, h = r.randint(2, 10), r.randint(3, 20)
    side = rr * 2 * 3 * h; base = rr * rr * 3
    return P(f"밑면의 반지름이 {rr}cm, 높이가 {h}cm인 원기둥의 전개도 전체의 넓이는 몇 cm²일까요? (원주율: 3)",
             f"{rr}×{rr}×3×2+{rr}×2×3×{h}={2*base+side}", f"{N(2*base+side)}cm²", "원기둥 전개도", cyl_svg(f"{2*rr}cm", f"{h}cm"))


def g62_10_3(r):
    rr, l = r.randint(3, 12), r.randint(5, 20)
    while l <= rr:
        l = r.randint(5, 20)
    return P(f"밑면의 반지름이 {rr}cm이고, 모선의 길이가 {l}cm인 원뿔이 있습니다. 이 원뿔을 앞에서 본 모양(이등변삼각형)의 둘레는 몇 cm일까요?",
             f"{l}×2+{rr}×2={2*l+2*rr}", f"{2*l+2*rr}cm", "원뿔")


def g62_10_4(r):
    rr = r.randint(2, 15)
    s = r.choice(["구", "구 모양 공", "구 모양 수박"])
    if r.random() < 0.5:
        return P(f"반지름이 {rr}cm인 {J(s,'을를')} 중심을 지나도록 똑같이 반으로 잘랐습니다. 잘린 면의 넓이는 몇 cm²일까요? (원주율: 3.14)",
                 f"{rr}×{rr}×3.14={D(rr*rr*PI)}", f"{D(rr*rr*PI)}cm²", "구")
    return P(f"반지름이 {rr}cm인 {s}{'를' if s=='구' else '을'} 위에서 본 모양은 원입니다. 이 원의 둘레는 몇 cm일까요? (원주율: 3.14)",
             f"{rr}×2×3.14={D(rr*2*PI)}", f"{D(rr*2*PI)}cm", "구")


def g62_10_5(r):
    d, h = r.randint(4, 20), r.randint(3, 25)
    w = r.choice(["넓이", "둘레"])
    v = d * h if w == "넓이" else (d + h) * 2
    u = "cm²" if w == "넓이" else "cm"
    return P(f"밑면의 지름이 {d}cm, 높이가 {h}cm인 원기둥을 앞에서 보면 직사각형입니다. 이 직사각형의 {J(w,'은는')} 몇 {u}일까요?",
             f"{d}×{h}={v}" if w == "넓이" else f"({d}+{h})×2={v}", f"{v}{u}", "원기둥", cyl_svg(f"{d}cm", f"{h}cm"))


def g62_10_6(r):
    d, h, k = r.randint(5, 15), r.randint(15, 30), r.randint(2, 6)
    v = d * PI * h * k
    return P(f"밑면의 지름이 {d}cm, 길이가 {h}cm인 원기둥 모양 롤러에 페인트를 묻혀 {k}바퀴 굴렸습니다. 페인트가 칠해진 넓이는 몇 cm²일까요? (원주율: 3.14)",
             f"{d}×3.14×{h}×{k}={D(v)}", f"{N(int(v)) if v == int(v) else D(v)}cm²", "원기둥 옆면")


def g62_10_7(r):
    rr, h = r.randint(2, 12), r.randint(3, 20)
    return P(f"원기둥의 전개도에서 옆면인 직사각형의 가로가 {6*rr}cm, 세로가 {h}cm입니다. 이 원기둥의 밑면의 반지름과 높이를 구하세요. (원주율: 3)",
             f"{6*rr}÷3÷2={rr}", f"반지름 {rr}cm, 높이 {h}cm", "원기둥 전개도")


UNITS = [
    ("분수의 나눗셈 ① (분모가 같은 분수)", "분모가 같으면 분자끼리 나누면 돼요.", [g62_1_1, g62_1_2, g62_1_3, g62_1_4, g62_1_5, g62_1_6]),
    ("분수의 나눗셈 ② (분모가 다른 분수)", "÷분수는 나누는 분수를 뒤집어 곱해요.", [g62_2_1, g62_2_2, g62_2_3, g62_2_4, g62_2_5, g62_2_6, g62_2_7]),
    ("소수의 나눗셈 ① (소수÷소수)", "두 수의 소수점을 같은 자리만큼 옮겨요.", [g62_3_1, g62_3_2, g62_3_3, g62_3_4, g62_3_5, g62_3_6]),
    ("소수의 나눗셈 ② (몫 어림과 나머지)", "나머지의 소수점은 처음 수의 자리에 맞춰요.", [g62_4_1, g62_4_2, g62_4_3, g62_4_4, g62_4_5, g62_4_6]),
    ("공간과 입체", "위에서 본 모양에 쓴 수를 모두 더하면 쌓기나무 수!", [g62_5_1, g62_5_2, g62_5_3, g62_5_4, g62_5_5, g62_5_6]),
    ("비의 성질과 비례식", "비례식에서 외항의 곱 = 내항의 곱", [g62_6_1, g62_6_2, g62_6_3, g62_6_4, g62_6_5, g62_6_6, g62_6_7]),
    ("비례배분", "전체 × (내 몫의 비 ÷ 비의 합)", [g62_7_1, g62_7_2, g62_7_3, g62_7_4, g62_7_5, g62_7_6, g62_7_7]),
    ("원주와 원주율", "원주 = 지름 × 원주율", [g62_8_1, g62_8_2, g62_8_3, g62_8_4, g62_8_5, g62_8_6, g62_8_7]),
    ("원의 넓이", "원의 넓이 = 반지름 × 반지름 × 원주율", [g62_9_1, g62_9_2, g62_9_3, g62_9_4, g62_9_5, g62_9_6, g62_9_7]),
    ("원기둥·원뿔·구", "원기둥 옆면의 가로 = 밑면의 둘레, 세로 = 높이", [g62_10_1, g62_10_2, g62_10_3, g62_10_4, g62_10_5, g62_10_6, g62_10_7]),
]
