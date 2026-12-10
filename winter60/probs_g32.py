# 초등 3-2 문장제 템플릿 (2022 개정: 곱셈, 나눗셈, 원, 분수, 들이와 무게, 그림그래프)
from common import *
from probs_g31 import ju, pt, fh, mh, mp, imp_h, imp_p, picto, circ_svg, table_html, table_rows_html


def qr_ans(q, r_, u1="", u2=""):
    return f"몫 {q}, 나머지 {r_}" if r_ else f"몫 {q}"


# ---------- Part 1 곱셈 (세 자리 수×한 자리 수) ----------
def g32_1_1(r):
    a, k = r.randint(112, 389), r.randint(2, 9)
    q, u = r.choice([(f"한 상자에 클립이 {a}개씩 들어 있습니다. {k}상자에 든 클립은 모두 몇 개일까요?", "개"),
                     (f"색종이가 한 묶음에 {a}장씩 있습니다. {k}묶음에 있는 색종이는 모두 몇 장일까요?", "장"),
                     (f"강당 한 층에 의자가 {a}개씩 있습니다. {k}개 층에 있는 의자는 모두 몇 개일까요?", "개")])
    return P(q, f"{a}×{k}={a*k}", f"{N(a*k)}{u}", "묶음 곱하기")


def g32_1_2(r):
    p, k = r.randrange(250, 951, 50), r.randint(2, 9)
    thing = r.choice(["지우개", "막대 사탕", "연필", "공책"])
    return P(f"한 개에 {p}원인 {J(thing,'을를')} {k}개 샀습니다. 모두 얼마를 내야 할까요?",
             f"{p}×{k}={p*k}", f"{N(p*k)}원", "물건값")


def g32_1_3(r):
    a, k = r.randint(105, 480), r.randint(3, 9); n = nm(r)
    q, u = r.choice([(f"{J(n,'은는')} 매일 줄넘기를 {a}번씩 합니다. {k}일 동안 한 줄넘기는 모두 몇 번일까요?", "번"),
                     (f"{J(n,'은는')} 날마다 운동장을 {a}m씩 달립니다. {k}일 동안 달린 거리는 모두 몇 m일까요?", "m"),
                     (f"공장에서 하루에 인형을 {a}개씩 만듭니다. {k}일 동안 만드는 인형은 모두 몇 개일까요?", "개")])
    return P(q, f"{a}×{k}={a*k}", f"{N(a*k)}{u}", "날마다 곱하기")


def g32_1_4(r):
    menu = [("지우개", r.randrange(300, 801, 50)), ("연필", r.randrange(400, 951, 50)), ("붙임딱지", r.randrange(200, 651, 50))]
    i = r.randrange(3); k = r.randint(2, 9)
    fig = table_html(["메뉴", "가격"], [[a, f"{N(b)}원"] for a, b in menu])
    m, p = menu[i]
    return P(f"문구점의 가격표입니다. {J(m,'을를')} {k}개 사려면 모두 얼마가 필요할까요?",
             f"{p}×{k}={p*k}", f"{N(p*k)}원", "표 읽기(곱셈)", fig)


def g32_1_5(r):
    k = r.randint(3, 9)
    while True:
        p1, p2 = r.randrange(300, 951, 50), r.randrange(300, 951, 50)
        if p1 != p2:
            break
    thing = r.choice(["도넛", "아이스크림", "빵"])
    cheap = "가" if p1 < p2 else "나"
    d = abs(p1 - p2) * k
    return P(f"{thing} 한 개가 가 가게에서는 {p1}원, 나 가게에서는 {p2}원입니다. {k}개를 산다면 어느 가게가 얼마 더 쌀까요?",
             f"{p1}×{k}={p1*k}, {p2}×{k}={p2*k}, {max(p1,p2)*k}-{min(p1,p2)*k}={d}", f"{cheap} 가게, {N(d)}원", "곱하고 비교")


# ---------- Part 2 곱셈 (두 자리 수×두 자리 수) ----------
def g32_2_1(r):
    a, b = r.randint(12, 35), r.randint(11, 28)
    q, u = r.choice([(f"운동장에 학생들이 한 줄에 {a}명씩 {b}줄로 섰습니다. 운동장에 선 학생은 모두 몇 명일까요?", "명"),
                     (f"밭에 배추를 한 줄에 {a}포기씩 {b}줄로 심었습니다. 심은 배추는 모두 몇 포기일까요?", "포기"),
                     (f"강당에 의자를 한 줄에 {a}개씩 {b}줄로 놓았습니다. 놓은 의자는 모두 몇 개일까요?", "개")])
    return P(q, f"{a}×{b}={a*b}", f"{N(a*b)}{u}", "배열 곱하기")


def g32_2_2(r):
    a, b = r.randint(2, 9) * 10, r.randint(2, 9) * 10
    q, u = r.choice([(f"한 봉지에 사탕이 {a}개씩 들어 있습니다. {b}봉지에 든 사탕은 모두 몇 개일까요?", "개"),
                     (f"한 상자에 귤이 {a}개씩 들어 있습니다. 귤 {b}상자에는 귤이 모두 몇 개 있을까요?", "개"),
                     (f"한 묶음에 색종이가 {a}장씩 있습니다. {b}묶음의 색종이는 모두 몇 장일까요?", "장")])
    return P(q, f"{a}×{b}={a*b}", f"{N(a*b)}{u}", "몇십×몇십")


