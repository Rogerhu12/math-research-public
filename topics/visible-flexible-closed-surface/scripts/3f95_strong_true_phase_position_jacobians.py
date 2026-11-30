"""Solve the current full physical metric Jacobian separately at real phase knots."""
import argparse
import json
import importlib.util
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("temporal_exchange",HERE/"3f95_strong_temporal_exchange_continuation.py")
X=importlib.util.module_from_spec(sp);sp.loader.exec_module(X)
C,T,P=X.C,X.T,X.P


class ActualJacobian:
    def __init__(self,field,riesz,v,w,tv,tw,ratio=12.):
        self.field,self.riesz=field,riesz
        self.c,self.d,self.a,self.b,self.fr=X.coordinates(v,w,tv,tw)
        e,f,g=T.dot(self.c,self.c)-1,T.dot(self.c,self.d),T.dot(self.d,self.d)-1
        self.residual=np.stack((e,np.sqrt(2.)*f,g),axis=-1)
        self.peak=T.spectrum(e,f,g)
        weight=1.+(ratio-1)*(self.peak/max(self.peak.max(),1e-30))**4
        self.weight=np.sqrt(weight/weight.mean())[:,:,None]
        self.op=LinearOperator((self.residual.size,int(np.prod(field.shape))),matvec=self.mv,rmatvec=self.rmv,dtype=float)

    def columns(self,dr,du):
        p=dr/self.a[...,None]
        q=(du-self.fr[...,None]*dr)/self.b[...,None]
        return np.stack((2*T.dot(self.c,p),np.sqrt(2.)*(T.dot(self.c,q)+T.dot(self.d,p)),2*T.dot(self.d,q)),axis=-1)

    def mv(self,z):
        coefficients=self.riesz.apply(z.reshape(self.field.shape))
        return (self.weight*self.columns(*self.field.jets(coefficients))).ravel()

    def rmv(self,z):
        e,f,g=np.moveaxis(z.reshape(self.residual.shape)*self.weight,-1,0)
        p=(2*e)[...,None]*self.c+(np.sqrt(2.)*f)[...,None]*self.d
        q=(np.sqrt(2.)*f)[...,None]*self.c+(2*g)[...,None]*self.d
        du=q/self.b[...,None]
        dr=p/self.a[...,None]-self.fr[...,None]*du
        return self.riesz.apply(self.field.adjoint(dr,du),True).ravel()

    def solve(self,iterations,damp):
        rhs=-(self.weight*self.residual).ravel()
        fit=lsmr(self.op,rhs,maxiter=iterations,damp=damp,atol=1e-8,btol=1e-8)
        coefficients=self.riesz.apply(fit[0].reshape(self.field.shape))
        dr,du=self.field.jets(coefficients)
        post=self.residual+self.columns(dr,du)
        peak=float(T.spectrum(post[:,:,0],post[:,:,1]/np.sqrt(2.),post[:,:,2]).max())
        receipt=dict(parent_peak=float(self.peak.max()),linear_peak=peak,relative_fit=float(np.linalg.norm(self.mv(fit[0])-rhs)/max(np.linalg.norm(rhs),1e-30)),
                     istop=int(fit[1]),iterations=int(fit[2]),normr=float(fit[3]),normar=float(fit[4]),condA=float(fit[6]))
        return coefficients,receipt


def reflection(c):
    # This merely chooses how the position extends beyond the requested phase interval.
    # On [−eta0,0] every prescribed node uses its own actual fit.
    out=c.copy()
    out[:,2::2]*=-1
    out[:,:,1]*=-1
    return out


def interpolate(values):
    J=len(values)-1
    if np.any(values[0]):
        raise ValueError("The initial phase increment must vanish identically")
    seq=np.stack(values+[reflection(values[j]) for j in range(J-1,0,-1)])
    ft=np.fft.rfft(seq,axis=0)/(2*J)
    out={}
    for k in range(1,J+1):
        # Physical h_j=−jπ/(3J), hence sin(3k h_j)=−sin(2πkj/(2J)).
        out[3*k,"cos"]=(1. if k==J else 2.)*ft[k].real.copy()
        out[3*k,"sin"]=2.*ft[k].imag.copy() if k<J else np.zeros_like(ft[k].real)
    error=0.
    for j,real in enumerate(values):
        h=-j*np.pi/(3*J)
        weights=P.clock(h,out)
        got=sum(w*a for w,a in zip(weights,out.values(),strict=True))
        error=max(error,float(np.max(abs(real-got))))
    if error>2e-13*max(1.,float(np.max(abs(seq)))):raise ArithmeticError(("Phase cardinal controls differ",error))
    return out,error


