# 초등 5-2 문장제 템플릿 (2022 개정)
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


def kite_svg(a, b):
    return (f'<svg viewBox="0 0 110 80" class="fig" style="width:28mm">'
            f'<polygon points="55,5 85,28 55,75 25,28" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<line x1="55" y1="2" x2="55" y2="78" stroke="{RED}" stroke-dasharray="3,2"/>'
            f'<text x="74" y="14" font-size="8" fill="#222">{a}</text>'
            f'<text x="73" y="56" font-size="8" fill="#222">{b}</text></svg>')


def spinner_svg(cols):
    """회전판: cols = 칸별 색 이름 리스트"""
    import math
    cmap = {"빨강": RED, "파랑": BLUE, "노랑": "#E9C21B", "초록": GREEN}
    n = len(cols); s = [f'<svg viewBox="0 0 80 80" class="fig" style="width:24mm">']
    for i, c in enumerate(cols):
        a0, a1 = 2 * math.pi * i / n - math.pi / 2, 2 * math.pi * (i + 1) / n - math.pi / 2
        x0, y0, x1, y1 = 40 + 34 * math.cos(a0), 40 + 34 * math.sin(a0), 40 + 34 * math.cos(a1), 40 + 34 * math.sin(a1)
        s.append(f'<path d="M40,40 L{x0:.1f},{y0:.1f} A34,34 0 0,1 {x1:.1f},{y1:.1f} Z" fill="{cmap[c]}" stroke="#fff" stroke-width="1"/>')
    s.append('<circle cx="40" cy="40" r="3" fill="#333"/></svg>')
    return "".join(s)


# ---------- Part 1 수의 범위 ----------
def g52_1_1(r):
    lim = r.choice([120, 125, 130, 135, 140]); kind = r.choice(["이상", "초과"])
    ns = r.sample(NAMES, 5)
    while True:
        hs = [r.randint(lim - 12, lim + 12) for _ in range(5)]
        if lim in hs and len(set(hs)) == 5:
            break
    ok = [h for h in hs if (h >= lim if kind == "이상" else h > lim)]
    fig = table_rows_html([["이름"] + ns, ["키(cm)"] + hs])
    return P(f"키가 {lim}cm {kind}인 사람만 탈 수 있는 놀이 기구가 있습니다. 표의 다섯 사람 중에서 이 놀이 기구를 탈 수 있는 사람은 몇 명일까요?",
             f"{lim}cm {kind}: " + ", ".join(map(str, ok)), f"{len(ok)}명", "이상·초과(표)", fig)


def g52_1_2(r):
    a = r.randint(5, 40); b = a + r.randint(6, 25)
    k1, k2 = r.choice([("이상", "이하"), ("이상", "미만"), ("초과", "이하"), ("초과", "미만")])
    lo = a if k1 == "이상" else a + 1; hi = b if k2 == "이하" else b - 1
    s = r.choice(["번호표", "사물함 번호", "자리 번호"])
    return P(f"{s}가 {a}번 {k1} {b}번 {k2}인 학생은 청팀입니다. 청팀 학생은 모두 몇 명일까요? (번호는 한 명에 하나씩입니다.)".replace("번호가", "번호가"),
             f"{lo}부터 {hi}까지: {hi}-{lo}+1={hi-lo+1}", f"{hi-lo+1}명", "수의 범위")


def g52_1_3(r):
    a, b, c = r.randrange(3000, 4001, 500), r.randrange(4500, 6001, 500), r.randrange(6500, 8001, 500)
    w = r.choice([Decimal("0.5"), Decimal("1"), Decimal("1.5"), Decimal("2"), Decimal("3"), Decimal("2.5"), Decimal("4"), Decimal("5"), Decimal("4.5")])
    fee = a if w <= 1 else b if w <= 3 else c
    fig = table_html(["무게", "요금"], [["1kg 이하", f"{N(a)}원"], ["1kg 초과 3kg 이하", f"{N(b)}원"], ["3kg 초과 5kg 이하", f"{N(c)}원"]])
    s = r.choice(["택배", "소포", "선물 상자"])
    return P(f"무게에 따른 택배 요금표입니다. 무게가 {D(w)}kg인 {J(s,'을를')} 보내려면 요금은 얼마일까요?",
             f"{D(w)}kg → {'1kg 이하' if w<=1 else '1kg 초과 3kg 이하' if w<=3 else '3kg 초과 5kg 이하'}", f"{N(fee)}원", "범위 요금(표)", fig)


def g52_1_4(r):
    a = r.randint(10, 60); b = a + r.randint(5, 30)
    k1, k2 = r.choice([("이상", "이하"), ("이상", "미만"), ("초과", "이하"), ("초과", "미만")])
    lo = a if k1 == "이상" else a + 1; hi = b if k2 == "이하" else b - 1
    return P(f"{a} {k1} {b} {k2}인 자연수 중에서 가장 작은 수와 가장 큰 수의 합은 얼마일까요?",
             f"{lo}+{hi}={lo+hi}", f"{lo+hi}", "수의 범위")


def g52_1_5(r):
    lim = r.randrange(500, 1001, 100); cur = r.randrange(60, 101, 5); w = r.randint(15, 30)
    k = (lim - cur) // w
    who = r.choice(["택배 기사님", "이삿짐 직원", "경비 아저씨"])
    return P(f"{lim}kg 이하까지 실을 수 있는 엘리베이터에 몸무게가 {cur}kg인 {J(who,'이가')} 탔습니다. 한 개에 {w}kg인 상자를 최대 몇 개까지 실을 수 있을까요?",
             f"({lim}-{cur})÷{w}={k}…{(lim-cur)%w}", f"{k}개", "이하 활용")


def g52_1_6(r):
    lim = r.choice([30, 40, 50, 60]); ps = [lim + d for d in r.sample(range(-15, 16), 6)]
    if lim not in ps:
        ps[0] = lim
    kind = r.choice(["초과", "이상"])
    over = [p for p in ps if (p > lim if kind == "초과" else p >= lim)]
    return P(f"어린이 보호 구역에서 자동차 속력을 재었더니 시속 {', '.join(map(str, ps))}km였습니다. 시속 {lim}km {kind}인 자동차는 몇 대일까요?",
             f"{lim} {kind}: " + ", ".join(map(str, over)), f"{len(over)}대", "초과·이상")


