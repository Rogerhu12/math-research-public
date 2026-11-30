"""R1198 continuous closed surface, independent initial metric and Cartesian two-jets.

side_jet(sigma,s,phase) uses seed arclength sigma mod PERIOD and signed
meridian arclength -S <= s <= S. disk_jet(x,y,sign,phase) uses physical
Cartesian material labels on the fixed disk K + r(S) D. Return order is
F, F_sigma, F_s, F_sigmasigma, F_sigmas, F_ss, with x,y on disks.
The implementation quadratures approximate the continuous primitives;
order/absolute tolerance change the evaluation, never the geometry.
"""
from functools import lru_cache
from math import cos, exp, pi, sin
import numpy as np
from scipy.integrate import quad

LENGTH = 3.50
EDGE_RADIUS = 3.38
TURN_RADIUS = 1.16
EASE = .006
TURN_LENGTH = pi*TURN_RADIUS/2 + EASE
S = LENGTH + TURN_LENGTH
QUARTER = .04
PERIOD = 4*QUARTER
CLOCK_EASE = .001
TRI_LEFT = .005
TRI_RIGHT = LENGTH-.005
TRI_MID = LENGTH/2
TRI_SLOPE = 2/(TRI_RIGHT-TRI_LEFT)


def _bump(u):
    if abs(u) >= 1:
        return 0.
    return exp(-1/(1-u*u))


@lru_cache(maxsize=32)
def _norm(tol):
    return quad(_bump, -1., 1., epsabs=tol, epsrel=tol)[0]


def _cumulative(u,tol,first=False):
    if u <= -1:
        return 0.
    if u >= 1:
        return 0. if first else 1.
    fun = (lambda w:w*_bump(w)) if first else _bump
    return quad(fun,-1.,u,epsabs=tol,epsrel=tol)[0]/_norm(tol)


def _split_quad(fun,a,b,breaks,tol):
    if a==b:
        return 0.
    if a>b:
        return -_split_quad(fun,b,a,breaks,tol)
    pts=sorted(set(q for q in breaks if a<q<b))
    return quad(fun,a,b,points=pts,epsabs=tol,epsrel=tol,
                limit=max(128,4*(len(pts)+1)))[0]


def _triangle_jet(s,tol):
    # Convolve each of the three positive-part primitives with the actual
    # even, normalized, compact smooth mollifier in R1198.
    val=der=0.
    for knot,mass in ((TRI_LEFT,1.),(TRI_MID,-2.),(TRI_RIGHT,1.)):
        x=s-knot
        if x >= CLOCK_EASE:
            val+=mass*x
            der+=mass
        elif x > -CLOCK_EASE:
            u=x/CLOCK_EASE
            c=_cumulative(u,tol)
            val+=mass*(x*c-CLOCK_EASE*_cumulative(u,tol,True))
            der+=mass*c
    return TRI_SLOPE*val,TRI_SLOPE*der


CLOCK_BREAKS=tuple(x+sign*CLOCK_EASE
                   for x in (TRI_LEFT,TRI_MID,TRI_RIGHT)
                   for sign in (-1,1))


def _step(u):
    if u<=0:
        return 0.
    if u>=1:
        return 1.
    return u**3*(10+u*(-15+6*u))


def _turn_angle(u):
    if u>TURN_LENGTH/2:
        psi,_=_turn_angle(TURN_LENGTH-u)
        value=pi/2-psi
    elif u<EASE:
        w=u/EASE
        value=EASE*w**4*(2.5+w*(-3+w))/TURN_RADIUS
    else:
        value=(u-EASE/2)/TURN_RADIUS
    deriv=_step(u/EASE)*_step((TURN_LENGTH-u)/EASE)/TURN_RADIUS
    return value,deriv


@lru_cache(maxsize=4096)
def _waist_integrals(s,phase,tol):
    amp=.10+1.38*phase*phase
    def ang(u):
        return amp*_triangle_jet(u,tol)[0]
    dr=_split_quad(lambda u:sin(ang(u)),s,LENGTH,CLOCK_BREAKS,tol)
    z=_split_quad(lambda u:cos(ang(u)),0.,s,CLOCK_BREAKS,tol)
    return EDGE_RADIUS-dr,z


@lru_cache(maxsize=4096)
def _turn_integrals(u,tol):
    br=(EASE,TURN_LENGTH-EASE)
    radial=_split_quad(lambda q:sin(_turn_angle(q)[0]),0.,u,br,tol)
    axial=_split_quad(lambda q:cos(_turn_angle(q)[0]),0.,u,br,tol)
    return radial,axial


def axial_halfheight(phase,tol=3e-12):
    return (_waist_integrals(LENGTH,float(phase),tol)[1]
            +_turn_integrals(TURN_LENGTH,tol)[1])


