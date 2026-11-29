"""Enclose the original R879 five-piece clock by retaining its common positive weight.

Each binary source constant is lifted as in the original material.  The controlled
length is the original R877 interval.  No change is made to the marking or metric.
"""
from bisect import bisect_right
from fractions import Fraction as Q
from math import comb
from r879_registered_full_arclength_material import (
    Material as BaseMaterial, CONE, DEN, EDGE, FIRST, I, LEFT, R0, SPEED, T, TC,
    U0, integral, raw, restrict, val)


def mix(a,b,x):
    # Positive rational weights, including exactly constant endpoint selections.
    if x==0:return a
    if x==1:return b
    return (1-x)*a+x*b


def split(p,x):
    if not Q(0)<=x<=Q(1):raise ValueError('outside a true material span')
    left=[p[0]];right=[p[-1]]
    while len(p)>1:
        p=[mix(a,b,x) for a,b in zip(p,p[1:])]
        left.append(p[0]);right.append(p[-1])
    return left,right[::-1]


def product(p,w):
    m,n=len(p)-1,len(w)-1
    return [sum((p[i]*Q(comb(m,i)*comb(n,k-i),comb(m+n,k))*w[k-i]
                 for i in range(max(0,k-n),min(m,k)+1)),val(0))
            for k in range(m+n+1)]


def average(p):
    return sum(p,val(0))/len(p)


def bound(p,l,r):
    if l==r:
        a,_=split(p,l);return a[-1]
    if l:
        _,p=split(p,l)
    if r<1:
        p,_=split(p,(r-l)/(1-l))
    return I(min(b.lo for b in p),max(b.hi for b in p))


class MeridianClock:
    def __init__(self,length):
        self.knots=[Q(0),EDGE,2*EDGE,TC-2*EDGE,TC-EDGE,TC]
        inner_speed=SPEED
        cut=Q(1,512);scale=Q.from_float(1.02)/Q.from_float(.22)
        rate=scale*cut/(1-TC);w=cut**4/2;wp=2*cut**3;wpp=6*cut**2
        n=val(1+w*w).sqrt();M=rate*n
        Mp=-(rate**2*w*wp/scale)/n
        Mpp=rate**3/scale**2*(val(wp**2)/(n*n.sq())+val(w*wpp)/n)
        fixed=[];free=[];mass=val(0);admitted=Q(0)
        weights=([1]*6,[1,1,1,0,0,0],[0]*6,[0,0,0,1,1,1],[1]*6)
        for j,(a,b) in enumerate(zip(self.knots,self.knots[1:])):
            h=b-a
            if j<2:
                fun=lambda t:val(inner_speed*(1+(T+inner_speed*t)**2))
                slope=val(2*inner_speed**2*(T+inner_speed*a))
            else:
                fun=lambda t:M+Mp*(t-TC)+Mpp*((t-TC)**2/2)
                slope=Mp+Mpp*(a-TC)
            p=[fun(a),fun(a)+slope*(h/2),fun(b)]
            w=weights[j]
            # Bernstein(control p) times Bernstein(control w) and degree-raised 1-w.
            fixed.append(product(p,w))
            free.append(product([val(1)]*3,[1-v for v in w]))
            mass+=h*average(fixed[-1])
            admitted+=h*Q(sum(1-v for v in w),len(w))
        if admitted!=TC-3*EDGE:raise ArithmeticError('wrong free clock integral')
        self.c=(length-mass)/admitted
        if self.c.lo<=0:raise ArithmeticError('unresolved shared R877 clock coefficient')
        self.controls=[];self.primitives=[];self.before=[val(0)]
        for j,(a,b) in enumerate(zip(self.knots,self.knots[1:])):
            p=[f+v*self.c for f,v in zip(fixed[j],free[j],strict=True)]
            if min(t.lo for t in p)<=0:
                raise ArithmeticError('unresolved genuine speed controls on span '+str(j))
            integ=[val(0)]
            for z in p:integ.append(integ[-1]+z/len(p))
            self.controls.append(p);self.primitives.append(integ)
            self.before.append(self.before[-1]+(b-a)*integ[-1])
        if self.before[-1].lo>length.lo or self.before[-1].hi<length.hi:
            raise ArithmeticError('endpoint integral lost the imposed R877 length')
        self.record=dict(shared_free_speed=self.c.pack(),full_original_length=length.pack(),
             computed_endpoint_integral=self.before[-1].pack(),positive_floor_by_span=[
                  str(min(t.lo for t in p)) for p in self.controls],common_denominator=str(DEN),
             speed_controls=[[t.pack() for t in p] for p in self.controls],
             primitive_controls=[[t.pack() for t in p] for p in self.primitives],
             prefix_integrals=[t.pack() for t in self.before])

    def arc(self,t):
        i=min(len(self.controls)-1,bisect_right(self.knots,t)-1)
        a,b=self.knots[i:i+2];x=(t-a)/(b-a)
        return self.before[i]+(b-a)*bound(self.primitives[i],x,x)

    def range(self,l,r):
        pieces=[bound(p,(max(a,l)-a)/(b-a),(min(b,r)-a)/(b-a))
                for a,b,p in zip(self.knots,self.knots[1:],self.controls)
                if max(a,l)<=min(b,r)]
        return I(min(x.lo for x in pieces),max(x.hi for x in pieces))


