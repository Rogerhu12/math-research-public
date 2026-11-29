#!/usr/bin/env python3
"""R846 complete initial reference, flat waist, true arclength, both full signed shoulders and planar disks."""
from functools import lru_cache
import numpy as np
from r742_tilted_disk_two_jets import J,unary
import r808_polynomial_waist_and_macroscopic_ports as original

B=original.B;RHO=original.RHO;E=original.E;L0=original.L0;T=original.T
H=original.H;W=original.W;MC=original.MC;SC=()
smooth=original.smooth;smoothp=original.smoothp;prim=original.prim
alpha=original.alpha;mer=original.mer;end=original.end;rule=original.rule;integral=original.integral
A0=.025;B0=.13

def fp(x):
    v=1-x*x/9;q=x*(5-x*x);q1=5-3*x*x;c=.7/9
    return (c*q/np.sqrt(v),c*(q1/np.sqrt(v)+q*x/(9*v**1.5)),
        c*(-6*x/np.sqrt(v)+(2*q1*x+q)/(9*v**1.5)+q*x*x/(27*v**2.5)))

def flatjet(x,o):
    x=np.asarray(x);u=abs(x);h=B0-A0;q,wt=rule(o)
    xx=np.clip(u,A0,B0);ww=(B0-xx)/2;nodes=xx[...,None]+ww[...,None]*(q+1)
    height=.7*(1+B0**2/3)*np.sqrt(1-B0**2/9)-ww*((smooth((nodes-A0)/h)*fp(nodes)[0])@wt)
    k=np.clip((u-A0)/h,0,1);et=smooth(k);ep=smoothp(k)/h;epp=60*k*(1-k)*(1-2*k)/h**2
    a,b,c=fp(u)
    return height,np.sign(x)*et*a,ep*a+et*b,np.sign(x)*(epp*a+2*ep*b+et*c)

def derivatives(beta,o):
    beta=np.asarray(beta);shape=beta.shape;b=beta.ravel()
    q,d,d2,d3=[a.copy() for a in original.derivatives(b)];idx=abs(q[:,0])<B0
    if np.any(idx):
        x=q[idx,0];y,dy,ddy,d3y=flatjet(x,o);sg=np.sign(np.sin(b[idx]))
        vx=d[idx,0];ax=d2[idx,0];jx=d3[idx,0]
        q[idx,1]=sg*y;d[idx,1]=sg*dy*vx;d2[idx,1]=sg*(ddy*vx**2+dy*ax)
        d3[idx,1]=sg*(d3y*vx**3+3*ddy*vx*ax+dy*jx)
    return tuple(v.reshape(shape+(2,)) for v in (q,d,d2,d3))

def speed(t,o):
    tt=np.asarray(t);sh=tt.shape;a=tt.ravel();co=np.cos(a);si=np.sin(a);x=-3*co
    vx=3*si;vz=.7*co*(-5+9*co*co);use=abs(x)<B0
    if np.any(use):
        u=abs(x[use]);vz[use]=np.sign(si[use]*x[use])*smooth((u-A0)/(B0-A0))*fp(u)[0]*vx[use]
    return np.hypot(vx,vz).reshape(sh)

@lru_cache(maxsize=16)
def table(o):
    ang=np.arccos(-np.array([-B0,-A0,A0,B0])/3)
    x=np.unique(np.r_[np.linspace(0,2*np.pi,129),ang,2*np.pi-ang]);q,w=rule(o);dx=np.diff(x)/2
    return x,np.r_[0,np.cumsum(dx*(speed(x[:-1,None]+dx[:,None]*(1+q),o)@w))],q,w

def arc(t,o):
    x,c,q,w=table(o);t=np.asarray(t);i=np.clip(np.searchsorted(x,t)-1,0,len(x)-2);h=(t-x[i])/2
    return c[i]+h*(speed(x[i][...,None]+h[...,None]*(1+q),o)@w)

@lru_cache(maxsize=16)
def quarter(o):return float(arc(np.pi/2,o))
@lru_cache(maxsize=16)
def anchor(o):return float(arc(np.arccos(1.35/H),o))

def section(s,o):
    x,c,q,w=table(o);v=np.mod(s.v,4*quarter(o));beta=np.interp(v,c,x)
    for _ in range(3):beta-=(arc(beta,o)-v)/speed(beta,o)
    p,d,dd,ddd=derivatives(beta,o);v=np.linalg.norm(d,axis=-1);t=d/v[...,None];j=t[...,[1,0]]*np.array([1.,-1.])
    k=np.sum(dd*j,axis=-1)/v**2
    ks=np.sum(ddd*j,axis=-1)/v**3-3*k*np.sum(d*dd,axis=-1)/v**3
    return tuple((unary(s,p[...,i],t[...,i],k*j[...,i]),unary(s,j[...,i],-k*t[...,i],-ks*t[...,i]-k*k*j[...,i])) for i in range(2))

def ref(ch,s,u,order):
    if ch.startswith('cap-'):return s,(1 if ch.endswith('+') else -1)*end(order)[0]+0*s,u
    (x,nx),(z,nz)=section(s,order)
    if ch=='center':return x,u,z
    p,d=mer(u,order);sg=1 if ch.endswith('+') else -1
    return x+d*nx,sg*(B+p),z+d*nz

@lru_cache(maxsize=12)
def cap_samples(i,o):
    n=(700,1200,2000)[i];s=np.linspace(0,2*quarter(o),n);(x,j),(z,k)=section(J(s),o);d=end(o)[1]
    x=x.v+d*j.v;z=z.v+d*k.v;N=(28,40,58)[i];ss=[];uu=[]
    for a in x[0]+(np.arange(2*N)+.287)*(x[-1]-x[0])/(2*N):
        half=np.interp(a,x,z);m=max(1,int(np.ceil(2*half*N/2.5)));ss.extend([a]*m);uu.extend(-half+2*half*(np.arange(m)+.429)/m)
    return np.asarray(ss),np.asarray(uu)
