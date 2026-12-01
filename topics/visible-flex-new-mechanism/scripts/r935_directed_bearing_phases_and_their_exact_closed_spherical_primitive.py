"""Interval Fourier coefficients of the free bearing phases, their mean correction and the spatial pose."""
from fractions import Fraction as Q
from functools import lru_cache
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import T2,Box,DEN,ZERO,ONE
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,basis,combine,box,I
from r935_enclose_the_actual_nonlinear_bearing_endpoints_and_two_handed_witnesses import bq
from r935_directed_fourier_positions_and_complete_diameter_of_the_spinning_latitudes import (
    Body,deriv,powj,jpoly,trigj,accumulate,crossed)
from r935_bound_the_whole_turned_and_translated_quartic_and_its_two_material_legs import PosedBody


def bounded(v,a,b=None):
    lo=max(v.x.a,(a*DEN).__ceil__());hi=v.x.b if b is None else min(v.x.b,(b*DEN).__floor__())
    if lo>hi:raise ArithmeticError('inconsistent directed scalar range')
    return T2(Box.bounds(Q(lo,DEN),Q(hi,DEN)),v.d,v.dd)


def pospart(x):
    return Box.bounds(Q(max(0,x.a),DEN),Q(max(0,x.b),DEN))


def cap(x):
    return Box.bounds(Q(max(0,min(DEN,x.a)),DEN),Q(max(0,min(DEN,x.b)),DEN))


def gate(x):
    t=(64*x-1)/3;v=cap(t.x);w=ONE-v
    value=v*v*v*v*(35-84*v+70*v*v-20*v*v*v)
    slope=140*v*v*v*w*w*w;curve=420*v*v*w*w*(1-2*v)
    return T2(value.meet(Box.bounds(0,1)),slope*t.d,curve*t.d*t.d+slope*t.dd)


def floor(x):
    t=1-64*x;v=pospart(t.x)
    return T2(v*v*v*v,4*v*v*v*t.d,12*v*v*t.d*t.d+4*v*v*v*t.dd)/64


def shifted(T,k,axis,phase):
    if phase is None:return crossed(T,k,axis)
    c,s=trigj(phase);out={}
    for (i,h),(x,y) in T.items():
        for u in (1,axis):
            if i==u:continue
            d=3-u-i;sign=1 if (i-u)%3==1 else -1
            for sg in (-1,1):
                re,im=(c,sg*s) if u==1 else (s,-sg*c)
                accumulate(out,(d,h+sg*k),(re*x-im*y)*Q(sign,2),(im*x+re*y)*Q(sign,2))
    return out


def rotate(T,k,ax,c,s,phase):
    H=shifted(T,k,ax,phase);K=shifted(H,k,ax,phase)
    for key,(v,w) in H.items():accumulate(T,key,s*v,s*w)
    for key,(v,w) in K.items():accumulate(T,key,(1-c)*v,(1-c)*w)


class Closed(Body):
    def __init__(self,model,stages,d,ph,power,phstart):
        size=1+(len(stages)+1)*(d+1)
        super().__init__(model,stages,d,[v[:size] for v in power])
        co=[sum(F(v[j]) for v in power) for j in range(phstart,len(power[0]))]
        L=basis(ph+1,'L');self.phase=[combine(co[j*(ph+1):(j+1)*(ph+1)],L) for j in range(len(stages))]

    @lru_cache(maxsize=240)
    def coefficients(self,l,r):
        z0=I(l,r);s0=(1-z0.sq()).sqrt();zr=bq(z0);sr=bq(s0)
        z=T2(zr,-sr,-zr);s=T2(sr,zr,-sr);S=powj(s,2)
        R=(self.b+(1-self.b)*powj(z,2)).sqrt();rho=self.ell*s*R
        A=jpoly(self.A,z,l,r);Ap=jpoly(self.Ap,z,l,r);m=self.m
        C=(m*(m+1)*z*R*A-S*(R*Ap+(m*m-1)*(1-self.b)*z*A/R))/(m*m)
        Z=T2(ZERO);T={(1,0):(T2(ONE),Z)};charge=Z;layers=[]
        for i,((k0,axis),co,dc) in enumerate(zip(self.stages,self.controls,self.phase)):
            k=k0*m;ax=2 if axis=='z' else 0;v=jpoly(co,z,l,r)
            if i==0:v+=self.h*Q(m*m-1,m)*A/(self.ell*R)
            if i==1:v-=self.h*m*C/R
            a=powj(s,k if ax==2 else k-1)*v;c,si=trigj(a);d=jpoly(dc,z,l,r)
            charge+=bounded(2*(1-c)*d*d,Q(0));layers.append((k,ax,c,si,d))
            rotate(T,k,ax,c,si,None)
        a0=bounded(T[1,0][0],Q(-1),Q(1));x=bounded(a0*a0,Q(0),Q(1))
        if any(any(v for v in dc) for dc in self.phase):
            denom=bounded(x+len(layers)*charge+Q(1,65536),Q(1,65536))
            f=gate(x)*x/denom
            T={(1,0):(T2(ONE),Z)}
            for k,ax,c,si,d in layers:rotate(T,k,ax,c,si,f*d)
            a=bounded(T[1,0][0],Q(-1),Q(1));b=bounded(T.get((2,0),(Z,Z))[0],Q(-1),Q(1))
            u=bounded(a0*a+floor(x),Q(1,1024));v=a0*b
            h=bounded(u*u+v*v,Q(1,1024**2)).sqrt();c=bounded(u/h,Q(-1),Q(1));si=bounded(v/h,Q(-1),Q(1))
            freqs=set(k for i,k in T if i!=0)
            for k in freqs:
                a=T.get((1,k),(Z,Z));b=T.get((2,k),(Z,Z))
                T[1,k]=(c*a[0]+si*b[0],c*a[1]+si*b[1])
                T[2,k]=(c*b[0]-si*a[0],c*b[1]-si*a[1])
        Out={}
        def add_real(axis,k,re,im):
            h=abs(k)
            for i,x in ((0,re),(1,-im if k>0 else im)):
                if h==0 and i==1:continue
                key=(axis,h,i);Out[key]=Out.get(key,Z)+x
        for (axis,k),(re,im) in T.items():
            if axis==2:
                if k:add_real(2,k,rho*im/k,-rho*re/k)
            else:
                f=k+1
                if f==0:continue
                if axis==1:re,im=-im,re
                x=rho*im/f;y=-rho*re/f
                add_real(0,f,x,y);add_real(1,f,y,-x)
        Out[2,0,0]=z+jpoly(self.mean,z,l,r)
        return [(axis,k,t,box(Q(v.x.a,DEN),Q(v.x.b,DEN)),Q(v.dd.mag(),DEN)) for (axis,k,t),v in Out.items()]



class BearingPosed(PosedBody):
    def __init__(self,model,stages,d,rad,ph,power):
        off=1+(len(stages)+1)*(d+1)+6*rad
        super().__init__(model,stages,d,rad,[v[:off] for v in power])
        self.raw=Closed(model,stages,d,ph,power,off)
