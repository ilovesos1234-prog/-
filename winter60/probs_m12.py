# 중1-2 문장제 템플릿 (2022 개정)
import math
from common import *

ORANGE = "#E39B1B"


KN = {3: "삼", 4: "사", 5: "오", 6: "육", 7: "칠", 8: "팔", 9: "구", 10: "십", 11: "십일", 12: "십이", 13: "십삼",
      14: "십사", 15: "십오", 16: "십육", 18: "십팔", 20: "이십"}


def kn(n):
    return KN.get(n, str(n))


def deg(v):
    return f"{v}°"


def pi(c, unit=""):
    """kπ 표기 (HTML)"""
    c = Fraction(c)
    if c == 0:
        return "0" + unit
    s = "π" if c == 1 else f"{F(c, mixed=False)}π"
    return s + (" " + unit if unit else "")


def pip(c):
    """kπ 평문"""
    c = Fraction(c)
    return "π" if c == 1 else f"{Fp(c)}π"


def svg(w, h, mm, body):
    return f'<svg viewBox="0 0 {w} {h}" class="fig" style="width:{mm}mm">' + "".join(body) + "</svg>"


def tx(x, y, t, c="#222", sz=7, anc="middle", b=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" text-anchor="{anc}" fill="{c}"{" font-weight=\"700\"" if b else ""}>{t}</text>'


def ln(x1, y1, x2, y2, c=CHAR, sw=1.1, dash=False):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{sw}"{" stroke-dasharray=\"3,2\"" if dash else ""}/>'


# ---------- 그림 도우미 ----------
def cross_svg(top, bot, left="", right=""):
    b = [ln(15, 12, 105, 68), ln(15, 68, 105, 12),
         tx(60, 27, top, RED, 7.5, b=True), tx(60, 60, bot, BLUE, 7.5, b=True)]
    if left:
        b.append(tx(34, 43, left, "#444", 7))
    if right:
        b.append(tx(86, 43, right, "#444", 7))
    return svg(120, 80, 32, b)


def rays_svg(vals, labs, total=180):
    """O에서 나간 반직선들: vals 합 = total (180 또는 90)"""
    cx, cy, R = 65, 62, 50
    b = []
    if total == 180:
        b.append(ln(10, cy, 120, cy))
    else:
        b.append(ln(cx, cy, cx + R + 5, cy)); b.append(ln(cx, cy, cx, cy - R - 5))
        b.append(f'<rect x="{cx}" y="{cy-6}" width="6" height="6" fill="none" stroke="{RED}" stroke-width="0.7"/>')
    a = 0
    cols = [RED, BLUE, MAG, PURP]
    for i, (v, l) in enumerate(zip(vals, labs)):
        mid = a + v / 2
        lr = 24 if v >= 35 else 33
        b.append(tx(cx + lr * math.cos(math.radians(mid)), cy - lr * math.sin(math.radians(mid)) + 2.5, l, cols[i % 4], 6.5, b=True))
        a += v
        if a < total - 0.1:
            b.append(ln(cx, cy, cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))))
    b.append(tx(cx, cy + 9, "O", "#222", 7))
    return svg(130, 75, 36, b)


def par_svg(labels):
    """평행선 l, m과 한 직선. labels = {(줄,위치): 글자}, 줄 't'/'b', 위치 'ur','ul','lr','ll'"""
    b = [ln(8, 25, 112, 25), ln(8, 60, 112, 60), ln(35, 78, 88, 6),
         tx(116, 27, "l", "#222", 7), tx(116, 62, "m", "#222", 7)]
    X = lambda y: 35 + 53 * (78 - y) / 72
    for (row, pos), t in labels.items():
        y = 25 if row == "t" else 60
        x = X(y)
        dx = 11 if pos[1] == "r" else -11
        dy = -4 if pos[0] == "u" else 9
        b.append(tx(x + dx, y + dy, t, RED if row == "t" else BLUE, 7, b=True))
    return svg(120, 82, 34, b)


def bend_svg(a, bl, xl):
    b = [ln(8, 15, 112, 15), ln(8, 75, 112, 75), ln(20, 15, 85, 45, DEEP, 1.3), ln(85, 45, 20, 75, DEEP, 1.3),
         tx(116, 17, "l", "#222", 7), tx(116, 77, "m", "#222", 7),
         tx(40, 25, a, RED, 7, b=True), tx(40, 70, bl, BLUE, 7, b=True), tx(73, 48, xl, MAG, 7.5, b=True)]
    return svg(120, 85, 32, b)


def tri_par_svg(a, bb, xl):
    b = [ln(8, 15, 112, 15), ln(8, 75, 112, 75),
         f'<polygon points="60,15 25,75 100,75" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>',
         tx(116, 17, "l", "#222", 7), tx(116, 77, "m", "#222", 7),
         tx(60, 11, "A", "#222", 6.5), tx(22, 83, "B", "#222", 6.5), tx(103, 83, "C", "#222", 6.5),
         tx(42, 23, a, RED, 7, b=True), tx(88, 71, bb, BLUE, 7, b=True), tx(61, 30, xl, MAG, 7, b=True)]
    return svg(120, 86, 32, b)


def seg_svg(pts):
    """선분 위의 점들: pts=[(이름, 0~1 위치)]"""
    b = [ln(10, 20, 130, 20, DEEP, 1.3)]
    for n, p in pts:
        x = 10 + 120 * p
        b.append(f'<circle cx="{x:.1f}" cy="20" r="1.8" fill="{RED}"/>')
        b.append(tx(x, 32, n, "#222", 7, b=True))
    return svg(140, 38, 38, b)


def ext_svg(la, lb, lext):
    b = [f'<polygon points="45,10 12,70 82,70" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>',
         ln(82, 70, 120, 70, DEEP, 1.2),
         tx(45, 7, "A", "#222", 6), tx(8, 78, "B", "#222", 6), tx(82, 79, "C", "#222", 6), tx(120, 79, "D", "#222", 6),
         tx(46, 25, la, RED, 6.5, b=True), tx(24, 66, lb, BLUE, 6.5, b=True), tx(96, 64, lext, MAG, 6.5, b=True)]
    return svg(126, 84, 34, b)


def two_tri_svg():
    b = [f'<polygon points="10,60 50,60 22,15" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>',
         f'<polygon points="70,60 110,60 82,15" fill="{LIGHT}" stroke="{BLUE}" stroke-width="1.2"/>',
         tx(22, 11, "A", "#222", 6.5), tx(7, 69, "B", "#222", 6.5), tx(53, 69, "C", "#222", 6.5),
         tx(82, 11, "D", "#222", 6.5), tx(67, 69, "E", "#222", 6.5), tx(113, 69, "F", "#222", 6.5)]
    return svg(120, 74, 34, b)


