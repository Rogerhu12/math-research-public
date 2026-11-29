"""Canonical R932 six-jet ranges for all physical points of the released-boundary family."""
from fractions import Fraction as Q
from functools import lru_cache
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import (
    I,PI,hull,interval,wave,zero,one,T,END,D0,DELAY,R,Jet,J,drift,smooth,fold_part,union,cheb,qreal)
from r932_complete_slices_and_rigid_inertia_of_the_marked_solids import valid_parameters

@lru_cache(maxsize=32768)
def theta_turn(p,eta):
    # p is a material turn, the equation and derivative use the exact two/three harmonic oval.
    lo=p-Q(1,40);hi=p+Q(1,40)
    for _ in range(81):
        m=(lo+hi)/2;c2,s2=wave(m,m,2);c3,s3=wave(m,m,3)
        residual=(m-p)+eta*(-Q(3,4)*s2-Q(2,3)*(s3+1-c3))/(D0*2*PI)
        if residual.hi<0:lo=m
        elif residual.lo>0:hi=m
        else:
            bound=max(abs(residual.lo),abs(residual.hi))/Q(89,100)
            lo=max(lo,m-bound);hi=min(hi,m+bound);break
    return hull(lo,hi)


def angle(p0,p1,eta):
    l=theta_turn(p0,eta).lo;h=theta_turn(p1,eta).hi
    c2,s2=wave(l,h,2);c3,s3=wave(l,h,3)
    p=-Q(3,2)*c2-2*(c3+s3);dp=3*s2+6*(s3-c3);speed=1+eta*p/D0
    if speed.lo<=0:raise ArithmeticError('inlet inverse failed')
    return Jet([2*PI*hull(l,h),zero,one/speed,zero,zero,-eta*dp/(D0*speed.sq()*speed)])


def bend(x,y,z,bp,bm):
    v=x.d[0];rows=[]
    if v.hi>=0:rows.append(fold_part(I(max(v.lo,Q(0)),v.hi),1,bp))
    if v.lo<=0:rows.append(fold_part(I(max(-v.hi,Q(0)),-v.lo),-1,bm))
    a,b,c,d,e,f=[union(xs) for xs in zip(*rows,strict=True)]
    w=smooth((z-Q(45,100))/Q(4,10))
    return [x+w*x.chain(a,b,c),y,z+w*x.chain(d,e,f)]


def source(patch,box,labels,params,port):
    eta,bp,bm=map(Q,port);valid_parameters(eta,bp,bm)
    t0,t1,p0,p1=box
    t=Jet([hull(t0,t1),one,zero,zero,zero,zero])
    phi=Jet([2*PI*hull(p0,p1),zero,one,zero,zero,zero])
    if patch=='bridge':
        u=t/T;f,fp=drift((u-DELAY)/(1-DELAY));fv=fp/(T*(1-DELAY))
        w=smooth((u-Q(15,100))/Q(65,100));th=angle(p0,p1,eta)
        th=th+w*(phi-th);sn,cs=th.sincos();s2,c2=(2*th).sincos();s3,c3=(3*th).sincos()
        hh=c2/2+(c3+s3)/4;dh=-s2+Q(3,4)*(c3-s3)
        H=Q(72,100)+f/10+(1-f)*(Q(55,100)*cs+eta*hh)
        Ht=(1-f)*(-Q(55,100)*sn+eta*dh)
        Hz=fv*(Q(1,10)-Q(55,100)*cs-eta*hh);ll=(1+Hz**2).sqrt()
        Y=bend((H+R/ll)*cs-Ht*sn,(H+R/ll)*sn+Ht*cs,Q(26,100)+t-R*Hz/ll,bp,bm)
    elif patch=='return':
        v=(t-T)/Q(1,50);g=1+v;w=1-v;r=g.cube_root()
        f=1-w**3*g;fp=3*w**2*g-w**3;z=1-w*r;zp=r-w/(3*r**2)
        radius=Q(82,100)-Q(1,50)*f**3*z
        rp=-Q(1,50)*(3*f**2*fp*z+f**3*zp)
        dz=fp/100;ll=(rp**2+dz**2).sqrt();sn,cs=phi.sincos()
        Y=bend((radius+R*dz/ll)*cs,(radius+R*dz/ll)*sn,Q(106,100)+f/100-R*rp/ll,bp,bm)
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

