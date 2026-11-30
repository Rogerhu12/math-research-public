"""Matrix-free Cartesian metric Jacobian for the clamped R351 torus position tensor."""
from pathlib import Path
from types import SimpleNamespace
import importlib.util
import json
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"

import numpy as np
from scipy.fft import dct, dst
from scipy.linalg import solve_banded
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, lsmr


class MetricJacobian:
    def __init__(self, radial, radial_s, v, u, target, modes, power):
        self.r, self.rs = map(csr_matrix,(radial,radial_s))
        self.v,self.u = v,u
        self.shape = (radial.shape[1],3*modes+2)
        self.modes,self.nu=modes,v.shape[1]
        self.freq=3*np.arange(modes+1)
        if modes>=self.nu or v.shape!=u.shape or target.shape!=(len(v),2):
            raise ValueError("Expected a complete midpoint material sector and positive diagonal target")
        self.e,self.g = (target[:,j,None] for j in (0,1))
        if np.min(target)<=0:raise ValueError("Nonpositive target")
        self.mixed=np.sqrt(2/(self.e*self.g))
        self.residual=self.strain(v,u)
        x,y,z=np.moveaxis(self.residual,-1,0)
        spectral=np.abs(.5*(x+z))+np.hypot(.5*(x-z),y/np.sqrt(2))
        self.relative_peak=spectral/max(float(spectral.max()),1e-18)
        self.reweight(power)

    def reweight(self,power):
        self.weights=(.08+.92*self.relative_peak**power)/np.sqrt(self.relative_peak.size)

    @staticmethod
    def dot(a,b):
        return np.einsum("...i,...i->...",a,b)

    def strain(self,v,u):
        return np.stack((self.dot(v,v)/self.e-1,self.dot(v,u)*self.mixed,
                         self.dot(u,u)/self.g-1),axis=-1)

    def unpack(self,x):
        nr=len(x);out=np.zeros((nr,self.modes+1,3))
        out[:,0,0]=x[:,0];out[:,0,2]=x[:,1]
        out[:,1:]=x[:,2:].reshape(nr,self.modes,3)
        return np.moveaxis(out,2,0)

    def pack(self,r,t,z):
        v=np.stack((r,t,z),axis=-1)
        return np.column_stack((r[:,0],z[:,0],v[:,1:,:].reshape(len(v),-1)))

    def even(self,c):
        a=np.zeros((len(c),self.nu))
        a[:,:self.modes+1]=.5*c;a[:,0]=c[:,0]
        return dct(a,type=3,axis=1)

    def odd(self,c):
        a=np.zeros((len(c),self.nu))
        a[:,:self.modes]=.5*c[:,1:]
        return dst(a,type=3,axis=1)

    def even_t(self,z):
        return .5*dct(z,type=2,axis=1)[:,:self.modes+1]

    def odd_t(self,z):
        v=np.zeros((len(z),self.modes+1))
        v[:,1:]=.5*dst(z,type=2,axis=1)[:,:self.modes]
        return v

    def tangents(self,x):
        r,t,z=self.unpack(self.r@x)
        a,b,h=self.unpack(self.rs@x)
        v=np.stack((self.even(a),self.odd(b),self.even(h)),axis=-1)
        u=np.stack((self.odd(-self.freq*r-t),self.even(r+self.freq*t),
                    self.odd(-self.freq*z)),axis=-1)
        return v,u

    def forward(self,x):
        v,u=self.tangents(x)
        return self.weights[:,:,None]*np.stack((2*self.dot(self.v,v)/self.e,
                self.mixed*(self.dot(self.u,v)+self.dot(self.v,u)),2*self.dot(self.u,u)/self.g),axis=-1)

    def transpose(self,y):
        a,b,h=np.moveaxis(y*self.weights[:,:,None],-1,0)
        pv=(2*a/self.e)[:,:,None]*self.v+(b*self.mixed)[:,:,None]*self.u
        pu=(2*h/self.g)[:,:,None]*self.u+(b*self.mixed)[:,:,None]*self.v
        vs=self.pack(self.even_t(pv[:,:,0]),self.odd_t(pv[:,:,1]),self.even_t(pv[:,:,2]))
        ra,ta,za=self.odd_t(pu[:,:,0]),self.even_t(pu[:,:,1]),self.odd_t(pu[:,:,2])
        us=self.pack(-self.freq*ra+ta,-ra+self.freq*ta,-self.freq*za)
        return self.rs.T@vs+self.r.T@us


