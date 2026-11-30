"""Literal analytical thick double-Enneper input. No inferred trajectory data."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from numpy.polynomial.legendre import leggauss

R = .5
L = 1.45
UPPER = .45
LOWER = .135
KEYS = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
gx, gw = leggauss(40)


def beta(a):
    return (np.pi/2)*a**3*(10+a*(-15+6*a))


def primitive(a, trigonometric):
    """Floating evaluation of the exact integral from 0 to a in shoulder time."""
    a = np.asarray(a, dtype=float)
    nodes = a[...,None]*(1+gx)/2
    return L*a/2*np.sum(gw*trigonometric(beta(nodes)),axis=-1)


@lru_cache(None)
def taper(power, factor):
    jet = [factor*R**power, factor*power*R**(power-1),
           factor*power*(power-1)*R**(power-2)]
    return BPoly.from_derivatives([R,R+L],[jet,[0.,0.,0.]])


def coefficients(s,alpha=UPPER):
    """r,z,p,b with derivative index 0/1/2, in true physical meridian s."""
    s = np.asarray(s,dtype=float)
    if np.any(s<0) or np.any(s>R+L):
        raise ValueError("physical meridian outside the closed half")
    shoulder = s>R
    a = np.clip((s-R)/L,0,1)
    c, v = np.cos(beta(a)), np.sin(beta(a))
    angle_s = 15*np.pi*a*a*(1-a)**2/L
    height = primitive(1.,np.sin)
    r = np.array([np.where(shoulder,R+primitive(a,np.cos),s),c,-v*angle_s])
    z = np.array([height-primitive(a,np.sin),-v,-c*angle_s])
    def amplitude(k,factor):
        factors = (1,k,k*(k-1))
        patch = taper(k,factor)
        return np.array([np.where(shoulder,patch(s,nu=d),factor*factors[d]*s**(k-d))
                         for d in range(3)])
    return r,z,amplitude(5,alpha**2/5),amplitude(3,2*alpha/3)


def jets(s,u,alpha=UPPER,lower=False,phase=0.,keys=KEYS,cartesian=False):
    """Six jets by default on a product grid of s and material azimuth u.

    Returned vectors use the material cylindrical frame at u. Upper material
    phase acts by R_phase X(s,u-phase), lower stays fixed and is reflected in z.
    Derivative keys always mean actual Cartesian derivatives.
    """
    s=np.atleast_1d(s)
    u=np.atleast_1d(u)
    v=u if lower else u-phase
    r,z,p,b=coefficients(s,alpha)
    c,si=np.cos(6*v),np.sin(6*v)
    C,S=np.cos(3*v),np.sin(3*v)
    reflected=-1. if lower else 1.
    result=[]
    for d,j in keys:
        rr,zz,pp,bb=(q[d,:,None] for q in (r,z,p,b))
        if j==0: x,y,h=rr-pp*c,pp*si,zz+bb*C
        elif j==1: x,y,h=5*pp*si,rr+5*pp*c,-3*bb*S
        elif j==2: x,y,h=-rr+25*pp*c,-25*pp*si,-9*bb*C
        else: raise ValueError("jet outside supplied order")
        if cartesian:
            x,y=x*np.cos(u)-y*np.sin(u),x*np.sin(u)+y*np.cos(u)
        result.append(np.stack(np.broadcast_arrays(x,y,reflected*h),axis=-1))
    return result


def target(s,alpha=UPPER):
    """Exact finite-harmonic full-circle mean, evaluated in floating point."""
    r,z,p,b=coefficients(np.atleast_1d(s),alpha)
    return np.stack([r[1]**2+z[1]**2+p[1]**2+b[1]**2/2,
                     np.zeros_like(r[1]),r[0]**2+25*p[0]**2+4.5*b[0]**2],axis=-1)


if __name__=='__main__':
    import hashlib,json
    a=np.linspace(0,1,103)
    u=(np.arange(151)+.25)*2*np.pi/151
    s=R+L*a
    P,V,U,A,B,D=jets(s,u)
    bil=lambda x,y:np.sum(x*y,axis=-1)
    dot=np.stack([bil(V,V),bil(V,U),bil(U,U)],axis=-1)
    g=target(s)
    mean_error=np.max(abs(dot.mean(axis=1)-g))
    assert mean_error<1e-13
    # Independent Cartesian differencing at interior nonzero phase.
    mid=.8
    xyz=lambda s,u: jets(s,u,phase=.23,cartesian=True)[0][0]
    h=1e-5
    vs,us=jets(mid,u,phase=.23,cartesian=True,keys=[(1,0),(0,1)])
    fd=max(np.max(abs((xyz(mid+h,u)-xyz(mid-h,u))/(2*h)-vs[0])),
           np.max(abs((xyz(mid,u+h)-xyz(mid,u-h))/(2*h)-us[0])))
    assert fd<1e-8
    print(json.dumps(dict(mean_error=float(mean_error),first_cartesian_difference=float(fd),
        script_sha=hashlib.sha256(open(__file__,'rb').read()).hexdigest(),
        s_range=[0,R+L],upper=UPPER,lower=LOWER),sort_keys=True))
