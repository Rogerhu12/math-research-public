#!/usr/bin/env python3
"""Recover the narrow unresolved region of the actual 4904-knot G=.012 return."""
import argparse
import json
import os
from pathlib import Path
import shutil
import sys
from types import SimpleNamespace

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"

import numpy as np
from scipy.integrate import solve_ivp
from resume_f9f458c8_newton import make_model
from resume_f9f458c8_slow36_cartesian import boundary, residual_cells, save, sha, summary
from resume_f9f458c8_slow36_leaves import measure


TOL=2e-7
RAW="8dfbe697b0efe01112aa8fb0dec80abebb70b61abd389119af34fb0442cae0af"
RUN="6ab43e42af353073a3e6f90c5f8b0c164351102bad717976e004157d27d70f8a"


def read(path):
    return json.loads(path.read_text())


def local_measure(model,p,x,y):
    data=summary(residual_cells(model,x,y,p,len(x)-1))
    return data["full_rms_max"] if data["all_evaluated"] else None


def merge_bad(x,rms):
    bad=np.flatnonzero(rms>TOL)
    groups=[]
    for k in bad:
        if groups and x[k]-x[groups[-1][1]]<2e-5:
            groups[-1]=(groups[-1][0],int(k+1))
        else:
            groups.append((int(k),int(k+1)))
    return groups


def original_components(model,x,y,p,i):
    h=x[i+1]-x[i]
    ya,yb=y[:,i],y[:,i+1]
    fa,fb=model.fun(x[i:i+2],y[:,i:i+2],p).T
    ym=(ya+yb)/2+h*(fa-fb)/8
    fm=model.fun(np.array([(x[i]+x[i+1])/2]),ym[:,None],p)[:,0]
    col=yb-ya-h*(fa+4*fm+fb)/6
    parts=(32/45)*(1.5*col/(h*(1+abs(fm))))**2
    for t in (.5-.5*np.sqrt(3/7),.5+.5*np.sqrt(3/7)):
        w=1-t
        yy=(1+2*t)*w*w*ya+(3-2*t)*t*t*yb+h*t*w*(w*fa-t*fb)
        dy=6*t*w*(yb-ya)/h+(1-4*t+3*t*t)*fa+(3*t*t-2*t)*fb
        f=model.fun(np.array([x[i]+t*h]),yy[:,None],p)[:,0]
        parts+=(49/90)*((dy-f)/(1+abs(f)))**2
    return dict(cell=i,t=[float(x[i]),float(x[i+1])],h=float(h),
                rebuilt_rms=float(np.sqrt(.5*sum(parts))),
                components=[dict(state=int(j),fraction=float(parts[j]/sum(parts)),
                                 ya=float(ya[j]),yb=float(yb[j]),fa=float(fa[j]),fb=float(fb[j]),
                                 scaled_nodal_ulp=float(abs(np.spacing(ya[j]))/(h*(1+abs(fm[j])))))
                            for j in np.argsort(parts)[-6:][::-1]])


def ivp_pair(model,p,x,y,lo,hi,knots):
    a,b=x[lo],x[hi]
    def rhs(t,v):
        return model.fun(np.asarray([t]),v[:,None],p)[:,0]
    curves=[]
    for start,stop,z in ((a,b,y[:,lo]),(b,a,y[:,hi])):
        sol=solve_ivp(rhs,(start,stop),z,method="DOP853",rtol=6e-13,atol=2e-14,
                      max_step=(b-a)/18,dense_output=True)
        if not sol.success:
            raise ArithmeticError(sol.message)
        curves.append(sol.sol(knots))
    left,right=curves
    u=(knots-a)/(b-a)
    eta=.05
    z=np.minimum(u,1-u)
    ramp=np.where(z<=eta,z**3/eta**2-z**4/(2*eta**3),z-eta/2)/(1-eta)
    weights={"quintic":u**3*(10+u*(-15+6*u)),"flat":np.where(u<=.5,ramp,1-ramp)}
    results={}
    for name,weight in weights.items():
        result=left+(right-left)*weight
        result[:,0],result[:,-1]=y[:,lo],y[:,hi]
        results[name]=result
    return results,float(np.max(abs(right-left)))