def poly_svg(labs):
    n = len(labs); cx, cy, R = 55, 45, 36
    rnd = [0, 6, -4, 5, -6, 3, -3, 4]
    pts = [(cx + (R + rnd[i % 8]) * math.cos(math.radians(90 + 360 * i / n)), cy - (R + rnd[i % 8]) * math.sin(math.radians(90 + 360 * i / n))) for i in range(n)]
    b = [f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>']
    for (x, y), l in zip(pts, labs):
        b.append(tx(x + (cx - x) * 0.3, y + (cy - y) * 0.3 + 2.5, l, RED if "x" in l else "#333", 6.5, b="x" in l))
    return svg(110, 90, 32, b)


def reg_svg(n):
    cx, cy, R = 40, 40, 32
    pts = " ".join(f"{cx + R*math.cos(math.radians(90+360*i/n)):.1f},{cy - R*math.sin(math.radians(90+360*i/n)):.1f}" for i in range(n))
    return svg(80, 80, 24, [f'<polygon points="{pts}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.3"/>'])


def sector_svg(th, rl, al, r2=None):
    cx, cy, R = 50, 70, 55
    if th > 180:
        cx, cy, R = 60, 50, 40
    a = math.radians(th)
    ex, ey = cx + R * math.cos(a), cy - R * math.sin(a)
    big = 1 if th > 180 else 0
    b = [f'<path d="M{cx},{cy} L{cx+R},{cy} A{R},{R} 0 {big} 0 {ex:.1f},{ey:.1f} Z" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>']
    if r2:
        R2 = R * r2
        ex2, ey2 = cx + R2 * math.cos(a), cy - R2 * math.sin(a)
        b.append(f'<path d="M{cx},{cy} L{cx+R2:.1f},{cy} A{R2:.1f},{R2:.1f} 0 {big} 0 {ex2:.1f},{ey2:.1f} Z" fill="#fff" stroke="{DEEP}" stroke-width="1"/>')
    b.append(tx(cx + R / 2, cy + 9, rl, "#222", 7))
    b.append(tx(cx + 11 * math.cos(a / 2) + 2, cy - 11 * math.sin(a / 2) + 2, al, RED, 6.5, b=True))
    return svg(115, 82, 32, b)


def box_svg(a, b_, c):
    d = 14
    body = [f'<polygon points="10,30 80,30 80,75 10,75" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>',
            f'<polygon points="10,30 {10+d},{30-d} {80+d},{30-d} 80,30" fill="#e6efd2" stroke="{DEEP}" stroke-width="1.2"/>',
            f'<polygon points="80,30 {80+d},{30-d} {80+d},{75-d} 80,75" fill="#dbe8c0" stroke="{DEEP}" stroke-width="1.2"/>',
            tx(45, 84, a), tx(100, 70, b_, anc="start"), tx(5, 55, c, anc="end")]
    return svg(125, 88, 34, body)


def cyl_svg(rl, hl, hole=None):
    b = [f'<rect x="20" y="15" width="70" height="55" fill="{LIGHT}" stroke="none"/>',
         f'<ellipse cx="55" cy="70" rx="35" ry="9" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>',
         ln(20, 15, 20, 70, DEEP, 1.2), ln(90, 15, 90, 70, DEEP, 1.2),
         f'<ellipse cx="55" cy="15" rx="35" ry="9" fill="#e6efd2" stroke="{DEEP}" stroke-width="1.2"/>',
         ln(55, 15, 90, 15, RED, 0.9), tx(72, 12, rl, RED, 7), tx(95, 45, hl, "#222", 7, anc="start")]
    return svg(125, 85, 32, b)


def cone_svg(rl, hl, slant=False):
    b = [f'<polygon points="55,8 20,68 90,68" fill="{LIGHT}" stroke="none"/>',
         f'<ellipse cx="55" cy="68" rx="35" ry="9" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>',
         ln(55, 8, 20, 68, DEEP, 1.2), ln(55, 8, 90, 68, DEEP, 1.2), ln(55, 68, 90, 68, RED, 0.9),
         tx(72, 78, rl, RED, 7)]
    if slant:
        b.append(tx(80, 34, hl, "#222", 7, anc="start"))
    else:
        b.append(ln(55, 8, 55, 68, BLUE, 0.9, True)); b.append(tx(52, 45, hl, BLUE, 7, anc="end"))
    return svg(120, 84, 30, b)


def sph_svg(rl, half=False):
    if half:
        b = [f'<path d="M15,45 A40,40 0 0 1 95,45 Z" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>',
             f'<ellipse cx="55" cy="45" rx="40" ry="9" fill="#e6efd2" stroke="{DEEP}" stroke-width="1.1"/>',
             ln(55, 45, 95, 45, RED, 0.9), tx(75, 42, rl, RED, 7)]
        return svg(110, 60, 28, b)
    b = [f'<circle cx="55" cy="45" r="38" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>',
         f'<ellipse cx="55" cy="45" rx="38" ry="9" fill="none" stroke="{DEEP}" stroke-width="0.7" stroke-dasharray="3,2"/>',
         f'<circle cx="55" cy="45" r="1.5" fill="{RED}"/>', ln(55, 45, 93, 45, RED, 0.9), tx(74, 42, rl, RED, 7)]
    return svg(110, 90, 28, b)


def rot_svg(shape, wl, hl):
    """회전축(왼쪽 점선)과 평면도형: 'rect' 또는 'tri'"""
    b = [ln(30, 5, 30, 85, RED, 1, True), tx(30, 92, "축", RED, 6)]
    if shape == "rect":
        b.append(f'<rect x="30" y="20" width="45" height="55" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>')
        b.append(tx(52, 18 - 2, wl)); b.append(tx(79, 50, hl, anc="start"))
    else:
        b.append(f'<polygon points="30,15 30,75 75,75" fill="{LIGHT}" stroke="{DEEP}" stroke-width="1.2"/>')
        b.append(tx(52, 84, wl)); b.append(tx(26, 48, hl, anc="end"))
    return svg(100, 96, 26, b)


def hist_svg(edges, freqs, unit="", poly=False):
    W, H = 160, 105
    x0, y0, w, h = 22, 86, 128, 72
    top = max(freqs) + (max(freqs) % 2 == 1) + (2 if max(freqs) % 2 == 0 else 1)
    top = top + top % 2
    n = len(freqs); bw = w / (n + 1)
    b = []
    for t in range(0, top + 1, 2):
        y = y0 - h * t / top
        b.append(ln(x0, y, x0 + w, y, "#e2e2e2", 0.5)); b.append(tx(x0 - 3, y + 2, t, "#555", 5.5, "end"))
    for i, f in enumerate(freqs):
        x = x0 + bw * (i + 0.5)
        b.append(f'<rect x="{x:.1f}" y="{y0 - h*f/top:.1f}" width="{bw:.1f}" height="{h*f/top:.1f}" fill="{LIGHT}" stroke="{DEEP}" stroke-width="0.9"/>')
    for i, e in enumerate(edges):
        b.append(tx(x0 + bw * (i + 0.5), y0 + 8, e, "#333", 5.5))
    if poly:
        xs = [x0 + bw * (i + 0.5) + bw / 2 for i in range(-1, n + 1)]
        ys = [0] + freqs + [0]
        pp = " ".join(f"{x:.1f},{y0 - h*f/top:.1f}" for x, f in zip(xs, ys))
        b.append(f'<polyline points="{pp}" fill="none" stroke="{BLUE}" stroke-width="1.3"/>')
        for x, f in zip(xs, ys):
            b.append(f'<circle cx="{x:.1f}" cy="{y0 - h*f/top:.1f}" r="1.6" fill="{BLUE}"/>')
    b.append(ln(x0, y0, x0 + w, y0, CHAR, 0.8)); b.append(ln(x0, y0, x0, y0 - h - 4, CHAR, 0.8))
    b.append(tx(x0 + w, y0 + 16, f"({unit})", "#555", 5.5, "end")); b.append(tx(x0 + 2, y0 - h - 6, "(명)", "#555", 5.5, "start"))
    return svg(W, H, 42, b)


def stem_leaf(data, unit):
    data = sorted(data)
    stems = sorted({v // 10 for v in data})
    rows = [[str(s), " ".join(str(v % 10) for v in data if v // 10 == s)] for s in stems]
    note = f"<tr><td colspan='2' style='font-size:8pt'>({stems[0]}|{data[0]%10}은 {stems[0]*10+data[0]%10}{unit})</td></tr>"
    return table_html(["줄기", "잎"], rows).replace("</table>", note + "</table>")


def freq_table(edges, freqs, unit, blank=None, extra=None):
    rows = []
    for i, f in enumerate(freqs):
        c = [f"{edges[i]} 이상 ~ {edges[i+1]} 미만", "A" if i == blank else str(f)]
        if extra:
            c.append(extra[i])
        rows.append(c)
    tot = ["합계", str(sum(freqs))]
    if extra:
        tot.append(extra[-1])
    rows.append(tot)
    head = [f"계급({unit})", "도수(명)"] + (["상대도수"] if extra else [])
    return table_html(head, rows)


# ---------- Part 1 기본 도형 ----------
def m12_1_1(r):
    while True:
        x = r.randint(10, 40); a, c = r.sample(range(1, 6), 2)
        b = r.randint(-30, 40); v = a * x + b; d = v - c * x
        if 30 <= v <= 150 and v != 90 and -40 <= d <= 60 and d != 0 and b != 0:
            break
    e1 = f"{a if a>1 else ''}x{'+' if b>0 else '-'}{abs(b)}"; e2 = f"{c if c>1 else ''}x{'+' if d>0 else '-'}{abs(d)}"
    return P("그림과 같이 두 직선이 한 점에서 만날 때, 맞꼭지각의 성질을 이용하여 x의 값과 위쪽 각의 크기를 구하세요.",
             f"{e1}={e2}", f"x={x}, {deg(v)}", "맞꼭지각", cross_svg(f"({e1})°", f"({e2})°"), "그림 속 x")


def m12_1_2(r):
    while True:
        x = r.randint(15, 45); a = r.randint(-10, 20)
        v2 = 2 * x + a; b = 180 - x - v2
        if 20 <= b <= 90 and v2 > 10 and a != 0:
            break
    e = f"2x{'+' if a>0 else '-'}{abs(a)}"
    return P(f"그림에서 세 각 x°, ({e})°, {b}°가 한 직선 위에 이웃하여 있습니다. x의 값을 구하세요.",
             f"x+({e})+{b}=180", f"x={x}", "평각", rays_svg([x, v2, b], ["x°", f"({e})°", f"{b}°"]), "그림 속 x")


def m12_1_3(r):
    while True:
        x = r.randint(10, 30); a = r.randint(-10, 20); v1 = x + a
        v2 = 90 - v1
        if 15 <= v1 <= 75 and (v2 - 2 * x) != 0 and a != 0 and 15 <= v2:
            break
    b = v2 - 2 * x
    e1 = f"x{'+' if a>0 else '-'}{abs(a)}"; e2 = f"2x{'+' if b>0 else '-'}{abs(b)}"
    return P(f"∠AOB=90°이고, 반직선 OC가 그 안에 있습니다. ∠AOC=({e1})°, ∠COB=({e2})°일 때 ∠AOC의 크기를 구하세요.",
             f"({e1})+({e2})=90", f"{deg(v1)}", "직각", rays_svg([v1, v2], [f"({e1})°", f"({e2})°"], 90), "그림 속 x")


def m12_1_4(r):
    n = r.randint(4, 9)
    t = r.choice(["직선", "반직선", "선분"])
    ctx = r.choice([f"원 위에 서로 다른 점 {n}개가 있습니다.", f"어느 세 점도 한 직선 위에 있지 않은 점 {n}개가 있습니다."])
    v = n * (n - 1) if t == "반직선" else n * (n - 1) // 2
    return P(f"{ctx} 이 중 두 점을 이어 만들 수 있는 서로 다른 {t}은 모두 몇 개일까요?",
             f"{n}×{n-1}={v}" if t == "반직선" else f"{n}×{n-1}÷2={v}", f"{v}개", f"{t}의 개수")


def m12_1_5(r):
    L = 4 * r.randint(3, 15)
    t = r.choice(["AN", "MN"])
    v = 3 * L // 4 if t == "AN" else L // 4
    return P(f"길이가 {L}cm인 선분 AB의 중점을 M, 선분 MB의 중점을 N이라고 합니다. 선분 {t}의 길이를 구하세요.",
             f"AM=MB={L//2}, MN=NB={L//4} → {t}={v}", f"{v}cm", "중점", seg_svg([("A", 0), ("M", .5), ("N", .75), ("B", 1)]))


def m12_1_6(r):
    h = r.randint(1, 11); m = r.choice(range(0, 60, 10))
    d = abs(30 * h * 2 - 11 * m) // 2
    d = min(d, 360 - d)
    tm = f"{h}시" + (f" {m}분" if m else "")
    return P(f"시계가 {J(tm,'을를')} 가리키고 있습니다. 시침과 분침이 이루는 각 중 작은 쪽 각의 크기를 구하세요. (시침은 1분에 0.5°, 분침은 1분에 6°씩 움직입니다.)",
             f"시침 30×{h}+0.5×{m}={D(Decimal(30*h)+Decimal('0.5')*m)}, 분침 6×{m}={6*m}", deg(d), "시계의 각")


def m12_1_7(r):
    while True:
        a, b = r.randint(30, 80), r.randint(30, 80)
        x = 180 - a - b
        if 25 <= x <= 100 and len({a, b, x}) == 3:
            break
    return P(f"세 직선이 한 점에서 만나 6개의 각이 생겼습니다. 이웃한 세 각의 크기가 {a}°, {b}°, x°일 때 x의 값을 구하세요. (맞꼭지각을 생각하세요.)",
             f"{a}+{b}+x=180", f"x={x}", "맞꼭지각", xdef="남은 각 x°")


# ---------- Part 2 평행선의 성질 ----------
def m12_2_1(r):
    a = r.randint(40, 80)
    t = r.choice(["동위각", "엇각"])
    lab = {("t", "ur"): f"{a}°"}
    if t == "동위각":
        lab[("b", "ur")] = "x°"
    else:
        lab = {("t", "ll"): f"{a}°", ("b", "ur"): "x°"}
    lab[("b", "ul")] = "y°"
    return P(f"그림에서 두 직선 l과 m은 평행합니다. x, y의 값을 각각 구하세요.",
             f"x={a} ({t}), y+{a}=180", f"x={a}, y={180-a}", t, par_svg(lab))


def m12_2_2(r):
    while True:
        x = r.randint(10, 35); a, c = r.sample([1, 2, 3], 2); b = r.randint(-20, 40)
        v = a * x + b; d = v - c * x
        if 40 <= v <= 80 and d != 0 and b != 0:
            break
    e1 = f"{a if a>1 else ''}x{'+' if b>0 else '-'}{abs(b)}"; e2 = f"{c if c>1 else ''}x{'+' if d>0 else '-'}{abs(d)}"
    return P("그림에서 l∥m일 때, 엇각의 성질을 이용하여 x의 값을 구하세요.",
             f"{e1}={e2}", f"x={x}", "엇각", par_svg({("t", "ll"): f"({e1})°", ("b", "ur"): f"({e2})°"}), "그림 속 x")


def m12_2_3(r):
    a, b = r.randint(20, 60), r.randint(20, 60)
    return P(f"그림에서 l∥m입니다. 꺾인 점을 지나고 l에 평행한 직선을 그어 생각할 때, ∠x의 크기를 구하세요.",
             f"x={a}+{b}", deg(a + b), "평행선과 꺾인 선", bend_svg(f"{a}°", f"{b}°", "x"))


def m12_2_4(r):
    while True:
        x = r.randint(20, 50); a, c = r.sample([2, 3, 4], 2); b = r.randint(-40, 40)
        v = a * x + b; d = v - c * x
        if 100 <= v <= 150 and d != 0 and b != 0:
            break
    e1 = f"{a}x{'+' if b>0 else '-'}{abs(b)}"; e2 = f"{c}x{'+' if d>0 else '-'}{abs(d)}"
    return P("그림에서 l∥m일 때, 동위각의 성질을 이용하여 x의 값과 두 각의 크기를 구하세요.",
             f"{e1}={e2}", f"x={x}, {deg(v)}", "동위각", par_svg({("t", "ul"): f"({e1})°", ("b", "ul"): f"({e2})°"}), "그림 속 x")


def m12_2_5(r):
    a = r.randint(40, 80)
    return P(f"그림에서 l∥m입니다. 직선 l 아래 오른쪽 각이 x°, 직선 m 위 오른쪽 각이 {a}°일 때 x의 값을 구하세요.",
             f"x+{a}=180", f"x={180-a}", "평행선과 평각", par_svg({("t", "lr"): "x°", ("b", "ur"): f"{a}°"}), "그림 속 x")


def m12_2_6(r):
    while True:
        a, b = r.randint(35, 75), r.randint(35, 75)
        if a + b <= 140:
            break
    return P(f"그림에서 l∥m이고 삼각형 ABC의 꼭짓점 A는 l 위에, 변 BC는 m 위에 있습니다. 표시된 두 각이 {a}°, {b}°일 때 ∠x의 크기를 구하세요.",
             f"∠ABC={a} (엇각), x+{a}+{b}=180", deg(180 - a - b), "평행선과 삼각형", tri_par_svg(f"{a}°", f"{b}°", "x"))


# ---------- Part 3 작도와 합동 ----------
def m12_3_1(r):
    a, b = r.sample(range(3, 13), 2)
    lo, hi = abs(a - b), a + b
    n = hi - lo - 1
    ctx = r.choice(["막대", "빨대", "철사 토막"])
    return P(f"길이가 {a}cm, {b}cm인 {ctx} 두 개와 길이가 x cm인 {ctx} 하나로 삼각형을 만들려고 합니다. x가 될 수 있는 자연수는 모두 몇 개일까요?",
             f"{max(a,b)}-{min(a,b)}<x<{a}+{b}", f"{n}개", "삼각형의 결정", xdef="셋째 변 x cm")


def m12_3_2(r):
    from itertools import combinations
    while True:
        s = sorted(r.sample(range(2, 15), 5))
        c = [t for t in combinations(s, 3) if t[0] + t[1] > t[2]]
        if 2 <= len(c) <= 8:
            break
    return P(f"길이가 {', '.join(str(v) for v in s)}cm인 막대 5개가 있습니다. 이 중 3개를 골라 만들 수 있는 삼각형은 모두 몇 개일까요?",
             "(가장 긴 변)<(나머지 두 변의 합): " + ", ".join(f"({a},{b},{c_})" for a, b, c_ in c), f"{len(c)}개", "삼각형의 결정")


def m12_3_3(r):
    while True:
        x = r.randint(2, 9); a, c = r.sample([1, 2, 3], 2); b = r.randint(1, 9); v = a * x + b; d = v - c * x
        if d > 0 and v <= 30:
            break
    A, E = r.randint(40, 80), r.randint(40, 80)
    e1 = f"{a if a>1 else ''}x+{b}"; e2 = f"{c if c>1 else ''}x+{d}"
    return P(f"△ABC≡△DEF입니다. 변 AB의 길이가 ({e1})cm, 변 DE의 길이가 ({e2})cm, ∠A={A}°, ∠E={E}°일 때, x의 값과 ∠F의 크기를 구하세요.",
             f"{e1}={e2}, ∠F=∠C=180-{A}-{E}", f"x={x}, {deg(180-A-E)}", "합동의 성질", two_tri_svg(), "그림 속 x")


def m12_3_4(r):
    while True:
        a, b, c = r.randint(4, 15), r.randint(4, 15), r.randint(4, 15)
        if a + b > c and b + c > a and a + c > b and len({a, b, c}) == 3:
            break
    return P(f"△ABC≡△DEF입니다. AB={a}cm, BC={b}cm, FD={c}cm일 때 △DEF의 둘레의 길이를 구하세요.",
             f"DE=AB={a}, EF=BC={b} → {a}+{b}+{c}={a+b+c}", f"{a+b+c}cm", "합동의 성질", two_tri_svg())


def m12_3_5(r):
    cases = [("AB=DE, BC=EF", "SAS", "∠B=∠E"), ("AB=DE, BC=EF", "SSS", "AC=DF"),
             ("BC=EF, ∠B=∠E", "ASA", "∠C=∠F"), ("BC=EF, ∠B=∠E", "SAS", "AB=DE"),
             ("AB=DE, ∠A=∠D", "ASA", "∠B=∠E"), ("AC=DF, ∠C=∠F", "SAS", "BC=EF")]
    g, t, need = r.choice(cases)
    name = {"SAS": "두 변의 길이와 그 끼인각", "SSS": "세 변의 길이", "ASA": "한 변의 길이와 그 양 끝 각"}[t]
    return P(f"△ABC와 △DEF에서 {g}입니다. {t} 합동({name})이 되려면 어떤 조건이 더 필요할까요?",
             f"{t}: {g}, {need}", need, "합동 조건", two_tri_svg())


def m12_3_6(r):
    k = r.randrange(5)
    if k == 0:
        while True:
            a, b, c = sorted(r.sample(range(2, 15), 3))
            if (a + b > c) == (r.random() < 0.5):
                break
        ok = a + b > c
        return P(f"세 변의 길이가 {a}cm, {b}cm, {c}cm인 삼각형을 그리려고 합니다. 삼각형이 하나로 정해지나요? 이유와 함께 답하세요.",
                 f"{a}+{b}={a+b} {'>' if ok else '≤'} {c}", "정해진다 (가장 긴 변이 두 변의 합보다 짧음)" if ok else "정해지지 않는다 (삼각형이 안 됨)", "삼각형의 결정")
    a, b, A = r.randint(4, 12), r.randint(4, 12), r.randint(30, 110)
    opts = [(f"AB={a}cm, BC={b}cm, ∠B={A}°", True, "두 변과 끼인각"),
            (f"AB={a}cm, BC={b}cm, ∠C={A}°", False, "끼인각이 아님"),
            (f"BC={a}cm, ∠B={A}°, ∠C={r.randint(20, 160-A)}°", True, "한 변과 양 끝 각"),
            (f"∠A={A}°, ∠B={(180-A)//2}°, ∠C={180-A-(180-A)//2}°", False, "세 각만으로는 크기가 안 정해짐")][k - 1]
    return P(f"△ABC에서 {opts[0]}가 주어질 때, 삼각형이 하나로 정해지나요? 이유와 함께 답하세요.",
             opts[2], ("정해진다 (" if opts[1] else "정해지지 않는다 (") + opts[2] + ")", "삼각형의 결정")


# ---------- Part 4 다각형 ----------
REG = [3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20]


def m12_4_1(r):
    n = r.randint(5, 15)
    d = n * (n - 3) // 2
    ctx = r.choice([(f"{n}명이 원탁에 둘러앉았습니다. 양옆 사람을 뺀 모든 사람과 한 번씩 악수를 할 때, 악수는 모두 몇 번일까요?", "번"),
                    (f"{kn(n)}각형의 대각선은 모두 몇 개일까요?", "개")])
    return P(ctx[0], f"{n}×({n}-3)÷2={d}", f"{d}{ctx[1]}", "대각선의 개수")


def m12_4_2(r):
    n = r.randint(5, 16)
    d = n * (n - 3) // 2
    return P(f"대각선의 개수가 {d}개인 다각형이 있습니다. 이 다각형의 이름과 내각의 크기의 합을 구하세요.",
             f"n(n-3)/2={d}", f"{kn(n)}각형, {N(180*(n-2))}°", "대각선의 개수", xdef="n각형")


def m12_4_3(r):
    n = r.choice(REG[1:])
    ia = 180 * (n - 2) // n
    ctx = r.choice(["정", "축구공 무늬처럼 정"])
    return P(f"정{kn(n)}각형 모양의 타일이 있습니다. 이 타일의 내각의 크기의 합과 한 내각의 크기를 구하세요.",
             f"180×({n}-2)={180*(n-2)}, {180*(n-2)}÷{n}={ia}", f"{N(180*(n-2))}°, {ia}°", "정다각형의 내각", reg_svg(n) if n <= 12 else None)


def m12_4_4(r):
    n = r.choice(REG[1:])
    ea = 360 // n
    return P(f"한 외각의 크기가 {ea}°인 정다각형이 있습니다. 이 정다각형의 이름과 한 내각의 크기를 구하세요.",
             f"360÷{ea}={n}, 180-{ea}={180-ea}", f"정{kn(n)}각형, {180-ea}°", "정다각형의 외각", xdef=None)


def m12_4_5(r):
    while True:
        x = r.randint(10, 30); a = r.randint(-10, 30); b = r.randint(-10, 30)
        A, B = x + a, 2 * x + b
        if 25 <= A <= 90 and 25 <= B <= 90 and A + B < 165 and a != 0 and b != 0:
            break
    e1 = f"x{'+' if a>0 else '-'}{abs(a)}"; e2 = f"2x{'+' if b>0 else '-'}{abs(b)}"
    return P(f"그림의 삼각형 ABC에서 ∠A=({e1})°, ∠B=({e2})°이고, ∠ACD={A+B}°입니다. x의 값을 구하세요.",
             f"({e1})+({e2})={A+B}", f"x={x}", "삼각형의 외각", ext_svg(f"({e1})°", f"({e2})°", f"{A+B}°"), "그림 속 x")


def m12_4_6(r):
    n = r.choice([5, 6])
    S_ = 180 * (n - 2)
    while True:
        vs = [r.randrange(80, 160, 5) for _ in range(n - 1)]
        x = S_ - sum(vs)
        if 70 <= x <= 170:
            break
    labs = [f"{v}°" for v in vs] + ["x°"]
    return P(f"그림의 {kn(n)}각형에서 ∠x의 크기를 구하세요.",
             f"{'+'.join(str(v) for v in vs)}+x=180×({n}-2)", f"{x}°", "다각형의 내각", poly_svg(labs), "모르는 각 x°")


def m12_4_7(r):
    while True:
        a, b, c = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6)
        if 180 % (a + b + c) == 0 and len({a, b, c}) == 3:
            break
    k = 180 // (a + b + c)
    return P(f"삼각형의 세 내각의 크기의 비가 {a}:{b}:{c}입니다. 가장 큰 내각의 크기를 구하세요.",
             f"{a}x+{b}x+{c}x=180", f"{max(a,b,c)*k}°", "삼각형의 내각", xdef=f"내각 {a}x°, {b}x°…")


# ---------- Part 5 원과 부채꼴 ----------
def _rt(r, lo=3, hi=12):
    while True:
        R = r.randint(lo, hi); th = r.choice([30, 36, 40, 45, 60, 72, 80, 90, 120, 135, 150, 210, 240, 270])
        if (2 * R * th) % 360 == 0 and (R * R * th) % 360 == 0:
            return R, th


def m12_5_1(r):
    R, th = _rt(r)
    l = Fraction(2 * R * th, 360)
    ctx = r.choice(["부채꼴", "부채꼴 모양 화단"])
    return P(f"반지름의 길이가 {R}cm이고 중심각의 크기가 {th}°인 {ctx}의 호의 길이를 구하세요.",
             f"2π×{R}×{th}/360={pip(l)}", pi(l, "cm"), "호의 길이", sector_svg(th, f"{R}cm", f"{th}°"))


def m12_5_2(r):
    R, th = _rt(r)
    S_ = Fraction(R * R * th, 360)
    ctx = r.choice(["부채꼴", "부채꼴 모양 피자 조각", "부채꼴 모양 잔디밭"])
    return P(f"반지름의 길이가 {R}cm이고 중심각의 크기가 {th}°인 {ctx}의 넓이를 구하세요.",
             f"π×{R}²×{th}/360={pip(S_)}", pi(S_, "cm²"), "부채꼴의 넓이", sector_svg(th, f"{R}cm", f"{th}°"))


def m12_5_3(r):
    R, th = _rt(r)
    l = Fraction(2 * R * th, 360); S_ = Fraction(R) * l / 2
    return P(f"반지름의 길이가 {R}cm이고 호의 길이가 {pi(l, 'cm')}인 부채꼴의 넓이를 구하세요.",
             f"½×{R}×{pip(l)}={pip(S_)}", pi(S_, "cm²"), "부채꼴의 넓이")


def m12_5_4(r):
    while True:
        t1 = r.choice([20, 30, 40, 45, 60]); k = r.randint(2, 6); l1 = r.randint(2, 9)
        t2 = t1 * k if r.random() < 0.6 else t1 * k // 2
        if t2 * l1 % t1 == 0 and t2 != t1 and t2 < 360:
            break
    l2 = t2 * l1 // t1
    what = r.choice([("호의 길이", "cm"), ("넓이", "cm²")])
    return P(f"한 원에서 중심각의 크기가 {t1}°인 부채꼴의 {what[0]}가 {l1}{what[1]}입니다. 같은 원에서 중심각의 크기가 {t2}°인 부채꼴의 {what[0]}를 구하세요.",
             f"{t1}:{t2}={l1}:x", f"{l2}{what[1]}", "중심각과 비례", table_rows_html([["중심각", f"{t1}°", f"{t2}°"], [what[0], f"{l1}{what[1]}", "?"]]), f"{what[0]} x{what[1]}")


def m12_5_5(r):
    n = r.choice([4, 6, 8, 12]); d = 2 * r.randint(3, 12)
    R = d // 2
    S_ = Fraction(R * R, n); l = Fraction(2 * R, n)
    return P(f"지름이 {d}cm인 원 모양 피자를 똑같이 {n}조각으로 나누었습니다. 한 조각의 넓이와 한 조각의 호의 길이를 구하세요.",
             f"π×{R}²÷{n}={pip(S_)}, 2π×{R}÷{n}={pip(l)}", f"{pi(S_, 'cm²')}, {pi(l, 'cm')}", "부채꼴(피자)", sector_svg(360 // n, f"{R}cm", f"{360//n}°"))


def m12_5_6(r):
    R, th = _rt(r)
    l = Fraction(2 * R * th, 360)
    return P(f"반지름의 길이가 {R}cm, 중심각의 크기가 {th}°인 부채꼴의 둘레의 길이를 구하세요.",
             f"{pip(l)}+{R}×2", f"({pi(l)}+{2*R})cm", "부채꼴의 둘레", sector_svg(th, f"{R}cm", f"{th}°"))


def m12_5_7(r):
    R, th = _rt(r)
    l = Fraction(2 * R * th, 360)
    return P(f"반지름의 길이가 {R}cm이고 호의 길이가 {pi(l, 'cm')}인 부채꼴의 중심각의 크기를 구하세요.",
             f"2π×{R}×x/360={pip(l)}", f"{th}°", "중심각 구하기", sector_svg(th, f"{R}cm", "x°"), "중심각 x°")


def m12_5_8(r):
    while True:
        R = r.randint(6, 14); rr = r.randint(2, R - 2); th = r.choice([60, 90, 120, 180])
        S_ = Fraction((R * R - rr * rr) * th, 360)
        if S_.denominator <= 2:
            break
    return P(f"중심이 같고 반지름이 {R}cm, {rr}cm인 두 부채꼴의 중심각이 모두 {th}°입니다. 큰 부채꼴에서 작은 부채꼴을 뺀 색칠한 부분의 넓이를 구하세요.",
             f"π×{R}²×{th}/360-π×{rr}²×{th}/360={pip(S_)}", pi(S_, "cm²"), "색칠한 부분", sector_svg(th, f"{R}cm", f"{th}°", rr / R))


# ---------- Part 6 다면체와 회전체 ----------
def m12_6_1(r):
    n = r.randint(3, 10)
    k = r.choice(["e", "v", "f"])
    val = {"e": 3 * n, "v": 2 * n, "f": n + 2}[k]
    nm_ = {"e": "모서리", "v": "꼭짓점", "f": "면"}
    o = [x for x in "evf" if x != k]
    ov = {"e": 3 * n, "v": 2 * n, "f": n + 2}
    return P(f"{nm_[k]}의 개수가 {val}개인 각기둥이 있습니다. 이 각기둥의 이름을 쓰고, {nm_[o[0]]}의 개수와 {nm_[o[1]]}의 개수를 구하세요.",
             {"e": f"3n={val}", "v": f"2n={val}", "f": f"n+2={val}"}[k],
             f"{kn(n)}각기둥, {nm_[o[0]]} {ov[o[0]]}개, {nm_[o[1]]} {ov[o[1]]}개", "각기둥", xdef="n각기둥")


def m12_6_2(r):
    n = r.randint(3, 12)
    k = r.choice(["e", "v"])
    val = {"e": 2 * n, "v": n + 1}[k]
    return P(f"{'모서리' if k=='e' else '꼭짓점'}의 개수가 {val}개인 각뿔이 있습니다. 이 각뿔의 이름을 쓰고, 면의 개수를 구하세요.",
             {"e": f"2n={val}", "v": f"n+1={val}"}[k], f"{kn(n)}각뿔, {n+1}개", "각뿔", xdef="n각뿔")


def m12_6_3(r):
    n = r.randint(3, 10)
    t = r.choice(["각뿔대", "각기둥", "각뿔"])
    v, e, f = {"각뿔대": (2 * n, 3 * n, n + 2), "각기둥": (2 * n, 3 * n, n + 2), "각뿔": (n + 1, 2 * n, n + 1)}[t]
    return P(f"{kn(n)}{t}의 꼭짓점의 개수를 v, 모서리의 개수를 e, 면의 개수를 f라고 할 때, v-e+f의 값을 구하세요.",
             f"{v}-{e}+{f}={v-e+f}", f"{v-e+f}", "다면체", table_rows_html([["", "꼭짓점", "모서리", "면"], [f"{kn(n)}{t}", "v", "e", "f"]]))


REGP = [("정사면체", "정삼각형", 3, 4, 6, 4), ("정육면체", "정사각형", 3, 6, 12, 8), ("정팔면체", "정삼각형", 4, 8, 12, 6),
        ("정십이면체", "정오각형", 3, 12, 30, 20), ("정이십면체", "정삼각형", 5, 20, 30, 12)]


def m12_6_4(r):
    nm_, fc, k, f, e, v = r.choice(REGP)
    ask = r.choice(["모서리", "꼭짓점"])
    return P(f"모든 면이 합동인 {fc}이고, 한 꼭짓점에 모인 면이 {k}개인 정다면체가 있습니다. 이 정다면체의 이름과 {ask}의 개수를 구하세요.",
             f"{fc}, 한 꼭짓점에 {k}개 → {nm_}", f"{nm_}, {e if ask=='모서리' else v}개", "정다면체",
             table_html(["정다면체", "면 모양", "한 꼭짓점의 면"], [[p[0], p[1], "?" if p[0] == nm_ else p[2]] for p in REGP]))


def m12_6_5(r):
    a, b = r.randint(2, 9), r.randint(3, 12)
    t = r.choice(["axis", "perp"])
    if t == "axis":
        return P(f"가로 {a}cm, 세로 {b}cm인 직사각형을 세로 변을 축으로 하여 1회전 시켰습니다. 회전체를 회전축을 포함하는 평면으로 자른 단면의 넓이를 구하세요.",
                 f"({a}×2)×{b}={2*a*b}", f"{2*a*b}cm²", "회전체의 단면", rot_svg("rect", f"{a}cm", f"{b}cm"))
    return P(f"가로 {a}cm, 세로 {b}cm인 직사각형을 세로 변을 축으로 하여 1회전 시켰습니다. 회전체를 회전축에 수직인 평면으로 자른 단면의 넓이를 구하세요.",
             f"π×{a}²={a*a}π", pi(a * a, "cm²"), "회전체의 단면", rot_svg("rect", f"{a}cm", f"{b}cm"))


def m12_6_6(r):
    a, b = r.randint(3, 10), r.randint(4, 12)
    return P(f"밑변 {a}cm, 높이 {b}cm인 직각삼각형을 높이를 축으로 하여 1회전 시켜 원뿔을 만들었습니다. 회전축을 포함하는 평면으로 자른 단면의 넓이를 구하세요.",
             f"({a}×2)×{b}÷2={a*b}", f"{a*b}cm²", "회전체의 단면", rot_svg("tri", f"{a}cm", f"{b}cm"))


def m12_6_7(r):
    sh = r.choice([("직사각형", "한 변", "원기둥"), ("직각삼각형", "직각을 낀 한 변", "원뿔"),
                   ("두 각이 직각인 사다리꼴", "두 직각을 잇는 변", "원뿔대"), ("반원", "지름", "구")])
    R = r.randint(2, 9)
    if sh[2] == "구":
        return P(f"반지름이 {R}cm인 반원을 지름을 축으로 하여 1회전 시켰습니다. 생기는 회전체의 이름과, 회전축을 포함하는 평면으로 자른 단면의 넓이를 구하세요.",
                 f"π×{R}²={R*R}π", f"구, {pi(R*R, 'cm²')}", "회전체", sph_svg(f"{R}cm"))
    return P(f"{sh[0]}에서 {sh[1]}을 축으로 하여 1회전 시켰을 때 생기는 회전체의 이름을 쓰고, 회전축에 수직인 평면으로 자른 단면의 모양을 쓰세요.",
             f"{sh[0]} → {sh[2]}", f"{sh[2]}, 원", "회전체")


# ---------- Part 7 기둥의 겉넓이와 부피 ----------
def m12_7_1(r):
    a, b, c = r.randint(3, 12), r.randint(3, 10), r.randint(3, 15)
    ctx = r.choice(["선물 상자", "직육면체 모양 수조", "벽돌"])
    return P(f"가로 {a}cm, 세로 {b}cm, 높이 {c}cm인 {ctx}의 겉넓이와 부피를 구하세요.",
             f"2×({a}×{b}+{b}×{c}+{a}×{c})={2*(a*b+b*c+a*c)}, {a}×{b}×{c}={a*b*c}",
             f"겉넓이 {N(2*(a*b+b*c+a*c))}cm², 부피 {N(a*b*c)}cm³", "직육면체", box_svg(f"{a}cm", f"{b}cm", f"{c}cm"))


def m12_7_2(r):
    k = r.randint(1, 3); a, b, c = 3 * k, 4 * k, 5 * k; h = r.randint(4, 15)
    base = a * b // 2
    return P(f"밑면이 세 변의 길이가 {a}cm, {b}cm, {c}cm인 직각삼각형(빗변 {c}cm)이고, 높이가 {h}cm인 삼각기둥의 겉넓이와 부피를 구하세요.",
             f"밑넓이 {a}×{b}÷2={base}, 겉넓이 {base}×2+({a}+{b}+{c})×{h}, 부피 {base}×{h}",
             f"겉넓이 {2*base+(a+b+c)*h}cm², 부피 {base*h}cm³", "삼각기둥")


def m12_7_3(r):
    R, h = r.randint(2, 8), r.randint(3, 15)
    ctx = r.choice(["원기둥", "원기둥 모양 통조림 캔", "원기둥 모양 필통"])
    return P(f"밑면의 반지름이 {R}cm, 높이가 {h}cm인 {ctx}의 겉넓이와 부피를 구하세요.",
             f"π×{R}²×2+2π×{R}×{h}={2*R*R+2*R*h}π, π×{R}²×{h}={R*R*h}π",
             f"겉넓이 {pi(2*R*R+2*R*h, 'cm²')}, 부피 {pi(R*R*h, 'cm³')}", "원기둥", cyl_svg(f"{R}cm", f"{h}cm"))


def m12_7_4(r):
    R = r.randint(3, 10); V = R * R * r.randint(2, 12)
    h = V // (R * R)
    return P(f"밑면의 반지름이 {R}cm인 원기둥 모양 그릇에 물 {pi(V, 'cm³')}를 부었습니다. 물의 높이는 몇 cm일까요?",
             f"π×{R}²×x={V}π", f"{h}cm", "원기둥의 부피", cyl_svg(f"{R}cm", "? cm"), "물의 높이 x cm")


def m12_7_5(r):
    a = r.randint(6, 14); h = r.randint(4, 12); rr = r.randint(1, a // 2 - 1)
    return P(f"한 변이 {a}cm인 정사각형을 밑면으로 하고 높이가 {h}cm인 사각기둥에 반지름 {rr}cm인 원기둥 모양 구멍을 위아래로 뚫었습니다. 남은 입체의 부피를 구하세요.",
             f"{a}×{a}×{h}-π×{rr}²×{h}", f"({N(a*a*h)}-{pi(rr*rr*h)})cm³", "구멍 뚫린 기둥")


def m12_7_6(r):
    R, h = r.randint(2, 9), r.randint(3, 12)
    return P(f"밑면의 반지름이 {R}cm, 높이가 {h}cm인 원기둥의 전개도를 그렸습니다. 옆면인 직사각형의 가로의 길이와 옆면의 넓이를 구하세요.",
             f"2π×{R}={2*R}π, {2*R}π×{h}={2*R*h}π", f"{pi(2*R, 'cm')}, {pi(2*R*h, 'cm²')}", "원기둥의 전개도", cyl_svg(f"{R}cm", f"{h}cm"))


def m12_7_7(r):
    while True:
        a, b, ht, h = r.randint(3, 10), r.randint(5, 14), r.randint(2, 8), r.randint(3, 12)
        if a != b and ((a + b) * ht) % 2 == 0:
            break
    base = (a + b) * ht // 2
    return P(f"밑면이 윗변 {a}cm, 아랫변 {b}cm, 높이 {ht}cm인 사다리꼴이고, 기둥의 높이가 {h}cm인 사각기둥의 부피를 구하세요.",
             f"({a}+{b})×{ht}÷2={base}, {base}×{h}={base*h}", f"{N(base*h)}cm³", "사각기둥")


# ---------- Part 8 뿔과 구의 겉넓이와 부피 ----------
def m12_8_1(r):
    while True:
        a, b, h = r.randint(3, 12), r.randint(3, 12), r.randint(3, 15)
        if (a * b * h) % 3 == 0:
            break
    return P(f"밑면이 가로 {a}cm, 세로 {b}cm인 직사각형이고 높이가 {h}cm인 사각뿔의 부피를 구하세요.",
             f"⅓×{a}×{b}×{h}={a*b*h//3}", f"{N(a*b*h//3)}cm³", "각뿔의 부피")


def m12_8_2(r):
    a = 2 * r.randint(2, 7); s = r.randint(a // 2 + 2, 16)
    return P(f"밑면은 한 변이 {a}cm인 정사각형이고, 옆면은 높이가 {s}cm인 합동인 이등변삼각형 4개로 이루어진 정사각뿔의 겉넓이를 구하세요.",
             f"{a}×{a}+({a}×{s}÷2)×4={a*a+2*a*s}", f"{a*a+2*a*s}cm²", "각뿔의 겉넓이")


def m12_8_3(r):
    while True:
        R, h = r.randint(2, 9), r.randint(3, 15)
        if (R * R * h) % 3 == 0:
            break
    ctx = r.choice(["원뿔", "원뿔 모양 고깔모자", "원뿔 모양 모래 더미"])
    return P(f"밑면의 반지름이 {R}cm, 높이가 {h}cm인 {ctx}의 부피를 구하세요.",
             f"⅓×π×{R}²×{h}={R*R*h//3}π", pi(R * R * h // 3, "cm³"), "원뿔의 부피", cone_svg(f"{R}cm", f"{h}cm"))


def m12_8_4(r):
    R = r.randint(2, 8); l = r.randint(R + 2, 16)
    return P(f"밑면의 반지름이 {R}cm, 모선의 길이가 {l}cm인 원뿔의 겉넓이를 구하세요. (옆넓이 = π×반지름×모선)",
             f"π×{R}²+π×{R}×{l}={R*R+R*l}π", pi(R * R + R * l, "cm²"), "원뿔의 겉넓이", cone_svg(f"{R}cm", f"{l}cm", True))


def m12_8_5(r):
    R = r.choice([3, 6, 9, 3, 6, 2, 4, 5])
    V = Fraction(4 * R ** 3, 3)
    ctx = r.choice(["구", "구 모양 공", "구 모양 구슬"])
    return P(f"반지름이 {R}cm인 {ctx}의 겉넓이와 부피를 구하세요.",
             f"4π×{R}²={4*R*R}π, 4/3×π×{R}³={pip(V)}", f"겉넓이 {pi(4*R*R, 'cm²')}, 부피 {pi(V, 'cm³')}", "구", sph_svg(f"{R}cm"))


def m12_8_6(r):
    R = r.randint(2, 9)
    V = Fraction(2 * R ** 3, 3)
    return P(f"반지름이 {R}cm인 반구 모양 그릇이 있습니다. 반구의 겉넓이(평평한 면 포함)와 부피를 구하세요.",
             f"4π×{R}²÷2+π×{R}²={3*R*R}π, 4/3×π×{R}³÷2={pip(V)}", f"겉넓이 {pi(3*R*R, 'cm²')}, 부피 {pi(V, 'cm³')}", "반구", sph_svg(f"{R}cm", True))


def m12_8_7(r):
    R = r.choice([3, 6, 3, 6, 9])
    cyl = 2 * R ** 3; sph = Fraction(4 * R ** 3, 3); cone = Fraction(2 * R ** 3, 3)
    t = r.choice(["구", "원뿔"])
    return P(f"반지름이 {R}cm인 공이 꼭 맞게 들어가는 원기둥이 있습니다(원기둥의 높이 {2*R}cm). 원기둥의 부피와 {t}{'(원기둥과 밑면·높이가 같음)' if t=='원뿔' else '(공)'}의 부피를 구하세요.",
             f"π×{R}²×{2*R}={cyl}π, {'4/3π×'+str(R)+'³' if t=='구' else '⅓×'+str(cyl)+'π'}={pip(sph if t=='구' else cone)}",
             f"원기둥 {pi(cyl, 'cm³')}, {t} {pi(sph if t=='구' else cone, 'cm³')}", "원뿔·구·원기둥")


def m12_8_8(r):
    while True:
        R, h = r.choice([3, 6, 3, 6]), r.randint(5, 15)
        if (R * R * h) % 3 == 0:
            break
    V = Fraction(R * R * h, 3) + Fraction(2 * R ** 3, 3)
    return P(f"아이스크림이 밑면의 반지름 {R}cm, 높이 {h}cm인 원뿔 모양 콘 위에 반지름 {R}cm인 반구 모양으로 올려져 있습니다. 전체 부피를 구하세요.",
             f"⅓π×{R}²×{h}+⅔π×{R}³={pip(V)}", pi(V, "cm³"), "원뿔+반구")


# ---------- Part 9 자료의 정리 ----------
def _data(r, n, lo, hi):
    return sorted(r.randint(lo, hi) for _ in range(n))


def m12_9_1(r):
    ctx = r.choice([("1반 학생들의 줄넘기 기록", "회", 10, 49), ("학생들의 한 달 독서 시간", "시간", 10, 39), ("선수들의 나이", "살", 18, 39)])
    n = r.randint(12, 16)
    d = _data(r, n, ctx[2], ctx[3])
    return P(f"줄기와 잎 그림은 {ctx[0]}입니다. 전체 자료의 개수와, 가장 큰 값과 가장 작은 값의 차를 구하세요.",
             f"{d[-1]}-{d[0]}={d[-1]-d[0]}", f"{n}개, {d[-1]-d[0]}{ctx[1]}", "줄기와 잎 그림", stem_leaf(d, ctx[1]))


def m12_9_2(r):
    d = _data(r, 20, 20, 59)
    k = r.choice([30, 35, 40, 45])
    c = sum(1 for v in d if v >= k)
    return P(f"줄기와 잎 그림은 학생 20명의 윗몸일으키기 기록입니다. 기록이 {k}회 이상인 학생은 몇 명이고, 전체의 몇 %일까요?",
             f"{c}÷20×100={c*5}", f"{c}명, {c*5}%", "줄기와 잎 그림", stem_leaf(d, "회"))


def m12_9_3(r):
    n = r.choice([11, 13, 15])
    d = _data(r, n, 10, 49)
    med = d[n // 2]
    ctx = r.choice(["제기차기 기록", "1분 동안 윗몸일으키기 기록", "턱걸이 기록"])
    return P(f"줄기와 잎 그림은 학생 {n}명의 {ctx}입니다. 기록의 중앙값을 구하세요.",
             f"{n}개 중 {n//2+1}번째 값", f"{med}회", "중앙값", stem_leaf(d, "회"))


def _freq(r, k, total=None, lo=1, hi=12):
    while True:
        f = [r.randint(lo, hi) for _ in range(k)]
        if total is None or sum(f) == total:
            return f


def m12_9_4(r):
    unit, ctx, w, s = r.choice([("분", "하루 독서 시간", 10, r.choice([0, 10, 20])), ("kg", "몸무게", 5, r.choice([35, 40, 45])),
                                ("회", "1분 동안 줄넘기 횟수", 10, r.choice([30, 40, 50])), ("cm", "키", 5, r.choice([140, 145, 150]))])
    k = 5; edges = [s + w * i for i in range(k + 1)]
    f = _freq(r, k)
    bl = r.randrange(k)
    return P(f"도수분포표는 학생 {sum(f)}명의 {J(ctx,'을를')} 조사한 것입니다. 계급의 크기와 A의 값을 구하세요.",
             f"{edges[1]}-{edges[0]}={w}, A={sum(f)}-({'+'.join(str(v) for i, v in enumerate(f) if i != bl)})={f[bl]}",
             f"{w}{unit}, A={f[bl]}", "도수분포표", freq_table(edges, f, unit, bl))


def m12_9_5(r):
    tot = r.choice([20, 25, 40, 50])
    w = 10; s = r.choice([40, 50]); edges = [s + w * i for i in range(6)]
    f = _freq(r, 5, tot, 1, tot // 2)
    j = r.randint(2, 4)
    c = sum(f[j:])
    return P(f"도수분포표는 학생 {tot}명의 수학 점수입니다. 점수가 {edges[j]}점 이상인 학생은 몇 명이고, 전체의 몇 %일까요?",
             (f"{'+'.join(str(v) for v in f[j:])}={c}, " if j < 4 else "") + f"{c}÷{tot}×100={c*100//tot}", f"{c}명, {c*100//tot}%", "도수분포표",
             freq_table(edges, f, "점"))


def m12_9_6(r):
    w, unit, ctx, s = r.choice([(1, "초", "50m 달리기 기록", r.choice([7, 8, 9])), (5, "kg", "몸무게", r.choice([35, 40, 45])),
                                (10, "분", "하루 운동 시간", r.choice([0, 10, 20]))])
    edges = [s + w * i for i in range(6)]
    f = _freq(r, 5, None, 1, 11)
    return P(f"히스토그램은 학생들의 {J(ctx,'을를')} 나타낸 것입니다. 전체 학생 수와 직사각형의 넓이의 합(계급의 크기 × 도수의 합)을 구하세요.",
             f"{'+'.join(map(str, f))}={sum(f)}, {w}×{sum(f)}={w*sum(f)}", f"{sum(f)}명, {w*sum(f)}", "히스토그램", hist_svg(edges, f, unit))


def m12_9_7(r):
    w = 10; s = r.choice([20, 30, 40]); edges = [s + w * i for i in range(6)]
    f = _freq(r, 5, None, 1, 9)
    tot = sum(f)
    k = r.randint(2, tot)
    cum = 0
    for i, v in enumerate(f):
        cum += v
        if cum >= k:
            break
    hi_side = r.random() < 0.5
    if hi_side:
        cum = 0
        for i in range(4, -1, -1):
            cum += f[i]
            if cum >= k:
                break
    return P(f"히스토그램은 학생들의 1분 동안 줄넘기 횟수입니다. 줄넘기 횟수가 {'많은' if hi_side else '적은'} 쪽에서 {k}번째인 학생이 속하는 계급을 구하세요.",
             f"{'많은' if hi_side else '적은'} 쪽부터 도수를 차례로 더해 {k} 이상이 되는 계급", f"{edges[i]}회 이상 {edges[i+1]}회 미만", "히스토그램", hist_svg(edges, f, "회"))


def m12_9_8(r):
    w = r.choice([5, 10]); s = r.choice([10, 20, 30]); edges = [s + w * i for i in range(6)]
    f = _freq(r, 5, None, 1, 10)
    return P(f"그림은 학생들의 하루 휴대폰 사용 시간(분)을 나타낸 히스토그램과 도수분포다각형입니다. 도수분포다각형과 가로축으로 둘러싸인 부분의 넓이를 구하세요.",
             f"(히스토그램 넓이)={w}×{sum(f)}={w*sum(f)}", f"{w*sum(f)}", "도수분포다각형", hist_svg(edges, f, "분", True))


# ---------- Part 10 상대도수 ----------
def rel(a, b):
    return Decimal(a) / Decimal(b)


def m12_10_1(r):
    tot = r.choice([20, 25, 40, 50]); s0 = r.choice([40, 50]); edges = [s0 + 10 * i for i in range(6)]
    f = _freq(r, 5, tot, 1, tot // 2)
    j = r.randrange(5)
    return P(f"도수분포표는 학생 {tot}명의 과학 점수입니다. {edges[j]}점 이상 {edges[j+1]}점 미만인 계급의 상대도수를 구하세요.",
             f"{f[j]}÷{tot}={D(rel(f[j], tot))}", D(rel(f[j], tot)), "상대도수", freq_table(edges, f, "점"))


def m12_10_2(r):
    tot = r.choice([20, 25, 40, 50])
    f = _freq(r, 5, tot, 1, tot // 2)
    rs = [rel(v, tot) for v in f]
    bl = r.randrange(5)
    edges = [140 + 5 * i for i in range(6)]
    ex = ["A" if i == bl else D(x) for i, x in enumerate(rs)] + ["1"]
    return P(f"표는 학생 {tot}명의 키에 대한 상대도수의 분포표입니다. A의 값과 그 계급의 학생 수를 구하세요.",
             f"A=1-({'+'.join(D(x) for i, x in enumerate(rs) if i != bl)})={D(rs[bl])}, {D(rs[bl])}×{tot}={f[bl]}",
             f"A={D(rs[bl])}, {f[bl]}명", "상대도수의 합",
             table_html(["키(cm)", "상대도수"], [[f"{edges[i]}~{edges[i+1]}", ex[i]] for i in range(5)] + [["합계", "1"]]))


def m12_10_3(r):
    tot = r.choice([20, 25, 40, 50, 80, 100]); c = r.randint(2, tot // 3)
    while (Decimal(c) / tot).as_tuple().exponent < -2:
        c += 1
    rr = rel(c, tot)
    ctx = r.choice(["어느 반", "어느 동아리", "어느 학년"])
    return P(f"{ctx}의 수학 점수를 조사한 도수분포표에서 어떤 계급의 도수가 {c}명이고, 그 계급의 상대도수가 {D(rr)}입니다. 전체 학생 수를 구하세요.",
             f"x×{D(rr)}={c}", f"{tot}명", "총도수 구하기", xdef="전체 학생 x명")


def m12_10_4(r):
    while True:
        ta, tb = r.choice([(20, 25), (25, 20), (20, 40), (25, 50), (40, 50)])
        a, b = r.randint(2, ta // 2), r.randint(2, tb // 2)
        ra, rb = rel(a, ta), rel(b, tb)
        if ra != rb and len(D(ra)) <= 4 and len(D(rb)) <= 4:
            break
    better = "A반" if ra > rb else "B반"
    return P(f"독서 시간이 10시간 이상인 학생이 A반은 {ta}명 중 {a}명, B반은 {tb}명 중 {b}명입니다. 상대도수를 구하여, 10시간 이상인 학생의 비율이 더 높은 반을 구하세요.",
             f"A반 {a}÷{ta}={D(ra)}, B반 {b}÷{tb}={D(rb)}", f"{better} (A반 {D(ra)}, B반 {D(rb)})", "상대도수 비교",
             table_html(["반", "전체(명)", "10시간 이상(명)"], [["A반", ta, a], ["B반", tb, b]]))


def m12_10_5(r):
    tot = r.choice([20, 25, 50])
    f = _freq(r, 5, tot, 1, tot // 2)
    rs = [rel(v, tot) for v in f]
    s0 = r.choice([10, 20]); edges = [s0 + 10 * i for i in range(6)]
    j = r.randint(2, 4)
    pct = sum(rs[j:]) * 100
    xs = [edges[i] + 5 for i in range(5)]
    return P(f"그래프는 학생 {tot}명의 통학 시간에 대한 상대도수의 분포를 나타낸 것입니다(점은 각 계급의 가운데 값). 통학 시간이 {edges[j]}분 이상인 학생은 전체의 몇 %이고, 몇 명일까요?",
             f"({'+'.join(D(x) for x in rs[j:])})×100={D(pct)}, {tot}×{D(sum(rs[j:]))}={sum(f[j:])}",
             f"{D(pct)}%, {sum(f[j:])}명", "상대도수 그래프",
             line_svg(xs, [float(x) for x in rs], "분", "상대도수").replace(".0<", "<"))


def m12_10_6(r):
    tot = r.choice([20, 25, 40, 50])
    f = _freq(r, 4, tot, 1, tot // 2)
    rs = [rel(v, tot) for v in f]
    items = r.sample(["축구", "농구", "배구", "야구", "탁구", "수영"], 4)
    j = r.randrange(4)
    return P(f"표는 학생 {tot}명이 좋아하는 운동을 조사한 것입니다. {J(items[j],'을를')} 좋아하는 학생의 상대도수를 구하고, 이를 백분율로 나타내세요.",
             f"{f[j]}÷{tot}={D(rs[j])}, {D(rs[j])}×100={D(rs[j]*100)}", f"{D(rs[j])}, {D(rs[j]*100)}%", "상대도수",
             table_rows_html([["운동"] + items, ["학생 수(명)"] + f]))


UNITS = [
    ("기본 도형", "맞꼭지각은 크기가 같고, 한 직선 위의 각을 모두 더하면 180°!", [m12_1_1, m12_1_2, m12_1_3, m12_1_4, m12_1_5, m12_1_6, m12_1_7]),
    ("평행선의 성질", "l∥m이면 동위각·엇각의 크기가 같아요. 꺾인 곳엔 평행선을 하나 더!", [m12_2_1, m12_2_2, m12_2_3, m12_2_4, m12_2_5, m12_2_6]),
    ("작도와 합동", "삼각형이 되려면 (가장 긴 변) < (나머지 두 변의 합)! 합동은 SSS·SAS·ASA", [m12_3_1, m12_3_2, m12_3_3, m12_3_4, m12_3_5, m12_3_6]),
    ("다각형", "대각선 n(n-3)/2, 내각의 합 180°×(n-2), 외각의 합은 항상 360°", [m12_4_1, m12_4_2, m12_4_3, m12_4_4, m12_4_5, m12_4_6, m12_4_7]),
    ("원과 부채꼴", "호의 길이·넓이는 중심각에 정비례! 원 전체 × (중심각/360)", [m12_5_1, m12_5_2, m12_5_3, m12_5_4, m12_5_5, m12_5_6, m12_5_7, m12_5_8]),
    ("다면체와 회전체", "n각기둥: 꼭짓점 2n, 모서리 3n, 면 n+2. 회전체는 축에 수직으로 자르면 원!", [m12_6_1, m12_6_2, m12_6_3, m12_6_4, m12_6_5, m12_6_6, m12_6_7]),
    ("기둥의 겉넓이와 부피", "기둥의 부피 = 밑넓이 × 높이, 겉넓이 = 밑넓이 × 2 + 옆넓이", [m12_7_1, m12_7_2, m12_7_3, m12_7_4, m12_7_5, m12_7_6, m12_7_7]),
    ("뿔과 구의 겉넓이와 부피", "뿔의 부피 = ⅓ × 밑넓이 × 높이, 구의 부피 = ⁴⁄₃πr³, 겉넓이 = 4πr²", [m12_8_1, m12_8_2, m12_8_3, m12_8_4, m12_8_5, m12_8_6, m12_8_7, m12_8_8]),
    ("자료의 정리", "계급의 크기 = 구간의 폭, 히스토그램 넓이 합 = 계급의 크기 × 도수의 합", [m12_9_1, m12_9_2, m12_9_3, m12_9_4, m12_9_5, m12_9_6, m12_9_7, m12_9_8]),
    ("상대도수와 그 그래프", "상대도수 = 그 계급의 도수 ÷ 전체 도수, 모두 더하면 1!", [m12_10_1, m12_10_2, m12_10_3, m12_10_4, m12_10_5, m12_10_6]),
]
