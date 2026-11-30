"""Reweight authentic near-cuff spectral overshoots in a full Cartesian position solve."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr

HERE=Path(__file__).resolve().parent


def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


full=module("3f95_short_toroidal_full_metric_lsmr")
RAW_SITE=1.5/352


def norm(a):
    x,y,z=np.moveaxis(a,-1,0)
    return abs((x+z)/2)+np.hypot((x-z)/2,y/np.sqrt(2))


def tangent_adjoint(j,pv,pu):
    radial=j.pack(j.even_t(pv[:,:,0]),j.odd_t(pv[:,:,1]),j.even_t(pv[:,:,2]))
    r,t,z=j.odd_t(pu[:,:,0]),j.even_t(pu[:,:,1]),j.odd_t(pu[:,:,2])
    angular=j.pack(-j.freq*r+t,-r+j.freq*t,-j.freq*z)
    return j.rs.T@radial+j.r.T@angular


class Guarded:
    def __init__(self,jac,pre,weights,penalty):
        self.j,self.pre=jac,pre
        self.w=weights[:,:,None]
        self.vp=penalty[:,:,None]/np.sqrt(jac.e)[:,:,None]
        self.up=penalty[:,:,None]/np.sqrt(jac.g)[:,:,None]
        self.shape=jac.v.shape
        self.op=LinearOperator((3*jac.v.size,int(np.prod(jac.shape))),matvec=self.mv,rmatvec=self.rmv,dtype=float)

    def mv(self,x):
        j=self.j
        dv,du=j.tangents(self.pre.apply(x.reshape(j.shape)))
        strain=np.stack((2*j.dot(j.v,dv)/j.e,j.mixed*(j.dot(j.v,du)+j.dot(j.u,dv)),2*j.dot(j.u,du)/j.g),axis=-1)
        return np.concatenate((self.w*strain,self.vp*dv,self.up*du),axis=-1).ravel()

    def rmv(self,y):
        j=self.j
        y=y.reshape(*self.shape[:2],9)
        a,b,c=np.moveaxis(self.w*y[:,:,:3],-1,0)
        pv=(2*a/j.e)[:,:,None]*j.v+(b*j.mixed)[:,:,None]*j.u+self.vp*y[:,:,3:6]
        pu=(2*c/j.g)[:,:,None]*j.u+(b*j.mixed)[:,:,None]*j.v+self.up*y[:,:,6:9]
        return self.pre.apply(tangent_adjoint(j,pv,pu),True).ravel()

    def solve(self,iterations,damp,seed):
        rng=np.random.default_rng(seed)
        x=rng.normal(size=self.op.shape[1]);x/=np.linalg.norm(x)
        y=rng.normal(size=self.op.shape[0]);y/=np.linalg.norm(y)
        adj=abs(float(self.mv(x)@y-x@self.rmv(y)))
        if adj>3e-11:raise ArithmeticError(("Physical trust operator adjoint changed",adj))
        rhs=np.concatenate((-self.w*self.j.residual,np.zeros_like(self.j.v),np.zeros_like(self.j.u)),axis=-1).ravel()
        z=lsmr(self.op,rhs,damp=damp,atol=1e-10,btol=1e-10,maxiter=iterations)
        return self.pre.apply(z[0].reshape(self.j.shape)),dict(iterations=int(z[2]),stop=int(z[1]),adjoint_error=adj,
            relative_augmented_residual=float(np.linalg.norm(self.mv(z[0])-rhs)/np.linalg.norm(rhs)))


def lawson(peak,p,t,u,j,shape,short=False):
    root=norm(j.residual)
    initial=float(root.max())
    if not initial>0:raise ValueError("Need a nonzero authenticated starting defect")
    modes=(shape[1]-2)//3
    desc=[(axis,3*k) for k in range(modes+1) for axis in range(3) if k or axis!=1]
    F=SimpleNamespace(nw=shape[0]+1,cap=1.,L=p.port.length,desc=desc,br=peak.D.base)
    pre=full.SobolevCoordinates(peak.green.RadialRiesz(F,.018))
    amplitude=np.broadcast_to(1.+1.5*np.exp(-((t-RAW_SITE)/.012)**2)[:,None],root.shape).copy()
    risk=np.ones_like(root)
    passes=[]
    # Ratios change from the actual nonlinear residual of each proposal. Every
    # linear problem is still in the identical physical coordinates at this parent.
    counts=(34,42) if short else (95,125,145)
    for it,its in enumerate(counts):
        weight=amplitude*(.50+.50*np.minimum(root/initial,1.))
        weight/=np.linalg.norm(weight)
        penalty=.65*np.sqrt(initial)*np.sqrt(risk)*weight
        g=Guarded(j,pre,weight,penalty)
        h,report=g.solve(its,.00045,641+it)
        dv,du=j.tangents(h)
        actual=norm(j.strain(j.v+dv,j.u+du))
        positive=np.stack((j.dot(dv,dv)/j.e,j.mixed*j.dot(dv,du),j.dot(du,du)/j.g),axis=-1)
        linear=norm(j.strain(j.v+dv,j.u+du)-positive)
        qnorm=norm(positive)
        over=np.maximum(actual,linear)/initial
        point=np.unravel_index(actual.argmax(),actual.shape)
        report.update(pass_index=it,original=initial,full_true=float(actual.max()),linear_peak=float(linear.max()),
               quadratic_peak=float(qnorm.max()),true_worst=[float(t[point[0]]),float(u[point[1]])],
               amplitude_ratio=float(amplitude.max()/amplitude.min()),regularization_ratio=float(risk.max()),
               physical_control_sha=hashlib.sha256(h.astype("<f8").tobytes()).hexdigest())
        report["physical_tangent_error"],report["physical_jacobian_error"]=full.original_tangent_check(peak,p,t,u,j,h)
        passes.append((h,report))
        # Preserve each discovered bad area and the nearby angular/radial cells.
        over=np.maximum(over,.50*over.max(axis=1)[:,None])
        spread=over.copy()
        spread[1:]=np.maximum(spread[1:],.72*over[:-1]);spread[:-1]=np.maximum(spread[:-1],.72*over[1:])
        spread[:,1:]=np.maximum(spread[:,1:],.82*over[:,:-1]);spread[:,:-1]=np.maximum(spread[:,:-1],.82*over[:,1:])
        amplitude=np.minimum(18.,amplitude*np.maximum(1.,np.minimum(6.,spread/.91)**.85))
        risk=np.maximum(risk,np.clip(2*qnorm/initial,1.,64.))
    return passes


def directions(peak,p,shape):
    t,u,j=full.system(peak,p,shape,128,2)
    fits=lawson(peak,p,t,u,j,shape)
    columns=[];audits=[]
    m=(shape[1]-2)//3
    modes=np.array([k for k in range(m+1) for axis in range(3) if k or axis!=1])
    for h,info in fits:
        a,cases=full.physical_ray(peak,p,t,u,j,h)
        info.update(true_ray=cases,prescreened_factor=a,material_shape=[len(t),len(u)],physical_shape=list(shape))
        audits.append(info)
        if a:columns.append(a*h)
        for lo,hi in ((0,m),(0,6),(7,22),(23,m)):
            v=h*((modes>=lo)&(modes<=hi))[None,:]
            mag=float(np.max(abs(v)))
            if mag>1e-13:columns.append(v*min(1.,.0005/mag))
    return columns,audits


def fixture():
    peak=module("3f95_short_toroidal_peak_stress")
    shape=(31,32);L=1.46
    z=np.zeros(shape);s=(np.arange(shape[0])+1)/32
    z[:,0]=.0002*np.sin(np.pi*s)**3;z[:,12]=.00006*np.sin(4*np.pi*s)**3
    p=SimpleNamespace(port=SimpleNamespace(length=L),frozen=lambda t:np.ones((len(t),2)))
    def actual(p,t,u):
        a=np.zeros((len(t),len(u),3));v=a.copy();v[:,:,2]=1.;w=a.copy();w[:,:,1]=1.
        delta=peak.X.eval_delta(z,L,t,u)
        return [a,v+delta[1,0],w+delta[0,1],a,a,a]
    old=peak.X.field;peak.X.field=actual
    try:
        t,u,j=full.system(peak,p,shape,32,2,True)
        fits=lawson(peak,p,t,u,j,shape,short=True)
    finally:peak.X.field=old
    if len(fits)!=2 or max(r["adjoint_error"] for _,r in fits)>3e-11 or min(r["full_true"] for _,r in fits)>=fits[0][1]["original"]:
        raise ArithmeticError(("No physical improvement on reachable inlet fixture",[r for _,r in fits]))
    print(json.dumps(dict(stage="guarded-full-space-position-fixture",passes=[r for _,r in fits])),flush=True)


if __name__=="__main__":fixture()
