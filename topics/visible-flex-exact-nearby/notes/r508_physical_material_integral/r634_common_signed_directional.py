"""Directed price for the true R607 paired directional row on every mask j >= 355."""
from fractions import Fraction as F
from math import isqrt
import json

Q = 1 << 192
cut = 8192
d = F(".528")
cap = F("4.40")
spacing = F(".0433755")
body = F(".348909128983")
south = F("15.547262")
north = F("8.161577")
gamma = (body + (south + north)/2 + south)/3
band = F(".370341")

def ceildiv(a, b):
    return -((-a)//b)

def box(f):
    f = F(f)
    return (f.numerator*Q//f.denominator, ceildiv(f.numerator*Q, f.denominator))

def plus(x, y):
    return (x[0] + y[0], x[1] + y[1])

def neg(x):
    return (-x[1], -x[0])

def prod(x, y):
    vals = [a*b for a in x for b in y]
    return (min(vals)//Q, ceildiv(max(vals), Q))

def scale(x, n, den=1):
    a, b = sorted((x[0]*n, x[1]*n))
    return (a//den, ceildiv(b, den))

def magnitude(x):
    return (max(0, x[0], -x[1]), max(abs(x[0]), abs(x[1])))

def rootup(f):
    f = F(f)
    k = isqrt((f.numerator*Q*Q)//f.denominator)
    return F(k+1, Q)

# PIlo is the lower decimal truncation. Outward rounding is performed again
# when these decimal bounds and the algebraic rotation enter Q192.
pl = F("3.141592653589793238462643383279502884197169399375105820974944")
pi = (box(pl)[0], box(pl + F(1, 10**60))[1])
q3 = isqrt(3*Q*Q)
alpha = scale(plus(box(-1114), scale((q3, q3+1),3)),1,1693)
# The original signed polynomial's published c0 is 6.598974152000002.
# This interval also covers the exact binary64 input even after decimal rounding.
c0 = (box("6.59897415199999")[0], box("6.59897415200002")[1])

def trig(j):
    a = scale(alpha, j)
    quadrant = (a[0]*2+Q//2)//Q
    x = prod(pi, plus(a, box(F(-quadrant,2))))
    assert magnitude(x)[1] < Q
    xx = neg(prod(x,x))
    ct, st = box(1), x
    cs, ss = ct, st
    for n in range(1,25):
        ct = scale(prod(ct,xx),1,(2*n)*(2*n-1))
        st = scale(prod(st,xx),1,(2*n)*(2*n+1))
        cs, ss = plus(cs,ct), plus(ss,st)
    # Alternating cosine/sine remainder for |x|<1: 1/50! < 2^-192.
    cs, ss = plus(cs,(-1,1)), plus(ss,(-1,1))
    return ((cs,ss),(neg(ss),cs),(neg(cs),neg(ss)),(ss,neg(cs)))[quadrant%4]

def thin(j):
    co, si = trig(j)
    p = magnitude(plus(scale(co,2*j), neg(scale(prod(c0,si),2,3))))[0]
    return (p, magnitude(scale(co,2))[1])

def upward(f, units=10**9):
    return str(ceildiv(f.numerator*units, f.denominator)).zfill(1)

def row(lo, lam, data):
    u = 2*body/3 + gamma*lam/2
    h = gamma/(2*lam)
    b = (d+cap)/cut
    # In the infinite tail, (u+h*min(4,((p+cap)/cut)^2))/p
    # is convex in p on [d, 2*cut-cap] and decreasing thereafter.
    score = max((u+h*b*b)/d,(u+4*h)/(2*cut-cap))
    pair = d*(spacing*cut/2-cap)
    maxj = None
    for j in range(lo,cut):
        p, z = data[j]
        assert p > d*Q
        finite = (u*Q + h*F(z*z,Q))/p
        if finite > score:
            maxj = j
            score = finite
        # Includes every edge that crosses cut. Index cut+63 is available.
        pair = min(pair, F(p*min(data[i][0] for i in range(j+1,j+65)),Q*Q))
    e = band*rootup(1/pair)
    radius = score+e
    return {"cut":lo, "lambda":str(lam), "bodyMaxMode":maxj,
            "scaledCeil1e9":{"symbol":upward(score), "band":upward(e),
            "radius":upward(radius), "inverseRaw":upward(1/(d*(1-radius)))}}

if __name__ == "__main__":
    data = {j:thin(j) for j in range(256,cut+64)}
    prices = []
    for lo,lam,limit in [(256,".0435",".952"),(355,".0342",".855"),(512,".0267",".714"),(1024,".0156",".617"),(2048,".0087",".556")]:
        price = row(lo,F(lam),data)
        assert int(price["scaledCeil1e9"]["radius"]) < F(limit)*10**9
        prices.append(price)
    print(json.dumps(prices,indent=2))

