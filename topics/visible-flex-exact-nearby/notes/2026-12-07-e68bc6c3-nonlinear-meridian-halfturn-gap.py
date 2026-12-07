"""Full half-integer gap of the actual alpha1693 phase for a fixed second-phase interval."""
from fractions import Fraction as F
from math import isqrt
import json,sys
def check(bl,bh):
    den=1<<160; root=isqrt(3*den*den)
    ar=(F(-1114*den+3*root,1693*den),F(-1114*den+3*(root+1),1693*den))
    # N above the small positive values 25,37 cannot be 26,...,36.
    residues={i*i%9 for i in range(9)}
    assert all((n%4!=1 or n%9 not in residues) for n in range(26,37))
    sqd=(F(6*root,den),F(6*(root+1),den))
    large=min(bl-F(25,4)/sqd[0],F(37,4)/sqd[1]-1693*F(9,10)**2/(sqd[0]*128**2)-bh,F(1,10))
    assert bh+F(1,10)<F(9,10)
    best=(F(1),None,None)
    for j in range(1,128):
        a=2*j*ar[0]+2*bl/j;b=2*j*ar[1]+2*bh/j
        for t in range(a.numerator//a.denominator-3,b.numerator//b.denominator+4):
            if t%2==0:continue
            l=j*(j*ar[0]-F(t,2))+bl;h=j*(j*ar[1]-F(t,2))+bh
            d=max(l,-h,F(0));best=min(best,(d,j,t))
    gap=min(large,best[0])
    assert 0<gap<F(1,10)
    # min_{j>=1} 2j sin(pi*gap/j) >= 2[pi*gap - (pi*gap)^3/6].
    chord=2*(F(31415926,10000000)*gap-(F(31415927,10000000)*gap)**3/6)
    down=lambda n:float(n*10**10//1)/1e10
    return dict(b=[str(bl),str(bh)],finiteGap=down(best[0]),attainingFinite=[best[1],best[2]],tailGap=down(large),allGap=down(gap),chordTimesOrder=down(chord))
if __name__=='__main__':print(json.dumps(check(*map(F,sys.argv[1:3])),indent=2))
