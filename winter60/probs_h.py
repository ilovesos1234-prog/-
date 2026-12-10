# 고등 문장제 템플릿 (고1~고2 기초)
from common import *


# ---------- Part 1 이차방정식 활용 ----------
def h1_1(r):
    n = r.randint(6, 30)
    return P(f"연속하는 두 자연수의 곱이 {n*(n+1)}입니다. 두 자연수 중 작은 수를 구하세요.",
             f"x(x+1)={n*(n+1)}", f"{n}", "연속하는 수")


def h1_2(r):
    while True:
        a, b = r.randint(5, 20), r.randint(3, 15)
        if a > b:
            break
    return P(f"둘레가 {2*(a+b)}m이고 넓이가 {a*b}m²인 직사각형 모양의 땅이 있습니다. 가로가 세로보다 길 때, 가로의 길이는 몇 m일까요?",
             f"x({a+b}-x)={a*b}", f"{a}m", "도형의 넓이")


def h1_3(r):
    while True:
        a, b, x = r.randint(12, 30), r.randint(10, 25), r.randint(1, 4)
        S = (a - x) * (b - x)
        # 다른 근 a+b-x 가 너무 커서 무의미한지 확인
        if a + b - x > max(a, b):
            break
    return P(f"가로 {a}m, 세로 {b}m인 직사각형 땅에 폭이 일정한 길을 가로, 세로로 하나씩 내었더니 길을 뺀 땅의 넓이가 {S}m²가 되었습니다. 길의 폭은 몇 m일까요?",
             f"({a}-x)({b}-x)={S}", f"{x}m", "도형의 넓이(길)")


def h1_4(r):
    t1 = r.randint(1, 3); t2 = t1 + r.randint(1, 4)
    v, H = 5 * (t1 + t2), 5 * t1 * t2
    return P(f"지면에서 초속 {v}m로 똑바로 위로 던진 공의 t초 후 높이는 ({v}t-5t²)m입니다. 공의 높이가 처음으로 {H}m가 되는 것은 몇 초 후일까요?",
             f"{v}t-5t²={H} → t²-{t1+t2}t+{t1*t2}=0", f"{t1}초 후", "물체의 높이")


def h1_5(r):
    n = r.randint(5, 20)
    return P(f"n각형의 대각선의 개수는 n(n-3)/2 개입니다. 대각선의 개수가 {n*(n-3)//2}개인 다각형은 몇 각형일까요?",
             f"n(n-3)/2={n*(n-3)//2}", f"{n}각형", "다각형의 대각선")


def h1_6(r):
    while True:
        x = r.randint(4, 15); k = r.randint(1, x - 1); m = x * x - k * x
        if m > 0:
            break
    return P(f"어떤 자연수를 제곱한 수는 그 수의 {k}배보다 {m}만큼 큽니다. 이 자연수를 구하세요.",
             f"x²={k}x+{m}", f"{x}", "어떤 수")


def h1_7(r):
    while True:
        a, b = r.randint(1, 6), r.randint(1, 5); x = r.randint(b + 2, 15)
        S = (x + a) * (x - b)
        if S > 0:
            break
    return P(f"정사각형의 가로를 {a}cm 늘이고 세로를 {b}cm 줄여서 만든 직사각형의 넓이가 {S}cm²입니다. 처음 정사각형의 한 변의 길이는?",
             f"(x+{a})(x-{b})={S}", f"{x}cm", "도형의 넓이")


# ---------- Part 2 이차함수의 최대·최소 ----------
def h2_1(r):
    L = 4 * r.randint(5, 25)
    return P(f"길이 {L}m인 울타리로 한쪽 면이 벽인 직사각형 모양 우리를 만들려고 합니다(벽 쪽에는 울타리 없음). 우리의 넓이의 최댓값은 몇 m²일까요?",
             f"y=x({L}-2x)=-2(x-{L//4})²+{L*L//8}", f"{L*L//8}m²", "넓이의 최대")


