#!/usr/bin/env python3
"""Continue the actual 99958 R327/M15 closed bridge in the frozen arithmetic g*."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded, eigh
from scipy.interpolate import BSpline
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parent
KEYS = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
EXPECTED = {"collar": "acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd",
            "port": "648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65",
            "frozen": "fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7",
            "seed": "34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859",
            "core": "73c8bfa00296e14d7cf5b257bc4482c31f27c8d023a4bf70addb2f4c5d959552",
            "overlay": "99958bf71822e616e840a61cdfd42d6da05624f787601f7f918cfb896860fbba"}

def module(stem):
    spec = importlib.util.spec_from_file_location(stem, ROOT/(stem+".py"))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result

def physical(field, x, target):
    X,V,U,A,B,D = [q.reshape(*field.shape,3) for q in field.jets(x,KEYS)]
    grid = module_grid(V,U,target)
    normal = np.cross(V,U)
    area = np.linalg.norm(normal,axis=-1)
    normal /= area[...,None]
    dot = lambda a,b: np.einsum("...i,...i->...",a,b)
    E,F,G = dot(V,V),dot(V,U),dot(U,U)
    l,m,n = dot(normal,A),dot(normal,B),dot(normal,D)
    trace = (G*l-2*F*m+E*n)/area**2
    kappa = abs(trace)/2+np.sqrt(np.maximum(0.,trace**2/4-(l*n-m*m)/area**2))
    rho = np.linalg.norm(X[...,:2],axis=-1)
    summary = dict(peak=grid.peak,K=float(kappa.max()),support=float((-dot(X,normal)).min()),
                   area=float(area.min()),norm=float(np.linalg.norm(X,axis=-1).max()),
                   mixed=float(np.hypot(rho+2.197,abs(X[...,2])+.233).max()),z=float(X[...,2].min()))
    return grid,summary,(V,U,A,B,D,normal,kappa)

def module_grid(V,U,g):
    full=np.zeros((len(g),2,2));full[:,0,0],full[:,1,1]=g.T
    return full_frame.Grid(V,U,full)

def feasible(o):
    return o["K"]<8.84 and o["support"]>.23 and o["area"]>.54 and o["z"]>.49 and o["norm"]<1.737 and o["mixed"]<3.60

def row(model,i,j,cov):
    result=np.zeros(model.nn)
    for key,value in cov:
        R,A=model.factors[key]
        result+=(R[i,:,None]*(value@A[j])[None,:]).ravel()
    return result

def curvature_rows(model,data,top):
    V,U,A,B,D,N,K=data
    out=[]
    for i,j in full_frame.Sites.sites(K,top):
        if K[i,j]<8.48: continue
        v,u=V[i,j],U[i,j];a,b,d=A[i,j],B[i,j],D[i,j];nn=N[i,j]
        cols=np.array([v,u]);g=cols@cols.T
        second=np.array([[nn@a,nn@b],[nn@b,nn@d]])
        vals,vec=eigh(second,g);side=np.argmax(abs(vals));k=vals[side];y,z=vec[:,side]
        tangent=y*v+z*u; acc=y*y*a+2*y*z*b+z*z*d
        projection=np.linalg.solve(g,cols@acc);sgn=np.sign(k)
        cov=[((1,0),sgn*(-projection[0]*nn-2*k*y*tangent)),((0,1),sgn*(-projection[1]*nn-2*k*z*tangent)),
             ((2,0),sgn*y*y*nn),((1,1),sgn*2*y*z*nn),((0,2),sgn*z*z*nn)]
        out.append((row(model,i,j,cov),8.830-abs(k)))
    return out

def project(chol,scale,raw,cuts):
    if not cuts: return raw
    A=np.stack([a for a,b in cuts]);b=np.array([b for a,b in cuts])
    As=A*scale; Z=cho_solve_banded((chol,True),As.T,check_finite=False)
    G=As@Z; G=(G+G.T)/2; viol=A@raw-b
    diag=np.sqrt(np.maximum(np.diag(G),1e-32));G=G/diag[:,None]/diag[None,:];w=viol/diag
    fun=lambda q:(float(q@(G@q)/2-w@q),G@q-w)
    sol=minimize(fun,np.zeros(len(b)),jac=True,method="L-BFGS-B",bounds=[(0,None)]*len(b),
                 options={"maxiter":400,"ftol":1e-15,"gtol":2e-11})
    return raw-scale*(Z@(sol.x/diag))

def run(o):
    global full_frame
    full_frame=module("3f95_r262_full_gram_frame");frames=full_frame.frames;line=full_frame.line
    print(json.dumps({"stage":"full-frame-fixture","result":full_frame.self_test()}),flush=True)
    loc=module("3f95_strong_local_bridge");rp=loc.replay;st=module("3f95_strong_streamed_inlet")
    chart=module("3f95_strong_material_warp");official=module("3f95_strong_overlapping_xyz")
    ids={k:st.digest(getattr(o,k)) for k in EXPECTED};exact=ids==EXPECTED
    if not exact and not o.new_literal:raise ValueError(("Input differs from the historical complete field",ids))
    br,mat,ends=st.physical_ports(rp,o.collar,o.port,1.55)
    tag=hashlib.sha256(f"{ids['port']}/{float(1.55).hex()}/{st.digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    frozen,seed=[rp.read_state(q,ids["collar"],tag) for q in (o.frozen,o.seed)];L=seed[0]
    with np.load(o.core,allow_pickle=False) as z:core=z["region"].copy(),int(z["modes"]),z["C"].copy()
    with np.load(o.overlay,allow_pickle=False) as z:
        if str(z["previousSHA"])!=ids["core"] or str(z["seedSHA"])!=ids["seed"] or str(z["frozenSHA"])!=ids["frozen"]:raise ValueError("Different physical predecessor")
        W=z["overlapC"].copy();cap=z["window"].copy();m=int(z["modes"])
    old_n=len(W)+1;n=o.spans or old_n
    if n<old_n or n%old_n:raise ValueError("The new radial knots must contain the actual input knots")
    if n!=old_n:
        old_knots=np.linspace(0.,1.,old_n+1);new_knots=np.linspace(0.,1.,n+1)
        if not np.array_equal(new_knots[::n//old_n],old_knots):raise ValueError("Non-nested literal knots")
        bs=BSpline(np.r_[np.zeros(5),old_knots,np.ones(5)],np.pad(W,((3,3),(0,0))),5)
        for i,t in enumerate(new_knots):
            if i%(n//old_n):bs=bs.insert_knot(t)
        W=bs.c[3:-3].copy()
    all_desc=[(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j]
    desc=[v for v in all_desc if v[1]//3 in o.bands];slots=[all_desc.index(v) for v in desc]
    if not desc or not np.array_equal(cap,[0.,.72]):raise ValueError("Unexpected wide overlay support")
    half=np.pi/3;ref=rp.Replay(br,ends,(np.arange(181)+.5)*half/181)
    def make(t,u):
        model=br.Field.__new__(br.Field);model.t=t;model.u=u;model.shape=(len(t),len(u));model.operator=False
        model.nn=(n-1)*len(desc);model.factors={};model.base={}
        for a,b in KEYS:model.factors[a,b]=(br.radial((t-cap[0])/(cap[1]-cap[0]),n,a)/(L*(cap[1]-cap[0]))**a,br.angular(desc,u,b))
        replay=rp.Replay(br,ends,u);blocks=[[] for k in KEYS];metric=[]
        for j in range(0,len(t),8):
            s=t[j:j+8];raw=replay.jets(seed,s,KEYS);small=loc.extension(br,*core,s,u,KEYS,L);wide=loc.extension(br,cap,m,W,s,u,KEYS,L)
            for k,(v,a,b) in enumerate(zip(raw,small,wide)):blocks[k].append((v+a+b).reshape(-1,3))
            metric.append(chart.fixed_metric(ref,frozen,s))
        model.base={k:np.concatenate(b) for k,b in zip(KEYS,blocks)}
        return model,np.concatenate(metric)
    def audit(path,dest):
        opt=SimpleNamespace(collar=o.collar,port=o.port,frozen=o.frozen,seed=o.seed,previous=o.core,overlap=path,out=dest,radial=481,angles=193,native=47)
        official.observe(opt)
        data=json.loads(dest.read_text());return float(data["allKnots"]["wholeAndSeam"][-1]["peak"])
    o.work.mkdir(parents=True,exist_ok=True)
    def emit(tag,**kw):print(json.dumps(dict(stage=tag,**kw)),flush=True)
    best_full=audit(o.overlay,o.work/"initial-global.json")
    if exact and abs(best_full-.00033238258777569676)>3e-11:raise ArithmeticError(("Actual original 651x1447 peak mismatch",best_full))
    emit("original-complete-field",historical=exact,identity=ids,peak=best_full)
    t0=np.unique(np.r_[np.linspace(*cap,n+1),np.linspace(0,.36,61),.72*(np.arange(4*n)+.5)/(4*n),np.linspace(0,.06,59)])
    t1=np.unique(np.r_[np.linspace(*cap,n+1),np.linspace(0,.36,61),((np.arange(491)+.41)/491),.001+(np.arange(61)+.32)*.039/61])
    t1=t1[(t1>=0)&(t1<=.72)]
    u0=np.unique(np.r_[0.,half,(np.arange(193)+.5)*half/193,half-np.linspace(mat.PLATEAU,mat.JOINS[1],25)])
    u1=np.unique(np.r_[0.,half,(np.arange(241)+.317)*half/241,half-np.linspace(mat.PLATEAU,mat.JOINS[1],47),np.linspace(0,.093,25)])
    items=[make(t0,u0),make(t1,u1)];models,metrics=zip(*items);x=np.zeros(models[0].nn)
    def save(y,path):
        D=W.copy();D[:,slots]+=y.reshape(n-1,len(slots))
        with path.open("xb") as f:np.savez_compressed(f,overlapC=D,window=cap,modes=m,seedSHA=ids["seed"],frozenSHA=ids["frozen"],previousSHA=ids["core"],effectiveMouthSHA=tag,sourceSHA=st.digest(Path(__file__)),previousOverlaySHA=ids["overlay"])
    if n!=old_n:
        prolonged=o.work/"prolonged-original.npz";save(x,prolonged)
        inherited=best_full;best_full=audit(prolonged,o.work/"prolonged-global.json")
        first=json.loads((o.work/"initial-global.json").read_text())["originalGrid"]["wholeAndSeam"][-1]["peak"]
        same_grid=json.loads((o.work/"prolonged-global.json").read_text())["originalGrid"]["wholeAndSeam"][-1]["peak"]
        if abs(first-same_grid)>8e-12:raise ArithmeticError("Radial prolongation changed the common physical field")
        emit("nested-radial-baseline",old_spans=old_n,new_spans=n,old_all_knots=inherited,new_all_knots=best_full,common_difference=same_grid-first)
    old=[physical(mdl,x,g) for mdl,g in items]
    if not all(feasible(q[1]) for q in old):raise ValueError(("Original sampled geometric gate", [q[1] for q in old]))
    count=0
    for step in range(1,o.steps+1):
        peaks=[q[1]["peak"] for q in old]; geometry=sum((curvature_rows(m,q[2],o.top) for m,q in zip(models,old)),[])
        accepted=False
        for rate in (.22,.09,.035):
            goals=[v*(1-rate) for v in peaks]
            H,grad,meta=frames.normal_system(models,metrics,x,goals)
            if max(abs(i["peak"]-p) for i,p in zip(meta,peaks))>4e-13:raise ArithmeticError("Frame and original two-grid norm disagree")
            scale=1/np.sqrt(np.maximum(H[0],1e-14))
            for k in range(len(H)):H[k,:len(x)-k]*=scale[k:]*scale[:len(x)-k]
            H[0]+=.00015
            chol=cholesky_banded(H,lower=True,check_finite=False);del H
            raw=scale*cho_solve_banded((chol,True),-scale*grad,check_finite=False)
            dx=project(chol,scale,raw,geometry);directions=[dx];upper={}
            for exchange in range(o.exchange):
                lower={}
                for gi,(mdl,(grid,_,_),goal) in enumerate(zip(models,old,goals)):
                    dV,dU=[full_frame.spectral.velocity(mdl,key,dx) for key in ((1,0),(0,1))]
                    for side,i,j,stamp,p,q,b in grid.supports(dV,dU,goal,o.top,rotate=True):
                        (upper if side=="upper" else lower)[(gi,side,i,j,stamp)]=(row(mdl,i,j,[((1,0),p),((0,1),q)]),b)
                dx=project(chol,scale,raw,geometry+list(upper.values())+list(lower.values()));directions.append(dx)
            del chol
            shortlist=[]
            for j,dx in enumerate(directions):
                table=[q[0].line(*[full_frame.spectral.velocity(mdl,key,dx) for key in ((1,0),(0,1))]) for mdl,q in zip(models,old)]
                ranks,diag=line.alpha_candidates(table,peaks)
                for r in ranks[:7]:shortlist.append((r["union"],j,r["alpha"]))
            tested=0
            for _,j,alpha in sorted(shortlist):
                y=x+alpha*directions[j];trial=[physical(mdl,y,g) for mdl,g in items]
                if not all(feasible(q[1]) for q in trial) or max(q[1]["peak"] for q in trial)>=max(peaks) or trial[1][1]["peak"]>=peaks[1]:continue
                tested+=1;name=f"step{step}-rate{rate:g}-trial{tested}"
                state=o.work/(name+".npz");save(y,state)
                peak=audit(state,o.work/(name+"-global.json"))
                if peak<best_full*(1-1e-8):
                    emit("accepted-full-field",step=step,peak=peak,old=best_full,alpha=alpha,exchange=j,state=str(state),stateSHA=st.digest(state),gates=[a[1] for a in trial])
                    x,old,best_full=y,trial,peak;accepted=True;count+=1;break
                if tested>=3:break
            if accepted:break
        if not accepted:
            emit("no-new-full-field",step=step,peak=best_full);break
    emit("finished",accepted=count,full_peak=best_full,continuous_geometry_requires_own_consumer=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in (*EXPECTED,"work"):p.add_argument(name,type=Path)
    p.add_argument("--spans",type=int,help="Optional nested wide radial refinement, for example 96 after a 48-span state");p.add_argument("--steps",type=int,default=5);p.add_argument("--top",type=int,default=5);p.add_argument("--exchange",type=int,default=2)
    p.add_argument("--bands",type=int,nargs="+",default=[0,1,2,3,4,5,6,7,8,9,10,12,15,18,23,30,40,54,68,80])
    p.add_argument("--new-literal",action="store_true",help="Explicitly identify an independently regenerated new input; no historical geometry is inherited.")
    run(p.parse_args())
