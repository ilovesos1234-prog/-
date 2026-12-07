# 고등 확률과 통계 문장제 템플릿 (2022 개정 '확률과 통계')
import math
from itertools import permutations
from common import *


# ---------------- 공용 도우미 ----------------
def pf(x):
    """확률(기약분수) HTML"""
    return F(Fraction(x), mixed=False)


def nCr(n, r):
    return f"<sub>{n}</sub>C<sub>{r}</sub>"


def nHr(n, r):
    return f"<sub>{n}</sub>H<sub>{r}</sub>"


def pct(d):
    """Decimal 확률 → 백분율 문자열"""
    return D(d * 100) + "%"


def grid_svg(m, n, via=None, block=None):
    """가로 m칸, 세로 n칸 바둑판 길. A(왼쪽 아래)→B(오른쪽 위)"""
    W, H = 120, 92
    cw = min(96 / m, 70 / n)
    x0, y0 = 12, 80
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:32mm">']
    for i in range(m + 1):
        s.append(f'<line x1="{x0+i*cw:.1f}" y1="{y0:.1f}" x2="{x0+i*cw:.1f}" y2="{y0-n*cw:.1f}" stroke="{DEEP}" stroke-width="0.9"/>')
    for j in range(n + 1):
        s.append(f'<line x1="{x0:.1f}" y1="{y0-j*cw:.1f}" x2="{x0+m*cw:.1f}" y2="{y0-j*cw:.1f}" stroke="{DEEP}" stroke-width="0.9"/>')
    s.append(f'<text x="{x0-3}" y="{y0+8}" font-size="8" font-weight="700" text-anchor="middle">A</text>')
    s.append(f'<text x="{x0+m*cw+4:.1f}" y="{y0-n*cw-3:.1f}" font-size="8" font-weight="700">B</text>')
    if via:
        px, py = x0 + via[0] * cw, y0 - via[1] * cw
        s.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.2" fill="{BLUE}"/>')
        s.append(f'<text x="{px+2.5:.1f}" y="{py-2.5:.1f}" font-size="7" font-weight="700" fill="{BLUE}">P</text>')
    if block:
        px, py = x0 + block[0] * cw, y0 - block[1] * cw
        s.append(f'<text x="{px:.1f}" y="{py+3:.1f}" font-size="10" font-weight="700" fill="{RED}" text-anchor="middle">×</text>')
    s.append("</svg>")
    return "".join(s)


def table_svg(shape, k):
    """정사각형/정삼각형 탁자, 한 변에 k명 (점으로 자리 표시)"""
    W = 80
    s = [f'<svg viewBox="0 0 {W} {W}" class="fig" style="width:24mm">']
    if shape == 4:
        s.append(f'<rect x="20" y="20" width="40" height="40" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>')
        for i in range(k):
            t = 20 + 40 * (i + 1) / (k + 1)
            for (cx, cy) in ((t, 13), (t, 67), (13, t), (67, t)):
                s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.5" fill="{BLUE}"/>')
    else:
        A, B, C = (40, 12), (12, 62), (68, 62)
        s.append(f'<polygon points="40,12 12,62 68,62" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>')
        cen = (40, 45)
        for (p1, p2) in ((A, B), (B, C), (C, A)):
            for i in range(k):
                t = (i + 1) / (k + 1)
                mx, my = p1[0] + (p2[0] - p1[0]) * t, p1[1] + (p2[1] - p1[1]) * t
                dx, dy = mx - cen[0], my - cen[1]
                L = math.hypot(dx, dy)
                s.append(f'<circle cx="{mx + 8*dx/L:.1f}" cy="{my + 8*dy/L:.1f}" r="3.5" fill="{BLUE}"/>')
    s.append("</svg>")
    return "".join(s)


def circle_svg(n, center=False):
    W = 70
    s = [f'<svg viewBox="0 0 {W} {W}" class="fig" style="width:22mm">',
         f'<circle cx="35" cy="35" r="30" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>']
    r0 = 12 if center else 0
    for i in range(n):
        a = 2 * math.pi * i / n - math.pi / 2
        s.append(f'<line x1="{35 + r0*math.cos(a):.1f}" y1="{35 + r0*math.sin(a):.1f}" x2="{35 + 30*math.cos(a):.1f}" y2="{35 + 30*math.sin(a):.1f}" stroke="{DEEP}" stroke-width="1"/>')
    if center:
        s.append(f'<circle cx="35" cy="35" r="12" fill="#fff" stroke="{DEEP}" stroke-width="1"/>')
    s.append("</svg>")
    return "".join(s)


def pascal_svg(rows=6):
    W, H = 120, 12 + rows * 11
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:32mm">']
    for n in range(rows):
        for k in range(n + 1):
            x = 60 + (k - n / 2) * 15
            s.append(f'<text x="{x:.1f}" y="{12 + n*11}" font-size="7" text-anchor="middle">{comb(n, k)}</text>')
    s.append("</svg>")
    return "".join(s)


# ---------- Part 1 원순열 ----------
def st1_1(r):
    n = r.randint(4, 8)
    c = r.randint(0, 2)
    if c == 0:
        q = f"{n}명의 친구가 원탁에 둘러앉는 방법의 수를 구하세요. (회전하여 일치하는 것은 같은 것으로 봅니다.)"
    elif c == 1:
        q = f"캠프파이어 둘레에 {n}명의 학생이 원 모양으로 서는 방법의 수를 구하세요. (회전하여 일치하면 같은 것)"
    else:
        q = f"원 모양 접시의 가장자리에 서로 다른 반찬 {n}가지를 같은 간격으로 놓는 방법의 수를 구하세요. (회전하여 일치하면 같은 것)"
    return P(q, f"({n}-1)!={n-1}!", f"{N(factorial(n-1))}가지", "원순열")


def st1_2(r):
    n = r.randint(5, 8)
    st = r.choice([("가족", "부모님 두 분"), ("모둠 친구", "두 쌍둥이"), ("동아리 회원", "회장과 부회장")])
    q = f"{st[0]} {n}명이 원탁에 둘러앉을 때, {J(st[1], '이가')} 서로 이웃하여 앉는 방법의 수를 구하세요."
    if r.random() < 0.4:
        q = f"{st[0]} {n}명이 원탁에 둘러앉을 때, {J(st[1], '이가')} 서로 이웃하지 않게 앉는 방법의 수를 구하세요."
        return P(q, f"{n-1}!-{n-2}!×2", f"{N(factorial(n-1) - 2*factorial(n-2))}가지", "원순열(이웃)")
    return P(q, f"({n-1}-1)!×2!", f"{N(factorial(n-2)*2)}가지", "원순열(이웃)")


def st1_3(r):
    n = r.choice([4, 6, 8])
    st = r.choice(["두 사람 A, B", "선생님과 반장", "두 손님"])
    q = f"{n}명이 같은 간격으로 원탁에 둘러앉을 때, {J(st, '이가')} 서로 마주 보고 앉는 방법의 수를 구하세요."
    return P(q, f"A 고정 → B 자리 1가지 → 나머지 {n-2}!", f"{N(factorial(n-2))}가지", "원순열(마주)")


def st1_4(r):
    shape, k = r.choice([(4, 1), (4, 2), (3, 2), (3, 1), (3, 3)])
    m = shape * k
    ans = factorial(m - 1) * k
    nm_ = "정사각형" if shape == 4 else "정삼각형"
    q = f"{r.choice(['식당에서 ', '회의실에서 ', ''])}그림과 같이 {nm_} 모양 탁자의 각 변에 {k}명씩 모두 {m}명이 앉는 방법의 수를 구하세요. (회전하여 일치하면 같은 것)"
    return P(q, f"({m}-1)!×{k}", f"{N(ans)}가지", "다각형 탁자", table_svg(shape, k))


