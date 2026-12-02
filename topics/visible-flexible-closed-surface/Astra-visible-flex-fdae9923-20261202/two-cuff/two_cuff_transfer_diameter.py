"""Exact rational diameter and material certificates for the richer physical coefficient fields."""
from fractions import Fraction as F
import argparse
import hashlib
from math import isqrt
import numpy as np

REFERENCE='57d8d5adfd221dd295bd5d22c60742e1270e46f1ab06e60d797522a0f4cc80f3'
TRANSFORM='85488bbeff68bc6780569d02731fc426d6cb4ef54972650be01484bf2c603499'

def digest(x):
    return hashlib.sha256(np.asarray(x,dtype='<f8').tobytes()).hexdigest()

def ceil_root_milli(x):
    n=isqrt((x.numerator*10**6)//x.denominator)
    return F(n+int(F(n,1000)**2<x),1000)

def run(path,base,N):
    from two_cuff_source_basis import transform
    r=np.load(base);f=np.load(path);rcoef=r['coeff'];coef=f['coeff']
    assert digest(rcoef)==REFERENCE
    assert all(float(f[k])==float(r[k]) for k in ('length','width','b'))
    T=transform(5,float(f['length']),float(f['width']),float(f['b']))[0][:,33:38]
    assert digest(T)==TRANSFORM
    old={tuple(k)+(0,):F(float(v)) for k,v in zip(r['keys'],rcoef)}
    delta={tuple(k):F(float(v))-old.pop(tuple(k),F(0)) for k,v in zip(f['keys'],coef)}
    assert not old
    harmonic=[sum(abs(v) for (j,m,c,tag),v in delta.items() if tag<2 and c==k) for k in range(3)]
    d=int(f['keys'][:,0].max());cols=[[(j,delta.get((j,0,k,2),F(0))) for j in range(d+1)] for k in range(5)]
    deriv=[sum(abs(v)*(24+2*j*j) for j,v in col) for col in cols]
    src=F(0)
    for i in range(N):
        y=F(2*i+1,2*N);t=2*y-1
        P=[F(1),t]
        for j in range(2,d+1):P.append(((2*j-1)*t*P[-1]-(j-1)*P[-2])/j)
        w=(4*y*(1-y))**6
        cur=sum(abs(w*sum(v*P[j] for j,v in col))+slope/(2*N) for col,slope in zip(cols,deriv))
        src=max(src,cur)
    # The independent interval angular proof gives norm <2 for each of the five frozen columns.
    perturb=ceil_root_milli(sum(v*v for v in harmonic))+2*src
    D=F(4066,1000)+2*perturb
    ceiling=F(-(-D.numerator*1000//D.denominator),1000)
    p=F(7,10);b=F(23,100);material=4*p*b/3-16*p*b**3/105
    ratio=(material/ceiling)*10**6
    print('source',digest(coef),'cells',N,'source_radial_sum_bound',float(src),'diameter_upper',str(ceiling),
          'material_ratio_strict_millionths',ratio.numerator//ratio.denominator,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('positions',nargs='+');p.add_argument('--reference',default='joint204.npz')
    p.add_argument('--cells',type=int,default=256);a=p.parse_args()
    for pos in a.positions:run(pos,a.reference,a.cells)
