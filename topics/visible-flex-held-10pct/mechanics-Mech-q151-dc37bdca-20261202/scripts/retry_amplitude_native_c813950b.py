"""Correct a saved, failed original-span equilibrium in a separate output folder.

Each accepted parent is hash-checked only. A completed part can be copied to
another machine together with the manifest and its states and then resumed.
"""
import argparse
import copy
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess

import numpy as np

from amplitude_free_spline import FreeShell
from amplitude_native_quadrature import NativeQuadrature
from run_amplitude import finalize, sha, write

ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT/"parameters"/"amplitude_native_retry_sources_c813950b.json"
OPTIONAL_OLD = {"scripts/q151_ritz.py", "scripts/phase_mechanics.py"}


def read(path):
    return json.loads(path.read_text())


def checked_file(directory, entry):
    name = entry["file"]
    if Path(name).name != name:
        raise ValueError("Expected a single state basename")
    path = directory/name
    if not path.is_file() or sha(path) != entry["sha256"]:
        raise ValueError("State missing or its SHA-256 differs: "+str(path))
    return path


def active_sources(policy, checkout, commit):
    import re
    if not re.fullmatch("[a-f0-9]{40}", commit):
        raise ValueError("Supply the full numerical source commit")
    known = policy["active_numerical_sha256"]
    hashes = {name:sha(ROOT/name) for name in known}
    if hashes != known:
        raise ValueError("Numerical sources do not match the explicit retry recipe")
    hashes["scripts/"+Path(__file__).name] = sha(Path(__file__))
    hashes["parameters/"+POLICY.name] = sha(POLICY)
    for name, expected in hashes.items():
        relative = ROOT.parent.name+"/"+ROOT.name+"/"+name
        blob = subprocess.check_output(["git","-C",str(checkout),"show",
                                        commit+":topics/"+relative])
        if hashlib.sha256(blob).hexdigest() != expected:
            raise ValueError("Active checkout and claimed commit differ: "+name)
    return hashes


def old_sources(doc, policy, parameters):
    recipe, = [r for r in policy["old_recipes"].values()
               if r["effective_source_commit"] == doc["source_commit"]]
    old = dict(policy["active_numerical_sha256"], **recipe["source_overrides"])
    reported = dict(doc["script_sha256"])
    if "seed_commit" in recipe:
        launcher = "scripts/resume_amplitude_native_c813950b.py"
        if (doc.get("compact_seed_source_commit") != recipe["seed_commit"] or
                reported.pop(launcher, None) != recipe["old_launcher_sha256"]):
            raise ValueError("Invalid original S32 composite provenance")
        seed = dict(doc["compact_seed_script_sha256"])
        seed_core = policy["old_recipes"]["formal_72"]["source_overrides"]["scripts/amplitude_free_spline.py"]
        if seed != dict(reported, **{"scripts/amplitude_free_spline.py":seed_core}):
            raise ValueError("S32 seed and previously permitted constructor bridge disagree")
        use = doc.get("native_execution_source", {})
        if (use.get("effective_file_sha256") != doc["script_sha256"] or
                use.get("unchanged_dependencies_source_commit") != recipe["seed_commit"] or
                use.get("constructor_lifetime_patch") is not True):
            raise ValueError("Missing S32 effective execution manifest")
    if reported != {name:v for name,v in old.items() if name not in OPTIONAL_OLD}:
        raise ValueError("Old numerical hashes differ from the allowed source combination")
    if (doc["parameter_sha256"] != {recipe["parameter_file"]:recipe["parameter_sha256"]} or
            sha(parameters) != recipe["parameter_sha256"]):
        raise ValueError("The frozen parent parameter file is required")
    reference, cfg, mesh = read(parameters), doc["parameters"], doc["mesh"]
    if any(cfg.get(k) != reference.get(k) for k in set(cfg)|set(reference)
           if k not in ("alpha_deg","angle_step_deg")):
        raise ValueError("Parent numerical parameters differ from the frozen file")
    cases = [c for c in reference["cases"] if c["id"] == doc["case_id"]]
    if (len(cases) != 1 or cases[0]["size"] != doc["size"] or cases[0]["h_mm"] != doc["h_mm"]
            or mesh not in reference["levels"] or mesh["name"] != doc["level"]
            or mesh["frame"] != "polar_caps" or mesh["family_order"] != 24
            or mesh["gauge_n_angle"] != 1024 or mesh["control_n_angle"] != 1024
            or cfg.get("native_quadrature") != policy["formal_grid"]
            or cfg.get("stationarity_tolerance") != policy["formal_tolerance"]
            or not cfg.get("native_polish") or not cfg.get("check_stability")
            or doc["input_sha256"] != policy["input_sha256"]):
        raise ValueError("Parent physical model or acceptance rule differs")
    return old