class SobolevCoordinates:
    def __init__(self, H):
        self.blocks=[]
        for k,lower in H.chol.items():
            upper=np.zeros_like(lower)
            for d in range(len(lower)):
                upper[-1-d,d:]=lower[d,:len(lower.T)-d]
            self.blocks.append((np.flatnonzero(H.mode==k),lower,upper))

    def apply(self,x,adjoint=False):
        y=np.empty_like(x)
        for idx,lower,upper in self.blocks:
            if adjoint:
                y[:,idx]=solve_banded((5,0),lower,x[:,idx],check_finite=False)
            else:
                y[:,idx]=solve_banded((0,5),upper,x[:,idx],check_finite=False)
        return y


def solve(jac,pre,damping,iterations,seed):
    shape=jac.shape;nout=jac.residual.size
    def f(v):
        return jac.forward(pre.apply(v.reshape(shape))).ravel()
    def b(w):
        return pre.apply(jac.transpose(w.reshape(jac.residual.shape)),True).ravel()
    op=LinearOperator((nout,int(np.prod(shape))),matvec=f,rmatvec=b,dtype=float)
    rng=np.random.default_rng(seed)
    x=rng.normal(size=op.shape[1]);x/=np.linalg.norm(x)
    y=rng.normal(size=op.shape[0]);y/=np.linalg.norm(y)
    lhs=float(y@f(x));rhs=float(x@b(y))
    err=abs(lhs-rhs)
    if err>2e-11*max(1.,abs(lhs),abs(rhs)):raise ArithmeticError(("Wrong weighted physical adjoint",lhs,rhs))
    target=(-jac.residual*jac.weights[:,:,None]).ravel()
    z=lsmr(op,target,damp=damping,atol=1e-11,btol=1e-11,maxiter=iterations)
    h=pre.apply(z[0].reshape(shape))
    v,u=jac.tangents(h)
    initial=np.linalg.norm(target);linear=np.linalg.norm(jac.forward(h).ravel()-target)
    true=jac.strain(jac.v+v,jac.u+u)
    def peak(v):
        x,y,z=np.moveaxis(v,-1,0)
        return float(np.max(np.abs(.5*(x+z))+np.hypot(.5*(x-z),y/np.sqrt(2))))
    return h,dict(iterations=int(z[2]),stop=int(z[1]),true_adjoint_error=err,
                  original_weighted=float(initial),linear_weighted=float(linear),undamped_peak=peak(true),
                  original_peak=peak(jac.residual),largest_coefficient=float(np.max(abs(h))))


def system(peak,p,shape,quality,power,fixture=False):
    spans=shape[0]+1;modes=(shape[1]-2)//3
    nr=(1 if fixture else 2)*spans;nu=quality
    t=(np.arange(nr)+.5)/nr
    u=(np.arange(nu)+.5)*np.pi/(3*nu)
    keys=peak.A.K[1:3] if fixture else peak.A.K
    fields={key:np.empty((nr,nu,3)) for key in keys}
    for i in range(0,nr,10):
        for j in range(0,nu,64):
            si,sj=slice(i,i+10),slice(j,j+64)
            jets=peak.X.field(p,t[si],u[sj])
            for key in keys:fields[key][si,sj]=jets[peak.A.K.index(key)]
    g=np.concatenate([p.frozen(t[i:i+16]) for i in range(0,nr,16)])
    rr,rs=[csr_matrix(peak.D.base.radial(t,spans,a)/p.port.length**a) for a in (0,1)]
    # The model uses CSR for the six nonzero quintic radial controls per row.
    jac=MetricJacobian(rr,rs,fields[1,0],fields[0,1],g,modes,power)
    jac.physical,jac.target=fields,g
    return t,u,jac


def original_tangent_check(peak,p,t,u,jac,co):
    v,w=jac.tangents(co)
    i=np.unique(np.linspace(0,len(t)-1,7).astype(int));j=np.unique(np.linspace(0,len(u)-1,9).astype(int))
    actual=peak.X.eval_delta(co,p.port.length,t[i],u[j])
    err=max(np.max(abs(a[np.ix_(i,j)]-actual[k])) for a,k in ((v,(1,0)),(w,(0,1))))
    if err>2e-10*max(1.,np.max(abs(v)),np.max(abs(w))):raise ArithmeticError(("FFT reconstructed different physical derivatives",err))
    oldv=jac.v[np.ix_(i,j)];oldu=jac.u[np.ix_(i,j)]
    dv,du=actual[1,0],actual[0,1]
    e=jac.e[i];g=jac.g[i];m=jac.mixed[i]
    def physical_residual(a):
        V,U=oldv+a*dv,oldu+a*du
        return np.stack((jac.dot(V,V)/e-1,jac.dot(V,U)*m,jac.dot(U,U)/g-1),axis=-1)
    step=.001
    w=jac.weights[np.ix_(i,j)][:,:,None]
    fd=w*(physical_residual(step)-physical_residual(-step))/(2*step)
    direct=jac.forward(co)[np.ix_(i,j)]
    jac_error=float(np.max(abs(fd-direct)))
    if jac_error>8e-11*max(1.,float(np.max(abs(direct)))):
        raise ArithmeticError(("Independent physical metric derivative failed",jac_error))
    return float(err),jac_error


