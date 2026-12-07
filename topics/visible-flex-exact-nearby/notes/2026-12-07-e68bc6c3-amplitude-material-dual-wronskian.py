"""Directed elementary prices for the whole material dual Wronskian."""
from fractions import Fraction as F
from math import isqrt
import json

def q(x):
    return F(str(x))

def up_sqrt(x):
    n = (x.numerator * 10**36 + x.denominator-1)//x.denominator
    return F(isqrt(n)+1,10**18)

def up_exp(x):
    a = s = F(1)
    for j in range(1,97):
        a *= x/j
        s += a
    return s + a*x/97/(1-x/98)

def ceiling_decimal(x, places=10):
    n = -((-x.numerator*10**places)//x.denominator)
    return f'{n//10**places}.{n%10**places:0{places}d}'

def price():
    delta = q('1.80e-10')
    F0 = q('1.885e-9')
    # Cost of the three altered arrow entries integrated on either half.
    gain_change = delta*(100*(q('.346')+F0*q('1.56'))
                       +40*q('.662')+120*F0*q('5.14')+10*q('1.56'))
    assert gain_change < q('.000000014')
    es = up_exp(q('8.129')/2)
    en = up_exp(q('9.865')/2)
    Aroot = up_sqrt(q('7.525')/(q('.63')*q('.7937')))
    assert q('.7937')**2<q('.63')
    north_view = (up_sqrt(1/(q('.65')*q('.15579')))
                 +q('.780')*up_sqrt(q('7.002')*up_sqrt(q('7.002'))/q('.388'))
                 +q('1.722')*q('1.142')*
                    up_sqrt(up_sqrt(q('7.002'))/q('.388'))*q('3.661'))
    assert north_view < 28
    # R500's zero-data mass bound holds at every time on each half.
    res = {}
    for name,extra in (('secondOrder',False),('HamiltonPair',True)):
        east=es*(q('1.471')+(q('.781') if extra else 0))
        west=en*(q('.395')*east+q('.780')+(q('.198') if extra else 0))
        displ = max(east*up_sqrt(1/q('.65')),north_view*west)
        # Weighted momentum integrated in time; no sup kappa is necessary.
        pInt = (east*q('.464')+west*q('.780'))*Aroot
        signed = q('1.561')*Aroot*displ + (pInt*up_sqrt(1/q('.65')) if extra else 0)
        if extra:
            assert q('3.89')*q('.780')**2*up_sqrt(1/q('.65'))<q('2.94')
            assert q('.780')*up_sqrt(1/q('.65'))<1
            signed+=q('2.94')
            displ+=1
        res[name] = dict(southNorm=ceiling_decimal(east),northNorm=ceiling_decimal(west),
                         maxDisplacement=ceiling_decimal(displ),signedProduct=ceiling_decimal(signed))
    assert q(res['secondOrder']['signedProduct'])<815000
    assert q(res['HamiltonPair']['signedProduct'])<1280000
    return dict(absoluteShiftW=str(delta),arrowLogChange=ceiling_decimal(gain_change,17),
                northDisplacementFactor=ceiling_decimal(north_view),bounds=res)

if __name__ == '__main__':
    print(json.dumps(price(),indent=2))