# ---------- Part 2 어림하기 ----------
def g52_2_1(r):
    n = r.randint(31, 198)
    while n % 10 == 0:
        n = r.randint(31, 198)
    c = (n + 9) // 10
    if r.random() < 0.5:
        return P(f"학생 {n}명이 한 번에 10명씩 탈 수 있는 케이블카를 모두 타려고 합니다. 케이블카는 적어도 몇 번 운행해야 할까요?",
                 f"{J(n,'을를')} 올림하여 십의 자리까지 → {c*10}, {c*10}÷10={c}", f"{c}번", "올림")
    return P(f"귤 {n}개를 한 상자에 10개씩 모두 담으려고 합니다. 상자는 적어도 몇 개 필요할까요?",
             f"{J(n,'을를')} 올림하여 십의 자리까지 → {c*10}, {c*10}÷10={c}", f"{c}개", "올림")


def g52_2_2(r):
    if r.random() < 0.5:
        n = r.randint(12000, 98000)
        while n % 1000 == 0:
            n = r.randint(12000, 98000)
        return P(f"저금통에 모은 돈 {N(n)}원을 1,000원짜리 지폐로만 바꾸려고 합니다. 최대 몇 장까지 바꿀 수 있을까요?",
                 f"{J(n,'을를')} 버림하여 천의 자리까지 → {n//1000*1000}", f"{n//1000}장", "버림")
    n = r.randint(123, 980)
    while n % 10 == 0:
        n = r.randint(123, 980)
    i = r.choice(["사과", "감자", "고구마"])
    return P(f"{i} {n}개를 한 상자에 10개씩 담아 팔려고 합니다. 팔 수 있는 상자는 최대 몇 상자일까요?",
             f"{J(n,'을를')} 버림하여 십의 자리까지 → {n//10*10}", f"{n//10}상자", "버림")


