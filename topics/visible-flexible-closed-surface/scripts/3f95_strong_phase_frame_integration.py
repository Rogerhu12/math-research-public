"""Integrate the closest tangent frames of the full angular-dependent initial metric at each phase."""
import argparse
import importlib.util
import os
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded

HERE = Path(os.environ.get("VISIBLE_FRAME_SCRIPTS", Path(__file__).resolve().parent))
spec = importlib.util.spec_from_file_location("screw", HERE / "3f95_strong_free_rigid_receiver.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)
J, X, C, T = S.J, S.X, S.C, S.T


def dot(a, b):
    return np.einsum("...i,...i->...", a, b)


def polar(a, b):
    e, f, g = dot(a, a), dot(a, b), dot(b, b)
    det = e*g-f*f
    if np.any(det <= 1.e-15):
        raise ArithmeticError("The physical tangent frame lost rank")
    d = np.sqrt(det)
    den = (d*np.sqrt(e+g+2*d))[..., None]
    return ((g+d)[..., None]*a-f[..., None]*b)/den, ((e+d)[..., None]*b-f[..., None]*a)/den


class MetricFrames:
    """Projection in the same derivative norm as the clamped integration step."""
    def __init__(self, tv, tw):
        # Row-constant scales preserve angular diagonalization in the global step.
        self.se = np.sqrt(dot(tv, tv).mean(axis=1))[:, None, None]
        self.sg = np.sqrt(dot(tw, tw).mean(axis=1))[:, None, None]
        tv, tw = tv/self.se, tw/self.sg
        self.a = np.sqrt(dot(tv, tv))[..., None]
        self.b = dot(tv, tw)[..., None]/self.a
        self.c = np.sqrt(dot(tw, tw)[..., None]-self.b*self.b)

    def closest(self, v, w):
        # If target=L L^T, minimize ||A-Q L^T||_F over Q^T Q=I.
        # Orthogonal Procrustes uses polar(A L), even when target F is nonzero.
        a, b = polar(self.a*v+self.b*w, self.c*w)
        return self.a*a, self.b*a+self.c*b

    def white(self, v, w):
        p=v/self.a
        return p,(w-self.b*p)/self.c

    def unwhite(self, p, q):
        return self.a*p,self.b*p+self.c*q

    def inverse_weights(self, v, w):
        p,q=self.white(v,w)
        b=q/self.c
        return (p-self.b*b)/self.a,b

    def clip(self,v,w,epsilon):
        p,q=self.white(v,w)
        e,f,g=dot(p,p),dot(p,q),dot(q,q)
        mid=(e+g)*.5;radius=np.hypot((e-g)*.5,f)
        hi,lo=np.sqrt(mid+radius),np.sqrt(mid-radius)
        if not np.all(lo>1.e-9):raise ArithmeticError("Singular physical frame in a band projection")
        angle=.5*np.arctan2(2*f,e-g)
        c,ss=np.cos(angle),np.sin(angle)
        lower,upper=np.sqrt(1.-epsilon),np.sqrt(1.+epsilon)
        dh=np.clip(hi,lower,upper)/hi-1.;dl=np.clip(lo,lower,upper)/lo-1.
        off=(dh-dl)*c*ss
        dp=(dh*c*c+dl*ss*ss)[...,None]*p+off[...,None]*q
        dq=off[...,None]*p+(dh*ss*ss+dl*c*c)[...,None]*q
        dv,du=self.unwhite(dp,dq)
        return v+dv,w+du

    def score(self, v, w):
        c = v/self.a
        d = (w-self.b*c)/self.c
        return T.spectrum(dot(c,c)-1., dot(c,d), dot(d,d)-1.)


def band(matrix):
    v=matrix.tocoo()
    if np.any(abs(v.row-v.col)>5):
        raise ValueError("Unexpected quintic radial support")
    ok = v.row >= v.col
    out = np.zeros((6,v.shape[0]))
    np.add.at(out,(v.row[ok]-v.col[ok],v.col[ok]),v.data[ok])
    return out


class GlobalDerivativeProjection:
    """All three real cylindrical components and both spatial Fourier parities."""
    def __init__(self, field, target, weight):
        self.field, self.target = field, target
        self.weight = np.asarray(weight)
        if self.weight.shape != (len(field.t),) or min(self.weight)<=0.:
            raise ValueError("The radial quadrature has a nonpositive weight")
        self.d0, self.d1 = field.B
        se, sg = target.se[:,0,0], target.sg[:,0,0]
        self.hr = self.weight/se
        self.hu = self.weight/sg
        a = self.d1.multiply((np.sqrt(self.weight)/se)[:,None])
        b = self.d0.multiply((np.sqrt(self.weight)/sg)[:,None])
        a, b = band(a.T@a), band(b.T@b)
        self.chol = [cholesky_banded(a+k*k*b,lower=True,check_finite=False)
                     for k in range(3*field.m+2)]

    def coefficients(self, v, w):
        f=self.field
        k=3*np.arange(-f.m,f.m+1)
        phase=np.exp(-1j*k*f.u[0])[None,:]
        def fourier(a):
            return np.fft.fft(a,axis=1)[:,k % f.nu]*phase/f.nu
        def channel(x,y,n):
            rhs=self.d1.T@(fourier(x)*self.hr[:,None])-(1j*n)[None,:]*(self.d0.T@(fourier(y)*self.hu[:,None]))
            return np.stack([cho_solve_banded((self.chol[abs(ki)],True),rhs[:,j],check_finite=False)
                             for j,ki in enumerate(n)],axis=1)
        h=channel(v[...,0]+1j*v[...,1],w[...,0]+1j*w[...,1],k+1)
        z=channel(v[...,2],w[...,2],k)
        coeff=np.zeros(f.shape)
        m=f.m
        coeff[:,0,0],coeff[:,0,1],coeff[:,0,2]=h[:,m].real,h[:,m].imag,z[:,m].real
        cp=h[:,m+1:]+h[:,:m][:,::-1]
        sp=1j*(h[:,m+1:]-h[:,:m][:,::-1])
        coeff[:,1::2,0],coeff[:,1::2,1]=cp.real,cp.imag
        coeff[:,2::2,0],coeff[:,2::2,1]=sp.real,sp.imag
        coeff[:,1::2,2],coeff[:,2::2,2]=2*z[:,m+1:].real,-2*z[:,m+1:].imag
        return coeff

    def weighted(self,v,w,iterations=15):
        # PCG on the coefficient normal equations with the angularly uniform
        # derivative projection as preconditioner. Compute all norms using
        # its quadrature and both Cartesian derivatives.
        target=self.target
        residual=(v.copy(),w.copy())
        z=self.coefficients(*target.inverse_weights(*residual))
        p=z.copy()
        def inner(a,b):
            return float(np.sum(self.weight[:,None]*(dot(a[0],b[0])+dot(a[1],b[1]))))
        dp=self.jets(p)
        rz=inner(dp,dp)
        initial=rz
        out=np.zeros_like(p)
        for _ in range(iterations):
            hw=target.inverse_weights(*dp)
            curvature=inner(dp,hw)
            if rz<=max(1.e-40,initial*1.e-23):break
            if curvature<=0.:raise ArithmeticError("Nonpositive complete derivative metric")
            alpha=rz/curvature
            out+=alpha*p
            residual=tuple(r-alpha*d for r,d in zip(residual,dp,strict=True))
            z=self.coefficients(*target.inverse_weights(*residual))
            dz=self.jets(z)
            next_rz=inner(dz,dz)
            beta=next_rz/rz
            p=z+beta*p
            dp=tuple(a+beta*b for a,b in zip(dz,dp,strict=True))
            rz=next_rz
        return out

    def jets(self, coeff):
        v,w=self.field.jets(coeff)
        return v/self.target.se,w/self.target.sg


def iterate(field,v,w,tv,tw,iterations,method):
    target=MetricFrames(tv,tw)
    v,w=v/target.se,w/target.sg
    base=target.score(v,w)
    weight=1.+15.*(base.max(axis=1)/max(1.e-18,float(base.max())))**3
    projection=GlobalDerivativeProjection(field,target,weight)
    fv,fu=v.copy(),w.copy()
    banded=method.startswith("band-")
    epsilon=.78*float(base.max())
    project=(lambda a,b:target.clip(a,b,epsilon)) if banded else target.closest
    p,q=project(fv,fu)
    def energy(v,w,p,q):
        a,b=v-p,w-q
        if banded:a,b=target.white(a,b)
        return float(np.mean(weight[:,None]*(dot(a,a)+dot(b,b))))
    old=energy(v,w,p,q)
    best=(float(base.max()),np.zeros(field.shape),0)
    for i in range(1,iterations+1):
        if method.endswith("alternating"):pv,pu=p,q
        elif method.endswith("reflected"):pv,pu=2*p-fv,2*q-fu
        else:raise ValueError(method)
        coefficients=projection.weighted if banded else projection.coefficients
        coeff=coefficients(pv-v,pu-w)
        dv,du=projection.jets(coeff)
        xv,xu=v+dv,w+du
        if method.endswith("alternating"):
            p,q=project(xv,xu)
            new=energy(xv,xu,p,q)
            if new>old*(1+2e-7)+1e-23:
                raise ArithmeticError(("Weighted derivative projection increased its energy",i,new,old))
            fv,fu,old=xv,xu,new
        else:
            fv,fu=fv+.8*(xv-p),fu+.8*(xu-q)
            p,q=project(fv,fu)
        score=float(target.score(xv,xu).max())
        if score<best[0]:best=(score,coeff,i)
    return best[1],dict(initial=float(base.max()),lowest=best[0],at_iteration=best[2],method=method)


def direction(data,groups,n,m,nodes,iterations,method):
    nu=6*nodes*max(2,int(np.ceil((8*m+1)/(6*nodes))))
    t=np.unique(np.r_[np.linspace(0.,1.,2*n+1),np.linspace(.00003,.245,61),T.HOT])
    u=(np.arange(nu)+.271)*2*np.pi/nu
    v0,w0=data.tensor(t,u)
    cached=C.increments(data,groups,t,u) if groups else {}
    field=T.Shapes(n,m,t,u,data.L)
    positions=[np.zeros(field.shape)]
    for j in range(1,nodes+1):
        h=-j*np.pi/(3*nodes)
        shift=j*(nu//(6*nodes))
        tv,tw=np.roll(v0,shift,axis=1),np.roll(w0,shift,axis=1)
        if groups:
            dv,du=C.times(cached,h)
            v,w=v0+dv,w0+du
        else:v,w=v0,w0
        coeff,record=iterate(field,v,w,tv,tw,iterations,method)
        positions.append(coeff)
        T.emit("actual-full-angular-metric-frame-integration-at-phase",node=j,phase_offset=h,space=[n,m],**record)
    controls,error=J.interpolate(positions)
    T.emit("whole-spacetime-integrated-frame-proposal",cardinal_error=error,space=[n,m,nodes])
    return n,m,controls


def run(o):
    o.work.mkdir(parents=True,exist_ok=False)
    data=T.Actual(None,o.prefix)
    X.fixed_identity(data,o.prefix)
    replay_path=Path(__file__).resolve().with_name("3f95_strong_phase_selected_replay.py")
    binding=importlib.util.spec_from_file_location("selected_phase_replay",replay_path)
    replay=importlib.util.module_from_spec(binding);binding.loader.exec_module(replay)
    groups,ids=replay.actual_groups(o)
    if not groups:
        # The independent historical scorer needs one shaped cache entry.
        # This identically zero tensor represents the same bare physical field.
        groups=[(6,1,{(3,"cos"):np.zeros((5,3,3))})]
    observers=[X.Grid(data,groups,grid) for grid in X.grids(data,True)]
    start=[m.scan(need_rows=False)[0][0] for m in observers]
    trials=[]
    for method in o.methods:
        d=direction(data,groups,o.spans,o.modes,o.phases,o.iterations,method)
        if not any(np.any(x) for x in d[2].values()):continue
        priced,_=J.supported(data,groups,d,observers,*d[:2],o.phases)
        for name,pos in (("native-frame",d),("frame-plus-prices",priced)):
            if pos is None:continue
            out,record=J.ray(data,groups,pos,observers)
            T.emit("full-physical-phase-frame-line",approach=method,branch=name,selected=out is not None,**record)
            if out is not None:trials.append((max(record["all_after"]),method,name,out,record))
    if not trials:
        T.emit("no-new-integrated-frame-position",complete_metric=X.COMPLETE,prior=ids,original_four=start)
        return
    _,method,name,increment,record=min(trials,key=lambda row:row[0])
    code=C.save_group(o.work/"integrated-phase-frames.npz",increment)
    T.emit("actual-integrated-phase-frames-position",complete_metric=X.COMPLETE,group=code,physical_groups=ids+[code],
           method=method,branch=name,spans=o.spans,modes=o.modes,phases=o.phases,iterations=o.iterations,**record)


def fixture():
    rng=np.random.default_rng(53272)
    n,m,nu=16,4,60
    t=np.linspace(0,1,2*n+1);u=2*np.pi*(np.arange(nu)+.271)/nu
    field=T.Shapes(n,m,t,u,1.23)
    v=rng.normal(size=(len(t),nu,3))*.09;w=rng.normal(size=v.shape)*.09
    v[...,2]+=1.31;w[...,1]+=.72;w[...,2]+=.3
    target=MetricFrames(v,w)
    p,q=target.closest(v/target.se,w/target.sg)
    err=max(float(np.max(abs(p-v/target.se))),float(np.max(abs(q-w/target.sg))))
    x,y=target.closest(p+.18*q,q-.19*p)
    gram=float(target.score(x,y).max())
    # At every site Q^T(A L) is symmetric positive semidefinite.
    aa,bb=(p+.18*q)*target.a+(q-.19*p)*target.b,(q-.19*p)*target.c
    qa=x/target.a;qb=(y-target.b*qa)/target.c
    stationary=float(np.max(abs(dot(qa,bb)-dot(qb,aa))))
    proj=GlobalDerivativeProjection(field,target,1+2*t)
    c=rng.normal(size=field.shape)*.004
    identity=float(np.max(abs(proj.coefficients(*proj.jets(c))-c)))
    dv,du=field.jets(c*.05)
    weighted_error=float(np.max(abs(proj.weighted(*proj.jets(c))-c)))
    cp,cq=target.clip(p+.09*q,q-.12*p,.025)
    clip_score=float(target.score(cp,cq).max())
    unchanged=max(float(np.max(abs(a-b))) for a,b in zip((cp,cq),target.clip(cp,cq,.035),strict=True))
    res=[iterate(field,v+dv,w+du,v,w,20,k)[1] for k in ("alternating","band-alternating","band-reflected")]
    if max(err,gram,stationary,identity,unchanged)>3e-12 or weighted_error>2e-8 or abs(clip_score-.025)>3e-12 or min(x["lowest"]/x["initial"] for x in res)>.85:
        raise ArithmeticError(("Full angular metric projection failed",err,gram,stationary,identity,res))
    T.emit("nonaxis-phase-full-frame-integration-fixture",exact_frame=err,full_gram=gram,procrustes=stationary,
           two_sided_all_modes_recovery=identity,nonaxis_pcg_recovery=weighted_error,unchanged=unchanged,clip_peak=clip_score,positions=res)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--fixture",action="store_true");p.add_argument("--bare-prefix",action="store_true")
    for key in ("prefix","work","physical-log"):p.add_argument("--"+key,type=Path)
    p.add_argument("--directories",type=Path,nargs="+");p.add_argument("--expect")
    p.add_argument("--spans",type=int,default=64);p.add_argument("--modes",type=int,default=24)
    p.add_argument("--phases",type=int,default=12);p.add_argument("--iterations",type=int,default=20)
    p.add_argument("--methods",nargs="+",choices=("alternating","reflected","band-alternating","band-reflected"),default=("alternating","band-alternating","band-reflected"))
    o=p.parse_args()
    if o.fixture:fixture()
    elif o.prefix and o.work and (o.bare_prefix or all((o.expect,o.physical_log,o.directories))):run(o)
    else:p.error("Supply the actual complete f09b input and earlier position groups")
