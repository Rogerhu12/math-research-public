"""Resume the exact eight f7 physical groups and exchange priced spacetime constraints."""
import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("coupled_peak",HERE/"3f95_strong_temporal_coupled_peak_positions.py")
P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
C,T=P.C,P.T
METRIC=C.REGISTERED
COMPLETE="f09b868cc9aac557a4ab8cfe38614d56f9f4568f5ed9aa3926534580813374ce"
PARENT="ab15af73cad6c51a83daac0a21107f071110e68f99af4e131bed5f3d3bde9d4e"
ZERO=("a76229a93225e651e3e876c683013ef97465b2f9bab2f5253a70dae62d749acb",
      "edd843f69e3beb7df8632163a97aedaa2547a95d70ab997b9c5e4e60dd6547bc",
      "f7e5c1b805c14e873a9313666fa5460febf381144e32cc2d86569156e09661d3")


def events(path):
    rows=[]
    for line in path.read_text().splitlines():
        at=line.find("{")
        if at<0:continue
        try:r=json.loads(line[at:])
        except ValueError:continue
        if isinstance(r,dict):rows.append(r)
    accepted=[r for r in rows if r.get("stage")=="coupled-time-position-selection"]
    end=[r for r in rows if r.get("stage")=="actual-spacetime-spectral-continuation-result"]
    history=list(ZERO)
    if len(accepted)!=5 or len(end)!=1:raise ValueError("Incomplete original spacetime record")
    for i,r in enumerate(accepted,1):
        s=r["selected"]
        if not s or s["step"]!=i or r["metric"]!=METRIC:raise ValueError("Different actual spacetime input")
        history.append(s["physical_increment"])
        if r["position_groups"]!=history:raise ValueError("Incomplete physical increment ancestry")
    if end[0]["metric"]!=METRIC or end[0]["position_groups"]!=history or history[-1]!=PARENT:
        raise ValueError("The authentic original terminal field did not occur")
    return [r["selected"] for r in accepted]


def grids(data,extra):
    out=[
        C.Monitor(data,np.unique(np.r_[np.linspace(0,1,85),T.HOT,np.linspace(0,.16,31)]),
                  2*np.pi*np.arange(144)/144,2,"pilot-design"),
        C.Monitor(data,np.unique(np.r_[0.,1.,T.HOT,(np.arange(96)+.39)/97,np.linspace(.00002,.16,35)]),
                  2*np.pi*(np.arange(174)+.37)/174,1,"pilot-independent"),
        C.Monitor(data,np.unique(np.r_[0.,1.,T.HOT,np.linspace(0,1,179),np.linspace(.000037,.22,77),.03766235294117647]),
                  2*np.pi*(np.arange(276)+.219)/276,2,"new-dense-holdout")]
    if extra:
        nu=336
        z=C.Monitor(data,np.unique(np.r_[0.,1.,(np.arange(139)+.27)/139,np.linspace(.00005,.255,121),T.HOT]),
                    2*np.pi*(np.arange(nu)+.133)/nu,3,"fine-left-and-full-bridge")
        jj={j for _,j in z.phase if j is not None}
        jj.update(range(14,32))
        z.phase=[(-j*2*np.pi/nu,j) for j in sorted(jj)]+[(-T.ETA0,None)]
        out.append(z)
    return out


def replay(data,old,history,record,work):
    monitors=grids(data,False)
    if tuple(history)!=ZERO or data.identity["bridge_initial_metric_sha256"]!=METRIC:
        raise ValueError("Required the actual f09b complete metric and three original f7 groups")
    for z in record:
        tables=[P.gather(data,old,g,(15,12)) for g in monitors]
        rows,_=P.choose_rows(tables,128)
        green=P.Green(rows,96,32,data.L,16)
        proposal,_=green.propose(z["tau"])
        group=C.scale(proposal,z["step_size"])
        ident=C.save_group(work/f"replay-{z['step']}.npz",group)
        if ident!=z["physical_increment"]:raise ValueError(("The recorded physical step did not reproduce",ident,z["physical_increment"]))
        score=[m.sweep(old,proposal,[z["step_size"]])[z["step_size"]]["peak"] for m in monitors]
        if max(abs(v-r["peak"]) for v,r in zip(score,z["sampled"],strict=True))>2e-13:
            raise ArithmeticError("Original whole material/phase observer differs")
        old.append(group);history.append(ident)
        T.emit("exact-replay-of-prior-real-spacetime-increment",group=ident,grid_peaks=score)
    return old,history


