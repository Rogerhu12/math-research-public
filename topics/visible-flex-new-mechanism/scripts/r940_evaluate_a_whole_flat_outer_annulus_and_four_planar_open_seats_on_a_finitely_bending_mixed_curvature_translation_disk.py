"""Material six-jets of a mixed-curvature disk, its reflected disk and the offset cylinder."""
import numpy as np
from numpy.polynomial.legendre import leggauss

X_RADIUS, Y_RADIUS = 3.30, 1.0
POWER, WIDTH = 128, .02
X_SWITCH, Y_SWITCH = 3.2, .85
K, EPS, BETA = .99, .004, .3
HEIGHT, OFFSET, CYLINDER_RADIUS, LENGTH = -1.015, 4.4, 1.15, .20
NODES, WEIGHTS = leggauss(24)


def clip_parameter(distance, edge):
    """Odd C2 parameter, its derivative, and the normalized clipping coordinate."""
    x = np.asarray(distance, dtype=float)
    t = np.clip((np.abs(x)-edge)/WIDTH, 0., 1.)
    v = np.where(t <= .5, 2*t, 2*t-1)
    step = v*v*(3-2*v)
    primitive = v**3*(1-v/2)
    chi = np.where(t <= .5, 1-1.5*step, -.5*(1-step))
    integral = np.where(t <= .5, t-.75*primitive,
                        .125-.5*(t-.5)+.25*primitive)
    clipped = np.where(np.abs(x) <= edge, np.abs(x), edge+WIDTH*integral)
    return np.copysign(clipped, x), chi, t


def planar_generator(x, edge, rate, alpha):
    x = np.asarray(x, dtype=float)
    d = np.abs(x)
    v = rate*np.minimum(d, edge)
    beta = np.sqrt((1-alpha)*(1+alpha))
    sh = np.sinh(v)
    denominator = np.hypot(1, beta*sh)
    horizontal = (beta*np.arcsinh(beta*sh) + alpha*np.arctan(alpha*sh/denominator))/rate
    vertical = (alpha/rate)*np.log(np.cosh(v))
    def tangent(z):
        param, _, _ = clip_parameter(z, edge)
        dv = alpha*np.tanh(rate*param)
        return np.sqrt((1-dv)*(1+dv)), dv
    for left, right in [(edge, edge+WIDTH/2), (edge+WIDTH/2, edge+WIDTH)]:
        half = np.clip(d-left, 0., right-left)/2
        quadrature = left+half[...,None]*(1+NODES)
        dh, dv = tangent(quadrature)
        horizontal = horizontal + half*np.sum(dh*WEIGHTS,axis=-1)
        vertical = vertical + half*np.sum(dv*WEIGHTS,axis=-1)
    tail = np.maximum(0., d-edge-WIDTH)
    vtail = alpha*np.tanh(rate*edge)
    horizontal += tail*np.sqrt((1-vtail)*(1+vtail))
    vertical += tail*vtail
    p,dp,_ = clip_parameter(x,edge)
    dh,dv = tangent(x)
    ddv = alpha*rate*dp/np.cosh(rate*p)**2
    return np.copysign(horizontal,x),vertical,dh,dv,-dv*ddv/dh,ddv


def cartesian(x,y,lam,mirrored=False):
    """XYZ material six-jets ordered X,x,y,xx,xy,yy followed by the outward normal."""
    if not .02 <= lam <= 1:
        raise ValueError("lambda outside [.02,1]")
    x,y=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(y,dtype=float))
    ax,az,ax1,az1,ax2,az2 = planar_generator(x,X_SWITCH,K,lam)
    by,bz,by1,bz1,by2,bz2 = planar_generator(y,Y_SWITCH,BETA,EPS/(BETA*lam))
    o=np.zeros_like(x)
    def vec(a,b,c):
        return np.stack((a,b,c),axis=-1)
    J=np.stack((vec(ax,by,az+bz),vec(ax1,o,az1),vec(o,by1,bz1),
                vec(ax2,o,az2),vec(o,o,o),vec(o,by2,bz2)),axis=-2)
    n=-np.cross(J[...,1,:],J[...,2,:])
    n/=np.linalg.norm(n,axis=-1,keepdims=True)
    if mirrored:
        J[...,2]*=-1
        J[...,0,2]+=2*HEIGHT
        n[...,2]*=-1
    return J,n


def rim_chart(s,u,lam,mirrored=False):
    """s=1 is the physical rim, .98<=s<=1 is a whole intrinsically flat annulus."""
    s,u=np.broadcast_arrays(np.asarray(s,dtype=float),np.asarray(u,dtype=float))
    c,t=np.cos(u),np.sin(u)
    v,w=c/X_RADIUS,t/Y_RADIUS
    vp,wp=-t/X_RADIUS,c/Y_RADIUS
    m=POWER
    h=v**m+w**m
    hp=m*(v**(m-1)*vp+w**(m-1)*wp)
    hpp=m*((m-1)*(v**(m-2)*vp**2+w**(m-2)*wp**2)-h)
    radius=h**(-1/m)
    slope=-hp/(m*h)
    dr=radius*slope
    ddr=radius*(slope*slope+(hp/h)**2/m-hpp/(m*h))
    x,y=radius*c,radius*t
    xp,yp=dr*c-radius*t,dr*t+radius*c
    xpp,ypp=ddr*c-2*dr*t-x,ddr*t+2*dr*c-y
    base,n=cartesian(s*x,s*y,lam,mirrored)
    F,Fx,Fy,Fxx,_,Fyy=np.moveaxis(base,-2,0)
    def scale(a,b):
        return a[...,None]*b
    Fs=scale(x,Fx)+scale(y,Fy)
    turn=scale(xp,Fx)+scale(yp,Fy)
    Fu=scale(s,turn)
    Fss=scale(x*x,Fxx)+scale(y*y,Fyy)
    Fsu=turn+scale(s*x*xp,Fxx)+scale(s*y*yp,Fyy)
    Fuu=scale(s*xpp,Fx)+scale(s*ypp,Fy)+scale((s*xp)**2,Fxx)+scale((s*yp)**2,Fyy)
    return np.stack((F,Fs,Fu,Fss,Fsu,Fuu),axis=-2),n


def cylinder(s,u):
    """Signed s in [-L,L], upward half [-L,0]; the normal points radially outward."""
    s,u=np.broadcast_arrays(np.asarray(s,dtype=float),np.asarray(u,dtype=float))
    c,t=np.cos(u),np.sin(u)
    o=np.zeros_like(u)
    def vec(a,b,c):
        return np.stack((a,b,c),axis=-1)
    A=CYLINDER_RADIUS
    n=vec(c,-t,o)
    J=np.stack((vec(A*c,OFFSET-A*t,HEIGHT-s),vec(o,o,-np.ones_like(o)),
                vec(-A*t,-A*c,o),vec(o,o,o),vec(o,o,o),-A*n),axis=-2)
    return J,n