def st1_5(r):
    n = r.randint(4, 7)
    if r.random() < 0.5:
        q = f"그림과 같이 원을 {n}등분한 영역에 서로 다른 {n}가지 색을 모두 한 번씩 칠하는 방법의 수를 구하세요. (회전하여 같으면 같은 것)"
        return P(q, f"({n}-1)!", f"{N(factorial(n-1))}가지", "원순열(색칠)", circle_svg(n))
    q = f"그림과 같이 가운데 원과 그 둘레를 {n}등분한 영역에 서로 다른 {n+1}가지 색을 모두 한 번씩 칠하는 방법의 수는? (회전하여 같으면 같은 것)"
    return P(q, f"{n+1}×({n}-1)!", f"{N((n+1)*factorial(n-1))}가지", "원순열(색칠)", circle_svg(n, True))


def st1_6(r):
    n = r.randint(2, 5)
    st = r.choice([("남학생", "여학생"), ("어른", "어린이"), ("1학년", "2학년")])
    q = f"{st[0]} {n}명과 {st[1]} {n}명이 원탁에 둘러앉을 때, {J(st[0], '과와')} {J(st[1], '이가')} 번갈아 앉는 방법의 수를 구하세요."
    return P(q, f"({n}-1)!×{n}!", f"{N(factorial(n-1)*factorial(n))}가지", "원순열(교대)")


# ---------- Part 2 중복순열 ----------
def st2_1(r):
    c = r.randint(0, 2)
    if c == 0:
        k = r.randint(3, 4)
        q = f"0부터 9까지의 숫자를 중복하여 사용할 수 있는 {k}자리 비밀번호 자물쇠가 있습니다. 만들 수 있는 비밀번호는 모두 몇 가지일까요?"
        return P(q, f"10^{k}", f"{N(10**k)}가지", "중복순열")
    n, k = r.randint(3, 6), r.randint(3, 5)
    letters = ", ".join("ABCDEF"[:n])
    if c == 1:
        q = f"문자 {letters} 중에서 중복을 허용하여 {k}개를 택해 일렬로 나열한 암호를 만들 때, 만들 수 있는 암호의 개수는?"
        return P(q, f"{n}^{k}", f"{N(n**k)}개", "중복순열")
    q = f"{n}가지 모양의 스티커 중에서 중복을 허용하여 {k}개를 골라 한 줄로 붙이는 방법의 수를 구하세요."
    return P(q, f"{n}^{k}", f"{N(n**k)}가지", "중복순열")


def st2_2(r):
    n, k = r.randint(2, 5), r.randint(3, 6)
    st = r.choice([(f"서로 다른 편지 {k}통을 우체통 {n}개에 넣는", "가지"),
                   (f"학생 {k}명이 각자 {n}개의 동아리 중 하나에 가입하는", "가지"),
                   (f"서로 다른 공 {k}개를 서로 다른 상자 {n}개에 넣는", "가지")])
    q = f"{st[0]} 방법의 수를 구하세요. (빈 곳이 있어도 됩니다.)"
    return P(q, f"{n}^{k}", f"{N(n**k)}가지", "중복순열")


def st2_3(r):
    k = r.randint(3, 5)
    m = r.randint(2, 4)
    digs = list(range(0, k + 1))
    ds = ", ".join(map(str, digs))
    c = r.randint(0, 2)
    if c == 0:
        q = f"숫자 {ds} 중에서 중복을 허용하여 만들 수 있는 {m+1}자리 자연수의 개수를 구하세요."
        return P(q, f"{k}×{k+1}^{m}", f"{N(k*(k+1)**m)}개", "자연수 만들기")
    if c == 1:
        ev = sum(1 for d in digs if d % 2 == 0)
        q = f"숫자 {ds} 중에서 중복을 허용하여 만들 수 있는 {m+1}자리 짝수의 개수를 구하세요."
        return P(q, f"{k}×{k+1}^{m-1}×{ev}", f"{N(k*(k+1)**(m-1)*ev)}개", "자연수 만들기")
    digs = list(range(1, k + 2))
    ds = ", ".join(map(str, digs))
    od = sum(1 for d in digs if d % 2)
    q = f"숫자 {ds} 중에서 중복을 허용하여 만들 수 있는 {m+1}자리 홀수의 개수를 구하세요."
    return P(q, f"{k+1}^{m}×{od}", f"{N((k+1)**m*od)}개", "자연수 만들기")


def st2_4(r):
    a, b = r.randint(2, 4), r.randint(2, 5)
    if r.random() < 0.5 or b < a:
        q = f"집합 X의 원소가 {a}개, 집합 Y의 원소가 {b}개일 때, X에서 Y로의 함수의 개수를 구하세요."
        return P(q, f"{b}^{a}", f"{N(b**a)}개", "함수의 개수")
    q = f"집합 X의 원소가 {a}개, 집합 Y의 원소가 {b}개일 때, X에서 Y로의 일대일함수의 개수를 구하세요."
    return P(q, f"{b}P{a}", f"{N(perm(b, a))}개", "함수의 개수")


def st2_5(r):
    if r.random() < 0.5:
        n = r.randint(3, 7)
        q = f"전구 {n}개를 일렬로 놓고 각 전구를 켜거나 꺼서 신호를 만듭니다. 모두 꺼진 경우는 신호로 쓰지 않을 때, 만들 수 있는 신호의 수는?"
        return P(q, f"2^{n}-1", f"{N(2**n-1)}가지", "신호 만들기")
    k = r.randint(2, 5)
    st = r.choice(["점(·)과 선(-)을", "흰 깃발과 빨간 깃발을"])
    q = f"{st} 중복을 허용하여 1개 이상 {k}개 이하로 일렬로 나열해 신호를 만들 때, 만들 수 있는 신호의 개수를 구하세요."
    return P(q, "+".join(f"2^{i}" for i in range(1, k + 1)), f"{N(2**(k+1)-2)}가지", "신호 만들기")


def st2_6(r):
    k, n = r.randint(2, 4), r.randint(2, 5)
    letters = ", ".join("abcde"[:k + 1])
    q = f"문자 {letters} 중에서 중복을 허용하여 {n}개를 택해 일렬로 나열할 때, a가 적어도 한 번 나오는 경우의 수를 구하세요."
    return P(q, f"{k+1}^{n}-{k}^{n}", f"{N((k+1)**n - k**n)}가지", "적어도")


# ---------- Part 3 같은 것이 있는 순열 ----------
WORDS = ["BANANA", "APPLE", "LETTER", "COFFEE", "SUCCESS", "TOMATO", "PEPPER", "SCHOOL", "BALLOON", "COOKIE"]


def st3_1(r):
    w = r.choice(WORDS)
    cnt = {c: w.count(c) for c in w}
    den = 1
    parts = []
    for c, v in cnt.items():
        if v > 1:
            den *= factorial(v)
            parts.append(f"{v}!")
    ans = factorial(len(w)) // den
    q = f"{w}의 {len(w)}개 문자를 모두 일렬로 나열하는 방법의 수를 구하세요."
    if r.random() < 0.4:
        q = f"카드 {len(w)}장에 {w}의 문자가 하나씩 적혀 있습니다. 이 카드를 모두 일렬로 나열하는 방법의 수를 구하세요."
    return P(q, f"{len(w)}!/({'×'.join(parts)})", f"{N(ans)}가지", "같은 것 순열")


def st3_2(r):
    m, n = r.randint(3, 6), r.randint(2, 4)
    st = r.choice(["집 A에서 학교 B까지", "공원 입구 A에서 분수대 B까지", "A 지점에서 B 지점까지"])
    q = f"그림과 같은 바둑판 모양의 길이 있습니다. {st} 가장 짧은 거리로 가는 방법의 수를 구하세요."
    return P(q, f"{m+n}!/({m}!×{n}!)", f"{comb(m+n, m)}가지", "최단 경로", grid_svg(m, n))


def st3_3(r):
    m, n = r.randint(3, 6), r.randint(2, 4)
    px, py = r.randint(1, m - 1), r.randint(1, n - 1)
    a = comb(px + py, px) * comb(m - px + n - py, m - px)
    st = r.choice(["편의점 P", "도서관 P", "P 지점"])
    q = f"그림과 같은 바둑판 모양의 길에서 A 지점을 출발하여 {st}를 거쳐 B 지점까지 가장 짧은 거리로 가는 방법의 수를 구하세요."
    q = q.replace("편의점 P를", "편의점 P를")
    return P(q, f"{px+py}!/({px}!{py}!)×{m-px+n-py}!/({m-px}!{n-py}!)", f"{a}가지", "최단 경로", grid_svg(m, n, via=(px, py)))