def coordinates(v,w,tv,tw):
    e,f,g=T.dot(tv,tv),T.dot(tv,tw),T.dot(tw,tw)
    a,b=np.sqrt(e),np.sqrt(g-f*f/e)
    return v/a[...,None],(w-(f/e)[...,None]*v)/b[...,None],a,b,f/e


class Grid:
    def __init__(self,data,old,m):
        self.m=m;self.data=data
        self.cache=C.increments(data,old,m.t,m.u)

    def increment(self,group):
        return C.increments(self.data,[group],self.m.t,self.m.u)

    def append(self,group):
        for key,val in self.increment(group).items():
            if key not in self.cache:self.cache[key]=val
            else:
                for t,v in zip(self.cache[key],val):t+=v

    def scan(self,group=None,factors=(0.,),cut=0.,need_rows=True):
        m=self.m;change=None if group is None else self.increment(group)
        peaks=np.zeros(len(factors));winners=[None]*len(factors)
        bins={}
        for h,j in m.phase:
            if h==0:continue
            base_v,base_u=C.times(self.cache,h)
            v,w=m.v+base_v,m.w+base_u
            tv,tw=m.endpoint if j is None else (np.roll(m.v,j,axis=1),np.roll(m.w,j,axis=1))
            c,d,a,b,ratio=coordinates(v,w,tv,tw)
            X,Y,Z=T.dot(c,c)-1,T.dot(c,d),T.dot(d,d)-1
            if change is None:
                dE,dF,dG=0.,0.,0.;qE,qF,qG=0.,0.,0.
            else:
                dv,du=C.times(change,h);pv=dv/a[...,None];pu=(du-ratio[...,None]*dv)/b[...,None]
                dE,dF,dG=2*T.dot(c,pv),T.dot(c,pu)+T.dot(d,pv),2*T.dot(d,pu)
                qE,qF,qG=T.dot(pv,pv),T.dot(pv,pu),T.dot(pu,pu)
            for k,alpha in enumerate(factors):
                ex,fx,gx=X+alpha*(dE+alpha*qE),Y+alpha*(dF+alpha*qF),Z+alpha*(dG+alpha*qG)
                wall=T.spectrum(ex,fx,gx);i,u0=np.unravel_index(wall.argmax(),wall.shape)
                if wall[i,u0]>peaks[k]:peaks[k]=wall[i,u0];winners[k]=[float(m.t[i]),float(m.u[u0]),float(T.ETA0+h)]
            if not need_rows:continue
            # Price signed *trial* Rayleigh directions. Pull each back to the
            # original parent coefficients and record the parent intercept.
            ex,fx,gx=X+cut*(dE+cut*qE),Y+cut*(dF+cut*qF),Z+cut*(dG+cut*qG)
            mid,rad=(ex+gx)/2,np.hypot((ex-gx)/2,fx);angle=.5*np.arctan2(2*fx,ex-gx)
            for sign in (1,-1):
                val=sign*mid+rad
                # A winner per physical rectangular site bucket. Angles are
                # not folded for evaluation of the actual tangents or target.
                for rs in np.array_split(np.arange(len(m.t)),14):
                    for us in np.array_split(np.arange(len(m.u)),10):
                        am=val[np.ix_(rs,us)];ri,ui=np.unravel_index(am.argmax(),am.shape)
                        i,jj=rs[ri],us[ui]
                        score=float(val[i,jj])
                        if score<=0:continue
                        tt,uu=float(m.t[i]),float(m.u[jj])
                        phase=float(angle[i,jj]+(np.pi/2 if sign<0 else 0.))
                        key=(int(tt*90),int((uu%(2*np.pi/3))*40),int(-h*35),sign)
                        if key in bins and bins[key][0]>=score:continue
                        ca,sa=np.cos(phase),np.sin(phase)
                        intercept=sign*(X[i,jj]*ca*ca+2*Y[i,jj]*ca*sa+Z[i,jj]*sa*sa)
                        wu=sa/b[i,jj];wv=ca/a[i,jj]-ratio[i,jj]*wu
                        unit=wv*v[i,jj]+wu*w[i,jj]
                        row=(float(intercept),tt,uu,float(h),sign,2*sign*wv*unit,2*sign*wu*unit,m.label)
                        bins[key]=(score,row,phase)
        return peaks,winners,bins

