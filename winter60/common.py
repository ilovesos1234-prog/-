# 공통 도구: 조사, 숫자 표기, 분수, 그림(SVG), 표
from fractions import Fraction
from decimal import Decimal
from math import gcd, comb, perm, factorial

NAMES = ["지우", "서준", "하윤", "민준", "서연", "도윤", "지아", "예준", "수아", "시우",
         "하은", "주원", "채원", "유준", "지호", "다은", "건우", "소율", "현우", "윤서"]

GREEN, DEEP, LIGHT, CHAR, RED = "#84AC26", "#5E7D1B", "#F1F6E4", "#555252", "#E72827"
BLUE, MAG, PURP = "#028AB9", "#B34888", "#6B4C93"


def has_bat(w):
    ch = str(w)[-1]
    if "가" <= ch <= "힣":
        return (ord(ch) - 0xAC00) % 28 != 0
    if ch.isdigit():
        return ch in "013678"
    return False


def J(w, p):
    """조사 붙이기: p in 은는/이가/을를/과와/으로"""
    w = str(w)
    b = has_bat(w)
    table = {"은는": ("은", "는"), "이가": ("이", "가"), "을를": ("을", "를"),
             "과와": ("과", "와"), "으로": ("으로", "로"), "이다": ("이다", "다")}
    a, c = table[p]
    if p == "으로":   # ㄹ 받침 뒤에는 '로' (예: 7로, 연필로, 물로)
        ch = w[-1]
        rieul = (ch in "178") or ("가" <= ch <= "힣" and (ord(ch) - 0xAC00) % 28 == 8)
        if rieul:
            return w + "로"
    return w + (a if b else c)


def nm(r, k=1):
    """이름 k개 (받침 있으면 '이' 붙임: 서준 -> 서준이)"""
    ns = r.sample(NAMES, k)
    ns = [n + "이" if has_bat(n) else n for n in ns]
    return ns if k > 1 else ns[0]


def N(x):
    """천 단위 쉼표"""
    if isinstance(x, int):
        return f"{x:,}"
    return str(x)


def D(x):
    """Decimal -> 깔끔한 문자열"""
    d = Decimal(str(x)).normalize()
    s = format(d, "f")
    return s


def F(fr, mixed=True):
    """분수 HTML (대분수 가능)"""
    fr = Fraction(fr)
    if fr.denominator == 1:
        return str(fr.numerator)
    sign = "-" if fr < 0 else ""
    fr = abs(fr)
    w, rem = divmod(fr.numerator, fr.denominator)
    fx = f'<span class="fr"><span>{rem if mixed else fr.numerator}</span><span>{fr.denominator}</span></span>'
    if mixed and w:
        return f"{sign}{w}{fx}"
    if not mixed:
        return f'{sign}<span class="fr"><span>{fr.numerator}</span><span>{fr.denominator}</span></span>'
    return sign + fx


def Fp(fr):
    """분수 평문 (식 칸용)"""
    fr = Fraction(fr)
    if fr.denominator == 1:
        return str(fr.numerator)
    return f"{fr.numerator}/{fr.denominator}"


def S(n):
    """음수 괄호"""
    return f"({n})" if n < 0 else str(n)


def P(q, eq, ans, kind, fig=None, xdef=None):
    """q: 문제(HTML 가능), eq: 식(평문), ans: 정답(HTML 가능), kind: 유형, fig: 그림/표 HTML, xdef: 교사용 'x로 놓을 것'"""
    return {"q": q, "eq": eq, "ans": ans, "kind": kind, "fig": fig, "xdef": xdef}


# ---------------- 그림 ----------------

