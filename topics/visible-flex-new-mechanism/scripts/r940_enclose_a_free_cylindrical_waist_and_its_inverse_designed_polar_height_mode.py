"""Whole profile of an inverse-designed polar mode and its complete cylindrical waist."""
import json
import sys
from pathlib import Path

from flint import arb, ctx

ctx.prec = 160
Q = lambda n, d=1: arb(n) / d
PI = arb.pi()
ONE = Q(1)
MU = Q(5, 2)
CYLINDER = Q(1, 40)
COEFFICIENTS = [Q(-2, 5), Q(1, 10), Q(1, 4), Q(1, 10)]


def hull(a, b):
    return a.union(b)


def exprel(x):
    if not abs(x) < 1:
        raise ValueError("exponential argument leaves the Taylor domain")
    value = ONE
    for k in range(27, 1, -1):
        value = 1 + x * value / k
    return value + arb(0, Q(1, 10**27))


def sinc(x):
    if 0 not in x:
        return x.sin() / x
    if not abs(x) < Q(1, 20):
        raise ValueError("endpoint block is too wide")
    value = ONE
    for k in range(9, 0, -1):
        value = 1 - x*x*value/((2*k)*(2*k+1))
    return value + arb(0, Q(1, 10**35))


def functions(s, side):
    u = 1-s
    g = Q(0)
    gs = Q(0)
    reduced = Q(0)
    for n, c in enumerate(COEFFICIENTS, 1):
        k = n*PI
        g += c*(k*s).sin()
        gs += c*k*(k*s).cos()
        if side == "pole":
            reduced += c*k*sinc(k*s)/u
        else:
            reduced += c*(-1)**(n+1)*k*sinc(k*u)/s
    factor = 1+Q(3,4)*s
    ps = factor*reduced*exprel(-g)
    js = ps*(-1+3*g.exp()*u*u/(factor*factor))
    return g, gs, ps, js, factor


def profile(n):
    p = Q(0)
    j = Q(0)
    rows = []
    for i in reversed(range(n)):
        y0, y1 = Q(i,n), Q(i+1,n)
        y = hull(y0,y1)
        sl, su = 1-y1**4, 1-y0**4
        s = hull(sl,su)
        g, gs, ps, js, a = functions(s, "pole" if sl < Q(1,2) else "waist")
        delta = su-sl
        jp = j + hull(Q(0),delta)*js
        m = MU*(g+jp).exp()/a**8
        den = (y**6 + m*m*s).sqrt()
        par = m/den
        mer = m*(y**6*(1+2*s*(gs+js-6/a))+Q(3,2)*s*y*y)/den**3
        rows.append((y,s,m,den,par,mer))
        p += delta*ps
        j += delta*js
    ht = CYLINDER
    max_d = Q(2)*(1+CYLINDER**2).sqrt()
    max_k = ONE
    min_support = ONE
    for y,s,m,den,par,mer in reversed(rows):
        band = ht + hull(Q(0),2*m/n)
        d = 2*(s+band*band).sqrt()
        support = (m*s+band*y**3)/den
        max_d = max(max_d, d.upper())
        max_k = max(max_k, abs(par).upper(), abs(mer).upper())
        min_support = min(min_support, support.lower())
        ht += 2*m/n
    waist = Q(5,3)*(p+j).exp()/Q(7,4)**7
    checks = [max_d < Q(11,5), max_k < Q(3), min_support > Q(3,4),
              waist > Q(7,100), waist < Q(9,100)]
    if not all(checks):
        raise ValueError(str((max_d,max_k,min_support,waist)))
    return {"whole_cap_leaves": n, "diameter_upper": str(max_d),
            "abs_principal_curvature_upper": str(max_k),
            "radial_support_lower": str(min_support),
            "pole_height": str(ht), "waist_mode_coefficient": str(waist),
            "reach_lower_rational": "1/4", "cylinder_half_height": "1/40"}


if __name__ == "__main__":
    parameters = json.loads(Path(sys.argv[1]).read_text())
    result = profile(parameters["dyadic_leaves"])
    target = Path(sys.argv[2])
    target.mkdir(parents=True, exist_ok=True)
    (target / "whole-free-waist-reference.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result))