def st3_4(r):
    m, n = r.randint(3, 6), r.randint(2, 4)
    px, py = r.randint(1, m - 1), r.randint(1, n - 1)
    via = comb(px + py, px) * comb(m - px + n - py, m - px)
    tot = comb(m + n, m)
    q = "그림과 같은 바둑판 모양의 길에서 × 표시한 교차로가 공사 중이라 지나갈 수 없습니다. A에서 B까지 가장 짧은 거리로 가는 방법의 수를 구하세요."
    return P(q, f"{m+n}!/({m}!{n}!)-(× 지나는 경우 {via})", f"{tot - via}가지", "최단 경로", grid_svg(m, n, block=(px, py)))


def st3_5(r):
    while True:
        cards = [r.randint(1, 4) for _ in range(r.randint(5, 6))]
        if len(set(cards)) >= 2 and len(set(cards)) < len(cards):
            break
    cards.sort()
    allp = set(permutations(cards))
    c = r.randint(0, 1)
    shown = ", ".join(map(str, cards))
    if c == 0:
        ans = len(allp)
        q = f"숫자 카드 {shown}를 모두 한 번씩 사용하여 만들 수 있는 {len(cards)}자리 자연수의 개수를 구하세요."
        dn = "×".join(f"{cards.count(v)}!" for v in sorted(set(cards)) if cards.count(v) > 1)
        return P(q, f"{len(cards)}!/({dn})", f"{ans}개", "같은 것 순열")
    d = r.choice(cards)
    ans = sum(1 for p in allp if p[0] == d and p[-1] == d) if cards.count(d) >= 2 else sum(1 for p in allp if p[0] == d)
    if cards.count(d) >= 2:
        q = f"숫자 카드 {shown}를 모두 사용하여 {len(cards)}자리 자연수를 만들 때, 양 끝이 모두 {d}인 수의 개수를 구하세요."
    else:
        q = f"숫자 카드 {shown}를 모두 사용하여 {len(cards)}자리 자연수를 만들 때, 맨 앞자리가 {d}인 수의 개수를 구하세요."
    q = q.replace(f"{cards[-1]}를", J(cards[-1], "을를"))
    return P(q, "남은 카드를 같은 것이 있는 순열로 나열", f"{ans}개", "같은 것 순열")


def st3_6(r):
    n = r.randint(5, 8)
    k = r.choice([2, 3])
    who = "A, B, C" if k == 3 else "A, B"
    if r.random() < 0.5:
        q = f"{n}명이 한 줄로 설 때, {who}가 이 순서대로 서는 방법의 수를 구하세요. (서로 이웃하지 않아도 됩니다.)"
    else:
        q = f"서로 다른 책 {n}권을 책꽂이에 일렬로 꽂을 때, 시리즈 {who}권이 이 순서대로 꽂히는 방법의 수를 구하세요."
    return P(q, f"{n}!/{k}!", f"{N(factorial(n)//factorial(k))}가지", "순서 정해짐")


# ---------- Part 4 중복조합 ----------
def st4_1(r):
    n, k = r.randint(3, 6), r.randint(2, 6)
    st = r.choice([(f"음료 {n}종류", f"{k}병"), (f"아이스크림 {n}종류", f"{k}개"), (f"빵 {n}종류", f"{k}개")])
    q = f"가게에 {st[0]}가 충분히 많이 있습니다. 같은 종류를 여러 개 골라도 될 때, {st[1]}를 사는 방법의 수를 구하세요."
    q = q.replace(f"{st[0]}가", J(st[0], "이가"))
    return P(q, f"{n}H{k}={n+k-1}C{k}", f"{comb(n+k-1, k)}가지", "중복조합")


def st4_2(r):
    v = r.choice([3, 4]); k = r.randint(4, 12)
    vs = "x+y+z" if v == 3 else "x+y+z+w"
    if r.random() < 0.5:
        q = f"방정식 {vs}={k}를 만족하는 음이 아닌 정수해의 개수를 구하세요."
        q = q.replace(f"={k}를", "=" + J(k, "을를"))
        return P(q, f"{v}H{k}={v+k-1}C{k}", f"{comb(v+k-1, k)}개", "정수해 개수")
    q = f"방정식 {vs}={k}를 만족하는 자연수해의 개수를 구하세요."
    q = q.replace(f"={k}를", "=" + J(k, "을를"))
    return P(q, f"{v}H{k-v}={k-1}C{k-v}", f"{comb(k-1, v-1)}개", "정수해 개수")


def st4_3(r):
    n = r.randint(3, 5); k = r.randint(n + 1, 12)
    st = r.choice(["사탕", "초콜릿", "공책"])
    if r.random() < 0.5:
        q = f"같은 {st} {k}개를 학생 {n}명에게 나누어 줄 때, 한 개도 받지 못하는 학생이 있어도 되는 방법의 수를 구하세요."
        return P(q, f"{n}H{k}={n+k-1}C{k}", f"{comb(n+k-1, k)}가지", "중복조합")
    q = f"같은 {st} {k}개를 학생 {n}명에게 나누어 줄 때, 모든 학생이 적어도 1개씩 받는 방법의 수를 구하세요."
    return P(q, f"먼저 1개씩 → {n}H{k-n}={k-1}C{k-n}", f"{comb(k-1, n-1)}가지", "중복조합")


def st4_4(r):
    v = r.choice([3, 4]); n = r.randint(3, 9)
    s = "(a+b+c)" if v == 3 else "(a+b+c+d)"
    q = f"다항식 {s}{'<sup>'+str(n)+'</sup>'}{J(n, '을를')[len(str(n)):]} 전개할 때, 서로 다른 항의 개수를 구하세요."
    return P(q, f"{v}H{n}={v+n-1}C{n}", f"{comb(v+n-1, n)}개", "중복조합")


def st4_5(r):
    n, k = r.randint(2, 4), r.randint(5, 12)
    q = f"후보 {n}명이 나온 반장 선거에서 학생 {k}명이 무기명으로 한 표씩 투표할 때, 개표 결과로 나올 수 있는 경우의 수를 구하세요. (기권 없음)"
    return P(q, f"{n}H{k}={n+k-1}C{k}", f"{comb(n+k-1, k)}가지", "중복조합")


FRUITS = [("사과", 1500), ("배", 2500), ("귤", 500), ("복숭아", 2000), ("키위", 1000), ("자두", 800)]


def st4_6(r):
    k = r.randint(3, 4)
    fs = r.sample(FRUITS, k)
    m = r.randint(k + 1, k + 6)
    fig = table_html(["과일"] + [f[0] for f in fs], [["값(원)"] + [N(f[1]) for f in fs]])
    q = f"표의 과일 {k}종류 중에서 {m}개를 사려고 합니다. 각 과일을 적어도 1개씩 포함하도록 사는 방법의 수를 구하세요."
    return P(q, f"{k}H{m-k}={m-1}C{m-k}", f"{comb(m-1, k-1)}가지", "중복조합", fig)


# ---------- Part 5 이항정리 ----------
def term(c, k, var="x"):
    return f"{c}{var}<sup>{k}</sup>"


def st5_1(r):
    n = r.randint(4, 8); a = r.choice([1, 2, 3, -1, -2, -3]); k = r.randint(1, n - 1)
    co = comb(n, k) * a ** (n - k)
    sg = f"+{a}" if a > 0 else f"{a}"
    q = f"(x{sg}){sup(n)}의 전개식에서 x{sup(k) if k > 1 else ''}의 계수를 구하세요."
    return P(q, f"{n}C{k}×({a})^{n-k}", f"{N(co) if co >= 0 else '-' + N(-co)}", "이항계수")


def sup(x):
    return f"<sup>{x}</sup>"


def st5_2(r):
    n = r.randint(3, 6); a = r.choice([2, 3]); b = r.choice([1, -1, 2, -2]); k = r.randint(0, n)
    co = comb(n, k) * a ** k * b ** (n - k)
    sg = f"+{b}" if b > 0 else f"{b}"
    tgt = "상수항을" if k == 0 else (f"x{sup(k) if k > 1 else ''}의 계수를")
    q = f"({a}x{sg}){sup(n)}의 전개식에서 {tgt} 구하세요."
    return P(q, f"{n}C{k}×{a}^{k}×({b})^{n-k}", f"{N(co) if co >= 0 else '-' + N(-co)}", "이항계수")


