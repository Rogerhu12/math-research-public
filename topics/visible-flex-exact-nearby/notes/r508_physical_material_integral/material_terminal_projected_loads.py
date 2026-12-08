"""Gaussian integration of the four cubic source rows after radial moment subtraction."""
import bisect
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,EPS
from material_terminal_load_budget import sources,field_local,radial_file,angular_rows
from material_terminal_moments import Bank

def gauss6():
    coeff=[Q(-5,16),0,Q(105,16),0,Q(-315,16),0,Q(231,16)]
    der=[(i+1)*x for i,x in enumerate(coeff[1:])]
    def value(P,x):
        out=Q(0)
        for a in P[::-1]:out=out*x+a
        return out
    nodes=[]
    for digits in ('238619186083196908','661209386466264513','932469514203152027'):
        l=Q(int(digits),10**18);r=l+Q(1,10**18)
        if value(coeff,l)*value(coeff,r)>=0:raise ValueError('uncertified quadrature node')
        # Bound the derivative on the isolating box using a uniform second-derivative bound.
        floor=abs(value(der,l))-(r-l)*sum(i*abs(x) for i,x in enumerate(der))
        if floor<=0:raise ArithmeticError('weight denominator')
        w=float(1/((1-r*r)*floor*floor))*(1+3e-15)
        for sign in (-1.,1.):
            nodes.append((Ball(sign*float((l+r)/2),2.5e-16),w))
    return nodes

QUAD=gauss6()

def index(starts,t):
    return max(0,min(len(starts)-1,bisect.bisect_right(starts,t)-1))

def horner(a,x):
    y=Ball(a[-1])
    for c in a[-2::-1]:y=y*x+c
    return y

def zeta(l,r,a,b,q):
    return (((Ball(l)-a)+(Ball(r)-b))+(Ball(r)-l)*q)/(Ball(b)-a)

def norm_upper(v,first=0):
    a=v.mag()
    w=np.full(a.shape[-1],2.)
    if first==0:w[0]=1.
    return np.sqrt((a*a)@w)*(1+1e-11)+1e-145

def interpolation(values):
    a,b,c,d=values
    # The following binary64 vectors are simply the four Bernstein
    # coefficients of a chosen test polynomial, with no fit hypothesis.
    return [a,(-5*a+18*b-9*c+2*d)/6,(2*a-9*b+18*c-5*d)/6,d]

def bernstein(c,q):
    t=(q+1)/2;s=1-t
    return (Ball(c[0])*s*s*s+Ball(c[1])*3*s*s*t+
            Ball(c[2])*3*s*t*t+Ball(c[3])*t*t*t)

class Metric:
    def __init__(self,B):
        self.B=B;self.starts=[B.starts,B.clock[:,0]];self.first=0
    def locate(self,t):return tuple(index(s,t) for s in self.starts)
    def right(self,key):return min(self.B.rows[key[0]][0][1],self.B.clock[key[1],1])
    def evaluate(self,key,l,r,q):
        i,k=key;h=self.B.rows[i][0];c=self.B.clock[k]
        y=zeta(l,r,h[0],h[1],q);z=zeta(l,r,c[0],c[1],q)
        rows=horner(self.B.data(i)[:,4:7,:355],y)
        g=horner(c[7:10],z);f=horner(c[3:6],z)
        return [(f*rows.at(0))/16,(g*rows.at(1)+f*rows.at(2))/16]
class Frozen:
    def __init__(self,b):self.b=b;self.first=b.first
    def locate(self,t):return index(self.b.starts,t)
    def right(self,key):return self.b.rows[key][1]
    def evaluate(self,key,l,r,q):
        a,b=self.b.rows[key][:2]
        return [horner(self.b.data(key),zeta(l,r,a,b,q))]

def prices(src,L,R):
    pts=[float(L+(R-L)*j/3) for j in range(4)]
    values=[[v.c.copy() for v in src.evaluate(src.locate(t),t,t,Ball(0.))] for t in pts]
    fitted=list(map(interpolation,zip(*values)))
    acc=np.zeros(len(fitted));l=L
    while l<R:
        key=src.locate(l);r=min(R,src.right(key))
        if r<=l:raise ValueError('empty common source cell')
        for q,w in QUAD:
            raw=src.evaluate(key,l,r,q);v=zeta(l,r,L,R,q)
            delta=np.array([norm_upper(x-bernstein(C,v),src.first) for x,C in zip(raw,fitted)])
            acc+=(r-l)*w*delta**2
        l=r
    return np.sqrt(acc)*(1+1e-9)+1e-144

def certified(B,local,rows,lo,hi):
    eta=Metric(B);ks=[Frozen(b) for b in B.borders]
    retained=np.zeros(2);old=np.zeros(2);weak=np.zeros(2)
    for l,r,*_ in rows[lo:hi]:
        # sources returns the signed-bank errors (F and frozen profile) and
        # the previous unprojected positive price, with the same field weights.
        aux,w,v,errors=sources(B,l,r,local,details=True)
        h=(r-l)*(1+1e-12);T=h/11;s=h**.5*(1+1e-12)
        fd,fv,kl,kh=errors
        ed,ev=prices(eta,l,r)
        kd=np.sqrt(sum(prices(f,l,r)[0]**2 for f in ks))
        improved=np.array([(ed+s*fd+T*(ev+s*fv))**2,(T*(kd+s*(kl+kh)))**2])
        retained+=np.minimum(v,improved*(1+1e-10));old+=v;weak+=w
    return {'from':lo,'to':hi,'projectedZeroSourceSquared':(retained*(1+1e-9)).tolist(),
            'constantZeroSourceSquared':(old*(1+1e-9)).tolist(),'directSquared':(weak*(1+1e-9)).tolist()}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    for k in ('clock','head','local','radial','out'):p.add_argument('--'+k,type=Path,required=True)
    for k in ('bank','low-border','high-border'):p.add_argument('--'+k,type=Path,action='append',required=True)
    p.add_argument('--part',type=int,choices=range(4),required=True);a=p.parse_args()
    if hashlib.sha256(a.clock.read_bytes()).hexdigest()!='f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d':raise ValueError('wrong clock')
    B=Bank(a.bank,a.clock,a.head,None,a.low_border,a.high_border);rows=radial_file(a.radial)
    result=certified(B,field_local(a.local),rows,len(rows)*a.part//4,len(rows)*(a.part+1)//4)
    a.out.write_text(json.dumps(result)+'\n');print(json.dumps(result),flush=True)

