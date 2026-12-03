"""One H150/.6 zero-amplitude equilibrium on each of two common-N96 trial spaces."""
import argparse
import hashlib
import json
import os
import re
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import orth
from scipy.sparse.linalg import splu

from amplitude_l48_direction_c813950b import read_inputs
from amplitude_meridian_common96_c813950b import install,make_plans,meridians
from amplitude_meridian_insert_c813950b import audit as audit_injection,inject
from amplitude_native_reference_c813950b import NativeFixedMetric,sparse_sha,state_sha


def digest(path):
    with path.open("rb") as s:
        return hashlib.file_digest(s,"sha256").hexdigest()


def write(path,doc):
    tmp=path.with_suffix(".writing")
    tmp.write_text(json.dumps(doc,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,path)


class Reference(NativeFixedMetric):
    """At one thickness one positive-grid natural Hessian suffices."""
    def __init__(self,m,plan,cfg,cache):
        from amplitude_native_tangent import native_hessian_many
        from amplitude_stability import _border,_equilibrate,_rows
        self.base=m;self.identity=plan.metadata()["integration_sha256"]
        order=plan.order
        H=native_hessian_many(m,[np.zeros(m.n)],cache=cache,order=order,n_angle=64*order,quadrature_config=cfg)[0]
        self.B,_=_rows(m.constraints,m.n)
        self.Q=orth(self.B.T)
        k=_border(H,self.B);ke,d=_equilibrate(k)
        self.solver=(k,d,splu(ke,permc_spec="MMD_AT_PLUS_A"))
        self.receipt=dict(id=sparse_sha(H),basis_signature=m.basis_signature,h_mm=m.h_mm,
                          control_signature=m.control_signature,native_quadrature_identity=self.identity)
    def factor(self,h):
        if h!=self.base.h_mm:
            raise ValueError("single-thickness natural reference mismatch")
        return self.solver


def compare(a,b,tolU,tol):
    keys=("U_J","Um_J","Ub_J","dU_dqx_N","mid_peak_pct","inner_peak_pct","outer_peak_pct","face_peak_pct")
    d={}
    for k in keys:
        x,y=a[k],b[k]
        if abs(y)<1e-14:
            raise ValueError("near-zero observation lacks a relative comparison")
        delta=abs(x-y)/abs(y)
        d[k]=dict(first=x,second=y,relative=delta,pass_gate=bool(delta<=(tolU if k=="U_J" else tol)))
    return dict(values=d,all_observations_pass=all(value["pass_gate"] for value in d.values()),
                transverse_force_absolute_N=abs(a["dU_dqy_N"]-b["dU_dqy_N"]))


def peak_double(m,x,g4,plan):
    from amplitude_readback import _metrics
    keys=("mid_peak_pct","inner_peak_pct","outer_peak_pct")
    fine={k:g4[k] for k in keys}
    for side in (1,-1):
        for chart in ("shoulder","cap"):
            qs,angle=plan.peak_search(chart,side);odd=angle[1::2]
            for i in range(0,len(qs),4):
                nat,cur=m.evaluate_grid(x,chart,side,qs[i:i+4],odd)
                v,_=_metrics(nat.reshape(-1,6,3),cur.reshape(-1,6,3),None,m.h_mm)
                for k in keys:
                    fine[k]=max(fine[k],v[k])
    fine["face_peak_pct"]=max(fine["inner_peak_pct"],fine["outer_peak_pct"])
    return {k:dict(peak512=g4[k],peak1024=v,relative=abs(v-g4[k])/abs(v)) for k,v in fine.items()}


def saved_state(info,folder,n):
    name=info["file"]
    if Path(name).name!=name or not name.endswith(".npy") or info["coefficients"]!=n:
        raise ValueError("bad local checkpoint member")
    path=folder/name
    if digest(path)!=info["sha256"]:
        raise ValueError("local checkpoint state digest mismatch")
    x=np.load(path,allow_pickle=False)
    if x.dtype!=np.float64 or x.shape!=(n,) or not np.isfinite(x).all():
        raise ValueError("invalid local checkpoint field")
    return x


def finished_rule(info,order,n,plan,tol,states):
    if "final" not in info or (order==4 and "angular_peak_doubling" not in info):
        return None
    v=info["final"];ine=info["inertia"];ref=info["native_dual"]
    obs=info["controls"];frame=info["frame"]
    if (not frame["frame_proper"] or frame["rigid_orbit_rank"]!=6 or
            max(map(abs,obs["rigid_gauge_mm"]+obs["q_xy_mm"]))>1e-8 or v["min_area_ratio"]<=0 or
            not ine["full_inertia_checked"] or ine["positive"]!=n-8 or ine["negative"] or ine["near_zero"]
            or info["state"]["sha256"]!=ref["state_sha256"] or ref["native_quadrature_identity"]!=plan.metadata()["integration_sha256"]
            or v["native_quadrature_identity"]!=plan.metadata()["integration_sha256"]
            or v["native_peak_grid_identity"]!=plan.metadata()["peak_rule_sha256"] or not v["native_peak_search_performed"]
            or max(ref["dual"],v["projected_gradient_dual_norm"])>tol):
        raise ValueError("stored complete rule lacks matching state, native duals, tangent or physical axes")
    return saved_state(info["state"],states,n)


def run(a):
    from q151_geometry import Q151Geometry
    p=json.loads(a.parameters.read_text())
    archived,tr,original,_=read_inputs(a.artifact)
    if (p["source_run"]!=46973500651 or p["source_commit"]!=archived["provenance"]["source_commit"]
            or p["source_state_sha256"]!=state_sha(original[0]) or p["source_zip_sha256"]!=digest(a.artifact)
            or p["h_mm"]!=.6 or p["size"]!="H150" or p["alpha_deg"]!=30 or p["harmonic_C_mm"]!=0):
        raise ValueError("source or requested controls differ from the archived case")
    for rel,hs in archived["provenance"]["input_sha256"].items():
        if digest(a.cache/rel)!=hs:
            raise ValueError("geometry checksum differs")
    geom=Q151Geometry.from_cache(a.cache)
    plans=make_plans(geom,archived["G4"]["positive_grid"]["native_quadrature"],p)
    coarse,fine,new=meridians()
    if not np.array_equal(p["destination_nodes_t"],fine) or not np.array_equal(p["new_breaks_t"],new):
        raise ValueError("nonuniform trial-space breaks differ from the request")
    case=SimpleNamespace(coarse=coarse,fine=fine,plans=plans,
          spaces=(("uniform_L48x64",None),("central16_L64x64",fine)),
          source_states={4:original[0]},source_finals={4:archived["G4"]["positive_grid"]},
          source_inputs=archived["provenance"]["input_sha256"],previous={},extra_scripts=(),
          provenance={},source_grid="N48",grid="N96")
    return run_pair(a,p,case)


def run_pair(a,p,case):
    from amplitude_free_spline import FreeShell
    from amplitude_l48_zero_pilot_c813950b import controls
    from resume_amplitude_native_c813950b import offload_compact,trim
    from run_amplitude import save
    coarse,fine,plans=case.coarse,case.fine,case.plans
    install(plans)
    from amplitude_native_polish import polish_many
    from amplitude_readback import readback_many
    from amplitude_stability import section_diagnostics
    a.out.mkdir(parents=True,exist_ok=True);a.states.mkdir(parents=True,exist_ok=True);a.work.mkdir(parents=True,exist_ok=True)
    started=time.monotonic()
    src=Path(__file__).parent
    files=("run_meridian_local16_c813950b.py","amplitude_meridian_common96_c813950b.py",
      "amplitude_meridian_insert_c813950b.py","amplitude_free_spline.py","amplitude_native_polish.py",
      "amplitude_native_tangent.py","amplitude_readback.py","amplitude_stability.py", "amplitude_native_quadrature.py",
      "amplitude_native_reference_c813950b.py","amplitude_l48_direction_c813950b.py","q151_geometry.py")+case.extra_scripts
    if a.local_run_id or a.frozen_commit:
        if (not a.local_run_id or not re.fullmatch(r"[-a-zA-Z0-9_.]{1,100}",a.local_run_id)
                or not re.fullmatch(r"[0-9a-f]{40}",a.frozen_commit or "")):
            raise ValueError("local execution requires its own run ID and immutable source commit")
        numeric,run_id,backend=a.frozen_commit,a.local_run_id,"local"
    else:
        numeric,run_id,backend=os.environ.get("GITHUB_SHA"),os.environ.get("GITHUB_RUN_ID"),"github_actions"
        if not numeric or not run_id:
            raise ValueError("supply --local-run-id and --frozen-commit outside Actions")
    result=dict(numerical_source=numeric,run=run_id,backend=backend,
                parameter_sha256=digest(a.parameters),source_state_sha256=p["source_state_sha256"],
                source_artifact_zip_sha256=p["source_zip_sha256"],source_input_sha256=case.source_inputs,
                script_sha256={s:digest(src/s) for s in files},native_grids=p["expected_grids"],levels=dict(case.previous))
    result.update(case.provenance)
    if result["script_sha256"]["amplitude_free_spline.py"]!=p["expected_free_spline_sha256"]:
        raise ValueError("core trial-space implementation differs from the verified knot-insertion QA")
    previous=dict(case.previous)
    existing=a.out/"meridian_local16.json"
    if existing.exists():
        if not a.resume:
            raise ValueError("existing numerical output requires --resume")
        old=json.loads(existing.read_text())
        for key in ("numerical_source","run","backend","parameter_sha256","source_state_sha256",
                    "source_artifact_zip_sha256","source_input_sha256","script_sha256","native_grids"):
            if old[key]!=result[key]:
                raise ValueError("resume source, controls, code or axes differ: "+key)
        previous=old["levels"]
        result["levels"]=dict(previous)
        result["previous_elapsed_s"]=old.get("previous_elapsed_s",0.)+old["elapsed_s"]
    def stage(label):
        result.update(stage=label,elapsed_s=time.monotonic()-started)
        write(a.out/"meridian_local16.json",result)
        print(json.dumps(dict(stage=label,elapsed_s=result["elapsed_s"])),flush=True)
    stage("verified_G4_G6_common_"+case.grid+"_axes")
    ctrl=dict(kind="fixed",alpha_deg=30.,fraction=0.)
    tol=p["stationarity_tolerance"];sets={}
    first_label,second_label=(item[0] for item in case.spaces)
    for label,nn in case.spaces:
        is_source=label==first_label
        n=len(coarse if is_source else fine)-1
        prev=previous.get(label,{})
        oldrules=prev.get("rules",{})
        number=3*((n-1)*64+6)+28
        sets[label]={}
        for o in (4,6):
            oldrule=oldrules.get("G"+str(o),{})
            xdone=finished_rule(oldrule,o,number,plans[(o,512)],tol,a.states)
            if xdone is not None:
                sets[label][o]=xdone
        if len(sets[label])==2 and prev.get("G4_to_G6",{}).get("all_observations_pass"):
            if not oldrules["G4"]["angular_peak_doubling"]["pass_2pct"]:
                raise ValueError("stored angular peak audit did not pass")
            stage(label+"_reused_completed_rules")
            continue
        work=a.work/label;work.mkdir(exist_ok=True)
        # FreeShell writes a constructor-only data cache. Keep it off the shared
        # geometry volume. Only files in this invocation's fresh directory are removed.
        private=tempfile.TemporaryDirectory(dir=work,prefix="constructor-")
        model_cache=Path(private.name)
        for folder in {Path(k).parts[0] for k in case.source_inputs}:
            (model_cache/folder).symlink_to((a.cache/folder).resolve(),target_is_directory=True)
        m=FreeShell(model_cache,"H150",.6,n,64,quad=4,source_stride=16,family_order=24,frame="polar_caps",
                    gauge_n_angle=1024,control_n_angle=1024,meridian_nodes=nn)
        for cachefile in model_cache.glob("amplitude_geometry_v3_*.npz"):
            cachefile.unlink()
        if m.n!=number:
            raise ValueError("unexpected conditional equilibrium dimension")
        del m.position_basis
        disk=offload_compact(m,work)
        level=result["levels"][label]=dict(coefficients=m.n,basis_signature=m.basis_signature,compact=disk,rules=dict(oldrules))
        initial=case.source_states[4] if is_source else inject(sets[first_label][4],coarse,fine,64,28)
        if not is_source:
            obs=audit_injection(sets[first_label][4],initial,m,plans[(4,512)],coarse,fine)
            level["injection"]=dict(obs,source_state_sha256=state_sha(sets[first_label][4]),
                                        injected=save(a.states,"Central16_exact_injection",initial))
            oldin=prev.get("injection",{})
            if 4 in sets[label]:
                if (oldin.get("source_state_sha256")!=state_sha(sets[first_label][4]) or
                        oldin.get("injected",{}).get("sha256")!=state_sha(initial) or
                        max(map(abs,oldin["energy_change_on_common_G4_J"].values()))>1e-10):
                    raise ValueError("completed refined G4 lacks its original source-to-injected energy check")
                level["injection"].update(energy_change_on_common_G4_J=oldin["energy_change_on_common_G4_J"],
                                          controls=oldin["controls"])
            if not obs["passed"]:
                stage("six_jet_injection_unresolved")
                raise ArithmeticError("inserted six-jet field differs")
        for order in (4,6):
            if order in sets[label]:
                continue
            plan=plans[(order,512)];cfg={k:v for k,v in plan.config.items() if k not in ("radial_order","peak_angular_rule")}
            if is_source and order in case.source_states:
                x=case.source_states[order]
            else:
                x=initial if order==4 else sets[label][4]
            if np.max(np.abs(m.constraints@x-m.target(30.,0.)))>1e-8 or not m.polar_frame_record(x)["frame_proper"]:
                raise ValueError("warm state violates proper frame or harmonic controls")
            ref=Reference(m,plan,cfg,a.cache)
            opts=dict(cache=a.cache,order=order,n_angle=64*order,quadrature_config=cfg,tolerance=tol)
            rr,gg=readback_many(m,[x],controls=[ctrl],return_gradients=True,peak_search=False,**opts)
            first=rr[0];raw=ref.audit(m,x,gg[0],first)
            info=level["rules"]["G"+str(order)]=dict(initial_state_sha256=state_sha(x),
                 initial={k:first[k] for k in ("U_J","Um_J","Ub_J","dU_dqx_N","dU_dqy_N","projected_gradient_dual_norm")},
                 initial_true_reference=raw,original_reference=ref.receipt,chunks=[])
            if is_source and order in case.source_finals:
                src_final=case.source_finals[order]
                info[case.source_grid+"_to_"+case.grid+"_initial_energy_change_J"]={k:first[k]-src_final[k] for k in ("U_J","Um_J","Ub_J")}
            if not is_source and order==4:
                old=result["levels"][first_label]["rules"]["G4"]["final"]
                dif={k:first[k]-old[k] for k in ("U_J","Um_J","Ub_J")}
                level["injection"]["energy_change_on_common_G4_J"]=dif
                level["injection"]["controls"]=controls(m,x)
                if max(map(abs,dif.values()))>1e-10:
                    raise ArithmeticError("same-field energy did not replay after insertion")
            prior=oldrules.get("G"+str(order),{})
            oldchunks=prior.get("chunks",[])
            if oldchunks:
                if prior["initial_state_sha256"]!=info["initial_state_sha256"]:
                    raise ValueError("local resume would switch to another numerical branch")
                x=saved_state(oldchunks[-1]["state"],a.states,m.n)
                if (np.max(np.abs(m.constraints@x-m.target(30.,0.)))>1e-8 or not m.polar_frame_record(x)["frame_proper"]):
                    raise ValueError("saved local chunk lost its controls or proper frame")
                info["chunks"]=list(oldchunks)
                info["resumed_from_state_sha256"]=state_sha(x)
            stage(label+"_G"+str(order)+"_initial_duals")
            # If G6 fails the same-field dual, continue from the G4 equilibrium
            # on its own original G6 energy, gradient and Hessian.
            for j in range(len(oldchunks),len(oldchunks)+4):
                xs,rs,aa,hh=polish_many(m,[x],[ctrl],max_steps=4,stability=True,return_tangents=True,
                       native_newton_after=2,final_peak_search=False,fixed_native_metric=ref,**opts)
                y=xs[0];au=aa[0];H=hh[0];native=rs[0]
                field=save(a.states,label+"_G%d_%02d"%(order,j),y)
                item=dict(state=field,U_J=native["U_J"],compact_dual=native["projected_gradient_dual_norm"],
                          original_reference=native["native_reference_audit"],history=au["history"],
                          stationarity_pass=au["native_stationarity_pass"])
                info["chunks"].append(item)
                immobile=np.array_equal(y,x)
                x=y
                stage(label+"_G"+str(order)+"_native_chunk")
                if au["native_stationarity_pass"]:
                    break
                if immobile or time.monotonic()-started>60*p["time_budget_minutes"]:
                    raise ArithmeticError("checkpoint saved before unconditional stationary acceptance")
            if H is None or not au["native_stationarity_pass"]:
                raise ArithmeticError("stationarity or original tangent unresolved")
            diag=section_diagnostics(H,m.G,m.A,30.,m.reference_hessian,spectrum=False)
            ine=diag["section_inertia"]
            if not (ine["full_inertia_checked"] and ine["positive"]==m.n-8 and ine["negative"]==ine["near_zero"]==0):
                raise ArithmeticError("conditional original tangent has nonpositive or unresolved directions")
            rp,gp=readback_many(m,[x],controls=[ctrl],return_gradients=True,peak_search=True,**opts)
            final=rp[0];audit=ref.audit(m,x,gp[0],final)
            obs=controls(m,x);frame=m.polar_frame_record(x)
            if (max(final["projected_gradient_dual_norm"],audit["dual"])>tol or final["min_area_ratio"]<=0
                    or not frame["frame_proper"] or frame["rigid_orbit_rank"]!=6 or not final["native_peak_search_performed"]
                    or max(map(abs,obs["rigid_gauge_mm"]+obs["q_xy_mm"]))>1e-8
                    or final["native_quadrature_identity"]!=plan.metadata()["integration_sha256"]
                    or final["native_peak_grid_identity"]!=plan.metadata()["peak_rule_sha256"]):
                raise ArithmeticError("final proper frame, duals, axes or peak search failed")
            info.update(state=field,final=final,native_dual=audit,inertia=ine,controls=obs,frame=frame,
                        original_Hessian_sha256=sparse_sha(H),q_hessian_N_per_mm=diag["d2U_dq2_N_per_mm"])
            sets[label][order]=x
            if order==4:
                change=peak_double(m,x,final,plans[(4,1024)])
                info["angular_peak_doubling"]=dict(values=change,pass_2pct=all(v["relative"]<=.02 for v in change.values()))
            del H,hh,ref
            trim()
            stage(label+"_G"+str(order)+"_stationary")
        lev=level["rules"]
        level["G4_to_G6"]=compare(lev["G4"]["final"],lev["G6"]["final"],p["U_relative_gate"],p["other_relative_gate"])
        if not level["G4_to_G6"]["all_observations_pass"] or not lev["G4"]["angular_peak_doubling"]["pass_2pct"]:
            stage(label+"_quadrature_observations_unresolved")
            raise ArithmeticError("common-rule equilibrium outputs did not pass angular or integration refinement")
        stage(label+"_both_rules_audited")
        del m
        trim()
        (work/disk["stored_as"]).unlink(missing_ok=True)
        private.cleanup()
    first,last=(result["levels"][k] for k in (first_label,second_label))
    result["adjacent_spatial_observations"]={"G"+str(o):compare(first["rules"]["G"+str(o)]["final"],
                       last["rules"]["G"+str(o)]["final"],p["U_relative_gate"],p["other_relative_gate"]) for o in (4,6)}
    result["scope"]="One conditioned H150/.6 zero-amplitude field on two adjacent radial trial spaces, independently checked at G4 and G6."
    stage("completed_adjacent_local_meridian_observations")


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("parameters","artifact","cache","out","states","work"):
        ap.add_argument("--"+name,required=True,type=Path)
    ap.add_argument("--local-run-id")
    ap.add_argument("--frozen-commit")
    ap.add_argument("--resume",action="store_true")
    run(ap.parse_args())