def st5_3(r):
    while True:
        p, qd = r.choice([(1, 1), (2, 1), (1, 2), (3, 1)])
        n = r.randint(3, 9); c = r.choice([1, 2, -1, -2, 3])
        # (x^p + c/x^q)^n 의 k번째: nCk (x^p)^(n-k) (c x^-q)^k → p(n-k)=qk
        if (p * n) % (p + qd) == 0:
            k = p * n // (p + qd)
            if 0 < k < n:
                break
    co = comb(n, k) * c ** k
    xp = "x" if p == 1 else f"x{sup(p)}"
    xq = "x" if qd == 1 else f"x{sup(qd)}"
    cs = f"+{c if c != 1 else 1}/{xq}" if c > 0 else f"-{-c}/{xq}"
    q = f"({xp}{cs}){sup(n)}의 전개식에서 상수항을 구하세요."
    return P(q, f"{p}({n}-r)={qd}r → r={k}, {n}C{k}×({c})^{k}", f"{co}", "상수항")


def st5_4(r):
    n = r.randint(4, 9)
    st = r.choice([(f"피자 토핑 {n}가지", "토핑"), (f"서로 다른 간식 {n}가지", "간식"), (f"동아리 활동 {n}가지", "활동")])
    c = r.randint(0, 2)
    if c == 0:
        q = f"{st[0]} 중에서 1가지 이상을 고르는 방법의 수를 구하세요."
        return P(q, f"{n}C1+{n}C2+…+{n}C{n}=2^{n}-1", f"{N(2**n-1)}가지", "이항계수 합")
    if c == 1:
        q = f"{st[0]} 중에서 2가지 이상을 고르는 방법의 수를 구하세요."
        return P(q, f"2^{n}-{n}C0-{n}C1", f"{N(2**n-1-n)}가지", "이항계수 합")
    q = f"{st[0]} 중에서 홀수 개를 고르는 방법의 수를 구하세요."
    return P(q, f"{n}C1+{n}C3+…=2^{n-1}", f"{N(2**(n-1))}가지", "이항계수 합")


def st5_5(r):
    k = r.randint(1, 3); n = r.randint(k + 3, 10)
    s = nCr(k, k) + "+" + nCr(k + 1, k) + "+" + nCr(k + 2, k) + "+…+" + nCr(n, k)
    q = f"그림의 파스칼의 삼각형의 성질을 이용하여 {s}의 값을 구하세요."
    return P(q, f"{n+1}C{k+1}", f"{N(comb(n+1, k+1))}", "파스칼 삼각형", pascal_svg())


def st5_6(r):
    a = r.choice([1, 2, 3, 4]); n = r.randint(5, 40)
    base = 10 * a + 1
    rem = pow(base, n, 100)
    assert rem == (10 * a * n + 1) % 100
    st = r.choice([f"{base}{sup(n)}{J(n, '을를')[len(str(n)):]} 100으로 나눈 나머지를 구하세요.",
                   f"이항정리를 이용하여 {base}{sup(n)}의 십의 자리와 일의 자리 숫자로 이루어진 두 자리 수를 구하세요."])
    return P(st, f"({10*a}+1)^{n}=…+{n}C1×{10*a}+1", f"{rem}", "이항정리 활용")


# ---------- Part 6 확률의 뜻과 덧셈정리 ----------
COND = [("합이 {k}", lambda i, j, k: i + j == k, (4, 10)),
        ("합이 {k} 이하", lambda i, j, k: i + j <= k, (3, 6)),
        ("차가 {k}", lambda i, j, k: abs(i - j) == k, (1, 4)),
        ("곱이 {k}의 배수", lambda i, j, k: (i * j) % k == 0, (3, 5)),
        ("합이 {k}의 배수", lambda i, j, k: (i + j) % k == 0, (3, 5))]


def st6_1(r):
    t, f, (lo, hi) = r.choice(COND); k = r.randint(lo, hi)
    c = sum(1 for i in range(1, 7) for j in range(1, 7) if f(i, j, k))
    st = r.choice(["서로 다른 두 주사위를 동시에 던질 때", "주사위 한 개를 두 번 던질 때"])
    q = f"{st}, 나오는 두 눈의 수의 {t.format(k=k)}일 확률을 구하세요."
    return P(q, f"{c}/36", pf(Fraction(c, 36)), "주사위 확률")


def st6_2(r):
    while True:
        n = r.randint(20, 50); a, b = r.sample([2, 3, 4, 5, 6, 7], 2)
        if a < b and math.lcm(a, b) not in (a, b):
            break
    ca, cb, cab = n // a, n // b, n // math.lcm(a, b)
    q = f"1부터 {n}까지의 자연수가 하나씩 적힌 카드 {n}장 중 한 장을 뽑을 때, {a}의 배수 또는 {b}의 배수가 나올 확률을 구하세요."
    return P(q, f"({ca}+{cb}-{cab})/{n}", pf(Fraction(ca + cb - cab, n)), "덧셈정리")


def st6_3(r):
    a, b = r.randint(3, 7), r.randint(2, 5); k = r.choice([2, 3])
    st = r.choice([("남학생", "여학생", "대표"), ("빨간 공", "파란 공", "공"), ("정상 제품", "불량품", "제품")])
    if st[2] == "대표":
        q = f"남학생 {a}명, 여학생 {b}명 중에서 대표 {k}명을 뽑을 때, 여학생이 적어도 1명 뽑힐 확률을 구하세요."
    elif st[2] == "공":
        q = f"주머니에 빨간 공 {a}개, 파란 공 {b}개가 있습니다. 동시에 {k}개를 꺼낼 때, 파란 공이 적어도 1개 나올 확률을 구하세요."
    else:
        q = f"정상 제품 {a}개와 불량품 {b}개가 섞인 상자에서 {k}개를 동시에 꺼낼 때, 불량품이 적어도 1개 나올 확률을 구하세요."
    p = 1 - Fraction(comb(a, k), comb(a + b, k))
    return P(q, f"1-{a}C{k}/{a+b}C{k}", pf(p), "여사건")


def st6_4(r):
    while True:
        n = r.choice([20, 25, 30, 40, 50]); a, b = r.randint(5, n - 5), r.randint(5, n - 5)
        c = r.randint(1, min(a, b) - 1)
        if a + b - c < n:
            break
    st = r.choice([("축구", "야구"), ("수학", "과학"), ("영화 보기", "음악 듣기")])
    if r.random() < 0.5:
        q = f"학생 {n}명 중 {st[0]}를 좋아하는 학생은 {a}명, {st[1]}를 좋아하는 학생은 {b}명, 둘 다 좋아하는 학생은 {c}명입니다. 한 명을 뽑을 때, {st[0]} 또는 {st[1]}를 좋아할 확률은?"
        v = Fraction(a + b - c, n); eq = f"({a}+{b}-{c})/{n}"
    else:
        q = f"학생 {n}명 중 {st[0]}를 좋아하는 학생은 {a}명, {st[1]}를 좋아하는 학생은 {b}명, 둘 다 좋아하는 학생은 {c}명입니다. 한 명을 뽑을 때, 둘 다 좋아하지 않을 확률은?"
        v = 1 - Fraction(a + b - c, n); eq = f"1-({a}+{b}-{c})/{n}"
    q = q.replace("수학를", "수학을").replace("음악 듣기를", "음악 듣기를")
    return P(q, eq, pf(v), "덧셈정리")


