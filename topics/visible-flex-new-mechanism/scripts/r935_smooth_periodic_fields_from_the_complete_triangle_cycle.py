"""Fit one periodic C2 Cartesian position through a full cycle of triangular position solves."""
import numpy as np
from scipy.interpolate import BSpline


def time_modes(b,m):
    return np.stack([f(k*np.asarray(b)) for k in range(1,m+1) for f in (np.sin,lambda x:1-np.cos(x))],axis=-1)


def lift_bank(u):
    t=np.clip((u-1)/3,0.,1.)
    f=1-t**3*(10-15*t+6*t*t);fy=-10*t*t*(1-t)**2
    fyy=-(20/3)*t*(1-t)*(1-2*t);zero=np.zeros_like(f)
    return np.stack((f,fy,zero,fyy,zero,zero),axis=1)


def lift_modes(beta,degree):
    beta=np.asarray(beta)
    # Each component vanishes analytically at every integer multiple of pi.
    # The identities are single periodic functions; no sampled phase is overwritten.
    terms=[]
    for k in range(1,degree+1):
        terms.append(np.sin(k*beta))
        if k%2==0:
            terms.append(2*np.sin((k//2)*beta)**2)
        elif k>1:
            terms.append(2*np.sin(((k+1)//2)*beta)*np.sin(((k-1)//2)*beta))
    return np.stack(terms,axis=-1)


def lift_coeff(beta,c):
    return lift_modes(beta,(len(c)+1)//2)@c


class Fitted:
    def __init__(self,knots,c,lift):
        self.knots=np.asarray(knots);self.c=np.asarray(c);self.m=(self.c.shape[1])//2;self.lift=lift
        self.k=np.arange(self.c.shape[2]);self.cache={}
        self.poly=BSpline(self.knots,self.c,3,axis=0,extrapolate=False)

    def six(self,u,p,b):
        u,p=np.broadcast_arrays(u,p);u=u.ravel();p=p.ravel()
        z=lift_bank(u)[:,:,None]*lift_coeff(b,self.lift);active=np.flatnonzero((u>1)&(u<4))
        if not len(active) or b==0.:return z
        key=(u.tobytes(),p.tobytes(),float(b))
        if key in self.cache:return self.cache[key]
        x,ids=np.unique(u[active],return_inverse=True)
        harmonic=time_modes(float(b),self.m)
        coeff=[np.einsum('t,ytkd->ykd',harmonic,self.poly(x,j)) for j in range(3)]
        for i in range(0,len(active),256):
            jj=active[i:i+256];inv=ids[i:i+256]
            h=np.exp(1j*p[jj,None]*self.k);h[:,1:]*=2
            for l,(j,r) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                z[jj,l]+=np.einsum('nk,nkd->nd',h*(1j*self.k)**r,coeff[j][inv]).real
        if len(self.cache)>26:self.cache.clear()
        self.cache[key]=z;return z


def fit(cycle,residual,cfg,mode):
    time_degree,angular_degree,reg=mode
    if 2*time_degree>=len(cycle.beta) or 2*angular_degree>=len(cycle.p):raise ValueError('undersampled harmonic spaces')
    # Keep the exact zero initial state. Choose a single real periodic trigonometric basis for all space coefficients.
    T=time_modes(cycle.beta,time_degree)
    raw=residual[:,0].mean(axis=1)
    lift=np.linalg.lstsq(lift_modes(cycle.beta,time_degree),raw,rcond=None)[0]
    amplitude=np.array([lift_coeff(v,lift) for v in cycle.beta])
    diff=residual-lift_bank(cycle.y)[None,:,None,0,None]*amplitude[:,None,None,:]
    spec=np.fft.rfft(diff,axis=2)[:,:,:angular_degree+1,:]/len(cycle.p)
    timefit=np.linalg.lstsq(T,spec.reshape(len(T),-1),rcond=None)[0]
    y=cycle.y;Y=timefit.reshape(T.shape[1],len(y),angular_degree+1,3).swapaxes(0,1)
    knots=np.r_[[1.]*4,np.unique(np.r_[np.linspace(1.,4.,cfg['fit_radial']),2.022,2.075,2.16,2.84,2.925,2.978])[1:-1],[4.]*4]
    n=len(knots)-4;B=BSpline(knots,np.eye(n)[:,3:-3],3);A=B(y)
    R=B(y,2);rw=np.sqrt(np.maximum(np.gradient(y),1e-9));A=A*rw[:,None];R=R*rw[:,None]
    co=np.linalg.lstsq(np.vstack((A,reg*R)),np.vstack((Y.reshape(len(y),-1)*rw[:,None],
                               np.zeros((len(y),Y[0].size),dtype=complex))),rcond=None)[0]
    C=np.zeros((n,T.shape[1],angular_degree+1,3),complex)
    C[3:-3]=co.reshape(n-6,T.shape[1],angular_degree+1,3)
    F=Fitted(knots,C,lift)
    allerr=[]
    for j,b in enumerate(cycle.beta):
        actual=F.six(cycle.u,cycle.a,b)[:,0].reshape(len(y),len(cycle.p),3)
        allerr.append(float(np.linalg.norm(actual-residual[j],axis=2).max()))
    return F,dict(modes=list(mode),maximum_position_difference_by_phase=allerr,
                  largest_nodal_position_correction=float(np.linalg.norm(residual,axis=3).max())),dict(knots=knots,coefficients=C,lift=lift)


class Full:
    def __init__(self,base,fields):
        self.base=base;self.fields=fields;self.dim=base.dim+len(fields)
        self.cfg=base.cfg;self.m=base.m;self.temporal=base.temporal
    def six(self,u,p,beta,q,der=False):
        val=self.base.six(u,p,beta,q[:self.base.dim],der)
        if der:Z,J=val
        else:Z=val
        F=np.stack([r.six(u,p,beta) for r in self.fields],axis=-1)
        ret=Z+F@q[self.base.dim:]
        return (ret,np.concatenate((J,F),axis=3)) if der else ret
