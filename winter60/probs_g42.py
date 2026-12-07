# 초등 4-2 문장제 템플릿 (2022 개정: 분수의 덧셈과 뺄셈, 삼각형, 소수의 덧셈과 뺄셈, 사각형, 꺾은선그래프, 다각형)
from common import *
from probs_g31 import ju, fh, mh, mp, imp_h, imp_p, lgraph, shape_svg, tri_ang_svg, reg_svg, table_html, table_rows_html

PNAME = {3: "정삼각형", 4: "정사각형", 5: "정오각형", 6: "정육각형", 7: "정칠각형", 8: "정팔각형", 9: "정구각형", 10: "정십각형"}
NNAME = {4: "사각형", 5: "오각형", 6: "육각형", 7: "칠각형", 8: "팔각형"}


def mixed(r, d, wlo=1, whi=4):
    """분모 d인 대분수의 분자 총합(가분수 분자) 반환"""
    return r.randint(wlo, whi) * d + r.randint(1, d - 1)


def jf(k, d, p):
    """분수 읽기(…분의 n) 끝 숫자에 맞는 조사"""
    w, n = divmod(k, d)
    return J(n if n else w, p)[len(str(n if n else w)):]


def ph(k, d):
    return imp_h(k, d)


def pp(k, d):
    return imp_p(k, d)


# ---------- Part 1 분수의 덧셈 ----------
def g42_1_1(r):
    d = r.randint(4, 12); a, b = r.randint(1, d - 1), r.randint(1, d - 1)
    s, u = r.choice([(f"우유를 아침에 {fh(a,d)}L, 저녁에 {fh(b,d)}L 마셨습니다. 하루 동안 마신 우유는 모두 몇 L일까요?", "L"),
                     (f"{J(nm(r),'은는')} 책을 어제는 전체의 {fh(a,d)}, 오늘은 전체의 {fh(b,d)}만큼 읽었습니다. 이틀 동안 읽은 양은 전체의 얼마일까요?", ""),
                     (f"페인트를 벽에 {fh(a,d)}L, 문에 {fh(b,d)}L 칠했습니다. 칠한 페인트는 모두 몇 L일까요?", "L")])
    return P(s, f"{a}/{d}+{b}/{d}={pp(a+b,d)}", f"{ph(a+b,d)}{u}", "진분수 더하기")


def g42_1_2(r):
    d = r.randint(3, 9); x, y = mixed(r, d), mixed(r, d, 1, 3)
    s, u = r.choice([(f"빨간 끈 {ph(x,d)}m와 파란 끈 {ph(y,d)}m가 있습니다. 두 끈의 길이는 모두 몇 m일까요?", "m"),
                     (f"고구마를 어제 {ph(x,d)}kg, 오늘 {ph(y,d)}kg 캤습니다. 이틀 동안 캔 고구마는 몇 kg일까요?", "kg"),
                     (f"{J(nm(r),'은는')} 오전에 {ph(x,d)}km, 오후에 {ph(y,d)}km를 걸었습니다. 모두 몇 km를 걸었을까요?", "km")])
    return P(s, f"{pp(x,d)}+{pp(y,d)}={pp(x+y,d)}", f"{ph(x+y,d)}{u}", "대분수 더하기")


def g42_1_3(r):
    d = r.randint(3, 9); x = mixed(r, d, 1, 5); a = r.randint(1, d - 1)
    s = r.choice([f"물통에 물이 {ph(x,d)}L 있었습니다. 물을 {fh(a,d)}L 더 부었다면 물통의 물은 몇 L일까요?",
                  f"강아지의 무게는 {ph(x,d)}kg이었습니다. 한 달 동안 {fh(a,d)}kg이 늘었다면 지금 무게는 몇 kg일까요?"])
    u = "L" if "물통" in s else "kg"
    return P(s, f"{pp(x,d)}+{a}/{d}={pp(x+a,d)}", f"{ph(x+a,d)}{u}", "대분수+진분수")


def g42_1_4(r):
    d = r.randint(5, 10)
    days = ["월", "화", "수", "목", "금"]
    v = [r.randint(1, d - 1) for _ in days]
    i, j = sorted(r.sample(range(5), 2))
    fig = table_rows_html([["요일"] + days, ["우유(L)"] + [fh(x, d) for x in v]])
    return P(f"{J(nm(r),'이가')} 요일별로 마신 우유의 양입니다. {days[i]}요일과 {days[j]}요일에 마신 우유는 모두 몇 L일까요?",
             f"{v[i]}/{d}+{v[j]}/{d}={pp(v[i]+v[j],d)}", f"{ph(v[i]+v[j],d)}L", "표 읽기(분수)", fig)


