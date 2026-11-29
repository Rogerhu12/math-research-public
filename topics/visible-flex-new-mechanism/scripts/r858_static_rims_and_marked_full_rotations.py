"""Continuous static meridians and every relative azimuth, including all three fixed marks."""
from fractions import Fraction as Q
from functools import lru_cache

from r857_complete_finite_shoulder_position_bounds import R,rng,rational,root,square
from r858_continuous_ordered_normal_ball_blocks import bounds,columns,cross,hull,interval,norm2
from r858_full_depth_trial_jets import PI,lit,log_range,sine_cosine
from r858_actual_canonical_world_jet_boxes import angles


def positive(x):
    return R(max(0.,float(x.lo)),max(0.,float(x.hi)))


def atan_point(q):
    if q==0:return rng(0.)
    if q<0:return -atan_point(-q)
    p=rational(q)
    u=p/(1+root(1+square(p)))
    s=rng(0.);v=u
    for j in range(29):
        s=s+(-1)**j*v*rational(Q(1,2*j+1))
        v=v*square(u)
    e=2*v*rational(Q(1,59))
    return 2*s+R(-e.hi,e.hi)


def asin_point(q):
    if q<=-1:return -interval(*PI)*.5
    if q>=1:return interval(*PI)*.5
    if q<0:return -asin_point(-q)
    if q==0:return rng(0.)
    t=root(rational((1-q)/(1+q)))
    a=R(atan_point(lit(t.lo)).lo,atan_point(lit(t.hi)).hi)
    return interval(*PI)*.5-2*a


def quarter(x):
    sn,cs=sine_cosine(x)
    s=positive(sn);c=positive(cs)
    d=s-c
    u=R(asin_point(max(Q(-1),lit(d.lo))).lo,asin_point(min(Q(1),lit(d.hi))).hi)+interval(*PI)*.5
    v=s+c;v=R(max(1.,float(v.lo)),max(1.,float(v.hi)))
    z=log_range(v+root(positive(square(v)-1)))
    return s,c,(u+z)*.5,(u-z)*.5


class Stationary:
    def __init__(self,world,quadrature=64):
        self.world=world;self.kind=world.tail.kind;self.quadrature=quadrature
        self.top=rational(world.tail.ZTOP);self.a=rng(.070);self.c=rng(.003)
        self.R=rng(float(world.tail.RB)+.001)
        self.pi=interval(*PI);self.arm=self.a+self.c*self.pi*.5
        self.bottom=rng(-.81) if self.kind=='R855' else self.top-2*self.a-self.c*self.primitive(Q(1))
        self.marks=((.11,.02,.020),(-.15,.06,.024),(.04,-.19,.028))

    @lru_cache(None)
    def primitive(self,t):
        def calculate():
            out=rng(0.)
            for j in range(self.quadrature):
                a=t*j/self.quadrature;b=t*(j+1)/self.quadrature
                si,_=sine_cosine(interval(a,b)*self.pi)
                out=out+rational(b-a)*self.pi*root(positive(si))
            return bounds(out)
        x=self.world.book.unit('R858_true_static_half_meridian_integral',
             [self.world.id,self.quadrature,str(t)],calculate)
        return R(*x)

    @lru_cache(None)
    def circle(self,name,l,r):
        p=interval(l,r)
        if name=='wall':
            radius=self.R+self.arm
            z=(1-p)*(self.top-self.arm)+p*(self.bottom+self.arm)
            return radius,z,rng(1.),rng(0.)
        if name=='rim':
            s,c=sine_cosine(p*self.pi)
            z=self.top-self.a*(1-c)-self.c*R(self.primitive(l).lo,self.primitive(r).hi)
            return self.R+self.a*s+2*self.c*root(positive(s)),z,s,c
        if name not in ('upper','lower'):raise ValueError('unknown static curve')
        s,c,i,j=quarter(p*self.pi*.5)
        height=self.a*(1-c)+self.c*j
        return self.R+self.a*s+self.c*i,(self.top-height if name=='upper' else self.bottom+height),s,(c if name=='upper' else -c)

    def mark(self,k,l,r,q0,q1):
        a,b,radius=self.marks[k]
        cs,ss=angles(q0,q1,1)
        p=interval(l,r)
        x=a+radius*p*cs[1];y=b+radius*p*ss[1]
        w=positive(1-square(p));sq=root(w)
        h=.000025*square(w)*sq
        # Bottom height is bottom-h, outward normal (-h_x,-h_y,-1).
        fac=(5*rng(.000025))*w*sq*p/rng(radius)
        nx,ny=fac*cs[1],fac*ss[1]
        length=root(1+square(nx)+square(ny))
        return (x,y,self.bottom-h),(nx/length,ny/length,-rng(1.)/length)


def normal_data(world):
    p,j,k,*rest=columns(world)
    c=cross(j,k);v=root(norm2(c))
    if v.lo<=0:return None
    return p,tuple(x/v for x in c)


def ring_test(data,ring,tau):
    p,n=data;r,z,nr,nz=ring;rad=root(norm2(p[:2]));slack=[]
    for e in (-1,1):
        X=tuple(x+e*tau*v for x,v in zip(p,n,strict=True))
        a=root(norm2(X[:2]))
        g=square(a-r)+square(X[2]-z)-square(tau)
        v=r+e*tau*nr
        absolute=root(square(v))
        h=square(rad-absolute)+square(p[2]-z-e*tau*nz)-square(tau)
        slack.extend((bounds(g),bounds(h)))
    gap=square(rad-r)+square(p[2]-z)
    return dict(passed=bool(gap.lo>0 and min(x[0] for x in slack)>=0),
                violation=bool(any(x[1]<0 for x in slack)),distance2=bounds(gap),ordered_signs=slack)


def mark_test(data,other,tau):
    p,n=data;x,m=other
    rp=root(norm2(p[:2]));rx=root(norm2(x[:2]))
    gap=square(rp-rx)+square(p[2]-x[2])
    if gap.lo>4*square(tau).hi:
        return dict(passed=True,method='all-phase separation',distance2=bounds(gap))
    slack=[]
    for e in (-1,1):
        a=tuple(z+e*tau*v for z,v in zip(p,n,strict=True))
        b=tuple(z+e*tau*v for z,v in zip(x,m,strict=True))
        g=square(root(norm2(a[:2]))-rx)+square(a[2]-x[2])-square(tau)
        h=square(rp-root(norm2(b[:2])))+square(p[2]-b[2])-square(tau)
        slack.extend((bounds(g),bounds(h)))
    return dict(passed=bool(gap.lo>0 and min(x[0] for x in slack)>=0),distance2=bounds(gap),
                all_relative_rotation_enclosure=True,ordered_signs=slack)
