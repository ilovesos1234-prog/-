# 중등 문장제 템플릿
from common import *

CITIES = ["철원", "대관령", "서울", "춘천", "평창", "대구", "파주", "홍천"]


def lin(a, b, v="x"):
    """ax+b 표기"""
    if a == 1:
        s = v
    elif a == -1:
        s = "-" + v
    else:
        s = f"{D(a)}{v}"
    if b > 0:
        s += f"+{D(b)}"
    elif b < 0:
        s += f"-{D(-b)}"
    return s


# ---------- Part 1 정수와 유리수 ----------
def m1_1(r):
    a, b = r.randint(1, 12), r.randint(1, 14)
    return P(f"어느 겨울날 {r.choice(CITIES)}의 최고 기온은 {a}℃, 최저 기온은 -{b}℃였습니다. 이날의 일교차(최고 기온 - 최저 기온)는 몇 ℃일까요?",
             f"({a})-(-{b})={a+b}", f"{a+b}℃", "정수의 뺄셈")


def m1_2(r):
    a, h, d = r.randint(3, 15), r.randint(2, 6), r.randint(2, 5)
    v = -a + h * d
    return P(f"오전 6시 기온이 -{a}℃였습니다. 이후 1시간에 {d}℃씩 {h}시간 동안 기온이 올라갔다면, 이때의 기온은 몇 ℃일까요?",
             f"(-{a})+{d}×{h}={v}", f"{v}℃", "정수의 덧셈")


def m1_3(r):
    a, b = r.randint(5, 60), r.randint(5, 40)
    return P(f"해수면을 0m로 할 때, 갈매기는 해수면 위 {a}m에, 잠수부는 해수면 아래 {b}m에 있습니다. 갈매기는 잠수부보다 몇 m 더 높이 있을까요?",
             f"(+{a})-(-{b})={a+b}", f"{a+b}m", "정수의 뺄셈")


def m1_4(r):
    p, q = r.randint(2, 5), r.randint(1, 4); k = r.randint(10, 20); c = r.randint(3, k - 2)
    v = c * p - (k - c) * q
    return P(f"퀴즈에서 맞히면 +{p}점, 틀리면 -{q}점입니다. {J(nm(r),'은는')} {k}문제 중 {c}문제를 맞히고 나머지는 틀렸습니다. 점수는 몇 점일까요? (처음 0점)",
             f"(+{p})×{c}+(-{q})×{k-c}={v}", f"{v}점", "정수의 곱셈")


def m1_5(r):
    while True:
        t = [r.randint(-8, 6) for _ in range(4)]
        if sum(t) % 4 == 0 and any(x < 0 for x in t) and len(set(t)) > 2:
            break
    days = ["월", "화", "수", "목"]
    return P("어느 도시의 요일별 최저 기온을 표로 나타냈습니다. 4일 동안 최저 기온의 평균은 몇 ℃일까요?",
             f"{{{'+'.join(S(x) for x in t)}}}÷4={sum(t)//4}", f"{sum(t)//4}℃", "정수 평균(표)",
             table_rows_html([["요일"] + days, ["기온(℃)"] + [str(x) for x in t]]))


def m1_6(r):
    s = r.randrange(10000, 50001, 5000); a, b, c = r.randrange(3000, 20001, 1000), r.randrange(5000, 30001, 1000), r.randrange(2000, 15001, 1000)
    v = s + a - b + c
    return P(f"통장에 {N(s)}원이 있었습니다. 1월에 +{N(a)}원, 2월에 -{N(b)}원, 3월에 +{N(c)}원의 변화가 있었습니다. 3월 말 통장에 남은 돈은 얼마일까요?",
             f"{s}+{a}+(-{b})+{c}={v}", f"{N(v)}원", "정수의 덧셈")


# ---------- Part 2 문자와 식 ----------
def m2_1(r):
    a, b, k = r.randrange(500, 2001, 100), r.randrange(800, 2001, 100), r.randint(2, 6)
    return P(f"한 개에 {N(a)}원인 빵 x개와 {N(b)}원짜리 우유 1개를 샀습니다. 전체 가격을 x를 사용한 식으로 나타내고, x={k}일 때의 값을 구하세요.",
             f"({a}x+{b})원 → {a}×{k}+{b}", f"({a}x+{b})원, {N(a*k+b)}원", "식으로 나타내기")


