"""The real three-component R858 surface on the retained Fourier net and complete spatial vector."""
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np

from r857_complete_finite_shoulder_position_bounds import R,rng,rational,square
from r857_literal_shoulder_axis_and_bottom_pairs import restrict
from r858_shared_paid_Fourier_meridian_jets import difference,shared_mode,unpair
from r858_continuous_ordered_normal_ball_blocks import (add,constants,hull,interval,invroot,mul,
    polynomial,power,scale,smooth,sub)
from r858_full_depth_trial_jets import angular,linear_time,lit,spatial_field
from r858_outer_positive_material_graph import T0

T=Q(3,4)
A=lit(.60)
HERMITE=((1,0,0,-10,15,-6),(0,1,0,-6,8,-3),(0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)),
         (0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,Q(1,2),-1,Q(1,2)))


@lru_cache(None)
def angles(a,b,m):
    if a>b:raise ValueError('reversed angular chart width')
    i=a.numerator//a.denominator
    if b>i+1:
        c,d=angles(a,Q(i+1),m);e,f=angles(Q(i+1),b,m)
        return tuple(hull((u,v)) for u,v in zip(c,e)),tuple(hull((u,v)) for u,v in zip(d,f))
    z=(a+b)/2-i;w=b-a
    x=(1-z*z)/(1+z*z);y=2*z/(1+z*z)
    for _ in range(i%4):x,y=-y,x
    p,q=Q(1),Q(0);cs=[];ss=[]
    for k in range(m+1):
        wide=lambda v:interval(max(Q(-1),v-k*w),min(Q(1),v+k*w))
        cs.append(wide(p));ss.append(wide(q))
        p,q=p*x-q*y,p*y+q*x
    return tuple(cs),tuple(ss)


def sinjet(cs,ss,k):
    return ss[k],rng(0.),k*cs[k],rng(0.),rng(0.),-k*k*ss[k],rng(0.)


def scaleq(j,x):
    return scale(j,rational(x))


def direction(t,cs,ss):
    a=scaleq(t,1/lit(.025))
    g=add(constants(rational(T)),scaleq(mul(t,sub(constants(1.),smooth(a))),A))
    x=sub(mul(g,angular(cs,ss,1)),scaleq(mul(power(g,3),angular(cs,ss,3)),Q(1,3)))
    y=add(mul(g,sinjet(cs,ss,1)),scaleq(mul(power(g,3),sinjet(cs,ss,3)),Q(1,3)))
    den=add(mul(x,x),mul(y,y))
    # 0<=.60*t*(1-S)<=.0075 everywhere on the active shoulder.
    den=(R(max(float(den[0].lo),.35),den[0].hi),*den[1:])
    v=invroot(den)
    return mul(x,v),mul(y,v)


def hard_inner(cs,ss):
    c4=angular(cs,ss,4);c2=angular(cs,ss,2)
    f=add(constants(rational(T*T+T**6/9)),scaleq(c4,-2*T**4/3))
    iv=invroot(f);rho=mul(f,iv)
    dr=mul(add(constants(rational(T+T**5/3)),scaleq(c4,-4*T**3/3)),iv)
    ddr=mul(sub(add(constants(rational(1+5*T**4/3)),scaleq(c4,-4*T*T)),mul(dr,dr)),iv)
    return ((rho,scaleq(dr,A),scaleq(ddr,A*A)),
            (scaleq(c2,T*T),scaleq(c2,2*T*A),scaleq(c2,2*A*A)))


def core(t,cs,ss,cartesian=False):
    r=add(constants(rational(T)),scaleq(t,A))
    x=mul(r,angular(cs,ss,1));y=mul(r,sinjet(cs,ss,1))
    if cartesian:
        z=rng(0.);o=rng(1.)
        x=(x[0],o,z,z,z,z,z);y=(y[0],z,o,z,z,z,z)
    X=add(sub(x,scaleq(power(x,3),Q(1,3))),mul(x,power(y,2)))
    Y=add(sub(y,scaleq(power(y,3),Q(1,3))),mul(y,power(x,2)))
    return X,Y,sub(power(x,2),power(y,2))


