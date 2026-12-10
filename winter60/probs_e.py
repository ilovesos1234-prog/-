# 초등 문장제 템플릿
from common import *

ITEMS = [("사탕", "개"), ("구슬", "개"), ("색종이", "장"), ("스티커", "장"), ("공책", "권"),
         ("연필", "자루"), ("딱지", "장"), ("귤", "개"), ("쿠키", "개"), ("동화책", "권")]


def it(r):
    return r.choice(ITEMS)


# ---------- Part 1 덧셈과 뺄셈 ----------
def e1_1(r):
    a, b = nm(r, 2); (i, u) = it(r); x, y = r.randint(125, 480), r.randint(118, 460)
    return P(f"{J(a,'은는')} {i} {x}{u}, {J(b,'은는')} {y}{u}{J(u,'을를')[-1:]} 가지고 있습니다. 두 사람이 가진 {J(i,'은는')} 모두 몇 {u}일까요?",
             f"{x}+{y}={x+y}", f"{x+y}{u}", "합치기")


def e1_2(r):
    x, y = r.randint(15, 42), r.randint(6, 25)
    return P(f"버스에 {x}명이 타고 있었습니다. 다음 정류장에서 {y}명이 더 탔습니다. 지금 버스에 탄 사람은 모두 몇 명일까요?",
             f"{x}+{y}={x+y}", f"{x+y}명", "늘어나기")


def e1_3(r):
    a = nm(r); (i, u) = it(r); x = r.randint(150, 520); y = r.randint(35, x - 40)
    return P(f"{J(a,'은는')} {i} {x}{u} 중에서 {y}{u}{J(u,'을를')[-1:]} 동생에게 주었습니다. 남은 {J(i,'은는')} 몇 {u}일까요?",
             f"{x}-{y}={x-y}", f"{x-y}{u}", "덜어내기")


def e1_4(r):
    x = r.randint(140, 380); y = r.randint(90, x - 12)
    return P(f"줄넘기 대회에 남학생 {x}명, 여학생 {y}명이 참가했습니다. 남학생은 여학생보다 몇 명 더 많을까요?",
             f"{x}-{y}={x-y}", f"{x-y}명", "비교하기")


def e1_5(r):
    a = nm(r); g = r.randrange(5000, 15001, 500); h = r.randrange(1200, g - 500, 100)
    return P(f"{J(a,'은는')} {N(g)}원짜리 장난감을 사려고 합니다. 지금 {N(h)}원이 있다면 얼마가 더 필요할까요?",
             f"{g}-{h}={g-h}", f"{N(g-h)}원", "부족한 수")