def _meridian(s,phase,tol):
    if not (-S-2e-14<=s<=S+2e-14 and 0<=phase<=1):
        raise ValueError("meridian or phase outside material domain")
    u=min(abs(s),S)
    sign=-1. if s<0 else 1.
    if u<=LENGTH:
        r,z=_waist_integrals(u,phase,tol)
        f,fp=_triangle_jet(u,tol)
        amp=.1+1.38*phase*phase
        ang,ap=amp*f,amp*fp
    else:
        d=u-LENGTH
        dr,dz=_turn_integrals(d,tol)
        r=EDGE_RADIUS-dr
        z=_waist_integrals(LENGTH,phase,tol)[1]+dz
        ang,ap=_turn_angle(d)
        ang,ap=-ang,-ap
    rp,zp=sin(ang),cos(ang)
    return (r,sign*z,sign*rp,zp,ap*zp,-sign*ap*rp)


def _seed_angle(u,tol):
    x=(u-QUARTER/2)/(.01)
    return pi/2*_cumulative(x,tol)


@lru_cache(maxsize=4096)
def _seed_primitive(u,tol):
    br=(.01,.03)
    return np.array([_split_quad(lambda h:cos(_seed_angle(h,tol)),
                                 0.,u,br,tol),
                     _split_quad(lambda h:sin(_seed_angle(h,tol)),
                                 0.,u,br,tol)])


def _seed(sigma,tol):
    coord=float(sigma)%PERIOD
    j=min(3,int(coord/QUARTER))
    u=coord-j*QUARTER
    v=_seed_primitive(QUARTER,tol)
    # Solve (I - quarter turn) O = c(quarter)-c(0).
    center=.5*np.array([v[0]-v[1],v[0]+v[1]])
    local=_seed_primitive(u,tol)-center
    if j==0:
        c=local
    elif j==1:
        c=np.array([-local[1],local[0]])
    elif j==2:
        c=-local
    else:
        c=np.array([local[1],-local[0]])
    phi=_seed_angle(u,tol)+j*pi/2
    T=np.array([cos(phi),sin(phi),0.])
    N=np.array([sin(phi),-cos(phi),0.])
    w=(u-.02)/.01
    k=(pi/2)/.01*_bump(w)/_norm(tol)
    kp=0. if abs(w)>=1 else k*(-2*w)/(.01*(1-w*w)**2)
    return np.r_[c,0.],T,N,k,kp


def _one(sigma,s,phase,tol):
    c,T,N,k,kp=_seed(sigma,tol)
    r,z,rp,zp,rpp,zpp=_meridian(s,phase,tol)
    center=axial_halfheight(phase,tol)-axial_halfheight(0.,tol)
    ez=np.array([0.,0.,1.])
    return np.stack((c+r*N+(z+center)*ez,
                     (1+k*r)*T,rp*N+zp*ez,
                     kp*r*T-k*(1+k*r)*N,k*rp*T,rpp*N+zpp*ez))


def side_jet(sigma,s,phase,tol=3e-12):
    sigma,s=np.broadcast_arrays(np.asarray(sigma,float),np.asarray(s,float))
    out=np.empty(s.shape+(6,3))
    for idx in np.ndindex(s.shape):
        out[idx]=_one(float(sigma[idx]),float(s[idx]),float(phase),tol)
    return tuple(out[...,j,:] for j in range(6))


def disk_jet(x,y,sign,phase,tol=3e-12):
    if sign not in (-1,1) or not 0<=phase<=1:
        raise ValueError("disk sign or phase outside domain")
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float))
    top=axial_halfheight(phase,tol)
    height=sign*top+top-axial_halfheight(0.,tol)
    F=np.stack((x,y,np.full(x.shape,height)),axis=-1)
    ex=np.zeros_like(F)
    ey=np.zeros_like(F)
    ex[...,0]=1.
    ey[...,1]=1.
    return F,ex,ey,np.zeros_like(F),np.zeros_like(F),np.zeros_like(F)


def cap_boundary(sigma,tol=3e-12):
    F=side_jet(sigma,S,0.,tol)[0]
    return F[...,0],F[...,1]


def reference_metric(sigma,s,tol=3e-12):
    # Defined from the immutable original a=.10 clocks and seed curvature.
    sigma,s=np.broadcast_arrays(np.asarray(sigma,float),np.asarray(s,float))
    angular=np.empty(s.shape)
    for idx in np.ndindex(s.shape):
        k=_seed(float(sigma[idx]),tol)[3]
        r=_meridian(float(s[idx]),0.,tol)[0]
        angular[idx]=(1+k*r)**2
    return angular,np.zeros_like(angular),np.ones_like(angular)
