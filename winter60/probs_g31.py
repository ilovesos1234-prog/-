# 초등 3-1 문장제 템플릿 (2022 개정: 덧셈과 뺄셈, 평면도형, 나눗셈, 곱셈, 길이와 시간, 분수와 소수)
# 이 파일 앞부분의 도우미(그림·분수·조사)는 probs_g32/g41/g42 에서도 가져다 쓴다.
from common import *

ITEMS = [("사탕", "개"), ("구슬", "개"), ("색종이", "장"), ("붙임딱지", "장"), ("공책", "권"),
         ("연필", "자루"), ("딱지", "장"), ("귤", "개"), ("쿠키", "개"), ("동화책", "권")]
COLS = [GREEN, BLUE, MAG, PURP, "#E39B1B"]


def it(r):
    return r.choice(ITEMS)


# ================= 공용 도우미 =================
def ju(w, p):
    """단위(kg, g, t 등)까지 고려한 조사"""
    w = str(w)
    if w.endswith(("kg", "g", "t")):
        a = {"은는": "은", "이가": "이", "을를": "을", "과와": "과", "으로": "으로"}[p]
        return w + a
    if w.endswith(("cm", "mm", "km", "m", "L", "mL")):
        a = {"은는": "는", "이가": "가", "을를": "를", "과와": "와", "으로": "로"}[p]
        return w + a
    return J(w, p)


def pt(u, p):
    """단위 u 뒤에 붙는 조사만"""
    return ju(u, p)[len(u):]


def fh(n, d):
    """약분하지 않는 분수 HTML"""
    return f'<span class="fr"><span>{n}</span><span>{d}</span></span>'


def mh(w, n, d):
    """대분수 HTML (n=0이면 자연수)"""
    if n == 0:
        return str(w)
    return f"{w}{fh(n, d)}" if w else fh(n, d)


def mp(w, n, d):
    """대분수 평문"""
    if n == 0:
        return str(w)
    return f"{w} {n}/{d}" if w else f"{n}/{d}"


def imp_h(k, d):
    """가분수 k/d 를 대분수 HTML로"""
    w, n = divmod(k, d)
    return mh(w, n, d)


def imp_p(k, d):
    w, n = divmod(k, d)
    return mp(w, n, d)


def dz(x):
    return D(Decimal(x))


def kfmt(n):
    """큰 수 한글 섞어 쓰기: 320500000 -> 3억 2050만"""
    out = []
    for name, v in (("조", 10 ** 12), ("억", 10 ** 8), ("만", 10 ** 4)):
        q, n = divmod(n, v)
        if q:
            out.append(f"{q}{name}")
    if n:
        out.append(str(n))
    return " ".join(out) if out else "0"


def hm(t):
    h, m = divmod(t, 60)
    return f"{h}시간 {m}분" if m else f"{h}시간"


def clock(t):
    """하루 중 분 -> '오전/오후 h시 m분'"""
    h, m = divmod(t, 60)
    ap = "오전" if h < 12 else "낮" if h == 12 else "오후"
    hh = h if h <= 12 else h - 12
    return f"{ap} {hh}시 {m}분" if m else f"{ap} {hh}시"


def vbar(labels, vals, step, unit, title, hide=None):
    """세로 막대그래프 (눈금 한 칸 = step). hide: 막대를 지운 칸 번호"""
    top = -(-max(vals) // step) * step
    if top == max(vals):
        top += step
    nl = top // step
    W, H = 150, 104
    x0, y0, h = 26, 86, 70
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:40mm">',
         f'<text x="80" y="8" font-size="7.5" text-anchor="middle" fill="{CHAR}" font-weight="700">{title}</text>',
         f'<text x="{x0-3}" y="12" font-size="5.5" text-anchor="end" fill="#555">({unit})</text>']
    every = 1 if nl <= 6 else 2
    for k in range(nl + 1):
        y = y0 - h * k / nl
        s.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+116}" y2="{y:.1f}" stroke="#ccc" stroke-width="0.5"/>')
        if k % every == 0:
            s.append(f'<text x="{x0-3}" y="{y+2:.1f}" font-size="5.5" text-anchor="end" fill="#444">{k*step}</text>')
    n = len(vals)
    cw = 116 / n
    for i, (lb, v) in enumerate(zip(labels, vals)):
        x = x0 + i * cw + cw * 0.2
        bh = h * v / top
        if hide != i:
            s.append(f'<rect x="{x:.1f}" y="{y0-bh:.1f}" width="{cw*0.6:.1f}" height="{bh:.1f}" fill="{COLS[i%5]}"/>')
        else:
            s.append(f'<text x="{x+cw*0.3:.1f}" y="{y0-6}" font-size="8" text-anchor="middle" fill="{RED}">?</text>')
        s.append(f'<text x="{x+cw*0.3:.1f}" y="{y0+8}" font-size="6" text-anchor="middle" fill="#333">{lb}</text>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+116}" y2="{y0}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-h}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append("</svg>")
    return "".join(s)


def lgraph(labels, vals, step, unit, title, base=0):
    """꺾은선그래프 (눈금 한 칸 = step, 세로 눈금은 base부터)"""
    top = -(-max(vals) // step) * step
    if top == max(vals):
        top += step
    nl = (top - base) // step
    W, H = 150, 104
    x0, y0, h = 26, 86, 70
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:40mm">',
         f'<text x="80" y="8" font-size="7.5" text-anchor="middle" fill="{CHAR}" font-weight="700">{title}</text>',
         f'<text x="{x0-3}" y="12" font-size="5.5" text-anchor="end" fill="#555">({unit})</text>']
    every = 1 if nl <= 7 else 2
    for k in range(nl + 1):
        y = y0 - h * k / nl
        s.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+116}" y2="{y:.1f}" stroke="#ccc" stroke-width="0.5"/>')
        if k % every == 0:
            s.append(f'<text x="{x0-3}" y="{y+2:.1f}" font-size="5.5" text-anchor="end" fill="#444">{base+k*step}</text>')
    n = len(vals)
    cw = 116 / n
    pts = []
    for i, (lb, v) in enumerate(zip(labels, vals)):
        x = x0 + i * cw + cw / 2
        y = y0 - h * (v - base) / (top - base)
        pts.append((x, y))
        s.append(f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0-h}" stroke="#eee" stroke-width="0.5"/>')
        s.append(f'<text x="{x:.1f}" y="{y0+8}" font-size="5.5" text-anchor="middle" fill="#333">{lb}</text>')
    s.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{BLUE}" stroke-width="1.4"/>')
    for a, b in pts:
        s.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="1.8" fill="{BLUE}"/>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+116}" y2="{y0}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-h}" stroke="{CHAR}" stroke-width="0.8"/>')
    if base:
        s.append(f'<path d="M{x0-3},{y0-4} l3,-2 l0,0 l-3,-2 l3,-2" fill="none" stroke="{CHAR}" stroke-width="0.6"/>')
    s.append("</svg>")
    return "".join(s)


