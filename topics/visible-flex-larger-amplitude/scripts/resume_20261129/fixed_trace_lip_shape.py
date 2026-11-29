"""Fixed spherical trace of R855 and exact preallocated circular mass and vector primitives."""
import numpy as np
from numpy.polynomial.chebyshev import chebvander
import density_lip_controls as old
from density_lip_moment import Arc as LinearArc

L=.90
H=.47
R=.17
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


def trace(s,theta):
    phi,ps,eta,es=old.base_angles(s,theta)
    p=np.cos(phi);q=np.sin(phi);c=np.cos(eta);h=np.sin(eta)
    T=np.stack((p,q*c,q*h),axis=-1)
    ts=np.stack((-q*ps,p*c*ps-q*h*es,p*h*ps+q*c*es),axis=-1)
    return T,ts,np.hypot(ps,q*es)


def primitive(s,theta):
    phi,_,eta,_=old.base_angles(s,theta)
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