def physical_ray(peak,p,t,u,jac,h):
    delta=peak.X.eval_delta(h,p.port.length,t,u)
    cases=[]
    for a in (0.,1.,.5,.25,.125,.0625,.03125,.015625):
        position={key:old+a*delta[key] for key,old in jac.physical.items()}
        obs=peak.wall.B.torus.observe_field(p.port,peak.A.JetView(t,u,position),None,jac.target,.115)
        cases.append(dict(factor=a,peak=obs["gram"],at=obs["peak"],K=obs["k"],K_at=obs["curvature_peak"],
                          W=obs["support"],violations=obs["geometry_violations"]))
    root=cases[0]
    allowed=[r for r in cases[1:] if r["peak"]<root["peak"] and max(r["violations"].values())==0.
             and r["K"]<=max(8.615,root["K"]-.000015)]
    best=min(allowed,key=lambda r:r["peak"]) if allowed else None
    return (best["factor"] if best else 0.),cases


def directions(peak,p,shape,fixture=False):
    modes=(shape[1]-2)//3
    desc=[(a,3*k) for k in range(modes+1) for a in range(3) if k or a!=1]
    F=SimpleNamespace(nw=shape[0]+1,cap=1.,L=p.port.length,desc=desc,br=peak.D.base)
    t,u,jac=system(peak,p,shape,128,2,fixture)
    groups=np.asarray([k//3 for _,k in desc]);columns=[];audits=[]
    configs=[(.02,.001,50,2)] if fixture else [(.021,.001,85,2),(.008,.00025,115,5)]
    for ell,damp,it,power in configs:
        jac.reweight(power)
        H=peak.green.RadialRiesz(F,ell);pre=SobolevCoordinates(H)
        h,info=solve(jac,pre,damp,it,349)
        info["original_tangent_error"],info["original_finite_metric_error"]=original_tangent_check(peak,p,t,u,jac,h)
        info.update(smoothing=ell,damping=damp,peak_power=power,material_shape=[len(t),len(u)],physical_shape=list(shape))
        if not np.all(np.isfinite(h)) or info["linear_weighted"]>info["original_weighted"]*(1+1e-8):
            raise ArithmeticError(("Invalid full-dimensional metric correction",info))
        audits.append(info)
        if not fixture:
            scale,cases=physical_ray(peak,p,t,u,jac,h)
            info["true_ray"]=cases
            info["prescreened_factor"]=scale
            if scale:
                info["prescreened_index"]=len(columns)
                columns.append(scale*h)
        # The true physical optimizer can select signs and amplitudes for the
        # complete position and four disjoint groups, including modes 36..92.
        for lo,hi in [(0,modes),(0,4),(5,14),(15,35),(36,modes)]:
            band=np.where(((groups>=lo)&(groups<=hi))[None,:],h,0.)
            mag=float(np.max(abs(band)))
            if mag>1e-13:columns.append(band*min(1.,4e-4/mag))
    return columns,audits


def fixture(peak):
    shape=(175,278);L=1.46
    co=np.zeros(shape);x=np.arange(1,176)/176;env=np.sin(np.pi*x)**4
    co[:,3*4]=.00012*env
    co[:,3*11+1]=.00008*env*np.cos(3*np.pi*x)
    co[:,3*52+1]=.000014*env
    g=lambda t:np.ones((len(t),2))
    p=SimpleNamespace(port=SimpleNamespace(length=L),frozen=g)
    previous=peak.X.field
    def evaluate(p,t,u):
        shape3=(len(t),len(u),3);zero=np.zeros(shape3)
        V=zero.copy();V[:,:,2]=1.;U=zero.copy();U[:,:,1]=1.
        z=peak.X.eval_delta(co,L,t,u)
        return [zero,V+z[1,0],U+z[0,1],zero,zero,zero]
    try:
        peak.X.field=evaluate
        columns,rows=directions(peak,p,shape,fixture=True)
    finally:peak.X.field=previous
    row=rows[0]
    if not columns or not (row["linear_weighted"]<.60*row["original_weighted"] and row["undamped_peak"]<.72*row["original_peak"]):
        raise ArithmeticError(("No real full-space recovery on reachable position",row))
    print(json.dumps(dict(stage="true_full_space_cartesian_metric_jacobian_fixture",**row)),flush=True)


if __name__=="__main__":
    here=Path(__file__).resolve().parent
    spec=importlib.util.spec_from_file_location("full_metric_peak",here/"3f95_short_toroidal_peak_stress.py")
    p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
    fixture(p)
