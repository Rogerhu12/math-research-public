"""Recover an actual full-amplitude branch and refine a conditional radial fold."""
import argparse
import json
import os
import shutil
import time

import numpy as np
from pathlib import Path
from types import SimpleNamespace

from amplitude_critical_c813950b import ROOT, digest, dump, mesh_key, refine
from amplitude_free_spline import FreeShell
from amplitude_orientation import check_fixed_minimum
from run_amplitude import provenance, save


class ChunkComplete(Exception):
    """Soft time budget reached after a verified field was saved."""

def run(a):
    started=time.monotonic()
    launch=json.loads(a.request.read_text())
    production_path=ROOT/"parameters"/launch["production_parameters"]
    production=json.loads(production_path.read_text())
    cfg_path=ROOT/"parameters"/launch["corrector_parameters"]
    cfg=json.loads(cfg_path.read_text())
    level=next(v for v in production["levels"] if v["name"]==a.level and v["name"] in launch["levels"])
    spec=next(v for v in launch["seeds"] if v["alpha_deg"]==a.alpha)
    ext=ROOT/launch["external_receipt_template"].format(alpha=a.alpha)
    other=json.loads(ext.read_text())
    if (other.get("schema")!="q151-local-radial-fold-v1" or not other.get("bracket_verified")
            or other["angle_deg"]!=a.alpha or other["scale_case"]!=launch["size"]
            or not other.get("script_sha256") or not other.get("input_sha256")):
        raise ValueError("external candidate metadata does not identify the requested case")
    h=float(other["fold"]["h_mm"])
    fraction=float(other["fold"]["C_over_C0"])
    lo,hi=spec["h_bracket_mm"]
    flo,fhi=spec["C_fraction_bracket"]
    if not (0<lo<h<hi and 0<flo<fraction<fhi<1):
        raise ValueError("external candidate outside requested seed window")
    case=launch["size"]
    args=dict(frame=level["frame"],gauge_n_angle=level["gauge_n_angle"],
              control_n_angle=level["control_n_angle"],family_order=level["family_order"])
    if args["frame"]!="polar_caps" or args["gauge_n_angle"]!=1024 or args["control_n_angle"]!=1024:
        raise ValueError("the documented production body frame and harmonic sampling are required")
    model=FreeShell(a.cache,case,h,level["n_meridian"],level["n_angular"],quad=level["quad"],
                    source_stride=level["source_stride"],radial_refine=level.get("radial_refine",1),**args)
    model.use_tangent_predictor=production.get("use_tangent_predictor",False)
    prov=provenance(production_path,a.cache)
    for filename in (Path(__file__).name,"amplitude_critical_c813950b.py","amplitude_fold_jacobian_c813950b.py"):
        prov["script_sha256"]["scripts/"+filename]=digest(Path(__file__).with_name(filename))
    prov["parameter_sha256"][a.request.name]=digest(a.request)
    prov["parameter_sha256"][cfg_path.name]=digest(cfg_path)
    seedfile=a.out/"seed_from_A.json"
    mesh_name=level["name"]
    details={k:production[k] for k in ("native_quadrature","stationarity_tolerance","maxiter",
             "readback_gauss","readback_n_angle","max_negative_escapes","check_stability")}
    doc=dict(**prov,mesh=level,level=mesh_name,level_order=level["order"],branch="fixed",
             continuation_direction="from_A",size=case,h_mm=h,parameters=details,records=[],
             external_initial_values=dict(file=str(ext.relative_to(ROOT)),sha256=digest(ext),source=other["source_revision"]),
             scope="Compact equilibria followed from full amplitude; initialization for independent original-span correction.")
    completed=[]
    if a.resume and (a.resume/"output"/"seed_from_A.json").is_file():
        prior=json.loads((a.resume/"output"/"seed_from_A.json").read_text())
        identities=("input_sha256","parameter_sha256","mesh","level","size","h_mm","external_initial_values")
        if any(prior[k]!=doc[k] for k in identities):
            raise ValueError("resume source, parameters, input geometry or observation rule differs")
        changed={k:{"prior":prior["script_sha256"].get(k),"current":v} for k,v in prov["script_sha256"].items()
                 if prior["script_sha256"].get(k)!=v}
        permitted={"scripts/"+s for s in ("amplitude_native_polish.py","amplitude_stability.py",
                   "amplitude_critical_c813950b.py","amplitude_fold_jacobian_c813950b.py",Path(__file__).name)}
        # This exact audited change releases temporaries sooner in FreeShell.__init__.
        # Keep the rule directional and still re-evaluate every resulting native field.
        core="scripts/amplitude_free_spline.py"
        audited_memory_update={"prior":"5b5b5ca5dc994cbb47e3a042de81d3db507d38a74fd038ad6e1a1f146ce810f0",
                               "current":"823290e69da04d85319f8d027939eb4cfb7d656f30a33b44837a61e65b825e89"}
        if changed.get(core)==audited_memory_update:
            permitted.add(core)
        # The only change in this exact revision of the batch driver is its
        # finalize() routine. Fold continuation imports provenance() and
        # save(), whose definitions and dependencies are byte-identical.
        driver="scripts/run_amplitude.py"
        audited_unrelated_finalize={"prior":"f755bb878b0c3fe73380d607ac1e59be7120f9240a9ac3468bfbc541e6fc69b6",
                                    "current":"179c8a4c02275576c44d4356d301d581d7138babb0e6b987f4fd5cec00962506"}
        if changed.get(driver)==audited_unrelated_finalize:
            permitted.add(driver)
        if set(changed)-permitted or set(prior["script_sha256"])-set(prov["script_sha256"]):
            raise ValueError("resume material, geometry, quadrature or trial-space source differs")
        if any(float(r["alpha_deg"])!=a.alpha for r in prior["records"]):
            raise ValueError("resume azimuth differs")
        a.states.mkdir(parents=True,exist_ok=True)
        def recover(info):
            if Path(info["file"]).name!=info["file"]:
                raise ValueError("resume coefficient must be an artifact basename")
            p=a.resume/"states"/info["file"]
            if not p.is_file() or digest(p)!=info["sha256"]:
                raise ValueError("resume field checksum failed: "+info["file"])
            path=a.states/info["file"]
            shutil.copyfile(p,path)
            return np.load(path,allow_pickle=False)
        prior_records=prior["records"]
        for r in prior_records:
            recover(r["state"])
        sect=a.resume/"output"/"sections.json"
        if sect.is_file():
            old=json.loads(sect.read_text())
            if (old["mesh"]!=level or old["alpha_deg"]!=a.alpha or old["native_quadrature"]!=production["native_quadrature"]
                  or old["control_signature"]!=model.control_signature or old["seed_sha256"]!=digest(a.resume/"output"/"seed_from_A.json")):
                raise ValueError("resume section bundle does not match its physical seed")
            from amplitude_native_quadrature import NativeQuadrature
            current_grid=NativeQuadrature(model.geometry,production["readback_gauss"],production["readback_n_angle"],
                                          production["native_quadrature"]).metadata()["integration_sha256"]
            for r in old["sections"]:
                recover(r["state"])
                item=dict(r)
                item["requires_current_native_recheck"]=bool(changed or r.get("requires_current_native_recheck") or
                    r.get("native_quadrature_identity")!=current_grid or r.get("native_tangent_quadrature_identity")!=current_grid or
                    r.get("native_tangent_state_sha256")!=r["state"]["sha256"] or not r.get("native_tangent_sha256") or
                    not r["section_inertia"].get("full_inertia_checked"))
                completed.append(item)
        doc["resumed_from"]=dict(run=prior["run_id"],source=prior["source_commit"],
                     seed_sha256=digest(a.resume/"output"/"seed_from_A.json"),verified_section_count=len(completed),
                     changed_performance_scripts=changed,
                     physics_recheck="original-span gradient, tangent and Schur for states from a different algorithm revision")
    else:
        prior_records=[]
    x=None
    for j,f in enumerate((1.,.5*(1.+fraction),fraction)):
        if j<len(prior_records) and abs(prior_records[j]["fraction"]-f)<1e-12 and prior_records[j].get("stable_fixed_C"):
            rec=dict(prior_records[j])
            x=np.load(a.states/rec["state"]["file"],allow_pickle=False)
        else:
            x,rec=model.solve(a.alpha,f,initial=x,maxiter=production["maxiter"],
                              tolerance=production["stationarity_tolerance"])
            if rec.get("converged"):
                x,rec=check_fixed_minimum(model,x,a.alpha,f,tolerance=production["stationarity_tolerance"],
                                          max_escapes=production["max_negative_escapes"])
            rec["state"]=save(a.states,"seed_%d"%j,x)
        doc["records"].append(rec)
        dump(seedfile,doc)
        print(json.dumps(dict(stage="from_full_seed",fraction=f,force=rec["dU_dC_N"],
                              residual=rec["projected_gradient_dual_norm"])),flush=True)
        if not rec.get("converged") or not rec.get("stable_fixed_C") or not rec.get("frame_proper"):
            raise RuntimeError("selected full-amplitude branch lost compact equilibrium or section stability at seed")
        model.remember_fixed_minimum(x)
    def write_sections():
        dump(a.out/"sections.json",dict(source=prov["source_commit"],run=prov["run_id"],
             alpha_deg=a.alpha,size=case,mesh=level,seed_sha256=digest(seedfile),
             control_signature=model.control_signature,native_quadrature=production["native_quadrature"],
             scope="Intermediate native fixed-C equilibria and their native Schur curvatures",sections=completed))
    if completed:
        write_sections()
    def lookup(c,h,stage,m):
        matches=[r for r in reversed(completed) if r.get("continuation_stage","radial_corrector")==stage and r.get("attempt",0)==attempt
                 and abs(r["C_mm"]-c)<=2e-13*m.C0 and abs(r["h_mm"]-h)<=2e-14*max(1,h)]
        if not matches:
            return None
        r=matches[0]
        if not (r["native_stationarity_pass"] and r["projected_residual"]<=cfg["stationarity_tolerance"]
                and r["section_inertia"]["negative"]==r["section_inertia"]["near_zero"]==0
                and r["energy_and_tangent"]=="original_span"):
            raise ValueError("resume record lacks a stable, stationary native section")
        if (not r.get("requires_current_native_recheck") and
                (not r["section_inertia"].get("full_inertia_checked") or
                 r["section_inertia"].get("positive")!=m.n-m.constraints.shape[0] or
                 r.get("native_tangent_state_sha256")!=r["state"]["sha256"] or
                 not r.get("native_tangent_sha256") or not r.get("native_quadrature_identity") or
                 r.get("native_tangent_quadrature_identity")!=r["native_quadrature_identity"])):
            raise ValueError("reusing a native section requires a same-state full tangent on its positive grid")
        info=r["state"]
        path=a.states/info["file"]
        if digest(path)!=info["sha256"]:
            raise ValueError("resume section checksum changed")
        v=np.load(path,allow_pickle=False)
        if v.shape!=(m.n,) or np.max(np.abs(m.constraints@v-m.target(a.alpha,c/m.C0)))>1e-8:
            raise ValueError("resume field has a different gauge or amplitude")
        rec={k:val for k,val in r.items() if k not in ("state","attempt","requires_current_native_recheck")}
        if r.get("requires_current_native_recheck"):
            rec.update(revalidate_native=True,archive_state=info)
        return v,rec
    def save_probe(v,rec,p):
        n=len(completed)
        item=dict(rec,attempt=attempt,state=save(a.states,"section_%03d"%n,v))
        completed.append(item)
        write_sections()
        print(json.dumps(dict(stage="native_section",index=n,h=rec["h_mm"],C=rec["C_mm"],
                              force=rec["force_N"],K=rec["k_N_per_mm"])),flush=True)
        if a.minutes and time.monotonic()-started>=60*a.minutes:
            raise ChunkComplete("native section and coefficient checksum preserved before runner time limit")
    param=SimpleNamespace(receipts=[seedfile],parameters=cfg_path,out=a.out/"event.json",cache=a.cache,
                 states=a.states,alpha=a.alpha,size=case,mesh=mesh_key(level),direction="from_A",
                 h_bracket=[lo,hi],C_bracket=[model.C0*flo,model.C0*fhi],external_candidate=ext,
                 frame=level["frame"],native=True,native_jacobian=getattr(a,"native_jacobian",False),prepared_seed_model=model,section_finished=save_probe,resume_section=lookup,verify_full_connection=True)
    windows=[]
    for attempt in range(3):
        result=refine(param,cfg)
        windows.append(dict(h_bracket_mm=list(param.h_bracket),C_bracket_mm=list(param.C_bracket),
                       status=result["status"],h_mm=result.get("h_mm"),C_mm=result.get("C_mm")))
        dump(a.out/("event_window_%d.json"%attempt),result)
        if result["status"]!="no_verified_interior_radial_fold" or "h_mm" not in result:
            break
        h0,h1=param.h_bracket
        c0,c1=param.C_bracket
        ch,hv=result["C_mm"],result["h_mm"]
        eh=.02*(h1-h0)
        ec=.02*(c1-c0)
        edges=[hv<h0+eh,hv>h1-eh,ch<c0+ec,ch>c1-ec]
        if not any(edges):
            break
        param.h_bracket=[h0/3 if edges[0] else h0,h1*1.8 if edges[1] else h1]
        param.C_bracket=[max(.20*model.C0,c0-.12*model.C0) if edges[2] else c0,
                        min(.999*model.C0,c1+.10*model.C0) if edges[3] else c1]
        param.restart_ch=(ch,hv)
    result["attempted_windows"]=windows
    result["launch_provenance"]=dict(launch_sha256=digest(a.request),runner_sha256=digest(__file__),
          production_parameter_sha256=digest(production_path),run=prov["run_id"],source=prov["source_commit"])
    dump(param.out,result)
    print(json.dumps({k:result.get(k) for k in ("alpha_deg","status","h_mm","C_mm","reason")}),flush=True)
    return result["status"]=="mesh_local_radial_fold"


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,default=ROOT/"parameters"/"amplitude_fold_launch_c813950b.json")
    parser.add_argument("--cache",type=Path,required=True)
    parser.add_argument("--states",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--resume",type=Path,help="previous Actions artifact directory containing output/ and states/")
    parser.add_argument("--native-jacobian",action="store_true",help="use streaming native third variations in the outer fold corrector")
    parser.add_argument("--minutes",type=float,default=0.,help="preserve a restartable stage after this wall time")
    parser.add_argument("--alpha",type=int,choices=(30,45,60,90),required=True)
    parser.add_argument("--level",required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    try:
        success=run(args)
    except ChunkComplete as exc:
        dump(args.out/"paused.json",dict(stage="restart_required",reason=str(exc),
             source=os.getenv("GITHUB_SHA"),run=os.getenv("GITHUB_RUN_ID")))
        raise SystemExit(0)
    except Exception as exc:
        dump(args.out/"failure.json",dict(stage="physical_fold",reason=repr(exc),
             source=os.getenv("GITHUB_SHA"),run=os.getenv("GITHUB_RUN_ID")))
        raise
    raise SystemExit(0 if success else 3)
