"""Directed coefficients of s_e^(-2/3) in the R516 physical optical potential."""
import argparse
import json
from pathlib import Path

import numpy as np

from r508_material_scalar import Ball, Scalar, EPS, dot_matrix, root_table
from root_density_derivatives import derivs, polynomial, traced


def cube_power_negative(a):
    from fractions import Fraction
    lo, hi = a.hull()
    A = Fraction.from_float(float(np.nextafter(lo,-np.inf)))
    B = Fraction.from_float(float(np.nextafter(hi,np.inf)))
    if A <= 0: raise ArithmeticError("nonpositive optical scale")
    def root_floor(v):
        low, high = 0, 1 << 70
        def under(k):
            return k**3*v.numerator**4 < (1 << 210)*v.denominator**4
        while under(high): high *= 2
        while high-low > 1:
            mid = (low+high)//2
            if under(mid): low = mid
            else: high = mid
        return low
    return decimal_box([root_floor(B)/(1 << 70), (1+root_floor(A))/(1 << 70)])


# Six raw partial derivatives in tau and physical theta.
class Jet:
    def __init__(self, value, t=0., a=0., tt=0., ta=0., aa=0.):
        self.v,self.t,self.a,self.tt,self.ta,self.aa=[x if isinstance(x,Ball) else Ball(x) for x in (value,t,a,tt,ta,aa)]
    def __add__(x,y):
        if not isinstance(y,Jet):y=Jet(y)
        return Jet(*(getattr(x,k)+getattr(y,k) for k in ('v','t','a','tt','ta','aa')))
    def __neg__(x):return Jet(*(-getattr(x,k) for k in ('v','t','a','tt','ta','aa')))
    def __sub__(x,y):return x+(-y)
    def __mul__(x,y):
        if not isinstance(y,Jet):y=Jet(y)
        return Jet(x.v*y.v,x.t*y.v+x.v*y.t,x.a*y.v+x.v*y.a,
                   x.tt*y.v+2*x.t*y.t+x.v*y.tt,
                   x.ta*y.v+x.t*y.a+x.a*y.t+x.v*y.ta,
                   x.aa*y.v+2*x.a*y.a+x.v*y.aa)
    def __truediv__(x,y):
        if not isinstance(y,Jet):y=Jet(y)
        iv=y.v.recip()
        it=-y.t*iv*iv;ia=-y.a*iv*iv
        return x*Jet(iv,it,ia,-iv*(y.tt*iv+2*y.t*it),
                     -iv*(y.ta*iv+y.t*ia+y.a*it),-iv*(y.aa*iv+2*y.a*ia))


def log_along(z,c):
    first=(z.t+c.v*z.a)/z.v
    second=(z.tt+2*c.v*z.ta+c.v*c.v*z.aa+(c.t+c.v*c.a)*z.a)/z.v-first*first
    return first,second


def decimal_box(pair):
    return Ball.endpoints(np.nextafter(float(pair[0]),-np.inf),np.nextafter(float(pair[1]),np.inf))


def q160(pair):
    return decimal_box([int(x)/2**160 for x in pair])


def side_coeff(Z,turn,means,side,cs,sn,N):
    rt=q160([turn['lowerQ160'],turn['upperQ160']]); pol=turn['kTaylor1Through6Q160']
    k1,k2,k3=[q160(p) for p in pol[:3]];eps=1-2*side
    kap=-eps*k1; lkap=-k2/kap; llkap=-2*eps*k3/kap-lkap*lkap
    u=q160(turn['uIntervalQ160']);w=decimal_box(means['physicalW'])
    q0=q160(means['q0Integer'])*decimal_box((1-4e-8,1+4e-8))
    hp=decimal_box([.65643044,1.22927531] if not side else [.88092939,1.10505216])
    warp=cube_power_negative(2*kap.sqrt()*hp/(3*q0))
    V,P=traced(Z,rt,side)
    i=int(np.searchsorted(Z.times,rt.c))-1
    v0,p0,dt,coeff=Z.data(i)
    frac=(rt-Z.times[i])/dt; Q=polynomial(coeff,frac)
    Qp=polynomial([k*a for k,a in enumerate(coeff) if k],frac)/dt
    fields=[derivs(z,j) for z,j in [(V,4),(P,3),(Q,2),(Qp,1)]]
    prices={k:[np.inf,-np.inf] for k in ('d1','p02numerator','Unumerator','Uleading','p02')}
    for left in range(0,N,128):
        ij=np.arange(left,min(N,left+128)); tab=[]
        for fr in fields:
            row=[]
            for j,f in enumerate(fr):
                n=np.arange(len(f.c));idx=(n[:,None]*ij)%N;tr=sn if j%2 else cs
                value=dot_matrix(f,Ball(tr.c[idx],tr.r[idx]))
                dr=(Ball(f.mag())*Ball(n)).sum()*(3.141592653589794/N)
                row.append(Ball(value.c,(value.r+dr.mag())*(1+EPS)))
            tab.append(row)
        def build(t,x):
            return Jet(tab[t][x],tab[t+1][x],tab[t][x+1],tab[t+2][x],tab[t+1][x+1],tab[t][x+2])
        v=build(0,0)+Jet(Ball(0.,8.95940e-11));p=build(1,0);va=build(0,1);vaa=build(0,2);pa=build(1,1)
        uj=Jet(u,0.,0.,-k1);wj=Jet(w,u*w,0.,u*u*w);w2=wj*wj
        W=v*2-(p*p+va*va)/w2;C=(vaa+uj*p)/w2-1;M=(pa-uj*va)/w2;c=-M/C
        wc,wcc=log_along(W,c);cc,ccc=log_along(C,c)
        logQtu=u+cc-wc/2;logQttu=ccc-wcc/2
        logbt=lkap/2-eps*(logQtu+c.a)
        logbtt=llkap/2-logQttu-(c.ta+c.v*c.aa)
        # l,m are coefficients in s_e/(t^(3/2) A0).
        l=3*logbt/5;m=3*(logbtt+logbt*logbt)/14
        c1=lkap/4-eps*(u+wc)/2; c2=llkap/4-wcc/2
        d1=c1-l/6; d2=c2/2-(m-l*l/2)/6
        curved=d2-2*l*d1/3
        q=-w*C.v/W.v.sqrt()
        f=Ball(0.,1.88501e-9)
        en=(-8*curved-4*d1*d1)/9+4*w*w*w*f/(3*q*W.v*W.v.sqrt())
        for key,price in [('d1',d1),('p02numerator',curved),('Unumerator',en),('Uleading',warp*en),('p02',warp*curved)]:
            a,b=price.hull()
            prices[key][0]=min(prices[key][0],float(np.nextafter(np.min(a),-np.inf)))
            prices[key][1]=max(prices[key][1],float(np.nextafter(np.max(b),np.inf)))
    return prices


def main():
    p=argparse.ArgumentParser()
    p.add_argument('directory',type=Path);p.add_argument('turns',type=Path);p.add_argument('means',type=Path)
    p.add_argument('--cells',type=int,default=8192);args=p.parse_args()
    turns=json.loads(args.turns.read_text())['roots']
    means=json.loads(args.means.read_text())['result']['bounds']
    Z=Scalar(args.directory/'meta.json',args.directory/'jets.bin')
    cs,sn=root_table(args.cells)
    print(json.dumps({'physicalState':'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
                      'cells':args.cells,'absLockedC':8.9594e-11,
                      'bounds':[side_coeff(Z,turns[i],means[i],i,cs,sn,args.cells) for i in range(2)]},indent=2))
if __name__=='__main__':main()
