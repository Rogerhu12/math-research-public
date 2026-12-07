"""R1330 stored radial metric. Exact convex-waist Codazzi test at v=1/40."""
import argparse
import gzip
import hashlib
from fractions import Fraction as F
from math import prod
from pathlib import Path

EXPECTED = "03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e"


def scalar(a):
    return (F(a), F(a))


def add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def minus(a, b):
    return (a[0]-b[1], a[1]-b[0])


def mul(a, b):
    values = [x*y for x in a for y in b]
    return (min(values), max(values))


def ratio(a, b):
    if b[0] <= 0:
        raise ValueError("nonpositive denominator")
    return mul(a, (1/b[1], 1/b[0]))


def poly(coefficients, z, order):
    y = scalar(0)
    for k in reversed(range(order, len(coefficients))):
        factor = prod(range(k-order+1, k+1))
        y = add(mul(y,z), mul(scalar(factor), coefficients[k]))
    return y


def profile_data(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rb") as data:
        digest = hashlib.file_digest(data, "sha256").hexdigest()
    if digest != EXPECTED:
        raise ValueError("different material packet")
    with opener(path, "rb") as data:
        tok = (v for line in data for v in line.split())
        if next(tok) != b"VISIBLEGRAM1":
            raise ValueError("different packet version")
        blocks, charts, angles = [int(next(tok)) for _ in range(3)]
        assert (blocks, charts, angles) == (308,1072,256)

        def pair():
            # Original C++ consumer parses the two decimal tokens as binary64.
            a,b = [F.from_float(float(next(tok))) for _ in range(2)]
            assert a <= b
            return (a,b)

        for _ in range(1+2*blocks+256*7):
            pair()
        count = int(next(tok))
        assert count == 129
        spans = []
        for _ in range(count):
            l,r,w = pair(),pair(),pair()
            assert w[0]>0
            coeffs = []
            for _ in range(2):
                assert int(next(tok))==1 and int(next(tok))==0
                degree = int(next(tok))
                assert 0 <= degree <= 12
                coeffs.append([pair() for _ in range(degree+1)])
            spans.append((l,r,w,*coeffs))
    return spans


def read_station(spans, v):
    results = []
    for l,r,w,R,A in spans:
        if v < l[0] or v > r[1]:
            continue
        zi = ratio(minus(scalar(v),l),w)
        z = (max(F(0),zi[0]), min(F(1),zi[1]))
        assert z[0] <= z[1]
        radius, speed = poly(R,z,0), poly(A,z,0)
        Rx, Rxx, Ax = poly(R,z,1), poly(R,z,2), poly(A,z,1)
        numerator = minus(mul(Rx,Ax),mul(Rxx,speed))
        den = mul(mul(w,w),mul(radius,mul(speed,mul(speed,speed))))
        results.append((radius,ratio(numerator,den)))
    if not results:
        raise ValueError("missing radial station")
    return [(min(x[j][0] for x in results), max(x[j][1] for x in results)) for j in range(2)]


def check(path):
    spans = profile_data(path)
    target = F(1,40)
    r0,_ = read_station(spans, F(0))
    r1,K = read_station(spans, target)
    tv, count = F(0), 0
    for l,r,w,R,A in spans:
        if l[0] < target and r[1] > 0:
            # A whole normalized piece is safe even if the station truncates it.
            tv += sum(max(abs(a),abs(b)) for a,b in R[1:])
            count += 1
    assert r0[0] > F(".85") and r1[0] > F(".85")
    assert K[0] > 10 and tv < F(1,20)
    print("packet",EXPECTED,"profile pieces",len(spans),"TV pieces",count)
    for label, box in [("r(0)",r0),("r(1/40)",r1),("K(1/40)",K)]:
        print(label, *(float(z) for z in box))
    print("TV upper (rounded for display)",float(tv))
    print("strict rational checks: r0>.85, r1>.85, K1>10, TV<1/20")


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("material",type=Path)
    check(p.parse_args().material)