def h2_2(r):
    v = 10 * r.randint(2, 6)
    return P(f"지면에서 쏘아 올린 공의 t초 후 높이가 ({v}t-5t²)m입니다. 공이 가장 높이 올라갔을 때의 높이는 몇 m이고, 그때는 몇 초 후일까요?",
             f"h=-5(t-{v//10})²+{v*v//20}", f"{v//10}초 후, {v*v//20}m", "높이의 최대")


def h2_3(r):
    while True:
        p, n, k = r.randrange(1000, 5001, 500), r.randrange(200, 801, 50), r.randint(5, 20)
        num = 100 * n - k * p
        if num > 0 and num % (200 * k) == 0 and 1 <= num // (200 * k) <= 15:
            break
    x = num // (200 * k)
    return P(f"한 개에 {N(p)}원인 빵이 하루 {n}개 팔립니다. 가격을 100원 올릴 때마다 하루 판매량이 {k}개씩 줄어든다면, 하루 판매액이 가장 많아지는 빵의 가격은?",
             f"y=({p}+100x)({n}-{k}x), 꼭짓점 x={x}", f"{N(p+100*x)}원", "판매액의 최대")


def h2_4(r):
    s = 2 * r.randint(5, 30)
    return P(f"합이 {s}인 두 실수의 곱의 최댓값을 구하세요.",
             f"y=x({s}-x)=-(x-{s//2})²+{(s//2)**2}", f"{(s//2)**2}", "곱의 최대")


def h2_5(r):
    P_ = 4 * r.randint(5, 25)
    return P(f"둘레의 길이가 {P_}cm인 직사각형 중에서 넓이가 가장 큰 직사각형의 넓이를 구하세요.",
             f"y=x({P_//2}-x)=-(x-{P_//4})²+{(P_//4)**2}", f"{(P_//4)**2}cm²", "넓이의 최대")


# ---------- Part 3 부등식 활용 ----------
def h3_1(r):
    t1 = r.randint(1, 3); t2 = t1 + r.randint(1, 4)
    v, H = 5 * (t1 + t2), 5 * t1 * t2
    return P(f"지면에서 쏘아 올린 공의 t초 후 높이가 ({v}t-5t²)m입니다. 공의 높이가 {H}m 이상인 시간은 몇 초 동안일까요?",
             f"{v}t-5t²≥{H} → {t1}≤t≤{t2}", f"{t2-t1}초", "이차부등식")


def h3_2(r):
    a = r.randint(2, 8); x = r.randint(4, 15); S = x * (x + a) + r.randint(0, 2 * x + a)
    return P(f"세로가 x cm, 가로가 (x+{a})cm인 직사각형의 넓이가 {S}cm² 이하일 때, 자연수 x의 최댓값을 구하세요.",
             f"x(x+{a})≤{S}", f"{x}", "이차부등식")


def h3_3(r):
    while True:
        a, b = r.randrange(800, 1501, 100), r.randrange(300, 701, 100); n = r.randint(8, 15)
        T1 = r.randrange(b * n, a * n, 500); T2 = T1 + r.randrange(1000, 3001, 500)
        xs = [x for x in range(0, n + 1) if T1 <= a * x + b * (n - x) <= T2]
        if len(xs) >= 2 and xs[0] > 0 and xs[-1] < n and xs == list(range(xs[0], xs[-1] + 1)):
            break
    return P(f"한 개에 {N(a)}원인 과자와 {N(b)}원인 사탕을 합하여 {n}개 사려고 합니다. 전체 금액이 {N(T1)}원 이상 {N(T2)}원 이하일 때, 과자는 몇 개 이상 몇 개 이하일까요?",
             f"{T1}≤{a}x+{b}({n}-x)≤{T2}", f"{xs[0]}개 이상 {xs[-1]}개 이하", "연립일차부등식")


