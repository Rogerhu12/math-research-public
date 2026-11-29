#!/usr/bin/env python3
"""Use the true physical 3-by-2 tangent frame with any frozen SPD 2-by-2 metric.

For two grids make one Grid(V,U,g) per grid. Their line(dV,dU) outputs go to
line.alpha_candidates(tables,old_peaks). The rows from supports are covectors
of the ORIGINAL V,U and can contract an arbitrary dense or sparse physical
coefficient Jacobian. No change of the material metric or coordinate gauge.
"""
import importlib.util
from pathlib import Path

import numpy as np


def module(stem):
    path=Path(__file__).resolve().parent/(stem+'.py')
    spec=importlib.util.spec_from_file_location(stem,path)
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


line=module('3f95_short_arc_stretch_line')
spectral=module('3f95_short_arc_frozen_spectral')
frames=module('3f95_short_arc_frame_projection')


class Sites:
    @staticmethod
    def sites(v,top):
        flat=np.asarray(v).ravel()
        n=min(len(flat),top)
        if n<1:
            raise ValueError('Require a positive number of sampled supporting planes')
        idx=np.argpartition(flat,len(flat)-n)[-n:]
        return list(zip(*np.unravel_index(idx,v.shape)))


class Grid:
    def __init__(self,V,U,g):
        V,U=np.asarray(V),np.asarray(U)
        if V.shape!=U.shape or V.ndim!=3 or V.shape[-1]!=3:
            raise ValueError('Need actual physical V,U of shape (T,J,3)')
        self.shape=V.shape[:2]
        data=np.asarray(g)
        if data.shape in ((self.shape[0],3),(*self.shape,3)):
            E,F,G=np.moveaxis(data,-1,0)
            data=np.stack((np.stack((E,F),axis=-1),np.stack((F,G),axis=-1)),axis=-2)
        if data.shape==(self.shape[0],2,2):
            data=data[:,None]
        self.g=np.broadcast_to(data,(*self.shape,2,2))
        if not np.isfinite(self.g).all() or not np.array_equal(self.g[...,0,1],self.g[...,1,0]):
            raise ValueError('The supplied fixed metric must be finite and symmetric')
        C=np.linalg.cholesky(self.g)
        self.w00=1/C[...,0,0]
        self.w11=1/C[...,1,1]
        self.w01=-C[...,1,0]*self.w00*self.w11
        self.V,self.U=V,U
        self.identity=np.ones((self.shape[0],2))
        self.v,self.w=self.white(V,U)
        self.polar=spectral.polar_columns(self.v,self.w,self.identity)
        self.relative=(np.stack([self.v,self.w],axis=-1).swapaxes(-1,-2)
                       @np.stack([self.v,self.w],axis=-1)-np.eye(2))
        self.peak=float(np.max(abs(np.linalg.eigvalsh(self.relative))))

    def _weights(self,ndim):
        ext=(Ellipsis,)+(None,)*(ndim-2)
        return self.w00[ext],self.w01[ext],self.w11[ext]

    def white(self,V,U):
        """Multiply [V U] by C^{-T}, also for (T,J,3,nparam) Jacobian columns."""
        V,U=np.asarray(V),np.asarray(U)
        if V.shape!=U.shape or V.shape[:2]!=self.shape:
            raise ValueError('Wrong physical grid or variation shape')
        a,b,d=self._weights(V.ndim)
        return a*V,b*V+d*U

    def pull(self,p,q):
        """Map covectors [p q] back by right multiplication by C^{-1}."""
        p,q=np.asarray(p),np.asarray(q)
        if p.shape!=q.shape or p.shape[:2]!=self.shape:
            raise ValueError('Wrong covector grid')
        a,b,d=self._weights(p.ndim)
        return a*p+b*q,d*q

    def line(self,dV,dU):
        return line.polynomials(self.v,self.w,*self.white(dV,dU),self.identity)

    def frame(self,goal):
        """Clipping residuals and defect, with Euclidean least-squares gradient pulled back."""
        rv,rw,defect=frames.frame_residual(self.v,self.w,goal)
        p,q=self.pull(rv,rw)
        return rv,rw,defect,p,q

    def supports(self,dV,dU,goal,top,rotate=True):
        dv,du=self.white(dV,dU)
        if rotate:
            new=spectral.polar_columns(self.v+dv,self.w+du,self.identity)
            polar=(self.v,self.w,new[2],new[3])
        else:
            polar=self.polar
        original=[]
        for side,i,j,key,p,q,h in spectral.stretch_separators(
                Sites,self,polar,self.identity,dv,du,goal,top):
            pv=self.w00[i,j]*p+self.w01[i,j]*q
            pu=self.w11[i,j]*q
            original.append((side,i,j,key,pv,pu,h))
        return original


def self_test():
    rng=np.random.default_rng(363)
    shape=(4,7)
    A=rng.normal(size=(*shape,3,2))
    B=rng.normal(size=(*shape,2,2))
    g=np.swapaxes(B,-1,-2)@B+np.eye(2)*.47
    g[...,0,1]=g[...,1,0]
    V,U=A[...,0],A[...,1]
    grid=Grid(V,U,g)
    delta=rng.normal(size=A.shape)
    dV,dU=delta[...,0],delta[...,1]
    # Compare every physical generalized eigenvalue through an independently
    # constructed symmetric square root. This includes large off-diagonal G.
    v,Q=np.linalg.eigh(g)
    W=(Q*(v**-.5)[...,None,:])@Q.swapaxes(-1,-2)
    tb=grid.line(dV,dU);err=0.
    for alpha in (-.68,0.,.11,1.,2.4):
        moved=(A+alpha*delta)@W
        true=np.max(abs(np.linalg.eigvalsh(moved.swapaxes(-1,-2)@moved-np.eye(2))))
        observed=line.score(tb,alpha)[0]
        err=max(err,abs(true-observed)/max(true,1.))
    vhat,uhat=grid.white(dV,dU)
    p,q=rng.normal(size=(2,*V.shape))
    a,b=grid.pull(p,q)
    adj=float(abs(np.sum(p*vhat+q*uhat)-np.sum(a*dV+b*dU)))
    zeta=grid.supports(dV,dU,.06,2,True)
    upper=next(t for t in zeta if t[0]=='upper')
    i,j=upper[1:3]
    physical=float(upper[4]@dV[i,j]+upper[5]@dU[i,j]-upper[6])
    predicted=float(np.linalg.svd((A[i,j]+delta[i,j])@W[i,j],compute_uv=False)[0]-np.sqrt(1.06))
    support=abs(physical-predicted)
    if err>2e-13 or adj>3e-13 or support>3e-13:
        raise ArithmeticError(('Full physical Gram adapter failed',err,adj,support))
    return dict(full_gram_eigenvalue_relative=err,physical_covector_adjoint_error=adj,
                rotated_exact_upper_support_error=support)


if __name__=='__main__':
    import json
    print(json.dumps(self_test(),allow_nan=False))
