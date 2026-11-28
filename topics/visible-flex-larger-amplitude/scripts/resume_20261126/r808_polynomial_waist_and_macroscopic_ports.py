#!/usr/bin/env python3
"""Fixed smooth two-port reference. x is the long fold coordinate and z is transverse."""
from functools import lru_cache
import numpy as np
from r742_tilted_disk_two_jets import J,unary
from r802_broad_concave_sphere_and_finite_cap_guide import smooth,smoothp,prim,rule,integral

H=3.; W=.70; B=.24; RHO=.205; E=1e-6; L0=RHO*np.pi/2+E; T=L0+.006
MC=(0.,E,L0-E,L0,T)
SC=()

def alpha(u):
    z=np.clip(u,0.,L0);v=np.minimum(z,L0-z);a=E/RHO*prim(v/E)
    return np.where(z<=L0/2,a,np.pi/2-a),smooth(v/E)/RHO,smoothp(v/E)/(E*RHO)*np.sign(L0/2-z)

def mer(u,o):
    def f(t):
        a=alpha(t)[0];return np.stack((np.cos(a),np.sin(a)),axis=-1)
    val=integral(u.v,MC,f,o);a,k,_=alpha(u.v)
    return unary(u,val[...,0],np.cos(a),-k*np.sin(a)),unary(u,val[...,1],np.sin(a),k*np.cos(a))

@lru_cache(maxsize=24)
def end(o):
    p,d=mer(J(np.asarray(T)),o);return B+float(p.v),float(d.v)

def derivatives(beta):
    c,s=np.cos(beta),np.sin(beta)
    return tuple(np.stack((a,b),axis=-1) for a,b in ((-H*c,W*s*(1+3*c*c)),(H*s,W*c*(-5+9*c*c)),
        (H*c,W*s*(5-27*c*c)),(-H*s,W*c*(59-81*c*c))))

def speed(t):return np.hypot(H*np.sin(t),W*np.cos(t)*(-5+9*np.cos(t)**2))

@lru_cache(maxsize=24)
def table(o):
    x=np.linspace(0,2*np.pi,129);g,w=rule(o);h=np.diff(x)/2
    inc=h*(speed(x[:-1,None]+h[:,None]*(1+g))@w)
    return x,np.r_[0.,np.cumsum(inc)],g,w

def arc(t,o):
    x,v,g,w=table(o);t=np.asarray(t);k=np.clip(np.searchsorted(x,t,side='right')-1,0,len(x)-2);h=(t-x[k])/2
    return v[k]+h*(speed(x[k][...,None]+h[...,None]*(1+g))@w)

@lru_cache(maxsize=24)
def quarter(o):return float(arc(np.pi/2,o))

@lru_cache(maxsize=24)
def anchor(o):return float(arc(np.arccos(1.35/H),o))

def section(s,o):
    x,v,g,w=table(o);p=4*quarter(o);sv=np.mod(s.v,p);beta=np.interp(sv,v,x)
    for _ in range(3):beta-=(arc(beta,o)-sv)/speed(beta)
    q,d,dd,ddd=derivatives(beta);v=np.linalg.norm(d,axis=-1);t=d/v[...,None];n=t[...,[1,0]]*np.array([1.,-1.])
    k=np.sum(dd*n,axis=-1)/v**2
    ks=np.sum(ddd*n,axis=-1)/v**3-3*k*np.sum(d*dd,axis=-1)/v**3
    return tuple((unary(s,q[...,j],t[...,j],k*n[...,j]),unary(s,n[...,j],-k*t[...,j],-ks*t[...,j]-k*k*n[...,j])) for j in range(2))

def ref(ch,s,u,o):
    if ch.startswith('cap-'):return s,(1 if ch.endswith('+') else -1)*end(o)[0]+0*s,u
    (x,nx),(z,nz)=section(s,o)
    if ch=='center':return x,u,z
    p,d=mer(u,o);sg=1 if ch.endswith('+') else -1
    return x+d*nx,sg*(B+p),z+d*nz

@lru_cache(maxsize=20)
def cap_samples(i,o):
    n=(700,1200,2000)[i];s=np.linspace(0,2*quarter(o),n);(x,nx),(z,nz)=section(J(s),o);d=end(o)[1]
    x=x.v+d*nx.v;z=z.v+d*nz.v;N=(28,40,58)[i];ss=[];uu=[]
    for a in x[0]+(np.arange(2*N)+.287)*(x[-1]-x[0])/(2*N):
        half=np.interp(a,x,z);k=max(1,int(np.ceil(2*half*N/2.5)));ss.extend([a]*k);uu.extend(-half+2*half*(np.arange(k)+.429)/k)
    return np.asarray(ss),np.asarray(uu)