def picto(labels, vals, big, small, unit, title):
    """그림그래프: 큰 동그라미=big, 작은 동그라미=small"""
    n = len(vals)
    W, H = 150, 22 + 14 * n
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:42mm">',
         f'<text x="75" y="8" font-size="7.5" text-anchor="middle" fill="{CHAR}" font-weight="700">{title}</text>']
    for i, (lb, v) in enumerate(zip(labels, vals)):
        y = 18 + 14 * i
        s.append(f'<rect x="2" y="{y-6}" width="146" height="14" fill="none" stroke="#b8c99a" stroke-width="0.5"/>')
        s.append(f'<line x1="34" y1="{y-6}" x2="34" y2="{y+8}" stroke="#b8c99a" stroke-width="0.5"/>')
        s.append(f'<text x="18" y="{y+3}" font-size="6.5" text-anchor="middle" fill="#333">{lb}</text>')
        b, sm = divmod(v, big)
        sm //= small
        x = 42
        for _ in range(b):
            s.append(f'<circle cx="{x}" cy="{y+1}" r="4.6" fill="{GREEN}"/>')
            x += 11
        for _ in range(sm):
            s.append(f'<circle cx="{x}" cy="{y+1}" r="2.6" fill="{BLUE}"/>')
            x += 7
    y = 18 + 14 * n
    s.append(f'<circle cx="60" cy="{y}" r="4" fill="{GREEN}"/><text x="66" y="{y+2.5}" font-size="6.5">{N(big)}{unit}</text>')
    s.append(f'<circle cx="104" cy="{y}" r="2.6" fill="{BLUE}"/><text x="109" y="{y+2.5}" font-size="6.5">{N(small)}{unit}</text>')
    s.append("</svg>")
    return "".join(s)


def cells_svg(n, k, w=34):
    """n칸 띠에서 k칸 색칠"""
    cw = 130 / n
    s = [f'<svg viewBox="0 0 140 24" class="fig" style="width:{w}mm">']
    for i in range(n):
        s.append(f'<rect x="{5+i*cw:.1f}" y="4" width="{cw:.1f}" height="16" fill="{GREEN if i < k else "#fff"}" stroke="{DEEP}" stroke-width="0.8"/>')
    s.append("</svg>")
    return "".join(s)


