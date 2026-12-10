# 초등 5-1 문장제 템플릿 (2022 개정)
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


def coprime(r, lo, hi):
    while True:
        p, q = r.randint(lo, hi), r.randint(lo, hi)
        if p != q and gcd(p, q) == 1:
            return p, q


def lcm(a, b):
    return a * b // gcd(a, b)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def frac(r, lo=2, hi=12):
    """기약 진분수"""
    while True:
        b = r.randint(lo, hi); a = r.randint(1, b - 1)
        if gcd(a, b) == 1:
            return Fraction(a, b)


def RO(w):
    """'으로/로' (ㄹ 받침·숫자 1,7,8 뒤에는 '로')"""
    w = str(w); ch = w[-1]
    if ch.isdigit():
        return w + ("로" if ch in "1782459" or ch not in "0367" else "으로")
    if "가" <= ch <= "힣":
        jong = (ord(ch) - 0xAC00) % 28
        return w + ("로" if jong in (0, 8) else "으로")
    return w + "로"


def lcm_all(fs):
    L = 1
    for f in fs:
        L = lcm(L, Fraction(f).denominator)
    return L


def nice(fs, maxL=24):
    """분모가 서로 다르고 공통분모가 maxL 이하"""
    ds = [Fraction(f).denominator for f in fs]
    return len(set(ds)) >= 2 and lcm_all(fs) <= maxL


def rhombus_svg(d1, d2):
    return (f'<svg viewBox="0 0 110 72" class="fig" style="width:30mm">'
            f'<polygon points="55,6 95,36 55,66 15,36" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<line x1="15" y1="36" x2="95" y2="36" stroke="{RED}" stroke-dasharray="3,2"/>'
            f'<line x1="55" y1="6" x2="55" y2="66" stroke="{RED}" stroke-dasharray="3,2"/>'
            f'<text x="75" y="33" font-size="8" fill="#222">{d1}</text>'
            f'<text x="58" y="56" font-size="8" fill="{RED}">{d2}</text></svg>')


def trap_svg(top, bot, h):
    return (f'<svg viewBox="0 0 110 76" class="fig" style="width:30mm">'
            f'<polygon points="12,60 98,60 74,14 34,14" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<line x1="34" y1="14" x2="34" y2="60" stroke="{RED}" stroke-dasharray="3,2"/>'
            f'<text x="54" y="10" font-size="8" text-anchor="middle" fill="#222">{top}</text>'
            f'<text x="55" y="71" font-size="8" text-anchor="middle" fill="#222">{bot}</text>'
            f'<text x="37" y="41" font-size="8" fill="{RED}">{h}</text></svg>')


# ---------- Part 1 혼합 계산 (덧셈·뺄셈·곱셈) ----------
def g51_1_1(r):
    a = r.randint(18, 40); b = r.randint(5, a - 6); c = r.randint(4, 20)
    s = r.choice([("버스", "정류장", "명"), ("지하철 한 칸", "역", "명"), ("놀이 기차", "정거장", "명")])
    return P(f"{s[0]}에 {a}명이 타고 있었습니다. 다음 {s[1]}에서 {b}명이 내리고 {c}명이 탔습니다. 지금 {s[0]}에 탄 사람은 몇 명일까요?",
             f"{a}-{b}+{c}={a-b+c}", f"{a-b+c}명", "덧셈·뺄셈")


def g51_1_2(r):
    shop = r.choice([("문구점", [("공책", "권", 900), ("볼펜", "자루", 700), ("지우개", "개", 500)]),
                     ("빵집", [("소금빵", "개", 1800), ("우유", "개", 1200), ("쿠키", "개", 800)]),
                     ("과일 가게", [("사과", "개", 1500), ("배", "개", 2500), ("귤", "개", 400)])])
    (i1, u1, p1), (i2, u2, p2) = r.sample(shop[1], 2)
    k1, k2 = r.randint(2, 4), r.randint(2, 5)
    tot = p1 * k1 + p2 * k2
    pay = next(x for x in (5000, 10000, 20000, 50000) if x > tot)
    return P(f"{J(nm(r),'은는')} {shop[0]}에서 {N(p1)}원짜리 {i1} {k1}{UJ(u1,'과와')} {N(p2)}원짜리 {i2} {k2}{UJ(u2,'을를')} 사고 {N(pay)}원을 냈습니다. 거스름돈은 얼마일까요?",
             f"{pay}-({p1}×{k1}+{p2}×{k2})={pay-tot}", f"{N(pay-tot)}원", "거스름돈")


def g51_1_3(r):
    a, b = r.randint(8, 25), r.randint(4, 9); T = a * b + r.randint(10, 120)
    if r.random() < 0.5:
        return P(f"{T}쪽짜리 동화책을 하루에 {a}쪽씩 {b}일 동안 읽었습니다. 남은 쪽수는 몇 쪽일까요?",
                 f"{T}-{a}×{b}={T-a*b}", f"{T-a*b}쪽", "곱셈·뺄셈")
    return P(f"색종이가 {T}장 있습니다. 미술 시간마다 {a}장씩 {b}번 썼다면 남은 색종이는 몇 장일까요?",
             f"{T}-{a}×{b}={T-a*b}", f"{T-a*b}장", "곱셈·뺄셈")


def g51_1_4(r):
    place = r.choice(["수영장", "박물관", "과학관", "동물원"])
    p1 = r.randrange(4000, 9001, 500); p2 = r.randrange(1500, p1 - 999, 500); n1, n2 = r.randint(1, 3), r.randint(2, 5)
    tot = p1 * n1 + p2 * n2
    fig = table_html(["구분", "입장료"], [["어른", f"{N(p1)}원"], ["어린이", f"{N(p2)}원"]])
    return P(f"{place} 입장료입니다. 어른 {n1}명과 어린이 {n2}명이 입장하려면 모두 얼마를 내야 할까요?",
             f"{p1}×{n1}+{p2}×{n2}={tot}", f"{N(tot)}원", "표 읽기", fig)


def g51_1_5(r):
    while True:
        a, b, c, d = r.randint(8, 15), r.randint(3, 8), r.randint(6, 12), r.randint(2, 7)
        if a * b - c * d > 0:
            break
    f1, f2 = r.choice([("사과", "배"), ("귤", "감"), ("자두", "복숭아")])
    return P(f"{J(f1,'이가')} 한 상자에 {a}개씩 {b}상자, {J(f2,'이가')} 한 상자에 {c}개씩 {d}상자 있습니다. {J(f1,'은는')} {f2}보다 몇 개 더 많을까요?",
             f"{a}×{b}-{c}×{d}={a*b-c*d}", f"{a*b-c*d}개", "곱셈·뺄셈")