def selected(tables,count):
    top=[]
    for vv in tables:
        top.extend(sorted(vv.values(),key=lambda q:-q[0])[:12])
    top+=sorted((entry for z in tables for entry in z.values()),key=lambda q:-q[0])
    result=[];seen=set()
    for score,row,theta in top:
        _,t,u,h,sg,*_=row
        key=(int(t*160),int((u%(2*np.pi/3))*70),int(-h*55),sg,int((theta%np.pi)*8))
        if key in seen:continue
        result.append((row,key));seen.add(key)
        if len(result)>=count:break
    return result


def step(data,old,obs,round_id,n,m,bands,work):
    initial=[g.scan() for g in obs]
    before=np.array([item[0][0] for item in initial])
    rows,seen=zip(*selected([q[2] for q in initial],160))
    rows,seen=list(rows),set(seen)
    candidates=[]
    T.emit("actual-f7-full-domain-spacetime-parent",round=round_id,peaks=before.tolist(),
           sites=[d[1][0] for d in initial],space=[n,m,bands])
    for exchange in range(3):
        solver=P.Green(rows,n,m,data.L,bands)
        probe=[];factors=(.03125,.0625,.125,.25,.5,.75,1.,1.5,2.)
        for tau in ((2.,12.) if exchange==0 else (6.,34.)):
            d,receipt=solver.propose(tau)
            lines=[g.scan(d,factors,need_rows=False)[0] for g in obs]
            peaks=np.array(lines)
            for k,alpha in enumerate(factors):
                if np.all(peaks[:,k]<before-2e-14):
                    candidates.append((float(peaks[:,k].max()),tau,alpha,exchange,d))
            probe.append((float(peaks[:,6].max()),tau,d))
            T.emit("true-spacetime-exchanged-positions",round=round_id,exchange=exchange,rows=len(rows),
                   probe=receipt,scale_one=peaks[:,6].tolist(),best_observed=float(peaks.max(axis=0).min()))
        if exchange<2:
            # The unit step is priced even when the best admissible ray is
            # shorter. Its violating material/time sites become linear supports.
            _,_,d=min(probe,key=lambda z:z[0])
            violations=[g.scan(d,(1.,),cut=1.)[2] for g in obs]
            added=0
            for row,key in selected(violations,120):
                if key in seen:continue
                rows.append(row);seen.add(key);added+=1
                if added==70:break
            if not added:break
    for _,tau,alpha,exchange,d in sorted(candidates,key=lambda v:v[0]):
        trial=C.scale(d,alpha)
        ok,geometry=C.geometry(data,old+[trial])
        if not ok:
            T.emit("actual-f7-coupled-geometry-backtrack",round=round_id,exchange=exchange,tau=tau,alpha=alpha,limits=geometry)
            continue
        # Re-evaluate the full nonlinear trial on each original and added
        # observer through the independent original direct tangent evaluator.
        verify=[g.m.sweep(old,d,(0.,alpha)) for g in obs]
        peaks=[x[alpha]["peak"] for x in verify]
        if not all(x[alpha]["peak"]<x[0.]["peak"]-2e-14 for x in verify):continue
        if max(abs(x[0.]["peak"]-b) for x,b in zip(verify,before,strict=True))>2e-12:
            raise ArithmeticError("Parent cached tangent differs from literal additive temporal fields")
        sha=C.save_group(work/f"fullmark-{round_id:02d}.npz",trial)
        return trial,dict(step=round_id,physical_increment=sha,exchange=exchange,tau=tau,alpha_hex=float(alpha).hex(),
                          space=[n,m,bands],before=before.tolist(),after=peaks,sites=[x[alpha]["at"] for x in verify],geometry=geometry)
    return None,dict(step=round_id,before=before.tolist(),candidates=len(candidates),rows=len(rows))


