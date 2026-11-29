#!/usr/bin/env python3
"""Evaluate full native slow36 leaf initial guesses on the recovered 415-knot mesh."""
import argparse
import functools
import hashlib
import json
import os
from pathlib import Path
import sys

for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from resume_f9f458c8_newton import make_model
from resume_f9f458c8_slow36_cartesian import save,sha,boundary,residual_cells,summary


def smooth(t):
    t=np.clip(t,0.,1.)
    return t**3*(10.+t*(-15.+6.*t))


def install_window(scripts,window):
    sys.path.insert(0,str(scripts/"resume_m3/round_raw_lib"))
    import exact_core_lift
    import analytic_adaptive_core_jac
    exact_core_lift.install_core_lift=functools.partial(exact_core_lift.install_core_lift,window=window)
    analytic_adaptive_core_jac.install=functools.partial(analytic_adaptive_core_jac.install,window=window)
    return {str(Path(mod.__file__).resolve().relative_to(scripts)):sha(Path(mod.__file__))
            for mod in (exact_core_lift,analytic_adaptive_core_jac)}


def measure(model,x,y,p,folder):
    flow=model.flow(p[0])
    native_frame,native_fun=flow.frame,model.fun
    phase="boundary"
    margins={}
    def frame(stations,*a,**kw):
        metrics=margins.setdefault(phase,{})
        try:
            result=native_frame(stations,*a,**kw)
        except FloatingPointError as exc:
            metrics["failed_native_calls"]=metrics.get("failed_native_calls",0)+1
            if str(exc).startswith("Adaptive Frenet domain failure:"):
                value=float(str(exc).rsplit(":",1)[1])
                if value<metrics.get("worst_rejected_margin",float("inf")):
                    metrics.update(worst_rejected_margin=value,failed_stations=np.asarray(stations).tolist())
            raise
        values=np.asarray(result["margin"]).real
        row,col=np.unravel_index(np.argmin(values),values.shape)
        val=float(values[row,col])
        if val<metrics.get("minimum_returned_margin",float("inf")):
            metrics.update(minimum_returned_margin=val,s=float(stations[row]),angle_index=int(col),
                           angular_nodes=values.shape[1])
        return result
    def fun(t,states,parameters):
        nonlocal phase
        point=float(t[0])
        i=max(0,min(len(x)-2,int(np.searchsorted(x,point,side="right")-1)))
        fraction=(point-x[i])/(x[i+1]-x[i])
        if abs(fraction)<1.e-9 or abs(fraction-1)<1.e-9:
            phase="node"
        elif abs(fraction-.5)<1.e-9:
            phase="midpoint"
        else:
            phase="left_gauss" if fraction<.5 else "right_gauss"
        return native_fun(t,states,parameters)
    flow.frame,model.fun=frame,fun
    try:
        bc=boundary(model,y,p)
        rows=residual_cells(model,x,y,p,len(x)-1)
    finally:
        flow.frame,model.fun=native_frame,native_fun
    save(folder/"cell-residuals.json",rows)
    full=summary(rows)
    return dict(full=full,boundary=bc,frenet=margins,
            finite_native_initial_field=full["all_evaluated"] and "error" not in bc,
            bvp_accepted=False,newton_iterations=0)