def st6_5(r):
    c = r.randint(0, 2)
    while True:
        tot = r.choice([200, 400, 500, 1000]); s = r.randint(tot // 5, tot * 4 // 5)
        M = r.choice([100, 300, 500, 1000, 2000])
        if (M * s) % tot == 0 and s % 10:
            break
    st = [("압정을 던진 결과", "바늘이 위", "바늘이 아래", "던지면 바늘이 위로 향하는"),
          ("병뚜껑을 던진 결과", "앞면", "뒷면", "던지면 앞면이 나오는"),
          ("자유투 연습 결과", "성공", "실패", "던지면 성공하는")][c]
    fig = table_html(["결과", st[1], st[2], "합계"], [["횟수", s, tot - s, tot]])
    q = f"표는 {st[0]}입니다. 이 결과를 이용하면 같은 방법으로 {N(M)}번 {st[3]} 횟수는 약 몇 번으로 예상할 수 있을까요?"
    return P(q, f"{s}/{tot}×{M}", f"{N(M*s//tot)}번", "통계적 확률", fig)


def st6_6(r):
    n = r.randint(4, 8)
    st = r.choice(["A, B를 포함한", "지우와 서준이를 포함한", "두 형제를 포함한"])
    who = {"A, B를 포함한": "A와 B가", "지우와 서준이를 포함한": "지우와 서준이가", "두 형제를 포함한": "두 형제가"}[st]
    if r.random() < 0.5:
        q = f"{st} {n}명이 한 줄로 설 때, {who} 서로 이웃하여 설 확률을 구하세요."
        return P(q, f"{n-1}!×2!/{n}!", pf(Fraction(2, n)), "확률(순열)")
    q = f"{st} {n}명이 한 줄로 설 때, {who} 양 끝에 설 확률을 구하세요."
    return P(q, f"2!×{n-2}!/{n}!", pf(Fraction(2, n * (n - 1))), "확률(순열)")


def st6_7(r):
    a, b, c = r.randint(2, 5), r.randint(2, 5), r.randint(1, 4)
    n = a + b + c
    v = Fraction(comb(a, 2) + comb(b, 2) + comb(c, 2), comb(n, 2))
    q = f"주머니에 빨간 공 {a}개, 노란 공 {b}개, 파란 공 {c}개가 있습니다. 동시에 2개를 꺼낼 때, 두 공의 색이 같을 확률을 구하세요."
    return P(q, f"({a}C2+{b}C2+{c}C2)/{n}C2" if c >= 2 else f"({a}C2+{b}C2)/{n}C2", pf(v), "배반사건")


# ---------- Part 7 조건부확률 ----------
CT = [(("남학생", "여학생"), ("안경 씀", "안경 안 씀"), "학생"),
      (("1학년", "2학년"), ("버스 통학", "걸어서 통학"), "학생"),
      (("남학생", "여학생"), ("A 동아리", "B 동아리"), "학생"),
      (("성인", "청소년"), ("만족", "불만족"), "관람객")]


def st7_1(r):
    (r1, r2), (c1, c2), who = r.choice(CT)
    v = [[r.randint(5, 40) for _ in range(2)] for _ in range(2)]
    fig = table_html(["", c1, c2, "합계"], [[r1, v[0][0], v[0][1], v[0][0] + v[0][1]],
                                         [r2, v[1][0], v[1][1], v[1][0] + v[1][1]],
                                         ["합계", v[0][0] + v[1][0], v[0][1] + v[1][1], sum(map(sum, v))]])
    i, j = r.randint(0, 1), r.randint(0, 1)
    rn, cn = (r1, r2)[i], (c1, c2)[j]
    if r.random() < 0.5:
        q = f"표는 어느 {who}들을 조사한 결과입니다. 한 명을 뽑았더니 {rn}이었을 때, 이 {J(who, '이가')} '{cn}'일 확률을 구하세요."
        num, den = v[i][j], v[i][0] + v[i][1]
    else:
        yy = "였" if not has_bat(cn) else "이었"
        q = f"표는 어느 {who}들을 조사한 결과입니다. 한 명을 뽑았더니 '{cn}'{yy}을 때, 이 {J(who, '이가')} {rn}일 확률을 구하세요."
        num, den = v[i][j], v[0][j] + v[1][j]
    return P(q, f"{num}/{den}", pf(Fraction(num, den)), "조건부확률", fig)


def st7_2(r):
    n = r.randint(6, 15); a = r.randint(2, n - 2)
    st = r.choice(["제비", "복권", "쿠폰"])
    c = r.randint(0, 2)
    pre = f"당첨 {st} {a}개를 포함한 {st} {n}개 중에서 A가 먼저 1개를 뽑고, 이어서 B가 1개를 뽑습니다(뽑은 것은 되돌려 놓지 않음)."
    if c == 0:
        return P(f"{pre} A, B가 모두 당첨될 확률을 구하세요.", f"{a}/{n}×{a-1}/{n-1}", pf(Fraction(a * (a - 1), n * (n - 1))), "곱셈정리")
    if c == 1:
        return P(f"{pre} A는 당첨되지 않고 B만 당첨될 확률을 구하세요.", f"{n-a}/{n}×{a}/{n-1}", pf(Fraction((n - a) * a, n * (n - 1))), "곱셈정리")
    return P(f"{pre} B가 당첨될 확률을 구하세요.", f"{a}/{n}×{a-1}/{n-1}+{n-a}/{n}×{a}/{n-1}", pf(Fraction(a, n)), "곱셈정리")


def st7_3(r):
    while True:
        pa = Fraction(r.randint(1, 9), 10); pab = Fraction(r.randint(1, 9), 20)
        if pab < pa:
            break
    st = r.choice([("비가 올", "비가 오고 버스가 늦을", "비가 온 날 버스가 늦을"),
                   ("학생이 운동부일", "운동부이면서 안경을 쓸", "운동부 학생이 안경을 쓸"),
                   ("손님이 음료를 살", "음료와 빵을 함께 살", "음료를 산 손님이 빵도 살")])
    q = f"{st[0]} 확률이 {pf(pa)}, {st[1]} 확률이 {pf(pab)}입니다. {st[2]} 확률을 구하세요."
    return P(q, f"P(B|A)=P(A∩B)/P(A)=({Fp(pab)})÷({Fp(pa)})", pf(pab / pa), "조건부확률")


def st7_4(r):
    while True:
        a = r.choice([20, 30, 40, 50, 60, 70]); p, qd = r.randint(1, 6), r.randint(1, 6)
        if p != qd:
            break
    b = 100 - a
    fig = table_html(["공장", "생산 비율", "불량률"], [["A", f"{a}%", f"{p}%"], ["B", f"{b}%", f"{qd}%"]])
    v = Fraction(a * p, a * p + b * qd)
    q = "표는 두 공장 A, B에서 만든 제품의 생산 비율과 불량률입니다. 전체 제품 중 하나를 골랐더니 불량품이었을 때, A 공장 제품일 확률을 구하세요."
    if r.random() < 0.4:
        q = "표는 두 공장 A, B에서 만든 제품의 생산 비율과 불량률입니다. 전체 제품 중 하나를 골랐더니 불량품이었을 때, B 공장 제품일 확률을 구하세요."
        v = 1 - v
    return P(q, f"{a}×{p}/({a}×{p}+{b}×{qd})" if "A 공장 제품일" in q else f"{b}×{qd}/({a}×{p}+{b}×{qd})", pf(v), "조건부확률", fig)


def st7_5(r):
    d = r.choice([5, 10, 20]); s = r.choice([80, 90, 95]); f = r.choice([5, 10, 20])
    fig = table_html(["구분", "전체 중 비율", "검사 양성 비율"], [["감염", f"{d}%", f"{s}%"], ["비감염", f"{100-d}%", f"{f}%"]])
    v = Fraction(d * s, d * s + (100 - d) * f)
    st = r.choice(["어떤 질병", "어떤 독감", "어떤 바이러스"])
    q = f"표는 {st}의 감염 비율과 검사 결과입니다. 한 사람이 검사에서 양성이 나왔을 때, 이 사람이 실제로 감염되었을 확률을 구하세요."
    return P(q, f"{d}×{s}/({d}×{s}+{100-d}×{f})", pf(v), "조건부확률", fig)


def st7_6(r):
    a1, b1, a2, b2 = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5), r.randint(1, 5)
    st = r.choice(["동전을 던져 앞면이면 주머니 A, 뒷면이면 주머니 B를 택해", "두 주머니 A, B 중 하나를 임의로 택해"])
    fig = table_html(["주머니", "흰 공", "검은 공"], [["A", a1, b1], ["B", a2, b2]])
    tot = Fraction(1, 2) * Fraction(a1, a1 + b1) + Fraction(1, 2) * Fraction(a2, a2 + b2)
    if r.random() < 0.5:
        q = f"표와 같이 공이 든 두 주머니가 있습니다. {st} 공 1개를 꺼낼 때, 흰 공일 확률을 구하세요."
        return P(q, f"1/2×{a1}/{a1+b1}+1/2×{a2}/{a2+b2}", pf(tot), "확률의 곱셈", fig)
    q = f"표와 같이 공이 든 두 주머니가 있습니다. {st} 공 1개를 꺼냈더니 흰 공이었을 때, 주머니 A에서 꺼냈을 확률은?"
    pa = Fraction(1, 2) * Fraction(a1, a1 + b1)
    return P(q, f"(1/2×{a1}/{a1+b1})÷(흰 공일 확률)", pf(pa / tot), "조건부확률", fig)