def g51_1_6(r):
    a, b, c = r.randint(2, 4), r.randint(2, 4), r.randint(4, 9)
    s = r.choice([("한 모둠에 남학생", "여학생", "모둠", "학생", "명"),
                  ("한 바구니에 사과", "배", "바구니", "과일", "개"),
                  ("한 묶음에 빨간 풍선", "파란 풍선", "묶음", "풍선", "개")])
    return P(f"{s[0]} {a}{s[4]}, {s[1]} {b}{s[4]}씩 있습니다. {c}{s[2]}에 있는 {J(s[3],'은는')} 모두 몇 {s[4]}일까요?",
             f"({a}+{b})×{c}={(a+b)*c}", f"{(a+b)*c}{s[4]}", "괄호 계산")


def g51_1_7(r):
    s = r.randrange(3000, 10001, 1000); w = r.randrange(1000, 3001, 500); k = r.randint(2, 5); sp = r.randrange(1000, 4001, 500)
    if s + w * k - sp <= 0:
        sp = 1000
    a = nm(r)
    return P(f"{J(a,'은는')} 저금통에 {N(s)}원이 있었습니다. 일주일에 {N(w)}원씩 {k}주 동안 넣고, {N(sp)}원을 꺼내 썼습니다. 저금통에 남은 돈은 얼마일까요?",
             f"{s}+{w}×{k}-{sp}={s+w*k-sp}", f"{N(s+w*k-sp)}원", "혼합 계산")


# ---------- Part 2 혼합 계산 (나눗셈이 있는 식) ----------
def g51_2_1(r):
    while True:
        a, b = r.randint(3, 8), r.randint(6, 15)
        cs = [c for c in range(3, 10) if a * b % c == 0 and c != a and c != b]
        if cs:
            c = r.choice(cs); break
    s = r.choice([("사탕", "봉지"), ("연필", "타"), ("쿠키", "상자")])
    return P(f"{J(s[0],'이가')} 한 {s[1]}에 {b}개씩 {a}{s[1]} 있습니다. 이 {J(s[0],'을를')} {c}명에게 똑같이 나누어 주면 한 명이 몇 개씩 받을까요?",
             f"{b}×{a}÷{c}={a*b//c}", f"{a*b//c}개", "곱셈·나눗셈")


