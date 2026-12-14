# 초등 1-2 문장제 템플릿 (2022 개정: 100까지의 수, 덧셈과 뺄셈, 모양과 시각, 규칙 찾기)
import math
from common import *

ITEMS = [("사탕", "개"), ("구슬", "개"), ("사과", "개"), ("연필", "자루"), ("색종이", "장"),
         ("딱지", "장"), ("귤", "개"), ("쿠키", "개"), ("스티커", "장"), ("공책", "권")]


def it(r):
    return r.choice(ITEMS)


def K(n, u, p):
    return J(f"{n}{u}", p)


def RO(w):
    """'으로/로' (ㄹ 받침 뒤는 '로')"""
    w = str(w); ch = w[-1]
    if ch.isdigit():
        return w + ("으로" if ch in "036" else "로")
    if "가" <= ch <= "힣" and (ord(ch) - 0xAC00) % 28 == 8:
        return w + "로"
    return J(w, "으로")


def clock_svg(h, m):
    s = ['<svg viewBox="0 0 70 70" class="fig" style="width:24mm">',
         f'<circle cx="35" cy="35" r="32" fill="#fff" stroke="{DEEP}" stroke-width="2"/>']
    for k in range(1, 13):
        a = math.radians(k * 30)
        s.append(f'<text x="{35+25*math.sin(a):.1f}" y="{35-25*math.cos(a)+3:.1f}" font-size="8" text-anchor="middle" fill="#333">{k}</text>')
    for k in range(60):
        if k % 5:
            a = math.radians(k * 6)
            s.append(f'<circle cx="{35+30*math.sin(a):.1f}" cy="{35-30*math.cos(a):.1f}" r="0.5" fill="#999"/>')
    ah = math.radians((h % 12) * 30 + m * 0.5); am = math.radians(m * 6)
    s.append(f'<line x1="35" y1="35" x2="{35+15*math.sin(ah):.1f}" y2="{35-15*math.cos(ah):.1f}" stroke="{CHAR}" stroke-width="3" stroke-linecap="round"/>')
    s.append(f'<line x1="35" y1="35" x2="{35+23*math.sin(am):.1f}" y2="{35-23*math.cos(am):.1f}" stroke="{RED}" stroke-width="1.8" stroke-linecap="round"/>')
    s.append(f'<circle cx="35" cy="35" r="2" fill="{CHAR}"/></svg>')
    return "".join(s)


def tm(h, m):
    return f"{h}시" if m == 0 else f"{h}시 {m}분"


# ---------- Part 1 100까지의 수 (몇십·묶음과 낱개) ----------
def g12_1_1(r):
    k = r.randint(6, 9)
    s = r.choice([("달걀", "개", "판"), ("귤", "개", "봉지"), ("색종이", "장", "묶음")])
    return P(f"{J(s[0],'이가')} 10{s[1]}씩 {k}{s[2]} 있습니다. {J(s[0],'은는')} 모두 몇 {s[1]}일까요?",
             f"10씩 {k}묶음 → {10*k}", f"{10*k}{s[1]}", "몇십")


def g12_1_2(r):
    a = r.randint(5, 9); b = r.randint(1, 9)
    s = r.choice([("밤", "개", "봉지"), ("연필", "자루", "상자"), ("딱지", "장", "묶음"), ("구슬", "개", "통")])
    return P(f"{J(s[0],'이가')} 10{s[1]}씩 {J(f'{a}{s[2]}','과와')} 낱개 {J(f'{b}{s[1]}','이가')} 있습니다. {J(s[0],'은는')} 모두 몇 {s[1]}일까요?",
             f"10씩 {a}묶음과 낱개 {b} → {10*a+b}", f"{10*a+b}{s[1]}", "묶음과 낱개")


def g12_1_3(r):
    n = r.randint(51, 99); a, b = divmod(n, 10)
    s = r.choice(["사탕", "구슬", "단추"])
    return P(f"{s} {n}개를 한 봉지에 10개씩 담으려고 합니다. 몇 봉지에 담고, 몇 개가 남을까요?",
             f"{n} → 10씩 {a}묶음, 낱개 {b}", f"{a}봉지, {b}개", "묶음과 낱개")


def g12_1_4(r):
    n = r.choice([x for x in range(51, 100) if x % 10]); a, b = divmod(n, 10)
    return P(f"구슬 {n}개를 10개씩 묶었습니다. 한 묶음을 더 만들려면 구슬이 몇 개 더 있어야 할까요?",
             f"{n} → 10씩 {a}묶음, 낱개 {b} → 10-{b}={10-b}", f"{10-b}개", "10 만들기")


def g12_1_5(r):
    ns = nm(r, 3); v = r.sample(range(5, 10), 3); w = [r.randint(0, 9) for _ in range(3)]
    k = r.randrange(3); n = 10 * v[k] + w[k]
    return P(f"친구들이 모은 칭찬 스티커를 표로 나타냈습니다. {J(ns[k],'이가')} 모은 스티커는 몇 장일까요?",
             f"10씩 {v[k]}묶음과 낱개 {w[k]} → {n}", f"{n}장", "표 읽기",
             table_html(["이름", "10장 묶음", "낱개"], [[ns[i], v[i], w[i]] for i in range(3)]))


