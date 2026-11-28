"""Exact closed-section Bour annulus, with full material two-jet.

The parameters are dimensionless (c=1). Material w has period 2*pi, and
v is in [-1.28,1.28]. The last two dimensions of chart_jet are (6,3),
ordered F,Fw,Fv,Fww,Fwv,Fvv. Numerical quadrature is used only for the
one-dimensional defining integrals. No double cover or cap is attached.
"""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
from r740_rolled_disk_seed import rule
from r742_tilted_disk_two_jets import J, unary, trig, gather

A=.13
B=.38
MAX_PITCH=.29
HALF_SECTOR=1.28
PI=np.pi


def mul(f,g):
    # Univariate Taylor coefficients through order three.
    return tuple(sum(f[j]*g[k-j] for j in range(k+1)) for k in range(4))


def inv(f):
    z=[1/f[0]]
    for k in range(1,4):
        z.append(-sum(f[j]*z[k-j] for j in range(1,k+1))/f[0])
    return tuple(z)


def ujet(s,h):
    # s=w-pi/2, centered on the unique minimum in this half period.
    s1,c1=np.sin(s),np.cos(s)
    s2,c2=np.sin(2*s),np.cos(2*s)
    r=(1-A*s2,-2*A*c2,2*A*s2,(4/3)*A*c2)
    ri=inv(r)
    e=tuple(-h*h*x for x in mul(ri,ri))
    g=(1+e[0],*e[1:])
    q=mul((s1,c1,-s1/2,-c1/6),inv((c2,-2*s2,-2*c2,(4/3)*s2)))
    qq=tuple((B/(2*A))**2*x for x in mul(q,q))
    p=(1+qq[0],*qq[1:])
    u=mul(p,g)
    return u[0],u[1],2*u[2],6*u[3]


@lru_cache(maxsize=256)
def constants(h):
    if h==0.:
        return 0.,1.
    s=brentq(lambda x: ujet(x,h)[1],-.25,.25,xtol=1.e-15)
    return s,1/np.sqrt(ujet(s,h)[0])


def shape_rates(w,h,order):
    w=np.asarray(w,dtype=float)
    s0,omega=constants(h)
    # Half-period number and signed distance from its center.
    n=np.floor(w/PI).astype(np.int64)
    s=w-(n+.5)*PI
    parity=np.where(n%2==0,1.,-1.)
    r=1-A*np.sin(2*s)
    rp=-2*A*np.cos(2*s)
    rpp=4*A*np.sin(2*s)
    e=h*h/(r*r)
    ep=-2*e*rp/r
    z0p=-B*np.sin(s)
    z0pp=-B*np.cos(s)
    rad=(1-e)*(rp*rp+z0p*z0p)-rp*rp/(omega*omega)
    radp=-ep*(rp*rp+z0p*z0p)+2*(1-e)*(rp*rpp+z0p*z0pp)-2*rp*rpp/(omega*omega)
    near=np.abs(s)<.24
    # The outside expression is never divided by the moving zero.
    outside=np.sqrt(np.where(near,1.,rad))
    sign=np.where(s<s0,1.,-1.)
    zp=sign*outside
    zpp=sign*radp/(2*outside)
    if np.any(near):
        nodes,weights=rule(order)
        distance=s[near]-s0
        args=s0+distance[:,None]*nodes
        _,_,u2,u3=ujet(args,h)
        root=np.sqrt(u2@((1-nodes)*weights))
        rootp=(u3@(nodes*(1-nodes)*weights))/(2*root)
        ar=np.abs(rp[near])
        arp=np.sign(rp[near])*rpp[near]
        zp=np.array(zp,copy=True)
        zpp=np.array(zpp,copy=True)
        zp[near]=-ar*distance*root
        zpp[near]=-arp*distance*root-ar*(root+distance*rootp)
    zp=parity*zp
    zpp=parity*zpp
    factor=-h*omega/(r*r-h*h)
    chip=factor*zp
    chipp=factor*(zpp-2*r*rp*zp/(r*r-h*h))
    return zp,chip,zpp,chipp


def integrate(lo,hi,h,order):
    nodes,weights=rule(order)
    lo,hi=np.broadcast_arrays(np.asarray(lo),np.asarray(hi))
    width=hi-lo
    args=lo[...,None]+width[...,None]*nodes
    zp,chip,_,_=shape_rates(args,h,order)
    return width[...,None]*np.stack((zp@weights,chip@weights),axis=-1)


@lru_cache(maxsize=256)
def primitive_table(h,order):
    s0,_=constants(h)
    cuts=np.unique(np.r_[np.linspace(0.,PI,17),PI/2+s0,PI/2-.24,PI/2+.24])
    pieces=integrate(cuts[:-1],cuts[1:],h,order)
    cumulative=np.vstack((np.zeros(2),np.cumsum(pieces,axis=0)))
    # The primitive of an antiperiodic derivative satisfies P(pi)=-P(0).
    return cuts,cumulative-.5*cumulative[-1]


def profiles(w,h,order):
    if h==0.:
        z=B*np.sin(w);zp=B*np.cos(w)
        zero=np.zeros_like(w)
        return z,zp,-z,zero,zero,zero
    n=np.floor(w/PI).astype(np.int64)
    wh=w-n*PI
    parity=np.where(n%2==0,1.,-1.)
    cuts,table=primitive_table(h,order)
    idx=np.clip(np.searchsorted(cuts,wh,side="right")-1,0,len(cuts)-2)
    values=parity[:,None]*(table[idx]+integrate(cuts[idx],wh,h,order))
    zp,chip,zpp,chipp=shape_rates(w,h,order)
    return values[:,0],zp,zpp,values[:,1],chip,chipp


def chart_jet(w,v,phase=0.,order=24):
    wa,va=np.broadcast_arrays(np.asarray(w,dtype=float),np.asarray(v,dtype=float))
    shape=wa.shape
    w=wa.ravel()
    h=MAX_PITCH*np.sin(float(phase))**2
    _,omega=constants(h)
    z,zp,zpp,chi,chip,chipp=profiles(w,h,int(order))
    r=1+A*np.sin(2*w);rp=2*A*np.cos(2*w);rpp=-4*A*np.sin(2*w)
    d=np.sqrt(r*r-h*h)
    rho=d/omega
    rhop=r*rp/(omega*d)
    rhopp=(r*rpp/d-h*h*rp*rp/(d*d*d))/omega
    W=J(w,1.)
    V=J(va.ravel(),0.,1.)
    t=(PI/2)*trig(W)[0]+V
    radial=unary(W,rho,rhop,rhopp)
    angle=unary(W,chi,chip,chipp)+omega*t
    c,s=trig(angle)
    result=gather((radial*c,radial*s,unary(W,z,zp,zpp)+h*t),len(w))
    return result.reshape(shape+(6,3))
