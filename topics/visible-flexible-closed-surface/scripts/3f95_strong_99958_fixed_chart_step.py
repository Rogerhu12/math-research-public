"""Continue the accepted joint R327 bridge on its literal full canonical chart.

The chart is fixed. Unknowns are genuine position coefficients in the compact
W96/M80 span. Every nonlinear line comparison includes all 699 x 1447 sites.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path
for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.optimize import linprog,minimize_scalar
from scipy.ndimage import convolve1d

S=Path(__file__).resolve().parent
def module(name):
    sp=importlib.util.spec_from_file_location(name,S/(name+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def digest(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def emit(stage,**data):print(json.dumps(dict(stage=stage,**data),allow_nan=False),flush=True)
def dot(a,b):return np.einsum("...i,...i->...",a,b)
def components(V,U):
    return np.column_stack((dot(V,V)-1,dot(V,U),dot(U,U)-1))
def spectrum(q):
    e,f,g=q.T;return np.abs((e+g)/2)+np.hypot((e-g)/2,f)
def directions(q,sg):
    angle=.5*np.arctan2(2*q[:,1],q[:,0]-q[:,2])+np.where(sg>0,0.,np.pi/2)
    return np.cos(angle),np.sin(angle)
def batches(n,size=512):
    for a in range(0,n,size):yield slice(a,min(a+size,n))
def desc(m):return [(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j]
def tensor(t,u):return np.repeat(t,len(u)),np.tile(u,len(t))
HOT=[(.3542889812889813,4.71682193582162),(.3542889812889813,5.749727682096705),(.005016632016632016,2.367409813188839),
     (.08817671517671517,1.517530324929109),(.0871875,.10211262428680516),(.005741772151898734,.46165010),
     (.005741772151898734,.2220129),(.005741772151898734,.3607154),(.023969620253164556,.34809856),(.023969620253164556,.3985659)]

class Field:
    def __init__(self,o,physical,clock):
        self.o=o;self.st=module("3f95_strong_streamed_inlet");self.chart=module("3f95_strong_material_warp")
        self.rp=self.chart.rp;self.br,self.mat,self.ends=self.st.physical_ports(self.rp,o.collar,o.port,1.55)
        self.ids=[digest(p) for p in (o.collar,o.port,o.frozen,o.seed,o.core,physical,clock)]
        tag=hashlib.sha256(f"{self.ids[1]}/{float(1.55).hex()}/{digest(S/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
        self.seed=self.rp.read_state(o.seed,self.ids[0],tag);self.frozen=self.rp.read_state(o.frozen,self.ids[0],tag)
        self.L=self.seed[0];half=np.pi/3;self.ref=self.rp.Replay(self.br,self.ends,(np.arange(181)+.5)*half/181)
        with np.load(o.core,allow_pickle=False) as z:self.core=z["region"].copy(),int(z["modes"]),z["C"].copy()
        with np.load(physical,allow_pickle=False) as z:
            self.meta={k:z[k].copy() for k in z.files if k!="overlapC"};self.W=z["overlapC"].copy()
            if str(z["previousSHA"])!=self.ids[4] or str(z["frozenSHA"])!=self.ids[2] or str(z["seedSHA"])!=self.ids[3]:raise ValueError("Physical dependency mismatch")
        self.cap=float(self.meta["window"][1]);self.nw=len(self.W)+1;self.M=int(self.meta["modes"]);self.desc=desc(self.M)
        with np.load(clock,allow_pickle=False) as z:
            if str(z["physicalSHA"])!=self.ids[5] or str(z["frozenSHA"])!=self.ids[2] or float(z["L"])!=self.L:raise ValueError("Chart dependency mismatch")
            self.C=z["C"].copy();self.cc=float(z["cap"]);self.sp=int(z["spans"]);self.mo=int(z["modes"])
        cert=self.chart.diffeo(self.C,self.sp,self.mo,self.cc,self.L)
        emit("fixed-complete-two-coordinate-chart",identities=self.ids,positive_map=cert)
    def coords(self,t,u):
        valid=t<=self.cc;w=np.clip(t/self.cc,0,1)
        v,ang,db=self.chart.angular(u,self.mo);values=[]
        for j,H in ((0,ang),(1,ang),(0,db)):
            p=(self.br.radial(w,self.sp,j)@self.C)/(self.L*self.cc)**j
            p[~valid]=0
            values.append(np.column_stack((np.sum(p[:,v]*H[:,v],axis=1),np.sum(p[:,~v]*H[:,~v],axis=1))))
        sh,ds,du=values
        return t+sh[:,0]/self.L,u+sh[:,1],np.column_stack((1+ds[:,0],ds[:,1],du[:,0],1+du[:,1]))
    def target(self,t):
        vals,idx=np.unique(t,return_inverse=True)
        g=np.concatenate([self.chart.fixed_metric(self.ref,self.frozen,vals[s]) for s in batches(len(vals),8)])
        return g[idx]
    def original_jets(self,t,u):
        V,U=self.chart.pair_jets(self.br,self.ends,self.seed,t,u)
        for (a,b),m,C in (self.core,(self.meta["window"],self.M,self.W)):
            mask=(t>=a)&(t<=b)
            if not mask.any():continue
            T=(t[mask]-a)/(b-a);ph=u[mask];keys=desc(m)
            for out,r,h in ((V,1,0),(U,0,1)):
                p=(self.br.radial(T,len(C)+1,r)@C)/(self.L*(b-a))**r
                out[mask]+=np.einsum("nk,nck->nc",p,self.br.angular(keys,ph,h))
        return V,U
    def grids(self):
        half=np.pi/3;n=self.nw;seed=self.seed;frozen=self.frozen;cap=self.cap
        hu=np.unique(np.r_[0.,half,(np.arange(193)+.317)*half/193,half-np.linspace(self.mat.PLATEAU,self.mat.JOINS[1],47)])
        angles=np.unique(np.concatenate([j*half+(hu if j%2==0 else half-hu) for j in range(6)]))
        sites=np.unique(np.r_[0.,1.,.095,np.linspace(0,1,seed[1]+1),np.linspace(0,1,frozen[1]+1),(np.arange(481)+.413)/481,
            .0001*np.linspace(0,1,25),1-.0001*np.linspace(0,1,25),np.linspace(*self.core[0],len(self.core[2])+2),np.linspace(0,cap,n+1)])
        if (len(sites),len(angles))!=(699,1447):raise ValueError("Different canonical observer")
        out=[tensor(sites,angles)]
        for a in (0,1):
            t=np.unique(np.r_[np.linspace(0,cap,21),np.linspace(0,.36,41),np.linspace(.055,.115,22),cap*(np.arange(79+32*a)+(.29 if a else .63))/(79+32*a),.095,
                              [h[0] for h in HOT],.4678125,.12*(np.arange(97)+(.27 if a else .69))/97])
            u=np.unique(np.r_[0.,half,(np.arange(83+32*a)+(.317 if a else .59))*half/(83+32*a),half-np.linspace(self.mat.PLATEAU,self.mat.JOINS[1],21+8*a),
                              [min(h[1]%(2*half),2*half-h[1]%(2*half)) for h in HOT]])
            out.append(tensor(t,u))
        out.append(tuple(np.asarray(HOT).T));return out
    def save(self,path,C,parent,chart_sha):
        with path.open("xb") as f:
            np.savez_compressed(f,overlapC=C,window=self.meta["window"],modes=self.M,seedSHA=self.ids[3],frozenSHA=self.ids[2],previousSHA=self.ids[4],
                                effectiveMouthSHA=self.meta["effectiveMouthSHA"],sourceSHA=digest(Path(__file__)),previousOverlaySHA=parent,fixedMaterialChartSHA=chart_sha)

class Observer:
    def __init__(self,F):
        self.F=F;grids=F.grids();self.bounds=np.cumsum([0]+[len(t) for t,u in grids]);self.t=np.concatenate([t for t,u in grids]);self.u=np.concatenate([u for t,u in grids]);n=len(self.t)
        self.V=np.zeros((n,3));self.U=np.zeros((n,3));self.J=np.empty((n,4));self.ph=np.empty(n);self.lo=np.empty(n,dtype=np.int16)
        self.r=np.zeros((n,6));self.dr=np.zeros_like(self.r)
        g=F.target(self.t);knots=np.linspace(0,1,F.nw+1)
        for s in batches(n,768):
            t,u,J=F.coords(self.t[s],self.u[s]);J[:,:2]/=np.sqrt(g[s,0,None]);J[:,2:]/=np.sqrt(g[s,1,None]);self.J[s]=J;self.ph[s]=u
            if t.min()< -2e-15 or t.max()>1+2e-15:raise ValueError("Chart leaves the physical bridge")
            t=np.clip(t,0,1);V,U=F.original_jets(t,u)
            self.V[s]=V*J[:,0,None]+U*J[:,1,None];self.U[s]=V*J[:,2,None]+U*J[:,3,None]
            y=np.clip(t/F.cap,0,1);lo=np.clip(np.searchsorted(knots,y,side="right")-4,0,len(F.W)-6);self.lo[s]=lo;ix=lo[:,None]+np.arange(6)
            for d,out in ((0,self.r),(1,self.dr)):
                allr=F.br.radial(y,F.nw,d)/(F.cap*F.L)**d
                sel=np.take_along_axis(allr,ix,axis=1)
                if np.max(abs(np.sum(abs(allr),axis=1)-np.sum(abs(sel),axis=1)))>2e-12:raise ArithmeticError("Missed a nonzero quintic basis term")
                sel[t>F.cap]=0;out[s]=sel
        half=np.pi/3;fold=np.minimum(self.u%(2*half),2*half-self.u%(2*half))
        self.bins=np.floor(self.t/.012).astype(int)*128+np.floor(fold/.035).astype(int)
        self.V0=self.V.copy();self.U0=self.U.copy()
        q=components(self.V,self.U);pk,sites=self.scores(q)
        if abs(pk[0]-.000329537530697197)>4e-12:raise ValueError(("Actual canonical predecessor mismatch",pk,sites))
        emit("bound-selected-material-physical-pair",counts=np.diff(self.bounds).tolist(),peaks=pk,sites=sites,mandatory=HOT)
    def scores(self,q):
        wall=spectrum(q);peaks=[];sites=[]
        for a,b in zip(self.bounds[:-1],self.bounds[1:]):
            i=a+np.argmax(wall[a:b]);peaks.append(float(wall[i]));sites.append([float(self.t[i]),float(self.u[i])])
        return peaks,sites
    def delta(self,C,ix=None):
        full=ix is None;total=len(self.t) if full else len(ix);dv=np.empty((total,3));du=np.empty_like(dv);F=self.F
        for s in batches(total,768):
            k=s if full else ix[s];lo=self.lo[k];r=self.r[k];dr=self.dr[k];h=self.ph[k];J=self.J[k]
            mask=np.any(abs(r)+abs(dr)>0,axis=1);P=np.zeros((len(h),3));Q=np.zeros_like(P)
            if mask.any():
                i=lo[mask];ra=r[mask];rd=dr[mask]
                f=np.zeros((len(i),C.shape[1]));df=np.zeros_like(f)
                for j in range(6):
                    block=C[i+j];f+=block*ra[:,j,None];df+=block*rd[:,j,None]
                P[mask]=np.einsum("nk,nck->nc",df,F.br.angular(F.desc,h[mask],0))
                Q[mask]=np.einsum("nk,nck->nc",f,F.br.angular(F.desc,h[mask],1))
            dv[s]=J[:,0,None]*P+J[:,1,None]*Q;du[s]=J[:,2,None]*P+J[:,3,None]*Q
        return dv,du
    def witnesses(self,q,limit):
        e,f,g=q.T;m=(e+g)/2;rad=np.hypot((e-g)/2,f);out=[]
        for side in (1,-1):
            wall=side*m+rad
            for a,b in zip(self.bounds[:-2],self.bounds[1:-1]):
                w=wall[a:b];bins=self.bins[a:b];order=np.lexsort((-w,bins));z=order[np.r_[True,np.diff(bins[order])!=0]]
                z=z[np.argsort(-w[z])[:limit]]
                out.extend((int(a+j),side) for j in z if w[j]>=.44*np.max(w))
        for j in range(self.bounds[-2],self.bounds[-1]):out.extend(((j,1),(j,-1)))
        return list(dict.fromkeys(out))
    def covectors(self,ix,sg,c,s):
        A=self.V[ix]*c[:,None]+self.U[ix]*s[:,None];J=self.J[ix]
        return (2*sg*(c*J[:,0]+s*J[:,2]))[:,None]*A,(2*sg*(c*J[:,1]+s*J[:,3]))[:,None]*A
    def gradient(self,i,side,q):
        ix=np.array([i]);sg=np.array([side]);c,s=directions(q[ix],sg);ps,pu=self.covectors(ix,sg,c,s)
        F=self.F;h=self.ph[ix];v=F.br.angular(F.desc,h,0)[0].T@ps[0];w=F.br.angular(F.desc,h,1)[0].T@pu[0]
        z=np.zeros_like(F.W);a=self.lo[i];z[a:a+6]=self.dr[i,:,None]*v+self.r[i,:,None]*w
        return z
    def basis(self,q,base):
        rows=self.witnesses(q,36);e,f,g=q.T;m=(e+g)/2;rad=np.hypot((e-g)/2,f)
        force=list(range(self.bounds[-2],self.bounds[-1]));rows.sort(key=lambda z:-(z[1]*m[z[0]]+rad[z[0]]))
        chosen=[];bins=set()
        for i,sg in [(j,1 if m[j]>=0 else -1) for j in force]+rows:
            label=(int(self.bins[i]),sg)
            if label in bins:continue
            if not np.any(self.r[i]) and not np.any(self.dr[i]):continue
            bins.add(label);chosen.append((i,sg))
            if len(chosen)>=68:break
        dirs=[];freq=np.asarray(self.F.desc)[:,1]
        for j,(i,sg) in enumerate(chosen):
            grad=self.gradient(i,sg,q)
            for cutoff in ((18.,66.) if j<22 else (35.,)):
                Z=convolve1d(grad,np.array([1.,4.,6.,4.,1.])/16,axis=0,mode="constant")/(1+(freq/cutoff)**4)
                val=float(np.sum(grad*Z))
                if val<1e-14:continue
                Z*=min(.38*base/val,.00009/max(np.max(abs(Z)),1e-30))
                dirs.append(Z)
        if not dirs:raise ValueError("Empty actual physical directions")
        return np.stack(dirs),chosen
    def supports(self,cache,q,dirs):
        stamps=list(cache);n=len(dirs);A=np.empty((len(stamps),n));b=np.empty(len(stamps));F=self.F
        for ss in batches(len(stamps),24):
            sub=[cache[k] for k in stamps[ss]];ix=np.array([z[0] for z in sub]);sg,c,s=np.array([z[1:] for z in sub]).T
            ps,pu=self.covectors(ix,sg,c,s)
            v=np.einsum("nck,nc->nk",F.br.angular(F.desc,self.ph[ix],0),ps);w=np.einsum("nck,nc->nk",F.br.angular(F.desc,self.ph[ix],1),pu)
            blocks=np.zeros((len(ix),n));lo=self.lo[ix]
            for k in range(6):
                grad=self.dr[ix,k,None]*v+self.r[ix,k,None]*w
                blocks+=np.einsum("ink,nk->ni",dirs[:,lo+k,:],grad,optimize=True)
            A[ss]=blocks;b[ss]=sg*(q[ix,0]*c*c+2*q[ix,1]*s*c+q[ix,2]*s*s)
        return A,b
    def add(self,cache,q,witness):
        ix=np.asarray([z[0] for z in witness]);sg=np.asarray([z[1] for z in witness]);cs,sn=directions(q[ix],sg)
        for i,side,c,s in zip(ix,sg,cs,sn):
            stamp=(int(i),int(side),int(np.rint(c*c*1e6)),int(np.rint(c*s*1e6)))
            cache[stamp]=(int(i),int(side),float(c),float(s))

def quadratics(V,U,dv,du):
    q=components(V,U)
    j=np.column_stack((2*dot(V,dv),dot(dv,U)+dot(V,du),2*dot(U,du)))
    h=np.column_stack((dot(dv,dv),dot(dv,du),dot(du,du)))
    return q,j,h

def solve(o,physical,clock):
    F=Field(o,physical,clock);D=Observer(F);W=F.W.copy();selected=physical;history=[];frenet=o.work/"frenet.json"
    if not frenet.exists():subprocess.run(["node",str(S/"3f95_strong_material_frenet.cjs"),str(frenet)],check=True)
    for level in range(o.continuation_steps):
        q=components(D.V,D.U);old,oldsites=D.scores(q);base=max(old);dirs,piv=D.basis(q,base);cuts={};D.add(cuts,q,D.witnesses(q,100));best=None
        emit("true-fixed-chart-active-basis",level=level+1,peaks=old,sites=oldsites,directions=len(dirs),pivots=[[float(D.t[i]),float(D.u[i]),sg] for i,sg in piv[:12]])
        for ex in range(8):
            A,b=D.supports(cuts,q,dirs);n=len(dirs)
            if ex==0:
                i,sg,c,s=next(iter(cuts.values()));test=np.cos(.51*np.arange(n)+.2)/n
                V,U=D.delta(np.tensordot(test,dirs,axes=1),np.array([i]));ray=float(sg*2*dot(c*D.V[i]+s*D.U[i],c*V[0]+s*U[0]));err=abs(ray-A[0]@test)
                if err>2e-13:raise ArithmeticError(("True position support Jacobian mismatch",err))
                emit("fixed-chart-support-adjoint-test",level=level+1,error=float(err))
            res=linprog(np.r_[np.zeros(n),1.],A_ub=np.column_stack((A/base,-np.ones(len(A)))),b_ub=-b/base,
                        bounds=[(-1.,1.)]*n+[(0.,1.000001)],method="highs",options={"dual_feasibility_tolerance":1e-9,"primal_feasibility_tolerance":1e-9})
            if not res.success:
                emit("actual-reduced-exchange-lp",status=int(res.status),message=res.message);break
            coef=res.x[:n];change=np.tensordot(coef,dirs,axes=1);dv,du=D.delta(change);_,j,h=quadratics(D.V,D.U,dv,du)
            linear=q+j;worst=float(spectrum(linear).max());lower=base*float(res.x[-1])
            # Search the actual quadratic on the complete canonical grid and both shifted
            # grids. Its upper/lower spectral walls need not form a convex quadratic.
            trials=[]
            lengths=np.array([0.,.00001,.0001,.0008,.002,.005,.01,.018,.032,.055,.09,.14,.22,.32,.45,.6,.8,1.])
            def evaluate(a):
                z=q+a*j+a*a*h;p,sites=D.scores(z)
                return max(p),p[0],float(a),p,sites
            ray=[evaluate(a) for a in lengths]
            low=int(np.argmin([v[0] for v in ray]))
            if 0<low<len(ray)-1:
                opt=minimize_scalar(lambda a:evaluate(a)[0],bounds=tuple(lengths[[low-1,low+1]]),method="bounded",options={"maxiter":12,"xatol":1e-7})
                ray.append(evaluate(opt.x))
            for union,common,a,p,sites in ray:
                if p[0]<old[0]*(1-1e-8) and max(p)<base*(1-1e-8):trials.append((max(p),p[0],a,p,sites))
            if trials:
                trial=min(trials)
                if best is None or trial[:2]<best[0][:2]:best=(trial,change.copy(),coef.copy(),ex)
            emit("actual-full-circle-spectral-exchange",level=level+1,exchange=ex+1,cuts=len(cuts),lower_estimate=lower,linear_full_union=worst,
                 best_actual=(min(trials)[3] if trials else None),alpha=(min(trials)[2] if trials else None),active_full_sites=D.scores(linear)[1])
            if worst-lower<base*3e-4:break
            keys=list(cuts);dual=-np.asarray(res.ineqlin.marginals);slack=np.asarray(res.ineqlin.residual)
            keep=np.unique(np.r_[np.flatnonzero(dual>1e-9),np.argsort(slack)[:220]])
            cuts={keys[i]:cuts[keys[i]] for i in keep};D.add(cuts,linear,D.witnesses(linear,80));D.add(cuts,q,D.witnesses(q,25))
        if best is None:break
        tr,change,coef,ex=best;_,_,alpha,_,_=tr;dv,du=D.delta(change);accepted=False
        for k,a in enumerate((alpha,alpha*.65,alpha*.35,alpha*.15)):
            V=D.V+a*dv;U=D.U+a*du;pk,site=D.scores(components(V,U))
            if not(pk[0]<old[0]*(1-1e-8) and max(pk)<base*(1-1e-8)):continue
            path=o.work/f"fixed-chart-level-{level+1}-{k}.npz";C=W+a*change;F.save(path,C,digest(selected),F.ids[-1])
            proof=o.work/f"fixed-chart-geometry-{level+1}-{k}.json"
            command=[sys.executable,"-u",str(S/"3f95_strong_rebudgeted_bridge_geometry.py"),*map(str,(o.collar,o.port,o.seed,frenet,o.core,path,proof))]
            result=subprocess.run(command,stderr=subprocess.PIPE,text=True)
            if result.returncode:
                progress=proof.with_suffix(".progress.json")
                reason="ArithmeticError: The sharper mixed or non-arm diameter budget was not demonstrated"
                if result.stderr.splitlines()[-1:]==[reason] and progress.is_file():
                    tree=json.loads(progress.read_text())
                    over=tree and tree[-1]["unresolved"]==0 and any(z["acceptedBounds"]["norm"]>=1.737 or z["acceptedBounds"]["mixed"]>=3.590 for z in tree)
                    if over:
                        emit("actual-sharper-diameter-rejection",level=level+1,alpha=a,physical=digest(path),progress=digest(progress))
                        continue
                sys.stderr.write(result.stderr);result.check_returncode()
            cert=json.loads(proof.read_text())
            emit("new-physical-continuous-geometry",level=level+1,attempt=k+1,actual=digest(path),receipt=digest(proof),remaining=cert["remaining"],checked_axis=cert["checkedAxis"],peaks=pk)
            if cert["remaining"] or cert["checkedAxis"]!=[0,.72]:continue
            with np.load(path,allow_pickle=False) as literal:delta=literal["overlapC"]-F.W
            actual_v,actual_u=D.delta(delta);V=D.V0+actual_v;U=D.U0+actual_u
            realpk,realsite=D.scores(components(V,U))
            if max(abs(np.array(realpk)-pk))>3e-12:raise ArithmeticError("Stored literal physical coefficient replay differs from line observer")
            if not(realpk[0]<old[0]*(1-1e-8) and max(realpk)<base*(1-1e-8)):continue
            pk,site=realpk,realsite;W=C;D.V,D.U=V,U;selected=path;accepted=True
            item=dict(level=level+1,physical=digest(path),fixed_chart=F.ids[-1],frozen=F.ids[2],peaks=pk,sites=site,alpha=a,exchange=ex+1,receipt=digest(proof))
            history.append(item);emit("actual-certified-fixed-chart-step",**item);break
        if not accepted:break
    result=dict(starting_physical=F.ids[5],physical=str(selected),physical_sha=digest(selected),chart_sha=F.ids[-1],history=history)
    (o.work/"continued-joint-result.json").write_text(json.dumps(result,indent=2));emit("continued-joint-result",**result)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("collar","port","frozen","seed","core","overlay","work"):p.add_argument(key,type=Path)
    p.add_argument("--continuation-steps",type=int,default=4)
    args=p.parse_args();args.work.mkdir(parents=True,exist_ok=True)
    recover=module("3f95_strong_99958_resume_joint")
    inputs=(args.collar,args.port,args.frozen,args.seed,args.core,args.overlay)
    physical,clock=recover.recover(inputs,args.work/"accepted-d1a2")
    solve(args,physical,clock)
