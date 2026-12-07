# 초등 4-1 문장제 템플릿 (2022 개정: 큰 수, 각도, 곱셈과 나눗셈, 평면도형의 이동, 막대그래프, 규칙 찾기)
from common import *
from probs_g31 import ju, fh, kfmt, vbar, tri_ang_svg, quad_ang_svg, table_html, table_rows_html

PLACE = [("만", 10 ** 4), ("십만", 10 ** 5), ("백만", 10 ** 6), ("천만", 10 ** 7), ("억", 10 ** 8), ("십억", 10 ** 9)]


def qr_ans(q, r_):
    return f"몫 {q}, 나머지 {r_}" if r_ else f"몫 {q}"


# ---------- Part 1 큰 수 (만, 억, 조) ----------
def g41_1_1(r):
    a, b, c = r.randint(2, 30), r.randint(1, 9), r.randint(1, 9)
    t = a * 10000 + b * 1000 + c * 100
    s = r.choice([f"저금통을 열었더니 만 원짜리 지폐 {a}장, 천 원짜리 지폐 {b}장, 백 원짜리 동전 {c}개가 나왔습니다. 모두 얼마일까요?",
                  f"바자회에서 만 원짜리 {a}장, 천 원짜리 {b}장, 백 원짜리 {c}개를 모았습니다. 모은 돈은 모두 얼마일까요?"])
    return P(s, f"{a*10000}+{b*1000}+{c*100}={t}", f"{N(t)}원", "돈 세기")


def g41_1_2(r):
    pi = r.randrange(len(PLACE)); name, pv = PLACE[pi]
    d = r.randint(2, 9)
    digs = [r.choice([x for x in range(10) if x != d]) for _ in range(10)]
    ln = r.randint(max(pi + 5, 8), 10)
    digs = digs[:ln]
    if digs[0] == 0:
        digs[0] = r.choice([x for x in range(1, 10) if x != d])
    pos = ln - 1 - (pi + 4)
    digs[pos] = d
    n = int("".join(map(str, digs)))
    ctx = r.choice(["어느 나라의 인구는", "어느 회사의 한 해 매출은", "어느 도시의 예산은"])
    unit = "명" if "인구" in ctx else "원"
    return P(f"{ctx} {N(n)}{unit}입니다. 숫자 {J(d,'이가')} 나타내는 값은 얼마일까요?",
             f"{name}의 자리 숫자 {d} → {d}×{pv}={d*pv}", f"{N(d*pv)}", "자릿값")


def g41_1_3(r):
    if r.randint(0, 1):
        k = r.randint(12, 980); a = k * 10000
        return P(f"은행에서 {N(a)}원을 모두 만 원짜리 지폐로 찾으려고 합니다. 만 원짜리 지폐는 몇 장일까요?",
                 f"{a}은 10000이 {k}개", f"{k}장", "몇 개인 수")
    k = r.randint(12, 950); a = k * 100000
    return P(f"{N(a)}원을 10만 원짜리 수표로만 바꾸려고 합니다. 수표는 몇 장이 될까요?",
             f"{a}은 100000이 {k}개", f"{k}장", "몇 개인 수")


