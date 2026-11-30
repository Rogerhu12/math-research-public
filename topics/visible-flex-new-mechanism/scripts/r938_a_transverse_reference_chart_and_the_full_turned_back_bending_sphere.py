"""One reference chart and one finite Cartesian primitive for the flattened and turned-back scale-four sphere."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import (
    profile,START,RAD,MAXANGLE,MUMIN,EPS,S,IS)

LEFT=-.40
RADIUS=.28
RIGHT=LEFT+np.pi*RADIUS+EPS
END=START+RAD*MAXANGLE+EPS

def constant(v):
    v=np.asarray(v,dtype=float);a=np.zeros(v.shape+(6,));a[...,0]=v;return a

def compose(x,f,d,dd):
    a=x*d[...,None];a[...,0]=f
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):a[...,k]+=dd*x[...,i]*x[...,j]
    return a

def prod(x,y):
    a=x*y[...,0,None]+y*x[...,0,None];a[...,0]=x[...,0]*y[...,0]
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):a[...,k]+=x[...,i]*y[...,j]+x[...,j]*y[...,i]
    return a

def sine(x):return compose(x,np.sin(x[...,0]),np.cos(x[...,0]),-np.sin(x[...,0]))
def cosine(x):return compose(x,np.cos(x[...,0]),-np.sin(x[...,0]),-np.cos(x[...,0]))

def smooth(x):
    z=np.clip(x,0.,1.)
    return S(x),30*z*z*(1-z)**2,60*z*(1-z)*(1-2*z)

def initial(u):
    L,P=profile(RAD,MAXANGLE,MUMIN);z=np.clip(u-START,0,L)
    e=MAXANGLE*MUMIN;vel=(np.cos(e),np.sin(e));out=[]
    for k,A in enumerate(P):
        pre=1.-k;post=vel[k]
        f=A(z)-A(0.)+np.minimum(u-START,0.)*pre+np.maximum(u-START-L,0.)*post
        d=np.where(u<START,pre,np.where(u>END,post,A.derivative()(z)))
        dd=np.where((u>START)&(u<END),A.derivative(2)(z),0.)
        out.append((START+f,d,dd) if k==0 else (-1-f,-d,-dd))
    return out

def shoulder_angle(u):
    a=(u-LEFT)/EPS;b=(u-RIGHT+EPS)/EPS
    f=np.where(u<=LEFT,0.,np.where(u>=RIGHT,np.pi,EPS*(IS(a)-IS(b))/RADIUS))
    return f,(S(a)-S(b))/RADIUS,(smooth(a)[1]-smooth(b)[1])/(EPS*RADIUS)

def directions(u,t):
    (_,vx,ax),(_,vz,az)=initial(u)
    speed=np.hypot(vx,vz);vs=(vx*ax+vz*az)/speed
    if t<=.12:
        f=1.-S(t/.12);ang=f*np.arctan2(-vz,vx);da=f*(vz*ax-vx*az)/speed**2
    else:
        f=S((t-.12)/.88);al,ap,_=shoulder_angle(u);ang=f*al;da=f*ap
    cs,sn=np.cos(ang),np.sin(ang)
    v=np.stack((speed*cs-vx,-speed*sn-vz),axis=-1)
    d=np.stack((vs*cs-speed*sn*da-ax,-vs*sn-speed*cs*da-az),axis=-1)
    return v,d

@lru_cache(maxsize=96)
def delta_primitive(t):
    lo=min(LEFT,START);hi=max(END,RIGHT)
    _,old=profile(RAD,MAXANGLE,MUMIN)
    knots=np.unique(np.r_[lo,hi,START+old[0].x,
        np.linspace(LEFT,LEFT+EPS,17),np.linspace(LEFT+EPS,RIGHT-EPS,97),np.linspace(RIGHT-EPS,RIGHT,17)])
    v,d=directions(knots,t)
    A=CubicHermiteSpline(knots,v,d,axis=0).antiderivative()
    return A,lo,hi

def reference_frame(u):
    e=MAXANGLE*MUMIN
    a,b,c=smooth((u+.1)/.6)
    return a*e,b*e/.6,c*e/.6**2

def coordinates(F):
    x,_,z=np.moveaxis(F,-1,0);x0=x[...,0];z0=z[...,0]
    u=x0.copy()
    for _ in range(7):
        (cx,dx,_),(cz,dz,_)=initial(u);v,d,_=reference_frame(u);w=np.tan(v)
        residual=cx+(z0-cz)*w-x0
        den=dx-dz*w+(z0-cz)*(1+w*w)*d
        if np.any(den<=.98):raise ValueError('lost the initial transverse chart')
        if np.max(abs(residual))<2.e-14:break
        u-=residual/den
    (cx,dx,ddx),(cz,dz,ddz)=initial(u);v,d,dd=reference_frame(u);w=np.tan(v)
    res=float(np.max(abs(cx+(z0-cz)*w-x0)))
    if res>1.e-12:raise ValueError('initial transverse inverse residual')
    wd=(1+w*w)*d;wdd=(1+w*w)*(dd+2*w*d*d)
    den=dx-dz*w+(z0-cz)*wd;d2=ddx-ddz*w-2*dz*wd+(z0-cz)*wdd
    U=constant(u)
    for i in (1,2):U[...,i]=(x[...,i]-w*z[...,i])/den
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        U[...,k]=(x[...,k]-w*z[...,k]-d2*U[...,i]*U[...,j]-wd*(U[...,i]*z[...,j]+U[...,j]*z[...,i]))/den
    angle=compose(U,v,d,dd);co=cosine(angle);co0=co[...,0]
    H=prod(z-compose(U,cz,dz,ddz),compose(co,1/co0,-1/co0**2,2/co0**3))
    return U,H,res

def world(F,t,coords=None):
    if not t:return F.copy()
    U,H,_=coordinates(F) if coords is None else coords
    u=U[...,0];A,lo,hi=delta_primitive(float(t));w=np.clip(u,lo,hi);post=directions(np.asarray(hi+1.),t)[0]
    G=A(w)-A(lo)+np.maximum(u-hi,0.)[...,None]*post
    V=np.where((u<lo)[...,None],0.,np.where((u>hi)[...,None],post,A(w,1)))
    D=A(w,2)*((u>lo)&(u<hi))[...,None]
    center=[compose(U,g+G[...,i],d+V[...,i],dd+D[...,i]) for i,(g,d,dd) in enumerate(initial(u))]
    if t<=.12:f=1-S(t/.12);v,d,dd=reference_frame(u)
    else:f=S((t-.12)/.88);v,d,dd=shoulder_angle(u)
    sig=compose(U,f*v,f*d,f*dd)
    return np.stack((center[0]+prod(H,sine(sig)),F[...,1],center[1]+prod(H,cosine(sig))),axis=-1)