def m2_2(r):
    a, k = r.randrange(800, 2001, 100), r.randint(2, 5); T = 10000
    return P(f"{N(T)}원을 내고 한 권에 {N(a)}원인 공책 x권을 샀을 때의 거스름돈을 x를 사용한 식으로 나타내고, x={k}일 때의 값을 구하세요.",
             f"({T}-{a}x)원 → {T}-{a}×{k}", f"({T}-{a}x)원, {N(T-a*k)}원", "식으로 나타내기")


def m2_3(r):
    a, k = r.randint(3, 12), r.randint(4, 15)
    return P(f"가로가 x cm, 세로가 {a}cm인 직사각형의 둘레를 x를 사용한 식으로 나타내고, x={k}일 때의 값을 구하세요.",
             f"2(x+{a})=2x+{2*a}", f"(2x+{2*a})cm, {2*k+2*a}cm", "식으로 나타내기")


def m2_4(r):
    a, b, k = r.randint(40, 90), r.randint(2, 9), r.randint(2, 5)
    return P(f"시속 {a}km로 x시간 동안 자동차를 타고 간 후, {b}km를 더 걸어갔습니다. 이동한 전체 거리를 x의 식으로 나타내고, x={k}일 때 값을 구하세요.",
             f"({a}x+{b})km", f"({a}x+{b})km, {a*k+b}km", "식으로 나타내기")


def m2_5(r):
    rt = r.choice([10, 20, 25, 30, 40]); k = r.randrange(10000, 50001, 2000)
    c = Decimal(100 - rt) / 100
    return P(f"정가가 x원인 옷을 {rt}% 할인한 가격을 x를 사용한 식으로 나타내고, x={N(k)}일 때의 값을 구하세요.",
             f"x-x×{rt}/100={D(c)}x", f"{D(c)}x원, {N(int(c*k))}원", "식으로 나타내기")


def m2_6(r):
    a = r.randint(3, 9); k = r.randint(a + 2, 30)
    return P(f"남학생이 x명이고, 여학생은 남학생보다 {a}명 적습니다. 전체 학생 수를 x의 식으로 나타내고, x={k}일 때의 값을 구하세요.",
             f"x+(x-{a})=2x-{a}", f"(2x-{a})명, {2*k-a}명", "식으로 나타내기")


# ---------- Part 3 일차방정식 활용 (수, 나이, 개수) ----------
def m3_1(r):
    x = r.randint(8, 60); s = 3 * x + 3
    return P(f"연속하는 세 자연수의 합이 {s}입니다. 세 자연수 중 가장 작은 수를 구하세요.",
             f"x+(x+1)+(x+2)={s}, 3x+3={s}", f"{x}", "연속하는 수")


def m3_2(r):
    while True:
        s, m = r.randint(5, 14), r.randint(32, 46)
        x = m - 2 * s
        if 1 <= x <= 20:
            break
    return P(f"현재 엄마의 나이는 {m}살, 아들의 나이는 {s}살입니다. 몇 년 후에 엄마의 나이가 아들 나이의 2배가 될까요?",
             f"{m}+x=2({s}+x)", f"{x}년 후", "나이")


def m3_3(r):
    a, b = r.randrange(800, 1501, 100), r.randrange(1600, 3001, 100)
    n = r.randint(6, 15); x = r.randint(1, n - 1); T = a * x + b * (n - x)
    return P(f"한 개에 {N(a)}원인 사과와 {N(b)}원인 배를 합하여 {n}개 사고 {N(T)}원을 냈습니다. 사과는 몇 개 샀을까요?",
             f"{a}x+{b}({n}-x)={T}", f"{x}개", "개수와 가격")


def m3_4(r):
    while True:
        x, a, c, b = r.randint(2, 15), r.randint(3, 7), r.randint(1, 2), r.randint(1, 12)
        d = (a - c) * x - b
        if d > 0:
            break
    cx = "x" if c == 1 else f"{c}x"
    return P(f"어떤 수의 {a}배에서 {J(b,'을를')} 뺀 수는 어떤 수의 {c}배에 {J(d,'을를')} 더한 수와 같습니다. 어떤 수를 구하세요.",
             f"{a}x-{b}={cx}+{d}", f"{x}", "어떤 수")