def g42_1_5(r):
    d = r.randint(4, 9); a = mixed(r, d, 1, 3); b = mixed(r, d, 1, 3)
    return P(f"어떤 수에서 {ph(a,d)}{jf(a,d,'을를')} 뺐더니 {ph(b,d)}{jf(b,d,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"□-{pp(a,d)}={pp(b,d)}, □={pp(b,d)}+{pp(a,d)}={pp(a+b,d)}", ph(a + b, d), "어떤 수 구하기")


# ---------- Part 2 분수의 뺄셈 ----------
def g42_2_1(r):
    d = r.randint(4, 12); a = r.randint(2, d - 1); b = r.randint(1, a - 1)
    s, u = r.choice([(f"주스 {fh(a,d)}L 중에서 {fh(b,d)}L를 마셨습니다. 남은 주스는 몇 L일까요?", "L"),
                     (f"밀가루 {fh(a,d)}kg 중에서 {fh(b,d)}kg을 빵을 만드는 데 썼습니다. 남은 밀가루는 몇 kg일까요?", "kg")])
    return P(s, f"{a}/{d}-{b}/{d}={pp(a-b,d)}", f"{ph(a-b,d)}{u}", "진분수 빼기")


def g42_2_2(r):
    d = r.randint(3, 12); b = r.randint(1, d - 1)
    if r.randint(0, 1):
        return P(f"피자 한 판을 똑같이 {d}조각으로 나누어 {b}조각을 먹었습니다. 남은 피자는 전체의 얼마인지 분수로 나타내세요.",
                 f"1-{b}/{d}={d-b}/{d}", fh(d - b, d), "1에서 빼기")
    w = r.randint(2, 5)
    return P(f"설탕 {w}kg 중에서 {fh(b,d)}kg을 사용했습니다. 남은 설탕은 몇 kg일까요?",
             f"{w}-{b}/{d}={pp(w*d-b,d)}", f"{ph(w*d-b,d)}kg", "자연수에서 빼기")


def g42_2_3(r):
    d = r.randint(3, 9); w = r.randint(3, 7); y = mixed(r, d, 1, w - 1)
    s = r.choice([f"리본 {w}m 중에서 {ph(y,d)}m를 선물 포장에 썼습니다. 남은 리본은 몇 m일까요?",
                  f"물 {w}L 중에서 {ph(y,d)}L를 화분에 주었습니다. 남은 물은 몇 L일까요?"])
    u = "m" if "리본" in s else "L"
    return P(s, f"{w}-{pp(y,d)}={pp(w*d-y,d)}", f"{ph(w*d-y,d)}{u}", "자연수-대분수")


def g42_2_4(r):
    d = r.randint(3, 9)
    while True:
        x, y = mixed(r, d, 3, 6), mixed(r, d, 1, 3)
        if x > y:
            break
    s = r.choice([f"찰흙이 {ph(x,d)}kg 있었습니다. 작품을 만드는 데 {ph(y,d)}kg을 썼다면 남은 찰흙은 몇 kg일까요?",
                  f"{J(nm(r),'은는')} 등산로 {ph(x,d)}km 중에서 {ph(y,d)}km를 걸었습니다. 남은 거리는 몇 km일까요?"])
    u = "kg" if "찰흙" in s else "km"
    return P(s, f"{pp(x,d)}-{pp(y,d)}={pp(x-y,d)}", f"{ph(x-y,d)}{u}", "대분수 빼기")


def g42_2_5(r):
    d = r.randint(4, 9); a = mixed(r, d, 1, 3); x = mixed(r, d, 1, 3)
    return P(f"어떤 수에 {ph(a,d)}{jf(a,d,'을를')} 더했더니 {ph(a+x,d)}{jf(a+x,d,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"□+{pp(a,d)}={pp(a+x,d)}, □={pp(a+x,d)}-{pp(a,d)}={pp(x,d)}", ph(x, d), "어떤 수 구하기")


def g42_2_6(r):
    d = r.randint(3, 8); ns = nm(r, 3)
    v = []
    while len(set(v)) < 3:
        v = [mixed(r, d, 1, 4) for _ in ns]
    i, j = v.index(max(v)), v.index(min(v))
    fig = table_html(["이름", "캔 감자(kg)"], [[a, ph(b, d)] for a, b in zip(ns, v)])
    return P(f"세 사람이 캔 감자의 무게입니다. 가장 많이 캔 사람은 가장 적게 캔 사람보다 몇 kg 더 캤을까요?",
             f"{pp(v[i],d)}-{pp(v[j],d)}={pp(v[i]-v[j],d)}", f"{ph(v[i]-v[j],d)}kg", "표 읽기(분수 차)", fig)


# ---------- Part 3 삼각형 (변의 길이) ----------
def iso_svg(a, b):
    return shape_svg([(15, 70), (95, 70), (55, 8)], [(28, 38, a), (84, 38, a), (55, 78, b)])


def g42_3_1(r):
    a, b = r.randint(5, 25), r.randint(4, 30)
    while a == b or b >= 2 * a:
        b = r.randint(4, 30)
    return P(f"이등변삼각형의 길이가 같은 두 변은 각각 {a}cm이고, 나머지 한 변은 {b}cm입니다. 이 삼각형의 세 변의 길이의 합은 몇 cm일까요?",
             f"{a}+{a}+{b}={2*a+b}", f"{2*a+b}cm", "이등변삼각형 둘레", iso_svg(f"{a}cm", f"{b}cm"))


def g42_3_2(r):
    a, b = r.randint(5, 25), r.randint(4, 30)
    while a == b or b >= 2 * a:
        b = r.randint(4, 30)
    if r.randint(0, 1):
        return P(f"세 변의 길이의 합이 {2*a+b}cm인 이등변삼각형이 있습니다. 길이가 같은 두 변이 각각 {a}cm라면 나머지 한 변은 몇 cm일까요?",
                 f"{2*a+b}-{a}-{a}={b}", f"{b}cm", "이등변삼각형 변", iso_svg(f"{a}cm", "?"))
    return P(f"세 변의 길이의 합이 {2*a+b}cm인 이등변삼각형이 있습니다. 나머지 한 변이 {b}cm라면 길이가 같은 한 변은 몇 cm일까요?",
             f"{2*a+b}-{b}={2*a}, {2*a}÷2={a}", f"{a}cm", "이등변삼각형 변", iso_svg("?", f"{b}cm"))


def g42_3_3(r):
    a = r.randint(4, 40)
    if r.randint(0, 1):
        return P(f"한 변이 {a}cm인 정삼각형 모양 표지판이 있습니다. 표지판의 세 변의 길이의 합은 몇 cm일까요?",
                 f"{a}×3={3*a}", f"{3*a}cm", "정삼각형 둘레", iso_svg(f"{a}cm", f"{a}cm"))
    return P(f"철사 {3*a}cm를 겹치지 않게 모두 사용하여 정삼각형 한 개를 만들었습니다. 정삼각형의 한 변은 몇 cm일까요?",
             f"{3*a}÷3={a}", f"{a}cm", "정삼각형 한 변")


def g42_3_4(r):
    a, k = r.randint(3, 12), r.randint(2, 9); rest = r.randint(1, 3 * a - 1); L = 3 * a * k + rest
    return P(f"철사 {L}cm로 한 변이 {a}cm인 정삼각형을 만들려고 합니다. 정삼각형은 몇 개까지 만들 수 있고, 철사는 몇 cm가 남을까요?",
             f"{a}×3={3*a}, {L}÷{3*a}={k}…{rest}", f"{k}개, {rest}cm", "정삼각형 만들기")


def g42_3_5(r):
    while True:
        a, b = r.randint(5, 20), r.randint(4, 30)
        if (3 * a - b) % 2 == 0 and (3 * a - b) // 2 > b // 2 and b != a and (3 * a - b) // 2 != b:
            break
    c = (3 * a - b) // 2
    return P(f"한 변이 {a}cm인 정삼각형과 세 변의 길이의 합이 같은 이등변삼각형이 있습니다. 이등변삼각형의 나머지 한 변이 {b}cm라면 길이가 같은 한 변은 몇 cm일까요?",
             f"{a}×3={3*a}, {3*a}-{b}={3*a-b}, {3*a-b}÷2={c}", f"{c}cm", "둘레가 같은 삼각형")


# ---------- Part 4 삼각형 (각) ----------
def g42_4_1(r):
    t = r.randrange(20, 140, 10)
    b = (180 - t) // 2
    return P(f"이등변삼각형에서 길이가 같은 두 변 사이의 각이 {t}°입니다. 나머지 두 각은 각각 몇 도일까요?",
             f"180°-{t}°={180-t}°, {180-t}°÷2={b}°", f"{b}°, {b}°", "이등변삼각형 각", tri_ang_svg("?", "?", f"{t}°"))


def g42_4_2(r):
    b = r.randrange(25, 85, 5)
    return P(f"이등변삼각형의 한 밑각이 {b}°입니다. 길이가 같은 두 변 사이의 각은 몇 도일까요?",
             f"180°-{b}°-{b}°={180-2*b}°", f"{180-2*b}°", "이등변삼각형 각", tri_ang_svg(f"{b}°", "", "?"))


def g42_4_3(r):
    k = r.randint(2, 5)
    obj = r.choice(["정삼각형", "정삼각형 모양 타일", "정삼각형 모양 색종이"])
    return P(f"크기가 같은 {obj} {k}개를 한 꼭짓점에 겹치지 않게 모아 붙였습니다. 한 꼭짓점에 모인 각의 크기의 합은 몇 도일까요?",
             f"정삼각형 한 각 180°÷3=60°, 60°×{k}={60*k}°", f"{60*k}°", "정삼각형 각")


def g42_4_4(r):
    a = r.randrange(20, 100, 5); b = r.randrange(15, 160 - a, 5)
    c = 180 - a - b
    kind = "둔각삼각형" if max(a, b, c) > 90 else "직각삼각형" if max(a, b, c) == 90 else "예각삼각형"
    return P(f"삼각형의 두 각이 {a}°, {b}°입니다. 나머지 한 각은 몇 도이고, 이 삼각형은 예각삼각형, 직각삼각형, 둔각삼각형 중 무엇일까요?",
             f"180°-{a}°-{b}°={c}°", f"{c}°, {kind}", "삼각형 분류", tri_ang_svg(f"{a}°", f"{b}°"))


def g42_4_5(r):
    t = r.randrange(20, 140, 10)
    b = (180 - t) // 2
    return P(f"이등변삼각형에서 길이가 같은 두 변 사이의 각이 {t}°입니다. 한 밑각의 옆으로 밑변을 길게 늘였을 때 생기는 바깥쪽 각은 몇 도일까요?",
             f"(180°-{t}°)÷2={b}°, 180°-{b}°={180-b}°", f"{180-b}°", "바깥쪽 각")


# ---------- Part 5 소수의 덧셈 ----------
def dec(r, lo, hi, places):
    m = 10 ** places
    while True:
        x = Decimal(r.randint(int(lo * m), int(hi * m))) / m
        if places == 0 or x * m % 10:
            return x


def g42_5_1(r):
    a, b = dec(r, 0.3, 3, 2), dec(r, 0.3, 3, 2)
    s, u = r.choice([(f"리본 {D(a)}m와 {D(b)}m를 겹치지 않게 이었습니다. 이은 리본은 몇 m일까요?", "m"),
                     (f"{J(nm(r),'은는')} 어제 {D(a)}km, 오늘 {D(b)}km를 달렸습니다. 이틀 동안 달린 거리는 몇 km일까요?", "km")])
    return P(s, f"{D(a)}+{D(b)}={D(a+b)}", f"{D(a+b)}{u}", "소수 두 자리 더하기")


def g42_5_2(r):
    a, b = dec(r, 1, 9, 1), dec(r, 0.1, 3, 2)
    s, u = r.choice([(f"바구니에 담긴 사과의 무게는 {D(a)}kg이고, 바구니의 무게는 {D(b)}kg입니다. 사과를 담은 바구니의 무게는 몇 kg일까요?", "kg"),
                     (f"주전자에 물이 {D(a)}L 있습니다. 물을 {D(b)}L 더 부었다면 주전자의 물은 몇 L일까요?", "L")])
    return P(s, f"{D(a)}+{D(b)}={D(a+b)}", f"{D(a+b)}{u}", "자릿수가 다른 소수")


def g42_5_3(r):
    a, b = dec(r, 0.5, 3, 3), dec(r, 0.2, 2, 2)
    return P(f"집에서 도서관까지는 {D(a)}km이고, 도서관에서 공원까지는 {D(b)}km입니다. 집에서 도서관을 지나 공원까지는 몇 km일까요?",
             f"{D(a)}+{D(b)}={D(a+b)}", f"{D(a+b)}km", "소수 세 자리 더하기")


def g42_5_4(r):
    ns = nm(r, 3)
    v = [dec(r, 1.5, 3.2, 2) for _ in ns]
    i, j = r.sample(range(3), 2)
    fig = table_html(["이름", "멀리뛰기(m)"], [[a, D(b)] for a, b in zip(ns, v)])
    return P(f"멀리뛰기 기록입니다. {J(ns[i],'과와')} {ns[j]}의 기록을 더하면 몇 m일까요?",
             f"{D(v[i])}+{D(v[j])}={D(v[i]+v[j])}", f"{D(v[i]+v[j])}m", "표 읽기(소수)", fig)


def g42_5_5(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    x = Decimal(a) + Decimal(b) / 10 + Decimal(c) / 100
    k = dec(r, 0.1, 2, 2)
    return P(f"1이 {a}개, 0.1이 {b}개, 0.01이 {c}개인 수에 {J(D(k),'을를')} 더하면 얼마일까요?",
             f"{D(x)}+{D(k)}={D(x+k)}", D(x + k), "소수 만들고 더하기")


# ---------- Part 6 소수의 뺄셈 ----------
def g42_6_1(r):
    a, b = nm(r, 2)
    while True:
        x, y = dec(r, 1.2, 1.6, 2), dec(r, 1.2, 1.6, 2)
        if x != y:
            break
    big = a if x > y else b
    return P(f"{a}의 키는 {D(x)}m, {b}의 키는 {D(y)}m입니다. 누가 몇 m 더 클까요?",
             f"{D(max(x,y))}-{D(min(x,y))}={D(abs(x-y))}", f"{big}, {D(abs(x-y))}m", "소수 비교")


def g42_6_2(r):
    while True:
        a, b = dec(r, 2, 9, 1), dec(r, 0.2, 5, 2)
        if a - b > Decimal("0.3"):
            break
    s, u = r.choice([(f"물통에 물이 {D(a)}L 있었습니다. 화분에 {D(b)}L를 주었다면 남은 물은 몇 L일까요?", "L"),
                     (f"끈 {D(a)}m 중에서 {D(b)}m를 잘라 썼습니다. 남은 끈은 몇 m일까요?", "m")])
    return P(s, f"{D(a)}-{D(b)}={D(a-b)}", f"{D(a-b)}{u}", "소수 빼기")


def g42_6_3(r):
    w = r.randint(1, 5); b = dec(r, 0.05, w - 0.05, 2)
    s, u = r.choice([(f"우유 {w}L 중에서 {D(b)}L를 마셨습니다. 남은 우유는 몇 L일까요?", "L"),
                     (f"쌀 {w}kg 중에서 {D(b)}kg으로 밥을 지었습니다. 남은 쌀은 몇 kg일까요?", "kg")])
    return P(s, f"{w}-{D(b)}={D(w-b)}", f"{D(w-b)}{u}", "자연수-소수")


def g42_6_4(r):
    while True:
        a, b = dec(r, 0.5, 5, 2), dec(r, 1, 9, 2)
        if a < b:
            break
    return P(f"어떤 수에 {J(D(a),'을를')} 더했더니 {J(D(b),'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"□+{D(a)}={D(b)}, □={D(b)}-{D(a)}={D(b-a)}", D(b - a), "어떤 수 구하기")


def g42_6_5(r):
    ns = nm(r, 3)
    v = []
    while len(set(v)) < 3:
        v = [dec(r, 8, 13, 2) for _ in ns]
    i, j = v.index(min(v)), v.index(max(v))
    fig = table_html(["이름", "50m 달리기(초)"], [[a, D(b)] for a, b in zip(ns, v)])
    return P(f"50m 달리기 기록입니다. 가장 빠른 사람은 가장 느린 사람보다 몇 초 더 빨리 달렸을까요?",
             f"{D(v[j])}-{D(v[i])}={D(v[j]-v[i])}", f"{D(v[j]-v[i])}초", "표 읽기(소수 차)", fig)


def g42_6_6(r):
    a, b, c = dec(r, 3, 8, 2), dec(r, 0.5, 2, 1), dec(r, 0.3, 2, 2)
    return P(f"상자에 귤이 {D(a)}kg 있었습니다. 귤 {D(b)}kg을 더 넣고, {D(c)}kg을 꺼내 먹었습니다. 상자에 남은 귤은 몇 kg일까요?",
             f"{D(a)}+{D(b)}-{D(c)}={D(a+b-c)}", f"{D(a+b-c)}kg", "더하고 빼기")


# ---------- Part 7 수직과 평행·사각형의 각 ----------
def g42_7_1(r):
    a, b = r.randint(2, 15), r.randint(2, 15)
    if r.randint(0, 1):
        return P(f"직선 가, 나, 다가 서로 평행합니다. 가와 나 사이의 거리는 {a}cm, 나와 다 사이의 거리는 {b}cm입니다. 가와 다 사이의 거리는 몇 cm일까요? (나는 가와 다 사이에 있음)",
                 f"{a}+{b}={a+b}", f"{a+b}cm", "평행선 사이 거리")
    return P(f"평행한 직선 가, 나, 다가 차례로 있습니다. 가와 다 사이의 거리는 {a+b}cm이고, 가와 나 사이의 거리는 {a}cm입니다. 나와 다 사이의 거리는 몇 cm일까요?",
             f"{a+b}-{a}={b}", f"{b}cm", "평행선 사이 거리")


def g42_7_2(r):
    a = r.randrange(40, 140, 5)
    while a == 90:
        a = r.randrange(40, 140, 5)
    return P(f"평행사변형의 한 각이 {a}°입니다. 이 각과 이웃한 각은 몇 도일까요?",
             f"180°-{a}°={180-a}°", f"{180-a}°", "평행사변형 각",
             shape_svg([(10, 70), (78, 70), (100, 12), (32, 12)], [(24, 66, f"{a}°" if a < 90 else "?"), (86, 66, "?" if a < 90 else f"{a}°")]))


def g42_7_3(r):
    a = r.randrange(40, 140, 10)
    while a == 90:
        a = r.randrange(40, 140, 10)
    return P(f"마름모의 한 각이 {a}°입니다. 나머지 세 각의 크기를 차례로 구하세요. (이웃한 각부터)",
             f"180°-{a}°={180-a}°, 마주 보는 각은 같음", f"{180-a}°, {a}°, {180-a}°", "마름모 각")


def g42_7_4(r):
    a = r.randrange(15, 80, 5)
    return P(f"직선 가에 수선 나를 그었습니다. 직선 가와 수선 나가 만나는 점에서 선을 하나 더 그었더니 수선과 {a}°를 이루었습니다. 이 선과 직선 가가 이루는 작은 각은 몇 도일까요?",
             f"90°-{a}°={90-a}°", f"{90-a}°", "수선과 각")


def g42_7_5(r):
    d = r.randrange(10, 100, 10)
    big, small = (180 + d) // 2, (180 - d) // 2
    return P(f"평행사변형에서 이웃한 두 각의 크기의 차가 {d}°입니다. 큰 각과 작은 각은 각각 몇 도일까요?",
             f"큰 각+작은 각=180°, (180°+{d}°)÷2={big}°, 180°-{big}°={small}°", f"큰 각 {big}°, 작은 각 {small}°", "평행사변형 각")


# ---------- Part 8 사각형 (변의 길이와 둘레) ----------
def g42_8_1(r):
    a, b = r.randint(6, 30), r.randint(4, 20)
    while a == b:
        b = r.randint(4, 20)
    return P(f"평행사변형의 이웃한 두 변의 길이가 {a}cm, {b}cm입니다. 이 평행사변형의 네 변의 길이의 합은 몇 cm일까요?",
             f"({a}+{b})×2={2*(a+b)}", f"{2*(a+b)}cm", "평행사변형 둘레",
             shape_svg([(10, 70), (78, 70), (100, 12), (32, 12)], [(44, 79, f"{a}cm"), (100, 46, f"{b}cm")]))


def g42_8_2(r):
    a = r.randint(4, 30)
    if r.randint(0, 1):
        return P(f"한 변이 {a}cm인 마름모 모양 타일이 있습니다. 타일의 네 변의 길이의 합은 몇 cm일까요?",
                 f"{a}×4={4*a}", f"{4*a}cm", "마름모 둘레", shape_svg([(55, 6), (100, 40), (55, 74), (10, 40)], [(86, 66, f"{a}cm")]))
    return P(f"네 변의 길이의 합이 {4*a}cm인 마름모가 있습니다. 이 마름모의 한 변은 몇 cm일까요?",
             f"{4*a}÷4={a}", f"{a}cm", "마름모 한 변")


def g42_8_3(r):
    a, b = r.randint(8, 40), r.randint(5, 30)
    while a == b:
        b = r.randint(5, 30)
    return P(f"네 변의 길이의 합이 {2*(a+b)}cm인 직사각형이 있습니다. 가로가 {a}cm라면 세로는 몇 cm일까요?",
             f"{2*(a+b)}÷2={a+b}, {a+b}-{a}={b}", f"{b}cm", "직사각형 변", rect_svg(f"{a}cm", "?"))


def g42_8_4(r):
    a, b = r.randint(6, 30), r.randint(4, 20)
    while a == b:
        b = r.randint(4, 20)
    return P(f"평행사변형의 네 변의 길이의 합은 {2*(a+b)}cm입니다. 한 변이 {a}cm일 때 이웃한 다른 변은 몇 cm일까요?",
             f"{2*(a+b)}÷2={a+b}, {a+b}-{a}={b}", f"{b}cm", "평행사변형 변")


def g42_8_5(r):
    while True:
        a, b = r.randint(5, 20), r.randint(5, 35)
        c = 2 * a - b
        if c > 0 and b != a and c != b:
            break
    return P(f"철사로 한 변이 {a}cm인 정사각형을 만들었습니다. 이 철사를 펴서 가로가 {b}cm인 직사각형을 만들면 세로는 몇 cm일까요?",
             f"{a}×4={4*a}, {4*a}÷2={2*a}, {2*a}-{b}={c}", f"{c}cm", "둘레가 같은 사각형")


# ---------- Part 9 꺾은선그래프 ----------
def line_data(r, n=5, step=None, base=0):
    step = step or r.choice([1, 2, 5])
    while True:
        v = [base + step * r.randint(1, 9) for _ in range(n)]
        if len(set(v)) >= n - 1:
            return step, v


def g42_9_1(r):
    labs = ["9시", "10시", "11시", "12시", "1시"]
    step, v = line_data(r, step=r.choice([1, 2]))
    i, j = sorted(r.sample(range(5), 2))
    while v[i] == v[j]:
        i, j = sorted(r.sample(range(5), 2))
    up = v[j] > v[i]
    return P(f"교실의 온도를 조사하여 꺾은선그래프로 나타냈습니다. {labs[i]}에서 {labs[j]}까지 온도는 몇 도 {'올랐을' if up else '내려갔을'}까요?",
             f"{max(v[i],v[j])}-{min(v[i],v[j])}={abs(v[i]-v[j])}", f"{abs(v[i]-v[j])}°C", "꺾은선 읽기", lgraph(labs, v, step, "°C", "교실 온도"))


def g42_9_2(r):
    labs = ["3월", "4월", "5월", "6월", "7월"]
    while True:
        step, v = line_data(r, step=r.choice([2, 5, 10]))
        dif = [abs(v[k + 1] - v[k]) for k in range(4)]
        if dif.count(max(dif)) == 1:
            break
    k = dif.index(max(dif))
    thing = r.choice([("도서관 방문자 수", "명"), ("아이스크림 판매량", "개")])
    return P(f"{J(thing[0],'을를')} 꺾은선그래프로 나타냈습니다. 전월과 비교하여 변화가 가장 큰 때는 몇 월과 몇 월 사이이고, 몇 {thing[1]} 변했을까요?",
             f"{max(v[k],v[k+1])}-{min(v[k],v[k+1])}={dif[k]}", f"{labs[k]}과 {labs[k+1]} 사이, {dif[k]}{thing[1]}",
             "가장 큰 변화", lgraph(labs, v, step, thing[1], thing[0]))


def g42_9_3(r):
    labs = ["10시", "12시", "2시", "4시", "6시"]
    while True:
        step, v = line_data(r, step=2)
        i = r.randrange(4)
        if (v[i] + v[i + 1]) % 2 == 0 and v[i] != v[i + 1]:
            break
    mid = (v[i] + v[i + 1]) // 2
    hrs = [10, 12, 2, 4, 6]
    mh_ = hrs[i] + 1 if hrs[i] != 12 else 1
    return P(f"운동장의 온도를 2시간마다 재어 꺾은선그래프로 나타냈습니다. {labs[i]}와 {labs[i+1]} 사이인 {mh_}시의 온도는 약 몇 도였을까요?",
             f"({v[i]}+{v[i+1]})÷2={mid}", f"약 {mid}°C", "중간값 예상", lgraph(labs, v, 2, "°C", "운동장 온도"))


def g42_9_4(r):
    labs = ["1일", "2일", "3일", "4일", "5일"]
    base = r.choice([100, 120, 130])
    step, v = line_data(r, step=1, base=base)
    i, j = v.index(max(v)), v.index(min(v))
    return P(f"{J(nm(r),'이가')} 5일 동안 잰 줄넘기 기록을 꺾은선그래프로 나타냈습니다. 가장 많이 넘은 날은 가장 적게 넘은 날보다 몇 번 더 넘었을까요? (세로 눈금은 {base}부터)",
             f"{v[i]}-{v[j]}={v[i]-v[j]}", f"{v[i]-v[j]}번", "물결선 그래프", lgraph(labs, v, 1, "번", "줄넘기 기록", base))


def g42_9_5(r):
    labs = ["1주", "2주", "3주", "4주", "5주"]
    step = r.choice([1, 2])
    v = sorted(r.sample(range(1, 10), 5))
    v = [x * step for x in v]
    plant = r.choice(["강낭콩", "토마토", "해바라기"])
    return P(f"{plant} 줄기의 키를 일주일마다 재어 꺾은선그래프로 나타냈습니다. 1주부터 5주까지 줄기는 몇 cm 자랐을까요?",
             f"{v[4]}-{v[0]}={v[4]-v[0]}", f"{v[4]-v[0]}cm", "늘어난 양", lgraph(labs, v, step, "cm", f"{plant} 키"))


# ---------- Part 10 다각형 ----------
def g42_10_1(r):
    n = r.randint(3, 10); a = r.randint(3, 25)
    s = r.choice([f"한 변이 {a}cm인 {PNAME[n]}의 모든 변의 길이의 합은 몇 cm일까요?",
                  f"공원 꽃밭이 한 변이 {a}m인 {PNAME[n]} 모양입니다. 꽃밭의 둘레는 몇 m일까요?"])
    u = "cm" if "cm" in s else "m"
    return P(s, f"{a}×{n}={a*n}", f"{a*n}{u}", "정다각형 둘레", reg_svg(n))


def g42_10_2(r):
    n = r.randint(3, 10); a = r.randint(3, 25)
    return P(f"모든 변의 길이의 합이 {a*n}cm인 {PNAME[n]}이 있습니다. 이 도형의 한 변은 몇 cm일까요?",
             f"{a*n}÷{n}={a}", f"{a}cm", "정다각형 한 변", reg_svg(n))


def g42_10_3(r):
    n = r.randint(4, 8)
    dg = n * (n - 3) // 2
    s = r.choice([f"{NNAME[n]}의 대각선은 모두 몇 개일까요? (한 꼭짓점에서 그을 수 있는 대각선은 {n-3}개)",
                  f"{NNAME[n]} 모양 공원의 꼭짓점끼리 이웃하지 않은 곳을 모두 길로 이으려고 합니다. 길(대각선)은 몇 개일까요? (한 꼭짓점에서 {n-3}개)"])
    return P(s, f"{n-3}×{n}÷2={dg}", f"{dg}개", "대각선 수", reg_svg(n))


def g42_10_4(r):
    while True:
        n1, n2 = r.sample(range(3, 11), 2); a = r.randint(3, 20)
        if a * n1 % n2 == 0:
            break
    b = a * n1 // n2
    return P(f"한 변이 {a}cm인 {PNAME[n1]}을 만든 철사를 펴서 {PNAME[n2]} 하나를 만들었습니다. 만든 {PNAME[n2]}의 한 변은 몇 cm일까요?",
             f"{a}×{n1}={a*n1}, {a*n1}÷{n2}={b}", f"{b}cm", "둘레가 같은 정다각형")


def g42_10_5(r):
    n = r.randint(3, 10); a = r.randint(3, 20)
    return P(f"한 변이 {a}cm이고 모든 변의 길이의 합이 {a*n}cm인 정다각형이 있습니다. 이 정다각형의 이름은 무엇일까요?",
             f"{a*n}÷{a}={n}(변의 수)", PNAME[n], "정다각형 이름")


UNITS = [
    ("분수의 덧셈과 뺄셈 (덧셈)", "분모는 그대로, 분자끼리 더해요.", [g42_1_1, g42_1_2, g42_1_3, g42_1_4, g42_1_5]),
    ("분수의 덧셈과 뺄셈 (뺄셈)", "빼는 분수가 더 크면 자연수 1을 가분수로 바꿔요.", [g42_2_1, g42_2_2, g42_2_3, g42_2_4, g42_2_5, g42_2_6]),
    ("삼각형 (변의 길이)", "이등변삼각형은 두 변, 정삼각형은 세 변의 길이가 같아요.", [g42_3_1, g42_3_2, g42_3_3, g42_3_4, g42_3_5]),
    ("삼각형 (각의 크기)", "이등변삼각형은 두 밑각이 같고, 정삼각형은 세 각이 60°!", [g42_4_1, g42_4_2, g42_4_3, g42_4_4, g42_4_5]),
    ("소수의 덧셈과 뺄셈 (덧셈)", "소수점끼리 줄을 맞추어 세로로 더해요.", [g42_5_1, g42_5_2, g42_5_3, g42_5_4, g42_5_5]),
    ("소수의 덧셈과 뺄셈 (뺄셈)", "자릿수가 다르면 빈자리에 0을 채워서 빼요.", [g42_6_1, g42_6_2, g42_6_3, g42_6_4, g42_6_5, g42_6_6]),
    ("사각형 (수직과 평행, 각)", "평행사변형은 마주 보는 각이 같고, 이웃한 두 각의 합이 180°!", [g42_7_1, g42_7_2, g42_7_3, g42_7_4, g42_7_5]),
    ("사각형 (변의 길이와 둘레)", "평행사변형은 마주 보는 변이 같고, 마름모는 네 변이 같아요.", [g42_8_1, g42_8_2, g42_8_3, g42_8_4, g42_8_5]),
    ("꺾은선그래프", "선이 많이 기울어질수록 변화가 커요.", [g42_9_1, g42_9_2, g42_9_3, g42_9_4, g42_9_5]),
    ("다각형", "정다각형 둘레 = 한 변 × 변의 수", [g42_10_1, g42_10_2, g42_10_3, g42_10_4, g42_10_5]),
]