class World:
    def __init__(self,net,degree,design_degree,q,tail,book,identity):
        self.net=net;self.degree=tuple(degree);self.design_degree=design_degree
        self.q=np.asarray(q);self.tail=tail;self.book=book;self.id=identity
        self.knots=[lit(x) for x in net['points']]
        self.n=len(net['sample_azimuths'])//2+1
        self.m=max(4,self.n-1,2*degree[1])
        self.angular=angles
        self.outer_chart_end=1+(lit(float(tail.RB)+.001)-tail.RB)/tail.B
        self.inner_chart_end=-T/A

    @lru_cache(None)
    def row(self,k,c,imag):
        return self.book.unit('R858_exact_shared_fourier_mode',[self.id,k,c,imag],
            lambda:shared_mode(self.net,k,c,imag))

    @lru_cache(None)
    def radial(self,i,a,b,k,c,imag,p):
        l=self.knots[i];h=self.knots[i+1]-l
        raw=self.row(k,c,imag)['coefficients'][i]
        coeff=difference([unpair(x) for x in raw],h,p)
        if a==b:
            from r857_literal_shoulder_axis_and_bottom_pairs import split
            v=split(coeff,(a-l)/h)[0][-1]
            return rational(v)
        z=restrict(coeff,(a-l)/h,(b-l)/h)
        return interval(min(z),max(z))

    def one(self,a,b,u,v,cartesian_core):
        t=linear_time(a,b);cs,ss=angles(u,v,self.m)
        if b<=0:return core(t,cs,ss,cartesian_core)
        if a>=1:
            if b>self.outer_chart_end:raise ValueError('leaves actual top flat annulus')
            rho=add(constants(rational(self.tail.RB)),scaleq(sub(t,constants(1.)),self.tail.B))
            nx,ny=direction(constants(1.),cs,ss)
            return mul(rho,nx),mul(rho,ny),constants(rational(self.tail.ZTOP))
        if not 0<=a<=b<=1:raise ValueError('unpartitioned seam')
        nx,ny=direction(t,cs,ss)
        if a>=T0:
            r,z=self.tail.field(a,b)
        else:
            if b>T0:raise ValueError('unpartitioned tail seam')
            idx=next((i for i,(l,h) in enumerate(zip(self.knots,self.knots[1:])) if l<=a<=b<=h),None)
            if idx is None:raise ValueError('unpartitioned real net cell')
            low=hard_inner(cs,ss);far=self.tail.field(T0,T0)
            w=[scaleq(polynomial(scaleq(t,1/T0),[rational(Q(x)) for x in p]),T0**(i%3))
               for i,p in enumerate(HERMITE)]
            out=[]
            for comp in range(2):
                base=constants(0.)
                datum=low[comp]+tuple(constants(far[comp][j]) for j in (0,1,3))
                for weight,data in zip(w,datum,strict=True):base=add(base,mul(weight,data))
                jet=[]
                for ap,bp in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1)):
                    val=rng(0.)
                    for k in range(self.n):
                        if k==0 and bp:continue
                        ar=self.radial(idx,a,b,k,comp,False,ap)
                        ai=self.radial(idx,a,b,k,comp,True,ap)
                        re,im=((cs[k],ss[k]),(-ss[k],cs[k]),(-cs[k],-ss[k]))[bp]
                        val=val+(1 if k==0 else 2)*k**bp*(ar*re-ai*im)
                    jet.append(val)
                out.append(add(base,tuple(jet)))
            r,z=out
        dr,dz=spatial_field(a,b,cs,ss,self.degree,self.q,self.design_degree)
        r=add(r,dr)
        return mul(r,nx),mul(r,ny),add(z,dz)

    def box(self,a,b,u,v,cartesian_core=False):
        """Enclose all six true jets on the rectangle, including a C² seam if requested."""
        if not self.inner_chart_end<=a<=b<=self.outer_chart_end:
            raise ValueError('outside the real material chart')
        if cartesian_core and b>0:raise ValueError('Cartesian central disk chart only')
        deep=1-(1-T0)/2**(self.degree[2]+3)
        knots=sorted(set([a,b]+[x for x in [0,1,T0,deep,lit(.025),lit(.63),lit(.74),lit(.78),
                         *self.knots] if a<x<b]))
        span=[(a,b)] if a==b else list(zip(knots,knots[1:]))
        pieces=[self.one(l,h,u,v,cartesian_core) for l,h in span]
        return tuple(tuple(hull([p[i][j] for p in pieces]) for j in range(7)) for i in range(3))
