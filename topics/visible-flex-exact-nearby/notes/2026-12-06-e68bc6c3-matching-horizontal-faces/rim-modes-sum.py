"""Sixteen frozen row enclosures from a paid R445 or R458 boundary pressure."""
import hashlib
import json
import pathlib
import math
import re
import sys
from fractions import Fraction as F

here = pathlib.Path(__file__).resolve().parent
notes = here.parent
src = notes / "2026-12-05-a95a6ced-negative-rim-circular-moments.md"
donor_bytes = src.read_bytes()
assert hashlib.sha256(donor_bytes).hexdigest() == "3297837346536588ece5f767f899ba217307949a7311463017d3051d0a293da3"
donor = {int(m[0]): tuple(map(F, m[1:])) for m in re.findall(
    r"^\| (\d+) \| ([-.\d]+) \| ([-.\d]+) \|", donor_bytes.decode(), re.MULTILINE)}
scl = 10**30

def pinned(path, digest):
    b = (notes / path).read_bytes()
    if hashlib.sha256(b).hexdigest() != digest:
        raise ValueError("changed prior input")
    return json.loads(b)

def pair(x):
    return [F(int(t), scl) for t in x]

def contains(interval, value):
    lo, hi = pair(interval)
    if not lo <= value <= hi:
        raise ValueError("archived rim coefficient differs")

def sample(vals, t):
    m, c, p = vals
    return m*t*(t-1)/2+c*(1-t*t)+p*t*(t+1)/2

def floor10(x, scale=10**12):
    return (x*scale).__floor__()

def ceil10(x, scale=10**12):
    return (x*scale).__ceil__()

face = int(sys.argv[1])
point = sys.argv[2] == "--point"
samples = [json.loads(pathlib.Path(name).read_text()) for name in sys.argv[3 if point else 2:]]
knots = [-.125,0,.125] if face==0 else [-.0625,-.03125,0]
if point:
    if len(samples)!=1 or samples[0]["material"] not in knots or (face==0 and samples[0]["material"]!=0):
        raise ValueError("point outside the paid annulus")
elif len(samples)!=3 or [r["material"] for r in samples]!=knots:
    raise ValueError("wrong selected knots")
if face not in (0,1) or any(
        r["face"]!=face or r["node"]!="24.22.3" or len(r["rim"])!=17 for r in samples):
    raise ValueError("wrong selected rows")
high = pinned("2026-12-06-e68bc6c3-matching-high-strip/narrow-root-receipt.json",
              "0466e0198a92662ebf35c9c1e9218eacb3c5d090c7757a5ed86e948ffdddd1a6")["rim"]
low = pinned("2026-12-06-e68bc6c3-matching-inner/scalar-overlap-receipt.json",
             "d8c5d3388536adc6ec28c8c1c1d66fab023b20b5be744f22fc14ccfc2ed23332")["rim"]
a0, a1 = pair(high["a"])
for row in samples:
    i=knots.index(row["material"])
    p = [F(x) for x in row["rim"]]
    if face==0:
        contains(low["pressureFourth"][i],p[2])
    else:
        contains(high["firstCoefficients"][i],p[1])
        contains(high["fourthCoefficients"][i],p[2])
t0, t1 = (F(0),F(1,2)) if face==0 else (F(-1),F(1))
width = F(".000066") if face==0 else F(".0000746")
band = 2*width/(F("3.14159265")*a0)
delta = F(".00000010920409")
rows = []
for j in range(1,17):
    n = 2*j
    data = [F(r["rim"][j]) for r in samples]
    if point:
        b = data
    else:
        x, h, y = (sample(data,r) for r in (t0,(t0+t1)/2,t1))
        b = [x,2*h-(x+y)/2,y]
    val = [p/(2*a) for p in b for a in (a0,a1)]
    fee = band+(F("42.744")+F(".257")*(n*n-4))*delta
    dlo,dhi = donor[n]
    rows.append([n,floor10(min(val)-fee-dhi),ceil10(max(val)+fee-dlo)])
# Multiplication by a nonnegative three-frequency square isolates rows 8,14,20,26,32.
bounds = {n:(F(lo,10**12),F(hi,10**12)) for n,lo,hi in rows}
c = F(11,10)
coeff = {8:F(1),14:2*c,20:2+c*c,26:2*c,32:F(1)}
saved = (sum(coeff.values())-(2+c*c))*band
signed = [sum(coeff[n]*bounds[n][0] for n in coeff)+saved,
          sum(coeff[n]*bounds[n][1] for n in coeff)-saved]
linf = floor10(max(F(0),signed[0],-signed[1])*F("3.14159265")/(2*(2+c*c)))
lower_sq = sum(2*max(0,lo,-hi)**2 for _,lo,hi in rows)
bessel = math.isqrt(lower_sq)
# All row errors from the common pointwise pressure vary through one bounded function.
core_l2sq = sum(2*max(F(0),lo+band,-hi+band)**2 for lo,hi in bounds.values())
core_l2 = F(math.isqrt((10**24*core_l2sq).__floor__()),10**12)
l2 = max(bessel,floor10(core_l2-width/a0))
print(json.dumps({"face":face,"material":([samples[0]["material"]]*2 if point else [0,.0625] if face==0 else [-.0625,0]),
                  "pressureAnchors":[r["material"] for r in samples],"pressureHashes":[r["allRimPressureSHA256"] for r in samples],
                  "pressureWidth":str(width),"pressureCostUpper":ceil10(band),"denominator":10**12,
                  "trueFrozenDefects":rows,"directBesselLower":bessel,"fullDifferenceL2Lower":l2,"fiveRowLInfinityLower":linf,"fiveRowSigned":[floor10(signed[0]),ceil10(signed[1])]},separators=(",",":")))
