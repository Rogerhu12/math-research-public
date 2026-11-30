"""Couple all active spacetime peak strains in a single clamped position increment."""
import argparse
import importlib.util
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("time_continuation", HERE/"3f95_strong_initial_metric_time_continuation.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
T = C.T


def modes(m, count):
    return [(3*k, parity) for k in range(1, min(m,count)+1) for parity in ("cos","sin")]


def clock(h, keys):
    h = np.asarray(h)
    return np.stack([-2*np.sin(k*h/2)**2 if parity=="cos" else np.sin(k*h)
                     for k,parity in keys], axis=-1)


def eigenlines(v, w, tv, tw):
    e, f, g = T.dot(tv,tv), T.dot(tv,tw), T.dot(tw,tw)
    a, b = np.sqrt(e), np.sqrt(g-f*f/e)
    c, d = v/a[...,None], (w-(f/e)[...,None]*v)/b[...,None]
    x, y, z = T.dot(c,c)-1, T.dot(c,d), T.dot(d,d)-1
    center, radius = (x+z)/2, np.hypot((x-z)/2,y)
    angle = .5*np.arctan2(2*y,x-z)
    for sign in (1,-1):
        cs, sn = np.cos(angle), np.sin(angle)
        if sign<0:
            cs, sn = -sn,cs
        dual_u = sn/b
        dual_s = cs/a-f/e*dual_u
        physical = v*dual_s[...,None]+w*dual_u[...,None]
        yield sign, sign*center+radius, (sign*2*dual_s)[...,None]*physical, (sign*2*dual_u)[...,None]*physical


def gather(data, groups, grid, limits):
    cache = C.increments(data,groups,grid.t,grid.u)
    bins, peaks = {}, []
    for h,j in grid.phase:
        if h==0:
            continue
        tv,tw = grid.endpoint if j is None else (np.roll(grid.v,j,axis=1),np.roll(grid.w,j,axis=1))
        dv,dw = C.times(cache,h)
        phmax = 0.
        for sign,value,p,q in eigenlines(grid.v+dv,grid.w+dw,tv,tw):
            positive = np.where(value>0,value,0.)
            phmax = max(phmax,float(positive.max()))
            # Each subrectangle retains its real material grid site and signed branch.
            # Period folding only reduces duplicate proposals. Full sweeps retain all u.
            for tile in np.array_split(np.arange(len(grid.t)),limits[0]):
                for sector in np.array_split(np.arange(len(grid.u)),limits[1]):
                    block = positive[np.ix_(tile,sector)]
                    if not block.size:
                        continue
                    i0,j0 = np.unravel_index(block.argmax(),block.shape)
                    i,k = tile[i0],sector[j0]
                    val = float(positive[i,k])
                    if val <= 0:
                        continue
                    t,u = float(grid.t[i]),float(grid.u[k])
                    key = (int(t*55),int((u%(2*np.pi/3))*30),int(-h*25),sign)
                    if key not in bins or val>bins[key][0]:
                        bins[key]=(val,t,u,h,sign,p[i,k].copy(),q[i,k].copy(),grid.label)
        peaks.append(phmax)
    return bins,max(peaks)


def choose_rows(observations,count):
    sets, maxima = zip(*observations)
    peak = max(maxima)
    top = []
    # Keep each entire observer's true maximizer and several near-ties.
    for table in sets:
        top.extend(sorted(table.values(),key=lambda x:-x[0])[:12])
    row_list=sorted((z for t in sets for z in t.values()),key=lambda a:-a[0])
    top+=row_list
    out,seen=[],set()
    for row in top:
        val,t,u,h,sign,*_=row
        key=(int(t*110),int((u%(2*np.pi/3))*48),int(-h*40),sign)
        if key in seen or val<.5*peak:
            continue
        out.append(row)
        seen.add(key)
        if len(out)>=count:
            break
    if not out:
        raise ArithmeticError("No positive signed generalized stretch rows")
    return out,peak


class Green:
    def __init__(self,rows,n,m,length,bands):
        self.n,self.m=n,m
        self.r = np.array([s[0] for s in rows])
        t = np.array([s[1] for s in rows])
        u = np.array([s[2] for s in rows])
        h = np.array([s[3] for s in rows])
        p = np.stack([s[5] for s in rows])
        q = np.stack([s[6] for s in rows])
        self.keys=modes(m,bands)
        self.clock=clock(h,self.keys)
        self.weight=np.array([1+(k/(3*bands))**2 for k,_ in self.keys])
        r0,r1=T.basis(n,t),T.basis(n,t,1)/length
        k=3*np.arange(1,m+1)
        trig=np.empty((len(t),1+2*m))
        dt=np.zeros_like(trig)
        trig[:,0]=1
        trig[:,1::2],trig[:,2::2]=np.cos(u[:,None]*k),np.sin(u[:,None]*k)
        dt[:,1::2],dt[:,2::2]=-k*trig[:,2::2],k*trig[:,1::2]
        one=trig[:,:,None]*p[:,None,:]
        two=dt[:,:,None]*q[:,None,:]-trig[:,:,None]*T.turn(q)[:,None,:]
        # G[i] is the physical covector on every (radial,sine/cosine,XYZ) coefficient.
        G=r1[:,:,None,None]*one[:,None,:,:]+r0[:,:,None,None]*two[:,None,:,:]
        self.spatial=G
        self.green=np.empty_like(G)
        riesz=T.Riesz(n,m,length)
        for j,L in enumerate(riesz.factors):
            sel=slice(0,1) if j==0 else slice(2*j-1,2*j+1)
            cols=G[:,:,sel,:].transpose(1,0,2,3).reshape(n-1,-1)
            z=solve_triangular(L,cols,lower=True,check_finite=False)
            ans=solve_triangular(L,z,lower=True,trans=1,check_finite=False)
            self.green[:,:,sel,:]=ans.reshape(n-1,len(t),-1,3).transpose(1,0,2,3)
        spatial=G.reshape(len(t),-1)@self.green.reshape(len(t),-1).T
        self.spatial_kernel=spatial
        self.kernel=.5*(spatial+spatial.T)*((self.clock/self.weight)@self.clock.T)
        self.unit=float(self.kernel.diagonal().max())
        if self.unit<=0:
            raise ArithmeticError("The proposed space has no active endpoint-compatible direction")

    def propose(self,tau):
        rscale=float(self.r.max())
        K=self.kernel/self.unit
        r=self.r/rscale
        lam=np.zeros(len(r))
        lam[r.argmax()]=1
        Kl=K@lam
        gap=0.
        # Pairwise feasible simplex ascent. Its residual is a numerical guide.
        for it in range(3200):
            v=r-tau*Kl
            add=int(v.argmax())
            live=np.flatnonzero(lam>2e-14)
            drop=int(live[v[live].argmin()])
            gap=float(v[add]-v[drop])
            if gap<2e-7:
                break
            den=tau*(K[add,add]+K[drop,drop]-2*K[add,drop])
            step=min(lam[drop],gap/max(den,1e-16))
            if add==drop or step<=1e-16:
                break
            lam[add]+=step
            lam[drop]-=step
            Kl+=step*(K[:,add]-K[:,drop])
        weights=(-tau*rscale/self.unit)*(lam[:,None]*self.clock/self.weight)
        controls=np.einsum("ik,irac->krac",weights,self.green,optimize=True)
        slopes=np.einsum("ik,ij,jk->i",self.clock,
                          self.spatial_kernel,
                          weights,optimize=True)
        pred=self.r-tau*rscale*K@lam
        if np.max(abs(pred-self.r-slopes))>3e-11*max(1.,rscale):
            raise ArithmeticError("Position controls disagree with the signed spectral kernel")
        return (self.n,self.m,dict(zip(self.keys,controls))),dict(tau=tau,points=len(r),active=int((lam>1e-8).sum()),
            pairwise_gap=gap,predicted_signed_peak=float(pred.max()),iterations=it+1)

def load_groups(log,folder,data):
    import json
    record=None
    for line in log.read_text().splitlines():
        if '"time-harmonic-continuation-result"' not in line:
            continue
        row=json.loads(line[line.index("{"):])
        if row.get("stage")=="time-harmonic-continuation-result":
            record=row
    metric=data.identity["bridge_initial_metric_sha256"]
    if record is None or record["fixed_metric"]!=metric:
        raise ValueError("Continuation output must bind the same complete physical bridge input")
    paths={T.sha(p):p for p in folder.glob("*.npz")}
    groups=[]
    for ident in record["complete_position_groups"]:
        path=paths[ident]
        with np.load(path,allow_pickle=False) as archive:
            controls={}
            for name in archive.files:
                k,parity=name.split("_")
                if parity not in ("cos","sin") or int(k)<=0:
                    raise ValueError("Invalid temporal control name")
                controls[int(k),parity]=archive[name]
        n0,a,xyz=next(iter(controls.values())).shape
        if a%2!=1 or xyz!=3 or any(v.shape!=(n0,a,3) for v in controls.values()):
            raise ValueError("Control dimensions disagree")
        groups.append((n0+1,(a-1)//2,controls))
    return groups,record["complete_position_groups"]


def production(o):
    data=T.Actual(o.manifest,o.prefix)
    groups,history=load_groups(o.chain_log,o.groups,data)
    o.work.mkdir(parents=True,exist_ok=False)
    # Identical original three complete validation grids.
    monitors=[
        C.Monitor(data,np.unique(np.r_[np.linspace(0,1,85),T.HOT,np.linspace(0,.16,31)]),
                  2*np.pi*np.arange(144)/144,2,"pilot-design"),
        C.Monitor(data,np.unique(np.r_[0.,1.,T.HOT,(np.arange(96)+.39)/97,np.linspace(.00002,.16,35)]),
                  2*np.pi*(np.arange(174)+.37)/174,1,"pilot-independent"),
        C.Monitor(data,np.unique(np.r_[0.,1.,T.HOT,np.linspace(0,1,179),np.linspace(.000037,.22,77),.03766235294117647]),
                  2*np.pi*(np.arange(276)+.219)/276,2,"new-dense-holdout")]
    metric=data.identity["bridge_initial_metric_sha256"]
    for step in range(1,o.steps+1):
        tables=[gather(data,groups,grid,(15,12)) for grid in monitors]
        rows,peak=choose_rows(tables,o.rows)
        holder=Green(rows,o.radial,o.angular,data.L,o.bands)
        successes=[]
        T.emit("true-current-spacetime-peak-sites",step=step,parent=history,metric=metric,
               whole_grid_peaks=[val for _,val in tables],samples=[list(z[:5])+[z[-1]] for z in rows[:8]],
               spatial_controls=[o.radial-1,1+2*o.angular,3],temporal_controls=len(holder.keys))
        for tau in (.8,4.,24.):
            proposal,diag=holder.propose(tau)
            factors=(0.,.03125,.0625,.125,.25,.5,1.,2.,4.)
            scored=[g.sweep(groups,proposal,factors) for g in monitors]
            if max(abs(a[0.]["peak"]-b[1]) for a,b in zip(scored,tables))>1e-12:
                raise ArithmeticError("Independent signed grid and actual direct peak disagree at the parent")
            choices=[a for a in factors if a>0 and all(v[a]["peak"]<v[0.]["peak"]-2e-14 for v in scored)]
            T.emit("all-time-position-kernel-grid-ray",step=step,**diag,lines=[[a,[v[a]["peak"] for v in scored]] for a in factors])
            choices.sort(key=lambda a:max(v[a]["peak"] for v in scored))
            # Several amplitudes survive when the best spectral choice exceeds its shape gate.
            for a in choices[:4]:
                successes.append((max(v[a]["peak"] for v in scored),a,tau,proposal,[v[a] for v in scored]))
        selected=None
        for _,a,tau,proposal,scored in sorted(successes,key=lambda trial:trial[0]):
            group=C.scale(proposal,a)
            ok,shape=C.geometry(data,groups+[group])
            T.emit("coupled-time-proposed-position-sampled-geometry",step=step,amplitude=a,tau=tau,passed=ok,limits=shape)
            if ok:
                saved=C.save_group(o.work/f"spacetime-position-{step}.npz",group)
                groups.append(group)
                history.append(saved)
                selected=dict(step=step,step_size=a,tau=tau,physical_increment=saved,shape=shape,sampled=scored)
                break
        T.emit("coupled-time-position-selection",step_id=step,selected=selected,metric=metric,position_groups=history)
        if selected is None:
            break
    T.emit("actual-spacetime-spectral-continuation-result",metric=metric,position_groups=history)


def fixture():
    data=T.Synthetic()
    n,m=16,4
    t=np.unique(np.r_[np.linspace(0,1,33),.214,.217])
    u=2*np.pi*(np.arange(72)+.37)/72
    amp=data.amp
    cg=np.zeros((n-1,1+2*m,3));sg=cg.copy()
    cg[4,1,2]=amp;sg[4,2,2]=-amp
    old=[C.scale((n,m,{(3,"cos"):cg,(3,"sin"):sg}),.4)]
    monitor=C.Monitor(data,t,u,2,"synthetic")
    obs=gather(data,old,monitor,(9,6))
    rows,peak=choose_rows([obs],42)
    space=Green(rows,n,m,data.L,3)
    proposal,diag=space.propose(2.)
    scored=monitor.sweep(old,proposal,(0.,.03125,.125,.5,1.))
    # Test an independently formed full coefficient pairing and a bilateral
    # physical Rayleigh derivative at each actual rotating-frame sample.
    rng=np.random.default_rng(731)
    change=(n,m,{key:rng.normal(size=cg.shape)*3e-4 for key in space.keys})
    scale_h=3e-5
    errors=[];adj=[]
    for i,row in enumerate(rows):
        val,tt,uu,h,sign,p,q,label=row
        
        at,bt=data.tensor([tt],[uu]);tv,tw=data.tensor([tt],[uu+h])
        aa,bb=C.times(C.increments(data,old,[tt],[uu]),h)
        d,e=C.times(C.increments(data,[change],[tt],[uu]),h)
        v,w=at+aa,bt+bb
        linear=float(np.sum(p*d)+np.sum(q*e))
        realrow=float(sum(space.clock[i,j]*np.sum(space.spatial[i]*change[2][key]) for j,key in enumerate(space.keys)))
        adj.append(abs(linear-realrow))
        fd=[]
        for s in (-scale_h,scale_h):
            fd.append(next(z for sgn,z,_,_ in eigenlines(v+s*d,w+s*e,tv,tw) if sgn==sign).item())
        errors.append(abs((fd[1]-fd[0])/(2*scale_h)-linear))
    if max(errors)>2e-7 or max(adj)>3e-13 or min(s["peak"] for s in scored.values())>=scored[0.]["peak"]-1e-9:
        raise ArithmeticError(("Full physical spectral response fixture failed",max(errors),max(adj),scored))
    T.emit("true-coupled-space-time-position-kernel-fixture",active_rows=len(rows),starting_peak=peak,
           minimum_actual_peak=min(s["peak"] for s in scored.values()),signed_derivative_error=max(errors),
           full_coefficient_pairing_error=max(adj),dual=diag)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    inputs=parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--fixture",action="store_true")
    inputs.add_argument("--prefix",type=Path)
    inputs.add_argument("--manifest",type=Path)
    parser.add_argument("--groups",type=Path)
    parser.add_argument("--chain-log",type=Path)
    parser.add_argument("--work",type=Path)
    parser.add_argument("--steps",type=int,default=5)
    parser.add_argument("--radial",type=int,default=96)
    parser.add_argument("--angular",type=int,default=32)
    parser.add_argument("--bands",type=int,default=16)
    parser.add_argument("--rows",type=int,default=128)
    options=parser.parse_args()
    if options.fixture:
        fixture()
    elif options.chain_log and options.groups and options.work:
        production(options)
    else:
        parser.error("Supply the actual group directory, its producer log and a new output directory")
