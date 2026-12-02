"""Resume an interrupted compact azimuth cycle from its exact ordered state prefix.

Write to fresh output and coefficient directories. Input receipts and arrays stay
untouched. The accepted prefix is copied byte-for-byte before the same forward /
reverse OrientationShell solver continues; the turnaround 180-degree state is
also the initial guess for the reverse traversal. --compact-only defers native
polishing to a separate stage without changing the continuation.
"""
import argparse
import json
import shutil
import time
from pathlib import Path

import numpy as np

from amplitude_free_spline import FreeShell
from amplitude_orientation import OrientationShell
from run_amplitude import finalize, provenance, save, sha, write


def load_prefix(args, case, level, cfg, prov, angles):
    """Validate provenance, prefix order and all state bytes before continuing."""
    prefix = {}
    sources = {}
    prior_incomplete = False
    for branch, grid in (("forward", angles), ("reverse", angles[::-1])):
        stem = f"{case['id']}_{level['name']}_{branch}"
        path = args.previous_out / (stem + ".json")
        if not path.exists():
            prior_incomplete = True
            continue
        doc = json.loads(path.read_text())
        if prior_incomplete and doc["records"]:
            raise ValueError("Reverse data present after an incomplete forward prefix")
        expected = dict(case_id=case["id"], size=case["size"], h_mm=case["h_mm"],
                        branch=branch, level=level["name"], level_order=level["order"],
                        mesh=level, parameters=cfg, angle_step_deg=float(cfg["angle_step_deg"]),
                        input_sha256=prov["input_sha256"], parameter_sha256=prov["parameter_sha256"])
        if any(doc.get(k) != v for k, v in expected.items()):
            raise ValueError(f"Production inputs, model or controls differ in {path}")
        if doc.get("native_polish_applied_after_compact_continuation") or any(
                r.get("native_polish") or r.get("native_readback") for r in doc["records"]):
            raise ValueError("Use the compact predecessor receipt; polished states are different")
        if not doc.get("run_id") or not doc.get("source_commit"):
            raise ValueError(f"Missing predecessor identity in {path}")
        for name, value in prov["script_sha256"].items():
            if doc["script_sha256"].get(name) != value:
                raise ValueError(f"Numerical source changed since checkpoint: {name}")
        if len(doc["records"]) > len(grid):
            raise ValueError("Prefix longer than the requested cycle")
        for i, rec in enumerate(doc["records"]):
            if rec["alpha_deg"] != float(grid[i]):
                raise ValueError(f"Noncontiguous {branch} prefix at record {i}")
            state = rec["state"]
            name = stem + f"_a{grid[i]:.8f}.npy"
            if state["file"] != name or sha(args.previous_states/name) != state["sha256"]:
                raise ValueError(f"Coefficient filename or SHA differs for {name}")
            prefix[(branch, i)] = rec
        sources[branch] = dict(run_id=doc["run_id"], source_commit=doc["source_commit"],
                               file=path.name, sha256=sha(path), count=len(doc["records"]))
        prior_incomplete = len(doc["records"]) < len(grid)
    if not prefix or len({v["run_id"] for v in sources.values()}) != 1:
        raise ValueError("Provide one nonempty, contiguous predecessor cycle")
    return prefix, sources


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("cache", "parameters", "out", "states", "previous-out", "previous-states"):
        p.add_argument("--"+name, type=Path, required=True)
    p.add_argument("--case", required=True)
    p.add_argument("--level", required=True)
    p.add_argument("--angle-step", type=float)
    p.add_argument("--compact-only", action="store_true")
    args = p.parse_args()
    dirs = [p.resolve() for p in (args.previous_out, args.previous_states, args.out, args.states)]
    if len(set(dirs)) != 4 or any(p.exists() and any(p.iterdir()) for p in dirs[2:]):
        raise ValueError("Output and states must be fresh directories distinct from the predecessor")
    cfg = json.loads(args.parameters.read_text())
    if args.angle_step is not None:
        cfg["angle_step_deg"] = args.angle_step
    step = float(cfg["angle_step_deg"])
    if step <= 0 or not np.isclose(180./step, round(180./step), rtol=0, atol=1e-11):
        raise ValueError("The step must divide the 180-degree traversal")
    angles = np.arange(0, 180+step/2, step)
    case = next(c for c in cfg["cases"] if c["id"] == args.case)
    level = next(v for v in cfg["levels"] if v["name"] == args.level)
    prov = provenance(args.parameters, args.cache)
    prefix, sources = load_prefix(args, case, level, cfg, prov, angles)
    if any(v["run_id"] == prov["run_id"] for v in sources.values()):
        raise ValueError("Assign the continuation a new actual run id")
    prov["script_sha256"]["scripts/"+Path(__file__).name] = sha(Path(__file__))
    model = FreeShell(args.cache, case["size"], case["h_mm"], level["n_meridian"], level["n_angular"],
                      **{k:level[k] for k in ("quad", "split_source", "radial_refine", "source_stride",
                                               "family_order", "frame", "gauge_n_angle", "control_n_angle") if k in level})
    model.use_tangent_predictor = bool(cfg.get("use_tangent_predictor", False))
    ctl = OrientationShell(model)
    args.states.mkdir(parents=True, exist_ok=True)
    x = None
    shapes, paths, controls = [], [], []
    for branch, grid in (("forward", angles), ("reverse", angles[::-1])):
        stem = f"{case['id']}_{level['name']}_{branch}"
        path = args.out / (stem+".json")
        receipt = dict(prov, case_id=case["id"], size=case["size"], h_mm=case["h_mm"],
                       level=level["name"], level_order=level["order"], branch=branch, angle_step_deg=step,
                       mesh=level, parameters=cfg, records=[], status="running", predecessor_receipts=sources)
        indices = []
        for i, alpha in enumerate(grid):
            rec = prefix.get((branch, i))
            if rec is not None:
                state = rec["state"]
                src = args.previous_states / state["file"]
                x = np.load(src, allow_pickle=False)
                if (x.shape != (model.n,) or not np.isfinite(x).all() or state["coefficients"] != model.n
                    or rec["basis_signature"] != model.basis_signature or rec["control_signature"] != model.control_signature):
                    raise ValueError(f"Coordinate basis, control or coefficient dimension mismatch: {src}")
                target = args.states/state["file"]
                shutil.copyfile(src, target)
                if sha(target) != state["sha256"]:
                    raise ValueError(f"Restored coefficient bytes changed: {target}")
                action = "restored"
            else:
                beg = time.monotonic()
                x, rec = ctl.solve(float(alpha), initial=x, maxiter=cfg.get("maxiter", 90),
                                   tolerance=cfg.get("stationarity_tolerance", 2e-5),
                                   stability=cfg.get("check_stability", True))
                rec.update(state=save(args.states, stem+f"_a{alpha:.8f}", x), elapsed_s=time.monotonic()-beg,
                           solver_U_J=rec["U_J"], solver_Um_J=rec["Um_J"], solver_Ub_J=rec["Ub_J"],
                           mesh_converged=False, convergence_status="awaiting_native_mesh_and_angle_step")
                action = "solved"
            receipt["records"].append(rec)
            indices.append(len(shapes))
            shapes.append(x.copy())
            controls.append(dict(kind="orientation", alpha_deg=float(alpha), active_zero=bool(rec["active_zero"])))
            write(path, receipt)
            print(json.dumps(dict(action=action, branch=branch, alpha_deg=float(alpha), C_mm=rec["C_mm"],
                                  U_J=rec["U_J"], state_sha256=rec["state"]["sha256"])), flush=True)
        receipt["status"] = "complete_solver_grid"
        write(path, receipt)
        paths.append((path, indices))
    if not args.compact_only:
        finalize(model, shapes, controls, paths, case, level, cfg, args.out, args.states, args.cache, "cycle")


if __name__ == "__main__":
    main()
