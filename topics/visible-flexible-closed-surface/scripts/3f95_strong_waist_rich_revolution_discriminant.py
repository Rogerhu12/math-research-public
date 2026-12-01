"""Certify the fitted radial revolution discriminant through the clamped flat rim.

The proof isolates v^4 from E G - (G_v/2)^2 before doing interval arithmetic.
All polynomial products below use v=(r-1.02)/.1, and all target coefficients
are the literal fixed Fourier coefficients in world axes.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from math import comb
from pathlib import Path

import numpy as np

spec=importlib.util.spec_from_file_location('tensor',Path(__file__).with_name('3f95_short_waist_child_tensor_bounds.py'))
T=importlib.util.module_from_spec(spec);spec.loader.exec_module(T)
S,I=T.S,T.I
zero=lambda:I(0)
one=lambda:I(1)

def add(*ps):
    return [sum((p[i] for p in ps if i<len(p)),zero()) for i in range(max(map(len,ps)))]

def multiply(a,b):
    return [sum((a[i]*b[j-i] for i in range(max(0,j-len(b)+1),min(len(a),j+1))),zero())
            for j in range(len(a)+len(b)-1)]

def mul(*ps):
    r=[one()]
    for p in ps:r=multiply(r,p)
    return r

def times(p,k):return [a*k for a in p]
def shift(p,n):return [zero() for _ in range(n)]+p
def diff(p):return [a*j for j,a in enumerate(p) if j] or [zero()]
def value(p,v):
    r=p[-1]
    for a in p[-2::-1]:r=r*v+a
    return r

def power_coeff(control):
    # Bernstein polynomial on one unit span, converted by exact integral weights.
    return [sum((comb(5,i)*comb(5-i,j-i)*(-1)**(j-i)*control[i] for i in range(j+1)),zero())
            for j in range(6)]

def flat(ref,upper):
    # Only the first physical span, read in the direction of increasing r.
    bez=ref.bez[-1 if upper else 0][0][0]
    if upper:bez=I(bez.l[::-1],bez.h[::-1])
    k=len(ref.ks)
    s=T.rat(Q(1,10))*ref.n/ref.arc.L
    if s.h>=1:raise ValueError('the required flat patch crosses a second literal reference knot')
    local_power=power_coeff(bez)
    # The first three true Bernstein controls vanish, from endpoint clamping.
    # Their extraction intervals contain roundoff but their values equal zero identically.
    coeff=[v*S.powi(s,i) for i,v in enumerate(local_power)]
    length=Q(1,10);R=S.R;end=S.p*R/3;d1=3*S.p;d2=Q(96,5)*S.p/R
    native=[0,0,0,end-2*length*d1/5+length**2*d2/20,end-length*d1/5,end]
    sheet=power_coeff([T.rat(Q(p)*S.eps*(1 if upper else -1)) for p in native])
    one_x=np.zeros_like(coeff[0].l);one_x[1,0]=1;one_x[k+1,1]=1
    c3=np.zeros_like(one_x);c3[3,2]=1
    q=[];aa=[T.rat(Q(51,50)),T.rat(length),zero()]
    for j in range(3,6):
        a=coeff[j]+sheet[j]*I(c3)
        eta=(a[1,0]+a[k+1,1])/2
        aa.append(eta);q.append(a-eta*I(one_x))
    b=[q[i]*(i+3) for i in range(3)]
    w=np.asarray([1.]+[.5]*(2*k))[:,None]
    modes=np.asarray([0]+list(range(1,k+1))*2)[:,None]
    def inner(x,y,weight):
        z=x*y*I(w*weight)
        mag=np.maximum(np.abs(z.l),np.abs(z.h))
        guard=S.D.up(float(np.sum(mag))*4*mag.size*2.**-52+np.finfo(float).tiny)
        return I(S.D.down(float(np.sum(z.l))-guard),S.D.up(float(np.sum(z.h))+guard))
    def scalar(p,z,k2):
        return [sum((inner(p[i],z[n-i],k2) for i in range(max(0,n-len(z)+1),min(len(p),n+1))),zero())
                for n in range(len(p)+len(z)-1)]
    B=scalar(b,b,1);C=scalar(q,q,modes**2);H=scalar(b,q,modes**2);ap=diff(aa)
    E=add(mul(ap,ap),shift(B,4))
    G=add(mul(aa,aa),shift(C,6))
    P=add(mul(aa,aa,B),shift(mul(ap,ap,C),2),shift(times(mul(aa,ap,H),-2),1),
          shift(add(mul(B,C),times(mul(H,H),-1)),6))
    EG=mul(E,G)
    slope=add(mul(add(times(P,4),shift(diff(P),1)),EG),times(shift(mul(P,diff(EG)),1),-1))
    return E,G,P,slope

def cover(ref,upper,cap,count):
    E,G,P,K=flat(ref,upper)
    # Evaluate a whole set of rational small v-intervals, including the endpoint.
    def range_of(p,left,right):
        edges=[left+(right-left)*i/count for i in range(count+1)]
        vv=T.S.rows([T.box(x,y) for x,y in zip(edges[:-1],edges[1:])])
        t=value(p,vv)
        return [float(np.min(t.l)),float(np.max(t.h))]
    return dict(upper=upper,cap=str(cap),scaled_discriminant=range_of(P,Q(0),cap),
                E=range_of(E,Q(0),1),G=range_of(G,Q(0),1),Gv=range_of(diff(G),Q(0),1),
                scaled_curvature_numerator_beyond_cap=range_of(K,cap,Q(1)))

def main():
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path);p.add_argument('--cap',type=Q,default=Q(49,100))
    p.add_argument('--grid',type=int,default=1024);p.add_argument('--arc',type=int,default=32768)
    o=p.parse_args();ref=T.Coeff(o.reference,o.arc)
    raw=np.load(o.reference,allow_pickle=False);m=len(ref.ks)
    c=raw['c'].reshape(ref.n+ref.mult-2,2*m+1,3)
    if np.any(c[:,:m+1,1]!=0) or np.any(c[:,m+1:][:,:,[0,2]]!=0):
        raise ValueError('fitted target cross term requires odd parity')
    if not 0<o.cap<1 or o.grid<=0:raise ValueError('invalid cap or coverage')
    rows=[cover(ref,b,o.cap,o.grid) for b in (True,False)]
    print(json.dumps(dict(reference=ref.sha,archive=hashlib.sha256(o.reference.read_bytes()).hexdigest(),
          grid=o.grid,rows=rows,positive_radical=all(r['scaled_discriminant'][0]>0 and r['G'][0]>0 for r in rows),
          all_flat_positive_K_covered=all(r['scaled_curvature_numerator_beyond_cap'][1]<=0 and
             min(r['E'][0],r['G'][0],r['Gv'][0])>0 for r in rows))),flush=True)

if __name__=='__main__':main()