def h3_4(r):
    while True:
        r1 = r.randint(2, 12); r2 = r1 + r.randint(2, 12)
        if (r1 + r2) <= 30:
            break
    L = 2 * (r1 + r2); S = r1 * r2
    return P(f"길이 {L}m인 끈으로 직사각형을 만들려고 합니다. 넓이가 {S}m² 이상이 되도록 할 때, 가로의 길이의 범위를 구하세요.",
             f"x({r1+r2}-x)≥{S} → (x-{r1})(x-{r2})≤0", f"{r1}m 이상 {r2}m 이하", "이차부등식")


def h3_5(r):
    while True:
        base, b, c = r.randrange(5000, 15001, 1000), r.randint(5, 20) * 10, r.randint(25, 50) * 10
        if c > b:
            break
    x = base // (c - b) + 1
    return P(f"요금제 A는 기본요금 {N(base)}원에 데이터 1GB당 {b}원, 요금제 B는 기본요금 없이 1GB당 {c}원입니다. A가 B보다 저렴하려면 몇 GB 이상 써야 할까요? (자연수)",
             f"{base}+{b}x<{c}x", f"{x}GB", "일차부등식")


# ---------- Part 4 경우의 수 (합·곱의 법칙) ----------
COND = [("합이 {k}", lambda i, j, k: i + j == k, (3, 11)),
        ("합이 {k}의 배수", lambda i, j, k: (i + j) % k == 0, (3, 5)),
        ("차가 {k}", lambda i, j, k: abs(i - j) == k, (1, 4)),
        ("곱이 짝수", lambda i, j, k: (i * j) % 2 == 0, (0, 0)),
        ("곱이 {k}의 배수", lambda i, j, k: (i * j) % k == 0, (3, 5))]


def h4_1(r):
    t, f, (lo, hi) = r.choice(COND); k = r.randint(lo, hi)
    c = sum(1 for i in range(1, 7) for j in range(1, 7) if f(i, j, k))
    return P(f"서로 다른 두 주사위를 동시에 던질 때, 나오는 눈의 수의 {t.format(k=k)}인 경우의 수를 구하세요.",
             "36가지를 표로 그려 직접 세기", f"{c}", "주사위 경우의 수")


def h4_2(r):
    a, b, c = r.randint(1, 4), r.randint(0, 3), r.randint(0, 2)
    n = 2 ** a * 3 ** b * 5 ** c
    exp = f"2^{a}" + (f"×3^{b}" if b else "") + (f"×5^{c}" if c else "")
    return P(f"{N(n)}의 약수의 개수를 구하세요. ({N(n)}을 소인수분해하여 생각해 보세요.)",
             f"{n}={exp} → ({a}+1)({b}+1)({c}+1)", f"{(a+1)*(b+1)*(c+1)}개", "약수의 개수")


def h4_3(r):
    a, b = r.randint(1, 4), r.randint(1, 5)
    return P(f"100원짜리 동전 {a}개와 10원짜리 동전 {b}개의 일부 또는 전부를 사용하여 지불하는 방법의 수를 구하세요. (0원 지불은 제외)",
             f"({a}+1)({b}+1)-1", f"{(a+1)*(b+1)-1}가지", "지불 방법")


def h4_4(r):
    a, b, c = r.randint(2, 5), r.randint(2, 5), r.randint(1, 4)
    return P(f"A 도시에서 B 도시로 가는 길은 {a}가지, B 도시에서 C 도시로 가는 길은 {b}가지, A에서 C로 바로 가는 길은 {c}가지입니다. A에서 C로 가는 방법의 수는?",
             f"{a}×{b}+{c}", f"{a*b+c}가지", "합과 곱의 법칙")


def h4_5(r):
    a, b, c = r.randint(2, 5), r.randint(2, 4), r.randint(3, 6)
    return P(f"식당에 밥 {a}종류, 국 {b}종류, 반찬 {c}종류가 있습니다. 밥, 국, 반찬을 하나씩 고르는 방법의 수를 구하세요.",
             f"{a}×{b}×{c}", f"{a*b*c}가지", "곱의 법칙")