def g12_1_6(r):
    k = r.randint(6, 9); a = nm(r)
    if r.random() < 0.5:
        return P(f"{J(a,'은는')} 동전 모으기를 합니다. 10원짜리 동전 {k}개는 모두 몇 원일까요?",
                 f"10이 {k}개 → {10*k}", f"{10*k}원", "몇십")
    return P(f"{J(a,'은는')} 사탕 {10*k}개를 한 봉지에 10개씩 담았습니다. 몇 봉지가 될까요?",
             f"{10*k} → 10씩 {k}묶음", f"{k}봉지", "몇십")


# ---------- Part 2 100까지의 수 (순서·크기·짝수와 홀수) ----------
def g12_2_1(r):
    a, b = nm(r, 2); x, y = r.sample(range(51, 100), 2)
    s = r.choice(["줄넘기를", "제기차기를", "훌라후프를"])
    more = r.random() < 0.5
    w = (a if x > y else b) if more else (a if x < y else b)
    return P(f"{s} {J(a,'은는')} {x}번, {J(b,'은는')} {y}번 했습니다. 누가 더 {'많이' if more else '적게'} 했을까요?",
             f"{x}{'>' if x>y else '<'}{y}", w, "크기 비교")


def g12_2_2(r):
    v = r.sample(range(50, 100), 3)
    big = r.random() < 0.5
    ns = nm(r, 3)
    w = ns[v.index(max(v) if big else min(v))]
    return P(f"밤 줍기에서 {J(ns[0],'은는')} {v[0]}개, {J(ns[1],'은는')} {v[1]}개, {J(ns[2],'은는')} {v[2]}개를 주웠습니다. 가장 {'많이' if big else '적게'} 주운 사람은 누구일까요?",
             ">".join(map(str, sorted(v, reverse=True))), w, "가장 큰 수")


def g12_2_3(r):
    n = r.randint(11, 99)
    s = r.choice([("우리 반 학생", "명"), ("상자에 든 사과", "개"), ("주차장의 자동차", "대")])
    ev = "짝수" if n % 2 == 0 else "홀수"
    return P(f"{J(s[0],'은는')} {n}{s[1]}입니다. 둘씩 짝을 지으면 남는 것이 {'없' if n%2==0 else '있'}습니다. {J(n,'은는')} 짝수일까요, 홀수일까요?",
             f"{n}의 일의 자리 {n%10} → {ev}", ev, "짝수와 홀수")


def g12_2_4(r):
    a = r.randint(50, 90); b = a + r.randint(5, 9)
    ev = r.choice(["짝수", "홀수"])
    lst = [x for x in range(a, b + 1) if (x % 2 == 0) == (ev == "짝수")]
    return P(f"{a}부터 {b}까지의 수 중에서 {J(ev,'은는')} 모두 몇 개일까요?",
             f"{', '.join(map(str, lst))} → {len(lst)}개", f"{len(lst)}개", "짝수와 홀수")


def g12_2_5(r):
    x = r.randint(50, 98)
    c = r.randrange(3)
    if c == 0:
        return P(f"{J(x,'과와')} {x+2} 사이에 있는 수는 무엇일까요?", f"{x}, □, {x+2} → {x+1}", f"{x+1}", "사이의 수")
    if c == 1:
        return P(f"번호표를 뽑았더니 {x}번이었습니다. 바로 다음 사람의 번호는 몇 번일까요?", f"{x}보다 1 큰 수 → {x+1}", f"{x+1}번", "1 큰 수")
    if r.random() < 0.3:
        return P("99보다 1 큰 수는 무엇일까요? 읽어 보세요.", "99보다 1 큰 수 → 100", "100(백)", "수의 순서")
    return P(f"{J(nm(r),'은는')} 사물함 {x}번을 씁니다. 바로 앞 번호 사물함은 몇 번일까요?", f"{x}보다 1 작은 수 → {x-1}", f"{x-1}번", "1 작은 수")


def g12_2_6(r):
    ns = nm(r, 3); v = r.sample(range(51, 100), 3)
    big = r.random() < 0.5
    w = ns[v.index(max(v) if big else min(v))]
    return P(f"세 친구의 줄넘기 기록을 표로 나타냈습니다. 줄넘기를 가장 {'많이' if big else '적게'} 한 사람은 누구일까요?",
             ">".join(map(str, sorted(v, reverse=True))), w, "표 읽기",
             table_html(["이름"] + ns, [["횟수(번)"] + v]))


