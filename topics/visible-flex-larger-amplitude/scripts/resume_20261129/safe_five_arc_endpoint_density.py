"""Positive scalar densities for the true five-arc mass and three spatial moments.

All exact nodal sums use the original trapezoidal weights. Four broadened
positive distributions provide a real endpoint solve. Their columns are
measured on the actual trace. The original full six-direction entropy solve
remains available when the smaller four-corner cone does not contain the target.
"""
import numpy as np
import safe_five_arc_endpoint_cone as cone
import mixed_type_lip_moment as prior

def solve(A,rhs):
    return np.linalg.solve(A,rhs[...,None])[...,0]

def moment(T):
    return np.concatenate((np.ones(T.shape[:-1]+(1,),dtype=T.dtype),T),axis=-1)

def positive(s,w,T,W,goal,curve,length,details=False):
    mass=length-curve.full_mass;remaining=goal-curve.full_vector
    rhs=np.column_stack((mass,remaining))
    F=moment(T)
    anchors=np.array([np.flatnonzero(s==a)[0] for a in (0.,1.,.38,.62)])
    ideal=np.zeros((len(s),4));ideal[anchors,np.arange(4)]=1/w[anchors]
    kernels=np.exp(-((s[:,None]-s[anchors][None,:])/.055)**2)
    kernels/=np.sum(w[:,None]*kernels,axis=0)
    base=F[anchors].transpose(1,2,0)
    native=solve(base,rhs)
    G=np.einsum("n,nk,nqi->qik",w,kernels,F,optimize=True)
    E=np.linalg.solve(base,G-base)
    scaled=E*native[:,None,:]/native[:,:,None]
    # Infinity norm <= 2*Frobenius norm in dimension four. If eta*||E||<.4
    # in native barycentric units then new masses are >= 1/3 of the old ones.
    norm2=2*np.sqrt(1.e-26+np.sum(scaled*scaled,axis=(1,2)))
    eta=.8/(1+2*norm2)
    k=ideal[:,None,:]+(kernels-ideal)[:,None,:]*eta[None,:,None]
    B=base+(G-base)*eta[:,None,None]
    u=solve(B,rhs)
    if np.any(u.real<=0):raise ArithmeticError("the four physical endpoint masses lost positivity after window broadening")
    bounded=24*np.tanh(W/24)
    raw=np.exp(bounded);P=raw/np.sum(w[:,None]*raw,axis=0)
    h=P*mass[None,:];v=solve(B,np.einsum("n,nq,nqi->qi",w,h,F,optimize=True))
    r=v/u;sm=cone.positive_part(r-1)
    denominator=1+np.sum(sm,axis=-1);alpha=1/denominator
    # c_i=u_i-alpha*v_i in a sum of strictly positive quantities, including
    # for a nearly singular target. No negative or zero mass is replaced.
    c=np.empty_like(u)
    for i in range(4):
        others=[j for j in range(4) if j!=i]
        c[:,i]=u[:,i]*alpha*(cone.positive_part(1-r[:,i])+np.sum(sm[:,others],axis=-1))
    p=h*alpha[None,:]+np.einsum("nqi,qi->nq",k,c,optimize=True)
    if np.any(p.real<=0) or not np.all(np.isfinite(p)):
        raise ArithmeticError("the positive physical residual density is outside the finite representable range")
    if not details:return p
    stats=dict(B=B,u=u,k=k,v=v,r=r,alpha=alpha,P=P,h=h,F=F,w=w,
               filter_derivative=1-np.tanh(W/24)**2,
               slope=.5*(1+(r-1)/np.sqrt((r-1)**2+.0001)),
               broadening=eta,corner_mass=c)
    return p,stats

class Density:
    def __init__(self,s,w,T,W,speed,goal,parameters,central,theta_ref,active):
        return prior.shared_density_init(cone, positive, prior, self, s, w, T, W, speed, goal, parameters, central, theta_ref, active)

    def forward(self,unused,dW,other):
        out=np.empty_like(dW);a=self.active
        if self.data is not None:
            d=self.data;prob=d["w"][:,None]*d["P"]
            v=dW[:,a]*d["filter_derivative"]
            dh=d["h"]*(v-np.sum(prob*v,axis=0))
            dv=solve(d["B"],np.einsum("n,nq,nqi->qi",d["w"],dh,d["F"],optimize=True))
            da=-d["alpha"]**2*np.sum(d["slope"]*dv/d["u"],axis=-1)
            dc=-d["alpha"][:,None]*dv-da[:,None]*d["v"]
            out[:,a]=d["alpha"]*dh+da*d["h"]+np.einsum("nqi,qi->nq",d["k"],dc,optimize=True)
        if self.prior is not None:out[:,~a]=self.prior.forward(None,dW[:,~a],None)
        return out

    def transpose(self,force):
        a=self.active;out=np.empty_like(force)
        if self.data is not None:
            d=self.data;f=force[:,a]
            kf=np.einsum("nqi,nq->qi",d["k"],f,optimize=True)
            c=np.sum(f*d["h"],axis=0)-np.sum(kf*d["v"],axis=-1)
            dual=d["alpha"][:,None]*kf+(d["alpha"]**2*c)[:,None]*d["slope"]/d["u"]
            dual=solve(d["B"].transpose(0,2,1),dual)
            hf=d["alpha"]*f-d["w"][:,None]*np.einsum("nqi,qi->nq",d["F"],dual,optimize=True)
            a1=hf*d["h"];out[:,a]=d["filter_derivative"]*(a1-d["w"][:,None]*d["P"]*np.sum(a1,axis=0))
        if self.prior is not None:out[:,~a]=self.prior.transpose(force[:,~a])[1]
        return None,out,None

    def parameter_change(self,shifted,Tc,W,goal,central,increment):
        return prior.shared_density_parameter_change(cone, positive, self, shifted, Tc, W, goal, central, increment)