def e1_6(r):
    x = r.randint(120, 600); a = r.randint(45, 300)
    return P(f"어떤 수에 {J(a,'을를')} 더했더니 {J(x+a,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"□+{a}={x+a}, □={x+a}-{a}={x}", f"{x}", "어떤 수 구하기")


def e1_7(r):
    v = [r.randint(12, 48) for _ in range(4)]
    while len(set(v)) < 4:
        v = [r.randint(12, 48) for _ in range(4)]
    labs = ["1반", "2반", "3반", "4반"]
    return P("반별로 모은 빈 병의 수를 막대그래프로 나타냈습니다. 가장 많이 모은 반은 가장 적게 모은 반보다 몇 개 더 모았을까요?",
             f"{max(v)}-{min(v)}={max(v)-min(v)}", f"{max(v)-min(v)}개", "그래프 비교",
             bar_svg(labs, v, "개", "모은 빈 병 수"))


# ---------- Part 2 곱셈 ----------
def e2_1(r):
    (i, u) = it(r); a, b = r.randint(6, 25), r.randint(3, 9)
    return P(f"한 상자에 {i} {a}{u}씩 들어 있습니다. {b}상자에 든 {J(i,'은는')} 모두 몇 {u}일까요?",
             f"{a}×{b}={a*b}", f"{a*b}{u}", "묶어세기")


def e2_2(r):
    a, b = nm(r, 2); (i, u) = it(r); x, k = r.randint(12, 45), r.randint(2, 6)
    return P(f"{J(a,'은는')} {i} {x}{u}{J(u,'을를')[-1:]} 가지고 있고, {J(b,'은는')} {a}의 {k}배를 가지고 있습니다. {J(b,'은는')} {i} 몇 {u}{J(u,'을를')[-1:]} 가지고 있을까요?",
             f"{x}×{k}={x*k}", f"{x*k}{u}", "몇 배")


def e2_3(r):
    a, b = r.randint(8, 16), r.randint(6, 14)
    return P(f"강당에 의자를 한 줄에 {a}개씩 {b}줄로 놓았습니다. 강당에 놓은 의자는 모두 몇 개일까요?",
             f"{a}×{b}={a*b}", f"{a*b}개", "배열")


def e2_4(r):
    p, b = r.randrange(500, 1600, 100), r.randint(3, 9)
    return P(f"한 권에 {N(p)}원인 공책을 {b}권 샀습니다. 모두 얼마를 내야 할까요?",
             f"{p}×{b}={p*b}", f"{N(p*b)}원", "묶어세기(가격)")


def e2_5(r):
    a, b = r.randint(40, 95), r.randint(3, 9)
    return P(f"{J(nm(r),'은는')} 줄넘기를 1분에 {a}번씩 합니다. 같은 빠르기로 {b}분 동안 하면 모두 몇 번 넘을까요?",
             f"{a}×{b}={a*b}", f"{a*b}번", "몇 배")


def e2_6(r):
    a, x = r.randint(3, 9), r.randint(12, 60)
    return P(f"어떤 수에 {J(a,'을를')} 곱했더니 {J(a*x,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"□×{a}={a*x}, □={a*x}÷{a}={x}", f"{x}", "어떤 수 구하기")


# ---------- Part 3 나눗셈 ----------
def e3_1(r):
    (i, u) = it(r); a, b = r.randint(4, 15), r.randint(3, 9)
    return P(f"{i} {a*b}{u}{J(u,'을를')[-1:]} {b}명에게 똑같이 나누어 주려고 합니다. 한 명에게 몇 {u}씩 줄 수 있을까요?",
             f"{a*b}÷{b}={a}", f"{a}{u}", "등분제")


def e3_2(r):
    (i, u) = it(r); a, b = r.randint(3, 9), r.randint(4, 14)
    return P(f"{i} {a*b}{u}{J(u,'을를')[-1:]} 한 봉지에 {a}{u}씩 담으려고 합니다. 봉지는 몇 개 필요할까요?",
             f"{a*b}÷{a}={b}", f"{b}봉지", "포함제")


def e3_3(r):
    a = r.randint(4, 9); q = r.randint(5, 14); rr = r.randint(1, a - 1); n = a * q + rr
    return P(f"쿠키 {n}개를 한 상자에 {a}개씩 담으면 몇 상자가 되고, 몇 개가 남을까요?",
             f"{n}÷{a}={q}…{rr}", f"{q}상자, {rr}개 남음", "포함제(나머지)")


def e3_4(r):
    a = r.randint(4, 8); q = r.randint(5, 12); rr = r.randint(1, a - 1); n = a * q + rr
    return P(f"학생 {n}명이 한 대에 {a}명씩 탈 수 있는 보트를 타려고 합니다. 모두 타려면 보트는 적어도 몇 대 필요할까요?",
             f"{n}÷{a}={q}…{rr} → {q}+1={q+1}", f"{q+1}대", "나머지(올림)")


def e3_5(r):
    a = r.randint(6, 15); q = r.randint(4, 9); rr = r.randint(1, a - 1); n = a * q + rr
    return P(f"리본 {n}cm가 있습니다. 꽃 한 개를 만드는 데 리본이 {a}cm 필요하다면, 꽃은 최대 몇 개 만들 수 있을까요?",
             f"{n}÷{a}={q}…{rr}", f"{q}개", "나머지(버림)")


def e3_6(r):
    a = r.randint(3, 9); q = r.randint(6, 20); rr = r.randint(1, a - 1); n = a * q + rr
    return P(f"어떤 수를 {J(a,'으로')} 나누었더니 몫이 {q}, 나머지가 {J(rr,'이가')} 되었습니다. 어떤 수는 얼마일까요?",
             f"{a}×{q}+{rr}={n}", f"{n}", "어떤 수 구하기")


# ---------- Part 4 혼합 계산 ----------
def e4_1(r):
    p, k = r.randrange(700, 1600, 100), r.randint(2, 5)
    pay = 5000 if p * k < 5000 else 10000
    return P(f"{N(p)}원짜리 아이스크림 {k}개를 사고 {N(pay)}원을 냈습니다. 거스름돈은 얼마일까요?",
             f"{pay}-{p}×{k}={pay-p*k}", f"{N(pay-p*k)}원", "곱셈+뺄셈")


def e4_2(r):
    c = r.randint(3, 6); t = c * r.randint(6, 15); a = r.randint(t // 4, t * 3 // 4); b = t - a
    n = nm(r)
    return P(f"{J(n,'은는')} 사탕 {a}개, 동생은 {b}개를 가지고 있습니다. 두 사람의 사탕을 모아 {c}명이 똑같이 나누어 먹으면 한 명이 몇 개씩 먹을까요?",
             f"({a}+{b})÷{c}={t//c}", f"{t//c}개", "덧셈+나눗셈")


def e4_3(r):
    a, b = r.randint(6, 12), r.randint(4, 9); c = r.randint(5, a * b - 10)
    return P(f"귤이 한 봉지에 {a}개씩 {b}봉지 있습니다. 그중에서 {c}개를 먹었다면 남은 귤은 몇 개일까요?",
             f"{a}×{b}-{c}={a*b-c}", f"{a*b-c}개", "곱셈+뺄셈")


def e4_4(r):
    menu = [("김밥", r.randrange(2500, 4001, 500)), ("떡볶이", r.randrange(3000, 5001, 500)),
            ("순대", r.randrange(3500, 5001, 500)), ("어묵", r.randrange(500, 1501, 500))]
    sel = r.sample(menu, 2); k1, k2 = r.randint(1, 3), r.randint(2, 4)
    tot = sel[0][1] * k1 + sel[1][1] * k2
    fig = table_html(["메뉴", "가격"], [[m, f"{N(p)}원"] for m, p in menu])
    return P(f"분식집 가격표입니다. {sel[0][0]} {k1}개와 {sel[1][0]} {k2}개를 사면 모두 얼마일까요?",
             f"{sel[0][1]}×{k1}+{sel[1][1]}×{k2}={tot}", f"{N(tot)}원", "표 읽기(혼합)", fig)


def e4_5(r):
    k = r.choice([3, 4, 5, 6]); m = r.randint(2, 3); p = r.randrange(12000, 24001, 1000)
    while (p * m) % (k * 100):
        p = r.randrange(12000, 24001, 1000)
    return P(f"친구 {k}명이 한 판에 {N(p)}원인 피자 {m}판을 사고, 값을 똑같이 나누어 내기로 했습니다. 한 명이 얼마씩 내면 될까요?",
             f"{p}×{m}÷{k}={p*m//k}", f"{N(p*m//k)}원", "곱셈+나눗셈")


def e4_6(r):
    while True:
        a, b, c, d = r.randint(8, 15), r.randint(3, 8), r.randint(6, 12), r.randint(2, 7)
        if a * b - c * d > 0:
            break
    return P(f"사과가 한 상자에 {a}개씩 {b}상자, 배가 한 상자에 {c}개씩 {d}상자 있습니다. 사과는 배보다 몇 개 더 많을까요?",
             f"{a}×{b}-{c}×{d}={a*b-c*d}", f"{a*b-c*d}개", "곱셈+뺄셈")


# ---------- Part 5 분수 ----------
def e5_1(r):
    (i, u) = it(r); c = r.randint(3, 8); b = r.randint(1, c - 1); n = c * r.randint(3, 9)
    return P(f"{i} {n}{u}의 {F(Fraction(b,c))}{J(u,'은는')[-1:]} 몇 {u}일까요?",
             f"{n}÷{c}×{b}={n//c*b}", f"{n//c*b}{u}", "전체의 분수만큼")


def e5_2(r):
    c = r.randint(5, 9); a, b = r.randint(1, c - 1), r.randint(1, c - 1)
    s = Fraction(a + b, c)
    return P(f"우유를 아침에 {F(Fraction(a,c))}L, 저녁에 {F(Fraction(b,c))}L 마셨습니다. 하루 동안 마신 우유는 모두 몇 L일까요?",
             f"{a}/{c}+{b}/{c}={Fp(s)}", f"{F(s)}L", "분수 합치기")


def e5_3(r):
    c = r.randint(5, 11); a = r.randint(3, c - 1); b = r.randint(1, a - 1)
    s = Fraction(a - b, c)
    return P(f"주스 {F(Fraction(a,c))}L 중에서 {F(Fraction(b,c))}L를 마셨습니다. 남은 주스는 몇 L일까요?",
             f"{a}/{c}-{b}/{c}={Fp(s)}", f"{F(s)}L", "분수 덜어내기")


def e5_4(r):
    c = r.randint(4, 12); b = r.randint(1, c - 1)
    while gcd(c - b, c) != 1:
        c = r.randint(4, 12); b = r.randint(1, c - 1)
    return P(f"피자 한 판을 똑같이 {c}조각으로 나누어 그중 {b}조각을 먹었습니다. 남은 피자는 전체의 몇 분의 몇일까요?",
             f"1-{b}/{c}={c-b}/{c}", F(Fraction(c-b,c)), "남은 부분")


def e5_5(r):
    c = r.randint(4, 9); w1, w2 = r.randint(1, 4), r.randint(1, 3); a, b = r.randint(1, c - 1), r.randint(1, c - 1)
    s = Fraction(w1 * c + a + w2 * c + b, c)
    return P(f"빨간 끈 {F(Fraction(w1*c+a,c))}m와 파란 끈 {F(Fraction(w2*c+b,c))}m가 있습니다. 두 끈의 길이는 모두 몇 m일까요?",
             f"{Fp(Fraction(w1*c+a,c))}+{Fp(Fraction(w2*c+b,c))}={Fp(s)}", f"{F(s)}m", "대분수 합치기")


def e5_6(r):
    c = r.randint(4, 9); w1 = r.randint(3, 6); w2 = r.randint(1, w1 - 1); a, b = r.randint(1, c - 1), r.randint(1, c - 1)
    s = Fraction(w1 * c + a - (w2 * c + b), c)
    return P(f"밀가루가 {F(Fraction(w1*c+a,c))}kg 있었습니다. 빵을 만드는 데 {F(Fraction(w2*c+b,c))}kg를 썼다면 남은 밀가루는 몇 kg일까요?",
             f"{Fp(Fraction(w1*c+a,c))}-{Fp(Fraction(w2*c+b,c))}={Fp(s)}", f"{F(s)}kg", "대분수 덜어내기")


# ---------- Part 6 소수 ----------
def dec(r, lo, hi, places):
    m = 10 ** places
    return Decimal(r.randint(int(lo * m), int(hi * m))) / m


def e6_1(r):
    a, b = dec(r, 0.5, 3, 1), dec(r, 0.5, 3, 2)
    return P(f"리본 {D(a)}m와 {D(b)}m를 겹치지 않게 이었습니다. 이은 리본의 길이는 몇 m일까요?",
             f"{D(a)}+{D(b)}={D(a+b)}", f"{D(a+b)}m", "소수 합치기")


def e6_2(r):
    a = dec(r, 2, 5, 1); b = dec(r, 0.3, float(a) - 0.4, 2)
    return P(f"물통에 물이 {D(a)}L 있었습니다. 화분에 {D(b)}L를 주었다면 남은 물은 몇 L일까요?",
             f"{D(a)}-{D(b)}={D(a-b)}", f"{D(a-b)}L", "소수 덜어내기")


def e6_3(r):
    a = dec(r, 0.2, 1.5, 1); k = r.randint(3, 9)
    return P(f"한 병에 {D(a)}L씩 들어 있는 주스가 {k}병 있습니다. 주스는 모두 몇 L일까요?",
             f"{D(a)}×{k}={D(a*k)}", f"{D(a*k)}L", "소수×자연수")


def e6_4(r):
    k = r.randint(2, 8); q = dec(r, 0.3, 2.5, 1); a = q * k
    return P(f"쌀 {D(a)}kg을 {k}봉지에 똑같이 나누어 담으려고 합니다. 한 봉지에 몇 kg씩 담으면 될까요?",
             f"{D(a)}÷{k}={D(q)}", f"{D(q)}kg", "소수÷자연수")


def e6_5(r):
    a, b = nm(r, 2); x = dec(r, 1.25, 1.6, 2); y = dec(r, 1.2, float(x) - 0.02, 2)
    return P(f"{a}의 키는 {D(x)}m, {b}의 키는 {D(y)}m입니다. {J(a,'은는')} {b}보다 몇 m 더 클까요?",
             f"{D(x)}-{D(y)}={D(x-y)}", f"{D(x-y)}m", "소수 비교")


def e6_6(r):
    a = dec(r, 1.5, 4, 1); k = r.randint(3, 7)
    return P(f"하루에 {D(a)}km씩 {k}일 동안 걸었습니다. 모두 몇 km를 걸었을까요?",
             f"{D(a)}×{k}={D(a*k)}", f"{D(a*k)}km", "소수×자연수")


# ---------- Part 7 시간과 단위 ----------
def e7_1(r):
    h = r.randint(1, 8); m = r.randrange(0, 60, 5); d = r.randrange(35, 120, 5)
    t = h * 60 + m + d; H, M = divmod(t, 60)
    return P(f"{J(nm(r),'은는')} 오후 {h}시 {m}분에 숙제를 시작해서 {d}분 동안 했습니다. 숙제를 끝낸 시각은 몇 시 몇 분일까요?",
             f"{h}시 {m}분+{d}분", f"오후 {H}시 {M}분", "시각 구하기")


def e7_2(r):
    h = r.randint(9, 11); m = r.randrange(0, 60, 5); d = r.randrange(50, 170, 5)
    t = h * 60 + m + d; H, M = divmod(t, 60); dh, dm = divmod(d, 60)
    end = f"오전 {H}시 {M}분" if H < 12 else f"낮 12시 {M}분" if H == 12 else f"오후 {H-12}시 {M}분"
    ans = f"{dh}시간 {dm}분" if dm else f"{dh}시간"
    return P(f"영화가 오전 {h}시 {m}분에 시작해서 {end}에 끝났습니다. 영화는 몇 시간 몇 분 동안 했을까요?",
             f"(끝난 시각)-(시작 시각)={d}분", ans, "걸린 시간")


def e7_3(r):
    a, b = r.randint(1, 5), r.randint(5, 95)
    return P(f"끈의 길이가 {a}m {b}cm입니다. 이 끈의 길이는 몇 cm일까요?",
             f"{a}m={a*100}cm, {a*100}+{b}={a*100+b}", f"{a*100+b}cm", "단위 바꾸기")


def e7_4(r):
    a, b, c, d = r.randint(1, 5), r.randrange(100, 900, 50), r.randint(1, 4), r.randrange(100, 900, 50)
    tg = (a + c) * 1000 + b + d; K, G = divmod(tg, 1000)
    return P(f"감자 {a}kg {b}g과 고구마 {c}kg {d}g이 있습니다. 모두 몇 kg 몇 g일까요?",
             f"{a}kg {b}g+{c}kg {d}g", f"{K}kg {G}g", "무게 합치기")


def e7_5(r):
    a, b = r.randint(2, 5), r.randrange(100, 700, 50); c = r.randrange(200, 950, 50)
    t = a * 1000 + b - c; L, ML = divmod(t, 1000)
    return P(f"물이 {a}L {b}mL 있었습니다. 그중에서 {c}mL를 마셨다면 남은 물은 몇 L 몇 mL일까요?",
             f"{a}L {b}mL-{c}mL", f"{L}L {ML}mL", "들이 덜어내기")


def e7_6(r):
    a, b = r.randrange(450, 1500, 50), r.randrange(450, 1500, 50)
    K, M = divmod(a + b, 1000)
    return P(f"집에서 학교까지 {N(a)}m, 학교에서 도서관까지 {N(b)}m입니다. 집에서 학교를 지나 도서관까지 가는 거리는 몇 km 몇 m일까요?",
             f"{a}+{b}={a+b}(m)", f"{K}km {M}m", "길이 합치기")


# ---------- Part 8 약수와 배수 ----------
def coprime(r, lo, hi):
    while True:
        p, q = r.randint(lo, hi), r.randint(lo, hi)
        if p != q and gcd(p, q) == 1:
            return p, q


def e8_1(r):
    g = r.randint(3, 9); p, q = coprime(r, 2, 7); A, B = g * p, g * q
    return P(f"연필 {A}자루와 지우개 {B}개를 최대한 많은 친구에게 남김없이 똑같이 나누어 주려고 합니다. 최대 몇 명에게 나누어 줄 수 있을까요?",
             f"{J(A,'과와')} {B}의 최대공약수 = {g}", f"{g}명", "최대공약수")


def e8_2(r):
    while True:
        a, b = r.choice([6, 8, 10, 12, 15, 20]), r.choice([8, 9, 10, 12, 15, 18, 20])
        l = a * b // gcd(a, b)
        if a != b and l <= 90 and l not in (a, b):
            break
    H, M = divmod(9 * 60 + l, 60)
    return P(f"가 버스는 {a}분마다, 나 버스는 {b}분마다 출발합니다. 오전 9시에 두 버스가 동시에 출발했다면, 다음에 동시에 출발하는 시각은?",
             f"{J(a,'과와')} {b}의 최소공배수 = {l}(분)", f"오전 {H}시 {M}분" if M else f"오전 {H}시", "최소공배수")


def e8_3(r):
    g = r.randint(4, 12); p, q = coprime(r, 2, 6)
    return P(f"가로 {g*p}cm, 세로 {g*q}cm인 직사각형 종이를 남는 부분 없이 가장 큰 정사각형 여러 개로 자르려고 합니다. 정사각형의 한 변은 몇 cm일까요?",
             f"{J(g*p,'과와')} {g*q}의 최대공약수 = {g}", f"{g}cm", "최대공약수")


def e8_4(r):
    while True:
        a, b = r.randint(4, 12), r.randint(4, 12)
        if a != b and a % b and b % a:
            break
    l = a * b // gcd(a, b)
    return P(f"가로 {a}cm, 세로 {b}cm인 카드를 같은 방향으로 겹치지 않게 늘어놓아 가장 작은 정사각형을 만들려고 합니다. 정사각형의 한 변은 몇 cm일까요?",
             f"{J(a,'과와')} {b}의 최소공배수 = {l}", f"{l}cm", "최소공배수")


def e8_5(r):
    n, k = r.randint(50, 200), r.randint(3, 9)
    return P(f"1부터 {n}까지의 자연수 중에서 {k}의 배수는 모두 몇 개일까요?",
             f"{n}÷{k}={n//k}…{n%k}", f"{n//k}개", "배수의 개수")


# ---------- Part 9 비와 비율 ----------
def e9_1(r):
    rt = r.choice([10, 20, 25, 30, 40]); p = r.randrange(8000, 40001, 2000)
    return P(f"{N(p)}원짜리 가방을 {rt}% 할인해서 샀습니다. 가방을 얼마에 샀을까요?",
             f"{p}×{rt}/100={p*rt//100}, {p}-{p*rt//100}={p-p*rt//100}", f"{N(p-p*rt//100)}원", "할인(백분율)")


def e9_2(r):
    n = r.choice([20, 25, 50]); k = r.randint(3, n - 3)
    pct = Fraction(k * 100, n)
    return P(f"우리 반 학생 {n}명 중에서 {k}명이 안경을 썼습니다. 안경을 쓴 학생은 반 전체의 몇 %일까요?",
             f"{k}/{n}×100={Fp(pct)}", f"{Fp(pct)}%", "백분율")


def e9_3(r):
    a, b = nm(r, 2); m, q = coprime(r, 1, 5); T = (m + q) * r.randint(4, 15)
    return P(f"구슬 {T}개를 {J(a,'과와')} {J(b,'이가')} {m} : {q}로 나누어 가지려고 합니다. {J(a,'은는')} 구슬을 몇 개 가지게 될까요?",
             f"{T}×{m}/{m+q}={T*m//(m+q)}", f"{T*m//(m+q)}개", "비례배분")


def e9_4(r):
    n = r.choice([10, 20, 25, 50]); k = r.randint(2, n - 2)
    v = Decimal(k) / Decimal(n)
    return P(f"{J(nm(r),'은는')} 자유투를 {n}번 던져서 {k}번 넣었습니다. 던진 횟수에 대한 넣은 횟수의 비율을 소수로 나타내세요.",
             f"{k}÷{n}={D(v)}", f"{D(v)}", "비율")


def e9_5(r):
    t = r.choice([100, 200, 250, 400, 500]); pct = r.choice([p for p in range(4, 25) if t * p % 100 == 0])
    s = t * pct // 100
    return P(f"물 {t-s}g에 소금 {s}g을 넣어 소금물을 만들었습니다. 이 소금물의 진하기(소금물에서 소금이 차지하는 비율)는 몇 %일까요?",
             f"{s}/({t-s}+{s})×100={pct}", f"{pct}%", "소금물 진하기")


def e9_6(r):
    n = r.choice([40, 60, 80, 100, 120, 200])
    while True:
        p = [r.randrange(10, 45, 5) for _ in range(3)]
        rest = 100 - sum(p)
        if 5 <= rest <= 40 and all(n * x % 100 == 0 for x in p + [rest]):
            break
    parts = list(zip(["사과", "포도", "딸기", "기타"], p + [rest]))
    sel = r.choice(parts[:3])
    return P(f"학생 {n}명이 좋아하는 과일을 띠그래프로 나타냈습니다. {J(sel[0],'을를')} 좋아하는 학생은 몇 명일까요?",
             f"{n}×{sel[1]}/100={n*sel[1]//100}", f"{n*sel[1]//100}명", "띠그래프 읽기", strip_svg(parts))


# ---------- Part 10 도형의 둘레와 넓이 ----------
def e10_1(r):
    w, h = r.randint(8, 25), r.randint(4, 15)
    return P(f"가로 {w}cm, 세로 {h}cm인 직사각형의 둘레는 몇 cm일까요?",
             f"({w}+{h})×2={(w+h)*2}", f"{(w+h)*2}cm", "직사각형 둘레", rect_svg(f"{w}cm", f"{h}cm"))


def e10_2(r):
    w, h = r.randint(6, 20), r.randint(4, 14)
    return P(f"가로 {w}m, 세로 {h}m인 직사각형 모양 텃밭의 넓이는 몇 m²일까요?",
             f"{w}×{h}={w*h}", f"{w*h}m²", "직사각형 넓이")


def e10_3(r):
    a = r.randint(4, 15)
    return P(f"둘레가 {4*a}cm인 정사각형이 있습니다. 이 정사각형의 넓이는 몇 cm²일까요?",
             f"{4*a}÷4={a}, {a}×{a}={a*a}", f"{a*a}cm²", "정사각형 넓이")


def e10_4(r):
    b, h = r.randrange(6, 21, 2), r.randint(4, 14)
    return P(f"밑변이 {b}cm, 높이가 {h}cm인 삼각형의 넓이는 몇 cm²일까요?",
             f"{b}×{h}÷2={b*h//2}", f"{b*h//2}cm²", "삼각형 넓이", tri_svg(f"{b}cm", f"{h}cm"))


def e10_5(r):
    b, h = r.randint(6, 18), r.randint(4, 12)
    return P(f"밑변이 {b}cm, 높이가 {h}cm인 평행사변형의 넓이는 몇 cm²일까요?",
             f"{b}×{h}={b*h}", f"{b*h}cm²", "평행사변형 넓이", para_svg(f"{b}cm", f"{h}cm"))


def e10_6(r):
    w, h = r.randint(6, 16), r.randint(4, 12)
    return P(f"넓이가 {w*h}cm²인 직사각형의 가로가 {w}cm입니다. 세로는 몇 cm일까요?",
             f"{w*h}÷{w}={h}", f"{h}cm", "넓이로 변 구하기")


def e10_7(r):
    d = r.randint(2, 10) * 2
    c = Decimal(d) * Decimal("3.14")
    return P(f"지름이 {d}cm인 원의 둘레는 몇 cm일까요? (원주율: 3.14)",
             f"{d}×3.14={D(c)}", f"{D(c)}cm", "원의 둘레")


UNITS = [
    ("덧셈과 뺄셈", "'모두', '더'는 더하기, '남은', '몇 개 더 많은'은 빼기!", [e1_1, e1_2, e1_3, e1_4, e1_5, e1_6, e1_7]),
    ("곱셈", "'~씩 ~묶음', '~배'가 나오면 곱하기!", [e2_1, e2_2, e2_3, e2_4, e2_5, e2_6]),
    ("나눗셈", "'똑같이 나누면' 한 명 몫, '~씩 담으면' 묶음 수!", [e3_1, e3_2, e3_3, e3_4, e3_5, e3_6]),
    ("혼합 계산", "두 번 계산하는 문제! 먼저 구할 것부터 차례로.", [e4_1, e4_2, e4_3, e4_4, e4_5, e4_6]),
    ("분수", "분모가 같으면 분자끼리 더하고 빼요.", [e5_1, e5_2, e5_3, e5_4, e5_5, e5_6]),
    ("소수", "소수점끼리 줄을 맞춰서 계산해요.", [e6_1, e6_2, e6_3, e6_4, e6_5, e6_6]),
    ("시간과 단위", "1시간=60분, 1m=100cm, 1kg=1000g, 1L=1000mL", [e7_1, e7_2, e7_3, e7_4, e7_5, e7_6]),
    ("약수와 배수", "'최대한 많이 나누기'는 최대공약수, '다시 만나는 때'는 최소공배수!", [e8_1, e8_2, e8_3, e8_4, e8_5]),
    ("비와 비율", "백분율 = 비교하는 양 ÷ 기준량 × 100", [e9_1, e9_2, e9_3, e9_4, e9_5, e9_6]),
    ("도형의 둘레와 넓이", "넓이: 직사각형 가로×세로, 삼각형 밑변×높이÷2", [e10_1, e10_2, e10_3, e10_4, e10_5, e10_6, e10_7]),
]
