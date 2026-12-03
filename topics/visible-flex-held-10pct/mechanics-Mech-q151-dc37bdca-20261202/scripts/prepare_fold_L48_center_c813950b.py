"""Transfer a sealed alpha=90 local fold and measure the L48 fixed-section Newton direction.

Three historical fields supply documented positions-only warm starts. One L48
field is relaxed at the L24 center controls, then its original-span reduced
Jacobian is measured. A second L48 fold or disappearance threshold requires
further positive-thickness continuation and actual local roots.
"""
import argparse
import copy
import hashlib
import io
import json
from pathlib import Path
import time
import zipfile

import numpy as np

from amplitude_fold_coordinate_residual_c813950b import estimate,shift_at,sha as digest


ROOT=Path(__file__).resolve().parents[1]
SOURCE="afad9d25816e1c064f73c6166780c1a23c99e35b"
GRID="f9cf5654020990b729baa993b4361cb30f8b3f51582411dee990b38a00db0477"
PEAK="87a973e48ea1490a5039b97941ad57996c7284f13710b257a0ee7b7a5df685d3"
CFG=ROOT/"parameters/amplitude_critical_c813950b.json"


def member(archive,basename,max_bytes=3_000_000):
    if Path(basename).name!=basename:
        raise ValueError("invalid archive basename")
    matches=[i for i in archive.infolist() if not i.is_dir() and Path(i.filename).name==basename]
    if len(matches)!=1 or matches[0].file_size>max_bytes:
        raise ValueError("missing, nonunique or oversized archive member "+basename)
    return archive.read(matches[0])


def load_parent(path,zip_sha,asset_id):
    if type(asset_id) is not int or asset_id<=0 or digest(path)!=zip_sha:
        raise ValueError("the archived physical source is unidentified")
    cfg=json.loads(CFG.read_bytes())
    with zipfile.ZipFile(path) as z:
        raw={n:member(z,n+".json") for n in ("event","sections","seed_from_A")}
        doc,bundle,seed=[json.loads(raw[n]) for n in ("event","sections","seed_from_A")]
        hashes={n:hashlib.sha256(b).hexdigest() for n,b in raw.items()}
        p=doc["provenance"]
        mesh=seed["mesh"]
        if (p["source_commit"]!=SOURCE or seed["source_commit"]!=SOURCE or str(p["run_id"])!=str(seed["run_id"])
                or str(p["run_id"])!="47002812090" or doc.get("status")!="mesh_local_radial_fold"
                or doc["alpha_deg"]!=90 or doc["frame"]!="polar_caps" or doc["size"]!="H150"
                or seed["size"]!="H150" or doc["direction"]!="from_A" or seed["level"]!="P-F24-L24x32"
                or (mesh["n_meridian"],mesh["n_angular"],mesh["family_order"],mesh["frame"],
                    mesh["gauge_n_angle"],mesh["control_n_angle"])!=(24,32,24,"polar_caps",1024,1024)
                or p["seed_receipt_sha256"]!=hashes["seed_from_A"] or digest(CFG)!=doc["parameters_sha256"]):
            raise ValueError("need the sealed positive-thickness H150 90-degree L24 event")
        sens=estimate(doc,bundle,cfg)
        if sens["status"]!="coordinate_sensitivity_and_local_event_checks_passed":
            raise ValueError("the positive event lacks a source-identified pair, connection or two-stencil accuracy")
        href=doc["recovery_window"]["href_mm"]
        pair=doc["verified_pair"]
        if (len(pair)!=2 or not pair[0]["k_N_per_mm"]<0<pair[1]["k_N_per_mm"]
                or not pair[0]["C_mm"]<pair[1]["C_mm"] or not pair[0]["U_J"]>pair[1]["U_J"]):
            raise ValueError("the thinner pair must contain a smaller-C saddle and larger-C minimum")
        named=(("center",doc,doc["h_mm"]),("pair_saddle",pair[0],doc["double_root_side_probe_h_mm"]),
               ("pair_minimum",pair[1],doc["double_root_side_probe_h_mm"]))
        loaded={}
        rows={}
        for key,point,h in named:
            hs=point["state"]["sha256"]
            sources=[r for r in bundle["sections"] if r["state"]["sha256"]==hs and r["C_mm"]==point["C_mm"] and r["h_mm"]==h]
            if not sources:
                raise ValueError("declared native equilibrium is absent from the source section table")
            r=sources[-1];tol=cfg["stationarity_tolerance"]*min(1.,(h/href)**1.5)
            ine=r["section_inertia"];metric=r["native_reference_audit"];info=r["state"]
            if (r["native_quadrature_identity"]!=GRID or r["native_tangent_quadrature_identity"]!=GRID
                    or r["native_tangent_state_sha256"]!=hs or metric["state_sha256"]!=hs
                    or not r.get("native_tangent_sha256") or abs(r["native_tolerance"]-tol)>1e-17
                    or max(metric["dual"],r["projected_residual"])>tol or not r["native_stationarity_pass"]
                    or not ine["full_inertia_checked"] or (ine["positive"],ine["negative"],ine["near_zero"])!=(2246,0,0)):
                raise ValueError("saved field fails its original gradient, native metric or positive tangent gate")
            record=member(z,info["file"],100000)
            alias=member(z,point["state"]["file"],100000)
            if record!=alias or hashlib.sha256(record).hexdigest()!=hs:
                raise ValueError("source event and section coefficients differ")
            x=np.load(io.BytesIO(record),allow_pickle=False)
            if x.dtype!=np.float64 or x.shape!=(2254,) or info["coefficients"]!=2254 or not np.all(np.isfinite(x)):
                raise ValueError("invalid historical coefficient field")
            rows[key]={k:r[k] for k in ("C_mm","h_mm","U_J","Um_J","Ub_J","force_N","k_N_per_mm","state","native_tangent_sha256")}
            rows[key]["scoped_dual_gate"]=tol
            loaded[key]=x
    pins=dict(schema="q151-L48-fold-center-v1",source_run=int(seed["run_id"]),source_numerical_commit=SOURCE,
              source_artifact_id=asset_id,source_zip_sha256=zip_sha,receipt_sha256=hashes,alpha_deg=90,size="H150",
              source_mesh=mesh,source_controls=p["control_signature"],source_C_window_mm=doc["requested_C_bracket_mm"],
              source_h_window_mm=doc["requested_h_bracket_mm"],native_quadrature=doc["native_quadrature"],
              positive_sha256=GRID,peak_sha256=PEAK,source_original_href_mm=href,source_states=rows,
              destination_mesh={"n_meridian":48,"n_angular":64,"quad":4,"source_stride":16,"family_order":24,
                                "frame":"polar_caps","gauge_n_angle":1024,"control_n_angle":1024},
              input_sha256=seed["input_sha256"],source_coordinate_diagnostics=sens)
    return pins,loaded


