"""Globally interior exponential arclength moments and their implicit forward/transpose derivatives."""
import numpy as np
from density_lip_controls import L


def dot(a,b):
    return np.sum(a*b,axis=-1)


class Density:
    def __init__(self,T,log_base,speed,w,D,theta,radius):
        self.w=w[:,None];self.axis=np.array([1.,1.,1./np.sin(theta)])
        self.S=T*self.axis;self.log=log_base;self.m0=radius*speed;self.radius=radius
        self.goal=D*self.axis
        sec=1/np.cos(theta)
        self.faces=np.array(((1.,sec,0.),(-1.,sec,0.),(0.,-sec,1.),(0.,-sec,-1.)))
        self.fb=np.array([1.,1.,0.,0.])
        self.margin=L*self.fb[None,:]-self.goal@self.faces.T
        self.I,self.Q=self.raw_moments(self.m0,self.S)
        ratio=(self.I[:,None]*self.fb-self.Q@self.faces.T)/self.margin
        # This smooth reserve multiplier is exactly one whenever every full
        # radius budget leaves a fixed margin. All other cases retain their
        # actual reduced radius and report it. The three moments stay exact.
        d=.001
        x=ratio-1+d/2
        u=np.clip(x/d+.5,0.,1.)
        h=np.where(x<=-d/2,0.,np.where(x>=d/2,x,d*u**4*(2.5-3*u+u*u)))
        hp=u**3*(10+u*(-15+6*u))
        fac=1+h
        self.lam=1/np.prod(fac,axis=1)
        self.dlog=-hp/(fac*self.margin)
        self.m=self.m0*self.lam[None,:]
        I,Q=self.raw_moments(self.m,self.S)
        self.M=L-I
        if np.any(self.M<=0):raise ArithmeticError("positive residual length lost")
        self.mu=(self.goal-Q)/self.M[:,None]
        self.remaining_margin=(self.M[:,None]*self.fb-(self.goal-Q)@self.faces.T)
        if np.min(self.remaining_margin)<=0:raise ArithmeticError("true remaining moment left its tetrahedron")
        c=np.zeros_like(D)
        for _ in range(70):
            P,mean,cov,cost=self.stats(c)
            err=mean-self.mu
            done=np.linalg.norm(err,axis=1)<2e-12
            if np.all(done):break
            step=np.linalg.solve(cov+np.eye(3)*1e-13,err[...,None])[...,0]
            amp=np.where(done,0.,1.)
            assertive=dot(err,step)
            chosen=c.copy()
            for j in range(20):
                trial=c-amp[:,None]*step
                pn,mn,_,value=self.stats(trial,False)
                improve=(value<=cost-.0001*amp*assertive)|(np.linalg.norm(mn-self.mu,axis=1)<.75*np.linalg.norm(err,axis=1))
                take=(amp>0)&improve
                chosen[take]=trial[take]
                amp[take]=0.;amp[~take]*=.5
                if not np.any(amp>0):break
            c=chosen
        self.c=c;self.P,mean,self.cov,_=self.stats(c)
        self.C=self.S-self.mu[None,:,:]
        self.p=self.m+self.M[None,:]*self.P
        self.error=float(np.max(np.linalg.norm((mean-self.mu)*self.M[:,None]/self.axis,axis=1)))
        if self.error>1e-8:raise ArithmeticError("finite entropy moment solver did not reach the physical endpoint")
        self.minimum_singular=float(np.min(np.linalg.eigvalsh(self.cov)))
        self.physical_minimum_singular=float(np.min(np.linalg.eigvalsh(self.cov/self.axis[None,:,None]/self.axis[None,None,:])))

    def raw_moments(self,m,S):
        return np.sum(self.w*m,axis=0),np.einsum("nq,nqi->qi",self.w*m,S,optimize=True)

    def stats(self,c,covariance=True):
        a=self.log+np.einsum("nqi,qi->nq",self.S,c,optimize=True)
        top=np.max(a,axis=0);v=np.exp(a-top);sums=np.sum(self.w*v,axis=0)
        P=v/sums
        mean=np.einsum("nq,nqi->qi",self.w*P,self.S,optimize=True)
        cen=self.S-mean[None,:,:]
        cov=np.einsum("nq,nqi,nqj->qij",self.w*P,cen,cen,optimize=True) if covariance else None
        return P,mean,cov,top+np.log(sums)-dot(c,self.mu)

    def forward(self,dT,dl,dk):
        S=dT*self.axis;m0=self.radius*dk
        dI,dQ=self.raw_moments(m0,self.S)
        dQ+=np.einsum("nq,nqi->qi",self.w*self.m0,S,optimize=True)
        lam=self.lam*np.sum(self.dlog*(dI[:,None]*self.fb-dQ@self.faces.T),axis=1)
        m=m0*self.lam[None,:]+self.m0*lam[None,:]
        M=-np.sum(self.w*m,axis=0)
        a=dl+np.einsum("qi,nqi->nq",self.c,S,optimize=True)
        rhs=np.einsum("nq,nqi->qi",self.w*self.p,S,optimize=True)
        rhs+=np.einsum("nq,nqi->qi",self.w*(m+self.M[None,:]*self.P*a),self.C,optimize=True)
        dc=-np.linalg.solve(self.cov,(rhs/self.M[:,None])[...,None])[...,0]
        da=a-np.sum(self.w*self.P*a,axis=0)+np.einsum("nqi,qi->nq",self.C,dc,optimize=True)
        return m+self.P*M[None,:]+self.M[None,:]*self.P*da

    def transpose(self,fp):
        mean=np.sum(fp*self.P,axis=0)
        a=self.M[None,:]*self.P*(fp-self.w*mean)
        gc=np.einsum("nq,nqi->qi",a,self.C,optimize=True)
        v=np.linalg.solve(self.cov,(gc/self.M[:,None])[...,None])[...,0]
        h=np.einsum("nqi,qi->nq",self.C,v,optimize=True)
        fm=fp-self.w*(mean+h)
        da=a-self.M[None,:]*self.w*self.P*h
        fS=da[...,None]*self.c[None,:,:]-(self.w*self.p)[...,None]*v[None,:,:]
        lm=np.sum(fm*self.m0,axis=0)*self.lam
        fc=self.dlog*lm[:,None]
        fI=np.sum(fc*self.fb,axis=1)
        fQ=-fc@self.faces
        fm0=fm*self.lam[None,:]+self.w*(fI+np.einsum("nqi,qi->nq",self.S,fQ,optimize=True))
        fS+=(self.w*self.m0)[...,None]*fQ[None,:,:]
        return fS*self.axis,da,self.radius*fm0