def h4_6(r):
    a, b = r.randint(2, 4), r.randint(2, 5)
    xs = "+".join("abcd"[:a]); ys = "+".join("pqrst"[:b])
    return P(f"({xs})({ys})를 전개할 때 생기는 서로 다른 항의 개수를 구하세요.",
             f"{a}×{b}", f"{a*b}개", "곱의 법칙")


# ---------- Part 5 순열 ----------
WORDS = ["MATH", "CHAE", "LOVE", "STUDY", "GREAT", "PLANET", "FRIEND"]


def h5_1(r):
    n, k = r.randint(5, 9), r.randint(2, 4)
    return P(f"학생 {n}명 중에서 {k}명을 뽑아 한 줄로 세우는 방법의 수를 구하세요.",
             f"{n}P{k}=" + "×".join(str(n - i) for i in range(k)), f"{perm(n,k)}가지", "순열")


def h5_2(r):
    n = r.randint(4, 7)
    return P(f"남학생 {n-2}명과 여학생 2명을 한 줄로 세울 때, 여학생 2명이 서로 이웃하는 방법의 수를 구하세요.",
             f"{n-1}!×2!", f"{factorial(n-1)*2}가지", "이웃하는 순열")


def h5_3(r):
    n = r.randint(4, 7)
    return P(f"{n}명이 한 줄로 설 때, A와 B가 양 끝에 서는 방법의 수를 구하세요.",
             f"2!×{n-2}!", f"{2*factorial(n-2)}가지", "양 끝 고정")


def h5_4(r):
    n = r.randint(4, 7)
    return P(f"0부터 {n-1}까지의 숫자가 하나씩 적힌 카드 {n}장 중 3장을 뽑아 만들 수 있는 세 자리 자연수의 개수를 구하세요.",
             f"{n-1}×{n-1}×{n-2}", f"{(n-1)*(n-1)*(n-2)}개", "자연수 만들기")


def h5_5(r):
    w = r.choice(WORDS); c = r.choice(w[1:]); n = len(w)
    return P(f"{w}의 {n}개 문자를 일렬로 배열할 때, {c}가 맨 앞에 오는 경우의 수를 구하세요.",
             f"{n-1}!", f"{factorial(n-1)}가지", "특정 위치 고정")


def h5_6(r):
    n = r.randint(5, 8)
    return P(f"{n}명의 후보 중에서 회장, 부회장, 총무를 각각 1명씩 뽑는 방법의 수를 구하세요.",
             f"{n}P3={n}×{n-1}×{n-2}", f"{perm(n,3)}가지", "순열")


# ---------- Part 6 조합 ----------
def h6_1(r):
    n, k = r.randint(5, 10), r.randint(2, 3)
    return P(f"학생 {n}명 중에서 대표 {k}명을 뽑는 방법의 수를 구하세요.",
             f"{n}C{k}", f"{comb(n,k)}가지", "조합")


def h6_2(r):
    n = r.randint(5, 15)
    return P(f"모임에 {n}명이 모여 서로 한 번씩 악수를 하였습니다. 악수는 모두 몇 번 했을까요?",
             f"{n}C2", f"{comb(n,2)}번", "조합(악수)")


def h6_3(r):
    a, b = r.randint(4, 7), r.randint(3, 6)
    return P(f"남학생 {a}명, 여학생 {b}명 중에서 남학생 2명과 여학생 1명을 뽑는 방법의 수를 구하세요.",
             f"{a}C2×{b}C1", f"{comb(a,2)*b}가지", "조합")


def h6_4(r):
    n = r.randint(5, 12)
    return P(f"{n}각형의 대각선의 개수를 조합을 이용하여 구하세요.",
             f"{n}C2-{n}", f"{comb(n,2)-n}개", "조합(대각선)")