def g32_2_3(r):
    a, w = r.randint(12, 40), r.randint(2, 4); n = nm(r)
    q, u = r.choice([(f"{J(n,'은는')} {w}주 동안 날마다 책을 {a}쪽씩 읽었습니다. 모두 몇 쪽을 읽었을까요?", "쪽"),
                     (f"{J(n,'은는')} {w}주 동안 매일 {a}분씩 운동했습니다. 운동한 시간은 모두 몇 분일까요?", "분")])
    return P(q, f"7×{w}={7*w}, {a}×{7*w}={a*7*w}", f"{N(a*7*w)}{u}", "날수 곱하기")


def g32_2_4(r):
    a, b = r.randint(60, 95), r.randint(11, 30)
    q, u = r.choice([(f"심장이 1분에 {a}번씩 뜁니다. 같은 빠르기로 {b}분 동안 뛰면 모두 몇 번 뛸까요?", "번"),
                     (f"{J(nm(r),'은는')} 1분에 줄넘기를 {a}번씩 넘습니다. 같은 빠르기로 {b}분 동안 넘으면 모두 몇 번일까요?", "번"),
                     (f"기계가 1분에 병뚜껑을 {a}개씩 닫습니다. {b}분 동안 닫는 병뚜껑은 모두 몇 개일까요?", "개")])
    return P(q, f"{a}×{b}={a*b}", f"{N(a*b)}{u}", "빠르기 곱하기")


def g32_2_5(r):
    cls = ["1반", "2반", "3반"]
    v = r.sample(range(21, 33), 3)
    i = r.randrange(3); k = r.randint(12, 25)
    item = r.choice([("색종이", "장"), ("붙임딱지", "장"), ("구슬", "개")])
    fig = table_html(["반", "학생 수(명)"], [[c, x] for c, x in zip(cls, v)])
    return P(f"반별 학생 수입니다. {cls[i]} 학생 한 명에게 {J(item[0],'을를')} {k}{item[1]}씩 나누어 주려면 모두 몇 {J(item[1],'이가')} 필요할까요?",
             f"{v[i]}×{k}={v[i]*k}", f"{v[i]*k}{item[1]}", "표 읽기(곱셈)", fig)


# ---------- Part 3 나눗셈 (두·세 자리 수÷한 자리 수) ----------
def g32_3_1(r):
    while True:
        d, q = r.randint(2, 6), r.randint(11, 40)
        if d * q <= 99:
            break
    n = d * q
    s, u = r.choice([(f"구슬 {n}개를 {d}명이 똑같이 나누어 가지려고 합니다. 한 명이 몇 개씩 가질 수 있을까요?", "개"),
                     (f"길이가 {n}cm인 끈을 똑같이 {d}도막으로 잘랐습니다. 한 도막은 몇 cm일까요?", "cm"),
                     (f"색종이 {n}장을 {d}모둠에 똑같이 나누어 주었습니다. 한 모둠에 몇 장씩 주었을까요?", "장")])
    return P(s, f"{n}÷{d}={q}", f"{q}{u}", "똑같이 나누기")


def g32_3_2(r):
    d, q = r.randint(3, 9), r.randint(5, 30)
    while d * q + d > 99:
        d, q = r.randint(3, 9), r.randint(5, 30)
    rr = r.randint(1, d - 1); n = d * q + rr
    s, u1, u2 = r.choice([(f"쿠키 {n}개를 한 봉지에 {d}개씩 담으려고 합니다. 몇 봉지가 되고, 몇 개가 남을까요?", "봉지", "개"),
                          (f"사탕 {n}개를 친구 {d}명에게 똑같이 나누어 주려고 합니다. 한 명에게 몇 개씩 주고, 몇 개가 남을까요?", "개", "개"),
                          (f"학생 {n}명이 {d}명씩 모둠을 만들려고 합니다. 모둠은 몇 개가 되고, 몇 명이 남을까요?", "개", "명")])
    return P(s, f"{n}÷{d}={q}…{rr}", f"{q}{u1}, {rr}{u2} 남음", "나머지 있는 나눗셈")


def g32_3_3(r):
    while True:
        d, q = r.randint(2, 9), r.randint(21, 150)
        if 100 <= d * q <= 999:
            break
    n = d * q
    s, u = r.choice([(f"공책 {n}권을 {d}개 반에 똑같이 나누어 주려고 합니다. 한 반에 몇 권씩 줄 수 있을까요?", "권"),
                     (f"밤 {n}개를 {d}봉지에 똑같이 나누어 담았습니다. 한 봉지에 밤이 몇 개씩 들어 있을까요?", "개"),
                     (f"{J(nm(r),'은는')} {d}일 동안 책 {n}쪽을 날마다 똑같이 나누어 읽었습니다. 하루에 몇 쪽씩 읽었을까요?", "쪽")])
    return P(s, f"{n}÷{d}={q}", f"{q}{u}", "똑같이 나누기")


def g32_3_4(r):
    while True:
        d, q = r.randint(3, 9), r.randint(15, 120)
        rr = r.randint(1, d - 1); n = d * q + rr
        if 100 <= n <= 999:
            break
    s, u1, u2 = r.choice([(f"달걀 {n}개를 한 판에 {d}개씩 담으려고 합니다. 몇 판이 되고, 몇 개가 남을까요?", "판", "개"),
                          (f"딱지 {n}장을 {d}명이 똑같이 나누어 가지려고 합니다. 한 명이 몇 장씩 가지고, 몇 장이 남을까요?", "장", "장")])
    return P(s, f"{n}÷{d}={q}…{rr}", f"{q}{u1}, {rr}{u2} 남음", "나머지 있는 나눗셈")