def audit_fields(model,flow,p,x,y,nx,ny,out,report,angular):
    for label,xx,yy in (("original_4904",x,y),("selected_field",nx,ny)):
        if label=="selected_field" and np.array_equal(nx,x) and np.array_equal(ny,y):
            report[label+"_audit"]=report["original_4904_audit"]
            continue
        try:
            physical=SimpleNamespace(x=model.chart(xx,p[0])[0],y=yy,p=p)
            physical.sol=flow.c2_interpolant(physical)
            audit=sys.modules["portable_m3_coupler"].adaptive.audit(model,physical,angular)
            report[label+"_audit"]={k:audit[k] for k in
                ("metric_l1","physical_bc_max","root_min","samples_s","samples_psi","darboux_l1","flow_defect",
                 "kappa_sample","radius_max","height_max")}
        except Exception as exc:
            report[label+"_audit"]={"error":repr(exc)}
        save(out/"field-comparison.json",report)
    old_check=report["original_native_recheck"]
    new_check=report["whole_field"]
    unchanged_boundary=np.array_equal(old_check["boundary"].get("weighted_rows"),new_check["boundary"].get("weighted_rows"))
    metric_keys=("original_4904_audit","selected_field_audit")
    audits_complete=all(np.isfinite(report[q].get("metric_l1",np.nan)) for q in metric_keys)
    report["improved_for_original_newton"]=bool(
        any(name!="original" for name in report["selected"]) and unchanged_boundary and audits_complete
        and old_check["finite_native_initial_field"] and new_check["finite_native_initial_field"]
        and new_check["full"]["full_rms_max"]<min(report["original_full_rms"],old_check["full"]["full_rms_max"]))
    report["all_original_97_boundary_rows_equal"]=bool(unchanged_boundary)
    save(out/"field-comparison.json",report)
    print(json.dumps({"local_recovery":report},allow_nan=False),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("repo","work","original","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    parser.add_argument("--audit-only",action="store_true",help="Read the already preserved full fields and evaluate both physical audits")
    args=parser.parse_args()
    repo,work,src,out=(a.resolve() for a in (args.repo,args.work,args.original,args.out))
    out.mkdir(parents=True,exist_ok=args.audit_only)
    source=src/"last-unaccepted"
    previous=src/"adopted-resonance"
    raw=source/"inner-00.npz"
    runpath=source/"run.json"
    if sha(raw)!=RAW or sha(runpath)!=RUN:
        raise ValueError("The original final field or scientific return changed")
    with np.load(raw,allow_pickle=False) as z:
        x,y,p,scale,rms=[z[k].copy() for k in ("x","y","p","pscale","rms")]
    if y.shape!=(73,4904) or len(rms)!=4903 or p.shape!=(24,):
        raise ValueError("The completed original full field changed")
    scripts=Path(__file__).resolve().parent
    inputs={"core-config":source/"core.json","profile":previous/"gauge-profile.json",
            "chart":previous/"resonant-reference-chart.json","port":previous/"m24-linear-port.json"}
    options=read(source/"command.json")["command"]
    for key,file in inputs.items():
        destination=out/file.name
        shutil.copyfile(file,destination)
        options[options.index("--"+key)+1]=str(destination)
    for key,file in {"source-topic":work/"multistage-source",
        "short-bridge":work/"runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py",
        "core-module":scripts/"resume_f9f458c8_gauge/material_support_factory.py"}.items():
        options[options.index("--"+key)+1]=str(file)
    save(out/"command.json",dict(kind="actual_4904_original_gauge_options",command=options))
    model=make_model(options)
    model.initial(p)
    flow=model.flow(p[0])
    original_controls=read(runpath)["raw_return"]["core_summary"]["coefficients"]
    if not np.array_equal(model.pscale,scale) or not np.array_equal(model._core.summary()["coefficients"],original_controls):
        raise ValueError("The original parameter units or physical support coefficients changed")
    if args.audit_only:
        report=read(out/"field-comparison.json")
        field=out/"initial.npz"
        if sha(field)!=report["raw_sha256"]:
            raise ValueError("The prepared full field changed before its physical audit")
        with np.load(field,allow_pickle=False) as z:
            nx,ny=z["x"].copy(),z["y"].copy()
            if not np.array_equal(z["p"],p) or not np.array_equal(z["pscale"],scale):
                raise ValueError("The prepared field changed physical controls")
        audit_fields(model,flow,p,x,y,nx,ny,out,report,int(options[options.index("--audit-angular")+1]))
        return
    group=merge_bad(x,rms)
    report=dict(source_raw=RAW,source_run=RUN,source_nodes=len(x),original_full_rms=float(max(rms)),
                original_boundaries=boundary(model,y,p),physical_coefficients=model._core.summary()["coefficients"],
                physical_delta=float(model.cfg["delta"]+p[0]),
                worst=original_components(model,x,y,p,int(np.argmax(rms))),
                affected=[dict(first_cell=l,last_cell=r-1,span=x[[l,r]].tolist(),
                               min_width=float(np.min(np.diff(x[l:r+1]))),max_width=float(np.max(np.diff(x[l:r+1]))),
                               count_above=int(np.count_nonzero(rms[l:r]>TOL))) for l,r in group],
                local_trials=[],accepted=False,newton_calls=0)
    print(json.dumps({"old_field_diagnostics":report},allow_nan=False),flush=True)
    # Work on disjoint radial regions. All outside cells and both physical endpoints stay byte-identical.
    patches=[]
    fixed_knots=np.flatnonzero(np.isin(x,np.asarray(model.chart_breaks)))
    for k,(left,right) in enumerate(group):
        local_best=float(np.max(rms[left:right]))
        best=(left,right,x[left:right+1],y[:,left:right+1],"original")
        best_global_outside=lambda l,r: max(float(np.max(rms[:l],initial=0)),float(np.max(rms[r:],initial=0)))
        def consider(label,l,r,xx,yy,additional=None):
            nonlocal local_best,best
            v=local_measure(model,p,xx,yy)
            lo,hi=left,right
            # Compare on the same union when the candidate includes good neighboring cells.
            threshold=max(local_best,float(np.max(rms[l:lo],initial=0)),float(np.max(rms[hi:r],initial=0)))
            trial=dict(region=k,method=label,left=l,right=r,nodes=len(xx),maximum=v,
                       original_outside=best_global_outside(l,r))
            if additional:
                trial.update(additional)
            report["local_trials"].append(trial)
            if v is not None and (v<threshold or (v<=TOL and local_best<=TOL and len(xx)<len(best[2]))):
                local_best=v
                best=(l,r,xx.copy(),yy.copy(),label)
        for stride in (8,32,128,512,2048):
            idx=np.unique(np.r_[np.arange(left,right,stride),right,fixed_knots[(left<fixed_knots)&(fixed_knots<right)]])
            if len(idx)==right-left+1:
                continue
            consider("retain_original_nodes_"+str(stride),left,right,x[idx],y[:,idx])
        width=x[right]-x[left]
        if local_best>TOL:
            guard_left=(group[k-1][1]+left)//2+1 if k else 0
            guard_right=(right+group[k+1][0])//2 if k+1<len(group) else len(x)-1
            for pad in (.5,2.,6.):
                l=max(guard_left,int(np.searchsorted(x,x[left]-pad*width,side="right")-1))
                r=min(guard_right,int(np.searchsorted(x,x[right]+pad*width)))
                if x[r]-x[l]>.015:
                    continue
                # Include all original profile knots in the locally replaced interval.
                breaks=np.asarray(model.chart_breaks)
                knots=np.unique(np.r_[np.linspace(x[l],x[r],65),breaks[(breaks>x[l])&(breaks<x[r])]])
                try:
                    fields,mismatch=ivp_pair(model,p,x,y,l,r,knots)
                    for name,values in fields.items():
                        consider("original_ODE_"+name+"_"+str(pad),l,r,knots,values,
                                 dict(maximum_two_sided_nodal_difference=mismatch))
                except (ValueError,ArithmeticError) as exc:
                    report["local_trials"].append(dict(region=k,method="original_ODE_forward_backward_"+str(pad),
                                                        error=repr(exc)))
        patches.append(best)
    axes=[];states=[];point=0
    for l,r,xx,yy,label in patches:
        axes.extend([x[point:l],xx]);states.extend([y[:,point:l],yy]);point=r+1
    axes.append(x[point:]);states.append(y[:,point:])
    nx,ny=np.concatenate(axes),np.concatenate(states,axis=1)
    if not np.array_equal(ny[:,[0,-1]],y[:,[0,-1]]) or np.any(np.diff(nx)<=0):
        raise ValueError("Whole repaired mesh or endpoint states differ")
    old_folder=out/"original-4904"
    old_folder.mkdir()
    report["original_native_recheck"]=measure(model,x,y,p,old_folder)
    field=out/"initial.npz"
    np.savez_compressed(field,x=nx,y=ny,p=p,pscale=scale)
    report.update(selected=[z[4] for z in patches],nodes=len(nx),raw_sha256=sha(field),
                  whole_field=measure(model,nx,ny,p,out))
    save(out/"field-comparison.json",report)
    print(json.dumps({"preaudit_full_fields":dict(raw_sha256=report["raw_sha256"],nodes=report["nodes"],
        selected=report["selected"],new_full_rms=report["whole_field"]["full"]["full_rms_max"],
        old_full_rms=report["original_native_recheck"]["full"]["full_rms_max"])},allow_nan=False),flush=True)


if __name__=="__main__":
    main()
