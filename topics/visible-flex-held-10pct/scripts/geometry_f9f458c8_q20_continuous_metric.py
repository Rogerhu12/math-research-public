#!/usr/bin/env python3
"""Enclose the same q20 Cartesian open prefix against one physical metric at every radius and angle."""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import gzip
import hashlib
import json
import math
import sys
import time

import numpy as np

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS/"resume_closed"))
from cartesian_tensor_prefix import CartesianTensor
from smallcut_c2_representative import load_model, build_mean, SharedJetQuintic
from smallcut_center_lift import CenterLift
from interval_prefix_metric import quintic_powers, polynomial_l1_range, psub, zero_pair
from prefix_true_profile import TruePrefix, float_bound
from geometry_f9f458c8_q20_metric_algebra import PhysicalAngle, CenterFirstJet, frac, iv_column, restrict_power, numerators, point_crosscheck


def read(path):
    return json.loads(path.read_text())


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write(path, data):
    path.write_text(json.dumps(data, indent=2, allow_nan=False)+"\n")


def upper(q):
    f = float(q)
    return math.nextafter(f,math.inf) if frac(f) < q else f


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("checkpoint","recovery","identity","data","out"):
        parser.add_argument("--"+key, type=Path, required=True)
    parser.add_argument("--center-boxes", type=int, default=1024)
    args = parser.parse_args()
    start = time.monotonic()
    report = read(args.identity)
    assert report["complete_geometry"] is True
    assert 128 <= args.center_boxes <= 8192
    for name, digest in report["source_checkpoints"]["new"].items():
        assert sha(args.checkpoint.with_name(name)) == digest
    assert sha(args.checkpoint) == "8281b52b7fb6e6ee690a71421c0da92e4a575ffec6d5c96e0131bee32eac5252"
    port = args.recovery / "bundle/topics/visible-flex-larger-amplitude/computations/numerical-m2-tail-smallcut-30-port32-r2048.json"
    assert sha(port) == report["port_sha256"]
    physical = read(port)
    r,obj,flow,sol,_,_ = load_model(args.recovery,args.checkpoint,port,1536)
    assert sha(args.data) == report["reconstructed_data_sha256"]
    with np.load(args.data,allow_pickle=False) as certified:
        data={key:certified[key] for key in certified.files}
    assert set(data) == set(report["current_tensor_fields"])
    for key,value in data.items():
        assert dict(dtype=value.dtype.str,shape=list(value.shape),c_order_data_sha256=hashlib.sha256(value.tobytes(order="C")).hexdigest()) == report["current_tensor_fields"][key],key
    stored_core=np.r_[r["actual_primary_amplitude"],np.asarray(r["parameters"][1:])*np.asarray(r["central_correction_scales"])]
    assert stored_core.tobytes() == np.asarray(report["native_and_replay"]["native_physical_coefficients"],float).tobytes() == data["core_coefficients"].tobytes()
    logged=read(SCRIPTS.parent/"notes/2026-11-29-f9f458c8-q20-original-physical-core.json")
    assert stored_core.tobytes()==np.asarray(logged["source_stdout"]["core"]["coefficients"],float).tobytes()
    obj._core=type(obj._core)(stored_core[0],stored_core[1:],2)
    tensor=CartesianTensor.__new__(CartesianTensor)
    tensor.odd=data["odd"];tensor.even=data["even"];tensor.nodd=len(tensor.odd)
    tensor.iz=2*tensor.nodd;tensor.n=tensor.iz+1+len(tensor.even)
    tensor.rep=SharedJetQuintic(data["knots"],data["jets"])
    tensor.core=obj._core;tensor.E0=float(data["chart_E0"]);tensor.Epp=float(data["chart_Epp"])
    tensor.width=float(data["lift_width"]);tensor.cache={};tensor.old=CenterLift(obj,flow,sol,tensor.width)
    assert np.array_equal(data["odd"],np.arange(1,64,2)) and np.array_equal(data["even"],np.arange(2,49,2))
    assert np.all(np.isfinite(data["jets"])) and data["jets"].shape == (3,89,len(data["knots"]))
    assert data["knots"][0] == 0 and data["knots"][-1] == report["radial_end"] == r["meridian_length"]
    assert np.any(data["knots"] == data["lift_width"])

    center = CenterFirstJet(data,args.center_boxes).certify()
    assert center["validated_inverse_brackets"] == 2*args.center_boxes+1
    delta = [list(map(frac,row)) for row in center["full_circle_norms"]]
    width = frac(data["lift_width"])
    # H_0'= -30t^2(1-t)^2, so sup |H_0'|=15/8. The other bounds are those of R31.
    ws=[Q(15,8)/width,Q(2),width/4]
    wp=[Q(1),Q(2,5)*width,Q(1,20)*width**2]
    center_s=sum(a*b for a,b in zip(ws,delta[0]))
    center_psi=sum(a*b for a,b in zip(wp,delta[1]))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    write(args.out.with_name("center.json"),dict(tensor_data_sha256=report["reconstructed_data_sha256"],
          center=center,center_ds_upper=upper(center_s),center_dpsi_upper=upper(center_psi)))
    print(json.dumps(dict(event="center",count=args.center_boxes,ds=upper(center_s),dpsi=upper(center_psi))),flush=True)

    knots = data["knots"]
    qknots = list(map(frac,knots))
    angle = PhysicalAngle(r["chart"],qknots[-1],frac(3*float(r["warp_reference_q"])))
    params = physical["parameters"]
    cfg = r["frozen_profile"]
    true = TruePrefix(cfg,dict(radius=params["rCut"],backgroundSlope=params["wCut"]),float(knots[-1]),cut_width=tensor.width)
    lamlo,lamhi=map(frac,float_bound(true.coordinate_scale))
    rcut=frac(params["rCut"])
    assert lamlo>0 and rcut>0
    source_radius=np.stack(flow.profile(knots))[:,None,:]
    assert np.all(np.isfinite(source_radius))
    threshold=Q(1,10**6)
    peak=Q(0);peak_raw=Q(0);max_aux=0.;max_center=Q(0);max_phase=Q(0);minimum_rho=Q(1)
    maximum_radial_degree=0;maximum_frequency=0;leaves=0;bad=0;first_bad=[];peak_span=None
    spot_indices={int(np.searchsorted(knots,ratio*knots[-1])) for ratio in (.09,.25,.54,.68,.87,.97)}
    spot_checks=[]
    for i,(left,right) in enumerate(zip(qknots,qknots[1:])):
        sl=slice(i,i+2)
        h=right-left
        base_c=tuple(x[:,:,0] for x in quintic_powers(knots[sl],data["jets"][:,:,sl]))
        base_r=tuple(x[:,:,0] for x in quintic_powers(knots[sl],source_radius[:,:,sl]))
        oracle=true.auxiliary_error(float(knots[i]),float(knots[i+1]),source_radius[:,0,sl])
        eps=frac(oracle["upper"]);max_aux=max(max_aux,oracle["upper"])
        assert 0<=eps<rcut
        first=zero_pair((1,1));first[0][0,0]=first[1][0,0]=source_radius[0,0,i]
        local_r=frac(source_radius[0,0,i])-frac(polynomial_l1_range(psub(base_r,first)))
        r5=max(rcut-eps,local_r)
        rtrue=max(rcut,r5-eps)
        transfer=max(1/lamlo**2,(1+eps/rcut)**2)
        transfer_difference=max(abs(1/lamlo**2-1),abs(1/lamhi**2-1),abs((1-eps/rcut)**2-1),abs((1+eps/rcut)**2-1))
        cuts=[left,*[v for v in angle.breaks if left < v < right],right]
        for lo,hi in zip(cuts,cuts[1:]):
            g=hi-lo
            c=restrict_power(base_c,(lo-left)/h,g/h)
            radius=restrict_power(base_r,(lo-left)/h,g/h)
            phase_exact=angle.phase(lo,hi)
            phase=iv_column(phase_exact)
            A,B,C,dphase=numerators(c,phase,radius,g,data["odd"],data["even"])
            if i in spot_indices and float(hi-lo)>1e-8:
                spot_checks.extend(point_crosscheck(tensor,data,i,source_radius[:,:,sl],lo,hi,phase_exact,(A,B,C)))
                spot_indices.remove(i)
            maximum_radial_degree=max(maximum_radial_degree,max(a[0].shape[0]-1 for a in (A,B,C)))
            maximum_frequency=max(maximum_frequency,max(a[0].shape[1]//2*2 for a in (A,B,C)))
            emax=frac(polynomial_l1_range(phase));rho=1-emax
            assert rho>0
            max_phase=max(max_phase,emax);minimum_rho=min(minimum_rho,rho)
            den=frac(polynomial_l1_range(dphase))/2
            lift=(center_s/lamlo+center_psi*(den/(rho*lamlo)+1/(rho*rtrue))) if lo < width else Q(0)
            max_center=max(max_center,lift)
            todo=[(Q(0),Q(1),0)]
            while todo:
                a,b,depth=todo.pop()
                u,v,w=(frac(polynomial_l1_range(poly,a,b)) for poly in (A,B,C))
                eta=max(u+v/r5,w/r5**2+v/r5)/rho**2
                raw=transfer*eta+transfer_difference
                whole=raw+2*(1+raw)*lift+lift**2
                if whole>=threshold and depth<3:
                    mid=(a+b)/2;todo.extend([(a,mid,depth+1),(mid,b,depth+1)])
                    continue
                leaves+=1
                peak_raw=max(peak_raw,raw)
                if whole>peak:
                    peak,peak_span=whole,dict(original_span=i,radial=[float(lo+g*a),float(lo+g*b)],raw_upper=upper(raw),lift_first_upper=upper(lift))
                if whole>=threshold:
                    bad+=1
                    if len(first_bad)<10:first_bad.append(dict(original_span=i,upper=upper(whole),raw=upper(raw),center=upper(lift)))
        if i%100==0:
            print(json.dumps(dict(event="q20_full_metric",done=i+1,total=len(knots)-1,leaves=leaves,
                                  upper=upper(peak),bad=bad,seconds=time.monotonic()-start)),flush=True)
    assert not spot_indices and len(spot_checks)==18
    out=dict(spot_checks=spot_checks,scope="Continuous operator metric on this q20 finite open R11 Fourier/Hermite map with its analytic center; all physical angles and phases",
             accepted=bad==0 and peak<threshold,tensor_data_sha256=report["reconstructed_data_sha256"],
             identity_receipt_sha256=sha(args.identity),source_checkpoint_sha256=sha(args.checkpoint),
             port_sha256=sha(port),source_geometry=report["method"],
             original_radial_spans=len(knots)-1,complete_leaves=leaves,failed_leaves=bad,
             first_unresolved=first_bad,worst_leaf=peak_span,
             full_metric_upper=upper(peak),exact_full_metric_upper=[str(peak.numerator),str(peak.denominator)],
             raw_term_upper=upper(peak_raw),normalized_center_differential_upper=upper(max_center),
             maximum_radius_transfer_error=max_aux,phase_abs_upper=upper(max_phase),
             material_chart_derivative_lower=-upper(-minimum_rho),maximum_angular_frequency=maximum_frequency,
             maximum_radial_degree=maximum_radial_degree,center=center,physical_reference=true.report(),
             actual_finite_cut=physical["cut"],physical_target_cut=dict(rCut=params["rCut"],wCut=params["wCut"]),
             chart="Original stored binary64 65 knot values and final slope as exact inputs to the unique clamped C2 cubic, original post-.75 quintic cutoff, stored 3*warp amplitude",
             inlet_chart_value_difference=float(frac(data["chart_E0"])-angle.warp*angle.pieces[0][0]),
             inlet_chart_second_jet_difference=float(frac(data["chart_Epp"])-2*angle.warp*angle.pieces[0][2]/angle.end**2),
             no_nonlinear_tail_or_closed_metric_claim=True,seconds=time.monotonic()-start)
    out["sources_sha256"]={p.name:sha(p) for p in [Path(__file__),SCRIPTS/"geometry_f9f458c8_q20_metric_algebra.py",
        SCRIPTS/"cartesian_tensor_prefix.py",SCRIPTS/"tensor_interval_center.py",SCRIPTS/"smallcut_c2_representative.py",
        SCRIPTS/"smallcut_center_lift.py",SCRIPTS/"resume_closed/interval_prefix_metric.py",
        SCRIPTS/"resume_closed/interval_tail_metric.py",SCRIPTS/"resume_closed/prefix_true_profile.py",
        SCRIPTS/"resume_closed/certify_background_sharp.py",SCRIPTS/"finite_closure/m3_m8_closed_map/interval_geometry_kernel.py"]}
    write(args.out,out);print(json.dumps(out,allow_nan=False),flush=True)
    if not out["accepted"]:
        raise SystemExit("Complete sufficient bound exceeds the requested metric threshold")


if __name__=="__main__":
    main()
