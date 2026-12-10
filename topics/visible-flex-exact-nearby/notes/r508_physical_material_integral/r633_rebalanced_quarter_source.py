"""Check the original four port budgets and the two components of the new source."""
from fractions import Fraction as F
from math import isqrt
import json

def root(x):
    scale=10**48
    k=isqrt(x.numerator*scale**2//x.denominator)
    return F(k+int(k*k*x.denominator<x.numerator*scale**2),scale)

def reprice():
    c,b,z=F('1e-8'),F('.724'),F('.148')
    fb,zb=F('.82'),F('.065')
    old=[]; new=[]
    for we,wk,ze,zk,mu in (
        ('.001839096','1.463023e-7','.00004815194','2.353897e-11','1e-9'),
        ('.002062864','1.442909e-7','.00004815199','2.353897e-11','1e-7')):
        a=F(we)+F('1.6e-7')**2*(1/F('3e-10')-1/F(mu))
        for w,u in ((a,F(ze)),(F(wk),F(zk))):
            old.append(4*(1+fb)*w+18*(1+zb)*u/F('.0998')+c)
            new.append(4*(1+b)*w+18*(1+z)*u/F('.0998')+c)
    dif=[u-v for u,v in zip(old,new,strict=True)]
    assert all(d>0 for d in dif)
    # Same positive R/16 and rho are added to both retained test norms.
    x=root((fb/(1+fb))/(b/(1+b)))
    hz=root(18*(1+1/z)/F('.0998'))
    retained=x*F('4.761603e-14')
    norm=root(retained**2+(hz*(F('5.498117e-16')+F('8.218105e-19')))**2)
    # The original complete pulse source was measured with the 306/.0998
    # multiplier and the common retained weight P/34+rho.
    pscale=max(x*F('.932810'),root(18*(1+1/z)/306))
    xi=F('1.503783e-9')
    sigma=norm+xi*pscale*F('3.479143e-6')
    flat=sigma/root(c)
    assert root(c)**2==c
    unheld=flat+F('1.870001e-14')
    held=unheld+xi*F('.0036')
    assert x<F('1.035788') and pscale<F('.966194')
    assert norm<F('5.344762e-14') and sigma<F('5.850262e-14')
    assert unheld<F('5.850449e-10') and held<F('5.904585e-10')
    return dict(portSavings=list(map(str,dif)),retainedTransfer=str(x),zeroMultiplier=str(hz),
                charge=str(norm),pulseTransfer=str(pscale),source=str(sigma),
                scalarResponse=str(flat),unheld=str(unheld),held=str(held))

if __name__=='__main__':
    print(json.dumps(reprice(),sort_keys=True))