def inspect_row(row, states, branch, cfg):
    rb, audit, entry = row["native_readback"], row["native_polish"], row["state"]
    checked_file(states,entry)
    if rb.get("state_sha256") != entry["sha256"] or audit.get("state_sha256") != entry["sha256"]:
        raise ValueError("The input NPY, readback and correction do not name the same field")
    ctrl = audit["controls"]
    kind = "fixed" if branch == "fixed" else "orientation"
    if (ctrl["kind"] != kind or ctrl["alpha_deg"] != row["alpha_deg"]
            or rb["control_kind"] != kind or rb["control_alpha_deg"] != ctrl["alpha_deg"]
            or (kind == "fixed" and (ctrl["fraction"] != row["fraction"] or
                abs(rb["control_C_mm"]-row["fraction"]*row["C0_mm"]) > 1e-9))
            or (kind == "orientation" and ctrl["active_zero"] != row["active_zero"])
            or abs(rb["control_S_mm"]) > 1e-9 or not rb.get("native_peak_search_performed")
            or not rb.get("native_peak_grid_identity") or not rb.get("native_quadrature_identity")
            or rb["native_quadrature"]["rule"] != dict(cfg["native_quadrature"],
                radial_order=cfg["readback_gauss"],peak_angular_rule="uniform")):
        raise ValueError("Control, common quadrature, or peak rule differs at saved field")
    tol = cfg["stationarity_tolerance"]
    dual = rb["projected_gradient_dual_norm"] if kind=="fixed" else rb["orientation_kkt_dual_residual"]
    stationary = (audit["native_stationarity_pass"] and dual <= tol and
                  (kind=="fixed" or rb.get("orientation_kkt_pass") is True))
    inertia = audit.get("critical_tangent_inertia") or {}
    tangent = (audit.get("hessian_quadrature_identity") == rb["native_quadrature_identity"]
               and inertia.get("negative") == 0 and inertia.get("near_zero") == 0
               and audit.get("stable_computed_tangent") is True)
    proper = (row["frame_proper"] and row["rigid_orbit_rank"] == 6 and
              row["constraint_inf"] <= 1e-9 and rb["min_area_ratio"] > 1e-8)
    if not proper:
        raise ValueError("Saved field lies outside the regular, correctly oriented gauge slice")
    if (stationary and audit.get("hessian_quadrature_identity") == rb["native_quadrature_identity"]
            and inertia and (inertia["negative"] or inertia["near_zero"])):
        return "stationary_nonpositive_tangent"
    if stationary and tangent and row.get("converged") is True:
        return "accepted"
    return "requires_native_correction"


def make_model(doc, cache):
    mesh = doc["mesh"]
    keys = ("quad","source_stride","split_source","radial_refine","family_order",
            "frame","gauge_n_angle","control_n_angle")
    return FreeShell(cache,doc["size"],doc["h_mm"],mesh["n_meridian"],mesh["n_angular"],
                     **{k:mesh[k] for k in keys if k in mesh})


