#!/usr/bin/env python3
"""Compare two complete slow36 R119-B initial fields in the original native equations."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.integrate import _bvp
from geometry_f9f458c8_apply_cartesian_ramp import make_candidate
from resume_f9f458c8_newton import make_model


def save(path, record):
    path.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n")


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def residual_cells(model, x, y, p, count):
    """Evaluate original Hermite, midpoint and two off-midpoint samples for every cell."""
    rows = []
    def block(first, last):
        t = x[first:last + 1]
        h = np.diff(t)
        state = y[:, first:last + 1]
        try:
            if np.any(h <= 0):
                raise ValueError("Nonpositive mesh interval")
            coll, _, f, fmid = _bvp.collocation_fun(model.fun, state, p, t, h)
            cubic = _bvp.create_spline(state, f, t, h)
            rms = _bvp.estimate_rms_residuals(model.fun, cubic, t, h, p, 1.5*coll/h, fmid)
            if not np.all(np.isfinite(rms)) or not np.all(np.isfinite(coll)):
                raise FloatingPointError("Nonfinite native residual")
        except (ArithmeticError, ValueError) as exc:
            if last - first == 1:
                rows.append(dict(cell=first, error=repr(exc)))
                return
            # A failed four-cell native call leaves each individual component
            # unresolved. Evaluate them separately to retain the true bad cells.
            for k in range(first, last):
                block(k, k+1)
            return
        peak = np.max(np.abs(coll), axis=0)
        rows.extend(dict(cell=first+i, rms=float(v), collocation_max=float(peak[i]))
                    for i,v in enumerate(rms))
    for first in range(0, count, 4):
        block(first, min(first+4, count))
    if [r["cell"] for r in rows] != list(range(count)):
        raise ValueError("Incomplete native cell coverage")
    return rows


def boundary(model, y, p):
    try:
        bc = np.asarray(model.bc(y[:, 0], y[:, -1], p))
        if bc.shape != (model.n+model.M,) or not np.isfinite(bc).all():
            raise FloatingPointError("Incomplete native boundary evaluation")
        terminal = bc[model.n:] * model.bcweights
        return dict(weighted_rows=bc.tolist(), physical_terminal_rows=terminal.tolist(),
                    inlet_inf=float(np.max(np.abs(bc[:model.n]))),
                    weighted_terminal_inf=float(np.max(np.abs(bc[model.n:]))),
                    physical_terminal_inf=float(np.max(np.abs(terminal))))
    except (ArithmeticError, ValueError) as exc:
        return dict(error=repr(exc))


def summary(rows):
    errors = [r["cell"] for r in rows if "error" in r]
    finite = [r for r in rows if "rms" in r]
    worst = max(finite, key=lambda r:r["rms"]) if finite else None
    return dict(cells=len(rows), domain_failed_cells=errors, all_evaluated=not errors,
                worst_evaluated=worst,
                full_rms_max=worst["rms"] if worst and not errors else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("repo", "work", "out"):
        parser.add_argument("--"+flag, type=Path, required=True)
    parser.add_argument("--seed-folder",type=Path)
    args = parser.parse_args()
    repo, work, out = (p.resolve() for p in (args.repo, args.work, args.out))
    if work.is_relative_to(repo) or out.is_relative_to(repo):
        raise ValueError("Save numerical fields outside the checkout")
    out.mkdir(parents=True, exist_ok=True)
    scripts = Path(__file__).resolve().parent
    profile = scripts/"geometry_f9f458c8_cap_slow36_profile.json"
    cores = scripts.parent/"notes/2026-11-29-f9f458c8-math-compact-gap-cores.json"
    [core] = [x for x in json.loads(cores.read_text())["exact_inputs"] if x["name"]=="near_G_M24"]
    num = list(map(int, core["integer_normal_support_numerators"]))
    den = int(core["common_denominator"])
    if len(num)!=24 or sum(num[::2])*10000!=1422*den or num[0]*10000!=1238*den:
        raise ValueError("A different physical nucleus was supplied")
    physical = np.asarray(num, dtype=float)/den
    radial = json.loads(profile.read_text())
    if radial["delta"]!=.0645 or radial["vu"]!=.36:
        raise ValueError("A different radial profile was supplied")
    config, request = out/"core.json", out/"cold-input.json"
    save(config, dict(homotopy=0., gauge_design=.1422, q_scale=.012))
    raw = out/"initial.npz"
    chart = work/"inputs/reference/chart.json"
    port = work/"m24-linear-port.json"
    options = {"source-topic":work/"multistage-source",
        "short-bridge":work/"runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py",
        "profile":profile, "chart":chart, "port":port,
        "core-module":scripts/"resume_f9f458c8_gauge/material_support_factory.py",
        "core-config":config, "amplitude":.012, "warp-reference":.012, "modes":24,
        "angular":768, "audit-angular":1168, "nodes":401, "max-nodes":6000, "tol":"2e-7",
        "bc-tol":"1e-7", "physical-bc-tol":"2e-9", "rhs-block":8}
    argv = [v for k,val in options.items() for v in ("--"+k,str(val))]
    save(request, dict(options=argv, physical=physical.tolist(), output=str(raw)))
    shutil.copyfile(profile, out/"slow36-profile.json")
    shutil.copyfile(chart, out/"chart.json")
    shutil.copyfile(port, out/"linear-port.json")
    report = dict(case="slow36_near_G_M24", target_gauge=.1422, base_delta=.0645,
        source_head=subprocess.check_output(["git","-C",repo,"rev-parse","HEAD"],text=True).strip(),
        source_sha256={str(p.relative_to(repo)):sha(p) for p in (
            Path(__file__).resolve(),scripts/"geometry_f9f458c8_apply_cartesian_ramp.py",
            scripts/"geometry_f9f458c8_cartesian_ramp_seed.mjs",scripts/"resume_f9f458c8_gauge_ci.py",
            profile,cores)}, chart_sha256=sha(chart),port_sha256=sha(port),
        bvp_accepted=False, newton_iterations=0)
    receipt = out/"native-ramp-comparison.json"
    try:
        report["phase"]="original cold seed"
        save(receipt,report)
        # This is the exact function used by the full slow36 job, including its
        # first native inlet call with all 23 physical higher controls set.
        if args.seed_folder:
            previous=args.seed_folder.resolve()
            source=previous/"initial.npz"
            receipt0=json.loads((previous/"native-ramp-comparison.json").read_text())
            expected="7d848636e35eab5ef8885a8449408e5a508965d6c9201186ffb12ea9a2b5286d"
            if sha(source)!=expected or receipt0["original_sha256"]!=expected:
                raise ValueError("The saved complete cold field changed")
            for before,now in (("slow36-profile.json",profile),("chart.json",chart),
                               ("linear-port.json",port),("core.json",config)):
                if json.loads((previous/before).read_text())!=json.loads(now.read_text()):
                    raise ValueError("The recovered physical input changed: "+before)
            shutil.copyfile(source,raw)
            shutil.copyfile(previous/"cold-seed-result.json",out/"cold-seed-result.json")
            report["reused_seed_run"]=46278222985
        else:
            # The native integral provider is installed once per process.
            subprocess.run([sys.executable,str(scripts/"resume_f9f458c8_gauge_ci.py"),
                            "--cold-input",str(request)],check=True)
        with np.load(raw,allow_pickle=False) as data:
            x,y,p,scale = [data[k].copy() for k in ("x","y","p","pscale")]
        report["original_sha256"]=sha(raw)
        model=make_model(argv)
        model.initial(p)
        flow=model.flow(p[0])
        s=np.asarray(model.chart(x,p[0])[0],dtype=float)
        report.update(nodes=len(x),state_rows=model.n,controls=model.M,angular=model.nt,
            actual_delta=model.cfg["delta"]+float(p[0]),prefix_end=float(flow.prefix_end),
            meridian_end=float(flow.end),chart=json.loads(chart.read_text()),
            phase="native original field and Cartesian candidate")
        save(receipt,report)
        print(json.dumps({k:report[k] for k in ("nodes","state_rows","controls","actual_delta",
                          "original_sha256","prefix_end","meridian_end","chart")}),flush=True)
        geometry = {}
        original_frame = flow.frame
        def frame(s_values, *arguments, **keywords):
            try:
                value = original_frame(s_values, *arguments, **keywords)
            except FloatingPointError as exc:
                geometry["last_native_rejection"] = dict(error=str(exc), s=np.asarray(s_values).tolist())
                raise
            margins = np.asarray(value["margin"]).real
            i,j = np.unravel_index(int(np.argmin(margins)), margins.shape)
            minimum = float(margins[i,j])
            if minimum < geometry.get("minimum",float("inf")):
                geometry.update(minimum=minimum,s=float(s_values[i]),angular_node=int(j),
                                angular_nodes=margins.shape[1])
            return value
        flow.frame=frame
        report["original_boundary"]=boundary(model,y,p)
        original=residual_cells(model,x,y,p,len(x)-1)
        save(out/"original-cell-residuals.json",original)
        report["original_full"]=summary(original)
        report["original_evaluated_frenet_margin"]=dict(geometry)
        geometry.clear()
        save(receipt,report)
        proposed,geo=make_candidate(model,x,y,p,scale,material_nodes=4096)
        k=geo["changed_radial_nodes"]
        if (k!=int(np.searchsorted(s,.04,side="left")) or
                not np.array_equal(y[:,k:],proposed[:,k:]) or
                not np.array_equal(model.initial(p),proposed[:,0])):
            raise ValueError("The endpoint, fade, or preserved suffix differs")
        result=out/"unaccepted-cartesian-first-ramp.npz"
        np.savez_compressed(result,x=x,y=proposed,p=p,pscale=scale)
        save(out/"cartesian-generation.json",geo)
        report.update(candidate_sha256=sha(result),material_nodes=4096,
            changed_node_count=int(np.count_nonzero(np.any(proposed!=y,axis=0))),
            affected_first_cell=0, affected_cell_count=k, identical_suffix_start_node=k)
        report["candidate_boundary"]=boundary(model,proposed,p)
        changed=residual_cells(model,x,proposed,p,k)
        save(out/"candidate-affected-cell-residuals.json",changed)
        report["candidate_evaluated_frenet_margin"]=dict(geometry)
        report["candidate_changed"]=summary(changed)
        report["original_changed"]=summary(original[:k])
        report["unchanged_suffix"]=summary(original[k:])
        report["candidate_full"]=summary(changed+original[k:])
        report["seams"]=[]
        for idx in sorted({0,k-1,k,max(0,int(np.searchsorted(s,.02))-1),
                           min(len(x)-2,int(np.searchsorted(s,.02)))}):
            if not 0<=idx<len(original):
                continue
            cand=changed[idx] if idx<k else original[idx]
            source=original[idx]
            report["seams"].append(dict(cell=idx,s=[float(s[idx]),float(s[idx+1])],
                nodal_change_inf=np.max(abs(proposed[:,idx:idx+2]-y[:,idx:idx+2]),axis=0).tolist(),
                source=source,candidate=cand,
                rms_difference=cand["rms"]-source["rms"] if "rms" in source and "rms" in cand else None))
        report["phase"]="native comparison returned"
        save(receipt,report)
        print(json.dumps({key:report[key] for key in ("phase","original_full","candidate_full",
                                                       "original_changed","candidate_changed","seams")}),flush=True)
    except Exception as exc:
        report.update(error=repr(exc))
        save(receipt,report)
        raise


if __name__=="__main__":
    main()
