"""A new physical fold before the initial cylindrical bend, constructed from the initial Cartesian six-jet."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import (
    S,IS,EPS,field,poles as initial_poles)
from r938_a_large_inclined_upper_pose_and_a_broad_return_with_a_compressed_angular_layer import LargePoseMesh

A=-.40
RHO=.32
ANGLE=.78
B=A+RHO*ANGLE+EPS

def law(u,t):
    def sp(x):
        z=np.clip(x,0,1);return 30*z*z*(1-z)**2
    w=(u-A)/EPS
    q=(u-B+EPS)/EPS
    theta=t*EPS*(IS(w)-IS(q))/RHO
    theta=np.where(u<=A,0.,np.where(u>=B,t*ANGLE,theta))
    return (theta,t*(S(w)-S(q))/RHO,t*(sp(w)-sp(q))/(RHO*EPS))

@lru_cache(maxsize=192)
def differences(t):
    cuts=(A,A+EPS,B-EPS,B)
    knots=np.unique(np.concatenate([np.linspace(a,b,17) for a,b in zip(cuts[:-1],cuts[1:])]))
    th,d,dd=law(knots,t);c=np.cos(th);s=np.sin(th)
    # Construct the velocity difference itself. Every coefficient is exactly zero at t=0.
    components=((-2*np.sin(th/2)**2,-s*d,-c*d*d-s*dd),(s,c*d,-s*d*d+c*dd))
    return tuple(BPoly.from_derivatives(knots,np.stack(x,axis=1)).antiderivative() for x in components)

def turn(u,t):
    u=np.asarray(u,dtype=float);th,d,dd=law(u,t);K=differences(float(t))
    g=[]
    for i,P in enumerate(K):
        end=(-2*np.sin(t*ANGLE/2)**2,np.sin(t*ANGLE))[i]
        z=np.clip(u,A,B);p=P(z)-P(A)+end*np.maximum(u-B,0.)
        v=np.where(u<=A,0.,np.where(u>=B,end,P.derivative()(z)))
        a=np.where((u>A)&(u<B),P.derivative(2)(z),0.)
        g.append((p,v,a))
    return g,th,d,dd

def move(F,t):
    """The one ambient position map and its exact spatial derivatives on this finite primitive."""
    if t==0.:return F.copy()
    x,y,z=F[:,0,:].T;h=z+1
    ((dx,d1,d2),(j,j1,j2)),th,w,ww=turn(x,t)
    sn=np.sin(th);cs=np.cos(th)
    M=np.zeros((len(F),3,3));M[:,1,1]=1.
    M[:,0,0]=1+d1+h*cs*w;M[:,2,0]=-j1-h*sn*w
    M[:,0,2]=sn;M[:,2,2]=cs
    H=np.stack((d2+h*(cs*ww-sn*w*w),np.zeros_like(x),-j2-h*(cs*w*w+sn*ww)),axis=1)
    Mix=np.stack((cs*w,np.zeros_like(x),-sn*w),axis=1)
    Y=np.einsum('nij,nkj->nki',M,F);Y[:,0]=np.stack((x+dx+h*sn,y,-1-j+h*cs),axis=1)
    for k,i,l in ((3,1,1),(4,1,2),(5,2,2)):
        Y[:,k]+=F[:,i,0,None]*F[:,l,0,None]*H+(F[:,i,0,None]*F[:,l,2,None]+F[:,i,2,None]*F[:,l,0,None])*Mix
    return Y

def folded_world(s,p,t):
    return move(field(s,p,0.).reshape(-1,6,3),t)

def poles(t):
    X,N=initial_poles(0.);b=t*ANGLE;c=np.cos(b);s=np.sin(b)
    M=np.array([[c,0,s],[0,1,0],[-s,0,c]])
    # The original lower pole u=0 is strictly downstream of B.
    F=np.zeros((1,6,3));F[0,0]=X[1]
    X[1]=move(F,t)[0,0];N[1]=M@N[1]
    return X,N

class HingeMesh(LargePoseMesh):
    def reference(self,t):
        if t not in self.raw:
            self.raw[t]=folded_world(self.s,self.p,t);self.poles[t]=poles(t)
        return self.raw[t]

    def sample(self,q,t,tau=.2682):
        if t not in self.lower:self.lower[t]=self.reference(t)
        return super().sample(q,t,tau)
