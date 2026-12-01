"""Exact coupled Cartesian normal matrix assembled in radial quintic bands.

At each original longitude grid row the two derivative designs use the same
angular Fourier columns.  Contract their three angular/Cartesian Gram blocks
first, and then expand into the at most six supported radial controls.
"""
import argparse
import importlib.util
from pathlib import Path
import json
import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


K=load('3f95_strong_waist_clamped_inner_equator')
Q,W,C=K.Q,K.W,K.C
root2=np.sqrt(2.)


class Operator:
    def __init__(self,length,spans,modes,regularizer):
        self.rad=W.bspline(length,spans)
        self.nrad,self.nang,self.reg=spans-1,2*modes+1,float(regularizer)
        self.block=3*self.nang
        self.count=self.nrad*self.block
        self.ab=np.zeros((min(self.count,6*self.block),self.count))
        self.rhs=np.zeros(self.count)
        self.k=np.r_[0,np.arange(1,modes+1),np.arange(1,modes+1)]
        self.modes=modes
        self.az_weights=np.where(self.k==0,1.,.5)
        self.row,self.col=np.indices((self.block,self.block))
        self.low=self.row>=self.col

    def add(self,s,u,f,vel,transverse,residual,weight):
        u=np.asarray(u);nang=len(u)
        # The diagonal angular bending integral below is the exact periodic
        # quadrature identity on this complete equispaced grid.
        if nang<=2*self.modes or np.max(abs(np.diff(np.unwrap(u))-2*np.pi/nang))>2e-12:
            raise ValueError('expected a full equispaced orientation-resolved circle')
        b0,b1,_=W.fvectors(u,self.modes)
        br,dr,ddr=[self.rad(s,i) for i in range(3)]
        for ix,(rv,rd,rdd,fr,v,w,err,ww) in enumerate(zip(br,dr,ddr,f,vel,transverse,residual,weight)):
            scale=np.sqrt(ww)[:,None]
            def angular(b,z):
                return (b[:,:,None]*z[:,None,:]).reshape(nang,self.block)*scale
            x0,y0=angular(b0,v),angular(b0,w)
            x1,y1=angular(b1,v),angular(b1,w)
            cr=2/fr**2
            ss=4*(x0.T@x0)+cr*(y0.T@y0)
            uu=cr*(x1.T@x1)+4/fr**4*(y1.T@y1)
            su=cr*(y0.T@x1)
            e,m,g=(scale*err).T
            rs=-(2*x0.T@e+root2/fr*y0.T@m)
            ru=-(root2/fr*x1.T@m+2/fr**2*y1.T@g)
            live=np.flatnonzero((rv!=0)|(rd!=0)|(rdd!=0))
            if len(live) and live[-1]-live[0]>=6:
                raise ArithmeticError('quintic support exceeded six controls')
            for i in live:
                i0=i*self.block
                self.rhs[i0:i0+self.block]+=rd[i]*rs+rv[i]*ru
                for j in live[live<=i]:
                    j0=j*self.block
                    gram=rd[i]*rd[j]*ss+rv[i]*rv[j]*uu+rd[i]*rv[j]*su+rv[i]*rd[j]*su.T
                    diag=self.reg*nang*self.az_weights*(rdd[i]*rdd[j]+2*(self.k/fr)**2*rd[i]*rd[j]+(self.k/fr)**4*rv[i]*rv[j])
                    gram.flat[::self.block+1]+=np.repeat(diag,3)
                    if i==j:
                        self.ab[(self.row-self.col)[self.low],(j0+self.col)[self.low]]+=gram[self.low]
                    else:
                        self.ab[i0-j0+self.row-self.col,j0+self.col]+=gram

    def mv(self,x):
        out=self.ab[0]*x
        for d in range(1,len(self.ab)):
            band=self.ab[d,:self.count-d]
            out[d:]+=band*x[:-d]
            out[:-d]+=band*x[d:]
        return out

    def factor(self):
        self.scale=1/np.sqrt(np.maximum(self.ab[0],1e-35))
        band=self.ab.copy()
        for d in range(len(band)):
            band[d,:self.count-d]*=self.scale[d:]*self.scale[:self.count-d]
        # This scalar diagonal after equilibration belongs to the solved
        # system and is included explicitly in residual checks.
        self.damp=1e-12
        band[0]+=self.damp
        self.chol=cholesky_banded(band,lower=True,check_finite=False)

    def inverse(self,rhs):
        if rhs.ndim==1:
            return self.scale*cho_solve_banded((self.chol,True),self.scale*rhs,check_finite=False)
        return self.scale[:,None]*cho_solve_banded((self.chol,True),self.scale[:,None]*rhs,check_finite=False)


def fixture():
    rng=np.random.default_rng(9143)
    op=Operator(1.7,10,3,2e-6)
    s=np.r_[0.,np.linspace(.013,1.68,23),1.7];u=2*np.pi*(np.arange(26)+.37)/26
    f=.7+s**2;v=rng.normal(size=(len(s),len(u),3));w=rng.normal(size=v.shape)
    residual=rng.normal(size=v.shape);weights=.02+rng.random(size=v.shape[:2])
    op.add(s,u,f,v,w,residual,weights)
    b0,b1,b2=W.fvectors(u,op.modes)
    eye=np.eye(3);base=W.bspline(1.7,10)
    def D(a,b):return np.einsum('ri,uj->ruij',base(s,a),b).reshape(len(s),len(u),-1)
    ds,du=D(1,b0),D(0,b1)
    vec=lambda a,b: (a[...,None]*b[:,:,None,:]).reshape(len(s),len(u),-1)
    J=np.stack((2*vec(ds,v),root2*(vec(ds,w)+vec(du,v))/f[:,None,None],
               2*vec(du,w)/f[:,None,None]**2),axis=2)
    J=(J*np.sqrt(weights)[:,:,None,None]).reshape(-1,op.count)
    H=J.T@J
    for a,b,pow,coef in [(2,b0,0,1.),(1,b1,1,2.),(0,b2,2,1.)]:
        mat=(D(a,b)*np.sqrt(op.reg*coef)/f[:,None,None]**pow).reshape(-1,op.count//3)
        H+=np.kron(mat.T@mat,eye)
    rhs=-J.T@(residual*np.sqrt(weights)[...,None]).ravel()
    ray=rng.normal(size=op.count)
    mv=np.linalg.norm(op.mv(ray)-H@ray)/np.linalg.norm(H@ray)
    rr=np.linalg.norm(op.rhs-rhs)/np.linalg.norm(rhs)
    op.factor();answer=op.inverse(rhs)
    raw=op.mv(answer)+op.damp*answer/op.scale**2
    err=np.linalg.norm(raw-rhs)/np.linalg.norm(rhs)
    if max(mv,rr)>5e-13 or err>3e-8:
        raise ArithmeticError((mv,rr,err))
    print(json.dumps(dict(stage='full-return-band-fixture',unknowns=op.count,
          matrix_error=mv,rhs_error=rr,direct_residual=err,storage_bytes=op.ab.nbytes)),flush=True)


if __name__=='__main__':
    fixture()