def solve_phase_nodes(data,old,n,m,J,iterations,ratio=12.,damp=.004):
    nu=6*J*max(2,int(np.ceil((9*m+1)/(6*J))))
    t=np.unique(np.r_[np.linspace(0,1,2*n+1),np.linspace(.00003,.245,94),T.HOT])
    u=(np.arange(nu)+.271)*2*np.pi/nu
    baseline=data.tensor(t,u)
    cache=C.increments(data,old,t,u)
    field=T.Shapes(n,m,t,u,data.L)
    riesz=T.Riesz(n,m,data.L)
    states=[np.zeros(field.shape)]
    for j in range(1,J+1):
        h=-j*np.pi/(3*J)
        # The final node -pi/3 extends beyond -eta0 by about .0122.
        # It guides a trigonometric interpolant; acceptance uses only actual phases.
        roll=j*(nu//(6*J))
        tv,tw=[np.roll(v,roll,axis=1) for v in baseline]
        dv,du=C.times(cache,h);v,w=baseline[0]+dv,baseline[1]+du
        operator=ActualJacobian(field,riesz,v,w,tv,tw,ratio)
        step,log=operator.solve(iterations,damp)
        states.append(step)
        T.emit("true-current-full-XYZ-Jacobian-at-one-phase",phase_offset=h,number=j,total=J,space=[n,m],**log)
    cs,error=interpolate(states)
    T.emit("actual-zero-initial-and-interpolated-position-controls",phase_knots=J+1,
           physical_spans=n,physical_modes=m,cardinal_coefficient_error=error)
    return n,m,cs


def ray(data,groups,direction,obs):
    factors=(.0009765625,.001953125,.00390625,.0078125,.015625,.03125,.0625,.125,.25,.5,.75,1.,1.25,1.5)
    tested=[g.scan(direction,(0.,)+factors,need_rows=False)[0] for g in obs]
    candidates=[(max(a[j+1] for a in tested),s) for j,s in enumerate(factors)
                if all(a[j+1]<a[0]-2e-14 for a in tested)]
    for _,s in sorted(candidates):
        trial=C.scale(direction,s)
        ok,limits=C.geometry(data,groups+[trial])
        if not ok:continue
        score=[g.m.sweep(groups,direction,(0.,s)) for g in obs]
        if all(z[s]["peak"]<z[0.]["peak"]-2e-14 for z in score):
            return trial,dict(alpha=s,all_before=[r[0.]["peak"] for r in score],all_after=[r[s]["peak"] for r in score],limits=limits)
    return None,dict(trials=[[s,[z[i+1] for z in tested]] for i,s in enumerate(factors)])


def combine(left,right,multiply=1.):
    n,m,a=left;nr,mr,b=right
    if n!=nr or m!=mr:raise ValueError("Use the same physical clamped basis")
    return n,m,{k:a.get(k,0.)+multiply*b.get(k,0.) for k in sorted(set(a)|set(b))}


def supported(data,old,direction,obs,n,m,J):
    # Linearized signed stretches are affine around the same unaltered parent.
    # Include the supplied global phase Jacobian displacement in the intercept
    # before solving the compensating Green kernel.
    base=[g.scan()[2] for g in obs]
    moved=[g.scan(direction,(1.,),cut=1.)[2] for g in obs]
    rows=[];seen=set()
    for q in (base,moved):
        for row,key in X.selected(q,120):
            if key not in seen:rows.append(row);seen.add(key)
    holder=P.Green(rows,n,m,data.L,J)
    full=P.clock(np.array([v[3] for v in rows]),direction[2])
    ds=np.stack([v.ravel() for v in direction[2].values()]).T
    holder.r=holder.r+np.sum((holder.spatial.reshape(len(rows),-1)@ds)*full,axis=1)
    if float(holder.r.max())<=1e-15:
        return None,dict(reason="All estimated affine supports already nonpositive on this physical proposal")
    adjusted,diag=holder.propose(5.)
    return combine(direction,adjusted),diag

def current_groups(o):
    order=None
    for line in o.physical_log.read_text().splitlines():
        at=line.find("{")
        if at<0:continue
        try:r=json.loads(line[at:])
        except ValueError:continue
        if r.get("stage") in ("actual-f7-exchange-terminal","actual-spacetime-spectral-continuation-result"):
            if r["metric"]!=X.METRIC:raise ValueError("Different initial bridge metric")
            if r.get("complete_metric",X.COMPLETE)!=X.COMPLETE:raise ValueError("Different complete material metric")
            order=r["position_groups"]
    if order is None or len(order)<8 or tuple(order[:3])!=X.ZERO or order[7]!=X.PARENT:
        raise ValueError("No authenticated f7 terminal with the eight original groups")
    by_digest={}
    for folder in o.directories:
        for path in folder.glob("*.npz"):
            digest=T.sha(path)
            if digest in order:by_digest[digest]=path
    groups=[]
    for code in order:
        path=by_digest[code]
        with np.load(path,allow_pickle=False) as z:
            c={}
            for name in z.files:
                k,p=name.split("_");freq=int(k)
                if freq<=0 or freq%3 or p not in ("cos","sin"):raise ValueError("Invalid time frequency")
                c[freq,p]=z[name]
        n,a,xyz=next(iter(c.values())).shape
        if xyz!=3 or a%2!=1 or any(z.shape!=(n,a,3) for z in c.values()):raise ValueError("Wrong spatial dimensions")
        groups.append((n+1,(a-1)//2,c))
    return groups,order


def fixture():
    synthetic=T.Synthetic()
    n,m=16,4;t=np.linspace(0,1,28);u=2*np.pi*(np.arange(72)+.17)/72;h=-.43
    v,w=synthetic.tensor(t,u);tv,tw=synthetic.tensor(t,u+h)
    v=v+.47*w;tv=tv+.47*tw
    b=T.Shapes(n,m,t,u,synthetic.L);riesz=T.Riesz(n,m,synthetic.L)
    op=ActualJacobian(b,riesz,v,w,tv,tw)
    rng=np.random.default_rng(637);y=rng.normal(size=b.shape);z=rng.normal(size=v.shape)
    left=np.dot(op.mv(y),z.ravel());right=np.dot(y.ravel(),op.rmv(z))
    adj=abs(left-right)/max(1.,abs(left),abs(right))
    pos=riesz.apply(y);dv,du=b.jets(pos);step=3e-8
    def err(v,w):
        a,d,*_=X.coordinates(v,w,tv,tw)
        return np.stack([T.dot(a,a)-1,np.sqrt(2.)*T.dot(a,d),T.dot(d,d)-1],axis=-1)
    fd=(err(v+step*dv,w+step*du)-err(v-step*dv,w-step*du))/(2*step)
    diff=np.max(abs(fd-op.columns(dv,du)))/max(1.,np.max(abs(fd)))
    states=[np.zeros(b.shape)]+[rng.normal(size=b.shape)*.003 for _ in range(11)]
    _,card=interpolate(states)
    # A real inverse solve must improve the independent nonlinear Gram on the
    # chosen phase. Tangent columns of the ripple are deliberately nonorthogonal.
    proposal,record=op.solve(110,.001)
    da,db=b.jets(proposal)
    scores=[T.metrics(v,w,tv,tw,da,db,a)[0] for a in (0.,.25,.5,1.)]
    if adj>7e-12 or diff>1e-7 or card>1e-13 or min(scores)>=scores[0]:
        raise ArithmeticError(("Nonlinear phase-node physical Jacobian fixture failed",adj,diff,card,scores))
    T.emit("phase-resolved-full-physical-Jacobian-and-position-DFT",adjoint=adj,bilateral_finite_difference=diff,
           coefficient_interpolation=card,scores=scores,proposed_fit=record)


def main(o):
    data=T.Actual(None,o.prefix);X.fixed_identity(data,o.prefix)
    groups,identities=current_groups(o)
    obs=[X.Grid(data,groups,grid) for grid in X.grids(data,True)]
    o.work.mkdir(parents=True,exist_ok=False)
    for i in range(1,o.steps+1):
        n,m,J=(72,24,12) if i==1 else (96,32,18) if i==2 else (128,40,24)
        d=solve_phase_nodes(data,groups,n,m,J,o.iterations)
        z,oplog=supported(data,groups,d,obs,n,m,J)
        candidates=[]
        for name,p in (("phase-node",d),("phase-node-and-priced-sites",z)):
            if p is None:continue
            actual,receipt=ray(data,groups,p,obs)
            T.emit("phase-resolved-full-physical-observation",step=i,branch=name,chosen=actual is not None,**receipt)
            if actual is not None:candidates.append((max(receipt["all_after"]),name,actual,receipt))
        if not candidates:
            T.emit("phase-node-level-retains-the-previous-physical-field",level=i,basis=[n,m,J],position_groups=identities)
            continue
        _,name,trial,receipt=min(candidates,key=lambda v:v[0])
        sha=C.save_group(o.work/f"phase-increment-{i}.npz",trial)
        groups.append(trial);identities.append(sha)
        for g in obs:g.append(trial)
        T.emit("actual-selected-phase-resolved-position",step=i,kind=name,group=sha,interpolation_kernel=oplog,
               metric=X.COMPLETE,physical_groups=identities,**receipt)
    T.emit("actual-phase-resolved-complete-f7-result",metric=X.COMPLETE,bridge_metric=X.METRIC,physical_groups=identities)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--fixture",action="store_true");p.add_argument("--prefix",type=Path)
    p.add_argument("--physical-log",type=Path);p.add_argument("--directories",nargs="+",type=Path)
    p.add_argument("--work",type=Path);p.add_argument("--iterations",type=int,default=220)
    p.add_argument("--steps",type=int,default=3)
    o=p.parse_args()
    if o.fixture:fixture()
    elif all((o.prefix,o.physical_log,o.directories,o.work)):main(o)
    else:p.error("Supply the complete f7 prefix and actual terminal physical groups/log")
