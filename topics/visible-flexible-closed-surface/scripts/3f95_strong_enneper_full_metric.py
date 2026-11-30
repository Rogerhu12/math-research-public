"""Actual full Cartesian corrections of the thick double-Enneper shoulder.

The complete target is fixed in fixed mode. Design mode removes only the
nonradial part of all three Gram entries and defines the new radial metric by
the exact finite Fourier mean of the rounded selected physical field.
Every field is zero to order two at both physical cuffs.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, lsmr

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("enneper_seed",HERE/"3f95_strong_double_enneper_seed.py")
seed=importlib.util.module_from_spec(spec);spec.loader.exec_module(seed)
MARK=None
BOUND_CACHE={}


def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def emit(stage,**record):
    print(json.dumps(dict(stage=stage,**record),allow_nan=False),flush=True)


def theta(c):
    """Physical angular derivative in the rotating cylindrical frame."""
    out=np.zeros_like(c)
    k=3*np.arange(1,(c.shape[1]+1)//2)
    out[:,1::2]=c[:,2::2]*k[None,:,None]
    out[:,2::2]=-c[:,1::2]*k[None,:,None]
    out[...,0]-=c[...,1]
    out[...,1]+=c[...,0]
    return out


def modes(c,nu,offset):
    nt,_,xyz=c.shape
    m=(c.shape[1]-1)//2
    if nu<=6*m:raise ValueError("The actual observer aliases the full Gram polynomial")
    k=3*np.arange(1,m+1)
    f=np.zeros((nt,nu,xyz),dtype=complex)
    f[:,0]=c[:,0]
    a=(c[:,1::2]-1j*c[:,2::2])/2
    a*=np.exp(1j*k*offset)[None,:,None]
    f[:,k]=a;f[:,-k]=a.conjugate()
    return np.fft.ifft(f*nu,axis=1).real


def analyze(v,m,offset):
    nu=v.shape[1]
    k=3*np.arange(1,m+1)
    f=np.fft.fft(v,axis=1)
    a=f[:,k]*np.exp(-1j*k*offset)[None,:,None]
    out=np.zeros((len(v),2*m+1,v.shape[-1]))
    out[:,0]=f[:,0].real
    out[:,1::2]=a.real
    out[:,2::2]=-a.imag
    return out


def seed_coeff(s,m,order):
    r,z,p,b=seed.coefficients(s)
    out=np.zeros((len(s),2*m+1,3))
    out[:,0,0]=r[order];out[:,0,2]=z[order]
    out[:,3,0]=-p[order];out[:,4,1]=p[order]
    out[:,1,2]=b[order]
    return out


def mean_gram(v,u):
    weights=np.full(v.shape[1],.5);weights[0]=1.
    inner=lambda a,b:np.einsum("ijk,ijk,j->i",a,b,weights)
    return np.column_stack((inner(v,v),inner(v,u),inner(u,u)))


def dot(a,b):
    return np.einsum("...i,...i->...",a,b)


def spectrum(v,u,g):
    a=np.sqrt(g[:,0])[:,None,None]
    b=(g[:,1]/np.sqrt(g[:,0]))[:,None,None]
    c=np.sqrt(g[:,2]-g[:,1]**2/g[:,0])[:,None,None]
    p=v/a;q=(u-b*p)/c
    x,y,z=dot(p,p)-1.,dot(p,q),dot(q,q)-1.
    return abs((x+z)/2)+np.hypot((x-z)/2,y)


def norm_bound(c):
    # Every B-spline basis is nonnegative and its full basis sums to one.
    # A conservative complete C0 displacement bound, not a sampled quantity.
    up=lambda x:np.nextafter(x,np.inf)
    v=up(up(abs(c[...,0])+abs(c[...,1]))+abs(c[...,2]))
    bound=np.zeros(len(c))
    for j in range(v.shape[1]):bound=up(bound+v[:,j])
    return float(bound.max())


def tight_norm_bound(c,boxes=512):
    """Whole-angle interval norm of each true spline control polygon row."""
    key=((c.shape[1]-1)//2,boxes)
    if key not in BOUND_CACHE:
        sp=importlib.util.spec_from_file_location("thick_interval",HERE/"3f95_strong_thick_double_enneper.py")
        kernel=importlib.util.module_from_spec(sp);sp.loader.exec_module(kernel)
        bank=[]
        for j in range(1,key[0]+1):
            bank.extend((kernel.trig_table(boxes,2*j,True),kernel.trig_table(boxes,2*j,False)))
        BOUND_CACHE[key]=(kernel,bank)
    kernel,bank=BOUND_CACHE[key]
    I=kernel.I
    axes=[]
    for axis in range(3):
        total=I(c[:,0,axis,None])+I(np.zeros((len(c),boxes)))
        for j,interval in enumerate(bank,1):total=total+I(c[:,j,axis,None])*interval
        axes.append(total)
    squared=sum((v.square() for v in axes),I(0.))
    return float(np.max(squared.sqrt().h))


class Grid:
    def __init__(self,n,m,t,nu,shift=.271):
        self.n,self.m=n,m
        self.t=np.array(t)
        self.s=seed.R+seed.L*self.t
        self.nu=nu;self.offset=2*np.pi*shift/nu
        self.u=2*np.pi*np.arange(nu)/nu+self.offset
        self.shape=(n-1,2*m+1,3)
        knots=np.r_[np.zeros(6),np.arange(1,n)/n,np.ones(6)]
        all_basis=BSpline(knots,np.eye(n+5),5)
        self.B=[csr_matrix(all_basis(self.t,nu=j)[:,3:n+2]/seed.L**j) for j in range(3)]
        self.seed=[seed_coeff(self.s,m,j) for j in range(3)]
        self.scale=np.column_stack((seed.target(self.s)[:,0],
            np.sqrt(seed.target(self.s)[:,0]*seed.target(self.s)[:,2]),seed.target(self.s)[:,2]))
        self.reference=seed.target(self.s)
        self.basejets=MARK.jets(self.s,self.u) if MARK is not None else None
        self.mean_weights=np.full(2*m+1,.5);self.mean_weights[0]=1.

    def radial(self,c,order=0):
        return (self.B[order]@c.reshape(self.n-1,-1)).reshape(len(self.t),2*self.m+1,3)

    def coefficients(self,c):
        return [self.seed[j]+self.radial(c,j) for j in range(3)]

    def tangents(self,c):
        if self.basejets is not None:
            dv,du=self.delta(c)
            v,u=self.basejets[1]+dv,self.basejets[2]+du
            return v,u,self.reference
        coeff=self.coefficients(c)
        v,u=coeff[1],theta(coeff[0])
        return modes(v,self.nu,self.offset),modes(u,self.nu,self.offset),mean_gram(v,u)

    def jets(self,c):
        if self.basejets is not None:
            p,v,a=[self.radial(c,j) for j in range(3)]
            changes=[p,v,theta(p),a,theta(v),theta(theta(p))]
            return [base+modes(q,self.nu,self.offset) for base,q in zip(self.basejets,changes,strict=True)]
        p,v,a=self.coefficients(c)
        return [modes(k,self.nu,self.offset) for k in [p,v,theta(p),a,theta(v),theta(theta(p))]]

    def delta(self,c):
        return modes(self.radial(c,1),self.nu,self.offset),modes(theta(self.radial(c,0)),self.nu,self.offset)

    def transpose(self,v,u):
        a=analyze(v,self.m,self.offset)
        b=analyze(u,self.m,self.offset)
        out=(self.B[1].T@a.reshape(len(self.t),-1)).reshape(self.shape)
        projected=(self.B[0].T@b.reshape(len(self.t),-1)).reshape(self.shape)
        return out-theta(projected)

    def hessian(self,c):
        a=modes(self.radial(c,2),self.nu,self.offset)/self.scale[:,None,0,None]
        b=modes(theta(self.radial(c,1)),self.nu,self.offset)*np.sqrt(2)/self.scale[:,None,1,None]
        d=modes(theta(theta(self.radial(c,0))),self.nu,self.offset)/self.scale[:,None,2,None]
        return np.stack((a,b,d),axis=2)

    def hessian_transpose(self,x):
        values=[x[:,:,0]/self.scale[:,None,0,None],
            np.sqrt(2)*x[:,:,1]/self.scale[:,None,1,None],
            x[:,:,2]/self.scale[:,None,2,None]]
        out=[]
        for order,v in zip((2,1,0),values,strict=True):
            a=analyze(v,self.m,self.offset)
            out.append((self.B[order].T@a.reshape(len(self.t),-1)).reshape(self.shape))
        return out[0]-theta(out[1])+theta(theta(out[2]))

    def raw(self,c,target=None):
        v,u,g=self.tangents(c)
        if target is not None:g=target
        res=np.stack((dot(v,v)-g[:,None,0],
            np.sqrt(2)*(dot(v,u)-g[:,None,1]),dot(u,u)-g[:,None,2]),axis=-1)/self.scale[:,None,:]
        return res,v,u,g

    def geometry(self,c):
        p,v,u,a,b,d=self.jets(c)
        normal=np.cross(v,u);area=np.linalg.norm(normal,axis=-1)
        normal/=area[...,None]
        e,f,g=dot(v,v),dot(v,u),dot(u,u)
        l,h,k=dot(normal,a),dot(normal,b),dot(normal,d)
        det=e*g-f*f
        mean=(l*g+k*e-2*h*f)/(2*det)
        gauss=(l*k-h*h)/det
        curvature=abs(mean)+np.sqrt(np.maximum(0,mean*mean-gauss))
        return dict(curvature=float(curvature.max()),support=float(dot(p,normal).min()),
            norm=float(np.linalg.norm(p,axis=-1).max()),area=float(area.min()))


class Equation:
    def __init__(self,grid,c,design,target,power,smoothing=0.):
        self.grid,self.c,self.design=grid,c,design
        r,self.v,self.u,self.g=grid.raw(c,target)
        peak=spectrum(self.v,self.u,self.g)
        self.weight=np.sqrt(1+power*(peak/max(1e-15,float(peak.max())))**4)
        self.metric_count=r.size
        self.smoothing=smoothing
        self.rhs=-(r*self.weight[...,None]).ravel()
        if smoothing:self.rhs=np.r_[self.rhs,-smoothing*grid.hessian(c).ravel()]
        self.count=len(self.rhs)
        self.operator=LinearOperator((self.count,c.size),matvec=self.apply,rmatvec=self.adjoint,dtype=float)

    def project(self,x):
        return x-x.mean(axis=1,keepdims=True) if self.design else x

    def apply(self,x):
        dv,du=self.grid.delta(x.reshape(self.c.shape))
        raw=np.stack((2*dot(self.v,dv),np.sqrt(2)*(dot(self.u,dv)+dot(self.v,du)),
            2*dot(self.u,du)),axis=-1)/self.grid.scale[:,None,:]
        out=(self.project(raw)*self.weight[...,None]).ravel()
        if self.smoothing:out=np.r_[out,self.smoothing*self.grid.hessian(x.reshape(self.c.shape)).ravel()]
        return out

    def adjoint(self,x):
        r=x[:self.metric_count].reshape(len(self.grid.t),self.grid.nu,3)*self.weight[...,None]
        r=self.project(r)/self.grid.scale[:,None,:]
        v=2*r[...,0,None]*self.v+np.sqrt(2)*r[...,1,None]*self.u
        u=np.sqrt(2)*r[...,1,None]*self.v+2*r[...,2,None]*self.u
        out=self.grid.transpose(v,u)
        if self.smoothing:
            second=x[self.metric_count:].reshape(len(self.grid.t),self.grid.nu,3,3)
            out+=self.smoothing*self.grid.hessian_transpose(second)
        return out.ravel()


def save(path,c,n,m,phase,previous):
    with Path(path).open("xb") as f:
        np.savez_compressed(f,C=c,spans=n,modes=m,phase=phase,
            seed=sha(HERE/"3f95_strong_double_enneper_seed.py"),previous=previous,
            marking=MARK.sha if MARK is not None else "identity")
    return sha(path)


def load_field(path,n,m):
    if path is None:return np.zeros((n-1,2*m+1,3))
    with np.load(path,allow_pickle=False) as z:
        old=z["C"];a=int(z["spans"]);b=int(z["modes"])
        if str(z["seed"])!=sha(HERE/"3f95_strong_double_enneper_seed.py"):
            raise ValueError("Different literal analytic seed")
        if str(z["marking"])!=(MARK.sha if MARK is not None else "identity"):
            raise ValueError("Different actual global marking")
    if m<b or n<a or n%a:raise ValueError("The physical refinement must exactly nest the old space")
    complete=np.zeros((a+5,2*m+1,3));complete[3:a+2,:2*b+1]=old
    knots=np.r_[np.zeros(6),np.arange(1,a)/a,np.ones(6)]
    spline=BSpline(knots,complete,5)
    for j in range(1,n):
        if (j*a)%n:spline=spline.insert_knot(j/n)
    if len(spline.c)!=n+5 or np.any(spline.c[:3]) or np.any(spline.c[-3:]):
        raise ValueError("Exact zero two-jets lost during refinement")
    return spline.c[3:n+2].copy()


def target_field(path,grid):
    with np.load(path,allow_pickle=False) as z:
        n,m=int(z["spans"]),int(z["modes"]);c=z["C"]
    ref=Grid(n,m,grid.t,max(grid.nu,6*m+6))
    return ref.tangents(c)[2]


def run(o):
    global MARK
    if o.mark:
        if o.mode!="fixed" or o.frozen:
            raise ValueError("A nonpolynomial marked parent uses the exact original fixed target")
        spec=importlib.util.spec_from_file_location("enneper_mark",HERE/"3f95_strong_double_enneper_marked_jets.py")
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        MARK=module.Mark(o.mark)
        emit("true-global-parent-marking",field=MARK.sha,**MARK.proof)
    o.work.mkdir(parents=True,exist_ok=False)
    c=load_field(o.initial,o.spans,o.modes)
    n,m=o.spans,o.modes
    train=np.unique(np.r_[np.linspace(0,1,2*n+1),np.linspace(.15,.85,n+1)])
    specs=[(train,6*(2*m+2),.271),
        (np.linspace(0,1,4*n+7),6*(2*m+5),.417),
        (np.linspace(0,1,3*n+13),6*(2*m+7),.131)]
    grids=[Grid(n,m,*spec) for spec in specs]
    targets=[None if o.mode=="design" else target_field(o.frozen,g) if o.frozen else g.reference for g in grids]
    current=str(o.initial) if o.initial else None
    def scores(x):
        return [float(spectrum(*g.tangents(x)[:2],
            g.tangents(x)[2] if q is None else q).max()) for g,q in zip(grids,targets,strict=True)]
    original=scores(c);emit("actual-thick-shoulder-start",mode=o.mode,spans=n,modes=m,
        initial=sha(o.initial) if o.initial else None,target=sha(o.frozen) if o.frozen else "exact-original-radial-mean",
        all_peaks=original,geometry=grids[1].geometry(c),complete_C0_bound=norm_bound(c))
    accepted=0
    for j in range(o.steps):
        eq=Equation(grids[0],c,o.mode=="design",targets[0],o.power,o.smoothing)
        direction=lsmr(eq.operator,eq.rhs,damp=o.damping,atol=2e-10,btol=2e-10,maxiter=o.iterations)
        d=direction[0].reshape(c.shape)
        emit("actual-thick-full-XYZ-direction",step=j+1,lsmr_stop=int(direction[1]),
            iterations=int(direction[2]),relative_linear=float(direction[3]/max(1e-30,np.linalg.norm(eq.rhs))),
            maximum_control=float(abs(d).max()),direction_C0=norm_bound(d))
        before=scores(c);selected=None
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            candidate=c+a*d
            bound=norm_bound(candidate)
            if bound>o.displacement and not o.row_bound_only:bound=tight_norm_bound(candidate)
            if bound>o.displacement:continue
            geometry=grids[1].geometry(candidate)
            if geometry["curvature"]>o.curvature or geometry["support"]<.4 or geometry["norm"]>1.46:continue
            after=scores(candidate)
            if all(x<y-2e-12 for x,y in zip(after,before,strict=True)):
                selected=(candidate,a,after,geometry,bound);break
        if selected is None:
            emit("actual-thick-no-new-position",step=j+1,all_before=before,
                unconstrained_probe=scores(c+.015625*d))
            break
        c,a,after,geometry,bound=selected
        file=o.work/f"physical-{j+1:02}.npz"
        code=save(file,c,n,m,o.mode,sha(current) if current else None)
        current=str(file);accepted+=1
        emit("actual-thick-selected-position",step=j+1,alpha=a,field=code,path=str(file),
            all_before=before,all_after=after,geometry=geometry,complete_C0_bound=bound)
    emit("actual-thick-full-metric-terminal",accepted=accepted,spans=n,modes=m,
        field=sha(current) if current else None,path=current,mode=o.mode,
        all_peaks=scores(c),geometry=grids[1].geometry(c),
        target_policy="freeze exact finite-harmonic mean of this physical field" if o.mode=="design" else "one unchanged complete g")


def fixture():
    rng=np.random.default_rng(114763)
    grid=Grid(12,5,np.linspace(0,1,31),78)
    c=rng.normal(size=grid.shape)*1e-4
    x=rng.normal(size=c.shape)
    y=rng.normal(size=(len(grid.t),grid.nu,3))
    exact=seed.jets(grid.s,grid.u,keys=[(1,0),(0,1)])
    v,u,g=grid.tangents(np.zeros_like(c))
    match=max(float(abs(v-exact[0]).max()),float(abs(u-exact[1]).max()),
              float(abs(g-seed.target(grid.s)).max()))
    errs=[]
    for design in (False,True):
        eq=Equation(grid,c,design,None if design else grid.reference,15.,.037)
        q=rng.normal(size=eq.count)
        a=float(np.dot(eq.apply(x.ravel()),q));b=float(np.dot(x.ravel(),eq.adjoint(q)))
        adj=abs(a-b)/max(1,abs(a),abs(b))
        eps=1e-7
        r1=grid.raw(c+eps*x,None if design else grid.reference)[0]
        r0=grid.raw(c-eps*x,None if design else grid.reference)[0]
        fd=np.linalg.norm(((r1-r0)/(2*eps)*eq.weight[...,None]).ravel()-eq.apply(x.ravel())[:eq.metric_count])/np.linalg.norm(eq.apply(x.ravel())[:eq.metric_count])
        errs.append(dict(design=design,adjoint=adj,difference=float(fd)))
        if adj>3e-12 or fd>2e-8:raise ArithmeticError(errs)
    if match>2e-12:raise ArithmeticError(("True Enneper tangent or mean changed",match))
    emit("thick-physical-operator-fixture",seed_match=match,cases=errs)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--fixture",action="store_true")
    p.add_argument("--mode",choices=("fixed","design"),default="fixed")
    for k in ("initial","frozen","work","mark"):p.add_argument("--"+k,type=Path)
    p.add_argument("--spans",type=int,default=32);p.add_argument("--modes",type=int,default=12)
    p.add_argument("--steps",type=int,default=5);p.add_argument("--iterations",type=int,default=220)
    p.add_argument("--power",type=float,default=25.);p.add_argument("--damping",type=float,default=.003)
    p.add_argument("--smoothing",type=float,default=.04)
    p.add_argument("--displacement",type=float,default=.035);p.add_argument("--curvature",type=float,default=3.42)
    p.add_argument("--row-bound-only",action="store_true",help="Reproduce the original conservative control-row selection")
    o=p.parse_args()
    if o.fixture:fixture()
    elif o.work:run(o)
    else:p.error("Specify a fresh output folder or --fixture")