# ---------- Part 3 덧셈 (받아올림 없음) ----------
def nc_add(r, lo=11, hi=89, one=False):
    while True:
        a = r.randint(lo, hi)
        b = r.randint(1, 9) if one else r.randint(11, 88)
        if a % 10 + b % 10 <= 9 and a + b <= 99 and (one or a // 10 + b // 10 <= 9):
            return a, b


def g12_3_1(r):
    a = nm(r); (i, u) = it(r); x, y = nc_add(r, 11, 94, one=True)
    return P(f"{J(a,'은는')} {i} {K(x,u,'을를')} 가지고 있었습니다. {K(y,u,'을를')} 더 받았습니다. {J(i,'은는')} 모두 몇 {u}일까요?",
             f"{x}+{y}={x+y}", f"{x+y}{u}", "늘어나기")


def g12_3_2(r):
    a, b = nm(r, 2); x, y = nc_add(r)
    s = r.choice([("줄넘기를", "번"), ("윗몸 일으키기를", "번"), ("딱지를", "장 모았습니다")])
    if s[1] == "번":
        return P(f"{s[0]} {J(a,'은는')} {x}번, {J(b,'은는')} {y}번 했습니다. 두 사람은 모두 몇 번 했을까요?",
                 f"{x}+{y}={x+y}", f"{x+y}번", "합치기")
    return P(f"{J(a,'은는')} 딱지를 {x}장, {J(b,'은는')} {y}장 모았습니다. 두 사람이 모은 딱지는 모두 몇 장일까요?",
             f"{x}+{y}={x+y}", f"{x+y}장", "합치기")


def g12_3_3(r):
    x = r.randint(1, 8) * 10; y = r.randint(1, 9 - x // 10) * 10
    s = r.choice([("빨간 색종이", "파란 색종이", "장"), ("흰 우유", "초코 우유", "개"), ("남학생", "여학생", "명")])
    return P(f"{s[0]} {K(x,s[2],'과와')} {s[1]} {K(y,s[2],'이가')} 있습니다. 모두 몇 {s[2]}일까요?",
             f"{x}+{y}={x+y}", f"{x+y}{s[2]}", "몇십 더하기")


def g12_3_4(r):
    x, y = nc_add(r, 20, 80)
    s = r.choice([("버스에", "명이 타고 있었습니다", "명이 더 탔습니다", "명"),
                  ("도서관에", "명이 있었습니다", "명이 더 들어왔습니다", "명"),
                  ("주차장에 차가", "대 있었습니다", "대가 더 들어왔습니다", "대")])
    return P(f"{s[0]} {x}{s[1]}. {y}{s[2]}. 모두 몇 {s[3]}일까요?",
             f"{x}+{y}={x+y}", f"{x+y}{s[3]}", "늘어나기")


def g12_3_5(r):
    labs = r.sample(["1반", "2반", "3반", "4반"], 3)
    while True:
        v = [r.randint(11, 48) for _ in range(3)]
        i, j = r.sample(range(3), 2)
        if v[i] % 10 + v[j] % 10 <= 9 and len(set(v)) == 3:
            break
    return P(f"반별로 모은 빈 캔의 수를 그래프로 나타냈습니다. {J(labs[i],'과와')} {labs[j]}에서 모은 캔은 모두 몇 개일까요?",
             f"{v[i]}+{v[j]}={v[i]+v[j]}", f"{v[i]+v[j]}개", "그래프 읽기",
             bar_svg(labs, v, "개", "모은 빈 캔"))


def g12_3_6(r):
    x, y = nc_add(r)
    return P(f"{x}보다 {y}만큼 더 큰 수는 무엇일까요?",
             f"{x}+{y}={x+y}", f"{x+y}", "더 큰 수")


# ---------- Part 4 뺄셈 (받아내림 없음) ----------
def nc_sub(r, one=False):
    while True:
        a = r.randint(20, 99)
        b = r.randint(1, 9) if one else r.randint(10, a - 1)
        if a % 10 >= b % 10 and a - b > 0:
            return a, b


def g12_4_1(r):
    a = nm(r); (i, u) = it(r); x, y = nc_sub(r, one=True)
    act = "동생에게 주었습니다" if i not in ("사탕", "쿠키", "귤", "사과") else r.choice(["먹었습니다", "동생에게 주었습니다"])
    return P(f"{J(a,'은는')} {i} {K(x,u,'을를')} 가지고 있었습니다. 그중 {K(y,u,'을를')} {act}. 남은 {J(i,'은는')} 몇 {u}일까요?",
             f"{x}-{y}={x-y}", f"{x-y}{u}", "덜어내기")


def g12_4_2(r):
    a, b = nm(r, 2); x, y = nc_sub(r)
    s = r.choice([("줄넘기를", "번", "했습니다", "했을까요"), ("동화책을", "쪽", "읽었습니다", "읽었을까요"), ("훌라후프를", "번", "돌렸습니다", "돌렸을까요")])
    return P(f"{s[0]} {J(a,'은는')} {x}{s[1]}, {J(b,'은는')} {y}{s[1]} {s[2]}. {J(a,'은는')} {b}보다 몇 {s[1]} 더 많이 {s[3]}?",
             f"{x}-{y}={x-y}", f"{x-y}{s[1]}", "비교하기")


def g12_4_3(r):
    x = r.randint(3, 9) * 10; y = r.randint(1, x // 10 - 1) * 10
    s = r.choice([("색종이", "장", "썼습니다"), ("귤", "개", "팔았습니다"), ("스티커", "장", "붙였습니다")])
    return P(f"{s[0]} {K(x,s[1],'이가')} 있었습니다. 그중 {K(y,s[1],'을를')} {s[2]}. 남은 {J(s[0],'은는')} 몇 {s[1]}일까요?",
             f"{x}-{y}={x-y}", f"{x-y}{s[1]}", "몇십 빼기")


def g12_4_4(r):
    x, y = nc_sub(r)
    g = r.choice([("남학생", "여학생", "명", "운동장에 있는 학생은"), ("빨간 꽃", "노란 꽃", "송이", "꽃밭의 꽃은"),
                  ("어른", "어린이", "명", "공연장에 온 사람은")])
    return P(f"{g[3]} 모두 {x}{g[2]}입니다. 그중 {J(g[0],'이가')} {y}{g[2]}입니다. {J(g[1],'은는')} 몇 {g[2]}일까요?",
             f"{x}-{y}={x-y}", f"{x-y}{g[2]}", "부분 구하기")


def g12_4_5(r):
    labs = r.sample(["사과", "배", "귤", "감"], 3)
    while True:
        v = r.sample(range(20, 99), 3)
        if max(v) % 10 >= min(v) % 10:
            break
    return P("가게에 있는 과일의 수를 표로 나타냈습니다. 가장 많은 과일은 가장 적은 과일보다 몇 개 더 많을까요?",
             f"{max(v)}-{min(v)}={max(v)-min(v)}", f"{max(v)-min(v)}개", "표 읽기",
             table_html(["과일"] + labs, [["수(개)"] + v]))


def g12_4_6(r):
    x, y = nc_sub(r)
    a = nm(r)
    return P(f"{J(a,'은는')} 사탕 {x}개 중에서 몇 개를 나누어 주었더니 {y}개가 남았습니다. 나누어 준 사탕은 몇 개일까요?",
             f"{x}-□={y}, □={x}-{y}={x-y}", f"{x-y}개", "□ 구하기")


# ---------- Part 5 여러 가지 모양 (□, △, ○) ----------
SH2 = [("□ 모양", ["액자", "수학책 표지", "공책 표지", "창문", "달력"], 4),
       ("△ 모양", ["삼각김밥", "옷걸이", "트라이앵글", "샌드위치 조각"], 3),
       ("○ 모양", ["동전", "단추", "접시", "시계", "바퀴"], 0)]


def g12_5_1(r):
    v = [r.randint(1, 3) for _ in range(3)]
    k = r.randrange(3); th = []
    for (n_, lst, _), c in zip(SH2, v):
        th += r.sample(lst, c)
    r.shuffle(th)
    return P(f"{', '.join(th)} 중에서 {J(SH2[k][0],'은는')} 몇 개일까요?",
             f"{SH2[k][0]} 세기 → {v[k]}", f"{v[k]}개", "모양 찾기")


def g12_5_2(r):
    a, b = r.randint(1, 4), r.randint(1, 4)
    k1, k2 = r.sample([0, 1], 2)
    n1, n2 = SH2[k1], SH2[k2]
    return P(f"{n1[0]} {a}개와 {n2[0]} {b}개가 있습니다. 뾰족한 곳은 모두 몇 군데일까요?",
             "+".join([str(n1[2])] * a + [str(n2[2])] * b) + f"={a*n1[2]+b*n2[2]}", f"{a*n1[2]+b*n2[2]}군데", "뾰족한 곳")


def g12_5_3(r):
    v = r.sample(range(2, 10), 3)
    big = r.random() < 0.5
    k = v.index(max(v) if big else min(v))
    return P(f"모양 조각으로 집을 꾸몄습니다. 쓴 조각의 수를 표로 나타냈을 때, 가장 {'많이' if big else '적게'} 쓴 모양은 무엇이고 몇 개일까요?",
             ">".join(map(str, sorted(v, reverse=True))), f"{SH2[k][0]}, {v[k]}개", "표 읽기",
             table_html(["모양", "□", "△", "○"], [["수(개)"] + v]))


def g12_5_4(r):
    k = r.randrange(3); th = r.choice(SH2[k][1])
    f = ["뾰족한 곳이 4군데이고, 곧은 선이 있는", "뾰족한 곳이 3군데인", "뾰족한 곳이 없고 둥근"][k]
    return P(f"{J(nm(r),'은는')} {J(th,'을를')} 종이에 대고 본떴습니다. {f} 모양이 나왔습니다. 어떤 모양일까요?",
             f"{th} → {SH2[k][0]}", SH2[k][0], "모양의 특징")


def g12_5_5(r):
    a = r.randint(2, 6); n = nm(r)
    if r.random() < 0.5:
        return P(f"□ 모양 색종이 한 장을 선을 따라 한 번 자르면 △ 모양 2개가 생깁니다. {J(n,'이가')} 색종이 {a}장을 이렇게 자르면 △ 모양은 몇 개일까요?",
                 "+".join(["2"] * a) + f"={2*a}", f"{2*a}개", "모양 만들기")
    return P(f"{J(n,'은는')} △ 모양 조각 {a}개와 □ 모양 조각 {a}개로 집 모양을 만들었습니다. 쓴 조각은 모두 몇 개일까요?",
             f"{a}+{a}={2*a}", f"{2*a}개", "모양 만들기")


# ---------- Part 6 시각 ----------
def g12_6_1(r):
    h = r.randint(1, 12)
    s = r.choice(["일어난", "학교에 간", "점심을 먹은", "공원에 간"])
    return P(f"{J(nm(r),'이가')} {s} 시각을 시계에 나타냈습니다. 몇 시일까요?",
             f"짧은바늘 {h}, 긴바늘 12 → {h}시", f"{h}시", "몇 시", clock_svg(h, 0))


def g12_6_2(r):
    h = r.randint(1, 12)
    s = r.choice(["숙제를 시작한", "간식을 먹은", "피아노 학원에 간", "잠자리에 든"])
    return P(f"{J(nm(r),'이가')} {s} 시각을 시계에 나타냈습니다. 몇 시 몇 분일까요?",
             f"짧은바늘 {J(h,'과와')} {h%12+1} 사이, 긴바늘 6 → {h}시 30분", f"{h}시 30분", "몇 시 30분", clock_svg(h, 30))


def g12_6_3(r):
    h = r.randint(1, 12); half = r.random() < 0.5
    s = r.choice(["영화가 시작했습니다", "축구 경기가 시작했습니다", "친구와 만났습니다"])
    if half:
        return P(f"짧은바늘이 {J(h,'과와')} {h%12+1} 사이를, 긴바늘이 6을 가리킬 때 {s}. 몇 시 몇 분일까요?",
                 f"짧은바늘 {J(h,'과와')} {h%12+1} 사이, 긴바늘 6 → {h}시 30분", f"{h}시 30분", "시각 읽기")
    return P(f"짧은바늘이 {J(h,'을를')}, 긴바늘이 12를 가리킬 때 {s}. 몇 시일까요?",
             f"짧은바늘 {h}, 긴바늘 12 → {h}시", f"{h}시", "시각 읽기")


def g12_6_4(r):
    a, b = nm(r, 2); h = r.randint(6, 9)
    t = [(h, 0), (h, 30)]; r.shuffle(t)
    w = a if t[0] < t[1] else b
    early = r.random() < 0.5
    if not early:
        w = b if w == a else a
    return P(f"{J(a,'은는')} {tm(*t[0])}, {J(b,'은는')} {tm(*t[1])}에 일어났습니다. 누가 더 {'일찍' if early else '늦게'} 일어났을까요?",
             f"{J(tm(*min(t)),'이가')} 더 빠름", w, "시각 비교")


def g12_6_5(r):
    acts = r.sample(["책 읽기", "줄넘기", "그림 그리기", "블록 놀이", "피아노"], 3)
    ts = r.sample([(h, m) for h in range(1, 6) for m in (0, 30)], 3)
    k = r.randrange(3)
    return P(f"{J(nm(r),'이가')} 오후에 한 일을 표로 나타냈습니다. {J(acts[k],'을를')} 시작한 시각에 긴바늘은 어떤 수를 가리킬까요?",
             f"{tm(*ts[k])} → 긴바늘 {12 if ts[k][1]==0 else 6}", f"{12 if ts[k][1]==0 else 6}", "표 읽기",
             table_html(["한 일", "시작한 시각"], [[acts[i], tm(*ts[i])] for i in range(3)]))


# ---------- Part 7 10 만들기·세 수의 계산 ----------
def g12_7_1(r):
    a = r.randint(1, 9); n = nm(r)
    s = r.choice([("달걀판에 달걀이", "개", "칸을 모두 채우려면 달걀이"), ("필통에 연필이", "자루", "10자루가 되려면 연필이"),
                  ("어항에 금붕어가", "마리", "10마리가 되려면 금붕어가")])
    if s[1] == "개":
        return P(f"10칸짜리 {s[0]} {a}개 있습니다. {s[2]} 몇 개 더 있어야 할까요?",
                 f"{a}+□=10, □={10-a}", f"{10-a}개", "10 만들기")
    return P(f"{s[0]} {a}{s[1]} 있습니다. {s[2]} 몇 {s[1]} 더 있어야 할까요?",
             f"{a}+□=10, □={10-a}", f"{10-a}{s[1]}", "10 만들기")


def g12_7_2(r):
    a = r.randint(1, 9); n = nm(r)
    s = r.choice([("볼링핀 10개 중에서", "개가 쓰러졌습니다", "서 있는 볼링핀은", "개"),
                  (f"{J(n,'은는')} 쿠키 10개 중에서", "개를 먹었습니다", "남은 쿠키는", "개"),
                  ("풍선 10개 중에서", "개가 터졌습니다", "남은 풍선은", "개")])
    return P(f"{s[0]} {a}{s[1]}. {s[2]} 몇 개일까요?",
             f"10-{a}={10-a}", f"{10-a}개", "10에서 빼기")


def g12_7_3(r):
    while True:
        a, b, c = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6)
        if a + b + c <= 9:
            break
    s = r.choice([("빨간 구슬", "파란 구슬", "노란 구슬", "개"), ("참새", "비둘기", "까치", "마리"),
                  ("동화책", "만화책", "그림책", "권")])
    return P(f"{s[0]} {a}{s[3]}, {s[1]} {b}{s[3]}, {s[2]} {c}{s[3]}{'가' if s[3]!='권' else '이'} 있습니다. 모두 몇 {s[3]}일까요?",
             f"{a}+{b}+{c}={a+b+c}", f"{a+b+c}{s[3]}", "세 수의 덧셈")


def g12_7_4(r):
    while True:
        n, a, b = r.randint(5, 9), r.randint(1, 4), r.randint(1, 4)
        if n - a - b >= 0:
            break
    s = r.choice([("버스에", "명이 타고 있었습니다", "첫째 정류장에서", "명이 내리고, 둘째 정류장에서", "명이 내렸습니다", "버스에 남은 사람은", "명"),
                  ("접시에 떡이", "개 있었습니다", "형이", "개, 내가", "개를 먹었습니다", "남은 떡은", "개")])
    return P(f"{s[0]} {n}{s[1]}. {s[2]} {a}{s[3]} {b}{s[4]}. {s[5]} 몇 {s[6]}일까요?",
             f"{n}-{a}-{b}={n-a-b}", f"{n-a-b}{s[6]}", "세 수의 뺄셈")


def g12_7_5(r):
    a = r.randint(1, 9); b = 10 - a; c = r.randint(1, 9)
    labs = r.sample(["사과", "배", "귤", "감"], 3)
    return P(f"바구니에 든 과일을 표로 나타냈습니다. 과일은 모두 몇 개일까요? (10이 되는 두 수를 먼저 더해 보세요.)",
             f"{a}+{b}+{c}=10+{c}={10+c}", f"{10+c}개", "10 만들어 더하기",
             table_html(["과일"] + labs, [["수(개)", a, b, c]]))


def g12_7_6(r):
    a = r.randint(1, 9); b = r.randint(1, 9); c = 10 - b
    n = nm(r)
    return P(f"{J(n,'은는')} 딱지를 {a}장 가지고 있었습니다. 형에게 {b}장, 누나에게 {c}장을 더 받았습니다. 딱지는 모두 몇 장일까요?",
             f"{a}+{b}+{c}={a}+10={a+10}", f"{a+10}장", "10 만들어 더하기")


# ---------- Part 8 덧셈 (받아올림 있음) ----------
def cadd(r):
    while True:
        a, b = r.randint(2, 9), r.randint(2, 9)
        if a + b > 10:
            return a, b


def g12_8_1(r):
    a, b = nm(r, 2); (i, u) = it(r); x, y = cadd(r)
    return P(f"{J(a,'은는')} {i} {K(x,u,'을를')}, {J(b,'은는')} {K(y,u,'을를')} 가지고 있습니다. 두 사람의 {J(i,'은는')} 모두 몇 {u}일까요?",
             f"{x}+{y}={x+y}", f"{x+y}{u}", "합치기")


def g12_8_2(r):
    x, y = cadd(r)
    s = r.choice([("나무에 참새가", "마리 있었습니다", "마리가 더 날아왔습니다", "참새는", "마리"),
                  ("놀이터에 어린이가", "명 있었습니다", "명이 더 왔습니다", "어린이는", "명"),
                  ("주차장에 차가", "대 있었습니다", "대가 더 들어왔습니다", "차는", "대")])
    return P(f"{s[0]} {x}{s[1]}. {y}{s[2]}. {s[3]} 모두 몇 {s[4]}일까요?",
             f"{x}+{y}={x+y}", f"{x+y}{s[4]}", "늘어나기")


def g12_8_3(r):
    x, y = cadd(r); a = nm(r)
    return P(f"{J(a,'은는')} 고리 던지기에서 첫째 판에 {x}개, 둘째 판에 {y}개를 넣었습니다. 모두 몇 개를 넣었을까요?",
             f"{x}+{y}={x+y}", f"{x+y}개", "합치기")


def g12_8_4(r):
    x, y = cadd(r)
    return P(f"{J(x,'과와')} {J(y,'을를')} 더하려고 합니다. {J(y,'을를')} {J(10-x,'과와')} {RO(y-(10-x))} 가르기 하여 10을 만들어 더하면 얼마일까요?",
             f"{x}+{y}={x}+{10-x}+{y-(10-x)}=10+{y-(10-x)}={x+y}", f"{x+y}", "10 만들어 더하기")


def g12_8_5(r):
    ns = nm(r, 2); v = [cadd(r) for _ in range(2)]
    k = r.randrange(2)
    return P(f"두 친구의 투호 놀이 점수를 표로 나타냈습니다. {J(ns[k],'이가')} 얻은 점수는 모두 몇 점일까요?",
             f"{v[k][0]}+{v[k][1]}={sum(v[k])}", f"{sum(v[k])}점", "표 읽기",
             table_html(["이름", "첫째", "둘째"], [[ns[i], v[i][0], v[i][1]] for i in range(2)]))


def g12_8_6(r):
    x, y = cadd(r); a = nm(r)
    return P(f"{J(a,'은는')} 동화책을 어제 {x}쪽, 오늘 {y}쪽 읽었습니다. 이틀 동안 읽은 동화책은 모두 몇 쪽일까요?",
             f"{x}+{y}={x+y}", f"{x+y}쪽", "합치기")


# ---------- Part 9 뺄셈 (받아내림 있음) ----------
def csub(r):
    while True:
        n, b = r.randint(11, 18), r.randint(2, 9)
        if n % 10 < b and n - b < 10:
            return n, b


def g12_9_1(r):
    a = nm(r); (i, u) = it(r); n, b = csub(r)
    return P(f"{J(a,'은는')} {i} {K(n,u,'을를')} 가지고 있었습니다. 그중 {K(b,u,'을를')} 친구에게 주었습니다. 남은 {J(i,'은는')} 몇 {u}일까요?",
             f"{n}-{b}={n-b}", f"{n-b}{u}", "덜어내기")


def g12_9_2(r):
    a, b = nm(r, 2); n, k = csub(r)
    s = r.choice([("딱지", "장"), ("구슬", "개"), ("스티커", "장")])
    return P(f"{J(a,'은는')} {s[0]} {K(n,s[1],'을를')}, {J(b,'은는')} {K(k,s[1],'을를')} 가지고 있습니다. {J(a,'은는')} {b}보다 몇 {s[1]} 더 많을까요?",
             f"{n}-{k}={n-k}", f"{n-k}{s[1]}", "비교하기")


def g12_9_3(r):
    n, b = csub(r)
    s = r.choice([("나무에 참새가", "마리 있었습니다", "마리가 날아갔습니다", "나무에 남은 참새는", "마리"),
                  ("버스에", "명이 타고 있었습니다", "명이 내렸습니다", "버스에 남은 사람은", "명"),
                  ("풍선이", "개 있었습니다", "개가 터졌습니다", "남은 풍선은", "개")])
    return P(f"{s[0]} {n}{s[1]}. {b}{s[2]}. {s[3]} 몇 {s[4]}일까요?",
             f"{n}-{b}={n-b}", f"{n-b}{s[4]}", "덜어내기")


def g12_9_4(r):
    n, b = csub(r)
    return P(f"{n}-{J(b,'을를')} 계산하려고 합니다. {n}에서 {J(n-10,'을를')} 먼저 빼고, 남은 수를 10에서 빼면 얼마일까요?",
             f"{n}-{b}={n}-{n-10}-{b-(n-10)}=10-{b-(n-10)}={n-b}", f"{n-b}", "10을 이용한 뺄셈")


def g12_9_5(r):
    n, b = csub(r); a = nm(r)
    return P(f"{J(a,'은는')} 사탕 {n}개 중에서 몇 개를 먹었더니 {n-b}개가 남았습니다. 먹은 사탕은 몇 개일까요?",
             f"{n}-□={n-b}, □={n}-{n-b}={b}", f"{b}개", "□ 구하기")


def g12_9_6(r):
    labs = r.sample(["딸기", "포도", "수박", "참외"], 3)
    while True:
        v = r.sample(range(3, 19), 3)
        if 10 < max(v) and min(v) < 10 and max(v) % 10 < min(v) and max(v) - min(v) < 10:
            break
    return P("친구들이 좋아하는 과일을 조사하여 그래프로 나타냈습니다. 가장 많은 학생이 좋아하는 과일은 가장 적은 과일보다 몇 명 더 많을까요?",
             f"{max(v)}-{min(v)}={max(v)-min(v)}", f"{max(v)-min(v)}명", "그래프 비교",
             bar_svg(labs, v, "명", "좋아하는 과일"))


# ---------- Part 10 규칙 찾기 ----------
def g12_10_1(r):
    d = r.choice([1, 2, 5, 10]); n = 5
    s = r.randint(1, 100 - d * (n + 1))
    seq = [s + d * i for i in range(n + 1)]
    k = r.randrange(1, n + 1)
    show = [str(x) if i != k else "□" for i, x in enumerate(seq)]
    return P(f"규칙에 따라 수를 늘어놓았습니다. □에 알맞은 수는 무엇일까요? {', '.join(show)}",
             f"{d}씩 커지는 규칙 → {seq[k]}", f"{seq[k]}", "수의 규칙")


def g12_10_2(r):
    d = r.choice([1, 2, 5, 10]); n = 5
    s = r.randint(d * (n + 1), 99)
    seq = [s - d * i for i in range(n)]
    return P(f"규칙에 따라 수를 늘어놓았습니다. 다음에 올 수는 무엇일까요? {', '.join(map(str, seq))}, □",
             f"{d}씩 작아지는 규칙 → {seq[-1]}-{d}={seq[-1]-d}", f"{seq[-1]-d}", "수의 규칙")


def g12_10_3(r):
    pool = r.choice([["사과", "배", "귤"], ["빨강", "노랑", "파랑"], ["○", "△", "□"]])
    L = r.choice([2, 3])
    unit = [r.choice(pool[:2]) for _ in range(L)]
    while len(set(unit)) == 1:
        unit = [r.choice(pool) for _ in range(L)]
    shown = [unit[i % L] for i in range(L * 2 + 1)]
    k = r.randint(len(shown) + 1, len(shown) + 4)
    ans = unit[(k - 1) % L]
    return P(f"규칙에 따라 늘어놓았습니다. {', '.join(shown)}, … 처음부터 세어 {k}째에 오는 것은 무엇일까요?",
             f"{'-'.join(unit)} 반복 → {k}째 {ans}", ans, "모양의 규칙")


def g12_10_4(r):
    st = r.randint(2, 8) * 10 + 1
    rows = [[st + 10 * i + j for j in range(5)] for i in range(3)]
    i, j = r.randrange(1, 3), r.randrange(1, 5)
    ans = rows[i][j]
    cells = [[("★" if (a, b) == (i, j) else str(rows[a][b])) for b in range(5)] for a in range(3)]
    return P("수 배열표의 일부분입니다. 오른쪽으로 1씩, 아래쪽으로 10씩 커집니다. ★에 알맞은 수는 무엇일까요?",
             f"{rows[i][j-1]}+1={ans}", f"{ans}", "수 배열표",
             '<table class="ftab">' + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in rw) + "</tr>" for rw in cells) + "</table>")


