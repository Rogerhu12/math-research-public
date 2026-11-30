"""Fit a globally invertible angular material chart to the actual nonzero ascending crown."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog


def radial(t,spans,order):
    k=np.r_[np.zeros(6),np.arange(1,spans)/spans,np.ones(6)]
    selector=np.eye(spans+5)[:,3:-3]
    return BSpline(k,selector,5,extrapolate=False)(t,nu=order)


def search(fixed,models,x,base,field,coefficient,target,length,out,steps=10,spans=16,modes=10):
    arc=fixed.load("3f95_short_arc_material_angular_map")
    eig=fixed.load("3f95_short_arc_frozen_spectral").spectral
    if len(models)!=9 or steps<1 or spans not in (8,16,32) or not 1<=modes<=32:
        raise ValueError("Expected the nine true material grids and a supported chart")
    tables=[]
    for m in models:
        V,U=fixed.physical(m,x)[1:3]
        lattice=arc.Lattice(m["t"],m["u"],spans,modes,length,radial)
        tables.append((lattice,V,U,m["g"]))
    xsha=hashlib.sha256(np.asarray(x,dtype="<f8").tobytes()).hexdigest()
    if xsha!=coefficient:raise ValueError("Different actual physical coefficients")
    c=np.zeros((spans-1,modes))
    obs=arc.observations(tables,c,eig)
    original=[k["peak"] for k in obs];history=[]
    schur=[]
    for _,V,U,g in tables:
        E,F,G=arc.product(V,V),arc.product(V,U),arc.product(U,U)
        schur.append(float(np.max(abs((E-F*F/G)/g[:,0,None]-1))))
    def check(d):
        before=max(v["peak"] for v in obs);best=None
        for a in (1.,.75,.5,.25,.125,.0625,.03125,.015625,.0078125):
            y=c+a*d
            if arc.positivity(y)>=1:continue
            nxt=arc.observations(tables,y,eig)
            val=max(v["peak"] for v in nxt)
            if val<before*(1-2e-10) and (best is None or val<best[0]):
                best=val,a,y,nxt
        return best
    for stage in range(steps):
        old=max(v["peak"] for v in obs)
        if stage==0:
            trial=check(arc.least_squares(tables));label="angular-one-form"
        else:trial=None
        for trust in (.003,.0008,.0002):
            if trial:break
            pool={};zero=np.zeros_like(c)
            arc.constraints(tables,obs,[old]*len(tables),zero,24,pool,0)
            for round_id in range(5):
                if not pool:break
                A=np.stack([q[0] for q in pool.values()]);b=np.asarray([q[1] for q in pool.values()])
                lp=linprog(np.r_[np.zeros(c.size),1.],A_ub=np.c_[A,-np.ones(len(A))],b_ub=b,
                           bounds=[(-trust,trust)]*c.size+[(0.,1.000001)],method="highs",
                           options={"time_limit":15.})
                if not lp.success or lp.x is None:break
                d=lp.x[:-1].reshape(c.shape)
                trial=check(d)
                if trial:label="absolute-angular-minimax";break
                if arc.positivity(c+d)>=1:break
                linearization=arc.observations(tables,c+d,eig)
                arc.constraints(tables,linearization,[old]*len(tables),d,24,pool,round_id+1)
        if trial is None:break
        p,a,c,obs=trial
        history.append(dict(step=stage+1,method=label,alpha=a,union=p,
                            each=[v["peak"] for v in obs],derivative_norm=arc.positivity(c)))
        fixed.source.emit("true_ascending_angular_chart_step",**history[-1])
    csha=hashlib.sha256(np.asarray(c,dtype="<f8").tobytes()).hexdigest()
    out=Path(out)
    np.savez(out,normalized_angular_coefficients=c,space=np.array([spans,modes]),length=length,
             physical_field=field,base_field=base,physical_coefficient=coefficient,
             chart_coefficient=csha,target=target,representation="ascending-inverse-angle-v1")
    result=dict(physical=field,base=base,coefficient=coefficient,chart_coefficient=csha,
                target=target,chart_sha=hashlib.sha256(out.read_bytes()).hexdigest(),
                steps=len(history),parent_grids=original,final_grids=[q["peak"] for q in obs],
                sample_angular_schur_floor=schur,global_angular_derivative_bound=arc.positivity(c))
    fixed.source.emit("selected_true_ascending_angular_chart",**result)
    out.with_suffix(".json").write_text(json.dumps(result,allow_nan=False)+"\n")
    return result