def m3_5(r):
    while True:
        a = r.randint(3, 6); b = a + r.randint(1, 3); x = r.randint(6, 20); r1 = r.randint(2, 12); r2 = (b - a) * x - r1
        if r2 > 0:
            break
    return P(f"학생들에게 사탕을 {a}개씩 나누어 주면 {r1}개가 남고, {b}개씩 나누어 주면 {r2}개가 부족합니다. 학생은 몇 명일까요?",
             f"{a}x+{r1}={b}x-{r2}", f"{x}명", "과부족")


def m3_6(r):
    x = r.randrange(5, 60, 2); s = 2 * x + 2
    return P(f"연속하는 두 홀수의 합이 {s}입니다. 두 홀수 중 큰 수를 구하세요.",
             f"x+(x+2)={s}", f"{x+2}", "연속하는 수")


# ---------- Part 4 일차방정식 활용 (속력, 이익) ----------
def hm(t):
    t = Fraction(t)
    h = int(t); m = (t - h) * 60
    if m == 0:
        return f"{h}시간"
    return f"{h}시간 {int(m)}분" if h else f"{int(m)}분"


def m4_1(r):
    a, b = r.choice([(2, 3), (3, 4), (3, 6), (4, 6), (2, 4), (4, 5), (3, 5)])
    d = (a * b // gcd(a, b)) * r.randint(1, 2)
    t = Fraction(d, a) + Fraction(d, b)
    return P(f"등산을 할 때 올라갈 때는 시속 {a}km, 내려올 때는 같은 길을 시속 {b}km로 걸었더니 모두 {hm(t)}이 걸렸습니다. 올라간 거리는 몇 km일까요?",
             f"x/{a}+x/{b}={Fp(t)}", f"{d}km", "거리·속력·시간")


def m4_2(r):
    while True:
        a, b, k = r.choice([50, 60, 70, 80]), r.choice([100, 120, 150, 180, 200]), r.randint(5, 20)
        if (a * k) % (b - a) == 0 and b > a:
            break
    x = a * k // (b - a)
    return P(f"동생이 집에서 분속 {a}m로 출발한 지 {k}분 후에 형이 같은 길을 분속 {b}m로 따라갔습니다. 형은 출발한 지 몇 분 후에 동생을 만날까요?",
             f"{a}({k}+x)={b}x", f"{x}분 후", "따라잡기")


def m4_3(r):
    a, b, x = r.choice([50, 60, 70, 80]), r.choice([60, 70, 80, 90, 100]), r.randint(5, 25)
    D_ = (a + b) * x
    return P(f"{N(D_)}m 떨어진 두 지점에서 {J(nm(r),'은는')} 분속 {a}m, 친구는 분속 {b}m로 서로를 향해 동시에 출발했습니다. 두 사람은 몇 분 후에 만날까요?",
             f"{a}x+{b}x={D_}", f"{x}분 후", "마주 보고 걷기")


def m4_4(r):
    while True:
        a = r.choice([20, 25, 30, 40, 50]); x = r.randrange(2000, 20001, 1000)
        mk = x * a // 100; b = r.randrange(500, mk, 500) if mk > 1000 else 0
        if x * a % 100 == 0 and 0 < b < mk:
            break
    c = mk - b
    return P(f"어떤 물건의 원가에 {a}%의 이익을 붙여 정가를 정했습니다. 정가에서 {N(b)}원을 할인하여 팔았더니 {N(c)}원의 이익이 생겼습니다. 이 물건의 원가는?",
             f"(1+{a}/100)x-{b}-x={c}", f"{N(x)}원", "원가와 이익")


def m4_5(r):
    v, t = r.choice([20, 25, 30, 40]), r.randint(15, 40); L = r.randint(100, 300); T = v * t - L
    return P(f"초속 {v}m로 달리는 기차가 길이 {N(T)}m인 터널을 완전히 통과하는 데 {t}초가 걸렸습니다. 기차의 길이는 몇 m일까요?",
             f"{T}+x={v}×{t}", f"{L}m", "기차와 터널")


# ---------- Part 5 정비례와 반비례 ----------
def m5_1(r):
    a, k = r.randint(2, 9), r.randint(5, 20)
    return P(f"빈 물통에 1분마다 {a}L씩 물을 넣습니다. x분 동안 넣은 물의 양을 y L라 할 때, x와 y 사이의 관계식을 쓰고 {k}분 동안 넣은 물의 양을 구하세요.",
             f"y={a}x, y={a}×{k}", f"y={a}x, {a*k}L", "정비례")


def m5_2(r):
    while True:
        a, b, c = r.randint(2, 8), r.randint(4, 15), r.randint(2, 12)
        if (a * b) % c == 0 and c != a:
            break
    return P(f"어떤 일을 {a}명이 함께 하면 {b}일이 걸립니다. 같은 빠르기로 {c}명이 함께 하면 며칠이 걸릴까요?",
             f"xy={a*b}, y={a*b}÷{c}", f"{a*b//c}일", "반비례")


def m5_3(r):
    while True:
        a, b, c = r.choice([12, 15, 18, 20, 24, 30, 36]), r.randint(2, 10), r.choice([8, 9, 10, 12, 15, 18, 20, 24, 40, 45])
        if (a * b) % c == 0 and a != c:
            break
    return P(f"서로 맞물려 돌아가는 두 톱니바퀴 A, B가 있습니다. 톱니 수가 {a}개인 A가 {b}바퀴 도는 동안, 톱니 수가 {c}개인 B는 몇 바퀴 돌까요?",
             f"{a}×{b}={c}×x", f"{a*b//c}바퀴", "반비례(톱니바퀴)")


def m5_4(r):
    a = r.randint(2, 9); k = r.randint(6, 15)
    return P(f"표는 x와 y가 정비례 관계일 때를 나타낸 것입니다. 관계식을 구하고, x={k}일 때 y의 값을 구하세요.",
             f"y=ax에 x=1, y={a} 대입 → a={a}", f"y={a}x, y={a*k}", "정비례(표)",
             table_rows_html([["x", 1, 2, 3, 4], ["y", a, 2 * a, 3 * a, 4 * a]]))


def m5_5(r):
    V = r.choice([60, 72, 120, 180, 240]); k = r.choice([d for d in range(2, 30) if V % d == 0 and d not in (1, V)])
    return P(f"{V}L 들이 물탱크에 1분에 x L씩 물을 넣어 가득 채우는 데 y분이 걸립니다. 관계식을 쓰고, 1분에 {k}L씩 넣으면 몇 분이 걸리는지 구하세요.",
             f"xy={V}, y={V}÷{k}", f"y={V}/x, {V//k}분", "반비례")


def m5_6(r):
    w, m, k = r.randint(15, 60), r.randint(2, 4), r.randint(5, 12)
    a = w
    return P(f"철사 {m}m의 무게가 {a*m}g입니다. 철사의 무게는 길이에 정비례할 때, 같은 철사 {k}m의 무게는 몇 g일까요?",
             f"1m당 {a*m}÷{m}={a}(g), y={a}x", f"{a*k}g", "정비례")


# ---------- Part 6 연립방정식 활용 1 ----------
def m6_1(r):
    x, y = r.randint(3, 20), r.randint(3, 20)
    return P(f"닭과 토끼가 모두 {x+y}마리 있고, 다리 수의 합은 {2*x+4*y}개입니다. 닭과 토끼는 각각 몇 마리일까요?",
             f"x+y={x+y}, 2x+4y={2*x+4*y}", f"닭 {x}마리, 토끼 {y}마리", "개수(다리 수)")


def m6_2(r):
    a, b = r.randrange(5000, 12001, 1000), r.randrange(2000, 4001, 500); x, y = r.randint(2, 8), r.randint(2, 10)
    T = a * x + b * y
    return P(f"놀이공원 입장료가 어른은 {N(a)}원, 어린이는 {N(b)}원입니다. {x+y}명이 입장하여 {N(T)}원을 냈다면 어른과 어린이는 각각 몇 명일까요?",
             f"x+y={x+y}, {a}x+{b}y={T}", f"어른 {x}명, 어린이 {y}명", "개수와 가격")


def m6_3(r):
    x, y = r.randint(4, 15), r.randint(2, 9)
    return P(f"농구 경기에서 한 선수가 2점슛과 3점슛을 합하여 {x+y}골을 넣어 {2*x+3*y}점을 얻었습니다. 2점슛과 3점슛은 각각 몇 골일까요?",
             f"x+y={x+y}, 2x+3y={2*x+3*y}", f"2점슛 {x}골, 3점슛 {y}골", "점수")


def m6_4(r):
    x, y = r.randint(20, 80), r.randint(5, 40)
    if x < y:
        x, y = y, x
    if x == y:
        x += 3
    return P(f"두 수의 합은 {x+y}이고, 큰 수에서 작은 수를 빼면 {x-y}입니다. 두 수를 구하세요.",
             f"x+y={x+y}, x-y={x-y}", f"{x}, {y}", "두 수")


def m6_5(r):
    x, y = r.randrange(500, 1501, 100), r.randrange(800, 2501, 100)
    a, b, c, d = 2, 3, 3, 1
    return P(f"사과 2개와 배 3개의 값은 {N(2*x+3*y)}원, 사과 3개와 배 1개의 값은 {N(3*x+y)}원입니다. 사과 1개와 배 1개의 값을 각각 구하세요.",
             f"2x+3y={2*x+3*y}, 3x+y={3*x+y}", f"사과 {N(x)}원, 배 {N(y)}원", "가격")


def m6_6(r):
    x, y = r.randint(3, 20), r.randint(2, 12)
    return P(f"저금통에 100원짜리와 500원짜리 동전이 모두 {x+y}개 있고, 금액은 {N(100*x+500*y)}원입니다. 각 동전은 몇 개일까요?",
             f"x+y={x+y}, 100x+500y={100*x+500*y}", f"100원 {x}개, 500원 {y}개", "동전")


# ---------- Part 7 연립방정식 활용 2 ----------
def m7_1(r):
    a = r.randint(1, 7); b = r.randint(a + 1, 9)
    return P(f"두 자리 자연수가 있습니다. 각 자리 숫자의 합은 {a+b}이고, 십의 자리와 일의 자리 숫자를 바꾼 수는 처음 수보다 {9*(b-a)}만큼 큽니다. 처음 수를 구하세요.",
             f"x+y={a+b}, (10y+x)-(10x+y)={9*(b-a)}", f"{10*a+b}", "자릿수")


def m7_2(r):
    a, b = r.choice([(3, 6), (4, 8), (4, 6), (3, 9), (2, 6), (4, 10)])
    while True:
        t1, t2 = r.choice([1, 2]), r.choice([Fraction(1, 2), 1, Fraction(3, 2)])
        x, y = a * t1, b * t2
        if Fraction(y).denominator == 1:
            y = int(y); break
    return P(f"{N(x+y) if isinstance(x+y,int) else Fp(x+y)}km 거리를 처음에는 시속 {a}km로 걷다가 도중에 시속 {b}km로 뛰었더니 모두 {hm(t1+t2)}이 걸렸습니다. 걸은 거리는 몇 km일까요?",
             f"x+y={Fp(x+y)}, x/{a}+y/{b}={Fp(Fraction(t1)+t2)}", f"{Fp(x)}km", "거리·속력·시간")


def m7_3(r):
    while True:
        a, b = r.randint(3, 8), r.randint(10, 16); x, y = r.randrange(100, 501, 100), r.randrange(100, 501, 100)
        if (a * x + b * y) % (x + y) == 0:
            break
    c = (a * x + b * y) // (x + y)
    return P(f"{a}%의 소금물과 {b}%의 소금물을 섞어서 {c}%의 소금물 {x+y}g을 만들었습니다. {a}%의 소금물은 몇 g 섞었을까요?",
             f"x+y={x+y}, {a}/100·x+{b}/100·y={c}/100×{x+y}", f"{x}g", "농도")


def m7_4(r):
    while True:
        p, q = r.choice([5, 10, 20]), r.choice([5, 10, 20])
        x, y = r.randrange(100, 401, 20), r.randrange(100, 401, 20)
        if (x * p) % 100 == 0 and (y * q) % 100 == 0 and x * p != y * q:
            break
    d = x * p // 100 - y * q // 100
    ch = f"{d}명 늘었습니다" if d > 0 else f"{-d}명 줄었습니다"
    return P(f"작년 학생은 {x+y}명이었습니다. 올해는 작년보다 남학생이 {p}% 늘고, 여학생이 {q}% 줄어서 전체가 {ch}. 작년 남학생 수를 구하세요.",
             f"x+y={x+y}, {p}/100·x-{q}/100·y={d}", f"{x}명", "증가와 감소")


def m7_5(r):
    while True:
        y, c, a = r.randint(8, 20), r.randint(1, 3), r.randint(3, 5); b = a + r.randint(1, 3)
        rr = b * (y - c) - a * y
        if rr > 0:
            break
    x = a * y + rr
    return P(f"긴 의자에 {a}명씩 앉으면 {rr}명이 앉지 못하고, {b}명씩 앉으면 의자 {c}개가 남습니다(마지막 의자는 꽉 참). 학생 수를 구하세요.",
             f"x={a}y+{rr}, x={b}(y-{c})", f"{x}명", "과부족")


def m7_6(r):
    x, y = r.randrange(300, 1001, 100), r.randrange(200, 801, 100)
    return P(f"연필 3자루와 지우개 2개의 값은 {N(3*x+2*y)}원이고, 연필 1자루는 지우개 1개보다 {N(x-y) if x>y else N(y-x)}원 {'비쌉니다' if x>y else '쌉니다'}. 연필 1자루의 값은?" if x != y else
             f"연필 3자루와 지우개 2개의 값은 {N(3*x+2*y)}원이고, 연필과 지우개의 값은 같습니다. 연필 1자루의 값은?",
             f"3x+2y={3*x+2*y}, x-y={x-y}", f"{N(x)}원", "가격")


# ---------- Part 8 일차부등식 활용 ----------
def m8_1(r):
    a, c = r.randrange(800, 2001, 100), r.randrange(1000, 3001, 500); T = r.randrange(10000, 30001, 1000)
    n = (T - c) // a
    return P(f"한 개에 {N(a)}원인 초콜릿을 사서 {N(c)}원짜리 상자에 담으려고 합니다. 전체 가격이 {N(T)}원 이하가 되게 하려면 초콜릿을 최대 몇 개 살 수 있을까요?",
             f"{a}x+{c}≤{T}", f"{n}개", "최대 개수")


def m8_2(r):
    while True:
        base, b, c = r.randrange(5000, 15001, 1000), r.randint(5, 20) * 10, r.randint(25, 50) * 10
        if c > b:
            break
    x = base // (c - b) + 1
    return P(f"휴대폰 요금제 A는 기본요금 {N(base)}원에 1분당 {b}원, 요금제 B는 기본요금 없이 1분당 {c}원입니다. 한 달에 몇 분 이상 통화해야 A가 더 저렴할까요? (자연수)",
             f"{base}+{b}x<{c}x", f"{x}분", "요금 비교")


def m8_3(r):
    while True:
        s = [r.randint(60, 95) for _ in range(3)]; m = r.choice([80, 85, 90])
        need = 4 * m - sum(s)
        if 50 < need <= 100:
            break
    return P(f"{J(nm(r),'은는')} 세 번의 수학 시험에서 {s[0]}점, {s[1]}점, {s[2]}점을 받았습니다. 네 번의 평균이 {m}점 이상이 되려면 네 번째 시험에서 몇 점 이상 받아야 할까요?",
             f"({s[0]}+{s[1]}+{s[2]}+x)/4≥{m}", f"{need}점", "평균")


def m8_4(r):
    W, w, b = r.choice([500, 600, 700, 800]), r.randint(55, 80), r.randint(15, 30)
    n = (W - w) // b
    return P(f"최대 {W}kg까지 실을 수 있는 엘리베이터에 몸무게 {w}kg인 사람이 한 개에 {b}kg인 상자를 싣고 타려고 합니다. 상자는 최대 몇 개 실을 수 있을까요?",
             f"{w}+{b}x≤{W}", f"{n}개", "최대 개수")


def m8_5(r):
    Nn, p, a = r.choice([20, 30, 40]), r.choice([10, 20, 25]), r.randrange(3000, 10001, 1000)
    lim = Nn * (100 - p)
    x = lim // 100 + 1
    return P(f"미술관 입장료는 1인 {N(a)}원이고, {Nn}명 이상 단체는 입장료의 {p}%를 할인해 줍니다. {Nn}명 미만인 단체가 몇 명 이상이면 {Nn}명 단체 표를 사는 것이 유리할까요?",
             f"{a}x>{a}×(1-{p}/100)×{Nn}", f"{x}명", "단체 입장료")


def m8_6(r):
    a, P_ = r.randint(2, 8), r.randrange(40, 101, 4)
    x = (P_ - 2 * a) // 4
    return P(f"가로의 길이가 세로의 길이보다 {a}cm 긴 직사각형의 둘레가 {P_}cm 이하가 되게 하려고 합니다. 세로의 길이는 최대 몇 cm일까요? (자연수)",
             f"2{{x+(x+{a})}}≤{P_}", f"{x}cm", "도형")


# ---------- Part 9 일차함수 활용 ----------
def m9_1(r):
    a, b, k = r.randint(10, 25), r.randint(3, 8), r.randint(5, 10)
    return P(f"표는 물을 데울 때 시간 x분과 물의 온도 y℃를 나타낸 것입니다. y를 x의 식으로 나타내고, {k}분 후 물의 온도를 구하세요.",
             f"y={b}x+{a}", f"y={b}x+{a}, {a+b*k}℃", "일차함수(표)",
             table_rows_html([["x(분)", 0, 1, 2, 3], ["y(℃)", a, a + b, a + 2 * b, a + 3 * b]]))


def m9_2(r):
    b = r.randint(1, 3); L = b * r.randint(10, 30)
    return P(f"길이가 {L}cm인 양초에 불을 붙이면 1분에 {b}cm씩 짧아집니다. x분 후 남은 양초의 길이를 y cm라 할 때, 식을 쓰고 양초가 다 타는 데 걸리는 시간을 구하세요.",
             f"y={L}-{b}x, 0={L}-{b}x", f"y=-{b}x+{L}, {L//b}분", "일차함수")


def m9_3(r):
    a, k = r.randint(10, 25), r.randrange(10, 101, 10)
    return P(f"길이가 {a}cm인 용수철에 무게가 10g인 추를 달 때마다 2cm씩 늘어납니다. x g인 추를 달 때 용수철 길이 y cm를 x의 식으로 나타내고, {k}g일 때 길이를 구하세요.",
             f"y=0.2x+{a}", f"y=0.2x+{a}, {D(Decimal('0.2')*k+a)}cm", "일차함수")


def m9_4(r):
    b = r.randint(3, 8); V = b * r.randint(20, 50); c = b * r.randint(2, V // b - 2)
    return P(f"물 {V}L가 든 물탱크에서 1분에 {b}L씩 물이 빠져나갑니다. 물이 {c}L 남는 것은 몇 분 후일까요?",
             f"y={V}-{b}x, {c}={V}-{b}x", f"{(V-c)//b}분 후", "일차함수")


def m9_5(r):
    a, k = r.randint(10, 25), r.randint(2, 5)
    return P(f"지면의 기온이 {a}℃이고, 높이가 1km 높아질 때마다 기온이 6℃씩 내려갑니다. 지면에서 높이가 {k}km인 곳의 기온은 몇 ℃일까요?",
             f"y={a}-6x, y={a}-6×{k}", f"{a-6*k}℃", "일차함수")


def m9_6(r):
    a, b, k = r.randrange(10, 31, 5) * 2, r.choice([2, 4, 5]), r.randint(5, 9)
    xs = [0, 2, 4, 6]
    ys = [a + b * x for x in xs]
    return P(f"그래프는 수조에 물을 넣기 시작한 지 x분 후의 물의 높이 y cm를 나타낸 것입니다. {k}분 후 물의 높이는 몇 cm일까요?",
             f"y={b}x+{a}", f"{a+b*k}cm", "일차함수(그래프)", line_svg(xs, ys, "x(분)", "y(cm)"))


# ---------- Part 10 경우의 수와 확률 ----------
def m10_1(r):
    a, b = r.randint(3, 6), r.randint(2, 5)
    return P(f"티셔츠 {a}종류와 바지 {b}종류가 있습니다. 티셔츠와 바지를 하나씩 골라 입는 방법은 모두 몇 가지일까요?",
             f"{a}×{b}={a*b}", f"{a*b}가지", "곱의 법칙")


def m10_2(r):
    a, b, c = r.randint(2, 4), r.randint(2, 4), r.randint(1, 3)
    return P(f"집에서 도서관까지 가는 길은 {a}가지, 도서관에서 학교까지 가는 길은 {b}가지, 집에서 학교로 바로 가는 길은 {c}가지입니다. 집에서 학교까지 가는 방법은?",
             f"{a}×{b}+{c}={a*b+c}", f"{a*b+c}가지", "합과 곱의 법칙")


def m10_3(r):
    n = r.randint(3, 6)
    return P(f"학생 {n}명을 한 줄로 세우는 방법은 모두 몇 가지일까요?",
             "×".join(str(i) for i in range(n, 0, -1)) + f"={factorial(n)}", f"{factorial(n)}가지", "한 줄로 세우기")


def m10_4(r):
    n = r.randint(4, 9)
    return P(f"후보 {n}명 중에서 회장 1명, 부회장 1명을 뽑는 방법은 모두 몇 가지일까요?",
             f"{n}×{n-1}={n*(n-1)}", f"{n*(n-1)}가지", "대표 뽑기(자격 다름)")


def m10_5(r):
    n = r.randint(4, 10)
    return P(f"후보 {n}명 중에서 대표 2명을 뽑는 방법은 모두 몇 가지일까요?",
             f"{n}×{n-1}÷2={n*(n-1)//2}", f"{n*(n-1)//2}가지", "대표 뽑기(자격 같음)")


def m10_6(r):
    k = r.randint(3, 11)
    c = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == k)
    return P(f"서로 다른 두 주사위를 동시에 던질 때, 나오는 눈의 수의 합이 {k}일 확률을 구하세요.",
             f"(경우의 수 {c})/36", F(Fraction(c, 36), mixed=False), "확률(주사위)")


def m10_7(r):
    a, b = r.randint(2, 8), r.randint(2, 8)
    return P(f"주머니에 빨간 공 {a}개, 파란 공 {b}개가 들어 있습니다. 공 1개를 꺼낼 때 빨간 공이 나올 확률을 구하세요.",
             f"{a}/{a+b}", F(Fraction(a, a + b), mixed=False), "확률(공 꺼내기)")


def m10_8(r):
    n = r.randint(4, 9)
    return P(f"1부터 {n}까지의 숫자가 적힌 카드 {n}장 중 2장을 뽑아 두 자리 자연수를 만들 때, 만들 수 있는 수는 모두 몇 개일까요?",
             f"{n}×{n-1}={n*(n-1)}", f"{n*(n-1)}개", "자연수 만들기")


UNITS = [
    ("정수와 유리수", "기온·높이는 +, -로! 빼기는 부호를 바꿔 더하기로 바꿔요.", [m1_1, m1_2, m1_3, m1_4, m1_5, m1_6]),
    ("문자와 식", "숫자 자리에 x를 넣어 식을 만들고, x 대신 수를 넣어 계산!", [m2_1, m2_2, m2_3, m2_4, m2_5, m2_6]),
    ("일차방정식 활용 ①", "구하는 것을 x로! → 같은 양 찾기 → 방정식 → 답 확인", [m3_1, m3_2, m3_3, m3_4, m3_5, m3_6]),
    ("일차방정식 활용 ②", "거리 = 속력 × 시간, 시간 = 거리 ÷ 속력", [m4_1, m4_2, m4_3, m4_4, m4_5]),
    ("정비례와 반비례", "정비례 y=ax (같이 늘어나요), 반비례 xy=a (하나가 늘면 하나는 줄어요)", [m5_1, m5_2, m5_3, m5_4, m5_5, m5_6]),
    ("연립방정식 활용 ①", "모르는 것이 2개면 x, y! 식도 2개 세우기", [m6_1, m6_2, m6_3, m6_4, m6_5, m6_6]),
    ("연립방정식 활용 ②", "두 자리 수 = 10×(십의 자리)+(일의 자리), 소금 양 = 농도/100×소금물 양", [m7_1, m7_2, m7_3, m7_4, m7_5, m7_6]),
    ("일차부등식 활용", "'이하'는 ≤, '이상'은 ≥, '초과'는 >, '미만'은 <", [m8_1, m8_2, m8_3, m8_4, m8_5, m8_6]),
    ("일차함수 활용", "처음 값이 y절편, 1만큼 변할 때 바뀌는 양이 기울기!", [m9_1, m9_2, m9_3, m9_4, m9_5, m9_6]),
    ("경우의 수와 확률", "'동시에(그리고)'는 곱하기, '또는'은 더하기", [m10_1, m10_2, m10_3, m10_4, m10_5, m10_6, m10_7, m10_8]),
]