# ---------- Part 8 독립사건과 독립시행 ----------
def st8_1(r):
    pa = Fraction(r.randint(1, 9), 10); pb = Fraction(r.randint(1, 4), 5)
    st = r.choice([("양궁 선수 A", "양궁 선수 B", "과녁 중앙을 맞힐"), ("A", "B", "문제를 맞힐"), ("농구 선수 A", "농구 선수 B", "슛을 성공할")])
    pre = f"{st[0]}와 {st[1]}가 {st[2]} 확률은 각각 {pf(pa)}, {pf(pb)}입니다. 두 사람이 한 번씩 할 때,"
    pre = pre.replace("A와", "A와").replace("B가", "B가")
    c = r.randint(0, 2)
    if c == 0:
        return P(f"{pre} 두 사람 모두 성공할 확률을 구하세요.", f"{Fp(pa)}×{Fp(pb)}", pf(pa * pb), "독립사건")
    if c == 1:
        return P(f"{pre} 적어도 한 사람이 성공할 확률을 구하세요.", f"1-(1-{Fp(pa)})(1-{Fp(pb)})", pf(1 - (1 - pa) * (1 - pb)), "독립사건")
    return P(f"{pre} 한 사람만 성공할 확률을 구하세요.", f"{Fp(pa)}×{Fp(1-pb)}+{Fp(1-pa)}×{Fp(pb)}", pf(pa * (1 - pb) + (1 - pa) * pb), "독립사건")


def st8_2(r):
    n = r.randint(3, 6); k = r.randint(1, n - 1)
    ev = r.choice([("3의 배수의 눈", Fraction(1, 3)), ("6의 눈", Fraction(1, 6)), ("짝수의 눈", Fraction(1, 2)), ("4 이상의 눈", Fraction(1, 2))])
    p = ev[1]
    v = comb(n, k) * p ** k * (1 - p) ** (n - k)
    q = f"주사위 한 개를 {n}번 던질 때, {ev[0]}이 정확히 {k}번 나올 확률을 구하세요."
    return P(q, f"{n}C{k}×({Fp(p)})^{k}×({Fp(1-p)})^{n-k}", pf(v), "독립시행")


def st8_3(r):
    n = r.randint(4, 7); k = r.randint(n // 2, n - 1)
    v = sum(comb(n, i) for i in range(k, n + 1)) * Fraction(1, 2 ** n)
    q = f"동전 한 개를 {n}번 던질 때, 앞면이 {k}번 이상 나올 확률을 구하세요."
    return P(q, "(" + "+".join(f"{n}C{i}" for i in range(k, n + 1)) + f")/2^{n}", pf(v), "독립시행")


def st8_4(r):
    p = Fraction(r.randint(1, 4), 5)
    st = r.choice(["자유투 성공률", "양궁 10점 명중률", "서브 성공률"])
    n = 3
    c = r.randint(0, 1)
    if c == 0:
        v = comb(3, 2) * p ** 2 * (1 - p) + p ** 3
        q = f"{st}이 {pf(p)}인 선수가 3번 시도할 때, 2번 이상 성공할 확률을 구하세요."
        return P(q, f"3C2×({Fp(p)})²×{Fp(1-p)}+({Fp(p)})^3", pf(v), "독립시행")
    v = 1 - (1 - p) ** 3
    q = f"{st}이 {pf(p)}인 선수가 3번 시도할 때, 적어도 1번 성공할 확률을 구하세요."
    return P(q, f"1-({Fp(1-p)})^3", pf(v), "독립시행")


def st8_5(r):
    while True:
        p, qd, s, t, k = r.randint(1, 4), r.randint(1, 4), r.randint(1, 4), r.randint(1, 4), r.randint(2, 6)
        a, b, c, x = k * p * s, k * p * t, k * qd * s, k * qd * t
        if len({a, b, c, x}) >= 3 and gcd(gcd(p, qd), 1) == 1:
            break
    rows, cols = r.choice([(("남학생", "여학생"), ("찬성", "반대")), (("1학년", "2학년"), ("급식 만족", "불만족"))])
    fig = table_html(["", cols[0], cols[1]], [[rows[0], a, b], [rows[1], c, "x"]])
    q = f"표는 학생들을 조사한 결과입니다. 한 명을 뽑을 때, '{rows[0]}'인 사건과 '{cols[0]}'인 사건이 서로 독립이 되도록 하는 x의 값을 구하세요."
    return P(q, f"{a}x={b}×{c}", f"{x}", "독립 판정", fig, xdef="빈칸 학생 수 x")


def st8_6(r):
    p = Fraction(r.randint(1, 4), 5) if r.random() < 0.5 else Fraction(r.randint(1, 2), 3)
    st = r.choice(["탁구", "배드민턴", "바둑"])
    if r.random() < 0.5:
        v = p ** 2 + 2 * p ** 2 * (1 - p)
        q = f"A가 B와의 {st} 경기에서 한 판을 이길 확률은 {pf(p)}입니다. 3판 2선승제로 경기할 때 A가 우승할 확률을 구하세요. (비기는 경우 없음)"
        return P(q, f"({Fp(p)})²+2C1×{Fp(p)}×{Fp(1-p)}×{Fp(p)}", pf(v), "독립시행")
    v = comb(4, 3) * p ** 3 * (1 - p)
    q = f"A가 B와의 {st} 경기에서 한 판을 이길 확률은 {pf(p)}입니다. 4판을 할 때 A가 정확히 3판 이길 확률을 구하세요. (비기는 경우 없음)"
    return P(q, f"4C3×({Fp(p)})^3×{Fp(1-p)}", pf(v), "독립시행")


# ---------- Part 9 이산확률분포와 이항분포 ----------
def st9_1(r):
    k = r.randint(3, 4)
    cs = [r.randint(1, 4) for _ in range(k)]
    S_ = sum(cs)
    xs = list(range(k))
    a = Fraction(1, S_)
    E = sum(x * c for x, c in zip(xs, cs)) * a
    fig = table_rows_html([["X"] + xs + ["합계"], ["P(X=x)"] + [("a" if c == 1 else f"{c}a") for c in cs] + [1]])
    if r.random() < 0.4:
        q = "확률변수 X의 확률분포가 표와 같을 때, 상수 a의 값을 구하세요."
        return P(q, "+".join(f"{c}x" if c > 1 else "x" for c in cs) + "=1", pf(a), "확률분포", fig, xdef="a를 x로")
    q = "확률변수 X의 확률분포가 표와 같을 때, X의 평균 E(X)를 구하세요."
    return P(q, "+".join(f"{c}x" if c > 1 else "x" for c in cs) + "=1, " + f"E(X)=ΣxP", pf(E), "평균", fig, xdef="a를 x로")


def st9_2(r):
    while True:
        k = 3
        cs = [r.randint(1, 5) for _ in range(k)]
        S_ = sum(cs)
        if S_ in (4, 5, 6, 8, 10):
            break
    xs = sorted(r.sample(range(0, 7), k))
    ps = [Fraction(c, S_) for c in cs]
    E = sum(x * p for x, p in zip(xs, ps))
    V = sum(x * x * p for x, p in zip(xs, ps)) - E * E
    fig = table_rows_html([["X"] + xs + ["합계"], ["P(X=x)"] + [pf(p) for p in ps] + [1]])
    q = "확률변수 X의 확률분포가 표와 같을 때, X의 분산 V(X)를 구하세요."
    return P(q, f"E(X)={Fp(E)}, V(X)=E(X²)-{{E(X)}}²", pf(V), "분산", fig)


def st9_3(r):
    m, s = r.randint(2, 20), r.randint(1, 6)
    a, b = r.choice([2, 3, 5, 10, -2]), r.randint(-10, 20)
    bs = f"{b:+d}" if b else ""
    c = r.randint(0, 2)
    st = r.choice(["어떤 시험 점수 X", "하루 판매량 X", "확률변수 X"])
    pre = f"{st}의 평균이 {m}, 표준편차가 {s}입니다. Y={a}X{bs}일 때,"
    if c == 0:
        return P(f"{pre} Y의 평균 E(Y)를 구하세요.", f"{a}×{m}{bs}", f"{a*m+b}", "aX+b")
    if c == 1:
        return P(f"{pre} Y의 분산 V(Y)를 구하세요.", f"{a}²×{s}²", f"{a*a*s*s}", "aX+b")
    return P(f"{pre} Y의 표준편차 σ(Y)를 구하세요.", f"|{a}|×{s}", f"{abs(a)*s}", "aX+b")


def st9_4(r):
    ev = r.choice([("주사위 한 개를 {n}번 던질 때 6의 눈이 나오는 횟수", Fraction(1, 6), 6),
                   ("동전 한 개를 {n}번 던질 때 앞면이 나오는 횟수", Fraction(1, 2), 2),
                   ("성공률이 {p}인 자유투를 {n}번 던질 때 성공 횟수", Fraction(r.randint(1, 4), 5), 5)])
    n = ev[2] * r.randint(2, 20)
    p = ev[1]
    t = ev[0].format(n=n, p=pf(p))
    E, V = n * p, n * p * (1 - p)
    q = f"{t}를 확률변수 X라 할 때, X의 평균과 분산을 구하세요."
    return P(q, f"E(X)={n}×{Fp(p)}, V(X)={n}×{Fp(p)}×{Fp(1-p)}", f"평균 {pf(E)}, 분산 {pf(V)}", "이항분포")


def st9_5(r):
    p = r.choice([Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5), Fraction(2, 3), Fraction(3, 4), Fraction(2, 5)])
    n = p.denominator * r.randint(2, 20)
    E, V = n * p, n * p * (1 - p)
    q = f"확률변수 X가 이항분포 B(n, p)를 따르고, E(X)={pf(E)}, V(X)={pf(V)}일 때, n과 p의 값을 구하세요."
    return P(q, f"np={Fp(E)}, np(1-p)={Fp(V)} → 1-p={Fp(V/E)}", f"n={n}, p={pf(p)}", "이항분포")


