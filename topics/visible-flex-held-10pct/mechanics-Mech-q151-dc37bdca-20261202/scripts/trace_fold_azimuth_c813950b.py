"""Carry one verified high-amplitude L24 fold to a neighbouring body azimuth.

Freeze the terminal parent ZIP first. Each invocation follows one positive-angle
step no larger than five degrees, including a direct and two-half-step anchor,
a local two-control fold solve and a return to the actual parent field.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import time
from types import SimpleNamespace
import zipfile

import numpy as np

from amplitude_fold_coordinate_residual_c813950b import estimate
from prepare_fold_L48_center_c813950b import CFG,GRID,PEAK,member

ROOT=Path(__file__).resolve().parents[1]
ALPHA45_RUN=47002812090
CORE_SOURCE="afad9d25816e1c064f73c6166780c1a23c99e35b"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def dump(path,doc):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(doc,indent=2,allow_nan=False)+"\n")
    tmp.replace(path)


def load_source(archive,request):
    if not (request["artifact_id"]>0 and request["terminal_job_id"]>0 and
            sha(archive.read_bytes())==request["artifact_sha256"]):
        raise ValueError("parent archive identification failed")
    cfg=json.loads(CFG.read_bytes())
    with zipfile.ZipFile(archive) as z:
        raw={k:member(z,k+".json") for k in ("event","sections","seed_from_A")}
        event,bundle,seed=(json.loads(raw[k]) for k in ("event","sections","seed_from_A"))
        src=float(event["alpha_deg"]);dst=float(request["target_alpha_deg"])
        if not 30<=dst<src<=45 or src-dst>5 or not np.isfinite(dst):
            raise ValueError("require a descending positive angle step of at most five degrees in [30,45]")
        p=event["provenance"];mesh=seed["mesh"]
        if (int(p["run_id"])!=request["terminal_run_id"] or p["source_commit"]!=request["source_commit"]
                or event["parameters_sha256"]!=sha(CFG.read_bytes()) or event["status"]!="mesh_local_radial_fold"
                or event["frame"]!="polar_caps" or event["size"]!="H150" or event["direction"]!="from_A"
                or event["level"]!="P-F24-L24x32" or mesh["frame"]!="polar_caps"
                or [mesh[k] for k in ("n_meridian","n_angular","family_order","gauge_n_angle","control_n_angle")]
                   !=[24,32,24,1024,1024] or p["seed_receipt_sha256"]!=sha(raw["seed_from_A"])
                or event["fold_final_readback"]["native_quadrature_identity"]!=GRID
                or event["fold_final_readback"]["native_peak_grid_identity"]!=PEAK):
            raise ValueError("expected a sealed target-matched L24 original-span high-lobe event")
        sens=estimate(event,bundle,cfg)
        if sens["status"]!="coordinate_sensitivity_and_local_event_checks_passed":
            raise ValueError("parent full/half coordinate checks, local pair or full connection did not pass")
        if src==45.:
            if request["terminal_run_id"]!=ALPHA45_RUN or request["source_commit"]!=CORE_SOURCE:
                raise ValueError("unrecognized first 45-degree terminal source")
            lineage=[45.]
        else:
            trace=json.loads(member(z,"azimuth_trace.json"))
            lineage=trace["completed_angles_deg"]
            if (trace["stage"]!="verified_mesh_local_angular_step" or lineage[0]!=45. or lineage[-1]!=src
                    or not all(0<a-b<=5 for a,b in zip(lineage,lineage[1:]))
                    or trace["child_center_sha256"]!=event["state"]["sha256"]
                    or not trace["reverse_to_parent"]["passed"]):
                raise ValueError("parent is missing its preceding verified azimuthal connection")
        states={}
        h=event["h_mm"];c=event["C_mm"];href=event["positive_scale_h_mm"];hp=event["double_root_side_probe_h_mm"]
        if not 0<hp<h or not href>0:
            raise ValueError("positive thickness and a thinner actual pair are required")
        for name,point,hh in [("center",event,h),("saddle",event["verified_pair"][0],hp),
                               ("high_minimum",event["verified_pair"][1],hp)]:
            info=point["state"];hs=info["sha256"]
            rows=[r for r in bundle["sections"] if r["state"]["sha256"]==hs and
                  r["C_mm"]==point["C_mm"] and r["h_mm"]==hh]
            if not rows:
                raise ValueError("expected physical field is absent from the parent section table")
            row=rows[-1];ref=row["native_reference_audit"];ine=row["section_inertia"]
            tol=cfg["stationarity_tolerance"]*min(1.,(hh/href)**1.5)
            if (not 0<row["native_tolerance"]<=tol*(1+1e-12) or not row["native_stationarity_pass"] or
                    max(ref["dual"],row["projected_residual"])>row["native_tolerance"] or ref["state_sha256"]!=hs
                    or row["native_tangent_state_sha256"]!=hs or not row["native_tangent_sha256"]
                    or {row["native_tangent_quadrature_identity"],row["native_quadrature_identity"],ref["native_quadrature_identity"]}!={GRID}
                    or not ine["full_inertia_checked"] or (ine["positive"],ine["negative"],ine["near_zero"])!=(2246,0,0)):
                raise ValueError("parent field is missing its paired native norm, quadrature or inertia")
            data=member(z,info["file"],100000)
            if data!=member(z,row["state"]["file"],100000) or sha(data)!=hs:
                raise ValueError("parent coefficient aliases or SHA differ")
            x=np.load(io.BytesIO(data),allow_pickle=False)
            if x.dtype!=np.float64 or x.shape!=(2254,) or not np.isfinite(x).all():
                raise ValueError("invalid saved parent field")
            states[name]=x
    cb=[float(t) for t in request["C_window_mm"]];hb=[float(t) for t in request["h_window_mm"]]
    if not (len(cb)==len(hb)==2 and 0<cb[0]<c<cb[1] and 0<hb[0]<h<hb[1]):
        raise ValueError("positive physical search windows must contain the parent center")
    if cb[1]>float(seed["records"][0]["C0_mm"])*(1+1e-12):
        raise ValueError("amplitude window extends beyond prescribed full amplitude")
    pins=dict(request,source_alpha_deg=src,parent_event_sha256=sha(raw["event"]),
              parent_sections_sha256=sha(raw["sections"]),parent_seed_sha256=sha(raw["seed_from_A"]),
              parent_state_sha256=event["state"]["sha256"],parent_center_C_h_mm=[c,h],parent_href_mm=href,
              parent_coordinate_check=sens,source_mesh=mesh,source_azimuth_lineage_deg=lineage,
              integration_sha256=GRID,peak_sha256=PEAK,geometry_sha256=seed["input_sha256"])
    return pins,event,seed,states


def evec(alpha):
    a=np.deg2rad(2*alpha)
    return np.array([np.cos(a),np.sin(a)])


def projection(model,field,c,angle):
    return field+model._orth_correct@(model.target(angle,c/model.C0)-model.constraints@field)


def chord_predict(model,H,field,c,source,target):
    from amplitude_stability import section_diagnostics
    d=c*(evec(target)-evec(source));length=np.linalg.norm(d)
    if length<=0:
        raise ValueError("the angular predictor requires a positive-amplitude nonzero step")
    angle=float(np.rad2deg(np.arctan2(d[1],d[0]))/2)
    obs=section_diagnostics(H,model.G,model.A,angle,model.reference_hessian,spectrum=False,return_response=True)
    predictor=projection(model,field+length*obs["dX_dC"],c,target)
    defect=max(abs(model.constraints@predictor-model.target(target,c/model.C0)))
    if defect>1e-8:
        raise ArithmeticError("angular predictor did not attain the exact chord controls")
    return predictor,dict(dq_mm=d.tolist(),constraint_inf=float(defect),bordered_residual=obs["bordered_residual_rel"],
                           fixed_section_inertia=obs["section_inertia"])


def coordinates(r):
    return np.array([r["force_N"],r["k_N_per_mm"]])


def agreement(model,x,r,y,s):
    delta=(model.position_basis@(x-y)).reshape(-1,3)
    rms=float(np.sqrt(np.average(np.einsum("ij,ij->i",delta,delta),weights=model.w)))
    f,k=np.abs(coordinates(r)-coordinates(s));du=abs(r["U_J"]-s["U_J"])
    ok=rms<=2e-4*model.C0 and du<=max(1e-10,1e-5*abs(s["U_J"])) and f<=1e-5 and k<=1e-5
    return dict(passed=bool(ok),surface_rms_mm=rms,surface_rms_gate_mm=2e-4*model.C0,
                abs_U_difference_J=du,abs_force_difference_N=float(f),abs_curvature_difference_N_per_mm=float(k))

def run(a):
    from amplitude_critical_c813950b import Corrector,mesh_key
    from amplitude_free_spline import FreeShell
    from amplitude_native_quadrature import NativeQuadrature
    from run_amplitude import save
    p=json.loads(a.parameters.read_bytes())
    inputs={k:p[k] for k in ("artifact_id","artifact_sha256","terminal_job_id","terminal_run_id","source_commit",
                             "target_alpha_deg","C_window_mm","h_window_mm")}
    pins,parent,seed,xs=load_source(a.artifact,inputs)
    if pins!=p or any(sha((a.cache/f).read_bytes())!=hs for f,hs in p["geometry_sha256"].items()):
        raise ValueError("parent freeze or physical input has changed")
    for d in (a.out,a.states):
        d.mkdir(parents=True,exist_ok=True)
    baseline=json.loads(CFG.read_bytes())
    a0,a1=p["source_alpha_deg"],p["target_alpha_deg"];mid=.5*(a0+a1)
    c,h=p["parent_center_C_h_mm"];href=p["parent_href_mm"]
    cb,hb=p["C_window_mm"],p["h_window_mm"]
    mesh=seed["mesh"]
    m0=FreeShell(a.cache,"H150",h,**{k:v for k,v in mesh.items() if k in (
        "n_meridian","n_angular","quad","source_stride","radial_refine","family_order","frame","gauge_n_angle","control_n_angle")})
    if m0.n!=2254 or m0.control_signature!=parent["provenance"]["control_signature"]:
        raise ValueError("source control, frame or space differ")
    plan=NativeQuadrature(m0.geometry,4,256,parent["native_quadrature"]).metadata()
    if (plan["integration_sha256"],plan["peak_rule_sha256"])!=(GRID,PEAK):
        raise ValueError("source and child original axes must match exactly")
    # The child uses the same immutable physical kernels. A new driver and a distinct
    # seed are identified separately from the old numerical revision.
    for file,hs in parent["provenance"]["script_sha256"].items():
        if file.endswith(("/trace_fold_azimuth_c813950b.py","/amplitude_critical_c813950b.py")):
            continue
        if sha((ROOT/file).read_bytes())!=hs:
            raise ValueError("parent numerical kernel differs: "+file)
    if sha((ROOT/"scripts/amplitude_critical_c813950b.py").read_bytes())!="f8457f5a72ae6533464a311edf1f73c15234e768fd815bfdbe3aac343414b1c0":
        raise ValueError("the original fold verifier is required")
    cfg=dict(baseline)
    start=time.monotonic()
    trace=dict(stage="parent_seal_checked",parent_event_sha256=p["parent_event_sha256"],
               parent_archive_sha256=p["artifact_sha256"],parent_run=p["terminal_run_id"],
               source_alpha_deg=a0,target_alpha_deg=a1,parent_center_C_h_mm=[c,h],
               parent_positive_reference_h_mm=href,anchor_states=[],angle_predictions=[],
               section_dual_cap=1e-9,source_azimuth_lineage_deg=p["source_azimuth_lineage_deg"],
               driver_sha256=sha(Path(__file__).read_bytes()),frozen_parameter_sha256=sha(a.parameters.read_bytes()))
    def stage(label):
        trace.update(stage=label,elapsed_s=time.monotonic()-start)
        dump(a.out/"azimuth_trace.json",trace)
        print(label,flush=True)
        if time.monotonic()-start>60*a.minutes:
            raise TimeoutError("saved angular continuation reached its allocation boundary")
    stage("parent_seal_checked")
    parent_info=save(a.states,"angular_parent_center",xs["center"])
    if parent_info["sha256"]!=p["parent_state_sha256"]:
        raise ValueError("reloaded parent center no longer matches its NPY identity")
    source_receipt=a.out/"parent_seed_from_A.json"
    with zipfile.ZipFile(a.artifact) as z:
        source_receipt.write_bytes(member(z,"seed_from_A.json"))
    def make_profile(receipt,state,cc,hh,origin):
        return dict(receipt=str(receipt),receipt_sha256=sha(receipt.read_bytes()),source_commit=origin["source_commit"],
                    run_id=origin["run_id"],frame="polar_caps",h_mm=hh,
                    samples=[dict(C_mm=cc,stable_stationary=True,state=state)])
    ca=SimpleNamespace(cache=a.cache,states=a.states,out=a.out/"azimuth_child.json",parameters=CFG,
                 size="H150",alpha=a0,mesh=mesh_key(mesh),h_bracket=hb,C_bracket=cb,
                 restart_ch=(c,h),pinned_restart=True,positive_scale_h_mm=href,native=True,
                 native_jacobian=True,verify_full_connection=True,prepared_seed_model=m0)
    class AzimuthCorrector(Corrector):
        def section(self,cc,hh):
            # The ordinary compact path/full-amplitude connection uses the source
            # outer tolerances. Every fixed section is rechecked at both stricter
            # residual norms so a small h perturbation cannot silently alias.
            old=self.cfg
            scale=min(1.,(hh/href)**1.5)
            self.cfg=dict(old,stationarity_tolerance=min(old["stationarity_tolerance"],.99e-9/scale))
            try:
                return super().section(cc,hh)
            finally:
                self.cfg=old
    probe=AzimuthCorrector(ca,cfg,None,make_profile(source_receipt,parent_info,c,h,parent["provenance"]))
    def anchor(name,angle,cc,hh,initial):
        probe.args.alpha=angle
        probe.anchors={(cc,hh):projection(probe.model(hh),initial,cc,angle)}
        probe.cache={};probe.responses={};probe.jacobians={};probe.latest_tangent=None
        probe.section_stage="fixed_controls_angular_anchor"
        x,r=probe.section(cc,hh)
        info=save(a.states,"angle_"+name,x)
        if r["native_tangent_state_sha256"]!=info["sha256"]:
            raise ValueError("anchor coefficients and derivatives refer to different fields")
        trace["anchor_states"].append(dict(name=name,alpha_deg=angle,state=info,**r))
        stage("anchor_"+name)
        return x,r,probe.latest_tangent[2]
    def turn(name,angle0,angle1,cc,hh,data):
        x,r,H=data
        proposal,obs=chord_predict(probe.model(hh),H,x,cc,angle0,angle1)
        trace["angle_predictions"].append(dict(from_deg=angle0,to_deg=angle1,C_mm=cc,h_mm=hh,**obs))
        return anchor(name,angle1,cc,hh,proposal)
    parent_obs=dict(parent,U_J=parent["fold_final_readback"]["U_J"])
    src=anchor("source",a0,c,h,xs["center"])
    trace["stricter_parent_readback"]=agreement(m0,src[0],src[1],xs["center"],parent_obs)
    if not trace["stricter_parent_readback"]["passed"]:
        stage("archived_center_changed_under_stricter_recheck")
        return False
    half=turn("midpoint",a0,mid,c,h,src)
    direct=turn("direct",a0,a1,c,h,src)
    twice=turn("two_halves",mid,a1,c,h,half)
    direct_check=agreement(m0,direct[0],direct[1],twice[0],twice[1])
    trace["direct_versus_two_half_steps"]=direct_check
    if not direct_check["passed"]:
        stage("angular_anchor_changed_branch_reduce_angle_step")
        return False
    del half,direct,src
    initial_x,initial_r,_=twice
    template=m0.record(initial_x,a1,c/m0.C0)
    native_seed=save(a.states,"trace_seed",initial_x)
    template.update(state=native_seed,stable_fixed_C=True,converged=True,projected_gradient_dual_norm=initial_r["projected_residual"],
                    U_J=initial_r["U_J"],Um_J=initial_r["Um_J"],Ub_J=initial_r["Ub_J"],dU_dC_N=initial_r["force_N"],
                    section_inertia=initial_r["section_inertia"])
    seed_receipt=a.out/"seed_from_A.json"
    doc={k:seed[k] for k in ("size","mesh","level","level_order","parameters","input_sha256","units")}
    doc.update(run_id=probe.prov["run_id"],source_commit=probe.prov["source_commit"],records=[template],
               branch="fixed",h_mm=h,continuation_direction="from_resolved_neighbour_angle",
               initialization="original-span fixed section reached by two angular half steps from the archived fold",
               full_amplitude_connection="independently checked after solving the new two-root event")
    dump(seed_receipt,doc)
    args=SimpleNamespace(**vars(ca));args.alpha=a1
    cc=AzimuthCorrector(args,cfg,None,make_profile(seed_receipt,native_seed,c,h,doc))
    cc.native_metric=probe.native_metric
    cc.prov.update(seed_mode="source_fold_two_half_angular_steps",native_fixed_reference=cc.native_metric.receipt,
                   angular_parent_zip_sha256=p["artifact_sha256"],angular_parent_center=p["parent_state_sha256"],
                   azimuth_driver_sha256=trace["driver_sha256"],azimuth_parameter_sha256=trace["frozen_parameter_sha256"])
    cc.prov["script_sha256"]["scripts/"+Path(__file__).name]=trace["driver_sha256"]
    histories=[]
    def checkpoint(x,r,prov):
        info=save(a.states,"angle_section_%03d"%len(histories),x)
        if info["sha256"]!=r["native_tangent_state_sha256"] or r["native_quadrature_identity"]!=GRID:
            raise ValueError("section hash or positive integration rule changed")
        histories.append(dict(r,state=info))
        dump(a.out/"sections.json",dict(source=cc.prov["source_commit"],run=cc.prov["run_id"],alpha_deg=a1,
               size="H150",mesh=mesh,seed_sha256=sha(seed_receipt.read_bytes()),control_signature=m0.control_signature,
               native_quadrature=parent["native_quadrature"],sections=histories))
        stage("child_fold_sections_%03d"%len(histories))
    args.section_finished=checkpoint
    key=(float(c),float(h))
    cc.cache[key]=initial_x,initial_r
    cc.records.append(initial_r)
    cc.latest_tangent=key,initial_x.copy(),twice[2]
    checkpoint(initial_x,initial_r,cc.prov)
    Jold=np.array(p["parent_coordinate_check"]["stencils"][1]["J_with_Schur_F_C"]["J_physical_C_h"])
    delta=-np.linalg.solve(Jold,coordinates(initial_r)-coordinates(parent))
    pred=np.array([c,h])+delta
    trace["event_coordinate_predictor"]=dict(delta_C_h_mm=delta.tolist(),predicted_C_h_mm=pred.tolist(),
               source_half_stencil_J=Jold.tolist(),target_measured_F_K=coordinates(initial_r).tolist())
    if not cb[0]<pred[0]<cb[1] or not hb[0]<pred[1]<hb[1]:
        stage("positive_window_misses_angular_predictor_reduce_step_or_verify_window")
        return False
    cc.initial_ch=tuple(map(float,pred))
    event=cc.fold()
    common=("size","level","level_order","frame","mesh","native_quadrature","parameters_sha256")
    out={k:parent[k] for k in common}
    out.update(event,alpha_deg=a1,direction="from_A",provenance=cc.prov,requested_C_bracket_mm=cb,
               requested_h_bracket_mm=hb,conditioned_evaluations=cc.records,
               outer_jacobians=[audit for _,audit in cc.jacobians.values()],
               corrector_sha256=sha((ROOT/"scripts/amplitude_critical_c813950b.py").read_bytes()),
               recovery_window=dict(C_mm=cb,h_mm=hb,href_mm=href,source="same original reference inherited through azimuth continuation"))
    dump(a.out/"event.json",out)
    if out["status"]!="mesh_local_radial_fold":
        stage("target_radial_event_or_full_connection_unresolved")
        return False
    dest_est=estimate(out,json.loads((a.out/"sections.json").read_bytes()),cfg)
    dump(a.out/"coordinate_residual.json",dest_est)
    if dest_est["status"]!="coordinate_sensitivity_and_local_event_checks_passed":
        stage("target_fold_coordinate_accuracy_unresolved")
        return False
    cf,hf=out["C_mm"],out["h_mm"]
    Jnew=np.array(dest_est["stencils"][1]["J_with_Schur_F_C"]["J_physical_C_h"])
    source_sv=p["parent_coordinate_check"]["stencils"][1]["J_with_Schur_F_C"]["scaled_singular_values_N"]
    target_sv=dest_est["stencils"][1]["J_with_Schur_F_C"]["scaled_singular_values_N"]
    consistent=all(Jold[i,j]*Jnew[i,j]>0 for i,j in ((0,1),(1,0)))
    trace["fold_type"]=dict(parent_F_h_K_C=[Jold[0,1],Jold[1,0]],target_F_h_K_C=[Jnew[0,1],Jnew[1,0]],
             parent_scaled_singular_values=source_sv,target_scaled_singular_values=target_sv,
             endpoint_nondegeneracy_signs_consistent=bool(consistent),
             scope="Measured continuous-step evidence at the sampled angles; an unresolved intervening cusp requires smaller steps.")
    if not consistent:
        stage("possible_cusp_or_alternate_branch_reduce_angular_step")
        return False
    # Reverse from the actual child event: restore the source angle in two
    # re-equilibrated increments, then follow (C,h) back to the archived center.
    xend,record=cc.cache[(cf,hf)]
    final=anchor("reverse_child",a1,cf,hf,xend)
    back_mid=turn("reverse_mid",a1,mid,cf,hf,final)
    back=turn("reverse_source_angle",mid,a0,cf,hf,back_mid)
    n=max(1,int(np.ceil(abs(cf-c)/(.025*m0.C0))),int(np.ceil(abs(np.log(hf/h))/np.log(1.05))))
    for i in range(1,n+1):
        s=i/n
        ci=c if i==n else (1-s)*cf+s*c
        hi=h if i==n else float(np.exp((1-s)*np.log(hf)+s*np.log(h)))
        back=anchor("reverse_control_%03d"%i,a0,ci,hi,back[0])
    trace["reverse_to_parent"]=agreement(m0,back[0],back[1],xs["center"],parent_obs)
    if not trace["reverse_to_parent"]["passed"]:
        stage("target_event_did_not_return_to_its_source_fold")
        return False
    pair=out["verified_pair"];saddle,minimum=[r["final_readback"] for r in pair]
    trace["thin_side_barrier"]=dict(h_mm=out["double_root_side_probe_h_mm"],
        **{"delta_"+v:saddle[v]-minimum[v] for v in ("U_J","Um_J","Ub_J")})
    trace.update(child_center_sha256=out["state"]["sha256"],completed_angles_deg=p["source_azimuth_lineage_deg"]+[a1])
    stage("verified_mesh_local_angular_step")
    return True

def self_test():
    import scipy.sparse as sp
    rng=np.random.default_rng(751)
    n=12;B=np.eye(8,n);R=rng.normal(size=(n,n));H=R.T@R+np.eye(n)
    K=np.block([[H,B.T],[B,np.zeros((8,8))]])
    m=SimpleNamespace(G=B[:6],A=B[6:],constraints=B,C0=8.977,_orth_correct=np.linalg.pinv(B),
                      reference_hessian=sp.eye(n),position_basis=np.eye(n),w=np.ones(4))
    m.target=lambda a,f:np.r_[np.zeros(6),m.C0*f*evec(a)]
    c=7.45
    def exact(a):
        return np.linalg.solve(K,np.r_[np.zeros(n),m.target(a,c/m.C0)])[:n]
    x=exact(45)
    mat=sp.csc_matrix(H)
    y,yd=chord_predict(m,mat,x,c,45,40)
    z,_=chord_predict(m,mat,x,c,45,42.5)
    zz,_=chord_predict(m,mat,z,c,42.5,40)
    ret,_=chord_predict(m,mat,y,c,40,45)
    obs=dict(direct_max_error=float(max(abs(y-exact(40)))),two_half_max_error=float(max(abs(zz-y))),
             reverse_max_error=float(max(abs(ret-x))),control_defect=yd["constraint_inf"],
             bordered_relative_residual=yd["bordered_residual"])
    r=dict(U_J=.005,force_N=.003,k_N_per_mm=-.02)
    success=agreement(m,y,r,zz,r)["passed"] and not agreement(m,y+.05,r,zz,r)["passed"]
    if not success or max(obs.values())>1e-11:
        raise AssertionError("manufactured angular predictor or reverse comparison failed")
    return dict(status="passed",checks=obs)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="mode",required=True)
    t=sub.add_parser("self-test");t.add_argument("--out",type=Path,required=True)
    f=sub.add_parser("freeze");r=sub.add_parser("run")
    for p in (f,r):
        p.add_argument("--artifact",type=Path,required=True)
        p.add_argument("--out",type=Path,required=True)
    f.add_argument("--artifact-id",type=int,required=True);f.add_argument("--artifact-sha256",required=True)
    f.add_argument("--terminal-run-id",type=int,required=True);f.add_argument("--terminal-job-id",type=int,required=True)
    f.add_argument("--source-commit",required=True);f.add_argument("--target-alpha-deg",type=float,required=True)
    f.add_argument("--C-window-mm",type=float,nargs=2,required=True);f.add_argument("--h-window-mm",type=float,nargs=2,required=True)
    for k in ("cache","states","parameters"):
        r.add_argument("--"+k,type=Path,required=True)
    r.add_argument("--minutes",type=int,default=290)
    a=ap.parse_args()
    if a.mode=="self-test":
        dump(a.out,self_test());return 0
    if a.mode=="freeze":
        request={k:getattr(a,k) for k in ("artifact_id","artifact_sha256","terminal_run_id","terminal_job_id","source_commit",
                                          "target_alpha_deg","C_window_mm","h_window_mm")}
        pins,_,_,_=load_source(a.artifact,request);dump(a.out,pins);return 0
    return 0 if run(a) else 3


if __name__=="__main__":
    raise SystemExit(main())
