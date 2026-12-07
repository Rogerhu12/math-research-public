"""Directed rational prices for the matched homogeneous Airy-Airy block."""
from fractions import Fraction as F
from math import factorial,isqrt
import json


def above(x, places=10):
    scale=10**places
    v=(x.numerator*scale+x.denominator-1)//x.denominator
    return f'{v//scale}.{v%scale:0{places}d}'


def cube_up(j,scale=10**12):
    lo,hi=0,(j+1)*scale
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**3 < j*scale**3: lo=mid
        else:hi=mid
    return F(hi,scale)


def sqrt_up(q,scale=10**12):
    v=isqrt((q.numerator*scale**2)//q.denominator)+1
    return F(v,scale)



def root_up(q, degree, scale=10**12):
    lo,hi=0,(1+max(1,q.numerator//q.denominator))*scale
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**degree*q.denominator<q.numerator*scale**degree:
            lo=mid
        else:
            hi=mid
    return F(hi,scale)

def mixed_prices(aa):
    gamma_lower=2*sum(F(-8)**k/factorial(k)/(k+F(1,3)) for k in range(50))
    assert F('1.4422')**3 < 3
    ai1=1/(F('1.4422')*gamma_lower)
    pi_upper=F(355,113)
    sqrt3=sqrt_up(F(3))
    coeff=2*pi_upper*sqrt3*ai1**2*root_up(F(3,4),3)/3
    ranges=[(F('1.129547'),F('9.358211')),(F('39.955214'),F('54.944475'))]
    answers={}
    for J,B in [(200,16),(200,32),(200,64),(200,128),(1000,64),(11700,64)]:
        count=sqrt_up(F(1+2*B))
        wiener=sum((a+b+(b-a)*count)/2 for a,b in ranges)
        ratio=1+F(B,J)
        correction=max((3*root_up(t,6)+root_up(t**-7,6))/4 for t in (ratio,1/ratio))
        invJ=F(1,J)
        mixed=coeff*root_up(invJ**4,3)*wiener*correction
        same=F(aa[str(B)])*invJ**3/(2*F('1.732'))
        answers[f'J{J}_B{B}']=above(mixed+same)
    return {'relativeToLeftRawCosineRow':answers,'AiPrimeAtZeroAbsoluteUpper':above(ai1)}

def prices():
    # Positive omitted tail in the odd Taylor bound for exp(-t), 0<=t<=8.
    gamma_lower=4*sum((F(-8)**k)/factorial(k)/(k+F(2,3)) for k in range(50))
    assert F(208,100)**3<9
    ai0=1/(F(208,100)*gamma_lower)
    assert ai0 < F(356,1000)
    phase=F(355,113)*ai0
    # (3/2)^(2/3) / (2^(1/3)*3^(1/3)) = (3/8)^(1/3)
    unit=cube_up(3)/2
    variation=(F('9.358211')-F('1.129547')+F('54.944475')-F('39.955214'))/2
    out={}
    for sideband in [16,32,64,128]:
        g=sqrt_up(2*sum(k**3*cube_up(k) for k in range(1,sideband+1)))
        out[str(sideband)]=above(F(2,3)*phase*unit*variation*g/24)
    return {'normalization':'R518 2/3 after both j halfweights','constantsMultiply':'J^-2',
            'commonPotentialOnly':True,'numerators':out,'Ai0StrictUpper':above(ai0), **mixed_prices(out)}
if __name__=='__main__':
    print(json.dumps(prices(),indent=2))