def h6_5(r):
    n = r.randint(5, 10)
    return P(f"원 위에 서로 다른 점 {n}개가 있습니다. 이 중 3개의 점을 꼭짓점으로 하는 삼각형은 모두 몇 개일까요?",
             f"{n}C3", f"{comb(n,3)}개", "조합(도형)")


def h6_6(r):
    a, b = r.randint(3, 6), r.randint(2, 5)
    return P(f"남학생 {a}명, 여학생 {b}명 중에서 3명을 뽑을 때, 여학생이 적어도 1명 포함되는 방법의 수를 구하세요.",
             f"{a+b}C3-{a}C3", f"{comb(a+b,3)-comb(a,3)}가지", "적어도")


# ---------- Part 7 지수 활용 ----------
def h7_1(r):
    a, t, k = r.randint(2, 50) * 10, r.randint(1, 4) * 10, r.randint(3, 7)
    return P(f"어떤 세균은 {t}분마다 2배로 늘어납니다. 처음에 {a}마리였다면 {t*k}분 후에는 몇 마리가 될까요?",
             f"{a}×2^{k}", f"{N(a*2**k)}마리", "지수(증가)")


def h7_2(r):
    k = r.randint(2, 5); a = 2 ** k * r.randint(1, 10); t = r.choice([5, 10, 20, 30])
    return P(f"어떤 방사성 물질은 {t}년마다 양이 절반으로 줄어듭니다. 처음 {a}g이었다면 {t*k}년 후에는 몇 g이 남을까요?",
             f"{a}×(1/2)^{k}", f"{a//2**k}g", "지수(반감기)")


def h7_3(r):
    t, k = r.choice([10, 15, 20, 30]), r.randint(3, 8)
    return P(f"{t}분마다 2배로 늘어나는 세균이 처음 양의 {2**k}배가 되는 것은 몇 분 후일까요?",
             f"2^x={2**k} → x={k}, {t}×{k}", f"{t*k}분 후", "지수방정식")


def h7_4(r):
    n = r.randint(4, 10)
    v = Decimal("0.1") * 2 ** n
    return P(f"두께가 0.1mm인 종이를 반으로 계속 접습니다. {n}번 접었을 때 종이의 두께는 몇 mm일까요?",
             f"0.1×2^{n}", f"{D(v)}mm", "지수(증가)")


def h7_5(r):
    k = r.randint(2, 6)
    return P(f"한 사람이 1시간 동안 새로운 3명에게 소식을 전하고, 소식을 들은 사람도 똑같이 전합니다. 처음 1명이 시작했다면 {k}시간째에 새로 소식을 듣는 사람은 몇 명일까요?",
             f"3^{k}", f"{N(3**k)}명", "지수(증가)")


# ---------- Part 8 등차수열 ----------
def h8_1(r):
    a, d, n = r.randrange(500, 2001, 100), r.randrange(100, 501, 100), r.randint(10, 30)
    return P(f"첫날 {N(a)}원을 저금하고, 다음 날부터 전날보다 {N(d)}원씩 더 저금합니다. {n}일째 되는 날 저금하는 돈은 얼마일까요?",
             f"a{n}={a}+({n}-1)×{d}", f"{N(a+(n-1)*d)}원", "등차수열 일반항")


def h8_2(r):
    a, d, n = r.randrange(100, 1001, 100), r.randrange(100, 301, 100), r.randint(5, 20)
    s = n * (2 * a + (n - 1) * d) // 2
    return P(f"첫날 {N(a)}원을 저금하고, 다음 날부터 전날보다 {N(d)}원씩 더 저금합니다. {n}일 동안 저금한 돈은 모두 얼마일까요?",
             f"S{n}={n}{{2×{a}+({n}-1)×{d}}}/2", f"{N(s)}원", "등차수열의 합")


