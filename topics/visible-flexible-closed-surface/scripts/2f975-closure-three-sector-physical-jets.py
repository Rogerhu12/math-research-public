"""Directed mixed co-rotating-azimuth and laboratory-phase jets for the three-sector field."""
import importlib.util
import math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

p=Path(__file__).with_name('2f975-closure-three-sector-active.py')
sp=importlib.util.spec_from_file_location('allphase',p);A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
S,I,F=A.S,A.I,A.rat
Z=I(0);O=I(1)


class Jet:
    def __init__(self,q):
        self.q=q
    def __add__(self,other):
        if isinstance(other,Jet):return Jet([x+y for x,y in zip(self.q,other.q)])
        return Jet([self.q[0]+other,*self.q[1:]])
    __radd__=__add__
    def __neg__(self):return Jet([-v for v in self.q])
    def __sub__(self,other):return self+(-other)
    def __rsub__(self,other):return -self+other
    def __mul__(self,other):
        if not isinstance(other,Jet):return Jet([q*other for q in self.q])
        a,ar,au,arr,aru,auu=self.q;b,br,bu,brr,bru,buu=other.q
        return Jet([a*b,ar*b+a*br,au*b+a*bu,arr*b+2*ar*br+a*brr,aru*b+ar*bu+au*br+a*bru,auu*b+2*au*bu+a*buu])
    __rmul__=__mul__
    def compose(self,val,first,second):
        _,r,u,rr,ru,uu=self.q
        return Jet([val,first*r,first*u,first*rr+second*r.square(),first*ru+second*r*u,first*uu+second*u.square()])
    def sqrt(self):
        val=self.q[0].sqrt()
        return self.compose(val,O/(2*val),-O/(4*S.powi(val,3)))
    def step(self,l,h):
        size=F(h-l);a=(self.q[0]-F(l))/size
        t=I(np.clip(a.l,0.,1.),np.clip(a.h,0.,1.))
        def val(x):return S.powi(x,3)*(10-15*x+6*x.square())
        yl=val(I(t.l)).l;yh=val(I(t.h)).h
        y=I(np.where(a.h<=0,0.,np.where(a.l>=1,1.,np.maximum(0,yl))),
            np.where(a.h<=0,0.,np.where(a.l>=1,1.,np.minimum(1,yh))))
        active=I(np.asarray((a.h>0)&(a.l<1),dtype=float));v=t*(1-t)
        return self.compose(y,30*v.square()/size*active,60*v*(1-2*t)/size.square()*active)


def bump_primitive(t,k,theta):
    # Each coefficient is enclosed from its exact rational value.
    z2=theta.square();a=Z;b=Z
    for j in range(9,0,-1):a=(a+F(Q((-1)**j,math.factorial(2*j)*(6*j+1))))*z2
    for j in range(9,-1,-1):b=b*z2+F(Q((-1)**j,math.factorial(2*j+1)*(6*j+4)))
    return t*a,t*theta*b


def add_time_axis(x):
    return I(np.asarray(x.l)[...,None],np.asarray(x.h)[...,None])


def world_warp(jets,angular,tleft,tright):
    x,y,z=[Jet([add_time_axis(v[a]) for v in jets]) for a in range(3)]
    ct,st=[add_time_axis(v) for v in angular[2:]]
    l=np.array([float(q) for q in tleft]);h=np.array([float(q) for q in tright])
    # This interface only accepts exactly binary64-representable rational
    # multiples of the phase interval pi/3.
    if any(Q(float(v))!=q for v,q in zip(l,tleft)) or any(Q(float(v))!=q for v,q in zip(h,tright)):raise ValueError('nondyadic phase')
    L=I(l[None,None,:])*S.D.PI/3;H=I(h[None,None,:])*S.D.PI/3
    ch=I(S.D.small_trig(H,True).l,S.D.small_trig(L,True).h);sh=I(S.D.small_trig(L).l,S.D.small_trig(H).h)
    cw=ct*ch-st*sh;sw=st*ch+ct*sh
    e0=(cw,-sw)
    a=F(Q(-1,2));b=I(3).sqrt()/2
    es=[e0,(a*cw+b*sw,b*cw-a*sw),(a*cw-b*sw,-b*cw-a*sw)]
    r=(x*x+y*y).sqrt();radial=1-r.step(Q(11,10),Q(13,10))
    out=[x,y,z];height=F(S.c*S.fz)+I(-1e-13,1e-13)
    tiny=I(-1e-35,1e-35)
    for sign in [1,-1]:
        d=z-sign*height
        gate=radial*d.step(Q(-4,25),Q(-2,25))*(1-d.step(Q(2,25),Q(4,25)))
        if np.max(gate.q[0].h)<1e-30: # Constant gates may contain minuscule outward roundoff.
            if np.all(d.q[0].l>F(Q(4,25)).h) or np.all(d.q[0].h<-F(Q(4,25)).h) or np.all(r.q[0].l>F(Q(13,10)).h):continue
        k=F(sign*Q(float(.004)))
        for c,s in es:
            coordinate=x*c+y*s-F(Q(51,100));t=A.bounded(coordinate.q[0])
            if np.all(coordinate.q[0].h<=0):continue
            theta=k*S.powi(t,3);first=3*k*t.square();second=6*k*t
            angle=coordinate.compose(theta,first,second)
            sine=S.D.small_trig(theta);cosine=S.D.small_trig(theta,True)
            cm1=-2*S.D.small_trig(theta/2).square()
            sn=angle.compose(sine,cosine,-sine);cm=angle.compose(cm1,-sine,-cosine)
            aa,bb=bump_primitive(t,k,theta)
            # Pad first and second derivatives to cover both the literal
            # truncated primitives and the ideal integral representation.
            if np.max(A.mag(theta).h)>.02:raise ValueError('Taylor radius')
            dx=coordinate.compose(aa,cm1+tiny,-sine*first+tiny)-d*sn
            dz=coordinate.compose(bb,sine+tiny,cosine*first+tiny)+d*cm
            wx=gate*dx
            out=[out[0]+wx*c,out[1]+wx*s,out[2]+gate*dz]
    return [[out[a].q[k] for a in range(3)] for k in range(6)]


def gates(jets,side,R):
    x,v,u,A0,M,D=jets;n=S.cross(u,v);norm=S.norm2(n).sqrt()
    n=[(-1 if side else 1)*a/norm for a in n]
    ke=O/R;E=S.norm2(v);G=S.norm2(u);f=S.dot(v,u)
    a,b,d=[S.dot(n,j) for j in (A0,M,D)]
    vals=[]
    for sign in [-1,1]:
        aa=ke*E+sign*a;dd=ke*G+sign*d;bb=ke*f+sign*b
        vals.extend([aa.l,(aa*dd-bb.square()).l])
    rho=S.norm2(x[:2]).sqrt();ax=F(S.axis)
    support=S.dot(x,n)-ax*S.dot(x[:2],n[:2])/rho
    ordering=ax*(x[0]*n[1]-x[1]*n[0]).square()/S.powi(rho-R,3)
    return [np.minimum.reduce(vals),support.l-R.h-1e-10,2-ordering.h,rho.l-R.h-1e-10,x[0].l-.8625000001]