def run(args):
    if args.max_steps < 1 or args.native_newton_after < 1 or args.max_parts < 1:
        raise ValueError("Positive retry limits are required")
    source_states, out = args.states.resolve(), args.out.resolve()
    # Keep the entire original artifact read-only, including its receipt directory.
    if out == source_states or source_states in out.parents or out in source_states.parents or (
            out == args.receipt.resolve().parent or args.receipt.resolve().parent in out.parents):
        raise ValueError("Select a new output directory outside the original artifact")
    policy, doc = read(POLICY), read(args.receipt)
    if doc.get("status") != "complete_original_span_correction_and_inertia" or doc["branch"] not in (
            "fixed","forward","reverse"):
        raise ValueError("A completed original-span receipt with persisted native coefficients is required")
    source_before = old_sources(doc,policy,args.parameters)
    source_after = active_sources(policy,args.source_checkout,args.active_source)
    for name, expected in policy["input_sha256"].items():
        if sha(args.cache/name) != expected:
            raise ValueError("Source geometry hash mismatch: "+name)
    cfg = dict(doc["parameters"], native_polish_max_steps=max(args.max_steps,doc["parameters"]["native_polish_max_steps"]),
               native_newton_after=args.native_newton_after)
    change = {n:{"old":v,"new":source_after[n]} for n,v in source_before.items()}
    manifest = dict(parent_receipt=args.receipt.name,parent_receipt_sha256=sha(args.receipt),
                    parent_source=doc["source_commit"],parent_recorded_source_sha256=doc["script_sha256"],
                    active_source=args.active_source,active_sha256=source_after,source_comparison=change,
                    input_sha256=doc["input_sha256"],parameter_sha256=doc["parameter_sha256"],
                    effective_parameters=cfg,branch=doc["branch"],mesh=doc["mesh"])
    parent_rows = doc["records"]
    status = [inspect_row(r,source_states,doc["branch"],doc["parameters"]) for r in parent_rows]
    if args.check_only:
        print(json.dumps({"checked":len(status),"by_row":status,"parent_receipt_sha256":sha(args.receipt)}))
        return
    out.mkdir(exist_ok=True,parents=True)
    with (out/"retry.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        manifest_file = out/"manifest.json"
        if manifest_file.exists() and read(manifest_file) != manifest:
            raise ValueError("Retry manifest differs. Select a separate directory.")
        write(manifest_file,manifest)
        model = None
        summary = dict(parent_receipt_sha256=sha(args.receipt),native_retry_source=args.active_source,
                       manifest_sha256=sha(manifest_file),items=[])
        count = 0
        for i,(r,prior_status) in enumerate(zip(parent_rows,status)):
            prev = r["state"]
            item = dict(index=i,alpha_deg=r["alpha_deg"],fraction=r["fraction"],
                        parent_state=prev,prior_status=prior_status)
            summary["items"].append(item)
            if prior_status in ("accepted","stationary_nonpositive_tangent"):
                # Newton started exactly on a saddle cannot supply a new local minimum.
                item["outcome"] = ("reused_accepted_parent" if prior_status=="accepted"
                                   else "requires_branch_escape_or_null_mode_resolution")
                continue
            part = out/f"part-{i:04d}-{prev['sha256'][:16]}"
            final = part/"receipt.json"
            if final.exists():
                pd = read(final)
                if (pd.get("retry_manifest_sha256") != summary["manifest_sha256"] or
                        pd.get("retry_parent_state") != prev):
                    raise ValueError("Stored retry result has a different parent")
                result, = pd["records"]
                checked_file(part/"states",result["solver_state_before_native_polish"])
                if result["solver_state_before_native_polish"]["sha256"] != prev["sha256"]:
                    raise ValueError("The retry's preserved initial coefficients differ")
                item.update(outcome=inspect_row(result,part/"states",doc["branch"],cfg),
                            result_receipt=str(final.relative_to(out)),result_receipt_sha256=sha(final),
                            result_state=result["state"])
                continue
            if count >= args.max_parts:
                item["outcome"] = "pending"
                continue
            if model is None:
                model = make_model(doc,args.cache)
                plan = NativeQuadrature(model.geometry,cfg["readback_gauss"],cfg["readback_n_angle"],
                                        cfg["native_quadrature"]).metadata()
            rb = r["native_readback"]
            if (r["basis_signature"] != model.basis_signature or r["control_signature"] != model.control_signature
                    or plan["integration_sha256"] != rb["native_quadrature_identity"]
                    or plan["peak_rule_sha256"] != rb["native_peak_grid_identity"]):
                raise ValueError("Restored model, control, or quadrature axes differ")
            x = np.load(checked_file(source_states,prev),allow_pickle=False)
            if x.shape != (model.n,) or len(x) != prev["coefficients"] or not np.isfinite(x).all():
                raise ValueError("Invalid native coefficient array")
            part.mkdir(exist_ok=True)
            seed = copy.deepcopy(r)
            seed["original_compact_state"] = seed.get("solver_state_before_native_polish")
            temp = part/"pending.json"
            staged = dict(doc, records=[seed], source_commit=args.active_source, script_sha256=source_after,
                          run_id=os.environ.get("GITHUB_RUN_ID","local-retry"),parameters=cfg,
                          retry_parent_state=prev,retry_parent_receipt_sha256=sha(args.receipt),
                          retry_manifest_sha256=summary["manifest_sha256"],
                          retry_parent_run_id=doc["run_id"], retry_parent_source=doc["source_commit"])
            # Remove the parent's composite execution designation from new top-level custody.
            for key in ("native_part_sources","native_execution_source","native_resume_launcher_sha256"):
                staged.pop(key,None)
            write(temp,staged)
            case = {"id":doc["case_id"],"size":doc["size"],"h_mm":doc["h_mm"]}
            finalize(model,[x],[dict(r["native_polish"]["controls"])],[(temp,[0])],case,
                     doc["mesh"],cfg,part,part/"states",args.cache,"retry")
            result, = read(temp)["records"]
            backup = result["solver_state_before_native_polish"]
            if backup["sha256"] != prev["sha256"]:
                raise ValueError("Original native initial field changed during staging")
            checked_file(part/"states",backup)
            outcome = inspect_row(result,part/"states",doc["branch"],cfg)
            os.replace(temp,final)
            item.update(outcome=outcome,result_receipt=str(final.relative_to(out)),
                        result_receipt_sha256=sha(final),result_state=result["state"])
            count += 1
            write(out/"progress.json",summary)
            print(json.dumps({"index":i,"outcome":outcome,"state":result["state"]}),flush=True)
        write(out/"progress.json",summary)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ("receipt","states","parameters","cache","out","source-checkout"):
        p.add_argument("--"+k,required=True,type=Path)
    p.add_argument("--active-source",required=True)
    p.add_argument("--native-newton-after",type=int,default=2)
    p.add_argument("--max-steps",type=int,default=12)
    p.add_argument("--max-parts",type=int,default=100000)
    p.add_argument("--check-only",action="store_true")
    run(p.parse_args())


if __name__=="__main__":
    main()
