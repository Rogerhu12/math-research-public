"""Exact rational high terminal and finite/conatural estimates after R274."""
from fractions import Fraction as Q
from math import isqrt
import json

SCALE = 1 << 160


def rootup(x, degree):
    t = (x.numerator * SCALE**degree + x.denominator - 1) // x.denominator
    if degree == 2:
        s = isqrt(t)
        return Q(s if s*s == t else s+1, SCALE)
    low, high = 0, 1 << ((t.bit_length()+degree-1)//degree)
    while high-low > 1:
        mid = (low+high)//2
        if mid**degree >= t:
            high = mid
        else:
            low = mid
    return Q(high, SCALE)


def out(x):
    scale = 10**12
    n = (x.numerator*scale + x.denominator - 1)//x.denominator
    return str(n//scale)+"."+str(n%scale).zfill(12)


pmin = Q(".96521")
pmax = Q("1.03604")
c_bound = (pmax*Q(".153033") + Q(355,113)*rootup(Q(3,4),2)*Q("2.102")/6
           + 37*Q("1.015545"))/pmin
K0 = Q("1.007859")
right1 = Q("1.11")*(1+Q(".839")/4)*Q("1.28")/(1-Q(".153033")/4096)
Js = 2**28
Z = Q("159.175153")/(2*Q("1.025"))
double_high = K0*Z*right1*(rootup(1/pmin,2)/(4*Js) +
                            rootup(pmax,2)*c_bound/(4*Js)**2)
gamma0 = Q(".032955845")
tA0 = 1+Q(".008119002")
new_phase = rootup(1+gamma0**2,2)
old_phase = tA0*(1+gamma0)
# The R274 known positive construction after removing its last uniform D bound.
coefficient = (rootup(1/pmin,2)*(Q("47.675133")+Q("166.360423"))+
               Q(".000000004255"))*Q(".000791114039")/Q("1.025")
original_sums = {}
for j in (97,1024,16384,65536,262144,1048576,2**24,2**30):
    n = 4*j
    gamma6 = Q("47.341") if j>=1048576 else (Q("15182.993") if j>=16384 else Q("20073.512"))
    gamma4 = Q(".001820232") if j>=1048576 else (Q("9.258100") if j>=16384 else
               (Q("48.054387") if j>=1024 else Q("93.262720")))
    gamma_n = min(gamma6/n, gamma4*rootup(Q(1,n),3))
    amp_n = Q("88.799005")*rootup(Q(1,n),3)
    cost = K0*rootup(pmax,2)*right1*(1+c_bound/n)
    original_sums[j] = [out(cost*(amp_n+tA0*gamma_n)),out(cost*gamma_n)]
print(json.dumps(dict(C=out(c_bound),right1=out(right1),Z=out(Z),double_high=out(double_high),
                      original_first=out(coefficient*old_phase),
                      changed_first=out(coefficient*new_phase),tail_keys=["original","new"],
                      natural_tails=original_sums),separators=(",",":"),sort_keys=True))

