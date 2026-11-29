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
        self.s=s;self.w=w;self.active=active
        self.prior=None;self.data=None;ns,nq=W.shape
        self.c=np.zeros((nq,3));self.lam=np.ones(nq)
        self.recovered_angles=0;self.error=0.
        reserve=cone.R
        self.remaining_margin=np.empty(nq);self.residual_density=np.empty_like(W)
        self.exact_reserved_length=np.empty(nq)
        self.minimum_window_mass=None;self.minimum_window_scale=None;self.minimum_free_fraction=None
        self.physical_minimum_singular=np.inf;self.minimum_singular=np.inf
        if np.any(active):
            a=active;trace=cone.Trace(parameters[a])
            p,d=positive(s,w,T[:,a],W[:,a],goal[a],trace,central,True)
            self.data=d;self.residual_density[:,a]=p
            self.exact_reserved_length[a]=trace.full_mass
            mass=central-trace.full_mass;target=(goal[a]-trace.full_vector)/mass[:,None]
            axis=np.array((1.,1.,1/np.sin(theta_ref)))
            self.remaining_margin[a]=mass*cone.original.hull_margin(trace.vertices*axis,target*axis)
            result=np.einsum("n,nq,nqi->qi",w,p,d["F"],optimize=True)
            residual=result-np.column_stack((mass,goal[a]-trace.full_vector))
            self.error=float(np.max(np.linalg.norm(residual,axis=-1)))
            if self.error>1.e-8:raise ArithmeticError("four residual nodal moments did not close to finite accuracy")
            self.minimum_window_mass=float(np.min(d["corner_mass"]))
            self.minimum_window_scale=float(np.min(d["broadening"]))
            self.minimum_free_fraction=float(np.min(d["alpha"]))
            # Actual residual covariances under the physical positive density.
            weights=w[:,None]*p/mass;center=T[:,a]-target[None,:,:]
            cov=np.einsum("nq,nqi,nqj->qij",weights,center,center,optimize=True)
            self.physical_minimum_singular=float(np.min(np.linalg.eigvalsh(cov)))
            self.minimum_singular=float(np.min(np.linalg.eigvalsh(cov*axis[:,None]*axis[None,:])))
        if np.any(~active):
            a=~active;tr=cone.Trace(parameters[a])
            old=prior.Density(T[:,a],W[:,a],speed[:,a],w,goal[a],parameters[a,0],reserve,theta_ref,central,tr)
            self.prior=old;self.c[a]=old.c;self.recovered_angles=old.recovered_angles
            self.error=max(self.error,old.error);self.minimum_singular=min(self.minimum_singular,old.minimum_singular)
            self.physical_minimum_singular=min(self.physical_minimum_singular,old.physical_minimum_singular)
            self.exact_reserved_length[a]=tr.full_mass
            self.residual_density[:,a]=old.residual_density;self.remaining_margin[a]=old.remaining_margin
        if np.min(self.remaining_margin)<=0:raise ArithmeticError("the actual six-waypoint residual hull is nonpositive")
        self.p=reserve*speed+self.residual_density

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
        a=self.active;ans=np.empty_like(W)
        if self.data is not None:
            tr=cone.Trace(shifted[a]);t=Tc[:,a]
            ans[:,a]=positive(self.s,self.w,t,W[:,a],goal[a],tr,central).imag/increment
        if self.prior is not None:
            tr=cone.Trace(shifted[~a])
            ans[:,~a]=self.prior.parameter_column(Tc[:,~a].imag/increment,-tr.full_mass.imag/increment,
                                                   tr.full_vector.imag/increment)
        return ans