def g51_2_2(r):
    c = r.randint(3, 7); t = c * r.randint(5, 10); a = r.randint(t // 3, t * 2 // 3); b = t - a
    s = r.choice([("모둠", "모둠"), ("보트", "대"), ("텐트", "개")])
    if s[0] == "모둠":
        q = f"캠프에 남학생 {a}명, 여학생 {b}명이 왔습니다. 한 모둠에 {c}명씩 모둠을 만들면 모두 몇 모둠이 될까요?"
    elif s[0] == "보트":
        q = f"캠프에 남학생 {a}명, 여학생 {b}명이 왔습니다. 한 대에 {c}명씩 보트에 타려면 보트는 몇 대 필요할까요?"
    else:
        q = f"캠프에 남학생 {a}명, 여학생 {b}명이 왔습니다. 한 텐트에서 {c}명씩 자려면 텐트는 몇 개 필요할까요?"
    return P(q, f"({a}+{b})÷{c}={t//c}", f"{t//c}{s[1]}", "덧셈·나눗셈")


def g51_2_3(r):
    k = r.randint(3, 6); unit = r.randrange(300, 1301, 100); m = r.randint(2, 9)
    while m == k:
        m = r.randint(2, 9)
    i = r.choice([("사과", "개"), ("요구르트", "개"), ("공책", "권"), ("볼펜", "자루")])
    return P(f"{i[0]} {k}{i[1]}에 {N(unit*k)}원입니다. 같은 {J(i[0],'을를')} {m}{i[1]} 사려면 얼마가 필요할까요?",
             f"{unit*k}÷{k}×{m}={unit*m}", f"{N(unit*m)}원", "나눗셈·곱셈")


def g51_2_4(r):
    k = r.choice([3, 4, 5, 6]); m = r.randint(2, 3)
    while True:
        p = r.randrange(12000, 24001, 1000)
        if (p * m) % (k * 100) == 0:
            break
    food, u = r.choice([("피자", "판"), ("치킨", "마리"), ("케이크", "개")])
    return P(f"친구 {k}명이 한 {u}에 {N(p)}원인 {food} {m}{UJ(u,'을를')} 사고, 값을 똑같이 나누어 내기로 했습니다. 한 명이 얼마씩 내면 될까요?",
             f"{p}×{m}÷{k}={p*m//k}", f"{N(p*m//k)}원", "곱셈·나눗셈")


def g51_2_5(r):
    a = r.randint(3, 9); x = r.randint(6, 30); b = r.randint(5, 40)
    if r.random() < 0.5:
        c = x * a + b
        return P(f"어떤 수에 {J(a,'을를')} 곱한 다음 {J(b,'을를')} 더했더니 {J(c,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
                 f"({c}-{b})÷{a}={x}", f"{x}", "어떤 수")
    y = x * a; c = x - b if x > b else x + b
    if x > b:
        return P(f"어떤 수를 {RO(a)} 나눈 다음 {J(b,'을를')} 뺐더니 {J(c,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
                 f"({c}+{b})×{a}={y}", f"{y}", "어떤 수")
    return P(f"어떤 수를 {RO(a)} 나눈 다음 {J(b,'을를')} 더했더니 {J(c,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"({c}-{b})×{a}={y}", f"{y}", "어떤 수")


def g51_2_6(r):
    while True:
        b, c, d = r.randint(3, 8), r.randint(2, 5), r.randint(2, 6)
        q = r.randint(2, 9); a = b * c + d * q
        if a < 150:
            break
    i = r.choice([("사탕", "개"), ("색종이", "장"), ("구슬", "개")])
    return P(f"{i[0]} {a}{i[1]} 중에서 {b}명에게 {c}{i[1]}씩 나누어 주고, 남은 {J(i[0],'을를')} {d}명이 똑같이 나누어 가졌습니다. 이 {d}명은 한 명이 몇 {i[1]}씩 가졌을까요?",
             f"({a}-{b}×{c})÷{d}={q}", f"{q}{i[1]}", "사칙 혼합")


def g51_2_7(r):
    menu = [("김밥", r.randrange(2500, 4001, 500)), ("떡볶이", r.randrange(3000, 5001, 500)),
            ("라면", r.randrange(3000, 4501, 500)), ("만두", r.randrange(3500, 5501, 500))]
    while True:
        (m1, p1), (m2, p2) = r.sample(menu, 2); k1, k2 = r.randint(1, 3), r.randint(1, 3); n = r.randint(2, 5)
        tot = p1 * k1 + p2 * k2
        if tot % (n * 100) == 0:
            break
    fig = table_html(["메뉴", "가격"], [[m, f"{N(p)}원"] for m, p in menu])
    return P(f"분식집 가격표입니다. 친구 {n}명이 {m1} {k1}인분과 {m2} {k2}인분을 먹고 값을 똑같이 나누어 냈습니다. 한 명이 낸 돈은 얼마일까요?",
             f"({p1}×{k1}+{p2}×{k2})÷{n}={tot//n}", f"{N(tot//n)}원", "표 읽기", fig)


# ---------- Part 3 약수와 배수 ----------
def g51_3_1(r):
    n = r.choice([12, 16, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48])
    i = r.choice([("쿠키", "개", "사람", "사람에게"), ("구슬", "개", "봉지", "봉지에"), ("색종이", "장", "모둠", "모둠에")])
    ds = divisors(n)
    return P(f"{i[0]} {n}{UJ(i[1],'을를')} 남김없이 똑같이 나누어 주려고 합니다. 나누어 받는 {i[2]} 수가 될 수 있는 수는 모두 몇 가지일까요? (한 {i[3]} 모두 주는 경우도 셉니다.)",
             f"{n}의 약수: {', '.join(map(str, ds))}", f"{len(ds)}가지", "약수의 개수")


def g51_3_2(r):
    n, k = r.randint(50, 200), r.randint(3, 9)
    if r.random() < 0.5:
        return P(f"1부터 {n}까지의 자연수 중에서 {k}의 배수는 모두 몇 개일까요?",
                 f"{n}÷{k}={n//k}…{n%k}", f"{n//k}개", "배수의 개수")
    return P(f"번호가 1번부터 {n}번까지인 사물함이 있습니다. 번호가 {k}의 배수인 사물함에 스티커를 붙이면 스티커는 모두 몇 장 필요할까요?",
             f"{n}÷{k}={n//k}…{n%k}", f"{n//k}장", "배수의 개수")


def g51_3_3(r):
    k = r.choice([8, 10, 12, 15, 20, 25]); n = r.randint(3, 8); h = r.randint(6, 9)
    t = h * 60 + (n - 1) * k; H, M = divmod(t, 60)
    s = r.choice(["버스", "기차", "셔틀버스"])
    return P(f"{s} 첫차가 오전 {h}시에 출발하고, {k}분마다 한 대씩 출발합니다. {n}번째 {J(s,'이가')} 출발하는 시각은 오전 몇 시 몇 분일까요?",
             f"{k}×{n-1}={k*(n-1)}(분)", f"오전 {H}시 {M}분" if M else f"오전 {H}시", "배수 활용")


def g51_3_4(r):
    while True:
        n = r.choice([24, 30, 36, 40, 42, 48, 60, 72]); lo, hi = r.choice([(3, 9), (4, 10), (5, 12)])
        ds = [d for d in divisors(n) if lo <= d <= hi]
        if 2 <= len(ds) <= 4:
            break
    s = r.choice(["의자", "화분", "책상"])
    return P(f"{s} {n}개를 여러 줄로 놓으려고 합니다. 한 줄에 놓는 수를 똑같이 하고, {lo}개 이상 {hi}개 이하로 하려면 한 줄에 몇 개씩 놓을 수 있는지 모두 구하세요.",
             f"{n}의 약수 중 {lo}~{hi}: {', '.join(map(str, ds))}", ", ".join(f"{d}개" for d in ds), "약수 찾기")


def g51_3_5(r):
    while True:
        a, b = r.randint(4, 12), r.randint(4, 12)
        L = lcm(a, b)
        if a != b and L not in (a, b) and 20 <= L <= 60:
            break
    lo = r.randint(L + 1, 2 * L - 1); hi = lo + L - 1
    v = [x for x in range(lo, hi + 1) if x % L == 0][0]
    i, u = r.choice([("연필", "자루"), ("사탕", "개"), ("공책", "권")])
    return P(f"{J(i,'을를')} {a}{u}씩 묶어도, {b}{u}씩 묶어도 남는 것이 없습니다. {J(i,'이가')} {lo}{u}부터 {hi}{u} 사이라면 {J(i,'은는')} 몇 {u}일까요?",
             f"{J(a,'과와')} {b}의 공배수: {L}, {2*L}, {3*L}, …", f"{v}{u}", "공배수")


def g51_3_6(r):
    k = r.choice([3, 4, 5, 6])
    while True:
        v = [r.randint(20, 32) for _ in range(4)]
        c = sum(1 for x in v if x % k == 0)
        if 1 <= c <= 3 and len(set(v)) == 4:
            break
    ok = [f"{i+1}반" for i, x in enumerate(v) if x % k == 0]
    fig = table_rows_html([["반", "1반", "2반", "3반", "4반"], ["학생 수(명)"] + v])
    return P(f"반별 학생 수입니다. 반마다 {k}명씩 모둠을 만들 때, 남는 학생이 없는 반을 모두 찾으세요.",
             ", ".join(f"{x}÷{k}={x//k}…{x%k}" for x in v), ", ".join(ok), "배수 찾기(표)", fig)


# ---------- Part 4 최대공약수와 최소공배수 ----------
def g51_4_1(r):
    g = r.randint(3, 9); p, q = coprime(r, 2, 7); A, B = g * p, g * q
    s = r.choice([("연필", "자루", "지우개", "개"), ("초콜릿", "개", "사탕", "개"), ("공책", "권", "색연필", "자루")])
    return P(f"{s[0]} {A}{UJ(s[1],'과와')} {s[2]} {B}{UJ(s[3],'을를')} 최대한 많은 친구에게 남김없이 똑같이 나누어 주려고 합니다. 최대 몇 명에게 나누어 줄 수 있을까요?",
             f"{J(A,'과와')} {B}의 최대공약수 = {g}", f"{g}명", "최대공약수")


def g51_4_2(r):
    while True:
        a, b = r.choice([6, 8, 10, 12, 15, 20]), r.choice([8, 9, 10, 12, 15, 18, 20])
        l = lcm(a, b)
        if a != b and l <= 90 and l not in (a, b):
            break
    h = r.randint(7, 10)
    H, M = divmod(h * 60 + l, 60)
    s = r.choice([("가 버스는", "나 버스는", "출발합니다", "출발했다면", "출발하는"),
                  ("빨간 전등은", "파란 전등은", "켜집니다", "켜졌다면", "켜지는"),
                  ("가 분수대는", "나 분수대는", "물을 뿜습니다", "물을 뿜었다면", "물을 뿜는")])
    return P(f"{s[0]} {a}분마다, {s[1]} {b}분마다 {s[2]}. 오전 {h}시에 동시에 {s[3]} 다음에 동시에 {s[4]} 시각은 언제일까요?",
             f"{J(a,'과와')} {b}의 최소공배수 = {l}(분)", f"오전 {H}시 {M}분" if M else f"오전 {H}시", "최소공배수")


def g51_4_3(r):
    g = r.randint(4, 12); p, q = coprime(r, 2, 6)
    return P(f"가로 {g*p}cm, 세로 {g*q}cm인 직사각형 종이를 남는 부분 없이 똑같은 정사각형 여러 장으로 자르려고 합니다. 가장 큰 정사각형의 한 변은 몇 cm일까요?",
             f"{J(g*p,'과와')} {g*q}의 최대공약수 = {g}", f"{g}cm", "최대공약수", rect_svg(f"{g*p}cm", f"{g*q}cm"))


def g51_4_4(r):
    while True:
        a, b = r.randint(4, 12), r.randint(4, 12)
        if a != b and a % b and b % a:
            break
    l = lcm(a, b)
    return P(f"가로 {a}cm, 세로 {b}cm인 카드를 같은 방향으로 겹치지 않게 빈틈없이 늘어놓아 가장 작은 정사각형을 만들려고 합니다. 정사각형의 한 변은 몇 cm일까요?",
             f"{J(a,'과와')} {b}의 최소공배수 = {l}", f"{l}cm", "최소공배수")


def g51_4_5(r):
    g = r.randint(3, 8); p, q = coprime(r, 2, 7); A, B = g * p, g * q
    f1, f2 = r.choice([("사과", "배"), ("귤", "감"), ("빵", "우유")])
    return P(f"{f1} {A}개와 {f2} {B}개를 최대한 많은 바구니에 남김없이 똑같이 나누어 담으려고 합니다. 한 바구니에 {J(f1,'과와')} {J(f2,'을를')} 각각 몇 개씩 담게 될까요?",
             f"최대공약수 {g}, {A}÷{g}={p}, {B}÷{g}={q}", f"{f1} {p}개, {f2} {q}개", "최대공약수")


def g51_4_6(r):
    while True:
        a, b = r.randint(12, 40), r.randint(12, 40)
        l = lcm(a, b)
        if a > b and l not in (a, b) and l // a <= 8:
            break
    return P(f"톱니 수가 {a}개인 톱니바퀴 가와 {b}개인 톱니바퀴 나가 맞물려 돌고 있습니다. 처음 맞물린 두 톱니가 다시 처음으로 맞물리려면 가는 적어도 몇 바퀴 돌아야 할까요?",
             f"{J(a,'과와')} {b}의 최소공배수 = {l}, {l}÷{a}={l//a}", f"{l//a}바퀴", "최소공배수")


def g51_4_7(r):
    g = r.randint(3, 8); p, q = coprime(r, 3, 8); A, B = g * p, g * q
    fig = table_rows_html([["", "남학생", "여학생"], ["학생 수(명)", A, B]])
    return P(f"체육 대회에 나온 학생 수입니다. 남학생과 여학생을 각각 똑같이 나누어 최대한 많은 팀을 만들려고 합니다. 팀은 몇 개 만들 수 있을까요?",
             f"{J(A,'과와')} {B}의 최대공약수 = {g}", f"{g}개", "최대공약수(표)", fig)


# ---------- Part 5 규칙과 대응 ----------
def g51_5_1(r):
    s = r.choice([("세발자전거 수(대)", "바퀴 수(개)", 3, "세발자전거", "대", "바퀴", "개"),
                  ("문어 수(마리)", "다리 수(개)", 8, "문어", "마리", "다리", "개"),
                  ("오리 수(마리)", "다리 수(개)", 2, "오리", "마리", "다리", "개"),
                  ("상자 수(개)", "초콜릿 수(개)", r.randint(5, 12), "상자", "개", "초콜릿", "개")])
    m = s[2]; k = r.randint(6, 15)
    fig = table_rows_html([[s[0], 1, 2, 3, 4], [s[1], m, 2 * m, 3 * m, "?"]])
    return P(f"{s[3]} 수와 {s[5]} 수 사이의 대응 관계를 표로 나타냈습니다. {s[3]} {k}{s[4]}의 {s[5]} 수는 몇 {s[6]}일까요?",
             f"△=○×{m}, {k}×{m}={k*m}", f"{k*m}{s[6]}", "대응 관계(표)", fig)


def g51_5_2(r):
    a = nm(r); k = r.randint(8, 15)
    o, d = r.choice([("형", r.randint(2, 6)), ("언니", r.randint(2, 6)), ("엄마", r.randint(26, 35))])
    if r.random() < 0.5:
        return P(f"{a}의 나이와 {o}의 나이는 항상 {d}살 차이가 나고, {J(o,'이가')} 더 많습니다. {J(a,'이가')} {k}살일 때 {J(o,'은는')} 몇 살일까요?",
                 f"○+{d}=△, {k}+{d}={k+d}", f"{k+d}살", "대응 관계")
    return P(f"{a}의 나이와 {o}의 나이는 항상 {d}살 차이가 나고, {J(o,'이가')} 더 많습니다. {J(o,'이가')} {k+d}살일 때 {J(a,'은는')} 몇 살일까요?",
             f"△-{d}=○, {k+d}-{d}={k}", f"{k}살", "대응 관계")


def g51_5_3(r):
    t = r.choice([("정사각형", 3, 4), ("삼각형", 2, 3)])
    k = r.randint(6, 20)
    fig = table_rows_html([[f"{t[0]} 수(개)", 1, 2, 3], ["성냥개비 수(개)", t[2], t[2] + t[1], t[2] + 2 * t[1]]])
    return P(f"성냥개비로 {J(t[0],'을를')} 옆으로 이어 붙여 만듭니다. 표를 보고 {t[0]} {k}개를 만들 때 필요한 성냥개비는 몇 개인지 구하세요.",
             f"{k}×{t[1]}+1={k*t[1]+1}", f"{k*t[1]+1}개", "규칙 찾기(표)", fig)


def g51_5_4(r):
    a = r.randint(4, 15); k = r.randint(5, 12)
    s = r.choice([("기계", "인형을", "개"), ("제빵사", "빵을", "개"), ("인쇄기", "전단지를", "장")])
    if r.random() < 0.5:
        return P(f"어떤 {J(s[0],'은는')} 1분에 {s[1]} {a}{s[2]}씩 만듭니다. 같은 빠르기로 {k}분 동안 만들면 몇 {s[2]}일까요?",
                 f"△=○×{a}, {k}×{a}={k*a}", f"{k*a}{s[2]}", "대응 관계")
    return P(f"어떤 {J(s[0],'은는')} 1분에 {s[1]} {a}{s[2]}씩 만듭니다. {s[1]} {a*k}{s[2]} 만드는 데 몇 분이 걸릴까요?",
             f"○=△÷{a}, {a*k}÷{a}={k}", f"{k}분", "대응 관계")


def g51_5_5(r):
    c = r.choice([("베이징", 1), ("방콕", 2), ("두바이", 5)])
    H = r.randint(13, 23); h2 = H - c[1]
    def t(x):
        return f"오전 {x}시" if x < 12 else ("낮 12시" if x == 12 else f"오후 {x-12}시")
    return P(f"{c[0]}의 시각은 서울보다 {c[1]}시간 느립니다. 서울이 {t(H)}일 때 {J(c[0],'은는')} 몇 시일까요?",
             f"{H}-{c[1]}={h2}(시)", t(h2), "대응 관계")


def g51_5_6(r):
    k = r.randint(5, 15); m = r.randint(2, 6)
    s = r.choice(["통나무", "긴 막대", "색 테이프"])
    if r.random() < 0.5:
        return P(f"{J(s,'을를')} 한 번 자르면 2도막, 두 번 자르면 3도막이 됩니다. {k}도막으로 만들려면 몇 번 잘라야 할까요?",
                 f"○=△-1, {k}-1={k-1}", f"{k-1}번", "대응 관계")
    return P(f"{J(s,'을를')} 한 번 자르는 데 {m}분이 걸립니다. 쉬지 않고 잘라서 {k}도막으로 만들려면 모두 몇 분이 걸릴까요?",
             f"({k}-1)×{m}={(k-1)*m}", f"{(k-1)*m}분", "대응 관계")


def g51_5_7(r):
    s = r.choice([("의자 수(개)", "다리 수(개)", "×", 4), ("자동차 수(대)", "바퀴 수(개)", "×", 4),
                  ("동생 나이(살)", "형 나이(살)", "+", r.randint(2, 5)), ("만든 날(일)", "접은 학 수(개)", "×", r.randint(5, 12))])
    o, m = s[2], s[3]
    xs = [1, 2, 3, 4] if o == "×" else [7, 8, 9, 10]
    ys = [x * m if o == "×" else x + m for x in xs]
    fig = table_rows_html([[s[0] + "(○)"] + xs, [s[1] + "(△)"] + ys])
    return P(f"표를 보고 ○와 △ 사이의 대응 관계를 식으로 나타내세요.",
             f"△÷○={m}" if o == "×" else f"△-○={m}", f"△=○{o}{m}", "식으로 나타내기", fig)


# ---------- Part 6 약분과 통분 ----------
def g51_6_1(r):
    while True:
        n = r.choice([12, 15, 18, 20, 24, 25, 30, 32, 36, 40]); k = r.randint(2, n - 2)
        if gcd(k, n) > 1:
            break
    fr = Fraction(k, n)
    s = r.choice([(f"우리 반 학생 {n}명 중에서 {k}명이 안경을 썼습니다.", "안경을 쓴 학생은"),
                  (f"귤 {n}개 중에서 {k}개를 먹었습니다.", "먹은 귤은"),
                  (f"{n}쪽짜리 책을 {k}쪽 읽었습니다.", "읽은 쪽수는")])
    return P(f"{s[0]} {s[1]} 전체의 몇 분의 몇인지 기약분수로 나타내세요.",
             f"{k}/{n}={Fp(fr)}", F(fr), "약분")


def g51_6_2(r):
    fr = frac(r, 2, 9); k = r.randint(2, 6); c = fr.denominator * k
    s = r.choice([("피자 한 판의", "먹었습니다"), ("케이크의", "먹었습니다"), ("운동장의", "청소했습니다")])
    return P(f"{s[0]} {FJ(fr,'을를')} {s[1]}. 이것을 분모가 {c}인 분수로 나타내면 몇 분의 몇일까요?",
             f"{fr.numerator}/{fr.denominator}={fr.numerator*k}/{c}",
             f'<span class="fr"><span>{fr.numerator*k}</span><span>{c}</span></span>', "같은 크기 분수")


def g51_6_3(r):
    while True:
        a, b = frac(r, 3, 12), frac(r, 3, 12)
        if a.denominator % b.denominator and b.denominator % a.denominator and lcm(a.denominator, b.denominator) <= 40:
            break
    L = lcm(a.denominator, b.denominator)
    x, y = a.numerator * L // a.denominator, b.numerator * L // b.denominator
    fx = lambda n: f'<span class="fr"><span>{n}</span><span>{L}</span></span>'
    return P(f"두 분수 {FJ(a,'과와')} {FJ(b,'을를')} 가장 작은 공통분모로 통분하세요.",
             f"{J(a.denominator,'과와')} {b.denominator}의 최소공배수 {L}, {Fp(a)}={x}/{L}, {Fp(b)}={y}/{L}", f"{fx(x)}, {fx(y)}", "통분")


def g51_6_4(r):
    while True:
        a, b = frac(r, 3, 12), frac(r, 3, 12)
        if a != b and nice([a, b]):
            break
    n1, n2 = nm(r, 2)
    L = lcm(a.denominator, b.denominator)
    s = r.choice([("우유를", "L", "마셨습니다", "더 많이 마셨을까요"), ("끈을", "m", "사용했습니다", "더 많이 사용했을까요"),
                  ("밀가루를", "kg", "썼습니다", "더 많이 썼을까요")])
    win = n1 if a > b else n2
    return P(f"{J(n1,'은는')} {s[0]} {F(a)}{s[1]}, {J(n2,'은는')} {F(b)}{s[1]} {s[2]}. 누가 {s[3]}?",
             f"{Fp(a)}={a.numerator*L//a.denominator}/{L}, {Fp(b)}={b.numerator*L//b.denominator}/{L}", win, "크기 비교")


def g51_6_5(r):
    q = r.choice([2, 4, 5, 10, 20, 25])
    while True:
        p = r.randint(1, q - 1)
        if gcd(p, q) == 1:
            break
    fr = Fraction(p, q); dv = Decimal(p) / Decimal(q)
    while True:
        e = Decimal(r.randint(1, 19)) / 20
        if e != dv:
            break
    s = r.choice([("빨간 리본", "파란 리본", "m", "더 길까요"), ("사과 주스", "포도 주스", "L", "더 많을까요"), ("감자", "고구마", "kg", "더 무거울까요")])
    win = s[0] if dv > e else s[1]
    return P(f"{J(s[0],'은는')} {F(fr)}{s[2]}, {J(s[1],'은는')} {D(e)}{s[2]}입니다. 어느 것이 {s[3]}?",
             f"{p}/{q}={D(dv)}", win, "분수·소수 비교")


def g51_6_6(r):
    while True:
        fs = [frac(r, 3, 10) for _ in range(3)]
        if len(set(fs)) == 3 and nice(fs, 60):
            break
    ns = r.sample(NAMES, 3)
    s = r.choice([("공부한 시간(시간)", "가장 오래 공부한"), ("달린 거리(km)", "가장 멀리 달린"), ("마신 물(L)", "가장 많이 마신")])
    win = ns[fs.index(max(fs))]
    fig = table_rows_html([["이름"] + ns, [s[0]] + [F(f) for f in fs]])
    return P(f"세 사람이 {s[0].split('(')[0].replace('공부한 시간','공부한 시간을').replace('달린 거리','달린 거리를').replace('마신 물','마신 물의 양을')} 나타낸 표입니다. {s[1]} 사람은 누구일까요?",
             ", ".join(Fp(f) for f in fs), win, "크기 비교(표)", fig)


def g51_6_7(r):
    while True:
        d = r.choice([6, 8, 10, 12, 15, 18, 20, 24])
        a, b = frac(r, 2, 6), frac(r, 2, 6)
        if a < b and d % a.denominator == 0 and d % b.denominator == 0 and (b - a) * d >= 2:
            break
    lo, hi = a * d, b * d
    cnt = hi.numerator - lo.numerator - 1
    return P(f"{F(a)}보다 크고 {F(b)}보다 작은 분수 중에서 분모가 {d}인 분수는 모두 몇 개일까요?",
             f"{Fp(a)}={lo.numerator}/{d}, {Fp(b)}={hi.numerator}/{d}", f"{cnt}개", "분수의 범위")


# ---------- Part 7 분수의 덧셈 ----------
def g51_7_1(r):
    while True:
        a, b = frac(r, 2, 10), frac(r, 2, 10)
        if nice([a, b]):
            break
    s = a + b
    c = r.randrange(3)
    if c == 0:
        q = f"우유를 아침에 {F(a)}L, 저녁에 {F(b)}L 마셨습니다. 하루 동안 마신 우유는 모두 몇 L일까요?"; ans = f"{F(s)}L"
    elif c == 1:
        q = f"상자를 묶는 데 끈을 {F(a)}m, 꽃다발을 묶는 데 {F(b)}m 썼습니다. 쓴 끈은 모두 몇 m일까요?"; ans = f"{F(s)}m"
    else:
        q = f"{J(nm(r),'은는')} 숙제를 어제 전체의 {F(a)}, 오늘 전체의 {F(b)}만큼 했습니다. 이틀 동안 한 숙제는 전체의 얼마일까요?"; ans = F(s)
    return P(q, f"{Fp(a)}+{Fp(b)}={Fp(s)}", ans, "진분수 덧셈")


def g51_7_2(r):
    while True:
        a = r.randint(1, 4) + frac(r, 2, 9); b = r.randint(1, 3) + frac(r, 2, 9)
        if nice([a, b]):
            break
    s = a + b
    t = r.choice([("빨간 끈", "파란 끈", "m", "두 끈의 길이는 모두 몇 m일까요?"),
                  ("감자", "고구마", "kg", "감자와 고구마는 모두 몇 kg일까요?"), ("물", "주스", "L", "물과 주스는 모두 몇 L일까요?")])
    return P(f"{t[0]} {F(a)}{UJ(t[2],'과와')} {t[1]} {F(b)}{UJ(t[2],'이가')} 있습니다. {t[3]}",
             f"{Fp(a)}+{Fp(b)}={Fp(s)}", f"{F(s)}{t[2]}", "대분수 덧셈")


def g51_7_3(r):
    while True:
        fs = [frac(r, 2, 8) for _ in range(3)]
        if nice(fs):
            break
    s = sum(fs)
    t = r.choice([("물을 ", "L", "마셨습니다"), ("", "km", "걸었습니다"), ("책을 ", "시간", "읽었습니다")])
    return P(f"{J(nm(r),'은는')} {t[0]}월요일에 {F(fs[0])}{t[1]}, 화요일에 {F(fs[1])}{t[1]}, 수요일에 {F(fs[2])}{t[1]} {t[2]}. 사흘 동안 모두 몇 {t[1]}일까요?".replace("  ", " "),
             f"{Fp(fs[0])}+{Fp(fs[1])}+{Fp(fs[2])}={Fp(s)}", f"{F(s)}{t[1]}", "세 분수 덧셈")


def g51_7_4(r):
    ns = r.sample(NAMES, 3)
    while True:
        fs = [frac(r, 2, 8) + r.randint(0, 2) for _ in range(3)]
        i, j = r.sample(range(3), 2)
        if len(set(fs)) == 3 and nice([fs[i], fs[j]]):
            break
    s = fs[i] + fs[j]
    fig = table_rows_html([["이름"] + ns, ["캔 감자(kg)"] + [F(f) for f in fs]])
    return P(f"주말 농장에서 세 사람이 캔 감자의 무게입니다. {J(ns[i],'과와')} {J(ns[j],'이가')} 캔 감자는 모두 몇 kg일까요?",
             f"{Fp(fs[i])}+{Fp(fs[j])}={Fp(s)}", f"{F(s)}kg", "표 읽기", fig)


def g51_7_5(r):
    while True:
        a, b = frac(r, 2, 9), frac(r, 2, 9) + r.randint(1, 3)
        if nice([a, b]):
            break
    x = a + b
    return P(f"어떤 수에서 {FJ(a,'을를')} 뺐더니 {FJ(b,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"{Fp(b)}+{Fp(a)}={Fp(x)}", F(x), "어떤 수")


def g51_7_6(r):
    while True:
        w = r.choice([Fraction(1, 2), Fraction(1, 4), Fraction(3, 4), Fraction(2, 5), Fraction(3, 10)])
        c = r.randint(1, 4) + frac(r, 3, 9)
        if nice([w, c]):
            break
    s = w + c
    t = r.choice([("사과", "사과를"), ("귤", "귤을"), ("감자", "감자를")])
    return P(f"무게가 {F(w)}kg인 빈 바구니에 {t[0]} {F(c)}kg을 담았습니다. {t[1]} 담은 바구니의 무게는 몇 kg일까요?",
             f"{Fp(w)}+{Fp(c)}={Fp(s)}", f"{F(s)}kg", "대분수 덧셈")


# ---------- Part 8 분수의 뺄셈 ----------
def g51_8_1(r):
    while True:
        a, b = frac(r, 2, 10), frac(r, 2, 10)
        if a > b and nice([a, b]):
            break
    s = a - b
    t = r.choice([("주스", "L", "마셨습니다", "남은 주스는"), ("리본", "m", "썼습니다", "남은 리본은"), ("설탕", "kg", "썼습니다", "남은 설탕은")])
    return P(f"{t[0]} {F(a)}{t[1]} 중에서 {F(b)}{UJ(t[1],'을를')} {t[2]}. {t[3]} 몇 {t[1]}일까요?",
             f"{Fp(a)}-{Fp(b)}={Fp(s)}", f"{F(s)}{t[1]}", "진분수 뺄셈")


def g51_8_2(r):
    while True:
        a = r.randint(3, 6) + frac(r, 2, 9); b = r.randint(1, 2) + frac(r, 2, 9)
        if nice([a, b]) and (a - int(a)) < (b - int(b)):
            break
    s = a - b
    t = r.choice([("밀가루", "kg", "빵을 만드는 데", "밀가루가"), ("페인트", "L", "벽을 칠하는 데", "페인트가"), ("철사", "m", "작품을 만드는 데", "철사가")])
    return P(f"{t[3]} {F(a)}{t[1]} 있었습니다. {t[2]} {F(b)}{UJ(t[1],'을를')} 썼다면 남은 {J(t[0],'은는')} 몇 {t[1]}일까요?",
             f"{Fp(a)}-{Fp(b)}={Fp(s)}", f"{F(s)}{t[1]}", "받아내림 뺄셈")


def g51_8_3(r):
    while True:
        a, b = frac(r, 2, 8), frac(r, 2, 8)
        if nice([a, b]) and a + b < 1:
            break
    s = 1 - a - b
    t = r.choice(["벽화 그리기", "퍼즐 맞추기", "화단 꾸미기"])
    return P(f"{J(t,'을를')} 첫째 날에 전체의 {F(a)}, 둘째 날에 전체의 {F(b)}만큼 했습니다. 남은 것은 전체의 얼마일까요?",
             f"1-{Fp(a)}-{Fp(b)}={Fp(s)}", F(s), "남은 부분")


def g51_8_4(r):
    while True:
        a, b = frac(r, 2, 9) + r.randint(0, 2), frac(r, 2, 9) + r.randint(0, 2)
        if a != b and nice([a, b]):
            break
    n1, n2 = r.sample(["학교", "도서관", "공원", "수영장", "시장"], 2)
    big = n1 if a > b else n2
    d = abs(a - b)
    return P(f"집에서 {n1}까지는 {F(a)}km, 집에서 {n2}까지는 {F(b)}km입니다. 어느 곳이 집에서 몇 km 더 멀까요?",
             f"{Fp(max(a,b))}-{Fp(min(a,b))}={Fp(d)}", f"{big}, {F(d)}km", "차이 구하기")


def g51_8_5(r):
    while True:
        a, x = frac(r, 2, 8), frac(r, 2, 8) + r.randint(1, 3)
        if nice([a, x]):
            break
    wrong = x + a; right = x - a
    return P(f"어떤 수에서 {FJ(a,'을를')} 빼야 할 것을 잘못하여 더했더니 {FJ(wrong,'이가')} 되었습니다. 바르게 계산한 값은 얼마일까요?",
             f"{Fp(wrong)}-{Fp(a)}={Fp(x)}, {Fp(x)}-{Fp(a)}={Fp(right)}", F(right), "잘못 계산")


def g51_8_6(r):
    ns = r.sample(NAMES, 4)
    while True:
        fs = [frac(r, 2, 10) + 1 for _ in range(4)]
        if len(set(fs)) == 4 and nice([max(fs), min(fs)]):
            break
    d = max(fs) - min(fs)
    fig = table_rows_html([["이름"] + ns, ["멀리뛰기(m)"] + [F(f) for f in fs]])
    return P("네 사람의 멀리뛰기 기록입니다. 가장 멀리 뛴 기록과 가장 짧은 기록의 차는 몇 m일까요?",
             f"{Fp(max(fs))}-{Fp(min(fs))}={Fp(d)}", f"{F(d)}m", "표 읽기", fig)


# ---------- Part 9 다각형의 둘레, 직사각형·평행사변형의 넓이 ----------
def g51_9_1(r):
    k = r.choice([("정삼각형", 3), ("정사각형", 4), ("정오각형", 5), ("정육각형", 6), ("정팔각형", 8)])
    a = r.randint(4, 25)
    if r.random() < 0.5:
        return P(f"한 변의 길이가 {a}cm인 {k[0]}의 둘레는 몇 cm일까요?", f"{a}×{k[1]}={a*k[1]}", f"{a*k[1]}cm", "정다각형 둘레")
    return P(f"철사를 남김없이 사용하여 둘레가 {a*k[1]}cm인 {J(k[0],'을를')} 만들었습니다. 한 변의 길이는 몇 cm일까요?",
             f"{a*k[1]}÷{k[1]}={a}", f"{a}cm", "정다각형 둘레")


def g51_9_2(r):
    w, h = r.randint(6, 20), r.randint(3, 14)
    while w == h:
        h = r.randint(3, 14)
    s = r.choice(["직사각형", "직사각형 모양 꽃밭", "직사각형 모양 액자"])
    u = "m" if "꽃밭" in s else "cm"
    return P(f"둘레가 {2*(w+h)}{u}인 {s}의 가로가 {w}{u}입니다. 이 {s}의 넓이는 몇 {u}²일까요?",
             f"{2*(w+h)}÷2-{w}={h}, {w}×{h}={w*h}", f"{w*h}{u}²", "둘레→넓이")


def g51_9_3(r):
    a = r.randint(4, 15)
    s = r.choice(["정사각형", "정사각형 모양 손수건", "정사각형 모양 타일"])
    return P(f"둘레가 {4*a}cm인 {s}이 있습니다. 이 {s}의 넓이는 몇 cm²일까요?".replace("손수건이", "손수건이"),
             f"{4*a}÷4={a}, {a}×{a}={a*a}", f"{a*a}cm²", "정사각형 넓이")


def g51_9_4(r):
    b, h = r.randint(6, 18), r.randint(4, 12)
    if r.random() < 0.5:
        return P(f"밑변의 길이가 {b}cm, 높이가 {h}cm인 평행사변형의 넓이는 몇 cm²일까요?",
                 f"{b}×{h}={b*h}", f"{b*h}cm²", "평행사변형", para_svg(f"{b}cm", f"{h}cm"))
    return P(f"넓이가 {b*h}cm²인 평행사변형의 밑변의 길이가 {b}cm입니다. 높이는 몇 cm일까요?",
             f"{b*h}÷{b}={h}", f"{h}cm", "평행사변형", para_svg(f"{b}cm", "?"))


def g51_9_5(r):
    if r.random() < 0.5:
        w, h = r.randint(5, 30), r.randint(4, 20)
        s = r.choice(["텃밭", "주차장", "운동장"])
        return P(f"가로 {w}m, 세로 {h}m인 직사각형 모양 {s}의 넓이는 몇 m²일까요?",
                 f"{w}×{h}={w*h}", f"{w*h}m²", "직사각형 넓이", rect_svg(f"{w}m", f"{h}m"))
    w, h = r.randint(2, 9), r.randint(2, 8)
    return P(f"가로 {w}km, 세로 {h}km인 직사각형 모양 공원의 넓이는 몇 km²일까요?",
             f"{w}×{h}={w*h}", f"{w*h}km²", "직사각형 넓이", rect_svg(f"{w}km", f"{h}km"))


def g51_9_6(r):
    w, h = r.sample([1, 2, 3, 4], 2)
    s = r.choice(["돗자리", "칠판", "현수막"])
    return P(f"가로 {w}m, 세로 {h}m인 직사각형 모양 {s}의 넓이는 몇 cm²일까요? (1m=100cm)",
             f"{w*100}×{h*100}={w*h*10000}", f"{N(w*h*10000)}cm²", "넓이 단위")


def g51_9_7(r):
    w, h = r.randint(8, 16), r.randint(6, 12); a = r.randint(2, min(w, h) - 2); b = r.randint(2, min(w, h) - 2)
    return P(f"가로 {w}m, 세로 {h}m인 직사각형 모양 땅에 가로 {a}m, 세로 {b}m인 직사각형 모양 연못을 만들었습니다. 연못을 뺀 땅의 넓이는 몇 m²일까요?",
             f"{w}×{h}-{a}×{b}={w*h-a*b}", f"{w*h-a*b}m²", "넓이의 차")


# ---------- Part 10 삼각형·마름모·사다리꼴의 넓이 ----------
def g51_10_1(r):
    b, h = r.randrange(6, 21, 2), r.randint(4, 14)
    s = r.choice(["삼각형", "삼각형 모양 깃발", "삼각형 모양 텃밭"])
    u = "m" if "텃밭" in s else "cm"
    return P(f"밑변의 길이가 {b}{u}, 높이가 {h}{u}인 {s}의 넓이는 몇 {u}²일까요?",
             f"{b}×{h}÷2={b*h//2}", f"{b*h//2}{u}²", "삼각형 넓이", tri_svg(f"{b}{u}", f"{h}{u}"))


def g51_10_2(r):
    b, h = r.randint(4, 16), r.randint(4, 14)
    A = Fraction(b * h, 2)
    while A.denominator != 1:
        b += 1; A = Fraction(b * h, 2)
    return P(f"넓이가 {A}cm²인 삼각형의 밑변의 길이가 {b}cm입니다. 이 삼각형의 높이는 몇 cm일까요?",
             f"{A}×2÷{b}={h}", f"{h}cm", "높이 구하기", tri_svg(f"{b}cm", "?"))


def g51_10_3(r):
    d1, d2 = r.randint(4, 16), r.randrange(4, 17, 2)
    s = r.choice(["마름모", "마름모 모양 연", "마름모 모양 표지판"])
    return P(f"두 대각선의 길이가 각각 {d1}cm, {d2}cm인 {s}의 넓이는 몇 cm²일까요?",
             f"{d1}×{d2}÷2={d1*d2//2}", f"{d1*d2//2}cm²", "마름모 넓이", rhombus_svg(f"{d1}cm", f"{d2}cm"))


def g51_10_4(r):
    while True:
        a, b, h = r.randint(3, 10), r.randint(8, 18), r.randint(4, 12)
        if a < b and (a + b) * h % 2 == 0:
            break
    s = r.choice(["사다리꼴", "사다리꼴 모양 화단", "사다리꼴 모양 밭"])
    u = "cm" if s == "사다리꼴" else "m"
    return P(f"윗변이 {a}{u}, 아랫변이 {b}{u}, 높이가 {h}{u}인 {s}의 넓이는 몇 {u}²일까요?",
             f"({a}+{b})×{h}÷2={(a+b)*h//2}", f"{(a+b)*h//2}{u}²", "사다리꼴 넓이", trap_svg(f"{a}{u}", f"{b}{u}", f"{h}{u}"))


def g51_10_5(r):
    while True:
        a, b, h = r.randint(3, 10), r.randint(8, 18), r.randint(3, 12)
        if a < b and (a + b) * h % 2 == 0:
            break
    A = (a + b) * h // 2
    return P(f"넓이가 {A}cm²인 사다리꼴의 윗변이 {a}cm, 아랫변이 {b}cm입니다. 이 사다리꼴의 높이는 몇 cm일까요?",
             f"{A}×2÷({a}+{b})={h}", f"{h}cm", "높이 구하기", trap_svg(f"{a}cm", f"{b}cm", "?"))


def g51_10_6(r):
    w, h = r.sample(range(6, 21, 2), 2)
    return P(f"가로 {w}cm, 세로 {h}cm인 직사각형의 네 변의 가운데 점을 이어 마름모를 그렸습니다. 이 마름모의 넓이는 몇 cm²일까요?",
             f"{w}×{h}÷2={w*h//2}", f"{w*h//2}cm²", "마름모 넓이", rect_svg(f"{w}cm", f"{h}cm"))


def g51_10_7(r):
    b1, b2, h = r.randint(3, 10), r.randint(3, 10), r.randrange(4, 15, 2)
    while b1 == b2:
        b2 = r.randint(3, 10)
    return P(f"높이가 {h}cm로 같은 두 삼각형이 있습니다. 밑변이 각각 {b1}cm, {b2}cm일 때 두 삼각형의 넓이의 차는 몇 cm²일까요?",
             f"{max(b1,b2)}×{h}÷2-{min(b1,b2)}×{h}÷2={abs(b1-b2)*h//2}", f"{abs(b1-b2)*h//2}cm²", "넓이 비교")


UNITS = [
    ("자연수의 혼합 계산 ①", "×를 먼저, +와 -는 앞에서부터 차례로! 괄호가 있으면 괄호 먼저.", [g51_1_1, g51_1_2, g51_1_3, g51_1_4, g51_1_5, g51_1_6, g51_1_7]),
    ("자연수의 혼합 계산 ②", "괄호 → ×÷ → +- 순서로 계산해요.", [g51_2_1, g51_2_2, g51_2_3, g51_2_4, g51_2_5, g51_2_6, g51_2_7]),
    ("약수와 배수", "약수는 나누어떨어지게 하는 수, 배수는 몇 배 한 수!", [g51_3_1, g51_3_2, g51_3_3, g51_3_4, g51_3_5, g51_3_6]),
    ("최대공약수와 최소공배수", "똑같이 최대한 나누기는 최대공약수, 다시 만나기는 최소공배수!", [g51_4_1, g51_4_2, g51_4_3, g51_4_4, g51_4_5, g51_4_6, g51_4_7]),
    ("규칙과 대응", "표로 두 양의 관계를 찾고 ○, △로 식을 써요.", [g51_5_1, g51_5_2, g51_5_3, g51_5_4, g51_5_5, g51_5_6, g51_5_7]),
    ("약분과 통분", "분모를 같게 통분하면 크기를 비교할 수 있어요.", [g51_6_1, g51_6_2, g51_6_3, g51_6_4, g51_6_5, g51_6_6, g51_6_7]),
    ("분모가 다른 분수의 덧셈", "통분한 다음 분자끼리 더해요.", [g51_7_1, g51_7_2, g51_7_3, g51_7_4, g51_7_5, g51_7_6]),
    ("분모가 다른 분수의 뺄셈", "통분한 다음 빼요. 모자라면 1을 분수로 바꿔요.", [g51_8_1, g51_8_2, g51_8_3, g51_8_4, g51_8_5, g51_8_6]),
    ("다각형의 둘레와 넓이 ①", "직사각형 가로×세로, 평행사변형 밑변×높이", [g51_9_1, g51_9_2, g51_9_3, g51_9_4, g51_9_5, g51_9_6, g51_9_7]),
    ("다각형의 둘레와 넓이 ②", "삼각형 밑변×높이÷2, 사다리꼴 (윗변+아랫변)×높이÷2", [g51_10_1, g51_10_2, g51_10_3, g51_10_4, g51_10_5, g51_10_6, g51_10_7]),
]
