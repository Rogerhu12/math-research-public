"""One real common-metric curved shoulder carrying the entire changing B arc."""
import numpy as np
from numpy.polynomial.legendre import leggauss
import fields

START=3.27
LENGTH=1.08
RAMP=.004
PEAK=.98
NODES,WEIGHTS=leggauss(24)
P=np.tanh(.99*3.2)
M1=1/np.cosh(.99*3.2)


def turning(s):
    t=np.clip(s/RAMP,0.,1.)
    phi=RAMP*(2.5*t**4-3*t**5+t**6)+np.maximum(s-RAMP,0.)
    a=PEAK*t**3*(10+t*(-15+6*t))
    da=PEAK*30*t*t*(1-t)**2/RAMP
    return PEAK*phi,a,da


def frames(s,lam):
    s=np.asarray(s,dtype=float)
    m=np.sqrt(lam**-2-P*P)
    ang0=np.arcsin(lam*P)
    factor=M1/m
    arc,a,da=turning(s)
    angle=ang0+factor*arc
    half=np.minimum(s,RAMP)/2
    q=half[...,None]*(1+NODES)
    angq=ang0+factor*turning(q)[0]
    dx=half*np.sum(WEIGHTS*np.cos(angq),axis=-1)
    dz=half*np.sum(WEIGHTS*np.sin(angq),axis=-1)
    tail=np.maximum(s-RAMP,0.)
    ph0=ang0+factor*turning(RAMP)[0]
    ph=PEAK*factor*tail/2
    chord=tail*np.sinc(ph/np.pi)
    dx+=chord*np.cos(ph0+ph)
    dz+=chord*np.sin(ph0+ph)
    x0,z0,*_=fields.planar_generator(START,fields.X_SWITCH,fields.K,lam)
    return x0+dx,z0+dz,np.cos(angle),np.sin(angle),factor*a,factor*da


def jets(s,y,lam,mirrored=False):
    """s starts at the oblique material cut and increases toward the moving mirror."""
    if not .02<=lam<=1:
        raise ValueError("phase outside [0.02,1]")
    s,y=np.broadcast_arrays(np.asarray(s,dtype=float),np.asarray(y,dtype=float))
    if np.any((s<0)|(s>LENGTH)) or np.any(abs(y)>1):
        raise ValueError("outside the closed shoulder")
    m=np.sqrt(lam**-2-P*P)
    px,pz,c,t,k,dk=frames(s,lam)
    by,bz,b1,z1,b2,z2=fields.planar_generator(y,fields.Y_SWITCH,fields.BETA,
                                                fields.EPS/(fields.BETA*lam))
    f=lam*bz
    q=lam*z1
    dq=lam*z2
    ny=np.zeros_like(y)
    def vec(x,y,z): return np.stack((x,y,z),axis=-1)
    T=vec(c,ny,t)
    n=vec(-t,ny,c)
    def sc(x,v): return x[...,None]*v
    h=1-m*f*k
    Y=vec(px,by,pz)+sc(m*f,n)
    Ys=sc(h,T)
    Yy=sc(m*q,n)+vec(ny,b1,ny)
    Yss=sc(-m*f*dk,T)+sc(h*k,n)
    Ysy=sc(-m*q*k,T)
    Yyy=sc(m*dq,n)+vec(ny,b2,ny)
    J=np.stack((Y,Ys,Yy,Yss,Ysy,Yyy),axis=-2)
    w=np.sqrt(1-P*P*q*q)
    out=-sc(b1/w,n)+vec(ny,m*q/w,ny)
    if mirrored:
        J[...,2]*=-1
        J[...,0,2]+=2*fields.HEIGHT
        out[...,2]*=-1
    return J,out


def seam_from_cartesian(y,lam):
    """Source-side six jets in the continued (s,y) material chart at s=0."""
    y=np.asarray(y,dtype=float)
    _,bz,_,z1,_,z2=fields.planar_generator(y,fields.Y_SWITCH,fields.BETA,
                                              fields.EPS/(fields.BETA*lam))
    f,q,qp=lam*bz,lam*z1,lam*z2
    base,n=fields.cartesian(START-P*f,y,lam)
    F,Fx,Fy,Fxx,Fxy,Fyy=np.moveaxis(base,-2,0)
    def sc(a,v): return a[...,None]*v
    return np.stack((F,Fx,Fy-sc(P*q,Fx),Fxx,Fxy-sc(P*q,Fxx),
                     Fyy-sc(2*P*q,Fxy)+sc((P*q)**2,Fxx)-sc(P*qp,Fx)),axis=-2),n
