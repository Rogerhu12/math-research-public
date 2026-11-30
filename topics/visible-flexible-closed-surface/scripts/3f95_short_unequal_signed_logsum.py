"""Smooth signed-spectrum pricing of genuine coupled position derivatives."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp

HERE=Path(__file__).resolve().parent
p=HERE/'3f95_short_unequal_free_grip_two_moments.py'
sp=importlib.util.spec_from_file_location('two_moments',p);M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
J=M.J


def density(row,tau):
    a,b,c=row.T
    u=(a+c)/2;v=(a-c)/2;r=np.hypot(v,b)
    w=np.logaddexp(tau*u,-tau*u)+np.logaddexp(tau*r,-tau*r)
    s=logsumexp(w)
    weights=np.exp(w-s)
    du=weights*np.tanh(tau*u)
    dr=weights*np.divide(np.tanh(tau*r),r,out=np.full_like(r,tau),where=r>0.)
    cov=np.column_stack(((du+dr*v)/2,dr*b,(du-dr*v)/2))
    return (s-np.log(4*len(w)))/tau,cov


def exchange(F,Jc,steps=28):
    f=F*1e6
    j=(Jc*1e6).reshape(-1,Jc.shape[-1]);rms=np.sqrt(np.mean(j*j,axis=0))
    # Optimize in actual derivative scales; the box is still on the physical coefficients.
    scale=1/np.maximum(rms,1e-3);z=np.zeros(j.shape[1])
    bounds=[(-.3/s,.3/s) for s in scale]
    base=float(J.E.spectral(f)[0].max());best=base;chosen=z.copy()
    for tau in (24.,96.,320.,1000.):
        def fun(z):
            x=z*scale
            r=f+(j@x).reshape(f.shape)
            v,cov=density(r,tau)
            grad=j.T@cov.ravel()
            penalty=1e-7*np.mean(x*x)
            return v+penalty,scale*(grad+2e-7*x/len(x))
        out=minimize(fun,z,method='L-BFGS-B',jac=True,bounds=bounds,
                     options=dict(maxiter=100,ftol=4e-14,gtol=1e-11,maxls=25,maxcor=20))
        z=out.x.copy();x=z*scale;delta=(j@x).reshape(f.shape)
        for weight in (1.,.8,.6,.4,.25,.125,.0625,.03125):
            val=float(J.E.spectral(f+weight*delta)[0].max())
            if val<best:chosen=weight*x;best=val
        print(json.dumps(dict(stage='signed_logsum',tau=tau,status=int(out.status),iterations=out.nit,mean=out.fun,
                              parent=base/1e6,segment=best/1e6,hottest=float(J.E.spectral(f+delta)[0].max()/1e6))),flush=True)
    return chosen.reshape(M.SHAPE)


def fixture():
    rng=np.random.default_rng(351)
    r=rng.normal(size=(38,3))*.34;d=rng.normal(size=r.shape);r[3]=[.23,0,.23]
    h=1e-7
    for tau in (24.,320.):
        v,g=density(r,tau)
        fd=(density(r+h*d,tau)[0]-density(r-h*d,tau)[0])/(2*h)
        if abs(fd-np.sum(g*d))>4e-8:raise AssertionError((v,fd,np.sum(g*d)))
    print(json.dumps(dict(fixture='dense signed spectral derivatives including the repeated eigenvalue',ok=True)),flush=True)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--fixture',action='store_true');a.add_argument('--steps',type=int);v=a.parse_args()
    if v.fixture:fixture();M.fixture()
    if v.steps:
        J.exchange=exchange
        M.run(v.steps)
