"""Certify the native denominator of the frozen material ray flow on the actual 2228 chart."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from bbc97128_polar_conformal import Polar
from c9e73f4a_conformal_exchange import transfer
from c9e73f4a_mobile_embedding import I,Spline,angles,down,up,inputs,world


class Quartic(Spline):
    def __init__(self,knots,coeff):
        k=list(map(Q,map(float,knots)))
        c=np.vectorize(lambda x:Q.from_float(float(x)),otypes=[object])(coeff)
        self.tables=[]
        for p in (4,3,2):
            self.tables.append((k,c,p))
            if p>2:
                c=np.asarray([p*(c[i+1]-c[i])/(k[i+p+1]-k[i+1]) for i in range(len(c)-1)])
                k=k[1:-1]

    def tile(self,l,r):
        d=r-l;v=self.val(l,0);w=self.val(r,0);p=self.val(l,1)
        controls=[v,v+d*p/4,v+d*p/2+d*d*self.val(l,2)/12,w-d*self.val(r,1)/4,w]
        velocity=[4*(b-a)/d for a,b in zip(controls,controls[1:])]
        def hull(arr):
            a=np.asarray(arr,dtype=float);return I(down(a.min(0)),up(a.max(0)))
        return hull(controls),hull(velocity)


def run(source,warm,field,N,split):
    if N<1 or split<1:raise ValueError('positive grid sizes required')
    if hashlib.sha256(field.read_bytes()).hexdigest()!='1c35704d2b1716241e0046c5b410c4f52c3b5e91420737151e6c02bdacad755c':
        raise ValueError('wrong polar field')
    s,raw,g,edges,_,_=inputs(source,warm);_,graph=transfer(source,warm)
    polar=Polar(graph,32,4);coef=np.load(field,allow_pickle=False)
    if coef.shape!=(polar.nr,33) or np.any(~np.isfinite(coef)) or np.any(coef[0]):raise ValueError('unpaid waist value')
    X=Quartic(polar.B.t,coef)
    start=1-Q(s['cylindrical_cap']['width'])/Q(s['meridian_scale'])
    # The public raw-ray routine evaluates its quotient even in the zero-cutoff collar.
    breaks=sorted(set(edges+[start,Q(0),Q(1),*map(Q,map(float,polar.B.t))]))
    A=angles(64,N);wave=(2*np.arange(33))[:,None];co,si=A
    worst=np.inf;rows=0;minimum_g=np.inf;bad=None
    for a,b in zip(breaks[:-1],breaks[1:]):
        for j in range(split):
            l=a+(b-a)*Q(j,split);r=a+(b-a)*Q(j+1,split)
            _,T,U=world(raw,g,l,r,A,r>start);F=sum(v*w for v,w in zip(T,U));G=sum(v.square() for v in U)
            z,dz=X.tile(l,r);xt=(dz[:,None]*co[:65:2]).sum(0)
            xu=(z[:,None]*(-si[:65:2]*wave)).sum(0)
            det=G*xt-F*xu
            for box in (G,det):
                if not (np.all(np.isfinite(box.lo)) and np.all(np.isfinite(box.hi)) and np.all(box.lo<=box.hi)):
                    raise ArithmeticError('invalid interval box')
            lower=det.lo;at=int(lower.argmin());val=float(lower[at])
            if val<worst:worst=val;bad=[float(l),float(r),at]
            minimum_g=min(minimum_g,float(G.lo.min()));rows+=1
    if not rows or not np.isfinite(worst) or not np.isfinite(minimum_g):raise ArithmeticError('incomplete coverage')
    rec=dict(cells=rows*N,angular=N,radial=rows,minimum_denominator=worst,minimum_G=minimum_g,
             attained_lower_box=bad,strict=bool(minimum_g>0 and worst>0))
    print(json.dumps(rec),flush=True)
    return rec['strict']


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('source','warm','field'):p.add_argument(name,type=Path)
    p.add_argument('--angular',type=int,default=192);p.add_argument('--split',type=int,default=3);a=p.parse_args()
    if not run(a.source,a.warm,a.field,a.angular,a.split):raise SystemExit(1)
