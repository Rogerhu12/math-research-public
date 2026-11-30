"""Exact scalar comparison for the unrestricted projected R203 pre-J receiver."""
from fractions import Fraction as F

def ceil_grid(x,s):
    return F(-((-x*s).__floor__()),s)

def sixth_root_ratio(m):
    base=1+16*m*m
    scale=10**6
    lo,hi=0,10**12
    while hi-lo>1:
        mid=(hi+lo)//2
        if (4*m*mid)**6>base**5*scale**6:
            hi=mid
        else:
            lo=mid
    assert (4*m*hi)**6>base**5*scale**6
    return F(hi,scale)

def tail_square(m):
    e=term=F(1)
    for k in range(1,41):
        term*=F(m,8*k)
        e+=term
    low=F(".441")*F(".16168571")*F(".953456")*sixth_root_ratio(m)/e
    high2=F(".953456")**2*F(1+16*m*m,5*16*m*m)
    return ceil_grid(F("9.446614")**2*(low**2+high2),10**10)

def main():
    lam=2705
    cut=list(range(14,65))+[96,128,896]
    total=lam*F(".0262")**2
    prev=F(0)
    for i,m in enumerate(cut):
        b=1-F(lam,1+16*(cut[i+1]-1)**2) if i+1<len(cut) else F(1)
        assert prev<b
        total+=(b-prev)*tail_square(m)
        prev=b
    assert ceil_grid(total,10**10)==F(48274856501,2500000000)<F("4.394308")**2
    assert F(".0262")**2*3601+F("4.261881")**2<F("4.542632")**2
    print("R203_EXACT_PROJECTED_INPUT_SQUARE",len(cut),ceil_grid(total,10**10),"strict norm <4.394308")

if __name__=="__main__":
    main()