def g41_1_4(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    if r.randint(0, 1):
        t = a * 10 ** 8 + b * 10 ** 7 + c * 10 ** 6
        return P(f"어느 회사의 한 달 매출은 1억이 {a}개, 1000만이 {b}개, 100만이 {c}개인 금액입니다. 이 금액은 얼마일까요?",
                 f"{a}억+{b}000만+{c}00만={kfmt(t)}", f"{kfmt(t)} 원 ({N(t)}원)", "큰 수 만들기")
    t = a * 10 ** 12 + b * 10 ** 11 + c * 10 ** 10
    return P(f"어느 나라의 한 해 예산은 1조가 {a}개, 1000억이 {b}개, 100억이 {c}개인 금액입니다. 이 금액은 얼마일까요?",
             f"{a}조+{b}000억+{c}00억={kfmt(t)}", f"{kfmt(t)} 원", "큰 수 만들기")


def g41_1_5(r):
    cs = ["가 도시", "나 도시", "다 도시", "라 도시"]
    v = [r.randint(120, 990) * 1000 for _ in cs]
    while len(set(v)) < 4:
        v = [r.randint(120, 990) * 1000 for _ in cs]
    big = r.randint(0, 1)
    k = v.index(max(v)) if big else v.index(min(v))
    fig = table_html(["도시", "인구(명)"], [[c, N(x)] for c, x in zip(cs, v)])
    order = sorted(v, reverse=True)
    return P(f"네 도시의 인구를 나타낸 표입니다. 인구가 가장 {'많은' if big else '적은'} 도시는 어디이고, 인구는 몇 명일까요?",
             " > ".join(N(x) for x in order), f"{cs[k]}, {kfmt(v[k])} 명", "큰 수 비교", fig)


# ---------- Part 2 큰 수 (뛰어 세기) ----------
def g41_2_1(r):
    a, b, k = r.randint(10, 90), r.randint(2, 9), r.randint(3, 9)
    n = nm(r)
    return P(f"{J(n,'은는')} 통장에 {a}만 원이 있습니다. 매달 {b}만 원씩 저금하면 {k}달 뒤에는 통장에 얼마가 있을까요?",
             f"{a}만에서 {b}만씩 {k}번 뛰어 세기 → {a}+{b}×{k}={a+b*k}(만)", f"{a+b*k}만 원", "뛰어 세기")


def g41_2_2(r):
    n0 = r.randint(1000, 9000) * 1000; k = r.randint(3, 8)
    st = r.choice([(10 ** 5, "10만"), (10 ** 6, "100만"), (10 ** 4, "1만")])
    res = n0 + st[0] * k
    return P(f"{N(n0)}에서 {st[1]}씩 {k}번 뛰어 센 수는 얼마일까요?",
             f"{n0}+{st[0]}×{k}={res}", N(res), "뛰어 세기")


def g41_2_3(r):
    a, b, k = r.randint(1, 9), r.randint(1, 9), r.randint(3, 9)
    n0 = a * 10 ** 12 + b * 10 ** 11
    res = n0 + k * 10 ** 11
    return P(f"어느 나라의 수출액은 {kfmt(n0)} 원입니다. 수출액이 해마다 1000억 원씩 늘어난다면 {k}년 뒤 수출액은 얼마일까요?",
             f"{kfmt(n0)}에서 1000억씩 {k}번 뛰어 세기 → {kfmt(res)}", f"{kfmt(res)} 원", "뛰어 세기(조)")


def g41_2_4(r):
    a = r.randint(2, 95); m = r.choice([(10, "10배"), (100, "100배"), (1000, "1000배")])
    v = a * 10 ** 4 * m[0]
    ctx = r.choice(["어떤 수", "어느 회사의 이익"])
    if ctx == "어떤 수":
        return P(f"{a}만의 {m[1]}는 얼마일까요? 수로 쓰고 읽어 보세요.",
                 f"{a}만×{m[0]}={kfmt(v)}", f"{N(v)} ({kfmt(v)})", "10배씩")
    return P(f"어느 회사의 올해 이익은 {a}만 원이었습니다. 몇 년 뒤 이익이 올해의 {m[1]}가 된다면 그때 이익은 얼마일까요?",
             f"{a}만×{m[0]}={kfmt(v)}", f"{kfmt(v)} 원", "10배씩")


def g41_2_5(r):
    a, b, k = r.randint(2, 9), r.randint(5, 9), r.randint(2, 5)
    n0 = a * 10 ** 8 + b * 10 ** 7
    res = n0 - k * 10 ** 7
    return P(f"통장에 {kfmt(n0)} 원이 있었습니다. 매달 1000만 원씩 {k}달 동안 꺼내 썼다면 남은 돈은 얼마일까요?",
             f"{kfmt(n0)}에서 1000만씩 거꾸로 {k}번 뛰어 세기 → {kfmt(res)}", f"{kfmt(res)} 원", "거꾸로 뛰어 세기")



def g41_2_6(r):
    a, b = r.randint(10, 50), r.choice([5, 10, 20, 50])
    mon = ["1월", "2월", "3월"]
    k = r.randint(5, 9)
    fig = table_html(["달", "모은 돈"], [[m, f"{a + b*i}만 원"] for i, m in enumerate(mon)])
    res = a + b * (k - 1)
    return P(f"달마다 모은 돈이 일정하게 늘어나도록 저금하고 있습니다. 표의 규칙대로 모은다면 {k}월에 모은 돈은 얼마일까요?",
             f"{b}만씩 뛰어 세기, {a}+{b}×{k-1}={res}(만)", f"{kfmt(res*10000)} 원", "표 읽기(뛰어 세기)", fig)

# ---------- Part 3 각도 ----------
def g41_3_1(r):
    a, b = r.randrange(25, 140, 5), r.randrange(20, 130, 5)
    while a == b or a + b >= 360:
        b = r.randrange(20, 130, 5)
    if r.randint(0, 1):
        return P(f"각 가는 {a}°이고, 각 나는 {b}°입니다. 두 각의 크기의 합은 몇 도일까요?",
                 f"{a}°+{b}°={a+b}°", f"{a+b}°", "각도의 합")
    return P(f"부채를 처음에 {max(a,b)}°만큼 펼쳤다가 {min(a,b)}°만큼으로 접었습니다. 부채를 펼친 각도는 몇 도만큼 줄었을까요?",
             f"{max(a,b)}°-{min(a,b)}°={abs(a-b)}°", f"{abs(a-b)}°", "각도의 차")


def g41_3_2(r):
    a = r.randrange(25, 155, 5)
    if r.randint(0, 1):
        return P(f"직선을 두 각으로 나누었습니다. 한 각이 {a}°일 때 다른 한 각은 몇 도일까요?",
                 f"180°-{a}°={180-a}°", f"{180-a}°", "직선이 이루는 각")
    b = r.randrange(20, 175 - a, 5) if 175 - a > 25 else 10
    c = 180 - a - b
    return P(f"직선 위의 한 점에서 선을 그어 직선을 세 각으로 나누었습니다. 두 각이 {a}°, {b}°일 때 나머지 한 각은 몇 도일까요?",
             f"180°-{a}°-{b}°={c}°", f"{c}°", "직선이 이루는 각")


def g41_3_3(r):
    h = r.randint(1, 11)
    ang = 30 * min(h, 12 - h)
    return P(f"시계가 {h}시 정각을 가리키고 있습니다. 긴바늘과 짧은바늘이 이루는 작은 쪽의 각은 몇 도일까요? (숫자 사이는 30°)",
             f"30°×{min(h,12-h)}={ang}°", f"{ang}°", "시계의 각")


def g41_3_4(r):
    n = r.choice([3, 4, 5, 6, 8, 9, 10, 12]); k = r.randint(1, n - 1)
    a = 360 // n
    food = r.choice(["피자", "케이크", "부침개"])
    if k == 1:
        return P(f"둥근 {J(food,'을를')} 중심에서 똑같이 {n}조각으로 잘랐습니다. 한 조각의 중심에 있는 각은 몇 도일까요?",
                 f"360°÷{n}={a}°", f"{a}°", "똑같이 나눈 각")
    return P(f"둥근 {J(food,'을를')} 중심에서 똑같이 {n}조각으로 잘랐습니다. {k}조각의 중심에 있는 각을 모두 합하면 몇 도일까요?",
             f"360°÷{n}={a}°, {a}°×{k}={a*k}°", f"{a*k}°", "똑같이 나눈 각")


def g41_3_5(r):
    a = r.randrange(5, 85, 5)
    if r.randint(0, 1):
        x = 90 + a
        return P(f"각 가는 직각보다 {a}° 더 큽니다. 각 가는 몇 도이고, 예각과 둔각 중 어느 것일까요?",
                 f"90°+{a}°={x}°", f"{x}°, 둔각", "예각과 둔각")
    x = 90 - a
    return P(f"각 가는 직각보다 {a}° 더 작습니다. 각 가는 몇 도이고, 예각과 둔각 중 어느 것일까요?",
             f"90°-{a}°={x}°", f"{x}°, 예각", "예각과 둔각")



def g41_3_6(r):
    ks = ["가", "나", "다", "라"]
    v = r.sample(range(25, 176, 5), 4)
    while 90 in v:
        v = r.sample(range(25, 176, 5), 4)
    fig = table_html(["각", "크기"], [[k, f"{x}°"] for k, x in zip(ks, v)])
    if r.randint(0, 1):
        return P(f"각도기로 잰 각의 크기입니다. 가장 큰 각과 가장 작은 각의 크기의 차는 몇 도일까요?",
                 f"{max(v)}°-{min(v)}°={max(v)-min(v)}°", f"{max(v)-min(v)}°", "표 읽기(각도)", fig)
    ob = [x for x in v if x > 90]
    return P(f"각도기로 잰 각의 크기입니다. 둔각을 모두 찾아 크기를 더하면 몇 도일까요?",
             ("+".join(f"{x}°" for x in ob) + f"={sum(ob)}°") if ob else "둔각 없음", f"{sum(ob)}°" if ob else "둔각이 없습니다", "표 읽기(각도)", fig)

# ---------- Part 4 삼각형·사각형의 각 ----------
def g41_4_1(r):
    a = r.randrange(30, 110, 5); b = r.randrange(20, 150 - a, 5) if 150 - a > 25 else 20
    c = 180 - a - b
    return P(f"삼각형의 두 각의 크기가 {a}°, {b}°입니다. 나머지 한 각의 크기는 몇 도일까요?",
             f"180°-{a}°-{b}°={c}°", f"{c}°", "삼각형의 각", tri_ang_svg(f"{a}°", f"{b}°"))


def g41_4_2(r):
    while True:
        a, b, c = r.randrange(60, 130, 5), r.randrange(50, 130, 5), r.randrange(50, 130, 5)
        d = 360 - a - b - c
        if 40 <= d <= 150:
            break
    return P(f"사각형의 세 각의 크기가 {a}°, {b}°, {c}°입니다. 나머지 한 각의 크기는 몇 도일까요?",
             f"360°-{a}°-{b}°-{c}°={d}°", f"{d}°", "사각형의 각", quad_ang_svg(f"{a}°", f"{b}°", f"{c}°"))


def g41_4_3(r):
    a = r.randrange(35, 90, 5); b = r.randrange(30, 85, 5)
    c = 180 - a - b
    return P(f"삼각형의 두 각이 {a}°, {b}°입니다. 나머지 한 각의 옆에 직선을 그어 생긴 바깥쪽 각은 몇 도일까요?",
             f"180°-{a}°-{b}°={c}°, 180°-{c}°={180-c}°", f"{180-c}°", "삼각형 바깥쪽 각", tri_ang_svg(f"{a}°", f"{b}°"))


def g41_4_4(r):
    a = r.randrange(15, 80, 5)
    if r.randint(0, 1):
        return P(f"직각삼각형에서 직각이 아닌 한 각이 {a}°입니다. 나머지 한 각은 몇 도일까요?",
                 f"180°-90°-{a}°={90-a}°", f"{90-a}°", "직각삼각형의 각", tri_ang_svg("90°", f"{a}°"))
    b = r.randrange(60, 130, 5)
    return P(f"사각형에서 두 각이 직각이고, 다른 한 각이 {b}°입니다. 나머지 한 각은 몇 도일까요?",
             f"360°-90°-90°-{b}°={180-b}°", f"{180-b}°", "사각형의 각", quad_ang_svg("90°", "90°", f"{b}°"))


def g41_4_5(r):
    while True:
        a, b = r.randrange(70, 150, 5), r.randrange(60, 140, 5)
        rest = 360 - a - b
        if rest % 2 == 0 and 60 <= rest // 2 <= 140 and (rest // 2) % 5 == 0:
            break
    return P(f"사각형의 두 각이 {a}°, {b}°이고, 나머지 두 각의 크기가 서로 같습니다. 나머지 한 각은 몇 도일까요?",
             f"360°-{a}°-{b}°={rest}°, {rest}°÷2={rest//2}°", f"{rest//2}°", "사각형의 각")


def g41_4_6(r):
    a = r.choice([30, 60, 90]); b = r.choice([45, 90])
    if r.randint(0, 1) or a == b:
        return P(f"두 삼각자의 {a}°인 각과 {b}°인 각을 겹치지 않게 이어 붙였습니다. 이어 붙여 생긴 각은 몇 도일까요?",
                 f"{a}°+{b}°={a+b}°", f"{a+b}°", "삼각자 각")
    return P(f"두 삼각자의 {a}°인 각과 {b}°인 각을 꼭짓점과 한 변이 맞닿게 겹쳤습니다. 겹치지 않은 부분의 각은 몇 도일까요?",
             f"{max(a,b)}°-{min(a,b)}°={abs(a-b)}°", f"{abs(a-b)}°", "삼각자 각")


# ---------- Part 5 곱셈 (세 자리 수×두 자리 수) ----------
def g41_5_1(r):
    p, k = r.randrange(150, 990, 10), r.randint(12, 45)
    thing = r.choice(["공책", "아이스크림", "볼펜", "과자"])
    return P(f"한 개에 {p}원인 {J(thing,'을를')} {k}개 샀습니다. 모두 얼마를 내야 할까요?",
             f"{p}×{k}={p*k}", f"{N(p*k)}원", "물건값")


def g41_5_2(r):
    a, k = r.randint(105, 480), r.randint(12, 60)
    s, u = r.choice([(f"한 상자에 사과가 {a}개씩 들어 있습니다. {k}상자에 든 사과는 모두 몇 개일까요?", "개"),
                     (f"공장에서 하루에 장난감을 {a}개씩 만듭니다. {k}일 동안 만드는 장난감은 모두 몇 개일까요?", "개"),
                     (f"버스 한 대가 하루에 {a}km를 달립니다. {k}일 동안 달리는 거리는 모두 몇 km일까요?", "km")])
    return P(s, f"{a}×{k}={a*k}", f"{N(a*k)}{u}", "묶음 곱하기")


def g41_5_3(r):
    a, b = r.randint(2, 9) * 100, r.randint(2, 9) * 10
    s, u = r.choice([(f"한 상자에 클립이 {a}개씩 들어 있습니다. {b}상자에 든 클립은 모두 몇 개일까요?", "개"),
                     (f"한 개에 {a}원인 사탕을 {b}개 샀습니다. 모두 얼마일까요?", "원")])
    return P(s, f"{a}×{b}={a*b}", f"{N(a*b)}{u}", "몇백×몇십")


def g41_5_4(r):
    a = r.randint(12, 45)
    s, u = r.choice([(f"1년은 365일입니다. {J(nm(r),'이가')} 1년 동안 하루도 빠짐없이 {a}분씩 운동한다면 모두 몇 분일까요?", "분"),
                     (f"1년은 365일입니다. 날마다 {a}쪽씩 책을 읽으면 1년 동안 모두 몇 쪽을 읽을까요?", "쪽")])
    return P(s, f"365×{a}={365*a}", f"{N(365*a)}{u}", "1년 곱하기")


def g41_5_5(r):
    menu = [("볼펜", r.randrange(350, 990, 10)), ("공책", r.randrange(500, 990, 10)), ("자", r.randrange(250, 800, 10))]
    i, j = r.sample(range(3), 2); a, b = r.randint(12, 35), r.randint(12, 35)
    fig = table_html(["물건", "가격"], [[x, f"{y}원"] for x, y in menu])
    t = menu[i][1] * a + menu[j][1] * b
    return P(f"문구점의 가격표입니다. 학급 준비물로 {menu[i][0]} {a}개와 {menu[j][0]} {b}개를 사면 모두 얼마일까요?",
             f"{menu[i][1]}×{a}={menu[i][1]*a}, {menu[j][1]}×{b}={menu[j][1]*b}, {menu[i][1]*a}+{menu[j][1]*b}={t}", f"{N(t)}원", "표 읽기(곱셈)", fig)


def g41_5_6(r):
    while True:
        a, b, c, d = r.randint(110, 400), r.randint(12, 40), r.randint(110, 400), r.randint(12, 40)
        if a * b - c * d > 100:
            break
    return P(f"가 농장에서는 한 상자에 {a}개씩 {b}상자, 나 농장에서는 한 상자에 {c}개씩 {d}상자의 달걀을 팔았습니다. 가 농장은 나 농장보다 몇 개 더 팔았을까요?",
             f"{a}×{b}={a*b}, {c}×{d}={c*d}, {a*b}-{c*d}={a*b-c*d}", f"{N(a*b-c*d)}개", "곱하고 빼기")


# ---------- Part 6 나눗셈 (÷두 자리 수) ----------
def g41_6_1(r):
    d, q = r.randint(2, 9) * 10, r.randint(2, 9)
    if r.randint(0, 1):
        n = d * q
        return P(f"색종이 {n}장을 한 묶음에 {d}장씩 묶으려고 합니다. 모두 몇 묶음이 될까요?",
                 f"{n}÷{d}={q}", f"{q}묶음", "몇십으로 나누기")
    rr = r.randrange(1, d); n = d * q + rr
    return P(f"구슬 {n}개를 한 봉지에 {d}개씩 담으려고 합니다. 몇 봉지가 되고, 몇 개가 남을까요?",
             f"{n}÷{d}={q}…{rr}", f"{q}봉지, {rr}개 남음", "몇십으로 나누기")


def g41_6_2(r):
    while True:
        d, q = r.randint(12, 45), r.randint(3, 30)
        if 100 <= d * q <= 999:
            break
    n = d * q
    s, u = r.choice([(f"사탕 {n}개를 학생 {d}명에게 똑같이 나누어 주려고 합니다. 한 명에게 몇 개씩 줄 수 있을까요?", "개"),
                     (f"공책 {n}권을 {d}개 모둠에 똑같이 나누어 주려고 합니다. 한 모둠에 몇 권씩 줄 수 있을까요?", "권"),
                     (f"끈 {n}cm를 똑같이 {d}도막으로 잘랐습니다. 한 도막은 몇 cm일까요?", "cm")])
    return P(s, f"{n}÷{d}={q}", f"{q}{u}", "똑같이 나누기")


def g41_6_3(r):
    while True:
        d, q = r.randint(12, 45), r.randint(4, 30)
        rr = r.randint(1, d - 1); n = d * q + rr
        if 100 <= n <= 999:
            break
    s, u1, u2 = r.choice([(f"귤 {n}개를 한 상자에 {d}개씩 담으려고 합니다. 몇 상자가 되고, 몇 개가 남을까요?", "상자", "개"),
                          (f"학생 {n}명이 {d}명씩 반을 만들려고 합니다. 몇 반이 되고, 몇 명이 남을까요?", "반", "명")])
    return P(s, f"{n}÷{d}={q}…{rr}", f"{q}{u1}, {rr}{u2} 남음", "나머지 있는 나눗셈")


def g41_6_4(r):
    while True:
        d, q = r.randint(13, 48), r.randint(12, 60)
        n = d * q
        if 300 <= n <= 999 or (1000 <= n <= 2500):
            break
    s, u = r.choice([(f"공장에서 만든 인형 {N(n)}개를 {d}개 상자에 똑같이 나누어 담았습니다. 한 상자에 몇 개씩 담았을까요?", "개"),
                     (f"{J(nm(r),'은는')} {d}일 동안 줄넘기를 날마다 똑같은 횟수만큼 하여 모두 {N(n)}번 했습니다. 하루에 몇 번씩 했을까요?", "번")])
    return P(s, f"{n}÷{d}={q}", f"{q}{u}", "몫이 두 자리")


def g41_6_5(r):
    th = ["볼펜", "지우개", "자"]
    d = r.randint(12, 36)
    v = [d * r.randint(5, 30) for _ in th]
    i = r.randrange(3)
    fig = table_html(["물건", "개수(개)"], [[a, b] for a, b in zip(th, v)])
    return P(f"학교에서 준비한 물건의 수입니다. 물건을 종류별로 {d}개 반에 똑같이 나누어 줄 때, 한 반에 {J(th[i],'을를')} 몇 개씩 줄 수 있을까요?",
             f"{v[i]}÷{d}={v[i]//d}", f"{v[i]//d}개", "표 읽기(나눗셈)", fig)


# ---------- Part 7 나눗셈 활용 ----------
def g41_7_1(r):
    d, q = r.randint(12, 45), r.randint(3, 25); rr = r.randint(1, d - 1); n = d * q + rr
    s, u = r.choice([(f"학생 {n}명이 한 대에 {d}명씩 탈 수 있는 버스를 타고 현장 체험 학습을 가려고 합니다. 버스는 적어도 몇 대 필요할까요?", "대"),
                     (f"책 {n}권을 한 상자에 {d}권씩 담으려고 합니다. 책을 모두 담으려면 상자는 적어도 몇 개 필요할까요?", "개")])
    return P(s, f"{n}÷{d}={q}…{rr} → {q}+1={q+1}", f"{q+1}{u}", "나머지(올림)")


def g41_7_2(r):
    d, q = r.randint(12, 45), r.randint(3, 25); rr = r.randint(1, d - 1); n = d * q + rr
    s, u = r.choice([(f"리본 {n}cm로 선물 상자를 묶으려고 합니다. 상자 한 개에 리본이 {d}cm 필요하다면 상자를 최대 몇 개 묶을 수 있을까요?", "개"),
                     (f"사과 {n}개를 한 상자에 {d}개씩 담아 팔려고 합니다. 팔 수 있는 사과는 최대 몇 상자일까요?", "상자")])
    return P(s, f"{n}÷{d}={q}…{rr}", f"{q}{u}", "나머지(버림)")


def g41_7_3(r):
    d, q = r.randint(12, 40), r.randint(5, 30); rr = r.randint(1, d - 1); n = d * q + rr
    return P(f"어떤 수를 {J(d,'으로')} 나누었더니 몫이 {q}, 나머지가 {J(rr,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"{d}×{q}={d*q}, {d*q}+{rr}={n}", f"{n}", "어떤 수 구하기")


def g41_7_4(r):
    d, x = r.randint(12, 30), r.randint(100, 900)
    q, rr = divmod(x, d)
    return P(f"어떤 수에 {J(d,'을를')} 곱해야 할 것을 잘못하여 나누었더니 몫이 {q}, 나머지가 {J(rr,'이가')} 되었습니다. 바르게 계산하면 얼마일까요?" if rr else
             f"어떤 수에 {J(d,'을를')} 곱해야 할 것을 잘못하여 나누었더니 몫이 {J(q,'이가')} 되었습니다. 바르게 계산하면 얼마일까요?",
             f"{d}×{q}+{rr}={x}, {x}×{d}={x*d}" if rr else f"{d}×{q}={x}, {x}×{d}={x*d}", N(x * d), "바르게 계산")


def g41_7_5(r):
    while True:
        a, b, c = r.randint(12, 60), r.randint(12, 30), r.randint(12, 40)
        if a * b % c == 0 and c not in (a, b):
            break
    return P(f"한 상자에 초콜릿이 {a}개씩 {b}상자 있습니다. 이 초콜릿을 학생 {c}명에게 똑같이 나누어 주면 한 명에게 몇 개씩 줄 수 있을까요?",
             f"{a}×{b}={a*b}, {a*b}÷{c}={a*b//c}", f"{a*b//c}개", "곱하고 나누기")



def g41_7_6(r):
    gr = ["4학년", "5학년", "6학년"]
    d = r.randint(25, 45)
    v = []
    while len(v) < 3:
        x = r.randint(110, 260)
        if x % d and x not in v:
            v.append(x)
    i = r.randrange(3); q, rr = divmod(v[i], d)
    fig = table_html(["학년", "학생 수(명)"], [[g, x] for g, x in zip(gr, v)])
    return P(f"현장 체험 학습을 가는 학년별 학생 수입니다. 버스 한 대에 {d}명씩 탈 때, {gr[i]}에 필요한 버스는 적어도 몇 대일까요?",
             f"{v[i]}÷{d}={q}…{rr} → {q}+1={q+1}", f"{q+1}대", "표 읽기(올림)", fig)

# ---------- Part 8 평면도형의 이동 ----------
def g41_8_1(r):
    a, b = r.randint(3, 15), r.randint(2, 15)
    while a == b:
        b = r.randint(2, 15)
    if r.randint(0, 1):
        d1, d2 = "오른쪽", "왼쪽"
    else:
        d1, d2 = "위쪽", "아래쪽"
    end = d1 if a > b else d2
    return P(f"도형을 {d1}으로 {a}cm 밀고, 다시 {d2}으로 {b}cm 밀었습니다. 처음 위치에서 어느 쪽으로 몇 cm 이동했을까요?",
             f"{max(a,b)}-{min(a,b)}={abs(a-b)}", f"{end}으로 {abs(a-b)}cm", "밀기")


def g41_8_2(r):
    while True:
        k, m = r.randint(1, 6), r.randint(1, 6)
        net = (k - m) * 90 % 360
        if net:
            break
    return P(f"도형을 시계 방향으로 90°만큼 {k}번 돌린 뒤, 시계 반대 방향으로 90°만큼 {m}번 돌렸습니다. 처음 도형을 시계 방향으로 몇 도만큼 돌린 것과 같을까요? (360° 미만)",
             f"90°×{k}={90*k}°, 90°×{m}={90*m}°, {90*k}°-{90*m}°={90*(k-m)}°" + (f" → {net}°" if net != 90 * (k - m) else ""), f"{net}°", "돌리기")


def g41_8_3(r):
    a = r.choice([90, 180, 270])
    k = r.randint(2, 9)
    net = a * k % 360
    while net == 0:
        k = r.randint(2, 9); net = a * k % 360
    return P(f"도형을 시계 방향으로 {a}°만큼 {k}번 돌렸습니다. 이 도형은 처음 도형을 시계 방향으로 몇 도만큼 돌린 것과 같을까요? (360° 미만)",
             f"{a}°×{k}={a*k}°, {a*k}°-360°×{a*k//360}={net}°", f"{net}°", "돌리기")


ROT = {"2": "2", "5": "5", "6": "9", "8": "8", "9": "6"}


def g41_8_4(r):
    while True:
        s = "".join(r.choice("25689") for _ in range(3))
        t = "".join(ROT[c] for c in reversed(s))
        if s != t:
            break
    a, b = int(s), int(t)
    return P(f"디지털 숫자 카드로 {a}을 만들었습니다. 이 카드를 시계 방향으로 180°만큼 돌렸을 때 나오는 수와 처음 수의 차는 얼마일까요?".replace(f"{a}을", J(a, '을를')),
             f"180° 돌린 수 {b}, {max(a,b)}-{min(a,b)}={abs(a-b)}", f"{abs(a-b)}", "돌리기(수 카드)")


def g41_8_5(r):
    n = r.randint(2, 12)
    if n % 2:
        ans = "왼쪽으로 1번 뒤집은 모양"
    else:
        ans = "처음 모양"
    d = r.choice(["왼쪽", "위쪽"])
    ans = ans.replace("왼쪽", d)
    return P(f"도형을 {d}으로 {n}번 뒤집었습니다. 이 도형은 처음 모양과 같을까요, {d}으로 1번 뒤집은 모양과 같을까요?",
             f"2번 뒤집으면 처음 모양, {n}÷2={n//2}…{n%2}", ans, "뒤집기")


def g41_8_6(r):
    a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(1, 9)
    while c == a:
        c = r.randint(1, 9)
    lr = "오른쪽" if a > c else "왼쪽"
    return P(f"모눈 한 칸은 1cm입니다. 점 ㄱ을 오른쪽으로 {a}칸, 위쪽으로 {b}칸, 왼쪽으로 {c}칸 옮겼습니다. 점 ㄱ이 움직인 거리는 모두 몇 cm일까요?",
             f"{a}+{b}+{c}={a+b+c}", f"{a+b+c}cm", "점 이동")



def g41_8_7(r):
    while True:
        a, b, c = r.randint(2, 12), r.randint(2, 12), r.randint(2, 12)
        net = a - b + c
        if net != 0 and b != a:
            break
    fig = table_html(["순서", "방향", "거리"], [["1", "오른쪽", f"{a}cm"], ["2", "왼쪽", f"{b}cm"], ["3", "오른쪽", f"{c}cm"]])
    d = "오른쪽" if net > 0 else "왼쪽"
    return P(f"표와 같이 도형을 차례로 밀었습니다. 도형은 처음 위치에서 어느 쪽으로 몇 cm 움직였을까요?",
             f"{a}-{b}+{c}={net}" if net > 0 else f"{b}-{a}-{c}={-net}", f"{d}으로 {abs(net)}cm", "표 읽기(밀기)", fig)

# ---------- Part 9 막대그래프 ----------
def bar_data(r, n=4):
    step = r.choice([1, 2, 5, 10])
    while True:
        v = [step * r.randint(1, 9) for _ in range(n)]
        if len(set(v)) == n:
            return step, v


TOPICS = [("좋아하는 과일", ["사과", "포도", "딸기", "귤"], "명"),
          ("좋아하는 운동", ["축구", "야구", "수영", "농구"], "명"),
          ("반별 안경 쓴 학생", ["1반", "2반", "3반", "4반"], "명"),
          ("마을별 자전거 수", ["가 마을", "나 마을", "다 마을", "라 마을"], "대"),
          ("요일별 읽은 책 쪽수", ["월", "화", "수", "목"], "쪽")]


def g41_9_1(r):
    t, labs, u = r.choice(TOPICS); step, v = bar_data(r)
    i, j = v.index(max(v)), v.index(min(v))
    return P(f"{J(t,'을를')} 조사하여 막대그래프로 나타냈습니다. 가장 많은 것은 가장 적은 것보다 몇 {u} 더 많을까요?",
             f"{v[i]}-{v[j]}={v[i]-v[j]}", f"{v[i]-v[j]}{u}", "막대그래프 차", vbar(labs, v, step, u, t))


def g41_9_2(r):
    t, labs, u = r.choice(TOPICS); step, v = bar_data(r)
    return P(f"{J(t,'을를')} 조사하여 막대그래프로 나타냈습니다. 조사한 수는 모두 몇 {u}일까요?",
             "+".join(map(str, v)) + f"={sum(v)}", f"{sum(v)}{u}", "막대그래프 합", vbar(labs, v, step, u, t))


def g41_9_3(r):
    t, labs, u = r.choice(TOPICS)
    step = r.choice([1, 2, 5])
    while True:
        b = r.randint(1, 4); k = r.randint(2, 4)
        if b * k <= 9:
            break
    others = [x for x in range(1, 10) if x not in (b, b * k)]
    v = [b * step, b * k * step] + r.sample(others, 2)[:2]
    v = v[:2] + [x * step for x in v[2:]]
    order = r.sample(range(4), 4)
    vv = [0] * 4
    for pos, val in zip(order, v):
        vv[pos] = val
    ia, ib = order[1], order[0]
    return P(f"{J(t,'을를')} 조사하여 막대그래프로 나타냈습니다. {labs[ia]}의 수는 {labs[ib]}의 수의 몇 배일까요?",
             f"{vv[ia]}÷{vv[ib]}={k}", f"{k}배", "막대그래프 몇 배", vbar(labs, vv, step, u, t))


def g41_9_4(r):
    t, labs, u = r.choice(TOPICS); step, v = bar_data(r)
    i = r.randrange(4); tot = sum(v)
    others = [x for k, x in enumerate(v) if k != i]
    return P(f"{J(t,'을를')} 조사한 수는 모두 {tot}{u}입니다. 막대그래프에서 {labs[i]}의 막대가 지워졌습니다. {labs[i]}의 수는 몇 {u}일까요?",
             f"{tot}-" + "-".join(map(str, others)) + f"={v[i]}", f"{v[i]}{u}", "지워진 막대", vbar(labs, v, step, u, t, hide=i))


def g41_9_5(r):
    t, labs, u = r.choice(TOPICS); step, v = bar_data(r)
    i, j = r.sample(range(4), 2)
    if v[i] < v[j]:
        i, j = j, i
    return P(f"{J(t,'을를')} 조사하여 막대그래프로 나타냈습니다. 세로 눈금 한 칸은 몇 {u}이고, {J(labs[i],'은는')} {labs[j]}보다 몇 {u} 더 많을까요?",
             f"눈금 한 칸 {step}, {v[i]}-{v[j]}={v[i]-v[j]}", f"{step}{u}, {v[i]-v[j]}{u}", "눈금 읽기", vbar(labs, v, step, u, t))


# ---------- Part 10 규칙 찾기 ----------
ORD = ["", "첫째", "둘째", "셋째", "넷째", "다섯째", "여섯째", "일곱째", "여덟째", "아홉째", "열째"]


def g41_10_1(r):
    a, d, k = r.randint(100, 5000), r.choice([5, 10, 20, 25, 50, 100, 200, 1000]), r.randint(6, 10)
    if r.randint(0, 1):
        sq = [a + d * i for i in range(4)]
        return P(f"수 배열의 규칙을 찾아보세요. {', '.join(N(x) for x in sq)}, … 에서 {ORD[k]}에 올 수는 얼마일까요?",
                 f"{d}씩 커지는 규칙, {a}+{d}×{k-1}={a+d*(k-1)}", N(a + d * (k - 1)), "수 배열 규칙")
    a = a + d * k
    sq = [a - d * i for i in range(4)]
    return P(f"수 배열의 규칙을 찾아보세요. {', '.join(N(x) for x in sq)}, … 에서 {ORD[k]}에 올 수는 얼마일까요?",
             f"{d}씩 작아지는 규칙, {a}-{d}×{k-1}={a-d*(k-1)}", N(a - d * (k - 1)), "수 배열 규칙")


def g41_10_2(r):
    a, m = r.randint(1, 9), r.choice([2, 3, 10])
    sq = [a * m ** i for i in range(4)]
    k = r.randint(5, 6)
    res = a * m ** (k - 1)
    return P(f"{', '.join(N(x) for x in sq)}, … 와 같이 일정한 규칙으로 수를 늘어놓았습니다. {ORD[k]}에 올 수는 얼마일까요?",
             f"{m}씩 곱하는 규칙, {sq[-1]}×{m}" + (f"×{m}" if k == 6 else "") + f"={res}", N(res), "곱하는 규칙")


def g41_10_3(r):
    s0 = r.randint(101, 950); c, rw = r.choice([1, 2, 5, 10]), r.choice([10, 100, 1000])
    if c == rw:
        rw = 100
    R, C = 4, 4
    i, j = r.randrange(1, R), r.randrange(1, C)
    rows = [["", *[f"{s0 + c*x + rw*y}" for x in range(C)]] for y in range(R)]
    for y in range(R):
        rows[y][0] = f"{y+1}줄"
    rows[i][j + 1] = "★"
    val = s0 + c * j + rw * i
    fig = table_rows_html(rows)
    return P(f"수 배열표의 일부입니다. 오른쪽으로 {c}씩, 아래쪽으로 {rw}씩 커지는 규칙입니다. ★에 알맞은 수는 얼마일까요?",
             f"{s0}+{c}×{j}+{rw}×{i}={val}", N(val), "수 배열표", fig)


def g41_10_4(r):
    a, b, d = r.randint(1, 9) * 100, r.randint(1, 9) * 100, r.choice([10, 20, 30, 50])
    k = r.randint(5, 6)
    lines = [f"{a+d*i}+{b+d*i}={a+b+2*d*i}" for i in range(3)]
    A, B = a + d * (k - 1), b + d * (k - 1)
    return P(f"계산식 배열의 규칙을 찾아보세요. {' / '.join(lines)} / … {ORD[k]} 계산식을 쓰고 계산 결과를 구하세요.",
             f"{A}+{B}={A+B}", f"{A}+{B}={A+B}", "계산식 규칙")


def g41_10_5(r):
    a, d, k = r.randint(1, 5), r.randint(2, 5), r.randint(6, 10)
    obj = r.choice(["바둑돌", "성냥개비", "구슬"])
    seq = [a + d * i for i in range(4)]
    return P(f"{J(obj,'을를')} 규칙에 따라 놓았습니다. 첫째에 {seq[0]}개, 둘째에 {seq[1]}개, 셋째에 {seq[2]}개, 넷째에 {seq[3]}개를 놓았다면 {ORD[k]}에는 몇 개를 놓을까요?",
             f"{d}개씩 늘어남, {a}+{d}×{k-1}={a+d*(k-1)}", f"{a+d*(k-1)}개", "모양 배열 규칙")


def g41_10_6(r):
    days = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
    d0 = r.randint(1, 7); w = r.choice(days); k = r.randint(3, 4)
    res = d0 + 7 * (k - 1)
    return P(f"이번 달 첫째 {w}은 {d0}일입니다. 같은 달의 {ORD[k]} {w}은 며칠일까요?",
             f"같은 요일은 7일마다, {d0}+7×{k-1}={res}", f"{res}일", "달력 규칙")


def g41_10_7(r):
    h, m = r.randint(6, 9), r.choice([0, 10, 20, 30])
    g = r.choice([12, 15, 20, 25]); k = r.randint(5, 8)
    t = h * 60 + m + g * (k - 1)
    first = f"{h}시 {m}분" if m else f"{h}시"
    return P(f"버스 첫차가 오전 {first}에 출발하고, {g}분마다 한 대씩 출발합니다. {ORD[k]} 버스가 출발하는 시각은 몇 시 몇 분일까요?",
             f"{g}×{k-1}={g*(k-1)}(분), {first}+{g*(k-1)}분", f"오전 {t//60}시 {t%60}분" if t % 60 else f"오전 {t//60}시", "시각 규칙",
             table_rows_html([["순서", "첫째", "둘째", "셋째"], ["출발", first, f"{(h*60+m+g)//60}:{(h*60+m+g)%60:02d}", f"{(h*60+m+2*g)//60}:{(h*60+m+2*g)%60:02d}"]]))


UNITS = [
    ("큰 수 (만, 억, 조)", "네 자리씩 끊어 읽어요: 일, 만, 억, 조!", [g41_1_1, g41_1_2, g41_1_3, g41_1_4, g41_1_5]),
    ("큰 수 (뛰어 세기)", "어느 자리 숫자가 바뀌는지 보면 얼마씩 뛰었는지 알아요.", [g41_2_1, g41_2_2, g41_2_3, g41_2_4, g41_2_5, g41_2_6]),
    ("각도 (각도의 합과 차)", "직각은 90°, 직선은 180°, 한 바퀴는 360°", [g41_3_1, g41_3_2, g41_3_3, g41_3_4, g41_3_5, g41_3_6]),
    ("각도 (삼각형·사각형의 각)", "삼각형 세 각의 합 180°, 사각형 네 각의 합 360°", [g41_4_1, g41_4_2, g41_4_3, g41_4_4, g41_4_5, g41_4_6]),
    ("곱셈과 나눗셈 (세 자리 수×두 자리 수)", "곱하는 수를 몇십과 몇으로 나누어 곱한 뒤 더해요.", [g41_5_1, g41_5_2, g41_5_3, g41_5_4, g41_5_5, g41_5_6]),
    ("곱셈과 나눗셈 (÷두 자리 수)", "나누는 수를 몇십으로 어림해서 몫을 찾아요.", [g41_6_1, g41_6_2, g41_6_3, g41_6_4, g41_6_5]),
    ("곱셈과 나눗셈 (나눗셈 활용)", "'모두 담으려면' 몫+1, '최대 몇 개'는 몫만!", [g41_7_1, g41_7_2, g41_7_3, g41_7_4, g41_7_5, g41_7_6]),
    ("평면도형의 이동", "밀면 위치만, 뒤집으면 방향이, 돌리면 위쪽이 바뀌어요.", [g41_8_1, g41_8_2, g41_8_3, g41_8_4, g41_8_5, g41_8_6, g41_8_7]),
    ("막대그래프", "세로 눈금 한 칸이 얼마인지 먼저 확인해요.", [g41_9_1, g41_9_2, g41_9_3, g41_9_4, g41_9_5]),
    ("규칙 찾기", "얼마씩 커지는지(작아지는지) 먼저 찾아봐요.", [g41_10_1, g41_10_2, g41_10_3, g41_10_4, g41_10_5, g41_10_6, g41_10_7]),
]