def g12_10_5(r):
    unit = r.choice([["짝", "짝", "쿵"], ["짝", "쿵"], ["짝", "쿵", "쿵"]])
    L = len(unit); n = r.choice([L * k for k in range(3, 6)])
    w = r.choice(["짝", "쿵"])
    c = unit.count(w) * (n // L)
    return P(f"'{'-'.join(unit)}' 소리가 되풀이되는 박자 놀이를 합니다. 처음부터 {n}번 소리를 냈을 때, '{w}'은 몇 번일까요?",
             "+".join([str(unit.count(w))] * (n // L)) + f"={c}", f"{c}번", "소리의 규칙")


UNITS = [
    ("100까지의 수 (몇십·묶음과 낱개)", "10개씩 묶음은 십의 자리, 낱개는 일의 자리!", [g12_1_1, g12_1_2, g12_1_3, g12_1_4, g12_1_5, g12_1_6]),
    ("100까지의 수 (순서·크기·짝수와 홀수)", "둘씩 짝을 지어 남는 것이 없으면 짝수!", [g12_2_1, g12_2_2, g12_2_3, g12_2_4, g12_2_5, g12_2_6]),
    ("덧셈 (받아올림 없음)", "낱개는 낱개끼리, 10개씩 묶음은 묶음끼리 더해요.", [g12_3_1, g12_3_2, g12_3_3, g12_3_4, g12_3_5, g12_3_6]),
    ("뺄셈 (받아내림 없음)", "낱개는 낱개끼리, 10개씩 묶음은 묶음끼리 빼요.", [g12_4_1, g12_4_2, g12_4_3, g12_4_4, g12_4_5, g12_4_6]),
    ("여러 가지 모양 (□, △, ○)", "뾰족한 곳: □는 4군데, △는 3군데, ○는 없어요.", [g12_5_1, g12_5_2, g12_5_3, g12_5_4, g12_5_5]),
    ("시각 (몇 시, 몇 시 30분)", "긴바늘이 12면 '몇 시', 6이면 '몇 시 30분'!", [g12_6_1, g12_6_2, g12_6_3, g12_6_4, g12_6_5]),
    ("10 만들기와 세 수의 계산", "더해서 10이 되는 두 수를 먼저 찾아요.", [g12_7_1, g12_7_2, g12_7_3, g12_7_4, g12_7_5, g12_7_6]),
    ("덧셈 (받아올림 있음)", "10을 먼저 만들고 남은 수를 더해요.", [g12_8_1, g12_8_2, g12_8_3, g12_8_4, g12_8_5, g12_8_6]),
    ("뺄셈 (받아내림 있음)", "10에서 빼고 낱개와 더하면 쉬워요.", [g12_9_1, g12_9_2, g12_9_3, g12_9_4, g12_9_5, g12_9_6]),
    ("규칙 찾기", "되풀이되는 부분을 찾아 묶어 보세요.", [g12_10_1, g12_10_2, g12_10_3, g12_10_4, g12_10_5]),
]
