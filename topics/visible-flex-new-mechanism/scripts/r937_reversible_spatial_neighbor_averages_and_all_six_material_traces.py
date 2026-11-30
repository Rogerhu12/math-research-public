"""Finite spatial neighbor averages on both measured curvature bands, with six material derivatives."""
from copy import copy
from functools import lru_cache
from fractions import Fraction as Q
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import interval,wave
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT


def step(x):
    z=np.clip(x,0.,1.);inner=(x>0)&(x<1)
    return z*z*z*(10+z*(-15+6*z)),np.where(inner,30*z*z*(1-z)**2,0.),np.where(inner,60*z*(1-z)*(1-2*z),0.)


def window(t,p,rec):
    lo,a,b,hi,h,d,pc,n=rec
    lf=step((t-lo)/(a-lo));rf=step((hi-t)/(hi-b))
    lt=lf[1]/(a-lo);rt=-rf[1]/(hi-b)
    rr=(lf[0]*rf[0],lt*rf[0]+lf[0]*rt,lf[2]*rf[0]/(a-lo)**2+2*lt*rt+lf[0]*rf[2]/(hi-b)**2)
    angle=p-2*np.pi*pc;A=(1+np.cos(angle))/2;B=-np.sin(angle)/2;C=-np.cos(angle)/2
    if n:
        az=(A**n,n*A**(n-1)*B,n*(n-1)*A**(n-2)*B*B+n*A**(n-1)*C)
    else:az=(np.ones_like(t),np.zeros_like(t),np.zeros_like(t))
    return [rr[0]*az[0],rr[1]*az[0],rr[0]*az[1],rr[2]*az[0],rr[1]*az[1],rr[0]*az[2]]


PRODUCT=(((0,0,1),),((1,0,1),(0,1,1)),((2,0,1),(0,2,1)),
         ((3,0,1),(1,1,2),(0,3,1)),((4,0,1),(1,2,1),(2,1,1),(0,4,1)),((5,0,1),(2,2,2),(0,5,1)))


def specifications(receipt):
    # Keep the fully measured arcs and the fixed hard collars. Use rational
    # offsets in turns, so the outward point replay reads the same neighbors.
    rows=[]
    for band in receipt['radial_bands']:
        lo0,hi0=map(Q,band['radial_interval']);span=hi0-lo0
        focus=max(band['localized_real_kappa']['fixed_point_certificate'],key=lambda z:Q(z['tau2_kappa2'][0]))
        pc=Q(focus['label'][1])
        pad=max(4*span,Q(1,220))
        for h,d in ((span/2,Q(0)),(span,Q(0)),(2*span,Q(0)),(3*span,Q(0)),
                    (Q(0),Q(1,64)),(Q(0),Q(1,32)),(span,Q(1,128)),(span,-Q(1,128))):
            left=max(LEFT+h,lo0-pad);right=min(RIGHT-h,hi0+pad)
            a=max(left+(lo0-left)/2,lo0-span/3);b=min(right+(hi0-right)/2,hi0+span/3)
            if not left<a<b<right:continue
            for n in (0,12):
                rows.append((left,a,b,right,h,d,pc,n))
    return rows


class Bank:
    def __init__(self,physical):self.physical=physical;self.seen={}
    def get(self,t,p):
        t,p=np.broadcast_arrays(t,p);shape=t.shape
        pp=np.mod(p,2*np.pi);keys=list(zip(t.ravel(),pp.ravel(),strict=True))
        missing=list(dict.fromkeys(k for k in keys if k not in self.seen))
        for i in range(0,len(missing),160):
            batch=missing[i:i+160];tt,aa=np.array(batch).T;value=self.physical.field(tt,aa)
            if not np.isfinite(value).all():raise ArithmeticError('actual source contains a nonfinite jet')
            self.seen.update(zip(batch,value,strict=True))
        return np.asarray([self.seen[k] for k in keys]).reshape(*shape,6,3)


class Averages:
    def __init__(self,physical,sources):
        self.cap=physical;self.w=physical.w;self.bank=Bank(physical);self.sources=sources
        self.floats=[(*map(float,r[:-1]),r[-1]) for r in sources];self.q=np.zeros((3*len(sources),3))
    def with_q(self,q):
        v=copy(self);v.q=np.asarray(q).reshape(self.q.shape);return v
    def basis(self,t,p):
        t,p=np.broadcast_arrays(t,p);y=self.bank.get(t,p)
        out=np.zeros(t.shape+(6,len(self.q)))
        for j,rec in enumerate(self.floats):
            lo,a,b,hi,h,d,pc,n=rec;use=(t>lo)&(t<hi)
            if not use.any():continue
            tv,pv=t[use],p[use]
            hit=(self.bank.get(tv+h,pv+2*np.pi*d)+self.bank.get(tv-h,pv-2*np.pi*d))/2-y[use]
            w=window(tv,pv,rec)
            block=np.stack([sum(co*w[i][...,None]*hit[:,k] for i,k,co in terms) for terms in PRODUCT],axis=1)
            out[...,3*j:3*j+3][use]=block
        return out
    def field(self,t,p):
        y=self.bank.get(t,p)
        if not np.any(self.q):return y
        return y+self.basis(t,p)@self.q


def exact_step(x):
    if x<=0:return Q(0),Q(0),Q(0)
    if x>=1:return Q(1),Q(0),Q(0)
    return x**3*(10-15*x+6*x*x),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x)


class DirectedAverage:
    def __init__(self,parent,f):
        self.parent=parent;self.recs=f.sources
        self.weights=[[[Q.from_float(float(c)) for c in row] for row in v] for v in f.q.reshape(-1,3,3)]
    @lru_cache(maxsize=256)
    def true(self,t,p):return self.parent.directed(t,p%1)
    def directed(self,t,p):
        y=self.true(t,p);ans=[list(v) for v in y]
        for (lo,a,b,hi,h,d,pc,n),A in zip(self.recs,self.weights,strict=True):
            if not lo<t<hi or not any(any(row) for row in A):continue
            l=exact_step((t-lo)/(a-lo));r=exact_step((hi-t)/(hi-b))
            lt=l[1]/(a-lo);rt=-r[1]/(hi-b)
            R=[l[0]*r[0],lt*r[0]+l[0]*rt,l[2]*r[0]/(a-lo)**2+2*lt*rt+l[0]*r[2]/(hi-b)**2]
            if n:
                c,s=wave(p-pc,p-pc,1);u=(1+c)/2;up=-s/2;upp=-c/2
                def power(x,k):
                    a=interval(1)
                    for _ in range(k):a=a*x
                    return a
                W=[power(u,n),n*power(u,n-1)*up,n*(n-1)*power(u,n-2)*up.sq()+n*power(u,n-1)*upp]
            else:W=[interval(1),interval(0),interval(0)]
            w=[R[0]*W[0],R[1]*W[0],R[0]*W[1],R[2]*W[0],R[1]*W[1],R[0]*W[2]]
            vp=self.true(t+h,p+d);vm=self.true(t-h,p-d)
            z=[[(vp[i][k]+vm[i][k])/2-y[i][k] for k in range(3)] for i in range(6)]
            for i,terms in enumerate(PRODUCT):
                for coord in range(3):
                    ans[i][coord]+=sum((co*w[j]*z[k][l]*A[l][coord] for j,k,co in terms for l in range(3)),interval(0))
        return ans