class Material(BaseMaterial):
    def __init__(self,design,paid_cells,right_cells,old_outer):
        self.terminal=design;self.outer=old_outer
        self.length=raw(design['new_central_length'])
        self.cut_radius=raw(design['outer_cut_radius_and_derivatives'][0])
        self.Rs,self.Us,self.As=map(raw,design['starting_radius_and_derivatives'])
        self.flat=raw(design['exactly_determined_flat_length'])
        self.speed=MeridianClock(self.length)
        self.knots=self.speed.knots
        self.cells=sorted(paid_cells)
        self.left_starts=[];self.first_bounds=[]
        r,u=val(R0),val(U0)
        for a,b,src in self.cells:
            if (self.left_starts and self.first_bounds[-1][1]!=a) or (not self.left_starts and a!=0):
                raise ValueError('missing paid interval of initial arc')
            self.left_starts.append(a)
            A=raw(src['actual_second_derivative'])
            if max(abs(u.lo),abs(u.hi))+(b-a)*max(abs(A.lo),abs(A.hi))>3*DEN:
                raise ValueError('initial radius Lipschitz range exceeds the stored observation bound')
            self.first_bounds.append((a,b,r,u,A))
            h=b-a;r+=u*h+A*h*h/2;u+=raw(src['slope_increment'])
        if self.first_bounds[-1][1]!=FIRST:raise ValueError('incomplete initial arc')
        self.right=[raw(z) for z in right_cells]
        if not self.right:raise ValueError('missing original right turn mass')
        self.suffix=[val(0)]*(len(self.right)+1)
        for i in reversed(range(len(self.right))):self.suffix[i]=self.suffix[i+1]+self.right[i]
        self.left_U=[self.Us,self.As*LEFT,3*(CONE-self.Us)-2*LEFT*self.As,
                     2*(self.Us-CONE)+LEFT*self.As]
        uv=restrict(self.left_U,Q(0),Q(1))
        if max(abs(uv.lo),abs(uv.hi))>3*DEN:raise ValueError('left-turn radius Lipschitz range unresolved')
        self.cone_R=self.Rs+LEFT*integral(self.left_U,Q(1))

    def arc(self,t):
        return self.length if t==TC else self.speed.arc(t)

    def central_speed(self,l,r):
        return self.speed.range(l,r)

    def bound(self,lo,hi):
        def enclose(a,b,depth):
            m,d=BaseMaterial.bound(self,a,b)
            if m.lo>0 and d.lo>0:return m,d
            if a==b or depth>=40:
                raise ArithmeticError('unresolved positive original material range '+str((a,b,m,d)))
            mid=(a+b)/2
            x,y=enclose(a,mid,depth+1),enclose(mid,b,depth+1)
            return [I(min(u.lo,v.lo),max(u.hi,v.hi)) for u,v in zip(x,y,strict=True)]
        # Split the physical join first; the old interpolation on the outer side
        # and the new Bernstein proof on the inner side enclose their actual traces.
        lo,hi=Q(lo),Q(hi)
        if lo<TC<hi:
            a=self.bound(lo,TC);b=self.bound(TC,hi)
            return [I(min(u.lo,v.lo),max(u.hi,v.hi)) for u,v in zip(a,b,strict=True)]
        return enclose(lo,hi,0)
