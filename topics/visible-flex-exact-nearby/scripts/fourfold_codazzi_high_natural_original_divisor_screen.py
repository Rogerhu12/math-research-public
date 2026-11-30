"""Exact original signed-divisor sieve for the two higher natural source bands in R211."""
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path
import json

D = 10**30
W = 431847169889226954771867714246
P = 3141592653589793238462643383279
A, MOD, STEP = 4*D, 4*P, 8*W
UNIT = 6_000_000*A**3
L, INF, BLOCK = 2**20, 2**34, 65536
TOP = Path(__file__).resolve().parents[1]
SOURCE = TOP / "notes/original_alpha_carrier_ci/run-45914639857-1/actual-original-alpha-carrier.json"


def ball(s):
    mid, rad = map(F, s.strip("[]").split(" +/- "))
    return mid-rad, mid+rad


def atan_bounds(q):
    partial = sum((F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(40)), F(0))
    return partial, partial+F(1, 81*q**81)


def pin_inputs():
    raw = SOURCE.read_bytes()
    assert sha256(raw).hexdigest() == "7ae6a9ad0c5d142250548e5c72d371b39e3685796ee3e38484ca3fbf0eadd68c"
    source = json.loads(raw)
    wlo, whi = ball(source["global_bounds"]["complete_exact_rotation_ball"])
    mu = source["copied_original_records"]["complete_signed_mu"]
    assert W <= D*wlo <= D*whi < W+1
    assert F("-73.913365") < ball(mu["lower"])[0] <= ball(mu["upper"])[1] < F("-73.913285")
    t, u = atan_bounds(5), atan_bounds(239)
    assert P < D*(16*t[0]-4*u[1]) < D*(16*t[1]-4*u[0]) < P+1


def residue(k):
    v = STEP*k-P
    return v-MOD*((v+2*P)//MOD)


def divisor_interval(k, r, er):
    v = abs(r)+er
    center = abs(-4*k*r*2_000_000-73_913_325*A)*(UNIT//(2_000_000*A))
    err = 4*k*er*(UNIT//A) + 4*k*v**3*(UNIT//(6*A**3))
    err += 74*v*v*(UNIT//(4*A*A)) + 2*(UNIT//100_000)
    return center-err, center+err


def medium():
    near = 0
    exceptions = []
    for k in range(97, L+1):
        r, er = residue(k), 12*(k+1)
        if 5*k*(abs(r)-er) > 82*A:
            continue
        near += 1
        low, high = divisor_interval(k, r, er)
        if 317*low <= 1000*UNIT:
            assert k == 190 and 317*high < 1000*UNIT
            exceptions.append(k)
    assert (near, exceptions) == (93, [190])


def high():
    offsets = sorted(((STEP*i)%MOD, i) for i in range(BLOCK))
    keys = [value for value, i in offsets]
    blocks = checked = 0
    for a in range(L+1, INF, BLOCK):
        blocks += 1
        b = min(a+BLOCK, INF)
        center = (P-STEP*a)%MOD
        radius = (20*A+a-1)//a+12*(b+1)
        x, y = center-radius, center+radius
        if x < 0:
            spans = ((0, y), (MOD+x, MOD-1))
        elif y >= MOD:
            spans = ((x, MOD-1), (0, y-MOD))
        else:
            spans = ((x, y),)
        for lo, hi in spans:
            for j in range(bisect_left(keys, lo), bisect_right(keys, hi)):
                k = a+offsets[j][1]
                if k >= b:
                    continue
                checked += 1
                lower, upper = divisor_interval(k, residue(k), 12*(k+1))
                assert lower > 0 and (10**6*UNIT)**3 < 4*k*(1505*lower)**3
    assert (blocks, checked) == (262128, 123)
    assert (F(1, 13)/F(".001505"))**3 < 4*L
    assert (F(3, 5)/F(".001505"))**3 < 4*INF


def root_up(q, power):
    # Newton-free exact integer bisection gives a dyadic outward root.
    scale = 2**160
    n = (q.numerator*scale**power+q.denominator-1)//q.denominator
    if power == 2:
        z = isqrt(n)
    else:
        lo, hi = 0, 1 << ((n.bit_length()+power-1)//power)
        while hi-lo > 1:
            mid = (hi+lo)//2
            if mid**power <= n:
                lo = mid
            else:
                hi = mid
        z = lo
    return F(z+(z**power<n), scale)


def fees():
    expo = sum((F(815, 64)**j/factorial(j) for j in range(61)), F(0))
    assert F("5.745")**2 > 33
    single = F(".573")*(F(".000053")*(1+F("1.43")/4)+F("5.745")/expo+F("1.013")*F("1.43")/4096)
    assert single < F(".000254")
    normal = F("1.11")*F(".317")*(1+F("1.43")/388)
    large = F("1.061")*F(5, 2)*F("1.001")*F(".001505")
    answer = []
    for n, source, gain in (
        (1024, F(".85397203137024"), F("4.028426")+F(".178")*F(".080612")),
        (4097, F(".42812090371085"), F("4.028027")+F("8.553825")*F(".000000000279")),
    ):
        weight = F("1.048")*root_up(F(1, 4*n), 3)
        answer.append(F("10.611")*source*gain*root_up(weight**2*(F(".000254")**2+normal**2)+large**2, 2))
    assert answer[0] < F(".859975123") and answer[1] < F(".276477835")
    assert sum(answer)+F(".015") < F("1.151452957")
    return "0.859975123", "0.276477835", "1.151452957"


if __name__ == "__main__":
    pin_inputs()
    medium()
    high()
    print("R211 exact high projected costs", *fees())
