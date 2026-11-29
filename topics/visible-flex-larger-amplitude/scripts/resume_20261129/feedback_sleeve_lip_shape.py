"""Actual R863 finite feedback sleeves, stopped central trace and exact allocated vector primitives."""
from math import comb
from functools import lru_cache
import numpy as np
from numpy.polynomial.legendre import leggauss
from numpy.polynomial.chebyshev import chebvander
import density_lip_controls as old
from density_lip_moment import Arc as LinearArc

L=.90
H=.47
R=.17
YAW=.025
BASE=.001
SLEEVE=2*R*YAW+BASE
CENTRAL=L-2*SLEEVE
THETAS={"theta-02":.02,"theta-06":.06,"theta-12":.12}


def size(sp):
    return (2,sp["radial_modes"],1+2*sp["angular_modes"],sp["time_modes"],1)


def lift(z,sp):
    out=np.zeros(size(sp));_,r,a,t,_=z.shape;out[:,:r,:a,:t]=z;return out


def radial(s,n):
    # A constant in s cancels in the normalized residual density.
    return chebvander(2*s-1,n)[...,1:]


def clock(t):
    a,b,c=old.clock(t)
    k=(L-1)/(old.L-1)
    return t+k*(a-t),1+k*(b-1),k*c


def stop(x):
    z=np.clip(x,0.,1.);d=np.minimum(z,1-z)
    # Integral of t^6(1-t)^6, symmetric evaluation at the two ends.
    f=np.zeros_like(d)
    for k in range(7):
        f+=((-1)**k*comb(6,k)/(7+k))*d**(7+k)
    return np.where(z<=.5,12012*f,1-12012*f),12012*(z*(1-z))**6


def central_angles(s,theta):
    a,ap=stop(s/.38);b,bp=stop((s-.38)/.24);c,cp=stop((s-.62)/.38)
    return np.pi/2*(a+c),np.pi/2*(ap+cp)/.38,theta*(1-2*b),-2*theta*bp/.24


def pulse_angle(v):
    v=np.asarray(v);z=np.clip(2*v,0,1)
    first=1-(1-z)**8*(1+8*z);der=144*z*(1-z)**7
    second,dp=stop(2-2*v)
    return YAW*np.where(v<=.5,first,second),YAW*np.where(v<=.5,der,-2*dp)


@lru_cache(maxsize=8)
def nodes(n):
    return leggauss(n)


def pulse(l,level):
    l=np.asarray(l);lo=np.zeros_like(l);hi=np.ones_like(l)
    for _ in range(49):
        v=(lo+hi)/2;g,_=pulse_angle(v)
        m=R*np.where(v<=.5,g,2*YAW-g)+BASE*v
        lo=np.where(m<l,v,lo);hi=np.where(m<l,hi,v)
    v=np.where(l<=0,0.,np.where(l>=SLEEVE,1.,(lo+hi)/2))
    g,_=pulse_angle(v);sin=np.sin(g);cos=np.cos(g)
    f=R*np.where(v<=.5,sin,2*np.sin(YAW)-sin)
    j=R*np.where(v<=.5,1-cos,2*(1-np.cos(YAW))-(1-cos))
    gx,gw=nodes(max(20,round(24*level)))
    for left,right in ((np.zeros_like(v),np.minimum(v,.5)),(.5+np.zeros_like(v),np.maximum(v,.5))):
        rad=(right-left)/2
        angles=pulse_angle((left+rad)[...,None]+rad[...,None]*gx)[0]
        f+=BASE*rad*np.sum(np.cos(angles)*gw,axis=-1)
        j+=BASE*rad*np.sum(np.sin(angles)*gw,axis=-1)
    return f,j,cos,sin


def extra_local():
    ar=np.unique(np.r_[SLEEVE*np.array([0.,.125,.25,.50,.75,.875,1.,1.05]),
                       L-SLEEVE*np.array([0.,.125,.25,.50,.75,.875,1.,1.05])])
    lo=np.zeros_like(ar);hi=np.ones_like(ar)
    for _ in range(50):
        m=(lo+hi)/2;v=clock(m)[0]
        lo=np.where(v<ar,m,lo);hi=np.where(v<ar,hi,m)
    return (lo+hi)/2


def trace(s,theta):
    phi,ps,eta,es=central_angles(s,theta)
    p=np.cos(phi);q=np.sin(phi);c=np.cos(eta);h=np.sin(eta)
    T=np.stack((p,q*c,q*h),axis=-1)
    ts=np.stack((-q*ps,p*c*ps-q*h*es,p*h*ps+q*c*es),axis=-1)
    return T,ts,np.hypot(ps,q*es)


def primitive(s,theta):
    phi,_,eta,_=central_angles(s,theta)
    c=np.cos(theta);v=np.sin(theta)
    left=s<=.38;right=s>=.62
    mass=np.where(left,phi,np.where(right,phi+2*theta,np.pi/2+theta-eta))
    x=np.where(left|right,np.sin(phi),1.)
    y=np.where(left,(1-np.cos(phi))*c,np.where(right,c+2*v-c*np.cos(phi),c+v-np.sin(eta)))
    z=np.where(left,(1-np.cos(phi))*v,np.where(right,v+v*np.cos(phi),v+np.cos(eta)-c))
    return R*mass,R*np.stack((x,y,z),axis=-1)


class Arc(LinearArc):
    # The inherited integral/adjoint act only on the *residual* part. The
    # full preallocated length and position are analytical at every query.
    def __init__(self,s,p,l,theta):
        self.s=s;self.dx=np.diff(s)[:,None];self.q=q=np.arange(p.shape[1])[None,:]
        previous=primitive(s,theta)[0]
        seg=self.dx*(p[:-1]+p[1:])/2
        cum=np.vstack((np.zeros((1,p.shape[1])),np.cumsum(seg,axis=0)))+previous[:,None]
        ix=np.stack([np.searchsorted(cum[:,k],l,side="right")-1 for k in range(p.shape[1])],axis=1)
        self.i=i=np.clip(ix,0,len(s)-2);step=self.dx[i,0];node=s[i]
        a=p[i,q];b=p[i+1,q];goal=l[:,None]-cum[i,q]
        t=np.clip(goal/np.maximum(cum[i+1,q]-cum[i,q],1e-300),0,1)
        lo=np.zeros_like(t);hi=np.ones_like(t)
        for _ in range(30):
            sq=node+step*t;pre=primitive(sq,theta)[0]-previous[i]
            v=pre+step*t*(a+(b-a)*t/2)-goal
            if np.max(abs(v))<3e-14:break
            speed=R*trace(sq,theta)[2]+a+(b-a)*t
            lo=np.where(v<0,t,lo);hi=np.where(v>0,t,hi)
            cand=t-v/np.maximum(step*speed,1e-300)
            t=np.where(abs(v)<1e-14,t,np.where((cand>lo)&(cand<hi),cand,(lo+hi)/2))
        self.t=t;self.sq=node+step*t
        T,ts,speed=trace(self.sq,theta)
        self.true=T;self.ts=ts;self.pre_speed=R*speed
        P,self.pre_pos=primitive(self.sq,theta)
        self.pq=self.pre_speed+a+(b-a)*t
        self.inverse_error=float(np.max(abs(P-previous[i]+step*t*(a+(b-a)*t/2)-goal)))
        self.left=step*t*(1-t/2);self.right=step*t*t/2