def fixture():
    data=T.Synthetic();t=np.linspace(0,1,35);u=2*np.pi*(np.arange(66)+.39)/66
    monitor=C.Monitor(data,t,u,2,"pulse")
    n,m=16,4
    rng=np.random.default_rng(827)
    cg=np.zeros((15,9,3));sg=cg.copy()
    cg[4,1,2],sg[4,2,2]=data.amp,-data.amp
    old=[C.scale((n,m,{(3,"cos"):cg,(3,"sin"):sg}),.42)]
    test=(n,m,{k:rng.normal(size=cg.shape)*8e-5 for k in P.modes(m,2)})
    g=Grid(data,old,monitor)
    a=(0.,.17,.6);peaks,_,bins=g.scan(test,a,cut=.6)
    direct=monitor.sweep(old,test,a)
    err=max(abs(gp-direct[k]["peak"]) for gp,k in zip(peaks,a))
    back=0.
    for _,row,_ in list(bins.values())[::max(1,len(bins)//20)]:
        r,t0,u0,h,sign,p,q,lab=row
        dv,du=C.times(C.increments(data,[test],[t0],[u0]),h)
        v,w=data.tensor([t0],[u0]);tv,tw=data.tensor([t0],[u0+h])
        cv,cw=C.times(C.increments(data,old,[t0],[u0]),h);v+=cv;w+=cw
        trial=next(x for x in P.eigenlines(v+.6*dv,w+.6*du,tv,tw) if x[0]==sign)[1].item()
        # A Rayleigh direction selected at the trial must interpolate its true
        # signed quadratic exactly. Recover its scalar coefficients by contracting
        # the parent tangent vectors with the *trial* eigenvector explicitly.
        c,d,a0,b0,ratio=coordinates(v,w,tv,tw)
        ee,ff=coordinates(v+.6*dv,w+.6*du,tv,tw)[:2]
        G=np.array([[T.dot(ee,ee).item()-1,T.dot(ee,ff).item()],[T.dot(ee,ff).item(),T.dot(ff,ff).item()-1]])
        _,vec=np.linalg.eigh(G);z=vec[:,-1 if sign==1 else 0]
        w1=z[1]/b0.item();w0=z[0]/a0.item()-ratio.item()*w1
        change=(dv*w0+du*w1)
        actual=r+.6*(np.sum(p*dv)+np.sum(q*du))+.36*sign*np.sum(change*change)
        back=max(back,abs(trial-actual))
    if err>1e-13 or back>2e-13:raise ArithmeticError(("Wrong directional spacetime pricing",err,back))
    T.emit("actual-trial-Rayleigh-at-parent-and-nonlinear-grid-fixture",observer_error=err,pulled_row_error=back)


def fixed_identity(data,prefix):
    rank=C.load("3f95_strong_complete_initial_metric_rank")
    d=rank.body(data)
    F=data.F
    if F.active or F.records or not F.mark_identical or F.seed[:3]!=(1.23,24,11):
        raise ValueError("Expected the unmodified h24 initial position")
    fields=json.loads(prefix.read_text())
    port=json.loads(Path(fields["port"]["path"]).read_text())
    ends=copy.copy(F.real_ends)
    printed=np.asarray(port["cylindricalRadialPVA"]).copy()
    printed[0,2,0]+=1.55-port["correctedAxisHeight"]
    ends.rc=np.stack([printed[:,axis,k//3] for axis,k in ends.rm],axis=1)
    _,dc=ends.incoming_modes(80)
    d["incoming_80_binary_sha256"]=hashlib.sha256(np.ascontiguousarray(dc,dtype="<f8").tobytes()).hexdigest()
    d["literal_true_rc_binary_sha256"]=hashlib.sha256(np.ascontiguousarray(F.real_ends.rc,dtype="<f8").tobytes()).hexdigest()
    d["source_sha256"]={k:T.sha(HERE/k) for k in ("3f95_strong_streamed_inlet.py","3f95_strong_replay_raised.py",
        "3f95_strong_raised_bridge.py","2ecf-r262-material-curvature-k617-cut.py","3f95_r338_closed_meshes.py",
        "3f95_r329_m15_port_replay.py","3f95_short_curvature_bridge.py")}
    if T.identifier(d)!=COMPLETE or data.identity["bridge_initial_metric_sha256"]!=METRIC:
        raise ValueError(("The complete input of R382 was not reproduced",T.identifier(d)))


def parents(o):
    events(o.original)
    data=T.Actual(None,o.prefix);fixed_identity(data,o.prefix)
    o.work.mkdir(parents=True,exist_ok=False)
    first=o.work/"coarse.npz"
    old=[C.coarse(data,first)]
    history=[T.sha(first)]
    if history[0]!=ZERO[0]:raise ValueError("The original f7 first position differs")
    for ix,(n,m,count,it,alpha) in enumerate(((64,22,8,210,.5),(96,32,12,260,.03125)),1):
        t=np.unique(np.r_[np.linspace(0,1,2*n+1),T.HOT,np.linspace(.00004,.20,n+1),.03766235294117647,.18958762886597938])
        nu=12*m;u=2*np.pi*(np.arange(nu)+.21)/nu
        solver=C.Residual(data,old,t,u,n,m)
        group=C.scale(solver.solve(count,it,.006),alpha)
        del solver
        path=o.work/f"increment-{n}.npz"
        ident=C.save_group(path,group)
        if ident!=ZERO[ix]:raise ValueError(("The true prior field on f7 differs",ident,ZERO[ix]))
        old.append(group);history.append(ident)
    T.emit("time-harmonic-continuation-result",fixed_metric=METRIC,complete_metric=COMPLETE,complete_position_groups=history,
           source="original selected frequencies, iteration counts and amplitudes from the authentic eight-group f7 job")


def main(o):
    auth=events(o.original)
    o.work.mkdir(parents=True,exist_ok=False)
    data=T.Actual(None,o.prefix);fixed_identity(data,o.prefix)
    old,history=P.load_groups(o.chain_log,o.groups,data)
    old,history=replay(data,old,history,auth,o.work)
    obs=[Grid(data,old,z) for z in grids(data,True)]
    for i in range(1,o.steps+1):
        # Zero coefficient embeds all old groups without changing their target
        # or realization. Add finer radial, spatial and temporal modes while
        # retaining the exact signed observations on all four grids.
        fine=i>=7
        trial,receipt=step(data,old,obs,i,128 if fine else 96,40 if fine else 32,21 if fine else 16,o.work)
        if trial is None and not fine:
            trial,receipt=step(data,old,obs,i,128,40,21,o.work)
        if trial is None:
            T.emit("actual-f7-no-exchanged-position-accepted",**receipt);break
        old.append(trial);history.append(receipt["physical_increment"])
        for g in obs:g.append(trial)
        T.emit("accepted-f7-true-coupled-spacetime-position",**receipt,metric=METRIC,complete_metric=COMPLETE,position_groups=history)
    T.emit("actual-f7-exchange-terminal",metric=METRIC,complete_metric=COMPLETE,position_groups=history)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--fixture",action="store_true")
    p.add_argument("--parents",action="store_true")
    for k in ("original","prefix","work","chain-log","groups"):p.add_argument("--"+k,type=Path)
    p.add_argument("--steps",type=int,default=26)
    o=p.parse_args()
    if o.fixture:fixture()
    elif o.parents and o.original and o.prefix and o.work:parents(o)
    elif all((o.original,o.prefix,o.work,o.chain_log,o.groups)):main(o)
    else:p.error("Supply authenticated original log and the same f7 simulation files")