def st9_6(r):
    c = r.randint(0, 1)
    if c == 0:
        a, b, cc = r.choice([600, 1200, 1800, 3000]), r.choice([300, 600, 900]), r.choice([0, 60, 120])
        fig = table_html(["나온 눈", "1", "2, 3", "4, 5, 6"], [["상금(원)", N(a), N(b), N(cc)]])
        E = Fraction(a, 6) + Fraction(2 * b, 6) + Fraction(3 * cc, 6)
        q = "주사위 한 개를 던져 나온 눈에 따라 표와 같이 상금을 받는 게임이 있습니다. 이 게임에서 받는 상금의 기댓값은 몇 원일까요?"
        return P(q, f"{a}×1/6+{b}×2/6+{cc}×3/6", f"{N(int(E)) if E.denominator == 1 else F(E)}원", "기댓값", fig)
    a, b, cc = r.choice([400, 800, 1200, 2000]), r.choice([200, 400, 600]), r.choice([0, 100, 200])
    fig = table_html(["앞면의 수", "2", "1", "0"], [["상금(원)", N(a), N(b), N(cc)]])
    E = Fraction(a, 4) + Fraction(2 * b, 4) + Fraction(cc, 4)
    q = "동전 2개를 동시에 던져 나온 앞면의 수에 따라 표와 같이 상금을 받습니다. 받는 상금의 기댓값은 몇 원일까요?"
    return P(q, f"{a}×1/4+{b}×2/4+{cc}×1/4", f"{N(int(E)) if E.denominator == 1 else F(E)}원", "기댓값", fig)