def h8_3(r):
    a, d, n = r.randint(10, 25), r.randint(2, 4), r.randint(8, 20)
    return P(f"공연장 좌석이 첫째 줄에 {a}석이고, 뒷줄로 갈수록 {d}석씩 늘어납니다. {n}번째 줄의 좌석은 몇 석일까요?",
             f"a{n}={a}+({n}-1)×{d}", f"{a+(n-1)*d}석", "등차수열 일반항")


def h8_4(r):
    a, d, n = r.randint(10, 25), r.randint(2, 4), r.randint(8, 20)
    s = n * (2 * a + (n - 1) * d) // 2
    return P(f"공연장 좌석이 첫째 줄에 {a}석이고, 뒷줄로 갈수록 {d}석씩 늘어납니다. 모두 {n}줄일 때, 전체 좌석은 몇 석일까요?",
             f"S{n}={n}(2×{a}+{n-1}×{d})/2", f"{N(s)}석", "등차수열의 합")


def h8_5(r):
    n = r.randint(10, 40)
    return P(f"성냥개비로 정사각형을 옆으로 이어 붙여 만듭니다. 정사각형 1개에 4개, 2개에 7개, 3개에 10개가 필요할 때, 정사각형 {n}개를 만들려면 성냥개비가 몇 개 필요할까요?",
             f"an=4+(n-1)×3=3n+1", f"{3*n+1}개", "규칙 찾기")


def h8_6(r):
    a, d, n = r.randint(3, 20), r.randint(2, 7), r.randint(10, 40)
    T = a + (n - 1) * d
    return P(f"첫째항이 {a}, 공차가 {d}인 등차수열에서 {J(T,'은는')} 제몇 항일까요?",
             f"{a}+(n-1)×{d}={T}", f"제{n}항", "등차수열 일반항")


# ---------- Part 9 등비수열 ----------
def h9_1(r):
    n = r.randint(2, 5); h = 2 ** n * r.randint(1, 5)
    return P(f"{h}m 높이에서 떨어뜨린 공이 땅에 닿을 때마다 직전 높이의 1/2만큼 튀어 오릅니다. {n}번째로 튀어 오른 높이는 몇 m일까요?",
             f"{h}×(1/2)^{n}", f"{h//2**n}m", "등비수열 일반항")


def h9_2(r):
    n = r.randint(4, 10)
    return P(f"세포 1개가 1시간마다 2개로 나누어집니다. {n}시간 후 세포는 몇 개가 될까요?",
             f"2^{n}", f"{N(2**n)}개", "등비수열 일반항")


def h9_3(r):
    a, n = r.choice([1, 10, 100]), r.randint(5, 10)
    return P(f"첫날 {a}원을 저금하고, 다음 날부터 전날의 2배씩 저금합니다. {n}일 동안 저금한 돈은 모두 얼마일까요?",
             f"{a}(2^{n}-1)/(2-1)", f"{N(a*(2**n-1))}원", "등비수열의 합")


def h9_4(r):
    n = r.randint(2, 5); A = 4 ** n * r.randint(1, 3)
    return P(f"넓이가 {N(A)}cm²인 정사각형에서 시작하여, 한 변의 길이를 1/2로 줄인 정사각형을 차례로 만듭니다. {n}번 줄였을 때 정사각형의 넓이는 몇 cm²일까요?",
             f"{A}×(1/4)^{n}", f"{A//4**n}cm²", "등비수열 일반항")


def h9_5(r):
    n = r.randint(2, 6)
    return P(f"종이 한 장을 3등분하여 자르고, 자른 조각을 다시 각각 3등분하는 일을 반복합니다. {n}번 반복하면 종이 조각은 모두 몇 개가 될까요?",
             f"3^{n}", f"{N(3**n)}개", "등비수열 일반항")


# ---------- Part 10 확률 ----------
def h10_1(r):
    a, b = r.randint(3, 8), r.randint(2, 7)
    return P(f"주머니에 빨간 공 {a}개, 흰 공 {b}개가 있습니다. 동시에 2개를 꺼낼 때 2개 모두 빨간 공일 확률을 구하세요.",
             f"{a}C2/{a+b}C2", F(Fraction(comb(a, 2), comb(a + b, 2)), mixed=False), "확률(조합)")