def g32_3_5(r):
    gr = ["3학년", "4학년", "5학년"]
    v = r.sample(range(101, 190), 3)
    i = r.randrange(3)
    d = r.randint(4, 9)
    while v[i] % d == 0:
        d = r.randint(4, 9)
    q, rr = divmod(v[i], d)
    fig = table_html(["학년", "학생 수(명)"], [[g, x] for g, x in zip(gr, v)])
    return P(f"학년별 학생 수입니다. {gr[i]} 학생이 한 줄에 {d}명씩 서면 몇 줄이 되고, 몇 명이 남을까요?",
             f"{v[i]}÷{d}={q}…{rr}", f"{q}줄, {rr}명 남음", "표 읽기(나눗셈)", fig)


# ---------- Part 4 나눗셈 활용 ----------
def g32_4_1(r):
    d, q = r.randint(4, 9), r.randint(8, 40)
    rr = r.randint(1, d - 1); n = d * q + rr
    s, u = r.choice([(f"학생 {n}명이 한 대에 {d}명씩 탈 수 있는 보트를 타려고 합니다. 모두 타려면 보트는 적어도 몇 대 필요할까요?", "대"),
                     (f"사과 {n}개를 한 상자에 {d}개씩 담으려고 합니다. 사과를 모두 담으려면 상자는 적어도 몇 개 필요할까요?", "개"),
                     (f"책 {n}권을 책꽂이 한 칸에 {d}권씩 꽂으려고 합니다. 모두 꽂으려면 적어도 몇 칸이 필요할까요?", "칸")])
    return P(s, f"{n}÷{d}={q}…{rr} → {q}+1={q+1}", f"{q+1}{u}", "나머지(올림)")


def g32_4_2(r):
    d, q = r.randint(4, 9), r.randint(8, 40)
    rr = r.randint(1, d - 1); n = d * q + rr
    s, u = r.choice([(f"리본 {n}cm가 있습니다. 꽃 한 개를 만드는 데 리본이 {d}cm 필요하다면, 꽃은 최대 몇 개 만들 수 있을까요?", "개"),
                     (f"구슬 {n}개로 팔찌를 만들려고 합니다. 팔찌 한 개에 구슬이 {d}개 필요하다면, 팔찌는 최대 몇 개 만들 수 있을까요?", "개"),
                     (f"{J(nm(r),'은는')} {n}쪽짜리 책을 하루에 {d}쪽씩 읽습니다. {d}쪽을 다 채워 읽는 날은 며칠일까요?", "일")])
    return P(s, f"{n}÷{d}={q}…{rr}", f"{q}{u}", "나머지(버림)")