def st9_7(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    n = a + b
    dist = {k: Fraction(comb(a, k) * comb(b, 2 - k), comb(n, 2)) for k in range(3)}
    E = sum(k * p for k, p in dist.items())
    st = r.choice([("빨간 공", "흰 공", "주머니"), ("당첨 쿠폰", "꽝 쿠폰", "상자")])
    q = f"{st[2]}에 {st[0]} {a}개, {st[1]} {b}개가 있습니다. 동시에 2개를 꺼낼 때 나오는 {st[0]}의 개수를 X라 할 때, E(X)를 구하세요."
    return P(q, f"0×{Fp(dist[0])}+1×{Fp(dist[1])}+2×{Fp(dist[2])}", pf(E), "평균")


# ---------- Part 10 정규분포와 통계적 추정 ----------
ZT = {"0.5": Decimal("0.1915"), "1.0": Decimal("0.3413"), "1.5": Decimal("0.4332"),
      "2.0": Decimal("0.4772"), "2.5": Decimal("0.4938")}


def ztab(keys):
    keys = sorted(set(keys), key=Decimal)
    return table_html(["z", "P(0≤Z≤z)"], [[k, str(ZT[k])] for k in keys])


def zkeys(r, n):
    ks = r.sample(list(ZT), n)
    extra = [k for k in ZT if k not in ks]
    return ks, ztab(ks + r.sample(extra, 1))


NS = [("어느 학교 학생들의 키", "cm", 160, 175, "학생 한 명을 뽑을 때 키가"),
      ("어느 농장 사과의 무게", "g", 280, 320, "사과 하나를 고를 때 무게가"),
      ("어느 학교 학생들의 통학 시간", "분", 30, 50, "학생 한 명을 뽑을 때 통학 시간이"),
      ("어느 시험의 점수", "점", 60, 75, "응시자 한 명을 뽑을 때 점수가"),
      ("어느 반 학생들의 하루 운동 시간", "분", 40, 60, "학생 한 명을 뽑을 때 운동 시간이")]


def st10_1(r):
    st = r.choice(NS)
    m = r.randint(st[2], st[3]); s = 2 * r.randint(2, 6)
    (k,), fig = zkeys(r, 1)
    z = Decimal(k); a = m + z * s
    c = r.randint(0, 3)
    if c == 0:
        cond, v = f"{D(a)}{st[1]} 이하", Decimal("0.5") + ZT[k]
    elif c == 1:
        cond, v = f"{D(a)}{st[1]} 이상", Decimal("0.5") - ZT[k]
    elif c == 2:
        a = m - z * s
        cond, v = f"{D(a)}{st[1]} 이하", Decimal("0.5") - ZT[k]
    else:
        a = m - z * s
        cond, v = f"{D(a)}{st[1]} 이상", Decimal("0.5") + ZT[k]
    q = f"{J(st[0], '은는')} 평균 {m}{st[1]}, 표준편차 {s}{st[1]}인 정규분포를 따릅니다. {st[4]} {cond}일 확률은 몇 %일까요?"
    return P(q, f"Z=(X-{m})/{s}, z={'-' if c >= 2 else ''}{k}", pct(v), "정규분포", fig)


def st10_2(r):
    st = r.choice(NS)
    m = r.randint(st[2], st[3]); s = 2 * r.randint(2, 6)
    (k1, k2), fig = zkeys(r, 2)
    z1, z2 = Decimal(k1), Decimal(k2)
    if r.random() < 0.5:
        a, b = m - z1 * s, m + z2 * s
        v = ZT[k1] + ZT[k2]
        eq = f"P(-{k1}≤Z≤{k2})"
    else:
        lo, hi = sorted([k1, k2], key=Decimal)
        a, b = m + Decimal(lo) * s, m + Decimal(hi) * s
        v = ZT[hi] - ZT[lo]
        eq = f"P({lo}≤Z≤{hi})"
    q = f"{J(st[0], '은는')} 평균 {m}{st[1]}, 표준편차 {s}{st[1]}인 정규분포를 따릅니다. {st[4]} {D(a)}{st[1]} 이상 {D(b)}{st[1]} 이하일 확률은 몇 %일까요?"
    return P(q, eq, pct(v), "정규분포", fig)


def st10_3(r):
    m = r.randint(55, 75); s = r.randint(4, 12)
    (k,), fig = zkeys(r, 1)
    top = (Decimal("0.5") - ZT[k]) * 100
    cut = m + Decimal(k) * s
    st = r.choice(["수학 시험", "체력 평가", "영어 듣기 평가"])
    q = f"{st} 점수는 평균 {m}점, 표준편차 {s}점인 정규분포를 따릅니다. 상위 {D(top)}% 안에 들려면 최소 몇 점을 받아야 할까요? (표 이용)"
    return P(q, f"P(Z≥z)={D(top/100)} → z={k}, {m}+{k}×{s}", f"{D(cut)}점", "정규분포 활용", fig)


def st10_4(r):
    n = r.choice([4, 9, 16, 25, 36, 49, 64, 100])
    sq = math.isqrt(n)
    s = sq * r.randint(1, 4) if sq <= 5 else sq * r.choice([1, 2])
    m = r.randint(20, 200)
    st = r.choice([("과자 한 봉지의 무게", "g"), ("학생의 하루 휴대폰 사용 시간", "분"), ("전구의 수명", "시간")])
    c = r.randint(0, 1)
    pre = f"{st[0]}는 평균 {m}{st[1]}, 표준편차 {s}{st[1]}인 정규분포를 따릅니다. 크기가 {n}인 표본을 임의추출할 때,"
    pre = pre.replace("시간는", "시간은").replace("수명는", "수명은")
    if c == 0:
        return P(f"{pre} 표본평균 X̄의 평균과 표준편차를 구하세요.", f"E(X̄)={m}, σ(X̄)={s}/√{n}", f"평균 {m}{st[1]}, 표준편차 {s//sq}{st[1]}", "표본평균")
    return P(f"{pre} 표본평균 X̄의 분산 V(X̄)를 구하세요.", f"V(X̄)={s}²/{n}", pf(Fraction(s * s, n)), "표본평균")


def st10_5(r):
    n = r.choice([4, 9, 16, 25, 36])
    sq = math.isqrt(n)
    s = sq * r.randint(1, 4)
    m = r.randint(50, 300)
    (k,), fig = zkeys(r, 1)
    d = Decimal(k) * (s // sq)
    st = r.choice([("음료 한 병의 용량", "mL"), ("빵 한 개의 무게", "g"), ("택배 상자 한 개의 무게", "g")])
    if r.random() < 0.5:
        cond, v = f"{D(m + d)}{st[1]} 이상", Decimal("0.5") - ZT[k]
    else:
        cond, v = f"{D(m - d)}{st[1]} 이상", Decimal("0.5") + ZT[k]
    q = f"{st[0]}은 평균 {m}{st[1]}, 표준편차 {s}{st[1]}인 정규분포를 따릅니다. {n}개를 임의추출할 때, 표본평균이 {cond}일 확률은 몇 %일까요?"
    q = q.replace("무게은", "무게는")
    return P(q, f"σ(X̄)={s}/√{n}={s//sq}, z=±{k}", pct(v), "표본평균", fig)


def st10_6(r):
    while True:
        n = r.choice([16, 25, 36, 49, 64, 100, 144, 400])
        sig = r.randint(2, 30)
        sd = Decimal(sig) / math.isqrt(n)
        if (sd * 10) == int(sd * 10):
            break
    conf, z = r.choice([("95", Decimal("1.96")), ("99", Decimal("2.58"))])
    xb = Decimal(r.randint(300, 1800)) / 10
    h = z * sd
    st = r.choice([("고등학생의 하루 수면 시간은", "분", "명"), ("어느 과수원 귤 한 개의 무게는", "g", "개"), ("어느 도시 가구의 한 달 통신비는", "천 원", "가구")])
    if st[1] == "분":
        xb = Decimal(r.randint(360, 480)) + Decimal(r.randint(0, 9)) / 10
    fig = table_html(["", "값"], [["P(|Z|≤1.96)", "0.95"], ["P(|Z|≤2.58)", "0.99"]])
    q = f"{st[0]} 표준편차가 {sig}{st[1]}인 정규분포를 따릅니다. {n}{J(st[2], '을를')} 임의추출한 표본평균이 {D(xb)}{st[1]}일 때, 모평균 m의 신뢰도 {conf}% 신뢰구간을 구하세요."
    return P(q, f"{D(xb)}±{z}×{sig}/√{n}", f"{D(xb - h)}≤m≤{D(xb + h)}", "신뢰구간", fig)


def st10_7(r):
    while True:
        sig = r.choice([5, 10, 15, 20, 25, 30]); t = r.randint(3, 20)
        if (196 * sig) % t == 0:
            E = Decimal(196 * sig) / Decimal(100 * t)
            break
    st = r.choice(["어느 제품의 무게", "학생들의 등교 시간", "어느 지역의 강수량"])
    fig = table_html(["", "값"], [["P(|Z|≤1.96)", "0.95"]])
    if r.random() < 0.5:
        q = f"{st}는 표준편차가 {sig}인 정규분포를 따릅니다. 모평균의 신뢰도 95% 신뢰구간의 길이가 {D(2*E)} 이하가 되게 하는 표본의 크기 n의 최솟값은?"
        eq = f"2×1.96×{sig}/√n≤{D(2*E)} → √n≥{t}"
    else:
        q = f"{st}는 표준편차가 {sig}인 정규분포를 따릅니다. 신뢰도 95%로 모평균을 추정할 때, 오차의 한계가 {D(E)} 이하가 되는 표본의 크기 n의 최솟값은?"
        eq = f"1.96×{sig}/√n≤{D(E)} → √n≥{t}"
    q = q.replace("시간는", "시간은").replace("강수량는", "강수량은")
    return P(q, eq, f"{t*t}", "표본의 크기", fig, xdef="표본 크기 n")


UNITS = [
    ("원순열", "n명이 원형으로 앉으면 (n-1)! — 한 명을 고정!", [st1_1, st1_2, st1_3, st1_4, st1_5, st1_6]),
    ("중복순열", "n개 중 중복 허용 r개 나열은 nʳ (nΠr)", [st2_1, st2_2, st2_3, st2_4, st2_5, st2_6]),
    ("같은 것이 있는 순열", "n!÷(같은 것 개수)!, 최단 경로는 →, ↑ 나열", [st3_1, st3_2, st3_3, st3_4, st3_5, st3_6]),
    ("중복조합", "nHr=n+r-1Cr, '적어도 1개'는 먼저 1개씩 주기", [st4_1, st4_2, st4_3, st4_4, st4_5, st4_6]),
    ("이항정리", "(a+b)ⁿ의 일반항 nCr aⁿ⁻ʳbʳ", [st5_1, st5_2, st5_3, st5_4, st5_5, st5_6]),
    ("확률의 뜻과 덧셈정리", "P(A∪B)=P(A)+P(B)-P(A∩B), 적어도는 여사건", [st6_1, st6_2, st6_3, st6_4, st6_5, st6_6, st6_7]),
    ("조건부확률", "P(B|A)=P(A∩B)÷P(A), 표에서는 '주어진 줄'만 보기", [st7_1, st7_2, st7_3, st7_4, st7_5, st7_6]),
    ("독립사건과 독립시행", "독립이면 P(A∩B)=P(A)P(B), 독립시행은 nCr pʳqⁿ⁻ʳ", [st8_1, st8_2, st8_3, st8_4, st8_5, st8_6]),
    ("이산확률분포와 이항분포", "E(X)=Σxp, V(X)=E(X²)-{E(X)}², B(n,p)는 np", [st9_1, st9_2, st9_3, st9_4, st9_5, st9_6, st9_7]),
    ("정규분포와 통계적 추정", "Z=(X-m)/σ로 표준화! 신뢰구간 x̄±1.96σ/√n", [st10_1, st10_2, st10_3, st10_4, st10_5, st10_6, st10_7]),
]
