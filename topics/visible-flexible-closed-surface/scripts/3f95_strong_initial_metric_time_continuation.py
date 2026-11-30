"""Continue actual clamped time harmonics on a single measured initial full metric."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, lsmr


HERE=Path(__file__).resolve().parent


def load(name):
    k=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    z=importlib.util.module_from_spec(k)
    k.loader.exec_module(z)
    return z


T=load("3f95_strong_initial_metric_time_harmonics")
S=load("3f95_strong_stationary_cap_windows")
REGISTERED="f7a1254899f2ea8777101335f2cac5a3b3c18be357762cf7dddda0cb8fd90f39"
COARSE="a76229a93225e651e3e876c683013ef97465b2f9bab2f5253a70dae62d749acb"


def phases(n,stride):
    d=2*np.pi/n
    jj=np.unique(np.r_[np.arange(0,int(T.ETA0/d)+1,stride),int(T.ETA0/d)]).astype(int)
    return [(-j*d,j) for j in jj]+[(-T.ETA0,None)]


def times(out,h):
    val=tuple(np.zeros_like(a) for a in next(iter(out.values())))
    for (k,parity),items in out.items():
        b=-2*np.sin(k*h/2)**2 if parity=="cos" else np.sin(k*h)
        for a,q in zip(val,items):
            a+=b*q
    return val


def all_six(field,c):
    x=field.radial(c,0)
    v=field.radial(c,1)
    if len(field.B)==2:
        field.B=field.B+(csr_matrix(T.basis(field.n,field.t,2)/field.L**2),)
    a=field.radial(c,2)
    angular=field.angle_derivative
    return tuple(field.synth(z) for z in (x,v,angular(x),a,angular(v),angular(angular(x))))


def evaluation_shapes(n,m,t,u,L):
    if len(u)>6*m:
        return T.Shapes(n,m,t,u,L)
    # These are fixed validation nodes. Evaluation is possible at any chosen
    # angles, including a grid too sparse to reconstruct the complete control series.
    resolved=2*np.pi*np.arange(6*m+3)/(6*m+3)
    field=T.Shapes(n,m,t,resolved,L)
    field.u,field.nu=np.asarray(u),len(u)
    columns=np.empty((len(u),1+2*m))
    columns[:,0]=1
    arg=np.asarray(u)[:,None]*field.freq[None,:]
    columns[:,1::2],columns[:,2::2]=np.cos(arg),np.sin(arg)
    field.synth=lambda a:np.einsum("uk,tkc->tuc",columns,a,optimize=True)
    return field


def increments(data,groups,t,u,six=False):
    cache={}
    for n,m,controls in groups:
        basis=evaluation_shapes(n,m,t,u,data.L)
        for key,c in controls.items():
            jets=all_six(basis,c) if six else basis.jets(c)
            if key in cache:
                for x,z in zip(cache[key],jets):
                    x+=z
            else:
                cache[key]=jets
    return cache


def coefficients(v,u,cache):
    a={0:(v.copy(),u.copy())}
    for k in sorted({h for h,_ in cache}):
        pairs=tuple(.5*(x-1j*y) for x,y in zip(cache[k,"cos"],cache[k,"sin"]))
        a[k]=pairs
        a[-k]=tuple(x.conjugate() for x in pairs)
        for x,y in zip(a[0],cache[k,"cos"]):
            x-=y
    return a


def gram(a,b):
    return np.stack((T.dot(a,a),T.dot(a,b),T.dot(b,b)),axis=-1)


class Residual:
    def __init__(self,data,groups,t,u,n,m):
        self.t,self.u=t,u
        self.v,self.w=data.tensor(t,u)
        self.cache=increments(data,groups,t,u)
        self.coeff=coefficients(self.v,self.w,self.cache)
        self.field=T.Shapes(n,m,t,u,data.L)
        self.op=T.MetricOperator(self.field,self.v,self.w)
        e,g=self.op.e,self.op.g
        self.scales=np.stack((1/e,self.op.cross,1/g),axis=-1)
        self.target=np.fft.rfft(gram(self.v,self.w),axis=1)/len(u)
        self.spatial0=u[0]
        self.weight=self.hot_weights(data.tensor(t,u-T.ETA0))

    def harmonic(self,k):
        # Temporal Fourier at fixed rotating material coordinate v.  The initial
        # full Gram at v+h has time coefficient equal to its spatial mode at v.
        target=self.target[:,k,None,:]*np.exp(1j*k*(self.u-self.spatial0))[None,:,None]
        val=target.copy()
        for i,(v,w) in self.coeff.items():
            partner=self.coeff.get(k-i)
            if partner is None:
                continue
            p,q=partner
            val[:,:,0]-=T.dot(v,p)
            val[:,:,1]-=T.dot(v,q)
            val[:,:,2]-=T.dot(w,q)
        return val*self.scales

    def hot_weights(self,end):
        weights,receipt=load("3f95_short_temporal_peak_weights").phase_peak_weights(
            self.v,self.w,self.cache,end,phases(len(self.u),1))
        T.emit("current-position-true-generalized-Gram-spatial-weights",**receipt)
        return np.sqrt(weights)

    def solve(self,bands,iterations,damp):
        scores=[]
        for k in range(3,min(self.field.nu//2,3*self.field.m+1),3):
            a=self.harmonic(k)
            energy=np.sum(abs(a)**2,axis=-1)
            scores.append((float(np.mean(self.weight**2*energy)+.09*np.max(energy)),k))
        selected=[k for _,k in sorted(scores,reverse=True)[:bands]]
        w=self.weight[:,:,None]
        op=self.op
        A=LinearOperator(op.operator.shape,matvec=lambda y:(op.mv(y).reshape(op.v.shape)*w).ravel(),
            rmatvec=lambda z:op.rmv(z.reshape(op.v.shape)*w),dtype=float)
        cs={}
        T.emit("nonlinear-Fourier-residual-frequency-order",order=selected,spans=self.field.n,spatial=self.field.m,
               radial=len(self.t),angles=len(self.u),weight_max=float(self.weight.max()))
        for k in selected:
            a=2*self.harmonic(k)
            for parity,rhs in (("cos",a.real),("sin",-a.imag)):
                b=(rhs*w).ravel()
                fit=lsmr(A,b,damp=damp,maxiter=iterations,atol=1e-8,btol=1e-8)
                cs[k,parity]=op.riesz.apply(fit[0].reshape(self.field.shape))
                T.emit("current-residual-physical-LSMR",k=k,parity=parity,istop=int(fit[1]),iterations=int(fit[2]),
                       normr=float(fit[3]),normar=float(fit[4]),normA=float(fit[5]),condA=float(fit[6]),normx=float(fit[7]),
                       measured_weighted_residual=float(np.linalg.norm(A@fit[0]-b)/max(np.linalg.norm(b),1e-45)))
        return (self.field.n,self.field.m,cs)


class Monitor:
    def __init__(self,data,t,u,stride,label):
        self.data,self.t,self.u,self.label=data,t,u,label
        self.v,self.w=data.tensor(t,u)
        self.endpoint=data.tensor(t,u-T.ETA0)
        self.phase=phases(len(u),stride)

    def sweep(self,old,direction,factors):
        cache=increments(self.data,old,self.t,self.u)
        change=increments(self.data,[direction],self.t,self.u)
        rows={s:dict(peak=-1.,sum=0.,linear=0.,correction=0.) for s in factors}
        for h,j in self.phase:
            tv,tw=self.endpoint if j is None else (np.roll(self.v,j,axis=1),np.roll(self.w,j,axis=1))
            a,b=times(cache,h)
            v,w=self.v+a,self.w+b
            dv,dw=times(change,h)
            for s,row in rows.items():
                peak,ss,lin,quad,err,ij=T.metrics(v,w,tv,tw,dv,dw,s)
                if err>7e-13:raise ArithmeticError("Direct position and polarized full initial Gram disagree")
                row["sum"]+=ss
                row["linear"]=max(row["linear"],lin)
                row["correction"]=max(row["correction"],quad)
                if peak>row["peak"]:
                    row.update(peak=peak,at=[float(self.t[ij[0]]),float(self.u[ij[1]]),float(h+T.ETA0)])
        for row in rows.values():
            row["rms"]=float(np.sqrt(row.pop("sum")/(len(self.phase)*len(self.t)*len(self.u))))
        return rows


def geometry(data,groups):
    t=np.unique(np.r_[0.,1.,T.HOT,np.linspace(0,1,97),np.linspace(.00007,.16,49)])
    u=2*np.pi*(np.arange(270)+.263)/270
    raw=S.complete(data,t,u)
    cache=increments(data,groups,t,u,six=True)
    limits=dict(K=0.,support=np.inf,norm=0.,mixed=0.,height=np.inf,area=np.inf)
    for h,j in phases(len(u),4):
        p,v,w,a,b,c=[base+dv for base,dv in zip(raw,times(cache,h))]
        z=np.cross(v,w)
        area=np.linalg.norm(z,axis=-1)
        if area.min()<1e-9:return False,{"area":float(area.min())}
        normal=-z/area[:,:,None]
        l,m,n=[T.dot(normal,q) for q in (a,b,c)]
        E,F,G=T.dot(v,v),T.dot(v,w),T.dot(w,w)
        ave=(G*l-2*F*m+E*n)/(2*area**2)
        curv=abs(ave)+np.sqrt(np.maximum(0,ave**2-(l*n-m*m)/area**2))
        limits["K"]=max(limits["K"],float(curv.max()))
        limits["area"]=min(limits["area"],float(area.min()))
        limits["support"]=min(limits["support"],float(T.dot(normal,p).min()))
        limits["norm"]=max(limits["norm"],float(np.linalg.norm(p,axis=-1).max()))
        limits["mixed"]=max(limits["mixed"],float(np.hypot(np.hypot(p[:,:,0],p[:,:,1])+2.197,abs(p[:,:,2])+.233).max()))
        limits["height"]=min(limits["height"],float(p[:,:,2].min()))
    ok=limits["K"]<9.52 and limits["area"]>.05 and limits["support"]>.115 and limits["norm"]<1.737 and limits["mixed"]<3.590 and limits["height"]>.348
    return bool(ok),limits


def scale(group,alpha):
    n,m,c=group
    return n,m,{k:alpha*v for k,v in c.items()}


def save_group(out,group):
    n,m,c=group
    np.savez(out,**{f"{k}_{parity}":v for (k,parity),v in c.items()})
    return T.sha(out)


def coarse(data,output):
    t=np.unique(np.r_[np.linspace(0,1,85),T.HOT,np.linspace(0,.16,31)])
    u=2*np.pi*np.arange(144)/144
    v,w=data.tensor(t,u)
    field=T.Shapes(32,12,t,u,data.L)
    c=T.fit(T.MetricOperator(field,v,w),3,90,.018)
    group=scale((32,12,c),.5)
    ident=save_group(output,group)
    hit=data.identity["bridge_initial_metric_sha256"]==REGISTERED
    T.emit("actual-coarse-initial-metric-group",same_registered_initial_metric=hit,same_registered_position=ident==COARSE,
           fixed_metric=data.identity["bridge_initial_metric_sha256"],group=ident)
    return group


def fixture():
    obj=T.Synthetic()
    t=np.unique(np.r_[np.linspace(0,1,29),T.HOT])
    u=2*np.pi*(np.arange(150)+.27)/150
    shape=(obj.n-1,9,3)
    c,q=np.zeros(shape),np.zeros(shape)
    c[4,1,2],q[4,2,2]=obj.amp,-obj.amp
    exact=(obj.n,4,{(3,"cos"):c,(3,"sin"):q})
    initial=scale(exact,.4)
    R=Residual(obj,[initial],t,u,24,8)
    gap=0.
    for h,j in phases(len(u),3)[:-1]:
        a,b=times(R.cache,h)
        physical=(np.roll(gram(R.v,R.w),j,axis=1)-gram(R.v+a,R.w+b))*R.scales
        components=R.harmonic(0).real.copy()
        for k in (3,6):
            components+=2*np.real(R.harmonic(k)*np.exp(1j*k*h))
        gap=max(gap,float(abs(physical-components).max()))
    R2=Residual(obj,[exact],t,u,24,8)
    vanish=max(float(abs(R2.harmonic(k)).max()) for k in (0,3,6))
    if gap>1e-14 or vanish>1e-14:raise ArithmeticError(("Wrong coupled residual time Fourier convolution",gap,vanish))
    # Full high modes at sparse, shifted inherited points must use direct
    # evaluation. They may not be discarded, folded as an assumed low mode,
    # or used to infer coefficients by underresolved FFT.
    ss=2*np.pi*(np.arange(144)+.371)/144
    direct=evaluation_shapes(16,32,t,ss,obj.L)
    high=np.zeros(direct.shape);high[4,63,0]=.017;high[4,64,1]=-.023
    P,V,U,A,B,D=all_six(direct,high)
    c0,s0=np.cos(96*ss),np.sin(96*ss)
    f0=np.stack((.017*c0,-.023*s0,0*c0),axis=1)
    f1=np.stack(((-96*.017+.023)*s0,(-96*.023+.017)*c0,0*c0),axis=1)
    f2=np.stack(((-96**2*.017+2*96*.023-.017)*c0,(96**2*.023-2*96*.017+.023)*s0,0*c0),axis=1)
    rs=[T.basis(16,t,j)[:,4,None,None]/obj.L**j for j in range(3)]
    checks=[np.max(abs(x-r*y)) for x,r,y in zip((P,V,U,A,B,D),(rs[0],rs[1],rs[0],rs[2],rs[1],rs[0]),(f0,f0,f1,f0,f1,f2))]
    if max(checks)>1e-12:raise ArithmeticError(("Incorrect high spatial modes on inherited validation sites",checks))
    T.emit("actual-finite-high-mode-sparse-observer-jet-fixture",spatial_frequency=96,angles=144,errors=list(map(float,checks)))
    T.emit("true-current-Fourier-quadratic-fixture",nonzero_parent_convolution=gap,exact_group_residual=vanish)


def main(o):
    data=T.Actual(o.manifest,o.prefix)
    o.work.mkdir(parents=True,exist_ok=False)
    T.emit("fixed-initial-metric-continuation",inputs=data.identity)
    g0=coarse(data,o.work/"coarse.npz")
    groups=[g0]
    refs=[T.sha(o.work/"coarse.npz")]
    grids=[
        (np.unique(np.r_[np.linspace(0,1,85),T.HOT,np.linspace(0,.16,31)]),2*np.pi*np.arange(144)/144,2,"pilot-design"),
        (np.unique(np.r_[0.,1.,T.HOT,(np.arange(96)+.39)/97,np.linspace(.00002,.16,35)]),2*np.pi*(np.arange(174)+.37)/174,1,"pilot-independent"),
        (np.unique(np.r_[0.,1.,T.HOT,np.linspace(0,1,179),np.linspace(.000037,.22,77),.03766235294117647]),
         2*np.pi*(np.arange(276)+.219)/276,2,"new-dense-holdout")]
    monitors=[Monitor(data,*g) for g in grids]
    coarse_ok,coarse_shape=geometry(data,groups)
    T.emit("actual-coarse-sampled-geometry",physical=refs[0],passed=coarse_ok,limits=coarse_shape)
    if not coarse_ok:
        # Retain the original .5 validation as a separate measured response.  Keep the
        # metric and all baseline data fixed while moving to a geometry-admissible start.
        for fraction in (.75,.5,.25,.125,.0625,0.):
            first=scale(g0,fraction)
            ok,limits=geometry(data,[first])
            T.emit("current-initial-metric-shape-backtrack",coarse_fraction=fraction,passed=ok,limits=limits)
            if ok:
                groups=[first]
                refs=[save_group(o.work/"geometry-start.npz",first)]
                break
        else:
            raise ValueError("Even the unchanged source exceeded its sampled bridge geometry bounds")
    for n,m,count,it in ((64,22,8,o.iterations),(96,32,12,o.fine_iterations)):
        t=np.unique(np.r_[np.linspace(0,1,2*n+1),T.HOT,np.linspace(.00004,.20,n+1),.03766235294117647,.18958762886597938])
        nu=12*m
        u=2*np.pi*(np.arange(nu)+.21)/nu
        operator=Residual(data,groups,t,u,n,m)
        proposal=operator.solve(count,it,.006)
        del operator
        alphas=(0.,.03125,.0625,.125,.25,.375,.5,.625,.75,.875,1.,1.125)
        checks=[grid.sweep(groups,proposal,alphas) for grid in monitors]
        if len(groups)==1 and refs[0]==COARSE and data.identity["bridge_initial_metric_sha256"]==REGISTERED:
            expected=(.001780391315174081,.0018121564392118243)
            if max(abs(rows[0.]["peak"]-val) for rows,val in zip(checks[:2],expected))>3e-13:
                raise ArithmeticError("The original two complete pilot grid maxima do not reproduce")
        candidates=[a for a in alphas if a and all(rows[a]["peak"]<rows[0.]["peak"] for rows in checks)]
        accepted=0.
        for a in sorted(candidates,key=lambda v:max(q[v]["peak"] for q in checks)):
            group=scale(proposal,a)
            yes,shape=geometry(data,groups+[group])
            T.emit("true-nonlinear-group-sampled-geometry",spans=n,alpha=a,passed=yes,limits=shape)
            if yes:
                groups.append(group)
                refs.append(save_group(o.work/f"increment-{n}.npz",group))
                accepted=a
                break
        T.emit("actual-same-metric-time-group-level",spans=n,modes=m,selected=accepted,groups=refs,
               fixed_metric=data.identity["bridge_initial_metric_sha256"],
               zero_group_preserves_all_previous_positions=True,
               validation=[dict(grid=z.label,before=rows[0.],after=rows[accepted]) for z,rows in zip(monitors,checks)])
    T.emit("time-harmonic-continuation-result",fixed_metric=data.identity["bridge_initial_metric_sha256"],
           complete_position_groups=refs,
           scope="true clamped bridge positions evaluated on identical three finite spacetime grids and own sampled geometry")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    inp=ap.add_mutually_exclusive_group(required=True)
    inp.add_argument("--manifest",type=Path)
    inp.add_argument("--prefix",type=Path)
    inp.add_argument("--fixture",action="store_true")
    ap.add_argument("--work",type=Path)
    ap.add_argument("--iterations",type=int,default=210)
    ap.add_argument("--fine-iterations",type=int,default=260)
    o=ap.parse_args()
    if o.fixture:
        fixture()
    elif o.work:
        main(o)
    else:
        ap.error("An actual input also requires --work")