def circ_svg(kind, n=3, rows=1):
    """원 그림: row(상자 안 한 줄), inner(큰 원 안 작은 원 2개), tri(세 원), sq(정사각형 안 원), chain(겹친 원), grid(rows×n)"""
    s = []
    if kind in ("row", "grid"):
        R = 10
        W, H = 2 * R * n, 2 * R * rows
        s.append(f'<rect x="5" y="5" width="{W}" height="{H}" fill="none" stroke="{DEEP}" stroke-width="1.2"/>')
        for j in range(rows):
            for i in range(n):
                s.append(f'<circle cx="{5+R+2*R*i}" cy="{5+R+2*R*j}" r="{R}" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1"/>')
        vb = (W + 10, H + 10)
    elif kind == "inner":
        s.append(f'<circle cx="45" cy="45" r="40" fill="none" stroke="{DEEP}" stroke-width="1.2"/>')
        for cx in (25, 65):
            s.append(f'<circle cx="{cx}" cy="45" r="20" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1"/>')
            s.append(f'<circle cx="{cx}" cy="45" r="1.2" fill="{RED}"/>')
        vb = (90, 90)
    elif kind == "tri":
        pts = [(30, 62), (70, 62), (50, 27.4)]
        for x, y in pts:
            s.append(f'<circle cx="{x}" cy="{y}" r="20" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1"/>')
        s.append(f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{RED}" stroke-width="1"/>')
        vb = (100, 88)
    elif kind == "sq":
        s.append(f'<rect x="5" y="5" width="60" height="60" fill="none" stroke="{DEEP}" stroke-width="1.2"/>')
        s.append(f'<circle cx="35" cy="35" r="30" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1"/>')
        s.append(f'<line x1="35" y1="35" x2="65" y2="35" stroke="{RED}" stroke-width="1"/><circle cx="35" cy="35" r="1.3" fill="{RED}"/>')
        vb = (70, 70)
    else:  # chain
        R = 14
        for i in range(n):
            s.append(f'<circle cx="{5+R+R*i}" cy="{5+R}" r="{R}" fill="none" stroke="{BLUE}" stroke-width="1"/>')
            s.append(f'<circle cx="{5+R+R*i}" cy="{5+R}" r="1.1" fill="{RED}"/>')
        s.append(f'<line x1="5" y1="{5+R}" x2="{5+R*(n+1)}" y2="{5+R}" stroke="{RED}" stroke-width="0.8"/>')
        vb = (R * (n + 1) + 10, 2 * R + 10)
    w = min(40, max(20, vb[0] * 0.3))
    return f'<svg viewBox="0 0 {vb[0]} {vb[1]}" class="fig" style="width:{w:.0f}mm">' + "".join(s) + "</svg>"


def shape_svg(pts, labels=(), w=32, extra=""):
    """다각형 + 글자 [(x,y,글)]"""
    s = [f'<svg viewBox="0 0 110 80" class="fig" style="width:{w}mm">',
         f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>', extra]
    for x, y, t in labels:
        s.append(f'<text x="{x}" y="{y}" font-size="8" text-anchor="middle" fill="#222">{t}</text>')
    s.append("</svg>")
    return "".join(s)


def tri_ang_svg(a, b, c="?"):
    """삼각형 세 각 표시"""
    return shape_svg([(12, 68), (98, 68), (40, 10)], [(28, 64, a), (80, 64, b), (41, 26, c)])


def rect_svg(w_lab, h_lab, square=False):
    """직사각형 (오른쪽 글자 칸 넉넉히)"""
    rw, rh = (46, 46) if square else (70, 40)
    return (f'<svg viewBox="0 0 120 66" class="fig" style="width:32mm">'
            f'<rect x="8" y="6" width="{rw}" height="{rh}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<text x="{8+rw/2}" y="{6+rh+10}" font-size="8" text-anchor="middle" fill="#222">{w_lab}</text>'
            f'<text x="{8+rw+3}" y="{6+rh/2+3}" font-size="8" fill="#222">{h_lab}</text></svg>')


def quad_ang_svg(a, b, c, d="?"):
    return shape_svg([(10, 70), (100, 70), (84, 12), (28, 18)],
                     [(22, 66, a), (88, 66, b), (78, 24, c), (32, 30, d)])


def reg_svg(n, lab=""):
    import math
    pts = []
    for i in range(n):
        t = -math.pi / 2 + 2 * math.pi * i / n + (math.pi / n if n % 2 == 0 else 0)
        pts.append((round(55 + 32 * math.cos(t), 1), round(42 + 32 * math.sin(t), 1)))
    return shape_svg(pts, [(55, 45, lab)] if lab else (), w=26)


# ================= 3-1 =================
# ---------- Part 1 세 자리 수의 덧셈 ----------
def g31_1_1(r):
    a, b = r.randint(150, 560), r.randint(120, 430); n = nm(r)
    q = r.choice([f"도서관에 동화책이 {a}권, 위인전이 {b}권 있습니다. 동화책과 위인전은 모두 몇 권일까요?",
                  f"과수원에서 어제 사과를 {a}개, 오늘 {b}개 땄습니다. 이틀 동안 딴 사과는 모두 몇 개일까요?",
                  f"{J(n,'은는')} 줄넘기를 어제 {a}번, 오늘 {b}번 했습니다. 이틀 동안 한 줄넘기는 모두 몇 번일까요?"])
    u = "권" if "권" in q else "개" if "사과" in q else "번"
    return P(q, f"{a}+{b}={a+b}", f"{a+b}{u}", "합치기")


def g31_1_2(r):
    x, y = r.randint(180, 520), r.randint(125, 380)
    q, u = r.choice([(f"공연장에 관객이 {x}명 앉아 있었습니다. 공연이 시작되기 전에 {y}명이 더 들어왔습니다. 공연장에 있는 관객은 모두 몇 명일까요?", "명"),
                     (f"빵집에서 아침에 빵을 {x}개 구웠고, 오후에 {y}개를 더 구웠습니다. 오늘 구운 빵은 모두 몇 개일까요?", "개"),
                     (f"저금통에 동전이 {x}개 있었습니다. 이번 달에 {y}개를 더 넣었다면 저금통의 동전은 모두 몇 개일까요?", "개")])
    return P(q, f"{x}+{y}={x+y}", f"{x+y}{u}", "늘어나기")


def g31_1_3(r):
    a, b, c = r.randint(210, 480), r.randint(150, 450), r.randint(130, 400)
    v = r.randint(0, 1)
    if v:
        q = f"집에서 문구점까지 {a}m, 문구점에서 학교까지 {b}m입니다. 집에서 문구점을 지나 학교까지 가는 거리는 몇 m일까요?"
    else:
        q = f"{J(nm(r),'은는')} 자전거를 타고 공원 길 {a}m를 달린 뒤, 강변 길 {b}m를 더 달렸습니다. 모두 몇 m를 달렸을까요?"
    return P(q, f"{a}+{b}={a+b}", f"{a+b}m", "거리 합치기")


def g31_1_4(r):
    x, a = r.randint(250, 600), r.randint(120, 380)
    v = r.randint(0, 1)
    if v:
        q = f"어떤 수에서 {J(a,'을를')} 뺐더니 {J(x,'이가')} 되었습니다. 어떤 수는 얼마일까요?"
        return P(q, f"□-{a}={x}, □={x}+{a}={x+a}", f"{x+a}", "어떤 수 구하기")
    n = nm(r)
    q = f"{J(n,'은는')} 색종이를 {a}장 사용하고 {x}장이 남았습니다. 처음에 가지고 있던 색종이는 몇 장일까요?"
    return P(q, f"□-{a}={x}, □={x}+{a}={x+a}", f"{x+a}장", "처음 수 구하기")


def g31_1_5(r):
    days = ["월", "화", "수", "목", "금"]
    v = [r.randint(115, 460) for _ in days]
    i, j = sorted(r.sample(range(5), 2))
    plc = r.choice(["도서관", "과학관", "수영장"])
    fig = table_html(["요일", "사람 수(명)"], [[d_, x] for d_, x in zip(days, v)])
    return P(f"요일별 {plc}에 온 사람 수를 나타낸 표입니다. {days[i]}요일과 {days[j]}요일에 온 사람은 모두 몇 명일까요?",
             f"{v[i]}+{v[j]}={v[i]+v[j]}", f"{v[i]+v[j]}명", "표 읽기(합)", fig)


def g31_1_6(r):
    x, a = r.randint(150, 500), r.randint(110, 290)
    while x - a < 30:
        x, a = r.randint(150, 500), r.randint(110, 290)
    b = x - a
    return P(f"어떤 수에 {J(a,'을를')} 더해야 할 것을 잘못하여 뺐더니 {J(b,'이가')} 되었습니다. 바르게 계산하면 얼마일까요?",
             f"□-{a}={b}, □={b}+{a}={x}, {x}+{a}={x+a}", f"{x+a}", "바르게 계산")


# ---------- Part 2 세 자리 수의 뺄셈 ----------
def g31_2_1(r):
    x = r.randint(400, 900); y = r.randint(150, x - 60)
    q, u = r.choice([(f"색종이가 {x}장 있었습니다. 미술 시간에 {y}장을 사용했다면 남은 색종이는 몇 장일까요?", "장"),
                     (f"기차에 {x}명이 타고 있었습니다. 이번 역에서 {y}명이 내렸다면 기차에 남은 사람은 몇 명일까요?", "명"),
                     (f"농장에 달걀이 {x}개 있었습니다. 오늘 {y}개를 팔았다면 남은 달걀은 몇 개일까요?", "개")])
    return P(q, f"{x}-{y}={x-y}", f"{x-y}{u}", "덜어내기")


def g31_2_2(r):
    x, y = r.randint(300, 850), r.randint(150, 700)
    while abs(x - y) < 20:
        y = r.randint(150, 700)
    a, b = nm(r, 2)
    v = r.randint(0, 1)
    big, d = (a if x > y else b), abs(x - y)
    if v:
        q = f"{J(a,'은는')} 오늘 {x}걸음, {J(b,'은는')} {y}걸음을 걸었습니다. 누가 몇 걸음 더 많이 걸었을까요?"
        ans = f"{big}, {d}걸음"
    else:
        q = f"가 학교 학생은 {x}명, 나 학교 학생은 {y}명입니다. 어느 학교 학생이 몇 명 더 많을까요?"
        ans = f"{'가' if x > y else '나'} 학교, {d}명"
    return P(q, f"{max(x,y)}-{min(x,y)}={d}", ans, "비교하기")


def g31_2_3(r):
    g = r.randint(500, 950); h = r.randint(150, g - 80)
    n = nm(r)
    q, u = r.choice([(f"{J(n,'은는')} 책 {g}쪽을 다 읽으려고 합니다. 지금까지 {h}쪽을 읽었다면 몇 쪽을 더 읽어야 할까요?", "쪽"),
                     (f"우리 학교는 빈 병을 {g}개 모으기로 했습니다. 지금까지 {h}개를 모았다면 몇 개를 더 모아야 할까요?", "개"),
                     (f"{J(n,'은는')} 붙임딱지 {g}장을 모으려고 합니다. 지금 {h}장이 있다면 몇 장이 더 있어야 할까요?", "장")])
    return P(q, f"{g}-{h}={g-h}", f"{g-h}{u}", "부족한 수")


def g31_2_4(r):
    x, a = r.randint(150, 500), r.randint(120, 450)
    v = r.randint(0, 1)
    if v:
        q = f"어떤 수에 {J(a,'을를')} 더했더니 {J(x+a,'이가')} 되었습니다. 어떤 수는 얼마일까요?"
        return P(q, f"□+{a}={x+a}, □={x+a}-{a}={x}", f"{x}", "어떤 수 구하기")
    q = f"상자에 귤을 {a}개 더 넣었더니 귤이 모두 {x+a}개가 되었습니다. 처음 상자에 있던 귤은 몇 개일까요?"
    return P(q, f"□+{a}={x+a}, □={x+a}-{a}={x}", f"{x}개", "처음 수 구하기")


def g31_2_5(r):
    labs = ["가 마을", "나 마을", "다 마을"]
    v = r.sample(range(210, 890), 3)
    i, j = (v.index(max(v)), v.index(min(v)))
    thing = r.choice(["감자", "고구마", "옥수수"])
    fig = table_html(["마을", f"{thing}(상자)"], [[l, x] for l, x in zip(labs, v)])
    return P(f"마을별로 캔 {thing} 상자 수입니다. 가장 많이 캔 마을은 가장 적게 캔 마을보다 몇 상자 더 캤을까요?",
             f"{v[i]}-{v[j]}={v[i]-v[j]}", f"{v[i]-v[j]}상자", "표 읽기(차)", fig)


def g31_2_6(r):
    while True:
        x, y, z = r.randint(250, 600), r.randint(110, 350), r.randint(150, 500)
        if 0 < x + y - z and x + y <= 999:
            break
    q, u = r.choice([(f"빵집에 빵이 {x}개 있었습니다. 오후에 {y}개를 더 굽고, {z}개를 팔았습니다. 남은 빵은 몇 개일까요?", "개"),
                     (f"주차장에 차가 {x}대 있었습니다. {y}대가 더 들어오고 {z}대가 나갔습니다. 지금 주차장에 있는 차는 몇 대일까요?", "대")])
    return P(q, f"{x}+{y}-{z}={x+y-z}", f"{x+y-z}{u}", "더하고 빼기")


# ---------- Part 3 평면도형 ----------
def g31_3_1(r):
    a, b = r.randint(12, 45), r.randint(6, 30)
    while a == b:
        b = r.randint(6, 30)
    q = r.choice([f"가로 {a}cm, 세로 {b}cm인 직사각형 모양 액자가 있습니다. 액자의 네 변의 길이를 모두 더하면 몇 cm일까요?",
                  f"가로 {a}cm, 세로 {b}cm인 직사각형 모양 공책의 가장자리를 따라 끈을 한 바퀴 붙였습니다. 붙인 끈은 몇 cm일까요?"])
    return P(q, f"{a}+{b}+{a}+{b}={2*(a+b)}", f"{2*(a+b)}cm", "직사각형 네 변", rect_svg(f"{a}cm", f"{b}cm"))


def g31_3_2(r):
    a = r.randint(7, 45)
    q = r.choice([f"한 변이 {a}cm인 정사각형 모양 손수건이 있습니다. 손수건의 네 변의 길이의 합은 몇 cm일까요?",
                  f"철사를 겹치지 않게 구부려 한 변이 {a}cm인 정사각형을 만들었습니다. 사용한 철사는 몇 cm일까요?"])
    return P(q, f"{a}+{a}+{a}+{a}={4*a}", f"{4*a}cm", "정사각형 네 변", rect_svg(f"{a}cm", f"{a}cm", True))


def g31_3_3(r):
    t, s = r.randint(2, 9), r.randint(2, 9)
    q = r.choice([f"색종이로 삼각형 {t}개와 사각형 {s}개를 오렸습니다. 오린 도형들의 꼭짓점은 모두 몇 개일까요?",
                  f"수수깡으로 삼각형 {t}개와 사각형 {s}개를 만들었습니다. 수수깡은 모두 몇 개 필요했을까요? (변 하나에 수수깡 1개)"])
    return P(q, f"3×{t}={3*t}, 4×{s}={4*s}, {3*t}+{4*s}={3*t+4*s}", f"{3*t+4*s}개", "꼭짓점·변 세기")


def g31_3_4(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    q = r.choice([f"직사각형 모양 카드 {a}장과 직각삼각형 모양 카드 {b}장이 있습니다. 카드들에 있는 직각은 모두 몇 개일까요?",
                  f"정사각형 {a}개와 직각삼각형 {b}개를 그렸습니다. 그린 도형에 있는 직각은 모두 몇 개일까요?"])
    return P(q, f"4×{a}={4*a}, {4*a}+{b}={4*a+b}", f"{4*a+b}개", "직각 세기")


def g31_3_5(r):
    a = r.randint(4, 25); k = r.choice([2, 3])
    W = a * k
    return P(f"한 변이 {a}cm인 정사각형 {k}개를 겹치지 않게 옆으로 이어 붙여 직사각형을 만들었습니다. 만든 직사각형의 네 변의 길이의 합은 몇 cm일까요?",
             f"가로 {'+'.join([str(a)]*k)}={W}, {W}+{a}+{W}+{a}={2*(W+a)}", f"{2*(W+a)}cm", "이어 붙이기", rect_svg(f"{W}cm", f"{a}cm"))


def g31_3_6(r):
    v = [r.randint(2, 9) for _ in range(3)]
    fig = table_html(["도형", "개수"], [["삼각형", v[0]], ["사각형", v[1]], ["원", v[2]]])
    return P(f"{J(nm(r),'이가')} 그린 도형의 수를 나타낸 표입니다. 그린 도형의 변은 모두 몇 개일까요? (원은 변이 없습니다.)",
             f"3×{v[0]}={3*v[0]}, 4×{v[1]}={4*v[1]}, {3*v[0]}+{4*v[1]}={3*v[0]+4*v[1]}", f"{3*v[0]+4*v[1]}개", "표 읽기(변)", fig)


# ---------- Part 4 나눗셈 ----------
def g31_4_1(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    q, u = r.choice([(f"사탕 {a*b}개를 친구 {b}명에게 똑같이 나누어 주려고 합니다. 한 명에게 몇 개씩 줄 수 있을까요?", "개"),
                     (f"연필 {a*b}자루를 {b}모둠에 똑같이 나누어 주려고 합니다. 한 모둠에 몇 자루씩 줄 수 있을까요?", "자루"),
                     (f"꽃 {a*b}송이를 꽃병 {b}개에 똑같이 나누어 꽂으려고 합니다. 꽃병 한 개에 몇 송이씩 꽂으면 될까요?", "송이")])
    return P(q, f"{a*b}÷{b}={a}", f"{a}{u}", "똑같이 나누기")


def g31_4_2(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    q, u = r.choice([(f"쿠키 {a*b}개를 한 봉지에 {a}개씩 담으려고 합니다. 봉지는 몇 개 필요할까요?", "개"),
                     (f"학생 {a*b}명이 한 모둠에 {a}명씩 모둠을 만들었습니다. 모둠은 몇 개일까요?", "개"),
                     (f"공책 {a*b}권을 {a}권씩 묶었습니다. 공책은 몇 묶음이 될까요?", "묶음")])
    return P(q, f"{a*b}÷{a}={b}", f"{b}{u}", "몇 묶음")


def g31_4_3(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    if r.randint(0, 1):
        return P(f"길이가 {a*b}cm인 끈을 똑같이 {b}도막으로 잘랐습니다. 한 도막의 길이는 몇 cm일까요?",
                 f"{a*b}÷{b}={a}", f"{a}cm", "길이 나누기")
    return P(f"길이가 {a*b}cm인 리본을 {a}cm씩 잘랐습니다. 리본은 몇 도막이 될까요?",
             f"{a*b}÷{a}={b}", f"{b}도막", "길이 나누기")


def g31_4_4(r):
    k = r.randint(3, 9)
    fr = ["사과", "배", "귤"]
    v = [k * r.randint(2, 9) for _ in fr]
    i = r.randrange(3)
    fig = table_html(["과일", "개수(개)"], [[f, x] for f, x in zip(fr, v)])
    return P(f"과일 가게에 있는 과일 수입니다. 과일을 종류별로 바구니 {k}개에 똑같이 나누어 담으려고 합니다. 바구니 한 개에 {J(fr[i],'은는')} 몇 개씩 담을까요?",
             f"{v[i]}÷{k}={v[i]//k}", f"{v[i]//k}개", "표 읽기(나눗셈)", fig)


def g31_4_5(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    n = nm(r)
    q = r.choice([f"{J(n,'은는')} 동화책 {a*b}쪽을 {b}일 동안 날마다 똑같은 쪽수씩 읽었습니다. 하루에 몇 쪽씩 읽었을까요?",
                  f"의자 {a*b}개를 {b}줄로 똑같이 놓으려고 합니다. 한 줄에 의자를 몇 개씩 놓아야 할까요?"])
    u = "쪽" if "쪽" in q else "개"
    return P(q, f"{a*b}÷{b}={a}", f"{a}{u}", "똑같이 나누기")


# ---------- Part 5 곱셈과 나눗셈의 관계 ----------
def g31_5_1(r):
    a, x = r.randint(2, 9), r.randint(2, 9)
    v = r.randint(0, 2)
    if v == 0:
        q = f"어떤 수에 {J(a,'을를')} 곱했더니 {J(a*x,'이가')} 되었습니다. 어떤 수는 얼마일까요?"
        return P(q, f"□×{a}={a*x}, □={a*x}÷{a}={x}", f"{x}", "어떤 수 구하기")
    if v == 1:
        q = f"한 상자에 구슬이 {a}개씩 들어 있습니다. 구슬이 모두 {a*x}개라면 상자는 몇 개일까요?"
        return P(q, f"{a}×□={a*x}, □={a*x}÷{a}={x}", f"{x}개", "곱셈으로 나눗셈")
    q = f"친구 {a}명에게 색종이를 똑같이 나누어 주었더니 모두 {a*x}장이 필요했습니다. 한 명에게 몇 장씩 주었을까요?"
    return P(q, f"{a}×□={a*x}, □={a*x}÷{a}={x}", f"{x}장", "곱셈으로 나눗셈")


def g31_5_2(r):
    while True:
        a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)
        if a * b % c == 0 and a * b // c <= 9 and c not in (a, b):
            break
    q = r.choice([f"사탕이 한 봉지에 {a}개씩 {b}봉지 있습니다. 이 사탕을 {c}명이 똑같이 나누어 가지면 한 명이 몇 개씩 가질까요?",
                  f"한 줄에 {a}명씩 {b}줄로 선 학생들이 다시 {c}모둠으로 똑같이 나뉘었습니다. 한 모둠은 몇 명일까요?"])
    u = "개" if "사탕" in q else "명"
    return P(q, f"{a}×{b}={a*b}, {a*b}÷{c}={a*b//c}", f"{a*b//c}{u}", "곱하고 나누기")


def g31_5_3(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    q = r.choice([f"친구 {b}명에게 딱지를 {a}장씩 나누어 주었더니 꼭 맞았습니다. 처음에 있던 딱지는 몇 장일까요?",
                  f"구슬을 {a}개씩 {b}묶음으로 나누었더니 남는 것이 없었습니다. 구슬은 모두 몇 개일까요?"])
    u = "장" if "딱지" in q else "개"
    return P(q, f"□÷{b}={a}, □={a}×{b}={a*b}" if "딱지" in q else f"□÷{a}={b}, □={a}×{b}={a*b}", f"{a*b}{u}", "처음 수 구하기")


def g31_5_4(r):
    while True:
        a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)
        if a * b % c == 0 and a * b // c <= 9 and c != a:
            break
    return P(f"의자를 한 줄에 {a}개씩 {b}줄로 놓았습니다. 이 의자를 다시 한 줄에 {c}개씩 놓으면 몇 줄이 될까요?",
             f"{a}×{b}={a*b}, {a*b}÷{c}={a*b//c}", f"{a*b//c}줄", "다시 나누기")


def g31_5_5(r):
    k = r.randint(3, 9)
    cls = ["1모둠", "2모둠", "3모둠"]
    v = [r.randint(2, 9) for _ in cls]
    i = r.randrange(3)
    item = r.choice([("연필", "자루"), ("공책", "권"), ("색종이", "장")])
    fig = table_html(["모둠", "사람 수(명)"], [[c, x] for c, x in zip(cls, v)])
    return P(f"모둠별 사람 수입니다. 한 사람에게 {J(item[0],'을를')} {k}{item[1]}씩 주려면 {cls[i]}에는 {item[0]} 몇 {J(item[1],'이가')} 필요할까요?",
             f"{v[i]}×{k}={v[i]*k}", f"{v[i]*k}{item[1]}", "표 읽기(곱셈)", fig)


# ---------- Part 6 곱셈 (두 자리 수×한 자리 수) ----------
def g31_6_1(r):
    a, b = r.randint(12, 48), r.randint(2, 9)
    q, u = r.choice([(f"한 상자에 색연필이 {a}자루씩 들어 있습니다. {b}상자에 든 색연필은 모두 몇 자루일까요?", "자루"),
                     (f"달걀이 한 판에 {a}개씩 있습니다. {b}판에 있는 달걀은 모두 몇 개일까요?", "개"),
                     (f"버스 한 대에 {a}명씩 탔습니다. 버스 {b}대에 탄 사람은 모두 몇 명일까요?", "명")])
    return P(q, f"{a}×{b}={a*b}", f"{a*b}{u}", "묶음 곱하기")


def g31_6_2(r):
    a, b = r.randint(12, 45), r.randint(3, 9); n = nm(r)
    q, u = r.choice([(f"{J(n,'은는')} 하루에 책을 {a}쪽씩 읽습니다. {b}일 동안 읽는 책은 모두 몇 쪽일까요?", "쪽"),
                     (f"{J(n,'은는')} 매일 줄넘기를 {a}번씩 합니다. {b}일 동안 한 줄넘기는 모두 몇 번일까요?", "번"),
                     (f"{J(n,'은는')} 날마다 {a}분씩 피아노를 칩니다. {b}일 동안 피아노를 친 시간은 모두 몇 분일까요?", "분")])
    return P(q, f"{a}×{b}={a*b}", f"{a*b}{u}", "날마다 곱하기")


def g31_6_3(r):
    a = r.randint(12, 45)
    q, u = r.choice([(f"{J(nm(r),'은는')} 일주일 동안 매일 {a}분씩 걸었습니다. 일주일 동안 걸은 시간은 모두 몇 분일까요?", "분"),
                     (f"한 주(7일) 동안 날마다 우유를 {a}통씩 배달했습니다. 한 주 동안 배달한 우유는 모두 몇 통일까요?", "통")])
    return P(q, f"{a}×7={a*7}", f"{a*7}{u}", "일주일 곱하기")


def g31_6_4(r):
    things = [("연필", "자루", r.randint(12, 24)), ("지우개", "개", r.randint(10, 30)), ("공책", "권", r.randint(10, 20))]
    i = r.randrange(3); k = r.randint(3, 9)
    t = things[i]
    fig = table_html(["물건", "한 상자"], [[a, f"{c}{b}"] for a, b, c in things])
    return P(f"문구점에서 한 상자에 든 물건의 수입니다. {t[0]} {k}상자에 든 {J(t[0],'은는')} 모두 몇 {t[1]}일까요?",
             f"{t[2]}×{k}={t[2]*k}", f"{t[2]*k}{t[1]}", "표 읽기(곱셈)", fig)


def g31_6_5(r):
    a = r.randint(11, 49); k = r.choice([3, 4])
    shape = "정사각형" if k == 4 else "정삼각형"
    if k == 3:
        q = f"세 변의 길이가 모두 {a}cm인 삼각형 모양 표지판이 있습니다. 세 변의 길이의 합은 몇 cm일까요?"
    else:
        q = f"한 변이 {a}cm인 정사각형 모양 방석이 있습니다. 방석의 네 변의 길이의 합은 몇 cm일까요?"
    return P(q, f"{a}×{k}={a*k}", f"{a*k}cm", "변의 길이 합")


# ---------- Part 7 곱셈 활용 ----------
def g31_7_1(r):
    a, b = nm(r, 2); x, k = r.randint(12, 45), r.randint(2, 6)
    q = r.choice([f"{J(a,'은는')} 붙임딱지를 {x}장 모았고, {J(b,'은는')} {a}의 {k}배를 모았습니다. {J(b,'은는')} 붙임딱지를 몇 장 모았을까요?",
                  f"동생의 줄넘기 기록은 {x}번이고, 형은 동생의 {k}배를 넘었습니다. 형은 줄넘기를 몇 번 넘었을까요?"])
    u = "장" if "딱지" in q else "번"
    return P(q, f"{x}×{k}={x*k}", f"{x*k}{u}", "몇 배")


def g31_7_2(r):
    a, b, c = r.randint(12, 36), r.randint(3, 8), r.randint(3, 11)
    q, u = r.choice([(f"귤이 한 봉지에 {a}개씩 {b}봉지 있고, 낱개로 {c}개가 더 있습니다. 귤은 모두 몇 개일까요?", "개"),
                     (f"색종이가 한 묶음에 {a}장씩 {b}묶음 있고, 낱장이 {c}장 있습니다. 색종이는 모두 몇 장일까요?", "장")])
    return P(q, f"{a}×{b}={a*b}, {a*b}+{c}={a*b+c}", f"{a*b+c}{u}", "묶음과 낱개")


def g31_7_3(r):
    a, b, c, d = r.randint(12, 30), r.randint(2, 6), r.randint(12, 30), r.randint(2, 6)
    q, u = r.choice([(f"사과가 한 상자에 {a}개씩 {b}상자, 배가 한 상자에 {c}개씩 {d}상자 있습니다. 사과와 배는 모두 몇 개일까요?", "개"),
                     (f"3학년은 한 줄에 {a}명씩 {b}줄, 4학년은 한 줄에 {c}명씩 {d}줄로 섰습니다. 3학년과 4학년은 모두 몇 명일까요?", "명")])
    return P(q, f"{a}×{b}={a*b}, {c}×{d}={c*d}, {a*b}+{c*d}={a*b+c*d}", f"{a*b+c*d}{u}", "곱하고 더하기")


def g31_7_4(r):
    while True:
        a, b, c, d = r.randint(12, 40), r.randint(3, 8), r.randint(12, 40), r.randint(2, 6)
        if a * b - c * d > 5:
            break
    return P(f"빨간 구슬은 한 봉지에 {a}개씩 {b}봉지, 파란 구슬은 한 봉지에 {c}개씩 {d}봉지 있습니다. 빨간 구슬은 파란 구슬보다 몇 개 더 많을까요?",
             f"{a}×{b}={a*b}, {c}×{d}={c*d}, {a*b}-{c*d}={a*b-c*d}", f"{a*b-c*d}개", "곱하고 빼기")


def g31_7_5(r):
    a, x = r.randint(2, 9), r.randint(11, 30)
    while (a * x) > 99 or x * a < 20:
        a, x = r.randint(2, 9), r.randint(11, 30)
    return P(f"어떤 수에 {J(a,'을를')} 더해야 할 것을 잘못하여 곱했더니 {J(a*x,'이가')} 되었습니다. 바르게 계산하면 얼마일까요?",
             f"□×{a}={a*x}, □={a*x}÷{a}={x}, {x}+{a}={x+a}", f"{x+a}", "바르게 계산")



def g31_7_6(r):
    fr = [("사과", r.randint(12, 30)), ("배", r.randint(10, 24)), ("귤", r.randint(25, 48))]
    i, j = r.sample(range(3), 2); a, b = r.randint(2, 6), r.randint(2, 6)
    fig = table_html(["과일", "한 상자(개)"], [[x, y] for x, y in fr])
    t = fr[i][1] * a + fr[j][1] * b
    return P(f"과일 한 상자에 든 개수입니다. {fr[i][0]} {a}상자와 {fr[j][0]} {b}상자에 든 과일은 모두 몇 개일까요?",
             f"{fr[i][1]}×{a}={fr[i][1]*a}, {fr[j][1]}×{b}={fr[j][1]*b}, {fr[i][1]*a}+{fr[j][1]*b}={t}", f"{t}개", "표 읽기(곱셈)", fig)

# ---------- Part 8 길이 (mm, km) ----------
def g31_8_1(r):
    a, b = r.randint(3, 19), r.randint(1, 9)
    obj = r.choice(["연필", "크레파스", "지우개", "풀", "머리핀"])
    if r.randint(0, 1):
        return P(f"{obj}의 길이를 재었더니 {a}cm {b}mm였습니다. 이 {obj}의 길이는 몇 mm일까요?",
                 f"{a}cm={a*10}mm, {a*10}+{b}={a*10+b}", f"{a*10+b}mm", "단위 바꾸기")
    return P(f"{obj}의 길이가 {a*10+b}mm입니다. 이 {obj}의 길이는 몇 cm 몇 mm일까요?",
             f"{a*10+b}mm={a*10}mm+{b}mm", f"{a}cm {b}mm", "단위 바꾸기")


def g31_8_2(r):
    a, b, c, d = r.randint(5, 25), r.randint(1, 9), r.randint(3, 20), r.randint(1, 9)
    if r.randint(0, 1):
        t = a * 10 + b + c * 10 + d
        return P(f"빨간 테이프 {a}cm {b}mm와 파란 테이프 {c}cm {d}mm를 겹치지 않게 이어 붙였습니다. 이은 테이프는 몇 cm 몇 mm일까요?",
                 f"{a}cm {b}mm+{c}cm {d}mm={t//10}cm {t%10}mm", f"{t//10}cm {t%10}mm", "길이 더하기")
    x, y = a * 10 + b, c * 10 + d
    if x < y:
        x, y = y, x
    if x == y:
        x += 13
    t = x - y
    return P(f"{J(nm(r),'은는')} 길이가 {x//10}cm {x%10}mm인 끈에서 {y//10}cm {y%10}mm를 잘라 썼습니다. 남은 끈은 몇 cm 몇 mm일까요?",
             f"{x//10}cm {x%10}mm-{y//10}cm {y%10}mm={t//10}cm {t%10}mm", f"{t//10}cm {t%10}mm", "길이 빼기")


def g31_8_3(r):
    a, b, c, d = r.randint(1, 4), r.randint(150, 950), r.randint(1, 3), r.randint(150, 950)
    t = (a + c) * 1000 + b + d
    q = r.choice([f"집에서 도서관까지 {a}km {b}m, 도서관에서 공원까지 {c}km {d}m입니다. 집에서 도서관을 지나 공원까지는 몇 km 몇 m일까요?",
                  f"{J(nm(r),'은는')} 어제 {a}km {b}m, 오늘 {c}km {d}m를 걸었습니다. 이틀 동안 걸은 거리는 몇 km 몇 m일까요?"])
    return P(q, f"{a}km {b}m+{c}km {d}m={t//1000}km {t%1000}m", f"{t//1000}km {t%1000}m", "km 더하기")


def g31_8_4(r):
    while True:
        a, b, c, d = r.randint(2, 6), r.randint(100, 900), r.randint(1, 4), r.randint(100, 900)
        x, y = a * 1000 + b, c * 1000 + d
        if x - y > 200:
            break
    t = x - y
    q = r.choice([f"산 입구에서 정상까지 {a}km {b}m입니다. {c}km {d}m를 올라갔다면 정상까지 남은 거리는 몇 km 몇 m일까요?",
                  f"마라톤 연습 코스는 {a}km {b}m입니다. {J(nm(r),'이가')} {c}km {d}m를 달렸다면 남은 거리는 몇 km 몇 m일까요?"])
    return P(q, f"{a}km {b}m-{c}km {d}m={t//1000}km {t%1000}m", f"{t//1000}km {t%1000}m" if t % 1000 else f"{t//1000}km", "km 빼기")


def g31_8_5(r):
    ns = nm(r, 3)
    v = [r.randrange(350, 990, 10) for _ in ns]
    i, j = r.sample(range(3), 2)
    t = v[i] + v[j]
    fig = table_html(["이름", "걸은 거리"], [[n, f"{x}m"] for n, x in zip(ns, v)])
    return P(f"세 사람이 아침에 걸은 거리입니다. {J(ns[i],'과와')} {ns[j]}가 걸은 거리를 더하면 몇 km 몇 m일까요?",
             f"{v[i]}+{v[j]}={t}(m)", f"{t//1000}km {t%1000}m" if t >= 1000 else f"{t}m", "표 읽기(거리)", fig)


# ---------- Part 9 시간 (초, 시간의 덧셈과 뺄셈) ----------
def g31_9_1(r):
    m, s = r.randint(1, 4), r.randint(5, 55)
    act = r.choice(["오래 매달리기", "물속에서 숨 참기", "노래 한 곡"])
    if r.randint(0, 1):
        return P(f"{J(nm(r),'이가')} {act}에 걸린 시간은 {m}분 {s}초입니다. 몇 초일까요?",
                 f"{m}분={m*60}초, {m*60}+{s}={m*60+s}", f"{m*60+s}초", "단위 바꾸기")
    t = m * 60 + s
    return P(f"{act}에 걸린 시간이 {t}초입니다. 몇 분 몇 초일까요?",
             f"{t}초={m*60}초+{s}초", f"{m}분 {s}초", "단위 바꾸기")


def g31_9_2(r):
    h, m = r.randint(1, 7), r.randrange(5, 60, 5); dh, dm = r.randint(0, 2), r.randrange(10, 60, 5)
    if dh == 0:
        dh = 1
    t = h * 60 + m + dh * 60 + dm
    act = r.choice(["영화를 보기", "숙제를 하기", "축구 연습을 하기"])
    return P(f"오후 {h}시 {m}분에 {act} 시작해서 {dh}시간 {dm}분 동안 했습니다. 끝난 시각은 몇 시 몇 분일까요?",
             f"{h}시 {m}분+{dh}시간 {dm}분={t//60}시 {t%60}분", f"오후 {t//60}시 {t%60}분" if t % 60 else f"오후 {t//60}시", "끝난 시각")


def g31_9_3(r):
    h1, m1 = r.randint(9, 11), r.randrange(0, 60, 5)
    d = r.randrange(40, 200, 5)
    t1 = h1 * 60 + m1; t2 = t1 + d
    s1, s2 = clock(t1), clock(t2)
    q = r.choice([f"기차가 {s1}에 출발하여 {s2}에 도착했습니다. 기차를 탄 시간은 몇 시간 몇 분일까요?",
                  f"놀이공원에 {s1}에 들어가서 {s2}에 나왔습니다. 놀이공원에 있었던 시간은 몇 시간 몇 분일까요?"])
    return P(q, f"{t2//60}시 {t2%60}분-{t1//60}시 {t1%60}분={hm(d) if d >= 60 else str(d)+'분'}", hm(d) if d >= 60 else f"{d}분", "걸린 시간")


def g31_9_4(r):
    m1, s1, m2, s2 = r.randint(1, 5), r.randint(10, 55), r.randint(1, 5), r.randint(10, 55)
    t = (m1 + m2) * 60 + s1 + s2
    if r.randint(0, 1):
        return P(f"{J(nm(r),'은는')} 노래 두 곡을 들었습니다. 첫 곡은 {m1}분 {s1}초, 둘째 곡은 {m2}분 {s2}초였습니다. 두 곡을 듣는 데 걸린 시간은 몇 분 몇 초일까요?",
                 f"{m1}분 {s1}초+{m2}분 {s2}초={t//60}분 {t%60}초", f"{t//60}분 {t%60}초" if t % 60 else f"{t//60}분", "시간 더하기")
    x, y = (m1 * 60 + s1, m2 * 60 + s2)
    if x < y:
        x, y = y, x
    if x == y:
        x += 17
    d = x - y
    return P(f"달리기 기록이 형은 {y//60}분 {y%60}초, 동생은 {x//60}분 {x%60}초입니다. 형은 동생보다 몇 분 몇 초 더 빨리 달렸을까요?",
             f"{x//60}분 {x%60}초-{y//60}분 {y%60}초={d//60}분 {d%60}초", f"{d//60}분 {d%60}초" if d >= 60 else f"{d}초", "시간 빼기")


def g31_9_5(r):
    ns = nm(r, 3)
    v = r.sample(range(62, 170), 3)
    fig = table_html(["이름", "기록"], [[n, f"{x//60}분 {x%60}초"] for n, x in zip(ns, v)])
    f, s = v.index(min(v)), v.index(max(v))
    return P(f"오래달리기 기록입니다. 가장 빨리 달린 사람은 가장 늦게 달린 사람보다 몇 초 더 빨랐을까요?",
             f"{v[s]//60}분 {v[s]%60}초={v[s]}초, {v[f]//60}분 {v[f]%60}초={v[f]}초, {v[s]}-{v[f]}={v[s]-v[f]}", f"{v[s]-v[f]}초", "표 읽기(시간)", fig)


# ---------- Part 10 분수와 소수 ----------
def g31_10_1(r):
    n = r.randint(4, 12); k = r.randint(1, n - 1)
    food = r.choice(["피자", "케이크", "파이"])
    if r.randint(0, 1):
        return P(f"{food} 한 판을 똑같이 {n}조각으로 나누어 {k}조각을 먹었습니다. 먹은 {J(food,'은는')} 전체의 몇 분의 몇일까요?",
                 f"{n}조각 중 {k}조각 → {k}/{n}", fh(k, n), "부분과 전체", cells_svg(n, k))
    return P(f"{food} 한 판을 똑같이 {n}조각으로 나누어 {k}조각을 먹었습니다. 남은 {J(food,'은는')} 전체의 몇 분의 몇일까요?",
             f"{n}-{k}={n-k} → {n-k}/{n}", fh(n - k, n), "남은 부분")


def g31_10_2(r):
    a, b = nm(r, 2); p, q = r.sample(range(2, 11), 2)
    who = a if p < q else b
    food = r.choice(["케이크", "피자", "떡"])
    return P(f"크기가 같은 {food} 두 개를 {J(a,'은는')} {p}조각, {J(b,'은는')} {q}조각으로 똑같이 나누어 한 조각씩 먹었습니다. 누가 더 많이 먹었을까요?",
             f"1/{p} {'>' if p < q else '<'} 1/{q}", who, "단위분수 비교")


def g31_10_3(r):
    n = r.randint(5, 12)
    ns = nm(r, 3)
    k = r.sample(range(1, n), 3)
    fig = table_html(["이름", "마신 양"], [[x, fh(y, n)] for x, y in zip(ns, k)])
    i = k.index(max(k))
    return P(f"세 사람이 같은 크기의 병에 든 주스를 마신 양입니다. 주스를 가장 많이 마신 사람은 누구일까요?",
             " > ".join(f"{y}/{n}" for y in sorted(k, reverse=True)), ns[i], "분수 크기 비교", fig)


def g31_10_4(r):
    a, b = r.randint(2, 15), r.randint(1, 9)
    obj = r.choice(["콩나물", "애벌레", "새싹", "크레파스"])
    return P(f"{obj}의 길이를 재었더니 {a}cm {b}mm였습니다. 이 길이는 몇 cm인지 소수로 나타내세요.",
             f"{b}mm=0.{b}cm, {a}+0.{b}={a}.{b}", f"{a}.{b}cm", "소수로 나타내기")


def g31_10_5(r):
    k = r.choice([x for x in range(11, 40) if x % 10])
    v = r.randint(0, 1)
    if v:
        return P(f"한 컵에 물이 0.1L씩 들어 있습니다. {k}컵의 물을 큰 통에 모두 부으면 몇 L일까요?",
                 f"0.1이 {k}개 → {dz(Decimal(k)/10)}", f"{dz(Decimal(k)/10)}L", "0.1이 몇 개")
    return P(f"끈을 0.1m씩 잘랐더니 {k}도막이 되었습니다. 자르기 전 끈의 길이는 몇 m일까요?",
             f"0.1이 {k}개 → {dz(Decimal(k)/10)}", f"{dz(Decimal(k)/10)}m", "0.1이 몇 개")


def g31_10_6(r):
    k = r.randint(1, 9)
    thing = r.choice(["밭", "벽", "깃발"])
    return P(f"{J(thing,'을를')} 똑같이 10칸으로 나누어 {k}칸에 색칠했습니다. 색칠한 부분은 전체의 얼마인지 분수와 소수로 나타내세요.",
             f"{k}/10=0.{k}", f"{fh(k,10)}, 0.{k}", "분수와 소수", cells_svg(10, k))


def g31_10_7(r):
    a, b = nm(r, 2)
    x, y = r.sample(range(21, 99), 2)
    while x % 10 == 0 or y % 10 == 0:
        x, y = r.sample(range(21, 99), 2)
    big = a if x > y else b
    obj = r.choice(["강낭콩 줄기", "리본", "연필"])
    return P(f"{a}의 {obj}는 {x//10}.{x%10}cm, {b}의 {obj}는 {y//10}.{y%10}cm입니다. 누구의 것이 몇 mm 더 길까요?",
             f"{x//10}.{x%10}cm={x}mm, {y//10}.{y%10}cm={y}mm, {max(x,y)}-{min(x,y)}={abs(x-y)}", f"{big}, {abs(x-y)}mm", "소수 비교")


UNITS = [
    ("덧셈과 뺄셈 (세 자리 수의 덧셈)", "일의 자리부터 더하고, 10이 되면 받아올려요.", [g31_1_1, g31_1_2, g31_1_3, g31_1_4, g31_1_5, g31_1_6]),
    ("덧셈과 뺄셈 (세 자리 수의 뺄셈)", "'남은', '더 많은', '더 필요한'은 빼기!", [g31_2_1, g31_2_2, g31_2_3, g31_2_4, g31_2_5, g31_2_6]),
    ("평면도형", "직사각형은 네 각이 직각, 마주 보는 변의 길이가 같아요.", [g31_3_1, g31_3_2, g31_3_3, g31_3_4, g31_3_5, g31_3_6]),
    ("나눗셈 (똑같이 나누기)", "'똑같이 나누면' 한 명 몫, '~씩 담으면' 묶음 수!", [g31_4_1, g31_4_2, g31_4_3, g31_4_4, g31_4_5]),
    ("나눗셈 (곱셈과 나눗셈의 관계)", "나눗셈의 몫은 곱셈구구로 찾아요.", [g31_5_1, g31_5_2, g31_5_3, g31_5_4, g31_5_5]),
    ("곱셈 (두 자리 수×한 자리 수)", "십의 자리, 일의 자리를 따로 곱해서 더해요.", [g31_6_1, g31_6_2, g31_6_3, g31_6_4, g31_6_5]),
    ("곱셈 (곱셈 활용)", "'몇 배', '~씩 ~묶음'은 곱하기!", [g31_7_1, g31_7_2, g31_7_3, g31_7_4, g31_7_5, g31_7_6]),
    ("길이와 시간 (mm, km)", "1cm=10mm, 1km=1000m", [g31_8_1, g31_8_2, g31_8_3, g31_8_4, g31_8_5]),
    ("길이와 시간 (초, 시간 계산)", "1분=60초, 1시간=60분. 같은 단위끼리 계산!", [g31_9_1, g31_9_2, g31_9_3, g31_9_4, g31_9_5]),
    ("분수와 소수", "분모가 같으면 분자가 큰 쪽이 커요. 0.1이 10개면 1!", [g31_10_1, g31_10_2, g31_10_3, g31_10_4, g31_10_5, g31_10_6, g31_10_7]),
]
