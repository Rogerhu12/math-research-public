"""Smooth calculus at every world point and a global hard Enneper material address for q=43/40."""
import numpy as np
from scipy.spatial import cKDTree
class Jet:
    __array_priority__=1000
    def __init__(self,v,g,H):
        self.v=np.asarray(v);self.g=np.asarray(g);self.H=np.asarray(H)
    def __add__(a,b):
        if not isinstance(b,Jet):return Jet(a.v+b,a.g,a.H)
        return Jet(a.v+b.v,a.g+b.g,a.H+b.H)
    __radd__=__add__
    def __neg__(a):return Jet(-a.v,-a.g,-a.H)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return (-a)+b
    def __mul__(a,b):
        if not isinstance(b,Jet):return Jet(a.v*b,a.g*b,a.H*b)
        outer=a.g[:,:,None]*b.g[:,None,:]
        return Jet(a.v*b.v,a.v[:,None]*b.g+b.v[:,None]*a.g,
                   a.v[:,None,None]*b.H+b.v[:,None,None]*a.H+outer+np.swapaxes(outer,1,2))
    __rmul__=__mul__
    def unary(a,v,p,pp):
        return Jet(v,p[:,None]*a.g,p[:,None,None]*a.H+pp[:,None,None]*a.g[:,:,None]*a.g[:,None,:])
    def inv(a):return a.unary(1/a.v,-1/a.v**2,2/a.v**3)
    def __truediv__(a,b):return a*b.inv() if isinstance(b,Jet) else a*(1/b)
    def __rtruediv__(a,b):return a.inv()*b
    def power(a,n):return a.unary(a.v**n,n*a.v**(n-1),n*(n-1)*a.v**(n-2))
    def exp(a):
        v=np.exp(a.v);return a.unary(v,v,v)
    def pick(a,idx):return Jet(a.v[idx],a.g[idx],a.H[idx])
    @staticmethod
    def zeros(n):return Jet(np.zeros(n),np.zeros((n,3)),np.zeros((n,3,3)))
    @staticmethod
    def coords(X):
        g=np.broadcast_to(np.eye(3),(len(X),3,3));H=np.zeros((len(X),3,3))
        return [Jet(X[:,i],g[:,i,:],H) for i in range(3)]

def smooth(x,lo,hi):
    # C4 plateaus, also defined exactly outside both transition endpoints.
    t=np.clip((x.v-lo)/(hi-lo),0,1)
    S=t**5*(126+t*(-420+t*(540+t*(-315+70*t))))
    p=630*t**4*(1-t)**4/(hi-lo)
    pp=2520*t**3*(1-t)**3*(1-2*t)/(hi-lo)**2
    return x.unary(S,p,pp)

Q=43/40
def raw_address(X):
    x,y,z=Jet.coords(X)
    D=9*(x*x+y*y)+12*z*z
    # s is the unique nonnegative root of s(3+s)^2=D, including the regular origin.
    sv=2*np.cosh(np.arccosh(1+D.v/2)/3)-2
    sp=1/(3*(sv+1)*(sv+3));s=D.unary(sv,sp,-6*(sv+2)*sp**3)
    return x,y,z,s
def address(X,radial_width=.09,normal_width=.13):
    # Outside the larger compact support no local division is needed.
    x,y,z,s=raw_address(X);n=len(X);idx=np.flatnonzero(s.v<Q*Q+radial_width+.005)
    out=[Jet.zeros(n) for _ in range(5)]
    if not len(idx):return out
    x,y,z,s=[v.pick(idx) for v in (x,y,z,s)]
    u=3*x/(3+s-2*z);v=3*y/(3+s+2*z)
    w=z-u*u+v*v
    K=(1-smooth(s,Q*Q+.001,Q*Q+radial_width))*(1-smooth(w*w,(.12*normal_width)**2,normal_width**2))
    H=[-v+3*u*u*v-v*v*v,u+u*u*u-3*u*v*v,-4*u*v]
    for target,values in zip(out,[K,w,*H]):
        target.v[idx]=values.v;target.g[idx]=values.g;target.H[idx]=values.H
    return out
def hard_parameters(X):
    x,y,z,s=raw_address(X)
    a=3+s.v-2*z.v;b=3+s.v+2*z.v
    return s.v,3*x.v/np.where(abs(a)>.015,a,np.inf),3*y.v/np.where(abs(b)>.015,b,np.inf)
def hard_cart(u,v):
    return np.stack([u-u**3/3+u*v*v,v+u*u*v-v**3/3,u*u-v*v],-1)
def hard_native(a,b):
    X=hard_cart(a,b);one=np.ones_like(a);zero=0*a
    Xu=np.stack([one-a*a+b*b,2*a*b,2*a],-1);Xv=np.stack([2*a*b,one+a*a-b*b,-2*b],-1)
    Xuu=np.stack([-2*a,2*b,2*one],-1);Xuv=np.stack([2*b,2*a,zero],-1);Xvv=np.stack([2*a,-2*b,-2*one],-1)
    return np.stack([X,Xu,Xv,Xuu,Xuv,Xvv],axis=-2)
def native_normal(a,b):
    z=np.stack([-2*a,2*b,1-a*a-b*b],-1);return z/(1+a*a+b*b)[...,None]
def tangent_gauge(W):
    # Conformal Cartesian hard chart rescaled into geodesic coordinates at each source material point.
    T=W[:,1:3];e=T/np.linalg.norm(T,axis=-1)[...,None]
    N=np.cross(e[:,0],e[:,1]);ff=np.linalg.norm(T[:,0],axis=-1)**2
    h=np.einsum('ni,nki->nk',N,W[:,3:])/ff[:,None]
    return np.concatenate([W[:,0:1],e,h[:,:,None]*N[:,None,:]],axis=1),N

def relative_field(X,entropy,warm):
    """The same explicit C4 defining function on both hard and free space, with true spatial Hessians."""
    K,w,*_=address(X,radial_width=.068,normal_width=.105);active=K.v<1.-1e-15
    n=len(X);ef=Jet.zeros(n);mu=warm.copy()
    if np.any(active):
        q=entropy.evaluate(X[active],warm[active])
        ef.v[active]=q['value'];ef.g[active]=q['gradient'];ef.H[active]=q['hessian'];mu[active]=q['mean']
        residual=float(np.max(q['mean_residual']));bad=sum(s!='converged' for s in q['status'])
    else:residual=0.;bad=0
    # Positive hard factor one is deliberately fixed. The coordinate w itself is an exact regular defining
    # function on the hard chart. Both the hard and the free values and their derivatives enter the blend.
    F=(1-K)*ef+K*w
    return F,mu,dict(entropy_residual=residual,unconverged=bad)
def project_relative(X,entropy,warm):
    X=np.array(X,dtype=float,copy=True);records=[]
    for k in range(13):
        f,warm,info=relative_field(X,entropy,warm)
        records.append([float(abs(f.v).max()),float(np.linalg.norm(f.g,axis=-1).min()),info])
        if abs(f.v).max()<1e-10:break
        g2=np.einsum('ni,ni->n',f.g,f.g);assert np.min(g2)>.025
        step=f.g*(f.v/g2)[:,None];d=np.linalg.norm(step,axis=-1)
        X-=step*np.minimum(1,.035/np.maximum(d,1e-30))[:,None]
    assert abs(f.v).max()<3e-8,(abs(f.v).max(),records)
    return X,f,warm,records
