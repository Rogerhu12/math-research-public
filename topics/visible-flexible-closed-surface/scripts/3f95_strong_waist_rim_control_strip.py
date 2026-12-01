"""A whole-angle, whole-phase bound on consecutive near-rim Frenet cells."""
import argparse
import hashlib
from fractions import Fraction as Q
from importlib import import_module
import json
from pathlib import Path
import numpy as np

B=import_module('3f95_strong_waist_exact_foot_closed_return')
C=import_module('3f95_strong_waist_first_exact_rim_cell')


def controls(coeff,i,n):
    # Work in integer units 2^-1074/(20*n^2).  With common Bernstein
    # index left intact, convexity bounds the accumulated sum on the cell.
    totals=np.zeros((3,6,3),dtype=object)
    for l in range(len(coeff)):
        pair=coeff[l,i:i+2]
        for k in range(pair.shape[2]):
            wt=2 if k else 1
            for axis in range(3):
                for part in (pair.real,pair.imag):
                    (p,v,a),(q,w,b)=[[C.binary_units(z) for z in tr] for tr in part[:,:,k,axis]]
                    bez=[20*n*n*p,20*n*n*p+4*n*v,20*n*n*p+8*n*v+a,
                         20*n*n*q-8*n*w+b,20*n*n*q-4*n*w,20*n*n*q]
                    for j,z in enumerate(bez):
                        totals[0,j,axis]+=wt*abs(z)
                        totals[2,j,axis]+=wt*k*abs(z)
                    for j in range(5):
                        totals[1,j,axis]+=5*n*wt*abs(bez[j+1]-bez[j])
    return [[Q(max(totals[g,:,k]),20*n*n*(1<<1074)) for k in range(3)] for g in range(3)]


def bound(c,i,n):
    a,v,t=controls(c,i,n)
    R=Q(51,50);z0=Q(9,200);width=Q(3,50);x=Q(i+1,n)
    if x>z0:raise ValueError('use original flat-start height polynomial')
    r=1-Q(3,4)*Q(1414214,10**6)*x
    assert r>0 and 2-x*x>Q(1413,1000)**2
    oneplus=(R*R-Q(5089684,10**7))/(R*R-1)
    sq=R*R-oneplus*(R*R-r*r)
    if sq<=0:return None
    from math import isqrt
    sqrtD=Q(isqrt((sq.numerator*10**20)//sq.denominator),10**10)
    ratio=(R*R-r*r)/(R*R-1)*2*R/(R+sqrtD)
    J=R-(R-Q(6707418,10**7))*ratio
    if J<=0:return None
    rv=Q(3,2)/Q(1413,1000)
    qlo=Q(141421,100000)*(1-x*x)*(Q(3,4)-Q(6,5)*(Q(15,10)*x)**5)
    rho_v=rv+(R-r)*30*(x/width)**2/width
    inv=R/J
    tv=Q(7,2)*R*rho_v/(r*sqrtD)*inv
    gap=(R-r)*10*(x/width)**3/r
    z=Q(5,4)*z0*z0*(x/z0)**5
    zp=Q(5,2)*z0*Q(5,2)*(x/z0)**4
    lam=Q(32,1000);b=Q(7,2)
    tang=t[0]+t[1]+a[0]+a[1]+lam*(1+b)*(z+a[2])
    normal=t[2]+lam*(b*a[0]+a[1])+lam*b*R*gap
    vt=v[0]+v[1]+tv*tang;vn=v[2]+tv*normal
    ut=inv*tang;un=inv*normal
    e=(2*rv*vt+2*zp*vn+vt*vt+vn*vn)/(qlo*qlo)
    g=(2*ut+ut*ut+un*un)/(r*r)
    f=(rv*ut+zp*un+vt+vt*ut+vn*un)/(qlo*r)
    return max(e,g)+f


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('--cache',type=Path)
    p.add_argument('--cells',type=int,default=6)
    args=p.parse_args()
    w=B.StoredFoot(args.field,args.cache)
    for i in range(args.cells):
        b=bound(w.c,i,w.divisor)
        if b is None:
            print(json.dumps(dict(cell=i,positive_denominator=False)),flush=True)
            break
        fine=(b.numerator*10**18+b.denominator-1)//b.denominator
        print(json.dumps(dict(stage='near-rim-cell',archive=w.sha,g=w.g,cell=i,divisor=w.divisor,
                 upper_1e18=str(fine),source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())),flush=True)

