"""Directed two-variable physical jets for the entire canonical R925 source, including the proper returning chart."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb,factorial
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,hull,interval,wave
from r912_displaced_circular_meridian_and_folded_sheet import DRIFT,FOLD,PREFIX

zero=interval(0);one=interval(1);T=Q(4,5);END=Q(41,50);D0=Q(33,40);eta=Q(1,10000);BEND=Q(1,2**23)
DELAY=Q(1,20);R=Q(21,200)


def union(xs):
    xs=tuple(xs)
    if not xs:raise ArithmeticError('no physical branch')
    return I(min(x.lo for x in xs),max(x.hi for x in xs))


def cut(x,a,b):
    lo=max(x.lo,a);hi=min(x.hi,b)
    return None if lo>hi else I(lo,hi)


def pointpoly(p,x):
    total=zero
    for a in reversed(p):total=total*x+a
    return total


def pointder(p):return [i*v for i,v in enumerate(p) if i]


def poscube(x):
    if x.lo<=0:raise ArithmeticError('nonpositive cube-root argument')
    def single(a):
        l=Q(0);h=max(Q(1),a)
        for _ in range(82):
            m=(l+h)/2
            if m**3<=a:l=m
            else:h=m
        return l,h
    return hull(single(x.lo)[0],single(x.hi)[1])


class Jet:
    def __init__(self,z):
        self.d=tuple(z)

    def __add__(self,other):return Jet([a+b for a,b in zip(self.d,J(other).d,strict=True)])
    __radd__=__add__
    def __neg__(self):return Jet([-a for a in self.d])
    def __sub__(self,other):return self+(-J(other))
    def __rsub__(self,other):return J(other)+(-self)
    def __mul__(self,other):
        a,b,c,d,e,f=self.d;A,B,C,D,E,F=J(other).d
        return Jet([a*A,b*A+a*B,c*A+a*C,d*A+2*b*B+a*D,e*A+b*C+c*B+a*E,f*A+2*c*C+a*F])
    __rmul__=__mul__
    def __truediv__(self,other):
        a=J(other);v=a.d[0]
        return self*a.chain(one/v,-one/v.sq(),2*one/(v.sq()*v))
    def __rtruediv__(self,other):return J(other)/self
    def __pow__(self,n):
        if n<0:return J(1)/(self**(-n))
        a=J(1);b=self
        while n:
            if n%2:a=a*b
            n//=2
            if n:b=b*b
        return a
    def chain(self,a,b,c):
        _,u,p,uu,up,pp=self.d
        return Jet([a,b*u,b*p,b*uu+c*u.sq(),b*up+c*u*p,b*pp+c*p.sq()])
    def sincos(self):
        t=self.d[0]/(2*PI);c,s=wave(t.lo,t.hi,1)
        return self.chain(s,c,-s),self.chain(c,-s,-c)
    def sqrt(self):
        w=self.d[0].sqrt()
        if w.lo<=0:raise ArithmeticError('sqrt derivative on a singular cell')
        return self.chain(w,one/(2*w),-one/(4*w.sq()*w))
    def cube_root(self):
        w=poscube(self.d[0]);return self.chain(w,one/(3*w.sq()),-2*one/(9*w.sq().sq()*w))


def J(v):
    return v if isinstance(v,Jet) else Jet([interval(v),zero,zero,zero,zero,zero])


def union_jet(values):
    return Jet([union(c) for c in zip(*(a.d for a in values),strict=True)])


def smooth(x):
    v=x.d[0];opts=[];z=cut(v,0,1)
    if v.lo<=0:opts.append(J(0))
    if z is not None:
        a=z*z*z*(10+z*(-15+6*z));b=30*z.sq()*(1-z).sq();c=60*z*(1-z)*(1-2*z)
        opts.append(x.chain(a,b,c))
    if v.hi>=1:opts.append(J(1))
    return union_jet(opts)


def drift(x):
    v=x.d[0];pos=[];speed=[]
    if v.lo<=0:pos.append(J(0));speed.append(J(0))
    for a0,b0,f,g,k in DRIFT:
        a,b=Q(a0),Q(b0);w=cut(v,a,b)
        if w is None:continue
        z=(w-a)/(b-a);val=pointpoly(f,z);vel=pointpoly(g,z)
        acc=pointpoly(k,z);jerk=pointpoly(pointder(k),z)/(b-a)
        pos.append(x.chain(val,vel,acc));speed.append(x.chain(vel,acc,jerk))
    if v.hi>=1:pos.append(J(1));speed.append(J(0))
    return union_jet(pos),union_jet(speed)


@lru_cache(maxsize=32768)
def theta_turn(p):
    # p is a material turn, the equation and derivative use the exact two/three harmonic oval.
    lo=p-Q(1,1000);hi=p+Q(1,1000)
    for _ in range(81):
        m=(lo+hi)/2;c2,s2=wave(m,m,2);c3,s3=wave(m,m,3)
        residual=(m-p)+eta*(-Q(3,4)*s2-Q(2,3)*(s3+1-c3))/(D0*2*PI)
        if residual.hi<0:lo=m
        elif residual.lo>0:hi=m
        else:
            bound=max(abs(residual.lo),abs(residual.hi))/Q(999,1000)
            lo=max(lo,m-bound);hi=min(hi,m+bound);break
    return hull(lo,hi)


def angle(p0,p1):
    l=theta_turn(p0).lo;h=theta_turn(p1).hi
    c2,s2=wave(l,h,2);c3,s3=wave(l,h,3)
    p=-Q(3,2)*c2-2*(c3+s3);dp=3*s2+6*(s3-c3);speed=1+eta*p/D0
    if speed.lo<=0:raise ArithmeticError('inlet inverse failed')
    return Jet([2*PI*hull(l,h),zero,one/speed,zero,zero,-eta*dp/(D0*speed.sq()*speed)])


def fold_part(x,sign,b):
    # x is |horizontal Cartesian x|. Both complete formulae are continued through 1.4.
    bounds=(Q(0),Q(31,100),Q(53,100),Q(11,10),Q(14,10))
    rows=[]
    for i,(av,bv,terms) in enumerate(FOLD):
        a,h=bounds[i:i+2];v=cut(x,a,h)
        if v is None:continue
        z=(v-a)/(h-a)
        def integ(power):return pointpoly(terms[power],z)
        rows.append(fold_values(i,z,integ,b,sign))
    if x.hi>=bounds[-1]:rows.append(fold_values(4,zero,lambda j:interval(PREFIX[j]),b,sign))
    return [union(v) for v in zip(*rows,strict=True)]


def fold_values(i,z,integ,b,sign):
    if i in (0,4):s=zero;ds=zero
    elif i==2:s=one;ds=zero
    else:
        y=z if i==1 else 1-z
        s=y*y*y*(10+y*(-15+6*y));ds=(1 if i==1 else -1)*30*y.sq()*(1-y).sq()/(Q(22,100) if i==1 else Q(3,10))
    # alpha=-sign*b*s, alpha_x=-b*ds on both material half-axes.
    xx=-sign*b*s;turn=xx/(2*PI);cs,sn=wave(turn.lo,turn.hi,1)
    cx=zero;bz=zero
    for n in range(1,11):
        val=Q((-1)**(n//2),factorial(n))*b**n*integ(n)
        if n%2:bz+=val
        else:cx+=val
    # Taylor remainders integrate over physical support length at most 1.4.
    ec=Q(14,10)*b**12/factorial(12);es=Q(14,10)*b**11/factorial(11)
    return [sign*cx+hull(-ec,ec),cs-1,b*ds*sn,-bz+hull(-es,es),sn,-b*ds*cs]


def bend(x,y,z):
    v=x.d[0];rows=[]
    if v.hi>=0:rows.append(fold_part(I(max(v.lo,Q(0)),v.hi),1,BEND))
    if v.lo<=0:rows.append(fold_part(I(max(-v.hi,Q(0)),-v.lo),-1,Q(3,4)*BEND))
    a,b,c,d,e,f=[union(xs) for xs in zip(*rows,strict=True)]
    w=smooth((z-Q(45,100))/Q(4,10))
    return [x+w*x.chain(a,b,c),y,z+w*x.chain(d,e,f)]


def cheb(k,x):
    a,b=J(1),x
    for _ in range(k):a,b=b,2*x*b-a
    return a


def source(patch,box,labels,params):
    t0,t1,p0,p1=box
    t=Jet([hull(t0,t1),one,zero,zero,zero,zero])
    phi=Jet([2*PI*hull(p0,p1),zero,one,zero,zero,zero])
    if patch=='bridge':
        u=t/T;f,fp=drift((u-DELAY)/(1-DELAY));fv=fp/(T*(1-DELAY))
        w=smooth((u-Q(15,100))/Q(65,100));th=angle(p0,p1)
        th=th+w*(phi-th);sn,cs=th.sincos();s2,c2=(2*th).sincos();s3,c3=(3*th).sincos()
        hh=c2/2+(c3+s3)/4;dh=-s2+Q(3,4)*(c3-s3)
        H=Q(72,100)+f/10+(1-f)*(Q(55,100)*cs+eta*hh)
        Ht=(1-f)*(-Q(55,100)*sn+eta*dh)
        Hz=fv*(Q(1,10)-Q(55,100)*cs-eta*hh);ll=(1+Hz**2).sqrt()
        Y=bend((H+R/ll)*cs-Ht*sn,(H+R/ll)*sn+Ht*cs,Q(26,100)+t-R*Hz/ll)
    elif patch=='return':
        v=(t-T)/Q(1,50);g=1+v;w=1-v;r=g.cube_root()
        f=1-w**3*g;fp=3*w**2*g-w**3;z=1-w*r;zp=r-w/(3*r**2)
        radius=Q(82,100)-Q(1,50)*f**3*z
        rp=-Q(1,50)*(3*f**2*fp*z+f**3*zp)
        dz=fp/100;ll=(rp**2+dz**2).sqrt();sn,cs=phi.sincos()
        Y=bend((radius+R*dz/ll)*cs,(radius+R*dz/ll)*sn,Q(106,100)+f/100-R*rp/ll)
    else:raise ValueError('expected moving bridge or returning chart')
    vv=(t-T*DELAY)/(END-T*DELAY);v=vv
    if t1<=T*DELAY:v=J(0)
    elif t0<T*DELAY:raise ArithmeticError('split at the end of the exact hard collar')
    if len(labels)!=len(params):raise ValueError('incomplete spatial control identity')
    for label,val in zip(labels,params,strict=True):
        if not val:continue
        kind,i,j,k=label
        if kind!='world' or not 0<=k<=2 or i<0:raise ValueError('unknown full spatial direction')
        sn,cs=(abs(j)*phi).sincos()
        Y[k]+=qreal(val)*Q(7,100)*64*(v*(1-v))**3*cheb(i,2*v-1)*(sn if j<0 else cs)
    return [list(r) for r in zip(*(p.d for p in Y),strict=True)]


def qreal(x):return Q(x.item() if hasattr(x,'item') else x)
