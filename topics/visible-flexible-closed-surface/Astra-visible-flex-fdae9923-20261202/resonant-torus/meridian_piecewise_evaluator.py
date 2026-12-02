"""Binary64 composite GL32 evaluation of the fixed analytic meridian, one panel per 1/32."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from functools import lru_cache

_nodes,_weights=leggauss(32)
def derivatives(x):
    x=np.asarray(x,dtype=float);left=x<=.5
    v=np.where(left,2*np.pi*x,np.pi*(2*x-1))
    f=np.where(left,-.5014824793677607,.7931279734076653);k=np.where(left,.06410821791077513,0.)
    s,t=np.sin(v),np.cos(v)
    phi=np.pi*x*x*(3-2*x)+f*s**3+k*s**3*t
    phip=6*np.pi*x*(1-x)+6*np.pi*f*s**2*t+2*np.pi*k*(3*s**2*t**2-s**4)
    speed=1+.1*(np.hypot(phip,.5)-4)
    return speed*np.sin(phi),speed*np.cos(phi)

def integrate_partial(starts,spans):
    xx=starts[:,None]+spans[:,None]*(_nodes+1)/2
    dr,dz=derivatives(xx)
    return spans*(dr@_weights)/2,spans*(dz@_weights)/2
@lru_cache(1)
def prefix():
    starts=np.arange(32,dtype=float)/32
    dr,dz=integrate_partial(starts,np.ones(32)/32)
    return .17+np.r_[0.,np.cumsum(dr)],.061+np.r_[0.,np.cumsum(dz)]
def meridian(y):
    y=np.asarray(y,dtype=float)
    if y.ndim!=1 or np.any((y<0)|(y>1)):raise ValueError('expected one-dimensional meridian parameters in [0,1]')
    cell=np.minimum(np.floor(y*32).astype(int),31);starts=cell/32
    dr,dz=integrate_partial(starts,y-starts)
    r,z=prefix();ry,zy=derivatives(y)
    return r[cell]+dr,z[cell]+dz,ry,zy
def activate():
    import finite_twojet
    finite_twojet.meridian=meridian

if __name__=='__main__':
    r,z,_,_=meridian(np.array([.821,1.]))
    assert max(abs(r-np.array([.512992532417932436853807310394,.498046203274496272338934257216])))<4e-16
    assert max(abs(z-np.array([.151346443034436060032529161394,.010482508596947817771416127278])))<4e-16
    print(r,z)
