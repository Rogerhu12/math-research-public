"""Directed fixed-latitude tests using the R435 meridian interval and D3 sector."""
import argparse
import hashlib
import importlib
import json
import math
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

import numpy as np

R=importlib.import_module('3f95_strong_waist_rich_revolution_sector_gram')
C,T,S,I=R.C,R.T,R.S,R.I


class LocalSpans:
    """Evaluate exactly the same quintic Bernstein transform on the spans queried."""
    def __init__(self,path,arc):
        R.threefold(path)
        with np.load(path,allow_pickle=False) as z:
            self.ks=z['ks'];self.n=int(z['spans'])
            self.mult=int(z['equator_multiplicity']) if 'equator_multiplicity' in z else 1
            self.sha=hashlib.sha256(z['c'].tobytes()).hexdigest()
            if z['eps']!=.0025 or not float(S.F.lo)<z['roots'][0]<float(S.F.hi) or z['roots'][1]!=.2:raise ValueError('different meridian')
            self.raw=np.pad(z['c'].reshape(self.n+self.mult-2,1+2*len(self.ks),3),((3,3),(0,0),(0,0)))
        self.arc=arc;self.bez=self
        self.inv=T.inv_q([[math.comb(5,i)*Q(j,5)**i*(1-Q(j,5))**(5-i) for i in range(6)] for j in range(6)])
    @lru_cache(maxsize=None)
    def __getitem__(self,j):
        W=T.six_weights(j,self.inv,self.n,self.mult)
        left=j+(self.mult-1 if 2*j>=self.n else 0)
        b=T.stack([sum(T.rat(w)*I(z) for w,z in zip(row,self.raw[left:left+6],strict=True)) for row in W])
        d=(b[1:]-b[:-1])*(5*self.n)
        e=(d[1:]-d[:-1])*(4*self.n)
        f=(e[1:]-e[:-1])*(3*self.n)
        return [b,d,e],[T.floorv(d),T.floorv(e),T.floorv(f)]
    cell=T.Coeff.cell
    params=T.Coeff.params


def jets(co,v,n,top):
    sub=[(v,v)]
    ph=C.parts(None,sub,top,True,False)
    r,rv,rvv,z,zv,zvv,b,bv,bvv,d,dv,dvv=ph;eps=C.rat(S.eps)
    cn,sn=R.trig(n,3,True),R.trig(n,3,False)
    base=[(r-3*eps*b*cn,eps*b*sn,z+eps*d*cn),(rv-3*eps*bv*cn,eps*bv*sn,zv+eps*dv*cn),
          (8*eps*b*sn,r,-3*eps*d*sn),(rvv-3*eps*bvv*cn,eps*bvv*sn,zvv+eps*dvv*cn),
          (8*eps*bv*sn,rv,-3*eps*dv*sn),(24*eps*b*cn-r,8*eps*b*sn,-9*eps*d*cn)]
    extra=T.jets(co.params(sub,ph,top,True),R.table(n,co.ks))
    return [tuple(x+y for x,y in zip(a,b)) for a,b in zip(base,extra)]


def bound(x):
    return [float(np.min(x.l)),float(np.max(x.h))]


def angular_range(z,deg,n):
    # At an extremum the first derivative vanishes. Bernstein's second
    # derivative estimate and the nearest angular node enclose both signs.
    a,b=bound(z);eta=(S.D.PI*deg/n).square()/2
    if eta.h>=1:raise ValueError('insufficient full-angle count')
    radius=(I(max(abs(a),abs(b)))*eta/(1-eta)).h
    return [float(S.D.down(a-radius)),float(S.D.up(b+radius))]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('field',type=Path);p.add_argument('reference',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--v',type=Q,default=Q(3,10))
    p.add_argument('--arc',type=int,default=2048);p.add_argument('--n',type=int,default=1536)
    a=p.parse_args()
    if hashlib.sha256(a.reference.read_bytes()).hexdigest()!='275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5':raise ValueError('not fixed 53d')
    if a.n%6 or a.n<=2*97 or not 0<a.v<1:raise ValueError('angular count/latitude')
    ar=T.Arc(a.arc);c=LocalSpans(a.field,ar);ref=LocalSpans(a.reference,ar)
    records=[];m=int(max(4,len(c.ks)))
    for top in (False,True):
        _,V,U,A,B,D=jets(ref,a.v,384,top)
        avg=R.even_mean
        E=avg(S.dot(V,V));G=avg(S.dot(U,U))
        Ev=2*avg(S.dot(V,A));Gv=2*avg(S.dot(U,B));Gvv=2*avg(S.dot(B,B)-S.dot(A,D))
        K=(Ev*Gv/E+Gv.square()/G-2*Gvv)/(4*E*G)
        _,V,U,A,B,D=jets(c,a.v,a.n,top)
        # Grid uses -(X_x cross X_u), with decreasing physical flat radius x
        # on j=1 and increasing radius x on j=4. The squared v factor cannot
        # affect the sign of the meridian entry. det is orientation independent.
        normal=tuple((1 if top else -1)*x for x in S.cross(V,U))
        l,h,b=[S.dot(normal,w) for w in (A,D,B)]
        det=l*h-b.square()
        N=a.n//6
        opposite=None
        for i in range(N+1):
            k=N-i
            if l.h[0,i]<0<l.l[0,k] or l.h[0,k]<0<l.l[0,i]:
                # Maximize the lower endpoint sign margins, not just one node.
                score=min(max(l.l[0,i],-l.h[0,i]),max(l.l[0,k],-l.h[0,k]))
                if opposite is None or score>opposite[0]:opposite=(float(score),i,k)
        opp=None
        if opposite is not None:
            _,i,k=opposite
            opp=dict(theta_over_2pi=str(Q(i,a.n)),terminal_reflected_theta_over_2pi=str(Q(k,a.n)),
                     initial_l=bound(l[0,i]),terminal_l=bound(l[0,k]),initial_det=bound(det[0,i]),terminal_det=bound(det[0,k]))
        rec=dict(chart=1 if top else 4,K=bound(K),v=str(a.v),opposite=opp,
                 hull_l=angular_range(l,3*m,a.n),hull_det=angular_range(det,6*m,a.n))
        records.append(rec)
    out=dict(field=c.sha,archive=hashlib.sha256(a.field.read_bytes()).hexdigest(),reference=ref.sha,
             full_angles=a.n,arc=a.arc,records=records)
    a.out.write_text(json.dumps(out));print(json.dumps(out),flush=True)

if __name__=='__main__':main()