def g52_2_3(r):
    n = r.randint(10000, 99999); k = r.choice([("백", 100), ("천", 1000)])
    v = (n + k[1] // 2) // k[1] * k[1]
    s = r.choice(["어느 날 놀이공원에 입장한 사람은", "어느 마을의 인구는", "축제에 온 관람객은"])
    return P(f"{s} {N(n)}명입니다. 이 수를 반올림하여 {k[0]}의 자리까지 나타내면 몇 명일까요?",
             f"{n} → {k[0]}의 아래 자리에서 반올림 → {v}", f"{N(v)}명", "반올림")


def g52_2_4(r):
    c = r.randrange(50, 991, 10); small = r.random() < 0.5
    v = c - 5 if small else c + 4
    return P(f"어떤 자연수를 반올림하여 십의 자리까지 나타내면 {J(c,'이가')} 됩니다. 어떤 자연수가 될 수 있는 수 중에서 가장 {'작은' if small else '큰'} 수는 얼마일까요?",
             f"{c-5} 이상 {c+5} 미만", f"{v}", "반올림 범위")


def g52_2_5(r):
    n = r.randint(1001, 9999)
    while n % 100 in (0,) or n % 100 == 50:
        n = r.randint(1001, 9999)
    up = (n + 99) // 100 * 100; dn = n // 100 * 100; rd = (n + 50) // 100 * 100
    w = r.choice(["올림", "버림", "반올림"])
    v = {"올림": up, "버림": dn, "반올림": rd}[w]
    p = r.randrange(1000, 10000, 10) if False else n
    return P(f"{N(n)}원짜리 물건을 100원짜리 동전으로만 사려고 합니다. 물건값을 {w}하여 백의 자리까지 나타낸 수와 실제로 내야 하는 최소 금액의 차는 얼마일까요?" if False else
             f"줄넘기 대회에서 {J(nm(r),'은는')} 1년 동안 줄넘기를 {N(n)}번 했습니다. 이 수를 {w}하여 백의 자리까지 나타내면 얼마일까요?",
             f"{n} → {w} → {v}", f"{N(v)}번", w)


def g52_2_6(r):
    p = r.randint(1210, 9890)
    while p % 100 == 0:
        p = r.randint(1210, 9890)
    c = (p + 99) // 100
    i = r.choice(["과자", "음료수", "아이스크림", "색연필"])
    return P(f"{N(p)}원짜리 {J(i,'을를')} 100원짜리 동전으로만 사려고 합니다. 100원짜리 동전은 적어도 몇 개 내야 할까요?",
             f"{p}를 올림하여 백의 자리까지 → {c*100}, {c*100}÷100={c}".replace(f"{p}를", J(p, '을를')), f"{c}개", "올림")


def g52_2_7(r):
    ns = r.sample(NAMES, 4)
    hs = [Decimal(r.randint(1300, 1600)) / 10 for _ in range(4)]
    i = r.randrange(4)
    v = int(hs[i] + Decimal("0.5"))
    fig = table_rows_html([["이름"] + ns, ["키(cm)"] + [D(h) for h in hs]])
    return P(f"네 사람의 키를 재어 나타낸 표입니다. {ns[i]}의 키를 반올림하여 일의 자리까지 나타내면 몇 cm일까요?",
             f"{D(hs[i])} → {v}", f"{v}cm", "반올림(표)", fig)


# ---------- Part 3 분수의 곱셈 ① ----------
def g52_3_1(r):
    while True:
        f = frac(r, 2, 9); n = f.denominator * r.randint(3, 9)
        if 12 <= n <= 60:
            break
    v = n * f
    s = r.choice([(f"우리 반 학생 {n}명 중에서 {FJ(f,'이가')} 안경을 썼습니다.", "안경을 쓴 학생은 몇 명", "명"),
                  (f"사탕 {n}개 중에서 {FJ(f,'을를')} 동생에게 주었습니다.", "동생에게 준 사탕은 몇 개", "개"),
                  (f"{n}쪽짜리 동화책의 {F(f)}만큼 읽었습니다.", "읽은 쪽수는 몇 쪽", "쪽")])
    return P(f"{s[0]} {s[1]}일까요?", f"{n}×{Fp(f)}={v}", f"{v}{s[2]}", "자연수×분수")


def g52_3_2(r):
    f = frac(r, 3, 9); k = r.randint(2, 9)
    while (f * k).denominator == 1:
        k = r.randint(2, 9)
    v = f * k
    s = r.choice([("하루에 우유를", "L씩", "마셨습니다", "마신 우유는", "L"), ("하루에", "km씩", "걸었습니다", "걸은 거리는", "km"),
                  ("매일 책을", "시간씩", "읽었습니다", "책을 읽은 시간은", "시간")])
    return P(f"{J(nm(r),'은는')} {s[0]} {F(f)}{s[1]} {k}일 동안 {s[2]}. {s[3]} 모두 몇 {s[4]}일까요?",
             f"{Fp(f)}×{k}={Fp(v)}", f"{F(v)}{s[4]}", "분수×자연수")


def g52_3_3(r):
    f = r.choice([Fraction(a, b) for b in (2, 3, 4, 5, 6, 10, 12, 15, 20) for a in range(1, b) if gcd(a, b) == 1])
    v = 60 * f
    if r.random() < 0.5:
        return P(f"1시간의 {FJ(f,'은는')} 몇 분일까요?", f"60×{Fp(f)}={v}", f"{v}분", "자연수×분수")
    return P(f"{J(nm(r),'은는')} 1시간의 {F(f)}만큼 피아노 연습을 했습니다. 피아노 연습을 한 시간은 몇 분일까요?",
             f"60×{Fp(f)}={v}", f"{v}분", "자연수×분수")


def g52_3_4(r):
    m = r.randint(1, 3) + frac(r, 2, 6); k = r.randint(2, 8)
    v = m * k
    s = r.choice([("수도꼭지에서 1분에 물이", "L씩 나옵니다", "분 동안 나오는 물은", "L"),
                  ("한 사람이 하루에 쌀을", "kg씩 먹습니다", "일 동안 먹는 쌀은", "kg"),
                  ("한 개의 길이가", "m인 막대를 겹치지 않게 이었습니다", "개를 이은 길이는", "m")])
    if s[3] == "m":
        return P(f"한 개의 길이가 {F(m)}m인 막대 {k}개를 겹치지 않게 이었습니다. 이은 막대의 전체 길이는 몇 m일까요?",
                 f"{Fp(m)}×{k}={Fp(v)}", f"{F(v)}m", "대분수×자연수")
    return P(f"{s[0]} {F(m)}{s[1]}. {k}{s[2]} 모두 몇 {s[3]}일까요?",
             f"{Fp(m)}×{k}={Fp(v)}", f"{F(v)}{s[3]}", "대분수×자연수")


def g52_3_5(r):
    k = r.choice([("정삼각형", 3), ("정사각형", 4), ("정오각형", 5), ("정육각형", 6)])
    f = frac(r, 2, 9) + r.randint(0, 2)
    v = f * k[1]
    return P(f"한 변의 길이가 {F(f)}m인 {k[0]} 모양 꽃밭이 있습니다. 이 꽃밭의 둘레는 몇 m일까요?",
             f"{Fp(f)}×{k[1]}={Fp(v)}", f"{F(v)}m", "분수×자연수")


def g52_3_6(r):
    ns = r.sample(NAMES, 3)
    ms = [r.randrange(6000, 20001, 1000) for _ in range(3)]
    fs = []
    for m in ms:
        while True:
            f = frac(r, 2, 8)
            if m * f.numerator % f.denominator == 0:
                fs.append(f); break
    i = r.randrange(3)
    v = ms[i] * fs[i]
    fig = table_html(["이름", "용돈", "저금한 부분"], [[n, f"{N(m)}원", F(f)] for n, m, f in zip(ns, ms, fs)])
    return P(f"세 사람이 받은 용돈과 그중 저금한 부분을 나타낸 표입니다. {ns[i]}{'이' if has_bat(ns[i]) else ''}가 저금한 돈은 얼마일까요?".replace("이가", "이가"),
             f"{ms[i]}×{Fp(fs[i])}={v}", f"{N(int(v))}원", "표 읽기", fig)


def g52_3_7(r):
    while True:
        p = r.randrange(2000, 12001, 500); f = frac(r, 2, 8)
        if (p * f).denominator == 1:
            break
    i = r.choice(["돼지고기", "딸기", "체리", "새우"])
    return P(f"{J(i,'은는')} 1kg에 {N(p)}원입니다. {i} {F(f)}kg의 값은 얼마일까요?",
             f"{p}×{Fp(f)}={p*f}", f"{N(int(p*f))}원", "자연수×분수")


# ---------- Part 4 분수의 곱셈 ② ----------
def g52_4_1(r):
    a, b = frac(r, 2, 8), frac(r, 2, 8)
    v = a * b
    s = r.choice([("밭의", "에 채소를 심었고, 채소를 심은 부분의", "에 상추를 심었습니다. 상추를 심은 부분은 밭 전체의 얼마일까요?"),
                  ("우리 반 학생의", "이 운동을 좋아하고, 그중", "이 축구를 좋아합니다. 축구를 좋아하는 학생은 반 전체의 얼마일까요?"),
                  ("피자 한 판의", "이 남았는데, 남은 피자의", "를 동생이 먹었습니다. 동생이 먹은 피자는 한 판의 얼마일까요?")])
    return P(f"{s[0]} {F(a)}{s[1]} {F(b)}{s[2]}",
             f"{Fp(a)}×{Fp(b)}={Fp(v)}", F(v), "진분수×진분수")


def g52_4_2(r):
    a, b = r.randint(1, 3) + frac(r, 2, 5), frac(r, 2, 6) + r.randint(0, 2)
    v = a * b
    return P(f"가로가 {F(a)}m, 세로가 {F(b)}m인 직사각형 모양 텃밭의 넓이는 몇 m²일까요?",
             f"{Fp(a)}×{Fp(b)}={Fp(v)}", f"{F(v)}m²", "넓이 구하기", rect_svg(f"{F(a)}m", f"{F(b)}m"))


def g52_4_3(r):
    a, b = r.randint(1, 3) + frac(r, 2, 5), r.randint(1, 3) + frac(r, 2, 5)
    v = a * b
    s = r.choice([("1m의 무게가", "kg인 철근", "m의 무게는", "kg"), ("1L의 무게가", "kg인 꿀", "L의 무게는", "kg")])
    u = "m" if s[2][0] == "m" else "L"
    return P(f"{s[0]} {F(a)}{s[1]}이 있습니다. 이 {s[1].split('인 ')[1]} {F(b)}{s[2]} 몇 kg일까요?",
             f"{Fp(a)}×{Fp(b)}={Fp(v)}", f"{F(v)}kg", "대분수×대분수")


def g52_4_4(r):
    while True:
        m = r.randrange(6000, 30001, 1000); a, b = frac(r, 2, 6), frac(r, 2, 5)
        rest = m * (1 - a); v = rest * b
        if rest.denominator == 1 and v.denominator == 1:
            break
    return P(f"{J(nm(r),'은는')} 용돈 {N(m)}원 중에서 {FJ(a,'을를')} 학용품을 사는 데 쓰고, 남은 돈의 {FJ(b,'을를')} 저금했습니다. 저금한 돈은 얼마일까요?",
             f"{m}×(1-{Fp(a)})={rest}, {rest}×{Fp(b)}={v}", f"{N(int(v))}원", "남은 양의 분수")


def g52_4_5(r):
    while True:
        n = r.randrange(20, 41); a, b = frac(r, 2, 5), frac(r, 2, 5)
        if (n * a).denominator == 1 and (n * a * b).denominator == 1 and n * a * b > 0:
            break
    v = n * a * b
    s = r.choice([("남학생", "안경을 썼습니다", "안경을 쓴 남학생"), ("여학생", "피아노를 배웁니다", "피아노를 배우는 여학생")])
    return P(f"우리 반 학생 {n}명 중에서 {FJ(a,'이가')} {s[0]}이고, {s[0]}의 {FJ(b,'이가')} {s[1]}. {s[2]}은 몇 명일까요?",
             f"{n}×{Fp(a)}×{Fp(b)}={v}", f"{v}명", "세 수의 곱")


def g52_4_6(r):
    a = r.randint(2, 5) + frac(r, 2, 4); t = frac(r, 2, 6)
    v = a * t
    s = r.choice([("자전거로 1시간에", "km를 가는 빠르기로", "시간 동안 가면 몇 km를 갈까요?", "km"),
                  ("1시간에", "km를 걷는 빠르기로", "시간 동안 걸으면 몇 km를 걸을까요?", "km")])
    return P(f"{s[0]} {F(a)}{s[1]} {F(t)}{s[2]}",
             f"{Fp(a)}×{Fp(t)}={Fp(v)}", f"{F(v)}km", "분수×분수")


# ---------- Part 5 합동과 대칭 ----------
def g52_5_1(r):
    while True:
        a, b, c = r.randint(4, 15), r.randint(4, 15), r.randint(4, 15)
        if a + b > c and b + c > a and a + c > b and len({a, b, c}) == 3:
            break
    return P(f"삼각형 ㄱㄴㄷ과 삼각형 ㄹㅁㅂ은 서로 합동입니다. 변 ㄱㄴ은 {a}cm, 변 ㄴㄷ은 {b}cm, 변 ㄷㄱ은 {c}cm일 때 삼각형 ㄹㅁㅂ의 둘레는 몇 cm일까요?",
             f"{a}+{b}+{c}={a+b+c}", f"{a+b+c}cm", "합동")


def g52_5_2(r):
    a = r.randrange(30, 101, 5); b = r.randrange(30, 141 - a, 5)
    return P(f"삼각형 ㄱㄴㄷ과 삼각형 ㄹㅁㅂ은 서로 합동입니다. 각 ㄱ은 {a}°, 각 ㄴ은 {b}°일 때 각 ㄷ의 대응각인 각 ㅂ은 몇 도일까요?",
             f"180-{a}-{b}={180-a-b}", f"{180-a-b}°", "대응각")


def g52_5_3(r):
    a, b = r.randint(4, 14), r.randint(6, 18)
    while a == b:
        b = r.randint(6, 18)
    return P(f"직선을 대칭축으로 하는 선대칭도형입니다. 위쪽 두 변은 {a}cm, 아래쪽 두 변은 {b}cm일 때 이 도형의 둘레는 몇 cm일까요?",
             f"({a}+{b})×2={(a+b)*2}", f"{(a+b)*2}cm", "선대칭도형", kite_svg(f"{a}cm", f"{b}cm"))


def g52_5_4(r):
    d = r.randrange(6, 31, 2)
    if r.random() < 0.5:
        return P(f"선대칭도형에서 대응점 ㄱ과 ㄴ을 이은 선분의 길이가 {d}cm입니다. 대칭축에서 점 ㄱ까지의 거리는 몇 cm일까요?",
                 f"{d}÷2={d//2}", f"{d//2}cm", "선대칭도형")
    return P(f"점대칭도형에서 대칭의 중심부터 점 ㄱ까지의 거리가 {d//2}cm입니다. 점 ㄱ과 그 대응점을 이은 선분의 길이는 몇 cm일까요?",
             f"{d//2}×2={d}", f"{d}cm", "점대칭도형")


def g52_5_5(r):
    k = r.choice([("정삼각형", 3), ("정사각형", 4), ("정오각형", 5), ("정육각형", 6), ("정팔각형", 8)])
    k2 = r.choice([x for x in [("정삼각형", 3), ("정사각형", 4), ("정오각형", 5), ("정육각형", 6), ("정팔각형", 8)] if x != k])
    return P(f"{k[0]}의 대칭축의 수와 {k2[0]}의 대칭축의 수의 합은 몇 개일까요?",
             f"{k[1]}+{k2[1]}={k[1]+k2[1]}", f"{k[1]+k2[1]}개", "대칭축")


def g52_5_6(r):
    a, b = r.randint(5, 16), r.randint(4, 12)
    while a == b:
        b = r.randint(4, 12)
    return P(f"점대칭도형인 평행사변형이 있습니다. 한 변은 {a}cm이고, 이웃한 다른 변은 {b}cm입니다. 이 평행사변형의 둘레는 몇 cm일까요?",
             f"({a}+{b})×2={(a+b)*2}", f"{(a+b)*2}cm", "점대칭도형")


def g52_5_7(r):
    a, b = r.randint(4, 15), r.randint(4, 15)
    ang = r.randrange(40, 101, 5)
    fig = table_rows_html([["", "삼각형 ㄱㄴㄷ", "삼각형 ㄹㅁㅂ"], ["변 ㄱㄴ / 변 ㄹㅁ", f"{a}cm", "?"], ["각 ㄴ / 각 ㅁ", f"{ang}°", "?"]])
    return P("두 삼각형은 서로 합동이고, 점 ㄱ, ㄴ, ㄷ의 대응점이 차례로 ㄹ, ㅁ, ㅂ입니다. 표를 보고 변 ㄹㅁ의 길이와 각 ㅁ의 크기를 구하세요.",
             f"변 ㄹㅁ=변 ㄱㄴ={a}cm, 각 ㅁ=각 ㄴ={ang}°", f"{a}cm, {ang}°", "합동(표)", fig)


# ---------- Part 6 소수의 곱셈 ① ----------
def g52_6_1(r):
    a = dec(r, 0.2, 1.8, 1); k = r.randint(3, 9)
    s = r.choice([("한 병에", "L씩 들어 있는 주스가", "병 있습니다. 주스는 모두 몇 L일까요?", "L"),
                  ("한 봉지에", "kg씩 들어 있는 쌀이", "봉지 있습니다. 쌀은 모두 몇 kg일까요?", "kg"),
                  ("한 도막이", "m인 리본이", "도막 있습니다. 리본은 모두 몇 m일까요?", "m")])
    return P(f"{s[0]} {D(a)}{s[1]} {k}{s[2]}", f"{D(a)}×{k}={D(a*k)}", f"{D(a*k)}{s[3]}", "소수×자연수")


def g52_6_2(r):
    while True:
        p = r.randrange(500, 3001, 100); m = dec(r, 1.2, 4.8, 1)
        v = p * m
        if v == int(v):
            break
    i = r.choice([("리본", "1m에"), ("천", "1m에"), ("밧줄", "1m에")])
    return P(f"{i[0]} {i[1]} {N(p)}원입니다. {i[0]} {D(m)}m의 값은 얼마일까요?",
             f"{p}×{D(m)}={D(v)}", f"{N(int(v))}원", "자연수×소수")


def g52_6_3(r):
    c = r.randrange(3)
    if c == 0:
        a = r.randint(30, 40); m = r.choice([Decimal("1.2"), Decimal("1.3"), Decimal("1.4"), Decimal("1.5")])
        q = f"내 몸무게는 {a}kg이고, 형의 몸무게는 내 몸무게의 {D(m)}배입니다. 형의 몸무게는 몇 kg일까요?"
    elif c == 1:
        a = r.randint(20, 32); m = r.choice([Decimal("2.4"), Decimal("2.5"), Decimal("2.8"), Decimal("3.2")])
        q = f"동생의 몸무게는 {a}kg이고, 아빠의 몸무게는 동생 몸무게의 {D(m)}배입니다. 아빠의 몸무게는 몇 kg일까요?"
    else:
        a = r.randint(30, 45); m = r.choice([Decimal("0.2"), Decimal("0.3"), Decimal("0.4"), Decimal("0.25")])
        q = f"내 몸무게는 {a}kg이고, 강아지의 몸무게는 내 몸무게의 {D(m)}배입니다. 강아지의 몸무게는 몇 kg일까요?"
    return P(q, f"{a}×{D(m)}={D(a*m)}", f"{D(a*m)}kg", "자연수×소수")


def g52_6_4(r):
    k = r.choice([5, 6, 7])
    if r.random() < 0.5:
        a = dec(r, 1.2, 4.5, 1)
        return P(f"{J(nm(r),'은는')} 하루에 {D(a)}km씩 {k}일 동안 달렸습니다. 모두 몇 km를 달렸을까요?",
                 f"{D(a)}×{k}={D(a*k)}", f"{D(a*k)}km", "소수×자연수")
    a = dec(r, 1.1, 1.9, 1)
    return P(f"{J(nm(r),'은는')} 하루에 물을 {D(a)}L씩 {k}일 동안 마셨습니다. 모두 몇 L를 마셨을까요?",
             f"{D(a)}×{k}={D(a*k)}", f"{D(a*k)}L", "소수×자연수")


def g52_6_5(r):
    k = r.choice([("정삼각형", 3), ("정사각형", 4), ("정오각형", 5), ("정육각형", 6)])
    a = dec(r, 1.1, 9.9, 1)
    return P(f"한 변의 길이가 {D(a)}cm인 {k[0]}의 둘레는 몇 cm일까요?", f"{D(a)}×{k[1]}={D(a*k[1])}", f"{D(a*k[1])}cm", "소수×자연수")


def g52_6_6(r):
    fr = [("사과", r.randrange(4000, 9001, 500)), ("포도", r.randrange(6000, 12001, 500)), ("귤", r.randrange(3000, 6001, 500)), ("딸기", r.randrange(10000, 16001, 1000))]
    i = r.randrange(4)
    while True:
        m = dec(r, 0.5, 3.5, 1)
        v = fr[i][1] * m
        if v == int(v):
            break
    fig = table_html(["과일", "1kg의 값"], [[f, f"{N(p)}원"] for f, p in fr])
    return P(f"과일 가게의 가격표입니다. {fr[i][0]} {D(m)}kg을 사려면 얼마를 내야 할까요?",
             f"{fr[i][1]}×{D(m)}={D(v)}", f"{N(int(v))}원", "표 읽기", fig)


# ---------- Part 7 소수의 곱셈 ② ----------
def g52_7_1(r):
    a, b = dec(r, 1.2, 9.8, 1), dec(r, 1.2, 6.5, 1)
    s = r.choice(["텃밭", "꽃밭", "주차 공간"])
    return P(f"가로 {D(a)}m, 세로 {D(b)}m인 직사각형 모양 {s}의 넓이는 몇 m²일까요?",
             f"{D(a)}×{D(b)}={D(a*b)}", f"{D(a*b)}m²", "소수×소수", rect_svg(f"{D(a)}m", f"{D(b)}m"))


def g52_7_2(r):
    w = r.choice([Decimal("0.8"), Decimal("0.9"), Decimal("1.2"), Decimal("1.4"), Decimal("0.7")]); l = dec(r, 1.5, 6.5, 1)
    s = r.choice([("식용유", w if w < 1 else Decimal("0.9")), ("꿀", w if w > 1 else Decimal("1.4")), ("간장", Decimal("1.2"))])
    return P(f"{s[0]} 1L의 무게는 {D(s[1])}kg입니다. {s[0]} {D(l)}L의 무게는 몇 kg일까요?",
             f"{D(s[1])}×{D(l)}={D(s[1]*l)}", f"{D(s[1]*l)}kg", "소수×소수")


def g52_7_3(r):
    v = dec(r, 3.5, 6.5, 1); t = r.choice([Decimal("1.5"), Decimal("2.5"), Decimal("0.5"), Decimal("1.2"), Decimal("2.4"), Decimal("0.8")])
    s = r.choice(["걸어서", "자전거를 천천히 타고"])
    return P(f"1시간에 {D(v)}km를 가는 빠르기로 {s} {D(t)}시간 동안 갔습니다. 간 거리는 몇 km일까요?",
             f"{D(v)}×{D(t)}={D(v*t)}", f"{D(v*t)}km", "소수×소수")


def g52_7_4(r):
    t = r.choice([Decimal("0.08"), Decimal("0.09"), Decimal("0.12"), Decimal("0.15"), Decimal("0.05")]); k = r.choice([10, 100, 1000])
    s = r.choice(["종이", "색종이", "도화지"])
    return P(f"{s} 한 장의 두께는 {D(t)}mm입니다. {s} {N(k)}장을 쌓으면 두께는 몇 mm일까요?",
             f"{D(t)}×{k}={D(t*k)}", f"{D(t*k)}mm", "곱의 소수점")


def g52_7_5(r):
    a = dec(r, 1.2, 4.5, 1); m = r.choice([Decimal("1.5"), Decimal("0.5"), Decimal("2.5"), Decimal("1.2"), Decimal("0.8")])
    s = r.choice([("빨간 테이프", "파란 테이프", "m"), ("물통 가", "물통 나", "L"), ("수박", "멜론", "kg")])
    return P(f"{J(s[0],'은는')} {D(a)}{s[2]}이고, {J(s[1],'은는')} {s[0]}의 {D(m)}배입니다. {J(s[1],'은는')} 몇 {s[2]}일까요?".replace("m이고", "m이고").replace("L이고", "L이고"),
             f"{D(a)}×{D(m)}={D(a*m)}", f"{D(a*m)}{s[2]}", "소수×소수")


def g52_7_6(r):
    b, h = dec(r, 2.5, 9.5, 1), dec(r, 1.5, 6.5, 1)
    return P(f"밑변의 길이가 {D(b)}cm, 높이가 {D(h)}cm인 평행사변형의 넓이는 몇 cm²일까요?",
             f"{D(b)}×{D(h)}={D(b*h)}", f"{D(b*h)}cm²", "소수×소수", para_svg(f"{D(b)}cm", f"{D(h)}cm"))


def g52_7_7(r):
    cars = r.sample(["가", "나", "다", "라"], 3)
    es = [dec(r, 8.5, 16.5, 1) for _ in range(3)]
    i = r.randrange(3); l = r.choice([Decimal("2.5"), Decimal("3.5"), Decimal("4.2"), Decimal("1.5"), Decimal("5.5")])
    fig = table_rows_html([["자동차"] + cars, ["1L로 가는 거리(km)"] + [D(e) for e in es]])
    return P(f"자동차가 휘발유 1L로 갈 수 있는 거리입니다. {cars[i]} 자동차가 휘발유 {D(l)}L로 갈 수 있는 거리는 몇 km일까요?",
             f"{D(es[i])}×{D(l)}={D(es[i]*l)}", f"{D(es[i]*l)}km", "표 읽기", fig)


# ---------- Part 8 직육면체 ----------
def g52_8_1(r):
    a, b, c = r.randint(4, 15), r.randint(3, 12), r.randint(3, 12)
    s = r.choice(["직육면체", "직육면체 모양 상자", "직육면체 모양 지우개"])
    return P(f"가로 {a}cm, 세로 {b}cm, 높이 {c}cm인 {s}의 모든 모서리 길이의 합은 몇 cm일까요?",
             f"({a}+{b}+{c})×4={(a+b+c)*4}", f"{(a+b+c)*4}cm", "모서리 길이 합", cuboid_svg(f"{a}cm", f"{b}cm", f"{c}cm"))


def g52_8_2(r):
    a = r.randint(3, 20)
    s = r.choice(["철사를 남김없이 사용하여", "막대를 이어 붙여", "빨대를 이어 붙여"])
    return P(f"{s} 모든 모서리 길이의 합이 {12*a}cm인 정육면체 모양을 만들었습니다. 한 모서리의 길이는 몇 cm일까요?",
             f"{12*a}÷12={a}", f"{a}cm", "정육면체")


def g52_8_3(r):
    a, b, c = r.randint(10, 30), r.randint(10, 25), r.randint(5, 15); k = r.randrange(10, 31, 5)
    v = a * 2 + b * 2 + c * 4 + k
    return P(f"가로 {a}cm, 세로 {b}cm, 높이 {c}cm인 상자를 끈으로 십자 모양으로 한 번씩 둘러 묶었습니다. 매듭에 {k}cm를 썼다면 사용한 끈은 모두 몇 cm일까요?",
             f"{a}×2+{b}×2+{c}×4+{k}={v}", f"{v}cm", "끈의 길이", cuboid_svg(f"{a}cm", f"{b}cm", f"{c}cm"))


def g52_8_4(r):
    a, b, c = r.sample(range(1, 7), 3)
    while a + b == 7 or b + c == 7 or a + c == 7:
        a, b, c = r.sample(range(1, 7), 3)
    end = "이었습니다" if has_bat(str(c)) else "였습니다"
    return P(f"주사위는 서로 마주 보는 면의 눈의 수의 합이 7입니다. 주사위를 놓았더니 보이는 세 면의 눈이 {a}, {b}, {c}{end}. 보이지 않는 세 면의 눈의 수의 합은 얼마일까요?",
             f"(7-{a})+(7-{b})+(7-{c})={21-a-b-c}", f"{21-a-b-c}", "평행한 면")


def g52_8_5(r):
    a, b, c = r.sample(range(3, 16), 3)
    big = sorted([a * b, b * c, a * c])[-1]
    w = r.choice(["가장 넓은", "가장 좁은"])
    v = big if w == "가장 넓은" else min(a * b, b * c, a * c)
    return P(f"가로 {a}cm, 세로 {b}cm, 높이 {c}cm인 직육면체가 있습니다. {w} 면의 넓이는 몇 cm²일까요?",
             f"{a}×{b}={a*b}, {b}×{c}={b*c}, {a}×{c}={a*c}", f"{v}cm²", "직육면체의 면", cuboid_svg(f"{a}cm", f"{b}cm", f"{c}cm"))


def g52_8_6(r):
    a, b, c = r.randint(4, 15), r.randint(3, 12), r.randint(3, 12)
    return P(f"가로 {a}cm, 세로 {b}cm, 높이 {c}cm인 직육면체의 겨냥도를 그렸습니다. 보이지 않는 모서리의 길이의 합은 몇 cm일까요?",
             f"{a}+{b}+{c}={a+b+c}", f"{a+b+c}cm", "겨냥도", cuboid_svg(f"{a}cm", f"{b}cm", f"{c}cm"))


def g52_8_7(r):
    k = r.randint(2, 6)
    w = r.choice([("면", 6), ("모서리", 12), ("꼭짓점", 8)])
    return P(f"직육면체 모양 상자 {k}개가 있습니다. 상자 {k}개의 {w[0]}의 수는 모두 몇 개일까요?",
             f"{w[1]}×{k}={w[1]*k}", f"{w[1]*k}개", "구성 요소")


# ---------- Part 9 평균 ----------
def g52_9_1(r):
    while True:
        v = [r.randint(20, 60) for _ in range(4)]
        if sum(v) % 4 == 0 and len(set(v)) >= 3:
            break
    s = r.choice([("월", "화", "수", "목", "줄넘기 횟수", "번"), ("1반", "2반", "3반", "4반", "모은 빈 병", "개"),
                  ("1회", "2회", "3회", "4회", "윗몸 말아 올리기", "번")])
    return P(f"{s[4]}를 막대그래프로 나타냈습니다. 평균은 몇 {s[5]}일까요?".replace("횟수를", "횟수를").replace("빈 병를", "빈 병을").replace("올리기를", "올리기 기록을"),
             f"({'+'.join(map(str, v))})÷4={sum(v)//4}", f"{sum(v)//4}{s[5]}", "평균(그래프)", bar_svg(list(s[:4]), v, s[5], s[4]))


def g52_9_2(r):
    k = r.choice([4, 5]); avg = r.randint(75, 92)
    while True:
        v = [r.randrange(65, 101, 1) for _ in range(k - 1)]
        x = avg * k - sum(v)
        if 60 <= x <= 100:
            break
    return P(f"{J(nm(r),'은는')} 수학 시험을 {k-1}번 보았는데 점수가 {', '.join(map(str, v))}점입니다. {k}번째 시험까지 평균이 {avg}점이 되려면 {k}번째 시험에서 몇 점을 받아야 할까요?",
             f"{avg}×{k}-({'+'.join(map(str, v))})={x}", f"{x}점", "모르는 값")


def g52_9_3(r):
    while True:
        a = [r.randint(60, 100) for _ in range(3)]; b = [r.randint(60, 100) for _ in range(4)]
        if sum(a) % 3 == 0 and sum(b) % 4 == 0 and sum(a) // 3 != sum(b) // 4:
            break
    ma, mb = sum(a) // 3, sum(b) // 4
    fig = table_rows_html([["가 모둠"] + a + ["-"], ["나 모둠"] + b])
    win = "가 모둠" if ma > mb else "나 모둠"
    return P("두 모둠의 단어 시험 점수입니다. 어느 모둠의 평균 점수가 몇 점 더 높을까요?",
             f"가: {sum(a)}÷3={ma}, 나: {sum(b)}÷4={mb}", f"{win}, {abs(ma-mb)}점", "평균 비교(표)", fig)


def g52_9_4(r):
    n, avg = r.randint(4, 9), r.randint(6, 25)
    s = r.choice([("모둠 학생", "명이 한 달 동안 읽은 책은 평균", "권입니다. 모둠 학생들이 읽은 책은 모두 몇 권일까요?", "권"),
                  ("우리 가족", "명이 주운 밤은 평균", "개입니다. 가족이 주운 밤은 모두 몇 개일까요?", "개")])
    return P(f"{s[0]} {n}{s[1]} {avg}{s[2]}", f"{avg}×{n}={avg*n}", f"{avg*n}{s[3]}", "평균×수")


def g52_9_5(r):
    n = r.randint(4, 6); avg = r.randint(30, 45)
    while True:
        new = r.randint(25, 60); na = (avg * n + new)
        if na % (n + 1) == 0 and new != avg:
            break
    return P(f"모둠 학생 {n}명의 몸무게의 평균은 {avg}kg입니다. 몸무게가 {new}kg인 학생 한 명이 새로 들어오면 모둠의 몸무게 평균은 몇 kg이 될까요?",
             f"({avg}×{n}+{new})÷{n+1}={na//(n+1)}", f"{na//(n+1)}kg", "평균의 변화")


def g52_9_6(r):
    d = r.choice([5, 7]); avg = dec(r, 1.2, 3.5, 1)
    return P(f"{J(nm(r),'은는')} {d}일 동안 하루 평균 {D(avg)}km를 걸었습니다. {d}일 동안 걸은 거리는 모두 몇 km일까요?",
             f"{D(avg)}×{d}={D(avg*d)}", f"{D(avg*d)}km", "평균×수")


# ---------- Part 10 일이 일어날 가능성 ----------
def g52_10_1(r):
    c1, c2 = r.sample(["빨간", "파란", "노란", "흰"], 2); n = r.randint(3, 12)
    if r.random() < 0.5:
        return P(f"주머니 속에 {c1} 공만 {n}개 들어 있습니다. 공 한 개를 꺼낼 때 {c1} 공이 나올 가능성을 수로 나타내세요.",
                 f"{c1} 공만 있음 → 확실하다", "1", "가능성(수)")
    return P(f"주머니 속에 {c1} 공만 {n}개 들어 있습니다. 공 한 개를 꺼낼 때 {c2} 공이 나올 가능성을 수로 나타내세요.",
             f"{c2} 공이 없음 → 불가능하다", "0", "가능성(수)")


def g52_10_2(r):
    s = r.choice([("동전 한 개를 던질 때 그림 면이 나올", "동전의 면 2개 중 1개"),
                  ("주사위 한 개를 굴릴 때 짝수의 눈이 나올", "짝수 2, 4, 6 / 홀수 1, 3, 5"),
                  ("주사위 한 개를 굴릴 때 홀수의 눈이 나올", "홀수 1, 3, 5 / 짝수 2, 4, 6")])
    n = r.choice([4, 6, 8, 10])
    if r.random() < 0.4:
        return P(f"1부터 {n}까지의 수가 하나씩 적힌 카드 {n}장 중에서 한 장을 뽑을 때 짝수가 나올 가능성을 수로 나타내세요.",
                 f"짝수 {n//2}장, 홀수 {n//2}장 → 반반이다", F(Fraction(1, 2)), "가능성(수)")
    return P(f"{s[0]} 가능성을 수로 나타내세요.", f"{s[1]} → 반반이다", F(Fraction(1, 2)), "가능성(수)")


def g52_10_3(r):
    c1, c2 = r.sample(["빨간", "파란", "노란", "흰"], 2)
    kind = r.choice(["zero", "all", "half", "more", "less"])
    if kind in ("zero", "all"):
        n = r.randint(3, 9)
        bag = f"{c2 if kind=='zero' else c1} 공만 {n}개"
        w = "불가능하다" if kind == "zero" else "확실하다"
        eq = f"{c1} 공 {0 if kind=='zero' else n}개 / 전체 {n}개"
    else:
        a = r.randint(1, 9)
        b = a if kind == "half" else (r.randint(1, max(1, a - 2)) if kind == "more" else r.randint(a + 2, a + 9))
        if kind == "more" and a < 3:
            a, b = r.randint(5, 9), r.randint(1, 2)
        bag = f"{c1} 공 {a}개와 {c2} 공 {b}개"
        w = {"half": "반반이다", "more": "~일 것 같다", "less": "~아닐 것 같다"}[kind]
        eq = f"{c1} 공 {a}개 / 전체 {a+b}개"
    return P(f"주머니 속에 {bag}{'' if '만' in bag else '가'} 들어 있습니다. 공 한 개를 꺼낼 때 {c1} 공이 나올 가능성을 말로 나타내세요. (불가능하다/~아닐 것 같다/반반이다/~일 것 같다/확실하다)",
             eq, w, "가능성(말)")


def g52_10_4(r):
    cs = ["빨강", "파랑", "노랑", "초록"]
    while True:
        v = [r.randint(1, 9) for _ in range(4)]
        if len(set(v)) == 4:
            break
    w = r.choice(["가장 큰", "가장 작은"])
    i = v.index(max(v)) if w == "가장 큰" else v.index(min(v))
    fig = table_rows_html([["색깔"] + cs, ["구슬 수(개)"] + v])
    return P(f"주머니 속 구슬의 수를 색깔별로 나타낸 표입니다. 구슬 한 개를 꺼낼 때 나올 가능성이 {w} 색깔은 무엇일까요?",
             f"구슬 수가 {'가장 많은' if w=='가장 큰' else '가장 적은'} 색 → {v[i]}개", cs[i], "가능성 비교(표)", fig)


def g52_10_5(r):
    kind = r.choice(["all", "half", "none"])
    c1, c2 = r.sample(["빨강", "파랑", "노랑", "초록"], 2); n = r.choice([4, 6, 8])
    if kind == "all":
        cols = [c1] * n; ans = "1"
    elif kind == "half":
        cols = [c1 if i % 2 == 0 else c2 for i in range(n)]; ans = F(Fraction(1, 2))
    else:
        cols = [c2] * n; ans = "0"
    k = cols.count(c1)
    return P(f"똑같이 {n}칸으로 나눈 회전판을 돌렸습니다. 화살이 {c1}에 멈출 가능성을 수로 나타내세요. (회전판에 {c1} 칸은 {k}칸입니다.)",
             f"{c1} {k}칸 / 전체 {n}칸", ans, "회전판", spinner_svg(cols))


EV = [("주사위를 굴리면 7의 눈이 나온다", 0), ("흰 공만 든 주머니에서 검은 공을 꺼낸다", 0), ("1월 다음 달은 3월이다", 0),
      ("동전을 던지면 숫자 면이 나온다", 1), ("주사위를 굴리면 짝수의 눈이 나온다", 1), ("주사위를 굴리면 홀수의 눈이 나온다", 1),
      ("주사위를 굴리면 6 이하의 눈이 나온다", 2), ("월요일 다음 날은 화요일이다", 2), ("흰 공만 든 주머니에서 흰 공을 꺼낸다", 2)]


def g52_10_6(r):
    evs = [r.choice([e for e in EV if e[1] == k]) for k in (0, 1, 2)]
    r.shuffle(evs)
    w = r.choice(["가장 큰", "가장 작은"])
    pick = max(evs, key=lambda e: e[1]) if w == "가장 큰" else min(evs, key=lambda e: e[1])
    marks = "가나다"
    lines = " ".join(f"({marks[i]}) {e[0]}." for i, e in enumerate(evs))
    word = {0: "불가능하다(0)", 1: "반반이다(1/2)", 2: "확실하다(1)"}
    return P(f"일이 일어날 가능성이 {w} 것을 고르세요. {lines}",
             ", ".join(f"({marks[i]}) {word[e[1]]}" for i, e in enumerate(evs)), f"({marks[evs.index(pick)]})", "가능성 비교")


UNITS = [
    ("수의 범위", "이상·이하는 그 수를 포함, 초과·미만은 포함하지 않아요.", [g52_1_1, g52_1_2, g52_1_3, g52_1_4, g52_1_5, g52_1_6]),
    ("어림하기", "모자라면 안 될 때 올림, 꽉 찬 것만 셀 때 버림!", [g52_2_1, g52_2_2, g52_2_3, g52_2_4, g52_2_5, g52_2_6, g52_2_7]),
    ("분수의 곱셈 ①", "자연수×분수는 분모로 나누고 분자를 곱해요.", [g52_3_1, g52_3_2, g52_3_3, g52_3_4, g52_3_5, g52_3_6, g52_3_7]),
    ("분수의 곱셈 ②", "분자끼리, 분모끼리 곱해요. 대분수는 가분수로!", [g52_4_1, g52_4_2, g52_4_3, g52_4_4, g52_4_5, g52_4_6]),
    ("합동과 대칭", "합동이면 대응변·대응각의 크기가 같아요.", [g52_5_1, g52_5_2, g52_5_3, g52_5_4, g52_5_5, g52_5_6, g52_5_7]),
    ("소수의 곱셈 ①", "자연수처럼 곱하고 소수점을 제자리에 찍어요.", [g52_6_1, g52_6_2, g52_6_3, g52_6_4, g52_6_5, g52_6_6]),
    ("소수의 곱셈 ②", "곱하는 두 수의 소수점 아래 자리 수를 더해요.", [g52_7_1, g52_7_2, g52_7_3, g52_7_4, g52_7_5, g52_7_6, g52_7_7]),
    ("직육면체", "면 6개, 모서리 12개, 꼭짓점 8개! 길이가 같은 모서리는 4개씩.", [g52_8_1, g52_8_2, g52_8_3, g52_8_4, g52_8_5, g52_8_6, g52_8_7]),
    ("평균", "평균 = 자료 값을 모두 더한 수 ÷ 자료의 수", [g52_9_1, g52_9_2, g52_9_3, g52_9_4, g52_9_5, g52_9_6]),
    ("일이 일어날 가능성", "불가능하다 0, 반반이다 1/2, 확실하다 1", [g52_10_1, g52_10_2, g52_10_3, g52_10_4, g52_10_5, g52_10_6]),
]
