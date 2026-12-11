"""Full unmarked distribution of intrinsic area relative to canonical flat torus area."""
import numpy as np
from exact_periods import Periods,gradient,minusdiv


class Distribution:
    def __init__(self,T,p=None):
        self.T=T;self.p=p=Periods(T) if p is None else p
        self.w=p.D[...,0];self.e=np.einsum('...i,...ij,...j->...',self.w,p.C,self.w)
        if float(self.e.min())<=0:raise ArithmeticError('discrete harmonic density must be positive')
        self.E=float(self.e.mean());self.u=np.sqrt(p.density/p.density.mean());self.v=np.sqrt(self.e/self.E)
        self.ratio=(self.u/self.v).ravel();ix=np.argsort(self.ratio);self.breaks=self.ratio[ix]
        u=self.u.ravel()[ix];v=self.v.ravel()[ix]
        weighted=np.stack((u*u,u*v,v*v),axis=-1)/len(ix)
        self.tail=np.vstack((np.cumsum(weighted[::-1],axis=0)[::-1],np.zeros(3)))
        self.affinity=float(np.mean(self.u*self.v))

    def coefficients(self,t):
        return self.tail[np.searchsorted(self.breaks,t,side='right')]

    def order(self,t):
        return float(np.mean(np.maximum(self.u-t*self.v,0.)**2))

    def world_gradient(self,thresholds,factors):
        """One periodic adjoint for any real linear combination of hinge-square integrals."""
        T=self.T;p=self.p;w=self.w
        A=np.zeros_like(self.u);Q=np.zeros_like(self.v)
        for t,g in zip(thresholds,factors):
            h=g*np.maximum(self.u-t*self.v,0.);A+=h*self.u;Q-=t*h*self.v
        alpha=A-A.mean()*self.u**2;gamma=Q/self.e-Q.mean()/self.E
        cw=np.einsum('...ij,...j->...i',p.C,w)
        adj=gradient(p.solve(minusdiv(2*gamma[...,None]*cw,p.k,p.l)),p.k,p.l)
        S=gamma[...,None,None]*(w[...,None]*w[...,None,:])-.5*(adj[...,None]*w[...,None,:]+w[...,None]*adj[...,None,:])
        logvol=alpha+np.einsum('...ij,...ij->...',S,p.C)
        DG=.5*logvol[...,None,None]*p.inverse-p.density[...,None,None]*(p.inverse@S@p.inverse)
        return 2*(DG@T)


def peak(a,b):
    """Exact in the discrete probability model up to floating arithmetic, with all breakpoints and interior extrema."""
    t=np.unique(np.r_[0.,a.breaks,b.breaks]);P=a.coefficients(t)-b.coefficients(t)
    den=P[:,1]+P[:,2];num=P[:,0]+P[:,1]
    u=np.zeros_like(den);np.divide(num,den,out=u,where=den!=0)
    active=(den[:-1]!=0)&(u[:-1]>t[:-1])&(u[:-1]<t[1:])
    candidates=np.r_[t,u[:-1][active]];Q=a.coefficients(candidates)-b.coefficients(candidates)
    y=(Q[:,0]+candidates*(candidates*Q[:,2]-2*Q[:,1]))/(1+candidates)**2
    i=int(np.argmax(abs(y)));s=float(candidates[i])
    direct=(a.order(s)-b.order(s))/(1+s)**2
    if abs(direct-y[i])>3.e-12:raise ArithmeticError('unsorted or inconsistent hinge tails')
    return abs(direct),s,float(np.sign(direct))


def loads(obj,t,sign):
    return obj.world_gradient([t],[sign/(1+t)**2])


def quality(a,b):
    v,t,s=peak(a,b)
    return dict(peak=v,threshold=t,sign=s,affinity=a.affinity,other_affinity=b.affinity)
