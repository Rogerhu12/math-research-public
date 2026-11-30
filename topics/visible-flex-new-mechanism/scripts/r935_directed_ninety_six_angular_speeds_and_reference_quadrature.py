"""Outward first fundamental data of the zero-control R937 core at the ninety-six fixed angles."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,interval,wave
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import Jet,zero,one,drift,smooth
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import theta_turn
from r937_directed_two_open_collars_and_frozen_target import window,meridian
from r935_analytic_hard_Hermite_data_on_the_R937_core import A,L,W
from r935_directed_area_on_the_shared_r937_core import JUNCTION


def down(x):return np.nextafter(np.asarray(x,dtype=np.float64),-np.inf)
def up(x):return np.nextafter(np.asarray(x,dtype=np.float64),np.inf)


class Box:
    """Binary64 bounds. Every elementary operation is widened on both sides."""
    __array_priority__=1000
    def __init__(self,l,h):
        self.l=np.asarray(l,dtype=np.float64);self.h=np.asarray(h,dtype=np.float64)
        if not np.all(np.isfinite(self.l)) or not np.all(np.isfinite(self.h)) or np.any(self.l>self.h):
            raise ArithmeticError('invalid finite directed vector')
    def __add__(self,v):
        v=box(v);return Box(down(self.l+v.l),up(self.h+v.h))
    __radd__=__add__
    def __neg__(self):return Box(-self.h,-self.l)
    def __sub__(self,v):return self+(-box(v))
    def __rsub__(self,v):return box(v)+(-self)
    def __mul__(self,v):
        v=box(v);p,q,r,s=self.l*v.l,self.l*v.h,self.h*v.l,self.h*v.h
        return Box(down(np.minimum(np.minimum(p,q),np.minimum(r,s))),up(np.maximum(np.maximum(p,q),np.maximum(r,s))))
    __rmul__=__mul__
    def __truediv__(self,v):
        v=box(v)
        if np.any((v.l<=0)&(v.h>=0)):raise ArithmeticError('zero denominator')
        return self*Box(down(1/v.h),up(1/v.l))
    def __rtruediv__(self,v):return box(v)/self
    def sq(self):
        a=self.l*self.l;b=self.h*self.h
        return Box(np.maximum(0,np.where((self.l<=0)&(self.h>=0),0,down(np.minimum(a,b)))),up(np.maximum(a,b)))
    def sqrt(self):
        if np.any(self.l<0):raise ArithmeticError('negative squared norm')
        return Box(np.maximum(0,down(np.sqrt(self.l))),up(np.sqrt(self.h)))


def box(v):
    if isinstance(v,Box):return v
    a=v if isinstance(v,I) else interval(v)
    return Box(down(float(a.lo)),up(float(a.hi)))


def vector(vals):
    return Box(down([float(z.lo) for z in vals]),up([float(z.hi) for z in vals]))


def average(z):
    a=np.broadcast_to(z.l,(96,));b=np.broadcast_to(z.h,(96,))
    return I(sum((Q(float(x)) for x in a),Q(0))/96,sum((Q(float(x)) for x in b),Q(0))/96)


def length(v):
    a=v[0].sq()
    for z in v[1:]:a=a+z.sq()
    return Box(np.maximum(0,a.l),a.h).sqrt()


def cross(a,b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]


@lru_cache(maxsize=1)
def inlet():
    cs=[];sn=[];delta=[];speed=[]
    for j in range(96):
        p=Q(j,96);a=theta_turn(p,Q(1,80))
        ca,sa=wave(p,p,1);cs.append(ca);sn.append(sa);delta.append((a-p)*2*PI)
        c2,s2=wave(a.lo,a.hi,2);c3,s3=wave(a.lo,a.hi,3)
        speed.append(one/(one+(-Q(3,2)*c2-2*(c3+s3))/(80*Q(33,40))))
    return tuple(vector(v) for v in (cs,sn,delta,speed))


def trig_small(z):
    if max(np.max(abs(z.l)),np.max(abs(z.h)))>1:raise ArithmeticError('angle reduction failed')
    zz=z.sq();s=box(0);c=box(0)
    for n in reversed(range(7)):
        s=s*zz+box(Q((-1)**n,factorial(2*n+1)))
        c=c*zz+box(Q((-1)**n,factorial(2*n)))
    err=box(Q(1,factorial(14))).h
    return z*s+Box(-err,err),c+Box(-err,err)


def radial_jet(a,b):
    t=I(Q(1,25)+W*(A+L*a),Q(1,25)+W*(A+L*b))
    return Jet([t,one,zero,zero,zero,zero])


def data(a,b,area=False):
    t=radial_jet(a,b)
    if a<JUNCTION<b:raise ValueError('split the physical seam')
    if a>=JUNCTION:
        rho,height,w=meridian(t);g=window((w-A)/A)
        z=Q(47,40)+g*(height-Q(47,40))
        radius=box(rho.d[0])
        if not area:return average(radius)
        speed=(box(rho.d[1]).sq()+box(z.d[1]).sq()).sqrt()
        # At this height the bend is fully active. Its differential has
        # Gram eigenvalues 1 and 1 +/- |sin(alpha)|, |alpha|<=1/400.
        return average(radius*speed*box(W*L)*box(I(Q(399,400),Q(401,400))))
    par=(t/Q(4,5)-Q(1,20))/Q(19,20)
    f,_=drift(par)
    w=smooth((t/Q(4,5)-Q(15,100))/Q(65,100))
    cp,sp,dt,sp0=inlet();reg=box(w.d[0]);ang=(1-reg)*dt;se,ce=trig_small(ang)
    cs=cp*ce-sp*se;sn=sp*ce+cp*se;theta_p=(1-reg)*sp0+reg
    c2=cs.sq()-sn.sq();s2=2*cs*sn;c3=cs*c2-sn*s2;s3=cs*s2+sn*c2
    hh=c2/2+(c3+s3)/4;dh=-s2+3*(c3-s3)/4
    curvature_mode=-3*c2/2-2*(c3+s3)
    form=box(Q(1,10))-box(Q(11,20))*cs-hh/80
    form_p=box(Q(11,20))*sn-dh/80
    F=box(f.d[0]);Fp=box(f.d[1]);q=Fp*form;qp=Fp*form_p
    ell=(1+q.sq()).sqrt();R=box(Q(21,200));k=R/(ell*ell*ell)
    rad=box(Q(18,25))+F/10+(1-F)*curvature_mode/80+R/ell
    v=[-theta_p*k*q*qp,theta_p*rad,-theta_p*k*qp]
    early=t.d[0].lo<Q(1,25)+W*2*A
    if early:
        if t.d[0].hi>Q(1,25)+W*2*A:raise ValueError('split the first physical cutoff')
        g=window(((t-Q(1,25))/W-A)/A);chi,ct=box(g.d[0]),box(g.d[1])
        v=[chi*v[0],(1-chi)*box(Q(33,40))+chi*v[1],chi*v[2]]
    h=box(Q(13,50))+box(t.d[0])-R*q/ell
    # In the transition |B|<1.4b, |C-x|<1.4b^2/2, |chi_z|<=75/16,
    # and the horizontal column deviates by <=b. The Frobenius bound is
    # below .017. For a fully active bend its metric eigenvalues are 1,1+/-sin(alpha).
    if np.max(h.h)<down(.45) or early:factor=box(1)
    elif np.min(h.l)>up(.85):factor=box(I(Q(399,400),Q(401,400)))
    else:factor=box(I(Q(983,1000),Q(1017,1000)))
    if not area:return average(length(v)*factor)
    qt=box(f.d[3])*form
    u=[q*(1-k*qt),qp,1-k*qt]
    if early:
        u=[chi*u[0]+ct*(F*form+R*(1/ell-1)),
           chi*u[1]+ct*F*form_p,
           (1-chi)+chi*u[2]-ct*R*q/ell]
    # The additional term theta_t * dY/dtheta is parallel to v.
    # In the early interpolation theta_t=0, since t/T < .15.
    return average(length(cross(u,v))*box(W*L)*factor*factor)