def g32_4_3(r):
    d, q = r.randint(3, 9), r.randint(6, 40); rr = r.randint(1, d - 1); n = d * q + rr
    return P(f"어떤 수를 {J(d,'으로')} 나누었더니 몫이 {q}, 나머지가 {J(rr,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"{d}×{q}={d*q}, {d*q}+{rr}={n}", f"{n}", "어떤 수 구하기")


def g32_4_4(r):
    d, x = r.randint(3, 9), r.randint(20, 99)
    q, rr = divmod(x, d)
    return P(f"어떤 수를 {J(d,'으로')} 나누어야 할 것을 잘못하여 곱했더니 {J(x*d,'이가')} 되었습니다. 바르게 계산했을 때의 몫과 나머지를 구하세요.",
             f"□×{d}={x*d}, □={x*d}÷{d}={x}, {x}÷{d}={q}…{rr}", qr_ans(q, rr), "바르게 계산")


def g32_4_5(r):
    a, k = r.randint(2, 9), r.randint(5, 30)
    L = a * k
    if r.randint(0, 1):
        return P(f"길이가 {L}m인 길의 한쪽에 처음부터 끝까지 {a}m 간격으로 나무를 심으려고 합니다. 나무는 몇 그루 필요할까요?",
                 f"{L}÷{a}={k}, {k}+1={k+1}", f"{k+1}그루", "간격 문제")
    return P(f"길이가 {L}m인 산책로에 처음부터 끝까지 {a}m 간격으로 깃발을 꽂았습니다. 꽂은 깃발은 몇 개일까요?",
             f"{L}÷{a}={k}, {k}+1={k+1}", f"{k+1}개", "간격 문제")



def g32_4_6(r):
    gr = ["1학년", "2학년", "3학년"]
    d = r.randint(6, 9)
    v = []
    while len(v) < 3:
        x = r.randint(40, 99)
        if x % d and x not in v:
            v.append(x)
    i = r.randrange(3); q, rr = divmod(v[i], d)
    fig = table_html(["학년", "학생 수(명)"], [[g, x] for g, x in zip(gr, v)])
    return P(f"놀이 기구를 타려는 학년별 학생 수입니다. 놀이 기구에 한 번에 {d}명씩 탈 수 있을 때, {gr[i]}이 모두 타려면 기구는 적어도 몇 번 운행해야 할까요?",
             f"{v[i]}÷{d}={q}…{rr} → {q}+1={q+1}", f"{q+1}번", "표 읽기(올림)", fig)

# ---------- Part 5 원 (반지름과 지름) ----------
def g32_5_1(r):
    a = r.randint(3, 40)
    obj = r.choice(["접시", "훌라후프", "벽시계", "거울"])
    if r.randint(0, 1):
        return P(f"원 모양 {obj}의 반지름이 {a}cm입니다. 이 {obj}의 지름은 몇 cm일까요?",
                 f"{a}×2={2*a}", f"{2*a}cm", "지름 구하기", circ_svg("sq"))
    return P(f"원 모양 {obj}의 지름이 {2*a}cm입니다. 이 {obj}의 반지름은 몇 cm일까요?",
             f"{2*a}÷2={a}", f"{a}cm", "반지름 구하기")


def g32_5_2(r):
    a = r.randint(2, 15)
    if r.randint(0, 1):
        return P(f"컴퍼스를 {a}cm만큼 벌려서 원을 그렸습니다. 그린 원의 지름은 몇 cm일까요?",
                 f"반지름 {a}cm, {a}×2={2*a}", f"{2*a}cm", "컴퍼스")
    return P(f"지름이 {2*a}cm인 원을 컴퍼스로 그리려고 합니다. 컴퍼스를 몇 cm만큼 벌려야 할까요?",
             f"{2*a}÷2={a}", f"{a}cm", "컴퍼스")


def g32_5_3(r):
    a = r.randint(3, 30)
    if r.randint(0, 1):
        return P(f"반지름이 {a}cm인 원 안에 선분을 그으려고 합니다. 그을 수 있는 가장 긴 선분의 길이는 몇 cm일까요?",
                 f"가장 긴 선분=지름, {a}×2={2*a}", f"{2*a}cm", "가장 긴 선분")
    return P(f"어떤 원 안에 그을 수 있는 가장 긴 선분의 길이가 {2*a}cm입니다. 이 원의 반지름은 몇 cm일까요?",
             f"지름={2*a}cm, {2*a}÷2={a}", f"{a}cm", "가장 긴 선분")


def g32_5_4(r):
    while True:
        a, b = r.randint(4, 20), r.randint(6, 40)
        if 2 * a != b:
            break
    big = "가" if 2 * a > b else "나"
    return P(f"가 원의 반지름은 {a}cm이고, 나 원의 지름은 {b}cm입니다. 어느 원이 더 클까요? 또 두 원의 지름은 몇 cm 차이가 날까요?",
             f"가 지름 {a}×2={2*a}, {max(2*a,b)}-{min(2*a,b)}={abs(2*a-b)}", f"{big} 원, {abs(2*a-b)}cm", "원 크기 비교")


def g32_5_5(r):
    a = r.randint(8, 30); b = r.randint(2, a - 3)
    return P(f"과녁에 중심이 같은 원 두 개가 있습니다. 큰 원의 지름은 {2*a}cm, 작은 원의 반지름은 {b}cm입니다. 두 원의 반지름의 차는 몇 cm일까요?",
             f"{2*a}÷2={a}, {a}-{b}={a-b}", f"{a-b}cm", "반지름 비교")


# ---------- Part 6 원 활용 ----------
def g32_6_1(r):
    a, n = r.randint(2, 9), r.randint(2, 5)
    obj = r.choice(["통조림", "음료수 캔", "둥근 과자통"])
    return P(f"바닥의 반지름이 {a}cm인 {obj} {n}개를 직사각형 상자에 꼭 맞게 한 줄로 넣었습니다. 상자 안쪽의 가로는 몇 cm일까요?",
             f"{a}×2={2*a}, {2*a}×{n}={2*a*n}", f"{2*a*n}cm", "원 늘어놓기", circ_svg("row", n))


def g32_6_2(r):
    a = r.randint(2, 15)
    if r.randint(0, 1):
        return P(f"큰 원 안에 반지름이 {a}cm인 작은 원 2개를 그림과 같이 꼭 맞게 그렸습니다. 큰 원의 지름은 몇 cm일까요?",
                 f"{a}×2={2*a}, {2*a}×2={4*a}", f"{4*a}cm", "원 안의 원", circ_svg("inner"))
    return P(f"지름이 {4*a}cm인 큰 원 안에 크기가 같은 작은 원 2개를 그림과 같이 꼭 맞게 그렸습니다. 작은 원의 반지름은 몇 cm일까요?",
             f"{4*a}÷2={2*a}, {2*a}÷2={a}", f"{a}cm", "원 안의 원", circ_svg("inner"))


def g32_6_3(r):
    a = r.randint(2, 12)
    return P(f"반지름이 {a}cm인 원 3개가 서로 맞닿아 있습니다. 세 원의 중심을 이어 만든 삼각형의 세 변의 길이의 합은 몇 cm일까요?",
             f"한 변 {a}×2={2*a}, {2*a}×3={6*a}", f"{6*a}cm", "중심 잇기", circ_svg("tri"))


def g32_6_4(r):
    a = r.randint(2, 15)
    if r.randint(0, 1):
        return P(f"정사각형 안에 반지름이 {a}cm인 원을 꼭 맞게 그렸습니다. 정사각형의 네 변의 길이의 합은 몇 cm일까요?",
                 f"한 변 {a}×2={2*a}, {2*a}×4={8*a}", f"{8*a}cm", "정사각형 안의 원", circ_svg("sq"))
    return P(f"네 변의 길이의 합이 {8*a}cm인 정사각형 안에 원을 꼭 맞게 그렸습니다. 원의 반지름은 몇 cm일까요?",
             f"{8*a}÷4={2*a}, {2*a}÷2={a}", f"{a}cm", "정사각형 안의 원", circ_svg("sq"))


def g32_6_5(r):
    a, n = r.randint(2, 9), r.randint(3, 6)
    return P(f"반지름이 {a}cm인 원 {n}개를 원의 중심이 옆 원 위에 오도록 겹쳐서 한 줄로 그렸습니다. 양 끝 원의 바깥쪽까지 이은 선분은 몇 cm일까요?",
             f"{a}×{n+1}={a*(n+1)}", f"{a*(n+1)}cm", "겹친 원", circ_svg("chain", n))


def g32_6_6(r):
    a, k = r.randint(2, 6), r.randint(3, 5)
    W, H = 2 * a * k, 4 * a
    return P(f"반지름이 {a}cm인 원을 직사각형 안에 2줄로 {k}개씩 꼭 맞게 그렸습니다. 직사각형의 네 변의 길이의 합은 몇 cm일까요?",
             f"가로 {2*a}×{k}={W}, 세로 {2*a}×2={H}, {W}+{H}+{W}+{H}={2*(W+H)}", f"{2*(W+H)}cm", "원 늘어놓기", circ_svg("grid", k, 2))


# ---------- Part 7 분수 (전체의 분수만큼) ----------
def g32_7_1(r):
    m = r.randint(2, 9); k = r.randint(1, m - 1); n = m * r.randint(2, 9)
    (i, u) = r.choice([("사탕", "개"), ("구슬", "개"), ("색종이", "장"), ("딸기", "개")])
    return P(f"{J(nm(r),'은는')} {i} {n}{u}의 {fh(k,m)}만큼을 동생에게 주었습니다. 동생에게 준 {J(i,'은는')} 몇 {u}일까요?",
             f"{n}÷{m}={n//m}, {n//m}×{k}={n//m*k}", f"{n//m*k}{u}", "전체의 분수만큼")


def g32_7_2(r):
    if r.randint(0, 1):
        m = r.choice([2, 4, 5, 10]); k = r.randint(1, m - 1)
        return P(f"1m는 100cm입니다. 1m의 {fh(k,m)}{J(k,'은는')[-1]} 몇 cm일까요?",
                 f"100÷{m}={100//m}, {100//m}×{k}={100//m*k}", f"{100//m*k}cm", "길이의 분수만큼")
    m = r.choice([2, 3, 4, 5, 6, 10, 12]); k = r.randint(1, m - 1)
    act = r.choice(["숙제를", "청소를", "책 읽기를"])
    return P(f"{J(nm(r),'은는')} 1시간의 {fh(k,m)} 동안 {act} 했습니다. {act} 한 시간은 몇 분일까요?",
             f"60÷{m}={60//m}, {60//m}×{k}={60//m*k}", f"{60//m*k}분", "시간의 분수만큼")


def g32_7_3(r):
    m = r.randint(3, 8); k = r.randint(1, m - 1); n = m * r.randint(3, 9)
    used = n // m * k
    s, u = r.choice([(f"귤 {n}개 중에서 {fh(k,m)}만큼을 먹었습니다. 남은 귤은 몇 개일까요?", "개"),
                     (f"색종이 {n}장 중에서 {fh(k,m)}만큼을 사용했습니다. 남은 색종이는 몇 장일까요?", "장")])
    return P(s, f"{n}÷{m}×{k}={used}, {n}-{used}={n-used}", f"{n-used}{u}", "남은 양")


def g32_7_4(r):
    n = r.choice([12, 24, 36])
    sp = ["축구", "줄넘기", "수영"]
    fr = [(1, 3), (1, 4), (1, 6)] if n != 24 else [(3, 8), (1, 4), (1, 6)]
    r.shuffle(fr)
    i = r.randrange(3)
    k, m = fr[i]
    fig = table_html(["운동", "전체의"], [[a, fh(b, c)] for a, (b, c) in zip(sp, fr)])
    return P(f"우리 반 학생 {n}명이 좋아하는 운동을 반 전체의 분수로 나타낸 표입니다. {J(sp[i],'을를')} 좋아하는 학생은 몇 명일까요?",
             f"{n}÷{m}={n//m}, {n//m}×{k}={n//m*k}", f"{n//m*k}명", "표 읽기(분수)", fig)


def g32_7_5(r):
    g = r.randint(2, 6); m = r.randint(3, 8); k = r.randint(1, m - 1)
    n = g * m
    thing = r.choice([("사탕", "개"), ("연필", "자루"), ("구슬", "개")])
    return P(f"{thing[0]} {n}{thing[1]}{pt(thing[1],'을를')} {g}{thing[1]}씩 묶었습니다. {k*g}{thing[1]}{pt(thing[1],'은는')} 전체의 몇 분의 몇일까요?",
             f"{n}÷{g}={m}(묶음), {k*g}÷{g}={k}(묶음) → {k}/{m}", fh(k, m), "묶음으로 분수")


# ---------- Part 8 분수 (진분수·가분수·대분수) ----------
def g32_8_1(r):
    d = r.randint(3, 8); k = r.randint(d + 1, 4 * d)
    while k % d == 0:
        k = r.randint(d + 1, 4 * d)
    food = r.choice(["피자", "케이크", "파이"])
    return P(f"{food} 한 판을 똑같이 {d}조각으로 나누었습니다. 친구들이 먹은 {J(food,'은는')} 모두 {k}조각입니다. 먹은 {J(food,'은는')} 몇 판인지 대분수로 나타내세요.",
             f"{k}/{d}={imp_p(k,d)}", f"{imp_h(k,d)}판", "가분수를 대분수로")


def g32_8_2(r):
    d = r.randint(3, 9); w = r.randint(1, 4); n = r.randint(1, d - 1)
    k = w * d + n
    if r.randint(0, 1):
        return P(f"길이가 {mh(w,n,d)}m인 리본을 {fh(1,d)}m씩 잘랐습니다. 리본은 몇 도막이 될까요?",
                 f"{mp(w,n,d)}={k}/{d} → 1/{d}이 {k}개", f"{k}도막", "대분수를 가분수로")
    return P(f"물 {mh(w,n,d)}L를 {fh(1,d)}L들이 컵에 가득 담아 나누려고 합니다. 컵은 몇 개 필요할까요?",
             f"{mp(w,n,d)}={k}/{d} → 1/{d}이 {k}개", f"{k}개", "대분수를 가분수로")


def g32_8_3(r):
    a, b = nm(r, 2)
    d = r.randint(3, 9); w = r.randint(1, 3); n = r.randint(1, d - 1)
    M = w * d + n
    k = M + r.choice([-2, -1, 1, 2])
    if k <= d or k == M:
        k = M + 1
    who = a if k > M else b
    return P(f"{J(a,'은는')} 우유를 {fh(k,d)}L, {J(b,'은는')} {mh(w,n,d)}L 마셨습니다. 누가 우유를 더 많이 마셨을까요?",
             f"{mp(w,n,d)}={M}/{d}, {k}/{d} {'>' if k > M else '<'} {M}/{d}", who, "분수 크기 비교")


def g32_8_4(r):
    while True:
        c = r.sample(range(2, 10), 3)
        if max(c) % min(c):
            break
    mx, mn = max(c), min(c)
    return P(f"수 카드 {c[0]}, {c[1]}, {c[2]} 중에서 2장을 골라 가분수를 만들려고 합니다. 만들 수 있는 가장 큰 가분수를 대분수로 나타내세요.",
             f"{mx}/{mn}={imp_p(mx,mn)}", imp_h(mx, mn), "가장 큰 가분수")


def g32_8_5(r):
    d = r.randint(3, 12)
    if r.randint(0, 1):
        return P(f"분모가 {d}인 진분수를 모두 카드에 한 장씩 쓰려고 합니다. 카드는 몇 장 필요할까요?",
                 f"분자가 1부터 {d-1}까지 → {d-1}개", f"{d-1}장", "진분수 세기")
    k = r.randint(1, d - 1)
    return P(f"분모가 {d}인 진분수 중에서 {fh(k,d)}보다 큰 분수는 모두 몇 개일까요?",
             f"{k+1}/{d}부터 {d-1}/{d}까지 → {d-1}-{k}={d-1-k}", f"{d-1-k}개", "진분수 세기") if d - 1 - k > 0 else \
        P(f"분모가 {d}인 진분수 중에서 분자가 1인 분수와 가장 큰 분수를 차례로 쓰세요.",
          f"1/{d}, {d-1}/{d}", f"{fh(1,d)}, {fh(d-1,d)}", "진분수 찾기")



def g32_8_6(r):
    d = r.randint(3, 8); ns = nm(r, 3)
    while True:
        k = [r.randint(d + 1, 4 * d) for _ in ns]
        if len(set(k)) == 3 and all(x % d for x in k):
            break
    show = [r.randint(0, 1) for _ in ns]
    cells = [fh(x, d) if sh else imp_h(x, d) for x, sh in zip(k, show)]
    fig = table_html(["이름", "마신 물(L)"], [[a, c] for a, c in zip(ns, cells)])
    i = k.index(max(k))
    return P(f"세 사람이 하루 동안 마신 물의 양입니다. 물을 가장 많이 마신 사람은 누구일까요?",
             " > ".join(f"{x}/{d}" for x in sorted(k, reverse=True)), ns[i], "표 읽기(분수 비교)", fig)

# ---------- Part 9 들이와 무게 ----------
def g32_9_1(r):
    a, b, c, d = r.randint(1, 4), r.randrange(150, 950, 50), r.randint(1, 3), r.randrange(150, 950, 50)
    t = (a + c) * 1000 + b + d
    s = r.choice([f"주전자에 물이 {a}L {b}mL, 냄비에 물이 {c}L {d}mL 있습니다. 물은 모두 몇 L 몇 mL일까요?",
                  f"어제 우유를 {a}L {b}mL, 오늘 {c}L {d}mL 팔았습니다. 이틀 동안 판 우유는 몇 L 몇 mL일까요?"])
    return P(s, f"{a}L {b}mL+{c}L {d}mL={t//1000}L {t%1000}mL", f"{t//1000}L {t%1000}mL" if t % 1000 else f"{t//1000}L", "들이 더하기")


def g32_9_2(r):
    while True:
        a, b, c, d = r.randint(2, 6), r.randrange(100, 950, 50), r.randint(1, 4), r.randrange(100, 950, 50)
        x, y = a * 1000 + b, c * 1000 + d
        if x - y >= 300:
            break
    t = x - y
    s = r.choice([f"물통에 물이 {a}L {b}mL 있었습니다. 화분에 {c}L {d}mL를 주었다면 남은 물은 몇 L 몇 mL일까요?",
                  f"수조에 물이 {a}L {b}mL 들어 있고, 양동이에 {c}L {d}mL 들어 있습니다. 수조의 물은 양동이보다 몇 L 몇 mL 더 많을까요?"])
    return P(s, f"{a}L {b}mL-{c}L {d}mL={t//1000}L {t%1000}mL", f"{t//1000}L {t%1000}mL" if t % 1000 else f"{t//1000}L", "들이 빼기")


def g32_9_3(r):
    a, b, c, d = r.randint(1, 5), r.randrange(100, 950, 50), r.randint(1, 4), r.randrange(100, 950, 50)
    t = (a + c) * 1000 + b + d
    x, y = r.choice([("수박", "멜론"), ("감자", "양파"), ("가방", "책")])
    s = f"{ju(x,'은는')} {a}kg {b}g, {ju(y,'은는')} {c}kg {d}g입니다. {J(x,'과와')} {y}의 무게는 모두 몇 kg 몇 g일까요?"
    return P(s, f"{a}kg {b}g+{c}kg {d}g={t//1000}kg {t%1000}g", f"{t//1000}kg {t%1000}g" if t % 1000 else f"{t//1000}kg", "무게 더하기")


def g32_9_4(r):
    while True:
        a, b, c = r.randint(3, 9), r.randrange(100, 950, 50), r.randrange(300, 950, 50)
        if a * 1000 + b - c > 1000:
            break
    t = a * 1000 + b - c
    thing = r.choice(["사과", "책", "고구마"])
    return P(f"{J(thing,'이가')} 든 상자의 무게는 {a}kg {b}g이고, 빈 상자의 무게는 {c}g입니다. 상자에 든 {thing}의 무게는 몇 kg 몇 g일까요?",
             f"{a}kg {b}g-{c}g={t//1000}kg {t%1000}g", f"{t//1000}kg {t%1000}g" if t % 1000 else f"{t//1000}kg", "무게 빼기")


def g32_9_5(r):
    a, b = r.randint(1, 5), r.randrange(200, 2000, 100)
    if r.randint(0, 1):
        return P(f"무게가 {a}t인 트럭에 짐 {N(b)}kg을 실었습니다. 짐을 실은 트럭의 무게는 몇 kg일까요?",
                 f"{a}t={a*1000}kg, {a*1000}+{b}={a*1000+b}", f"{N(a*1000+b)}kg", "t와 kg")
    k = r.randint(2, 9); w = r.choice([100, 200, 250, 500])
    while w * k == 1000:
        k = r.randint(2, 9)
    return P(f"한 개의 무게가 {w}kg인 상자 {k}개를 트럭에 실었습니다. 실은 상자의 무게는 모두 몇 kg일까요? 1t보다 무거울까요?",
             f"{w}×{k}={w*k}", f"{N(w*k)}kg, {'무겁습니다' if w*k > 1000 else '같습니다' if w*k == 1000 else '가볍습니다'}", "t와 kg")


def g32_9_6(r):
    th = ["필통", "물통", "책"]
    v = [r.randrange(450, 960, 10) for _ in th]
    i, j = r.sample(range(3), 2)
    t = v[i] + v[j]
    fig = table_html(["물건", "무게"], [[a, f"{b}g"] for a, b in zip(th, v)])
    return P(f"물건의 무게를 잰 표입니다. {J(th[i],'과와')} {th[j]}의 무게를 더하면 몇 kg 몇 g일까요?",
             f"{v[i]}+{v[j]}={t}(g)", f"{t//1000}kg {t%1000}g" if t >= 1000 else f"{t}g", "표 읽기(무게)", fig)


# ---------- Part 10 그림그래프 ----------
VIL = ["가", "나", "다", "라"]


def picto_data(r, big=10, small=1, n=4):
    v = []
    while len(v) < n:
        x = r.randint(1, 4) * big + r.randint(0, 5) * small
        if x not in v and x > 0:
            v.append(x)
    return v


def g32_10_1(r):
    big, small, unit, thing = r.choice([(10, 1, "명", "학생 수"), (100, 10, "상자", "사과 생산량"), (100, 10, "kg", "쌀 생산량")])
    v = picto_data(r, big, small)
    labs = ["1반", "2반", "3반", "4반"] if unit == "명" else [f"{x} 마을" for x in VIL]
    where = "네 반" if unit == "명" else "네 마을"
    return P(f"{J(thing,'을를')} 그림그래프로 나타냈습니다. {where}의 {J(thing,'은는')} 모두 몇 {unit}일까요?",
             "+".join(map(str, v)) + f"={sum(v)}", f"{N(sum(v))}{unit}", "그림그래프 합", picto(labs, v, big, small, unit, thing))


def g32_10_2(r):
    big, small, unit, thing = r.choice([(10, 1, "그루", "마을별 나무 수"), (100, 10, "개", "마을별 귤 판매량"), (10, 1, "대", "마을별 자동차 수")])
    v = picto_data(r, big, small)
    labs = [f"{x} 마을" for x in VIL]
    i, j = v.index(max(v)), v.index(min(v))
    return P(f"{J(thing,'을를')} 그림그래프로 나타냈습니다. 가장 많은 마을은 가장 적은 마을보다 몇 {unit} 더 많을까요?",
             f"{v[i]}-{v[j]}={v[i]-v[j]}", f"{v[i]-v[j]}{unit}", "그림그래프 차", picto(labs, v, big, small, unit, thing))


def g32_10_3(r):
    big, small = 10, 1
    v = picto_data(r, big, small)
    labs = ["봄", "여름", "가을", "겨울"]
    i = v.index(max(v))
    return P(f"학생들이 좋아하는 계절을 그림그래프로 나타냈습니다. 가장 많은 학생이 좋아하는 계절은 무엇이고, 몇 명일까요?",
             f"{max(v)}명이 가장 많음", f"{labs[i]}, {max(v)}명", "그림그래프 읽기", picto(labs, v, big, small, "명", "좋아하는 계절"))


def g32_10_4(r):
    big, small = 100, 10
    v = picto_data(r, big, small)
    labs = [f"{x} 마을" for x in VIL]
    i = r.randrange(4); tot = sum(v)
    shown = v[:]
    fig = picto(labs[:i] + labs[i+1:], v[:i] + v[i+1:], big, small, "상자", "마을별 감자 수확량")
    others = [x for k, x in enumerate(v) if k != i]
    return P(f"네 마을에서 캔 감자는 모두 {N(tot)}상자입니다. 그림그래프에서 {labs[i]}이 빠졌습니다. {labs[i]}에서 캔 감자는 몇 상자일까요?",
             f"{tot}-" + "-".join(map(str, others)) + f"={v[i]}", f"{v[i]}상자", "빠진 자료 구하기", fig)


def g32_10_5(r):
    big, small = 10, 1
    v = picto_data(r, big, small)
    labs = ["1반", "2반", "3반", "4반"]
    i, j = r.sample(range(4), 2)
    k = r.choice([2, 3])
    return P(f"반별로 모은 빈 병 수를 그림그래프로 나타냈습니다. {J(labs[i],'과와')} {labs[j]}에서 모은 빈 병을 한 상자에 {k}개씩 담으면 몇 상자가 되고 몇 개가 남을까요?" if (v[i]+v[j]) % k else
             f"반별로 모은 빈 병 수를 그림그래프로 나타냈습니다. {J(labs[i],'과와')} {labs[j]}에서 모은 빈 병을 한 상자에 {k}개씩 담으면 몇 상자가 될까요?",
             f"{v[i]}+{v[j]}={v[i]+v[j]}, {v[i]+v[j]}÷{k}={(v[i]+v[j])//k}" + (f"…{(v[i]+v[j])%k}" if (v[i]+v[j]) % k else ""),
             f"{(v[i]+v[j])//k}상자" + (f", {(v[i]+v[j])%k}개 남음" if (v[i]+v[j]) % k else ""), "그림그래프 활용",
             picto(labs, v, big, small, "개", "모은 빈 병 수"))


UNITS = [
    ("곱셈 (세 자리 수×한 자리 수)", "백, 십, 일의 자리를 차례로 곱하고 올림을 더해요.", [g32_1_1, g32_1_2, g32_1_3, g32_1_4, g32_1_5]),
    ("곱셈 (두 자리 수×두 자리 수)", "곱하는 수를 몇십과 몇으로 나누어 곱한 뒤 더해요.", [g32_2_1, g32_2_2, g32_2_3, g32_2_4, g32_2_5]),
    ("나눗셈 (몫과 나머지)", "나머지는 나누는 수보다 항상 작아요.", [g32_3_1, g32_3_2, g32_3_3, g32_3_4, g32_3_5]),
    ("나눗셈 (나눗셈 활용)", "'모두 담으려면'은 몫+1, '최대 몇 개'는 몫만!", [g32_4_1, g32_4_2, g32_4_3, g32_4_4, g32_4_5, g32_4_6]),
    ("원 (반지름과 지름)", "지름은 반지름의 2배! 원 안에서 가장 긴 선분이에요.", [g32_5_1, g32_5_2, g32_5_3, g32_5_4, g32_5_5]),
    ("원 (원을 이용한 문제)", "그림에서 반지름이 몇 개, 지름이 몇 개인지 세어 봐요.", [g32_6_1, g32_6_2, g32_6_3, g32_6_4, g32_6_5, g32_6_6]),
    ("분수 (전체의 분수만큼)", "□의 ○/△ → □를 △묶음으로 나눈 것 중 ○묶음!", [g32_7_1, g32_7_2, g32_7_3, g32_7_4, g32_7_5]),
    ("분수 (진분수·가분수·대분수)", "분자가 분모보다 크면 가분수, 자연수와 진분수는 대분수!", [g32_8_1, g32_8_2, g32_8_3, g32_8_4, g32_8_5, g32_8_6]),
    ("들이와 무게", "1L=1000mL, 1kg=1000g, 1t=1000kg", [g32_9_1, g32_9_2, g32_9_3, g32_9_4, g32_9_5, g32_9_6]),
    ("그림그래프", "큰 그림과 작은 그림이 각각 얼마인지 먼저 확인해요.", [g32_10_1, g32_10_2, g32_10_3, g32_10_4, g32_10_5]),
]
