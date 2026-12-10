"""Exact scalar checks for the full physical fourth-derivative estimate."""
from fractions import Fraction as F
import json


def root_hi(x, n):
    k = 10**45
    hi, lo = k, 0
    v = x * k**n
    while hi**n < v:
        hi *= 2
    while hi-lo > 1:
        m = (hi+lo)//2
        if m**n >= v:
            hi = m
        else:
            lo = m
    return F(hi,k)


def check():
    s = 2**77
    u = F('.00021')
    # 1-exp(-u)>=u/(1+u).
    symbols = F(32*10**12,s)*((1+u)/u)**2
    c = F('.094559081') + symbols
    oldweak = F('8.761801')
    assert F(4,s) < u
    assert oldweak*c < 1
    old = oldweak/(1-oldweak*c)
    # Each complete finite-to-large arm costs <2^-600 on the high square;
    # its other, unrestricted, reverse arm has weak norm <2^200.
    k=(1+2*2**200)*F(1,2**600)
    mult=1+old*(c+k)
    uni=old+50*mult
    s4=uni*F(s,24576)**4
    comp=root_hi(F('3.2'),2)*root_hi(F('7.2'),3)
    mm=root_hi(4*(2+F(4000,24576)),3)
    read=comp*mm/F('.44')
    out=[]
    wbig=F(1,10**200)
    for r in (F('1.106125e-22'),F('1.024721e-22')):
        # Complete Wronskian row -> original raw matching row.
        d=F('1.7320508075688772')
        assert d*d<3
        x0=50*r/d
        x4=mult*x0+old*wbig/d
        def interp(n,b):
            # s' = n/b; use norm ratio to avoid taking a root of a tiny number.
            return x0*root_hi(F((s+1)**(4*n))*(x4/x0)**n,4*b)
        l2=2*root_hi(F('3.2'),2)/F('.44')*interp(1,6)
        tr=read*interp(1,2)
        out.append(dict(weak=float(x0),weighted4=float(x4),
                        fourthDerivative=float(s**4*x4),heightL2=float(l2),
                        heightHthird=float(tr)))
    return dict(symbolCommutator=float(symbols),fullOldCommutator=float(c),
                shiftedOldInverse=float(old),weakTransfer=float(mult),
                trueShiftedInverse=float(uni),trueD4Inverse=float(s4),
                sobolevTraceConversion=float(read),actual=out)


if __name__=='__main__':
    print(json.dumps(check(),sort_keys=True))