def h10_2(r):
    k = r.randint(4, 10)
    c = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == k)
    return P(f"두 주사위를 동시에 던질 때, 나오는 눈의 수의 합이 {k}일 확률을 구하세요.",
             f"{c}/36", F(Fraction(c, 36), mixed=False), "확률(주사위)")


def h10_3(r):
    n = r.randint(3, 5); k = r.randint(1, n - 1)
    return P(f"동전 {n}개를 동시에 던질 때, 앞면이 정확히 {k}개 나올 확률을 구하세요.",
             f"{n}C{k}/2^{n}", F(Fraction(comb(n, k), 2 ** n), mixed=False), "확률(동전)")


def h10_4(r):
    n = r.randint(2, 5)
    return P(f"동전 {n}개를 동시에 던질 때, 적어도 한 개는 앞면이 나올 확률을 구하세요.",
             f"1-(1/2)^{n}", F(1 - Fraction(1, 2 ** n), mixed=False), "여사건")


def h10_5(r):
    a, b = r.randint(3, 6), r.randint(2, 5)
    p = 1 - Fraction(comb(a, 2), comb(a + b, 2))
    return P(f"남학생 {a}명, 여학생 {b}명 중에서 대표 2명을 뽑을 때, 여학생이 적어도 1명 뽑힐 확률을 구하세요.",
             f"1-{a}C2/{a+b}C2", F(p, mixed=False), "여사건")


def h10_6(r):
    n = r.randint(10, 30)
    c = n // 2
    return P(f"1부터 {n}까지의 자연수가 하나씩 적힌 카드 {n}장 중 한 장을 뽑을 때, 짝수가 나올 확률을 구하세요.",
             f"{c}/{n}", F(Fraction(c, n), mixed=False), "확률")


UNITS = [
    ("이차방정식 활용", "식 세우기 → 인수분해 → 문제 조건(양수, 자연수)에 맞는 답만!", [h1_1, h1_2, h1_3, h1_4, h1_5, h1_6, h1_7]),
    ("이차함수의 최대·최소", "y=a(x-p)²+q 꼴로 바꾸면 꼭짓점 (p, q)에서 최대·최소!", [h2_1, h2_2, h2_3, h2_4, h2_5]),
    ("부등식 활용", "이차부등식은 두 근을 먼저 구하고, 그 사이인지 바깥인지 판단!", [h3_1, h3_2, h3_3, h3_4, h3_5]),
    ("경우의 수", "'동시에·잇달아'는 곱의 법칙, '또는'은 합의 법칙", [h4_1, h4_2, h4_3, h4_4, h4_5, h4_6]),
    ("순열", "순서가 있으면 순열 nPr! 이웃하면 한 덩어리로 묶기", [h5_1, h5_2, h5_3, h5_4, h5_5, h5_6]),
    ("조합", "순서가 없으면 조합 nCr! '적어도'는 전체에서 빼기", [h6_1, h6_2, h6_3, h6_4, h6_5, h6_6]),
    ("지수 활용", "a배씩 n번 늘면 처음 × aⁿ", [h7_1, h7_2, h7_3, h7_4, h7_5]),
    ("등차수열", "aₙ=a+(n-1)d, Sₙ=n(2a+(n-1)d)/2", [h8_1, h8_2, h8_3, h8_4, h8_5, h8_6]),
    ("등비수열", "aₙ=a·rⁿ⁻¹, Sₙ=a(rⁿ-1)/(r-1)", [h9_1, h9_2, h9_3, h9_4, h9_5]),
    ("확률", "확률 = (일어나는 경우의 수) ÷ (전체 경우의 수), '적어도'는 1에서 빼기", [h10_1, h10_2, h10_3, h10_4, h10_5, h10_6]),
]
