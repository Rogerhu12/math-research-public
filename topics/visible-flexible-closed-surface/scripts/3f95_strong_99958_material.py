#!/usr/bin/env python3
"""Apply a certified angular material diffeomorphism to the selected actual R327 complete field."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import importlib.util

S=Path(__file__).resolve().parent
def load(name):
    sp=importlib.util.spec_from_file_location(name,S/(name+".py"));v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v);return v
def main(o):
    angular=load("3f95_short_arc_material_angular_map");spectral=load("3f95_short_arc_frozen_spectral").spectral
    loc=load("3f95_strong_local_bridge");rp=loc.replay;stream=load("3f95_strong_streamed_inlet");chart=load("3f95_strong_material_warp")
    br,mat,ends=stream.physical_ports(rp,o.collar,o.port,1.55);digest=stream.digest
    ids=[digest(p) for p in (o.collar,o.port,o.frozen,o.seed,o.core,o.overlay)]
    tag=hashlib.sha256(f"{ids[1]}/{float(1.55).hex()}/{digest(S/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    ref,seed=[rp.read_state(p,ids[0],tag) for p in (o.frozen,o.seed)];L=seed[0];half=np.pi/3
    with np.load(o.core) as z:core=z["region"].copy(),int(z["modes"]),z["C"].copy()
    with np.load(o.overlay) as z:
        if str(z["previousSHA"])!=ids[4] or str(z["seedSHA"])!=ids[3] or str(z["frozenSHA"])!=ids[2]:raise ValueError("Mismatched physical parents")
        wide=z["window"].copy(),int(z["modes"]),z["overlapC"].copy()
    basis=rp.Replay(br,ends,(np.arange(181)+.5)*half/181);cap=.72
    target=lambda t:np.concatenate([chart.fixed_metric(basis,ref,t[i:i+8]) for i in range(0,len(t),8)])
    # Preserve the independent material grid, the fixed target and all three physical fields.
    reg=tuple((a,b,len(c)+1) for (a,b),m,c in (core,wide))
    tc=np.unique(np.r_[0.,1.,.095,np.linspace(0,1,seed[1]+1),np.linspace(0,1,ref[1]+1),
        (np.arange(481)+.413)/481,.0001*np.linspace(0,1,25),1-.0001*np.linspace(0,1,25),
        *[np.linspace(a,b,n+1) for a,b,n in reg]])
    hu=np.unique(np.r_[0.,half,(np.arange(193)+.317)*half/193,half-np.linspace(mat.PLATEAU,mat.JOINS[1],47)])
    uc=np.unique(np.concatenate([j*half+(hu if j%2==0 else half-hu) for j in range(6)]));full_g=target(tc)
    def rectangular(t,u):
        evaluator=rp.Replay(br,ends,u);out=[[],[]];keys=((1,0),(0,1))
        for j in range(0,len(t),8):
            v=t[j:j+8];a=evaluator.jets(seed,v,keys);b=loc.extension(br,*core,v,u,keys,L);w=loc.extension(br,*wide,v,u,keys,L)
            for k,(s,z,p) in enumerate(zip(a,b,w)):out[k].append(s+z+p)
        return [np.concatenate(c) for c in out]
    tables=[]
    for t,u in ((np.unique(np.r_[np.linspace(0,cap,68),np.linspace(0,.12,47),tc[tc<=cap][::5]]),hu),
                (tc[tc<=cap],np.unique(np.r_[hu,(np.arange(137)+.17)*half/137]))):
        V,U=rectangular(t,u);tables.append((angular.Lattice(t/cap,u,o.spans,o.modes,L*cap,br.radial),V,U,target(t)))
    c=np.zeros((o.spans-1,o.modes));obs=angular.observations(tables,c,spectral)
    start=[q["peak"] for q in obs];accepted=0
    def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw)),flush=True)
    def accept(delta):
        nonlocal c,obs,accepted
        for a in (1.,.65,.35,.17,.075,.035,.015625,.0078125):
            trial=c+a*delta
            if np.max(np.sum(np.abs(trial),axis=1))>=.50:continue
            n=angular.observations(tables,trial,spectral)
            if all(z["peak"]<q["peak"]*(1-1e-9) for z,q in zip(n,obs)):
                c,obs=trial,n;accepted+=1;emit("material-training",step=accepted,alpha=a,peaks=[v["peak"] for v in obs]);return True
        return False
    floors=[float(np.max(abs((angular.product(V,V)-angular.product(V,U)**2/angular.product(U,U))/g[:,0,None]-1))) for _,V,U,g in tables]
    emit("angular-material-input",identities=ids,original=start,pointwise_angular_Schur_obstruction=floors)
    accept(angular.least_squares(tables))
    while accepted<o.steps:
        moved=False;prev=[q["peak"] for q in obs]
        for trust in (.002,.0005,.0001):
            pool={};zero=np.zeros_like(c);angular.constraints(tables,obs,prev,zero,20,pool,0)
            for j in range(4):
                if not pool:break
                a=np.stack([v[0] for v in pool.values()]);b=np.array([v[1] for v in pool.values()])
                r=linprog(np.r_[np.zeros(c.size),1.],A_ub=np.column_stack([a,-np.ones(len(a))]),b_ub=b,
                          bounds=[(-trust,trust)]*c.size+[(0,1.0001)],method="highs")
                if not r.success:break
                dx=r.x[:-1].reshape(c.shape)
                if accept(dx):moved=True;break
                tmp=angular.observations(tables,c+dx,spectral);angular.constraints(tables,tmp,prev,dx,20,pool,j+1)
            if moved:break
        if not moved:break
    if not accepted:
        emit("angular-material-no-change",peak=start);return
    bound=float(angular.positivity(c))
    if bound>=1:raise ArithmeticError("All-phase angular diffeomorphism not verified")
    modes=3*np.arange(1,o.modes+1);oldpeak=newpeak=inv_error=0.;where=None
    def paired_ext(t,u,region,m,C):
        aa,bb=region;sel=(t>=aa)&(t<=bb);out=[np.zeros((len(t),3)) for _ in range(2)]
        if not np.any(sel):return out
        desc=[(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j];ss=(t[sel]-aa)/(bb-aa)
        for k,(a,b) in enumerate(((1,0),(0,1))):
            factors=br.radial(ss,len(C)+1,a)@C/(L*(bb-aa))**a
            out[k][sel]=np.einsum("ik,ick->ic",factors,br.angular(desc,u[sel],b),optimize=True)
        return out
    def physical_pair(t,u):
        a=chart.pair_jets(br,ends,seed,t,u);b=paired_ext(t,u,*core);d=paired_ext(t,u,*wide)
        return [x+y+z for x,y,z in zip(a,b,d)]
    def op(V,U,g):
        E=np.sum(V*V,axis=-1)/g[0]-1;G=np.sum(U*U,axis=-1)/g[1]-1;F=np.sum(V*U,axis=-1)/np.sqrt(g[0]*g[1])
        return abs(E+G)/2+np.hypot((E-G)/2,F)
    for i,t in enumerate(tc):
        orig=[];new=[];active=t<cap
        if active:
            R=br.radial(np.array([t/cap]),o.spans,0)[0];Rs=br.radial(np.array([t/cap]),o.spans,1)[0]/(cap*L)
            ampl=(R@c)/modes;va=(Rs@c)/modes;v0=R@c
        for j in range(0,len(uc),96):
            u=uc[j:j+96];site=np.full(len(u),t)
            V,U=physical_pair(site,u);orig.extend(op(V,U,full_g[i]).tolist())
            if not active:new.extend(orig[-len(u):]);continue
            pre=u.copy()
            for _ in range(14):
                phase=pre[:,None]*modes
                pre-=(pre+np.sin(phase)@ampl-u)/(1+np.cos(phase)@v0)
            phase=pre[:,None]*modes
            inv_error=max(inv_error,float(np.max(abs(pre+np.sin(phase)@ampl-u))))
            V,U=physical_pair(site,pre);vv,uu=angular.new_jets(V,U,np.sin(phase)@va,np.cos(phase)@v0)
            new.extend(op(vv,uu,full_g[i]).tolist())
        oldpeak=max(oldpeak,max(orig))
        if max(new)>newpeak:newpeak=max(new);where=[float(t),float(uc[np.argmax(new)])]
    if inv_error>8e-13:raise ArithmeticError("Canonical material inverse failed")
    if o.baseline is not None and abs(oldpeak-o.baseline)>3e-11:raise ArithmeticError(("Paired physical observer differs from official full-circle",oldpeak,o.baseline))
    selected=newpeak<oldpeak*(1-1e-8)
    if selected:
        with o.out.with_suffix(".npz").open("xb") as f:np.savez_compressed(f,c=c,spans=o.spans,modes=o.modes,L=L,window=[0.,cap],identity=ids,derivativeBound=bound,definition=angular.DEFINITION)
    report=dict(physical_sha=ids,source=digest(Path(__file__)),same_canonical_material_grid=[len(tc),len(uc)],actual_before=oldpeak,actual_after=newpeak,at=where,selected=selected,derivativeBound=bound,inverseResidual=inv_error,accepted_training=accepted)
    with o.out.open("x") as f:json.dump(report,f,indent=2)
    emit("angular-material-full-circle",**report)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("collar","port","frozen","seed","core","overlay","out"):p.add_argument(k,type=Path)
    p.add_argument("--steps",type=int,default=3);p.add_argument("--spans",type=int,default=17);p.add_argument("--modes",type=int,default=17);p.add_argument("--baseline",type=float)
    main(p.parse_args())