class SingleThicknessMetric:
    def __init__(self,m,rule):
        from amplitude_l48_zero_pilot_c813950b import ReferenceAtH
        self.h=m.h_mm
        self.ref=ReferenceAtH(m,rule)

    def audit(self,m,x,gradient,record):
        from amplitude_native_reference_c813950b import state_sha
        if m.h_mm!=self.h or record["native_quadrature_identity"]!=GRID:
            raise ValueError("expected the same positive rule and reference thickness")
        return dict(self.ref.dual(gradient),state_sha256=state_sha(x),native_quadrature_identity=GRID)


def direction(C,h,F,K,dc,dh,step,J):
    corrections=[shift_at(F,K,C,h,dc,j,(dc,dh)) for j in J]
    d=np.array([1.,dc])[:,None]*np.array([dc,h])[None,:]
    delta=abs((J[1]-J[0])*d)/np.maximum(abs(J[1]*d),1e-4)
    a,b=corrections
    y=np.array([b["corrected_C_mm"],b["corrected_h_mm"]])
    return dict(perturbation_steps_C_mm=[step,.5*step],two_directional_Jacobian_shifts=corrections,
                dimensionless_J_change=delta.tolist(),derivative_step_pass=bool(np.max(delta)<=.02),
                both_positive=bool(np.min(y)>0),thickness_step_spread_over_h=abs(a["delta_h_mm"]-b["delta_h_mm"])/h,
                scope="Local Newton directions at the inherited controls. A positive candidate requires re-equilibration.")


