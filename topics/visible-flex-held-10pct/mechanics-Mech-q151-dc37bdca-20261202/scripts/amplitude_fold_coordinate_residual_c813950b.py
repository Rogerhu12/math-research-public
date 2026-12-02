"""Estimate a positive fold's C,h precision from two original-span equilibrium stencils.

Each state in the event is matched to its physical coefficient hash in the source
bundle. The Newton correction measures local parameter sensitivity. It is not
an error bound or a replacement for real opposite-stability roots.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

import numpy as np


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def shift_at(force,stiffness,c,h,cscale,J,steps):
    """Condition in the dimensionless coordinates C/cscale and h/h_center."""
    J=np.asarray(J,dtype=float)
    if not np.all(np.isfinite(J)) or c<=0 or h<=0 or cscale<=0:
        raise ValueError("a finite Jacobian at a positive interior event is required")
    row=np.array([1.,cscale]);col=np.array([cscale,h])
    A=row[:,None]*J*col[None,:]
    singular=np.linalg.svd(A,compute_uv=False)
    if singular[0]<=0 or singular[-1]<=100*np.finfo(float).eps*singular[0]:
        raise ArithmeticError("the dimensionless fold Jacobian is singular at computational precision")
    z=np.linalg.solve(A,-row*np.array([force,stiffness]))
    corr=z*col
    return dict(J_physical_C_h=J.tolist(),scaled_singular_values_N=singular.tolist(),
                scaled_condition=float(singular[0]/singular[-1]),delta_C_mm=float(corr[0]),delta_h_mm=float(corr[1]),
                relative_C=abs(float(corr[0]))/c,relative_h=abs(float(corr[1]))/h,
                corrected_C_mm=float(c+corr[0]),corrected_h_mm=float(h+corr[1]),
                inside_sampled_stencil_box=bool(np.all(np.abs(corr)<=np.asarray(steps))))


def key(r):
    return tuple(r[k] for k in ("C_mm","h_mm","U_J","force_N","k_N_per_mm","projected_residual"))


def estimate(event,bundle,cfg):
    p=event["provenance"]
    if (bundle["source"]!=p["source_commit"] or str(bundle["run"])!=str(p["run_id"])
            or bundle["seed_sha256"]!=p["seed_receipt_sha256"] or bundle["alpha_deg"]!=event["alpha_deg"]
            or bundle["size"]!=event["size"] or bundle["control_signature"]!=p["control_signature"]
            or bundle["native_quadrature"]!=event["native_quadrature"]):
        raise ValueError("source bundle, physical controls or original integration differ")
    c=float(event["C_mm"]);h=float(event["h_mm"])
    cb=event["requested_C_bracket_mm"];hb=event["requested_h_bracket_mm"]
    dc=float(cb[1]-cb[0]);dh=float(hb[1]-hb[0]);fraction=cfg["fd_fraction_of_window"]
    if not 0<=cb[0]<c<cb[1] or not 0<hb[0]<h<hb[1] or not 0<fraction<.5:
        raise ValueError("center must be strictly inside the positive thickness and amplitude window")
    keep={}
    for r in bundle["sections"]:
        info=r.get("state",{})
        if re.fullmatch("[0-9a-f]{64}",str(info.get("sha256",""))):
            keep.setdefault(key(r),{})[info["sha256"]]=r
    actual=[]
    for r in event["conditioned_evaluations"]:
        source=keep.get(key(r),{})
        if len(source)==1:
            record=next(iter(source.values()))
            i=r.get("section_inertia",{})
            if (r.get("native_stationarity_pass") and r.get("energy_and_tangent")=="original_span"
                    and r["projected_residual"]<=cfg["stationarity_tolerance"] and i.get("full_inertia_checked")
                    and i.get("near_zero")==i.get("negative")==0 and record["section_inertia"]==i):
                actual.append(record)
    center_sha=event.get("state",{}).get("sha256")
    def at(C,H,identify=None):
        tol=(32*np.spacing(max(1.,abs(C))),32*np.spacing(max(1.,abs(H))))
        rows={z["state"]["sha256"]:z for z in actual if abs(z["C_mm"]-C)<=tol[0] and abs(z["h_mm"]-H)<=tol[1]
              and (identify is None or z["state"]["sha256"]==identify)}
        if len(rows)!=1:
            raise ValueError("missing or ambiguous native state at a required C,h stencil point")
        return next(iter(rows.values()))
    if not center_sha:
        raise ValueError("source event does not identify the center coefficients")
    center=at(c,h,center_sha)
    F,K=center["force_N"],center["k_N_per_mm"]
    if F!=event["force_N"] or K!=event["k_N_per_mm"]:
        raise ValueError("event reactions do not match the native center")
    stencils=[]
    for frac in (fraction,.5*fraction):
        x,y=dc*frac,dh*frac
        left,right,minus,plus=(at(c-x,h),at(c+x,h),at(c,h-y),at(c,h+y))
        J=np.array([[(right[name]-left[name])/(right["C_mm"]-left["C_mm"]),
                     (plus[name]-minus[name])/(plus["h_mm"]-minus["h_mm"])]
                    for name in ("force_N","k_N_per_mm")])
        secant=shift_at(F,K,c,h,dc,J,(x,y))
        Js=J.copy();Js[0,0]=K
        schur=shift_at(F,K,c,h,dc,Js,(x,y))
        stencils.append(dict(C_step_mm=x,h_step_mm=y,original_field_sha256=[t["state"]["sha256"] for t in (left,right,minus,plus)],
                             J_all_FD=secant,J_with_Schur_F_C=schur,secant_minus_native_K=float(J[0,0]-K)))
    coarse,fine=stencils
    selected=fine["J_with_Schur_F_C"]
    a=np.array(coarse["J_all_FD"]["J_physical_C_h"]);b=np.array(fine["J_all_FD"]["J_physical_C_h"])
    dims=np.array([1.,dc])[:,None]*np.array([dc,h])[None,:]
    jdelta=np.abs((b-a)*dims)/np.maximum(np.abs(b*dims),cfg["force_tolerance_N"])
    def spread(which):
        return max(abs(s[which]["delta_h_mm"]-selected["delta_h_mm"])/h for s in stencils)
    spread_h=max(spread("J_all_FD"),spread("J_with_Schur_F_C"))
    cq,hq=selected["corrected_C_mm"],selected["corrected_h_mm"]
    bounds=bool(cb[0]<cq<cb[1] and hb[0]<hq<hb[1])
    gate=cfg["level_relative_gate"]
    residual_ok=(max(s[name]["relative_h"] for s in stencils for name in ("J_all_FD","J_with_Schur_F_C"))<=gate
                 and spread_h<=gate and np.max(jdelta)<=cfg["derivative_relative_gate"] and bounds)
    neighborhood=bool(selected["inside_sampled_stencil_box"])
    pair=event.get("verified_pair",[])
    verified=(event.get("status")=="mesh_local_radial_fold" and event.get("larger_C_root_is_minimum") is True
              and event.get("pair_disappears_as_h_increases") is True and len(pair)==2
              and event.get("large_lobe_connection",{}).get("passed") is True)
    if verified:
        hp=event["double_root_side_probe_h_mm"];hm=event["opposite_probe_h_mm"]
        p0,p1=pair
        verified=(0<hp<h<hm and p0["C_mm"]<p1["C_mm"] and p0["U_J"]>p1["U_J"]
                  and p0["k_N_per_mm"]<0<p1["k_N_per_mm"])
        for p0 in pair:
            row=at(p0["C_mm"],hp,p0["state"]["sha256"])
            verified=verified and row["force_N"]==p0["force_N"] and abs(row["force_N"])<=cfg["force_tolerance_N"]
    verified=bool(verified)
    return dict(status=("coordinate_sensitivity_and_local_event_checks_passed" if residual_ok and neighborhood and verified
                        else "tighter_or_independent_equilibrium_check_required"),
          observed_event_status=event.get("status"),h_mm=h,C_mm=c,force_N=F,curvature_N_per_mm=K,
          center_sha256=center_sha,center_projected_residual=center["projected_residual"],stencils=stencils,
          relative_tolerance=gate,maximum_delta_h_spread_over_h=spread_h,
          relative_scaled_J_change=jdelta.tolist(),scaled_J_units="rows [F, C-window K]; columns [C/C-window, h/h-center]",
          physical_source_verified_pair_and_connection=verified,coordinate_precision_pass=bool(residual_ok),
          corrected_C_h_inside_original_window=bounds,corrected_C_h_inside_finer_stencil_box=neighborhood,
          next_native_recheck_C_h_mm=[cq,hq],scope="local Newton displacement at this mesh; adjacent space comparison and global release path are independent")


def self_test():
    c,h=.73,.5
    J=np.array([[.04,.48],[.65,-.02]])
    true_delta=np.array([2e-4,-3e-5])
    f,k=-(J@true_delta)
    got=shift_at(f,k,c,h,.70,J,(.001,.0001))
    err=float(np.max(np.abs(np.array([got["delta_C_mm"],got["delta_h_mm"]])-true_delta)))
    assert err<1e-15 and got["inside_sampled_stencil_box"]
    poor=shift_at(5e-5,0.,.7,.02,.5,[[0,.01],[1,0]],(.002,.0001))
    assert poor["relative_h"]>.20 and not poor["inside_sampled_stencil_box"]
    try:
        shift_at(0.,0.,.7,.02,.5,[[1,1],[2,2]],(.1,.1))
    except ArithmeticError:
        pass
    else:
        raise AssertionError("singular physical fold Jacobian was accepted")
    center=(.7000002,.0500002)
    cb=(.60,.80);hb=(.04,.06)
    def point(c,h):
        u,v=c-.70,h-.05
        raw=(u**3/3+v*c)/1000
        return dict(C_mm=c,h_mm=h,force_N=u*u+v,k_N_per_mm=2*u,U_J=raw,projected_residual=1e-8,
                 energy_and_tangent="original_span",native_stationarity_pass=True,
                 section_inertia=dict(full_inertia_checked=True,negative=0,near_zero=0),
                 state={"sha256":hashlib.sha256(repr((c,h)).encode()).hexdigest()})
    cp,hp=center;mid=point(cp,hp)
    rr=[mid]
    for f0 in (.002,.001):
        x,y=(cb[1]-cb[0])*f0,(hb[1]-hb[0])*f0
        rr.extend(point(a,b) for a,b in ((cp-x,hp),(cp+x,hp),(cp,hp-y),(cp,hp+y)))
    thin=.0499
    pair=[point(.70+si*np.sqrt(.05-thin),thin) for si in (-1,1)]
    rr.extend(pair)
    bundle=dict(source="synthetic",run=1,seed_sha256="x",alpha_deg=30,size="test",control_signature="test",
                native_quadrature={},sections=rr)
    event=dict(provenance=dict(source_commit="synthetic",run_id=1,seed_receipt_sha256="x",control_signature="test"),
             alpha_deg=30,size="test",native_quadrature={},requested_C_bracket_mm=cb,requested_h_bracket_mm=hb,
             conditioned_evaluations=rr,verified_pair=pair,large_lobe_connection={"passed":True},
             pair_disappears_as_h_increases=True,larger_C_root_is_minimum=True,double_root_side_probe_h_mm=thin,
             opposite_probe_h_mm=.0501,status="mesh_local_radial_fold",**mid)
    cfg=dict(fd_fraction_of_window=.002,stationarity_tolerance=2e-6,level_relative_gate=.02,
             derivative_relative_gate=.02,force_tolerance_N=1e-4)
    test=estimate(event,bundle,cfg)
    assert test["status"]=="coordinate_sensitivity_and_local_event_checks_passed"
    assert abs(test["next_native_recheck_C_h_mm"][1]-.05)<1e-12
    return dict(status="passed",scope="manufactured dimensional Jacobians and two-stencil source replay",
              maximum_absolute_step_error_mm=err,weak_jacobian_relative_h_error=poor["relative_h"],
              restored_positive_fold_C_h=test["next_native_recheck_C_h_mm"])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test",action="store_true")
    for field in ("event","sections","out"):
        p.add_argument("--"+field,type=Path)
    p.add_argument("--parameters",type=Path,default=Path(__file__).resolve().parents[1]/"parameters"/"amplitude_critical_c813950b.json")
    a=p.parse_args()
    if a.self_test:
        result=self_test()
    else:
        if not a.event or not a.sections:
            p.error("supply an event and its original native sections")
        event=json.loads(a.event.read_text())
        if event.get("parameters_sha256")!=sha(a.parameters):
            raise ValueError("corrector parameter digest differs")
        result=estimate(event,json.loads(a.sections.read_text()),json.loads(a.parameters.read_text()))
        result.update(event_sha256=sha(a.event),native_sections_sha256=sha(a.sections),script_sha256=sha(Path(__file__)))
    output=json.dumps(result,indent=2,allow_nan=False)+"\n"
    if a.out:
        a.out.parent.mkdir(parents=True,exist_ok=True)
        a.out.write_text(output)
    print(output,end="")
