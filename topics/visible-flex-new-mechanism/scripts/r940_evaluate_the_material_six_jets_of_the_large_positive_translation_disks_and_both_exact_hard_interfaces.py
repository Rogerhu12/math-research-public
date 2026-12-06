"""Arbitrary material jets on the positive disk, its mirror, and the eccentric receiver."""
import numpy as np

K = .99
EPS = .004
BETA = .3
S = 3.2
HEIGHT = -1.015
OFFSET = 6.25
A = 1.15
L = .20


def generator(s, rate, horizontal_to_vertical):
    """Horizontal, vertical, and both arc-length derivatives for one planar curve."""
    v = rate*s
    alpha = horizontal_to_vertical
    aux = np.sqrt((1-alpha)*(1+alpha))
    sh = np.sinh(v)
    ch = np.cosh(v)
    den = np.hypot(1, aux*sh)
    horizontal = (aux*np.arcsinh(aux*sh) + alpha*np.arctan(alpha*sh/den))/rate
    vertical = (alpha/rate)*np.log(ch)
    ds_v = alpha*np.tanh(v)
    ds_h = den/ch
    dss_v = alpha*rate/(ch*ch)
    dss_h = -ds_v*dss_v/ds_h
    return horizontal, vertical, ds_h, ds_v, dss_h, dss_v


def cartesian(x, y, lam, mirrored=False):
    """Return X,Xx,Xy,Xxx,Xxy,Xyy and the outward normal in the fixed world axes."""
    if not .02 <= lam <= 1:
        raise ValueError('lambda is outside its certified closed interval')
    x,y=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(y,dtype=float))
    ax,az,ax1,az1,ax2,az2=generator(x,K,lam)
    by,bz,by1,bz1,by2,bz2=generator(y,BETA,EPS/(BETA*lam))
    o=np.zeros_like(x)
    stack=lambda a,b,c:np.stack((a,b,c),axis=-1)
    jets=np.stack((stack(ax,by,az+bz),stack(ax1,o,az1),stack(o,by1,bz1),
                   stack(ax2,o,az2),stack(o,o,o),stack(o,by2,bz2)),axis=-2)
    n=np.cross(jets[...,1,:],jets[...,2,:])
    n/=-np.linalg.norm(n,axis=-1,keepdims=True)
    if mirrored:
        jets[...,2] *= -1
        jets[...,0,2] += 2*HEIGHT
        n[...,2] *= -1
    return jets,n


def polar(rho, u, lam, mirrored=False):
    """Return X,Xrho,Xu,Xrhorho,Xrhou,Xuu, outward N; rho=S is the actual mouth."""
    rho,u=np.broadcast_arrays(np.asarray(rho,dtype=float),np.asarray(u,dtype=float))
    c,t=np.cos(u)[...,None],np.sin(u)[...,None]
    rr=rho[...,None]
    base,n=cartesian(rho*np.cos(u),rho*np.sin(u),lam,mirrored)
    X,Xx,Xy,Xxx,_,Xyy=np.moveaxis(base,-2,0)
    radial=c*Xx+t*Xy
    turn=-t*Xx+c*Xy
    jets=np.stack((X,radial,rr*turn,c*c*Xxx+t*t*Xyy,
                   turn+rr*c*t*(Xyy-Xxx),
                   -rr*radial+rr*rr*(t*t*Xxx+c*c*Xyy)),axis=-2)
    return jets,n


def cylinder(s,u):
    """The fixed receiver, with +s downwards and u increasing clockwise viewed above."""
    s,u=np.broadcast_arrays(np.asarray(s,dtype=float),np.asarray(u,dtype=float))
    c,t=np.cos(u),np.sin(u)
    o=np.zeros_like(u)
    stack=lambda a,b,c:np.stack((a,b,c),axis=-1)
    X=stack(OFFSET+A*c,-A*t,HEIGHT-s)
    nu=stack(c,-t,o)
    jets=np.stack((X,stack(o,o,-np.ones_like(o)),stack(-A*t,-A*c,o),
                   stack(o,o,o),stack(o,o,o),-A*nu),axis=-2)
    return jets,nu