def run(a):
    from amplitude_fold_jacobian_c813950b import reduced_jacobian
    from amplitude_free_spline import FreeShell
    from amplitude_l48_zero_pilot_c813950b import ENERGY,source_view,transfer_audit,write
    from amplitude_native_polish import polish_many
    from amplitude_native_quadrature import NativeQuadrature
    from amplitude_native_reference_c813950b import sparse_sha
    from amplitude_stability import section_diagnostics
    from resume_amplitude_native_c813950b import offload_compact,trim
    from run_amplitude import save,provenance
    start=time.monotonic()
    p=json.loads(a.parameters.read_bytes())
    pinned,xs=load_parent(a.artifact,p["source_zip_sha256"],p["source_artifact_id"])
    if pinned!=p or any(digest(a.cache/f)!=hs for f,hs in p["input_sha256"].items()):
        raise ValueError("parameters or physical geometry differ from the archived event")
    for d in (a.out,a.work,a.states):
        d.mkdir(parents=True,exist_ok=True)
    cfg=json.loads(CFG.read_bytes())
    source=p["source_states"]
    c,h=(source["center"][k] for k in ("C_mm","h_mm"))
    tol=source["center"]["scoped_dual_gate"]
    rule=p["native_quadrature"]
    prov=provenance(a.parameters,a.cache)
    for n in ("prepare_fold_L48_center_c813950b.py","amplitude_fold_jacobian_c813950b.py","amplitude_l48_zero_pilot_c813950b.py",
              "amplitude_fold_coordinate_residual_c813950b.py","resume_amplitude_native_c813950b.py"):
        prov["script_sha256"]["scripts/"+n]=digest(Path(__file__).with_name(n))
    out=dict(parent_sha256=p["receipt_sha256"],provenance=prov,source_run=p["source_run"],C_mm=c,h_mm=h,
             tolerance=tol,destination_mesh=p["destination_mesh"],source_events=source,transfer={},correction_chunks=[])
    def stage(label):
        out.update(stage=label,elapsed_s=time.monotonic()-start)
        write(a.out/"fold_L48_center.json",out)
        print(label,flush=True)
    stage("archived_center_pair_and_connection_verified")
    m=FreeShell(a.cache,"H150",h,**p["destination_mesh"])
    if m.n!=9070 or m.control_signature!=p["source_controls"]:
        raise ValueError("destination space or frame differs")
    del m.position_basis
    out["offload"]=offload_compact(m,a.work)
    meta=NativeQuadrature(m.geometry,4,256,rule).metadata()
    if meta["integration_sha256"]!=GRID or meta["peak_rule_sha256"]!=PEAK:
        raise ValueError("source and destination original-span axes must match exactly")
    old=source_view(m,p["source_mesh"],2254)
    for key,x in xs.items():
        row=source[key]
        local=copy.copy(m)
        local.h_mm=row["h_mm"]
        raw=m.transfer(old,x)
        target=m.target(90,row["C_mm"]/m.C0)
        corrected=raw+m._orth_correct@(target-m.constraints@raw)
        audit=transfer_audit(local,old,x,raw,corrected,rule)
        if (max(abs(m.constraints@corrected-target))>1e-8 or
                max(abs(old.G@x))>1e-8 or max(abs(old.q0+old.A@x-(m.q0+target[-2:])))>1e-8 or
                not m.polar_frame_record(corrected)["frame_proper"] or
                any(abs(audit["source_energy_J"][k]-row[k])>max(1e-10,1e-7*abs(row[k])) for k in ENERGY)):
            raise ValueError("the six-jet transfer did not reproduce its original controls, proper frame or energy")
        outfile=a.out/("transfer_"+key+".json")
        audit["source_state_sha256"]=row["state"]["sha256"]
        audit["projected_initial_field"]=save(a.states,"L48_projected_"+key,corrected)
        write(outfile,audit)
        out["transfer"][key]=dict(sha256=digest(outfile),initial=audit["projected_initial_field"],
                                 rms_jet_error=audit["constraint_corrected"]["rms_jet_error"])
        if key=="center":
            current=corrected
        stage("transferred_"+key)
    del xs,old,local
    trim()
    metric=SingleThicknessMetric(m,rule)
    ctrl=dict(kind="fixed",alpha_deg=90.,fraction=c/m.C0)
    H=None
    for chunk in range(6):
        states,recs,audits,tangents=polish_many(m,[current],[ctrl],cache=a.cache,order=4,n_angle=256,
            tolerance=tol,max_steps=3,checkpoint=a.out/"correction.json",stability=True,return_tangents=True,
            final_peak_search=False,native_newton_after=2,fixed_native_metric=metric,quadrature_config=rule)
        old,current=current,states[0]
        r,audit,H=recs[0],audits[0],tangents[0]
        info=save(a.states,"L48_center_chunk_%02d"%chunk,current)
        out["correction_chunks"].append(dict(state=info,compact_dual=r["projected_gradient_dual_norm"],
                  native_dual=r["native_reference_audit"],U_J=r["U_J"],accepted_stationarity=audit["native_stationarity_pass"],
                  history=audit["history"]))
        stage("saved_L48_original_span_correction")
        if (audit["native_stationarity_pass"] and max(r["projected_gradient_dual_norm"],r["native_reference_audit"]["dual"])<=tol
                and H is not None and audit.get("hessian_quadrature_identity")==GRID):
            break
        if np.array_equal(old,current) or time.monotonic()-start>270*60:
            stage("fixed_section_unresolved_saved_for_continuation")
            return False
    else:
        stage("fixed_section_unresolved_saved_for_continuation")
        return False
    diag=section_diagnostics(H,m.G,m.A,90.,m.reference_hessian,spectrum=False,return_response=True)
    v=diag.pop("dX_dC")
    inertia=diag["section_inertia"]
    if not inertia.get("full_inertia_checked") or (inertia["positive"],inertia["negative"],inertia["near_zero"])!=(9062,0,0):
        out["inertia"]=inertia
        stage("fixed_section_positivity_unresolved")
        return False
    if (r["min_area_ratio"]<=0 or not m.polar_frame_record(current)["frame_proper"]
            or max(abs(m.constraints@current-m.target(90.,c/m.C0)))>1e-8
            or info["sha256"]!=r["native_reference_audit"]["state_sha256"]):
        raise ValueError("terminal physical field identity or controls unresolved")
    F,K=r["radial_force_N"],diag["d2U_dC2_N_per_mm"]
    dc,dh=np.diff(p["source_C_window_mm"])[0],np.diff(p["source_h_window_mm"])[0]
    step=dc*cfg["fd_fraction_of_window"]
    out["center"]=dict(state=info,native_tangent_sha256=sparse_sha(H),force_N=F,k_N_per_mm=K,
                  section=diag,compact_dual=r["projected_gradient_dual_norm"],native_dual=r["native_reference_audit"],
                  energies_J={k:r[k] for k in ENERGY},area_ratio=r["min_area_ratio"])
    stage("positive_fixed_section_ready_for_Jacobian")
    J,audit=reduced_jacobian(m,current,v,H,K,step,4,256,rule)
    out["directional_Jacobian"]=audit
    try:
        out["Newton_direction"]=direction(c,h,F,K,dc,dh,step,J)
    except ArithmeticError as exc:
        out["reason"]=str(exc)
        stage("positive_section_with_singular_fold_direction")
        return False
    proposal=out["Newton_direction"]["two_directional_Jacobian_shifts"][1]
    out["testable_in_positive_domain"]=bool(0<proposal["corrected_C_mm"]<m.C0 and proposal["corrected_h_mm"]>0
                                             and out["Newton_direction"]["derivative_step_pass"])
    stage("L48_fixed_section_and_local_direction_measured")
    return bool(out["Newton_direction"]["derivative_step_pass"])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="mode",required=True)
    freeze=sub.add_parser("freeze")
    for k in ("artifact","out"):
        freeze.add_argument("--"+k,type=Path,required=True)
    freeze.add_argument("--artifact-sha256",required=True)
    freeze.add_argument("--artifact-id",type=int,required=True)
    advance=sub.add_parser("run")
    for k in ("parameters","artifact","cache","out","states","work"):
        advance.add_argument("--"+k,type=Path,required=True)
    args=parser.parse_args()
    if args.mode=="freeze":
        p,_=load_parent(args.artifact,args.artifact_sha256,args.artifact_id)
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(json.dumps(p,indent=2,allow_nan=False)+"\n")
    else:
        raise SystemExit(0 if run(args) else 2)
