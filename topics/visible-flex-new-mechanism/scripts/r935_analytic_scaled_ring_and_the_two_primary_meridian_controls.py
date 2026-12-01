"""Analytic two-curvature ring profile, separate central coordinates, and three fixed discrete Sturm levels."""
from itertools import combinations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.linalg import eigh_tridiagonal
from scipy.special import expit

from r935_four_even_height_spectral_coordinates_near_the_double_octic import Grid


def ring_values(u,z,eps,L,N):
    # log gamma=-2*clip(log R,-L,0) in the sharp limit; b=1 and a=exp(-L).
    def data(t):
        a=2*N*(t+L);b=2*N*t
        log_gamma=2*L+(np.logaddexp(0,b)-np.logaddexp(0,a))/N
        return np.exp(log_gamma),1+2*(expit(b)-expit(a))
    target=np.log(u/eps)
    lo=min(-3.,float(target.min()-L-1.));hi=max(2.,float(target.max()+1.))
    n=max(768,int(np.ceil((hi-lo)*160)))
    tt=np.linspace(lo,hi,n)
    def derivative(t,x):return 2*(data(t)[0]-x)
    avg=solve_ivp(derivative,(lo,hi),[np.exp(2*L)],method='DOP853',t_eval=tt,
                  rtol=3.e-13,atol=5.e-15).y[0]
    # s^2/R^2=(2/R^2)integral_0^R r gamma(r)dr. Positive gamma makes this inversion monotone.
    t=PchipInterpolator(tt+.5*np.log(avg),tt,extrapolate=False)(target)
    gamma,kappa=data(t);D=np.exp(2*(target-t))/gamma
    logv=t-target
    d1=-z*(D-1)
    d2=z*z*D*(2-(1+kappa)*D)-u*u*(D-1)
    if not np.all(np.isfinite(logv+d1+d2)):raise ArithmeticError('unresolved scaled radius inversion')
    return logv,d1,d2


class RingGrid(Grid):
    def base_indices(self):
        ids=[self.closest(j) for j in (3,13)]
        j=5
        eig=eigh_tridiagonal(self.diagonal(j),self.off,select='i',select_range=(0,14),
                              lapack_driver='stebz',eigvals_only=True,check_finite=False)
        if ids[0]!=0 or eig[-1]<0:raise ArithmeticError('unexpected static spectral ordering')
        ids.append(int(np.count_nonzero(eig<0)))
        grads=np.array([self.mode(j,i)[2] for j,i in zip((3,13),ids[:2])])
        pool=list(combinations(range(min(6,len(self.basis))),2))
        pair=max(pool,key=lambda p:abs(np.linalg.det(grads[:,list(p)])))
        return ids,list(pair)

    def apply_ring(self,par,pair,eps,N,with_derivative):
        c=np.zeros(len(self.basis));c[pair]=par[:2]
        self.set(c)
        l=self.l.copy();old2=self.potential-l*l
        logv,w1,w2=ring_values(self.u,self.z,eps,par[2],N)
        self.V*=np.exp(logv);self.l+=w1
        self.potential=old2+w2+self.l*self.l
        self.rho=self.u*self.V;self.rhox=self.rho*(self.l-self.z)
        base=(self.d2+2*self.l*self.d1)[pair]
        if with_derivative:
            h=2.e-6
            a=ring_values(self.u,self.z,eps,par[2]+h,N)
            b=ring_values(self.u,self.z,eps,par[2]-h,N)
            col=(a[2]-b[2]+2*self.l*(a[1]-b[1]))/(2*h)
            self.dp=np.vstack((base,col))
        else:self.dp=base

    def solve_ring(self,idx,pair,eps,target,par,opt):
        want=np.array([0.,0.,target/24.]);hist=[];modes=[3,13,5]
        def eq(p,grad):
            self.apply_ring(p,pair,eps,opt['sharpness'],grad)
            f,A=self.equations(modes,idx)
            return f-want,A
        for _ in range(opt['iterations']):
            f,A=eq(par,True);norm=np.linalg.norm(f)
            hist.append(float(norm))
            if norm<opt['spectral_tolerance']:break
            d=np.linalg.lstsq(A,-f,rcond=1.e-11)[0]
            scale=max(1.,np.max(np.abs(d)/[.15,.15,.035]))
            d/=scale
            for h in (1.,.5,.25,.125,.0625,.03125,.015625):
                cc=par+h*d
                if not .09<cc[2]<.68 or np.max(np.abs(cc[:2]))>.8:continue
                ff,_=eq(cc,False)
                if np.linalg.norm(ff)<norm:par=cc;break
            else:break
        f,A=eq(par,True)
        return par,dict(target=target,normalized=f.tolist(),norm=float(np.linalg.norm(f)),history=hist,
            eigenvalues=(np.array(want+f)*[8,168,24]).tolist(),singular=np.linalg.svd(A,compute_uv=False).tolist(),
            center_coordinates=pair,parameters=par.tolist())
