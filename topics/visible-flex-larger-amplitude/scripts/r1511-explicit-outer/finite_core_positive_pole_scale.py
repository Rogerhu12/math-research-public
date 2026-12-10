"""Bound the *scaled* radius and slope of the actual finite cap at X=-4/5."""
import json
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path
from finite_core_positive_pole import I

D=1<<144
a0=isqrt((10*D*D)//21)
a=I(F(a0,D),F(a0+1,D))
A=F(13,21)
N=64
# Taylor coefficients for r(X), with the original IVP before physical scaling.
co=[I(1),I(1)]
for i in range(N-1):
    low=co[i-2] if i>=2 else I(0)
    co.append((low-A*co[i]+2*a*(i+1)*co[i+1])/((i+1)*(i+2)))


def state(x):
    v=sum((c*x**k for k,c in enumerate(co)),I(0))
    d=sum((k*co[k]*x**(k-1) for k in range(1,N+1)),I(0))
    t=abs(x)/2
    e=(1<<21)*t**(N+1)/(1-t)
    ed=(1<<20)*t**N*((N+1)/(1-t)+t/(1-t)**2)
    return v+I(-e,e),d+I(-ed,ed)


b0,db=state(-F(4,5))
_,dw=state(-F(3,4))
rplus,_=state(F(3,4))
b=b0/rplus
xp=a/10
et=I(1)
zz=I(1)
for k in range(1,25):
    zz=zz*xp/k
    et=et+zz
tail=xp.hi**25/factorial(25)/(1-xp.hi/26)
et=et+I(0,tail)
wl0=isqrt((D*D)//15)
wl=I(F(wl0,D),F(wl0+1,D))
wb=wl*db/dw*et
assert 0<b.lo and b.hi<F(21,100)
assert F(1,4)<wb.lo<=wb.hi<F(26,100)
Cext=wb/(1+wb.hi**2)**2  # conservative bound on nu(1-nu^2)/exp(t)
Cint=wb*wb/(1+wb.hi**2)**2
assert Cext.lo>F(225,1000) and Cint.lo/(4*b.hi**2)>F(310,1000)
rec=dict(degree=N,bits=144,decimal_scale=10**12,
         b=b.bounds(),wb=wb.bounds(),Cext=Cext.bounds(),Cint=Cint.bounds())
out=Path('positive_pole_scale_native')
out.mkdir(exist_ok=True)
(out/'bounds.json').write_text(json.dumps(rec))
print('POSITIVE_POLE_SIZE '+json.dumps(rec),flush=True)