def main():
    command=argparse.ArgumentParser(description=__doc__)
    for key in ("repo","work","original","out"):
        command.add_argument("--"+key,type=Path,required=True)
    command.add_argument("--window",choices=("original","short"),required=True)
    args=command.parse_args()
    repo,work,previous,out=(q.resolve() for q in (args.repo,args.work,args.original,args.out))
    if out.is_relative_to(repo) or work.is_relative_to(repo):
        raise ValueError("Keep numerical arrays outside Git")
    scripts=Path(__file__).resolve().parent
    raw=previous/"initial.npz"
    basis_run=json.loads((previous/"native-ramp-comparison.json").read_text())
    if (sha(raw)!=basis_run["original_sha256"] or
            sha(raw)!="7d848636e35eab5ef8885a8449408e5a508965d6c9201186ffb12ea9a2b5286d"
            or basis_run["nodes"]!=415 or basis_run["controls"]!=24):
        raise ValueError("Original complete native field identity differs")
    opts=json.loads((previous/"cold-input.json").read_text())["options"]
    for flag,path in {"source-topic":work/"multistage-source","short-bridge":work/
            "runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py",
            "core-module":scripts/"resume_f9f458c8_gauge/material_support_factory.py",
            "core-config":previous/"core.json","profile":previous/"slow36-profile.json",
            "port":previous/"linear-port.json","chart":previous/"chart.json"}.items():
        opts[opts.index("--"+flag)+1]=str(path)
    if sha(previous/"linear-port.json")!=basis_run["port_sha256"] or sha(previous/"chart.json")!=basis_run["chart_sha256"]:
        raise ValueError("The recovered port or chart differs")
    with np.load(raw,allow_pickle=False) as data:
        x,y0,p,scale=[data[k].copy() for k in ("x","y","p","pscale")]
    prefix=basis_run["prefix_end"]
    window=(.5,.9) if args.window=="original" else (.01/prefix,.04/prefix)
    hashes=install_window(scripts,window)
    model=make_model(opts)
    inlet=model.initial(p).copy()
    flow=model.flow(p[0])
    if flow.prefix_end!=prefix or not np.array_equal(scale,model.pscale):
        raise ValueError("Original radial map or scalar normalization changed")
    s=np.asarray(model.chart(x,p[0])[0])
    a=np.asarray(flow.profile(s)[0])
    chi=1.-smooth((s-window[0]*prefix)/((window[1]-window[0])*prefix))
    fades=[("full",1.,None)]
    if args.window=="original":
        fades.extend([("middle60_s06",.6,.06),("middle60_s18",.6,.18)])
    for case,c,stop in fades:
        ratio=np.ones_like(s) if stop is None else c+(1.-c)*(1.-smooth((s-.01)/(stop-.01)))
        mu=chi*ratio
        y=inlet[:,None]*(a*mu)[None,:]
        y[model.iz:,:]=0.
        y[:,0]=inlet
        if not np.array_equal(y[:,-1],np.zeros(model.n)) or y.shape!=y0.shape:
            raise ValueError("Incorrect leaf endpoint or state dimension")
        label=args.window+"-"+case
        folder=out/label
        folder.mkdir(parents=True)
        field=folder/"unaccepted-leaf.npz"
        np.savez_compressed(field,x=x,y=y,p=p,pscale=scale)
        result=dict(label=label,source_run=46279038895,source_field_sha256=sha(raw),
                raw_sha256=sha(field),source_hashes=hashes,reference_window=list(window),
                physical_window_at_this_delta=[prefix*z for z in window],
                unchanged_original_lift=args.window=="original",low_mode_middle_multiplier=c,
                low_mode_smooth_transition=None if stop is None else [.01,stop],nodes=len(x),state_rows=model.n,
                controls=len(p),angular=model.nt,physical_inlet_modes=(model.q*inlet).tolist(),
                actual_delta=model.cfg["delta"]+float(p[0]),
                source_chart_sha256=basis_run["chart_sha256"],source_port_sha256=basis_run["port_sha256"])
        result.update(measure(model,x,y,p,folder))
        save(folder/"native-leaf.json",result)
        brief=dict(result, boundary={k:v for k,v in result["boundary"].items()
                                    if k not in ("weighted_rows","physical_terminal_rows")})
        print(json.dumps(brief,allow_nan=False),flush=True)
    save(out/(args.window+"-stage.json"),dict(inherited_native_options=opts,reference_window=list(window),
            mathematical_profile=json.loads((previous/"slow36-profile.json").read_text()),
            source_core=json.loads((previous/"core.json").read_text()),stages=[r[0] for r in fades]))


if __name__=="__main__":
    main()
