"""Integrate pointwise orthonormal tangent frames in the entire clamped torus position space."""
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded


HERE=Path(__file__).resolve().parent


def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


full=load("3f95_short_toroidal_full_metric_lsmr")


def dot(a,b):return np.einsum("...i,...i->...",a,b)


def polar(v,u):
    e,b,g=dot(v,v),dot(v,u),dot(u,u)
    det=e*g-b*b
    if np.min(det)<1.e-12:raise ArithmeticError("Degenerate trial tangent frame")
    d=np.sqrt(det)
    denom=d*np.sqrt(e+g+2*d)
    return ((g+d)[...,None]*v-b[...,None]*u)/denom[...,None],((e+d)[...,None]*u-b[...,None]*v)/denom[...,None]


def upper(v,u):
    e,b,g=dot(v,v)-1.,dot(v,u),dot(u,u)-1.
    return abs(.5*(e+g))+np.hypot(.5*(e-g),b)


def band(matrix):
    mat=matrix.tocoo();n=mat.shape[0]
    if np.any(abs(mat.row-mat.col)>5):raise ArithmeticError("Unexpected interaction beyond the quintic supports")
    out=np.zeros((6,n));sel=mat.row>=mat.col
    np.add.at(out,(mat.row[sel]-mat.col[sel],mat.col[sel]),mat.data[sel])
    return out


class FrameProjection:
    def __init__(self,jac,radial_weight):
        self.j=jac;w=np.asarray(radial_weight)
        if w.shape!=(len(jac.v),) or not np.all(np.isfinite(w)) or min(w)<=0:
            raise ValueError("The angularly uniform radial weights must be positive")
        self.w=w[:,None,None]
        self.se,self.sg=np.sqrt(jac.e)[:,:,None],np.sqrt(jac.g)[:,:,None]
        ar=jac.rs.multiply(np.sqrt(w/jac.e[:,0])[:,None])
        au=jac.r.multiply(np.sqrt(w/jac.g[:,0])[:,None])
        s,g=band(ar.T@ar),band(au.T@au)
        self.factors=[cholesky_banded(s+k*k*g,lower=True,check_finite=False) for k in range(3*jac.modes+2)]

    def solve(self,rv,ru):
        j=self.j
        a,b=rv*self.w/self.se,ru*self.w/self.sg
        sv=j.pack(j.even_t(a[:,:,0]),j.odd_t(a[:,:,1]),j.even_t(a[:,:,2]))
        r,t,z=j.odd_t(b[:,:,0]),j.even_t(b[:,:,1]),j.odd_t(b[:,:,2])
        su=j.pack(-j.freq*r+t,-r+j.freq*t,-j.freq*z)
        R,T,Z=j.unpack((j.rs.T@sv+j.r.T@su)/j.nu)
        fresh=lambda v:np.zeros_like(v)
        v,w,h=fresh(R),fresh(T),fresh(Z)
        def apply(k,rhs):return cho_solve_banded((self.factors[k],True),rhs,check_finite=False)
        v[:,0]=apply(1,R[:,0]);h[:,0]=apply(0,Z[:,0])
        for i in range(1,j.modes+1):
            k=3*i
            plus=apply(k+1,2*(R[:,i]+T[:,i]))
            minus=apply(k-1,2*(R[:,i]-T[:,i]))
            v[:,i]=.5*(plus+minus);w[:,i]=.5*(plus-minus);h[:,i]=apply(k,2*Z[:,i])
        return j.pack(v,w,h)

    def normalized(self,c):
        dv,du=self.j.tangents(c)
        return dv/self.se,du/self.sg


def iterate(project,iterations,method):
    j=project.j;bv,bu=j.v/project.se,j.u/project.sg
    v,u=bv.copy(),bu.copy()
    q,r=polar(v,u)
    norm=lambda a,b:float(np.mean(project.w[:,:,0]*(dot(a,a)+dot(b,b))))
    old=norm(v-q,u-r);starting=float(upper(v,u).max())
    best=(starting,np.zeros(j.shape),0,0.);samples=[]
    for n in range(1,iterations+1):
        aim_v,aim_u=(q,r) if method=="alternating" else (2*q-v,2*r-u)
        c=project.solve(aim_v-bv,aim_u-bu)
        dv,du=project.normalized(c)
        xv,xu=bv+dv,bu+du
        pq,pr=polar(xv,xu)
        score=float(upper(xv,xu).max());energy=norm(xv-pq,xu-pr)
        if score<best[0]:best=(score,c.copy(),n,1.)
        if n&(n-1)==0 or n==iterations:
            samples.append([n,score,energy])
            for factor in (.0625,.125,.25,.5,1.5):
                trial=float(upper(bv+factor*dv,bu+factor*du).max())
                if trial<best[0]:best=(trial,factor*c,n,factor)
        if method=="alternating":
            if energy>old*(1+2e-9)+1e-23:raise ArithmeticError("The exact frame projection increased its fixed-weight energy")
            v,u,q,r,old=xv,xu,pq,pr,energy
        elif method=="reflected":
            v,u=v+.8*(xv-q),u+.8*(xu-r)
            q,r=polar(v,u)
        else:raise ValueError("Unknown frame projection")
    return best[1],dict(method=method,initial=starting,best=best[0],best_iteration=best[2],best_factor=best[3],
                         observations=samples,coefficient=hashlib.sha256(best[1].astype("<f8").tobytes()).hexdigest())


def fixture():
    peak=load("3f95_short_toroidal_peak_stress")
    n,m,nt,nu,L=24,7,48,24,1.3
    t=(np.arange(nt)+.5)/nt
    rs=[peak.D.base.radial(t,n,a)/L**a for a in (0,1)]
    v=np.zeros((nt,nu,3));v[:,:,2]=1.
    u=np.zeros_like(v);u[:,:,1]=1.
    target=np.column_stack((1.+.21*t,.66+.12*t*t))
    jac=full.MetricJacobian(*rs,v,u,target,m,1.)
    proj=FrameProjection(jac,1+3*t)
    rng=np.random.default_rng(1709);x=rng.normal(size=jac.shape)*.002
    dv,du=proj.normalized(x)
    recover=proj.solve(dv,du)
    identity=float(np.max(abs(recover-x)))
    fv,fu=polar(v+.52*u,u-.17*v)
    orth=float(max(np.max(abs(dot(fv,fv)-1)),np.max(abs(dot(fv,fu))),np.max(abs(dot(fu,fu)-1))))
    h=x.copy();h[:,2:]*=.06;h[:,0]=0.;h[:,1]*=.65
    dv,du=jac.tangents(h)
    jac=full.MetricJacobian(*rs,v+dv,u+du,np.ones((nt,2)),m,1.)
    proj=FrameProjection(jac,1+2*t)
    rows=[iterate(proj,32,key)[1] for key in ("alternating","reflected")]
    if identity>2e-13 or orth>3e-14 or min(r["best"]/r["initial"] for r in rows)>.6:
        raise ArithmeticError(("Full frame integration detection failed",identity,orth,rows))
    print(json.dumps(dict(stage="exact_clamped_metric_frame_integration_fixture",physical_shape=list(jac.shape),
                          all_modes_recovery=identity,nonorthogonal_polar=orth,iterations=rows),separators=(",",":")))


if __name__=="__main__":fixture()