class Arc:
    def __init__(self,s,p,l):
        self.s=s
        self.dx=np.diff(s)[:,None]
        seg=self.dx*(p[:-1]+p[1:])/2
        cum=np.vstack((np.zeros((1,p.shape[1])),np.cumsum(seg,axis=0)))
        i=np.stack([np.searchsorted(cum[:,k],l,side="right")-1 for k in range(p.shape[1])],axis=1)
        self.i=i=np.clip(i,0,len(s)-2)
        self.q=q=np.arange(p.shape[1])[None,:]
        length=self.dx[i,0]
        a=p[i,q];b=p[i+1,q]
        target=np.maximum(0.,(l[:,None]-cum[i,q])/length)
        root=np.sqrt(np.maximum(a*a+2*(b-a)*target,0.))
        self.t=t=np.clip(2*target/np.maximum(a+root,1e-300),0.,1.)
        self.sq=s[i]+length*t
        self.pq=a+(b-a)*t
        self.left=length*t*(1-t/2)
        self.right=length*t*t/2

    def integral(self,x):
        y=self.dx[...,None]*(x[:-1]+x[1:])/2
        cum=np.concatenate((np.zeros_like(x[:1]),np.cumsum(y,axis=0)))
        return cum[self.i,self.q]+self.left[...,None]*x[self.i,self.q]+self.right[...,None]*x[self.i+1,self.q]

    def adjoint(self,y):
        n=len(self.s);q=y.shape[1];c=y.shape[-1]
        prefix=np.zeros((n,q,c));out=np.zeros_like(prefix)
        for i,idx in enumerate(self.i):
            x=np.arange(q)
            np.add.at(prefix,(idx,x),y[i])
            np.add.at(out,(idx,x),self.left[i,:,None]*y[i])
            np.add.at(out,(idx+1,x),self.right[i,:,None]*y[i])
        tail=np.cumsum(prefix[::-1],axis=0)[::-1][1:]*self.dx[...,None]/2
        out[:-1]+=tail;out[1:]+=tail
        return out
