"""Enclose the two opposite horizontal supports of the actual R145 Fourier/quintic surface."""
import argparse
import json
from pathlib import Path
import numpy as np
from mpmath import iv

import reach10_m3_native_dn as dn

PREF='c0f43e30869f7e050c321752a117a92073a5553f721a8eeb409bf9d5f55b3f18'
CAP='f7821d3f9bdac0f47d597d3772c372aaf6a170c497b5a11f674d233e1682d485'
iv.dps=56


def trig(N,m):
    table=[]
    for i in range(N):
        t=2*iv.pi*i/N;line=[]
        for a in (iv.cos(t),iv.sin(t)):
            low=np.nextafter(float(a.a),-np.inf);high=np.nextafter(float(a.b),np.inf)
            center=float((low+high)/2)
            if max(high-center,center-low)>1e-15:raise ValueError('Trigonometric enclosure error')
            line.append(center)
        table.append(line)
    v=np.asarray(table);idx=np.outer(np.arange(1,m+1),np.arange(N))%N
    return v[idx,0],v[idx,1]


def supports(path,coord,N):
    with np.load(path,allow_pickle=False) as z:
        x=z[coord].copy()
        P,V,A=[z[k][:,:,0].copy() for k in ('position','first','second')]
    if P.shape[1]!=161 or len(P)!=len(x) or np.any(np.diff(x)<=0):raise ValueError('Wrong finite material tensor')
    m=np.arange(1,P.shape[1]);co,si=trig(N,len(m));lo=np.full(2,-np.inf);hi=lo.copy();where=[None,None]
    for begin in range(0,len(x)-1,24):
        sl=slice(begin,min(begin+24,len(x)-1));right=slice(sl.start+1,sl.stop+1)
        h=np.diff(x)[sl,None];p=P[sl];q=P[right];left=h*V[sl];end=h*V[right]
        l2=h*h*A[sl];r2=h*h*A[right]
        # The binary computations of each complex Bernstein coefficient use
        # fewer than 20 real elementary operations in each component.
        scale=max(np.max(abs(v)) for v in (p,q,left,end,l2,r2))
        if not np.isfinite(scale) or scale>=4.:raise ValueError('Coefficient error budget exceeded')
        B=np.stack((p,p+left/5,p+2*left/5+l2/20,q-2*end/5+r2/20,q-end/5,q),axis=1)
        b=B.reshape(-1,161)
        vals=b[:,0].real[:,None]+2*(b[:,1:].real@co-b[:,1:].imag@si)
        l1=np.abs(b[:,0])+2*np.sum(abs(b[:,1:]),axis=1)
        second=2*np.sum((m*m)*abs(b[:,1:]),axis=1)
        if max(l1)>=10 or max(second)>=1000:raise ValueError('Angular budget exceeded')
        # 1e-12 is an absolute complex error per coefficient. This includes both
        # elementary-operation roundoff and the exact common-rim real correction
        # of R145 (<4e-16 in each last endpoint component). 2e-9 covers,
        # together, coefficient sums, the verified sine/cosine table, both
        # 160-term products and their final addition. In the second-derivative
        # norm 2e-5 covers 2*sum(m^2)*1e-12 and floating summation.
        rounding=2e-9
        # A maximum or minimum has zero first derivative. Every angle is within
        # pi/N of a table point; 22/7 rounds this distance upward.
        theta_remainder=(22/(7*N))**2*(second+2e-5)/2
        for k,sgn in enumerate((1.,-1.)):
            v=sgn*vals
            ub=float(np.max(np.max(v,axis=1)+rounding+theta_remainder))
            knot=v.reshape(sl.stop-sl.start,6,N)[:,[0,5],:]
            ij=np.unravel_index(knot.argmax(),knot.shape);lb=float(knot[ij]-rounding)
            if lb>lo[k]:
                lo[k]=lb;where[k]=[int(begin+ij[0]+ij[1]),int(ij[2])]
            hi[k]=max(hi[k],ub)
    return dict(positive=[float(lo[0]),float(hi[0])],negative=[float(lo[1]),float(hi[1])],
                witness_knot_and_angle=where,physical_intervals=len(x)-1,angular_samples=N)


def main(a):
    pre=dn.unique(a.prefix,'prefix-cartesian-quintic.npz');cap=dn.unique(a.cap,'polar-quintic.npz')
    if dn.hashfile(pre)!=PREF or dn.hashfile(cap)!=CAP:raise ValueError('Source differs from R145')
    rows=[supports(pre,'s',a.angles),supports(cap,'r',a.angles)]
    both={key:[max(v[key][i] for v in rows) for i in range(2)] for key in ('positive','negative')}
    P,Q=both['positive'],both['negative'];gap=max(0,P[0]-Q[1],Q[0]-P[1])-1e-14
    result=dict(source=[PREF,CAP],prefix=rows[0],cap=rows[1],whole=both,
        opposite_horizontal_support_gap_lower=max(0,gap),relative_to_R145_upper_D=max(0,gap)/2.85460-1e-15,
        scope='Horizontal support of a single complete R145 image and its half-turn. The unmarked rigid rotation does not hold an open planar set.')
    dn.dump(a.out,result);print(json.dumps(result),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('prefix','cap','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--angles',type=int,default=576)
    main(p.parse_args())
