# 교사용 손풀이: 방정식·부등식 풀이 과정 자동 생성
import re
import sympy as sp
from sympy.parsing.sympy_parser import (parse_expr, standard_transformations,
                                        implicit_multiplication_application, convert_xor, rationalize)

TR = standard_transformations + (implicit_multiplication_application, convert_xor, rationalize)
SYM = {c: sp.Symbol(c) for c in "xytn"}
RELS = ["≤", "≥", "<", ">", "="]
FLIP = {"≤": "≥", "≥": "≤", "<": ">", ">": "<", "=": "="}


def fmt(e):
    s = str(e)
    s = re.sub(r"\*\*(\d)", lambda m: {"2": "²", "3": "³"}.get(m.group(1), "^" + m.group(1)), s)
    s = s.replace("*", "").replace(" ", "")
    return s


def num(v):
    v = sp.nsimplify(v)
    if v.is_Integer:
        return str(v)
    if v.is_Rational:
        q = v.q
        while q % 2 == 0: q //= 2
        while q % 5 == 0: q //= 5
        if q == 1 and v.q <= 1000:
            from decimal import Decimal
            return format((Decimal(v.p) / Decimal(v.q)).normalize(), "f")
        return f"{v.p}/{v.q}(≈{float(v):.1f})"
    return f"(약 {float(v):.1f})"


def parse(s):
    s = (s.replace("×", "*").replace("÷", "/").replace("²", "**2").replace("−", "-")
         .replace("{", "(").replace("}", ")").replace("·", "*"))
    if re.search(r"[^0-9xytn+\-*/().\s]", s):
        return None
    return parse_expr(s, local_dict=SYM, transformations=TR)


def split_rel(seg):
    rels = [r for r in RELS if r in seg]
    if len(rels) != 1:
        return None
    r = rels[0]
    if seg.count(r) != 1:
        return None
    a, b = seg.split(r)
    if a.strip() in ("y",) or not a.strip() or not b.strip():
        return None
    return a, r, b


def one(seg):
    """한 식 풀이. 변수 1개."""
    sr = split_rel(seg)
    if not sr:
        return None, None
    a, r, b = sr
    L, R = parse(a), parse(b)
    if L is None or R is None:
        return None, None
    E = sp.expand(L - R)
    vs = sorted(E.free_symbols, key=str)
    if len(vs) != 1 or E == 0:
        return (E, r) if len(vs) == 2 else (None, None), None
    v = vs[0]
    deg = sp.degree(E, v)
    out = []
    if deg == 1:
        k = E.coeff(v, 1); c = E.coeff(v, 0)
        if k == 0:
            return None, None
        rhs = -c
        m = sp.ilcm(sp.Rational(k).q, sp.Rational(rhs).q) if k.is_Rational and rhs.is_Rational else 1
        k, rhs = k * m, rhs * m
        if r == "=" and k < 0:
            k, rhs = -k, -rhs
        if k != 1 and "." not in seg:
            out.append(f"{fmt(k*v)}{r}{fmt(rhs)}")
        rr = FLIP[r] if k < 0 else r
        out.append(f"{v}{rr}{num(rhs / k)}")
    elif deg == 2:
        if not all(x_.is_Rational for x_ in sp.solve(E, v)):
            return None, None
        lead = E.coeff(v, 2)
        P = sp.expand(E * (-1 if lead < 0 else 1))
        g = sp.gcd_terms(P)
        cont = sp.Poly(P, v).content()
        rr = FLIP[r] if lead < 0 else r
        if cont != 1:
            P = sp.expand(P / cont)
        out.append(f"{fmt(P)}{rr}0")
        F = sp.factor(P)
        if F != P and all(r_.is_Rational for r_ in sp.solve(P, v)):
            out.append(f"{fmt(F)}{rr}0")
        roots = sorted(sp.solve(P, v))
        if r == "=":
            out.append(" 또는 ".join(f"{v}={num(x)}" for x in roots))
        elif len(roots) == 2:
            lo, hi = roots
            if rr in ("≤", "<"):
                out.append(f"{num(lo)}{rr}{v}{rr}{num(hi)}")
            else:
                out.append(f"{v}{'≤' if rr=='≥' else '<'}{fmt(lo)} 또는 {v}{rr}{fmt(hi)}")
    else:
        return None, None
    return None, out


def solve_lines(eq):
    segs = [s.strip() for s in re.split(r", | → ", eq)]
    out, system = [], []
    for s in segs:
        try:
            pair, lines = one(s)
        except Exception:
            continue
        if lines:
            out += [l for l in lines if l.replace(" ", "") != s.replace(" ", "")]
        elif pair and pair[0] is not None and pair[1] == "=":
            system.append(pair[0])
    seen = set()
    out = [l for l in out if not (l in seen or seen.add(l))]
    if len(system) == 2:
        try:
            x, y = SYM["x"], SYM["y"]
            sol = sp.solve(system, [x, y], dict=True)
            if sol:
                out.append("연립하면 " + ", ".join(f"{k}={fmt(sol[0][k])}" for k in (x, y)))
        except Exception:
            pass
    return out


if __name__ == "__main__":
    for e in ["x+(x+1)+(x+2)=57, 3x+3=57", "40+x=2(12+x)", "x(x+1)=702", "45t-5t²=90 → t²-9t+18=0",
              "x+y=10, 2x+4y=28", "1500x+2000≤20000", "(25-x)(10-x)=126", "x(13-x)≥40 → (x-5)(x-8)≤0",
              "x/3+x/6=3", "2{x+(x+4)}≤40", "(80+85+70+x)/4≥85", "20x>20×(1-20/100)×30", "x²=3x+4",
              "(1+30/100)x-1000-x=500", "x+y=500, 5/100·x+12/100·y=8/100×500"]:
        print(e, "=>", solve_lines(e))