def bar_svg(labels, values, unit="", title=""):
    W, H = 150, 100
    mx = max(values)
    top = ((mx + 9) // 10) * 10
    cols = [GREEN, BLUE, MAG, PURP, "#E39B1B"]
    bw = 100 / len(values)
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:40mm">']
    s.append(f'<text x="75" y="9" font-size="8" text-anchor="middle" fill="{CHAR}" font-weight="700">{title}</text>')
    x0, y0, h = 28, 84, 68
    for t in range(0, top + 1, top // 5 if top >= 5 else 1):
        y = y0 - h * t / top
        s.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+112}" y2="{y:.1f}" stroke="#ddd" stroke-width="0.5"/>')
        s.append(f'<text x="{x0-3}" y="{y+2.5:.1f}" font-size="6" text-anchor="end" fill="#555">{t}</text>')
    for i, (lb, v) in enumerate(zip(labels, values)):
        x = x0 + 6 + i * (104 / len(values))
        bh = h * v / top
        s.append(f'<rect x="{x:.1f}" y="{y0-bh:.1f}" width="{104/len(values)-10:.1f}" height="{bh:.1f}" fill="{cols[i%5]}" rx="1.5"/>')
        s.append(f'<text x="{x+(104/len(values)-10)/2:.1f}" y="{y0+9}" font-size="7" text-anchor="middle" fill="#333">{lb}</text>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+112}" y2="{y0}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<text x="{x0-3}" y="12" font-size="5.5" text-anchor="end" fill="#555">({unit})</text>')
    s.append("</svg>")
    return "".join(s)


def table_html(head, rows, first_col_head=True):
    h = "".join(f"<th>{c}</th>" for c in head)
    body = ""
    for r in rows:
        body += "<tr>" + "".join(
            (f"<th>{c}</th>" if (i == 0 and first_col_head) else f"<td>{c}</td>") for i, c in enumerate(r)) + "</tr>"
    return f'<table class="ftab"><tr>{h}</tr>{body}</table>'


def table_rows_html(rows):
    """가로형 표: rows = [[머리, 값, 값...], ...]"""
    body = ""
    for r in rows:
        body += "<tr>" + f"<th>{r[0]}</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>"
    return f'<table class="ftab">{body}</table>'


def rect_svg(w_lab, h_lab, square=False):
    W, H = 110, 70
    rw, rh = (50, 50) if square else (78, 42)
    x, y = (W - rw) / 2, 8
    return (f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:30mm">'
            f'<rect x="{x}" y="{y}" width="{rw}" height="{rh}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<text x="{W/2}" y="{y+rh+10}" font-size="8" text-anchor="middle" fill="#222">{w_lab}</text>'
            f'<text x="{x+rw+3}" y="{y+rh/2+3}" font-size="8" fill="#222">{h_lab}</text></svg>')


def tri_svg(b_lab, h_lab):
    W, H = 110, 72
    return (f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:30mm">'
            f'<polygon points="15,58 95,58 38,8" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<line x1="38" y1="8" x2="38" y2="58" stroke="{RED}" stroke-dasharray="3,2" stroke-width="1"/>'
            f'<rect x="38" y="52" width="6" height="6" fill="none" stroke="{RED}" stroke-width="0.8"/>'
            f'<text x="55" y="69" font-size="8" text-anchor="middle" fill="#222">{b_lab}</text>'
            f'<text x="20" y="36" font-size="8" text-anchor="middle" fill="{RED}">{h_lab}</text></svg>')


def para_svg(b_lab, h_lab):
    W, H = 110, 72
    return (f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:30mm">'
            f'<polygon points="12,58 80,58 98,10 30,10" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.4"/>'
            f'<line x1="30" y1="10" x2="30" y2="58" stroke="{RED}" stroke-dasharray="3,2" stroke-width="1"/>'
            f'<text x="46" y="69" font-size="8" text-anchor="middle" fill="#222">{b_lab}</text>'
            f'<text x="33" y="37" font-size="8" fill="{RED}">{h_lab}</text></svg>')


def strip_svg(parts):
    """띠그래프 parts=[(이름,퍼센트)]"""
    W, H = 150, 40
    cols = [GREEN, BLUE, MAG, PURP, "#E39B1B"]
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:42mm">']
    x = 5
    for i, (n, p) in enumerate(parts):
        w = 140 * p / 100
        s.append(f'<rect x="{x:.1f}" y="8" width="{w:.1f}" height="18" fill="{cols[i%5]}" stroke="#fff"/>')
        s.append(f'<text x="{x+w/2:.1f}" y="16" font-size="6" fill="#fff" text-anchor="middle" font-weight="700">{n}</text>')
        s.append(f'<text x="{x+w/2:.1f}" y="23.5" font-size="5.5" fill="#fff" text-anchor="middle">{p}%</text>')
        x += w
    s.append('<text x="5" y="36" font-size="5.5" fill="#555">0</text><text x="145" y="36" font-size="5.5" fill="#555" text-anchor="end">100(%)</text>')
    s.append("</svg>")
    return "".join(s)


def line_svg(xs, ys, xlab="x", ylab="y"):
    W, H = 130, 100
    x0, y0, w, h = 22, 84, 100, 72
    mx, my = max(xs), max(ys)
    lo = min(xs) if min(xs) > 0 else 0
    sx = lambda v: x0 + w * (v - lo) / (mx - lo)
    s = [f'<svg viewBox="0 0 {W} {H}" class="fig" style="width:36mm">']
    for i, xv in enumerate(xs):
        X = sx(xv)
        s.append(f'<line x1="{X:.1f}" y1="{y0}" x2="{X:.1f}" y2="{y0-h}" stroke="#e4e4e4" stroke-width="0.5"/>')
        s.append(f'<text x="{X:.1f}" y="{y0+8}" font-size="6" text-anchor="middle">{xv}</text>')
    for yv in sorted(set(ys)):
        Y = y0 - h * yv / my
        s.append(f'<line x1="{x0}" y1="{Y:.1f}" x2="{x0+w}" y2="{Y:.1f}" stroke="#e4e4e4" stroke-width="0.5"/>')
        s.append(f'<text x="{x0-3}" y="{Y+2:.1f}" font-size="6" text-anchor="end">{yv}</text>')
    pts = " ".join(f"{sx(a):.1f},{y0 - h*b/my:.1f}" for a, b in zip(xs, ys))
    s.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="1.6"/>')
    for a, b in zip(xs, ys):
        s.append(f'<circle cx="{sx(a):.1f}" cy="{y0 - h*b/my:.1f}" r="1.8" fill="{BLUE}"/>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+w+4}" y2="{y0}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-h-6}" stroke="{CHAR}" stroke-width="0.8"/>')
    s.append(f'<text x="{x0+w+5}" y="{y0+2}" font-size="6">{xlab}</text>')
    s.append(f'<text x="{x0+2}" y="{y0-h-4}" font-size="6">{ylab}</text>')
    s.append("</svg>")
    return "".join(s)
