#!/usr/bin/env python3
"""One small actual-source comparison of complete integral row batching.

No BVP, Jacobian, port regeneration, or complete lifted-reference audit is run.
Both source M and the requested zero-extended M retain every physical control.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import resource
import sys
import time

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np


HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source-run", type=Path, required=True)
    ap.add_argument("--target-modes", type=int, required=True)
    ap.add_argument("--outdir", type=Path, required=True)
    args = ap.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=False)
    begin = time.monotonic()
    rec = json.loads(args.source_run.read_text())
    command = rec["command"]
    option = lambda key: Path(command[command.index(key)+1])
    if not rec["solver_success"] or not rec["raw_return"]["success"]:
        raise ValueError("The actual converged source is required, without relabelling metric acceptance")
    raw = args.source_run.parent / rec["raw_return"]["file"]
    physical = args.source_run.parent / "physical.npz"
    if sha(raw) != rec["raw_return"]["sha256"] or sha(physical) != rec["physical_sha256"]:
        raise ValueError("Actual raw or physical source bytes differ")
    core_path = SCRIPTS / "resume_transfer/material_flattened_support_core.py"
    support_path = option("--source-topic") / "notes/fixed_metric_mode3_core.py"
    adapter_path = HERE / "material_core_integral_row_batches.py"
    dead_path = HERE / "material_support_dead_array_release.py"
    batch = module("actual_integral_batch_adapter", adapter_path)
    material = module("actual_integral_batch_material", core_path)
    support = module("actual_integral_batch_support", support_path)
    dead = module("actual_integral_batch_dead_arrays", dead_path)
    dead_record, restore_dead = dead.install(material)
    archive = np.load(raw)
    p0 = archive["p"].copy()
    scales = archive["pscale"].copy()
    if not np.array_equal(p0, np.asarray(rec["raw_return"]["parameters"], float)):
        raise ValueError("Actual raw parameter identity differs")
    if not np.array_equal(scales, np.asarray(rec["parameter_scales"], float)):
        raise ValueError("Actual full parameter scales differ")
    old_m = int(rec["modes"])
    if args.target_modes <= old_m or len(p0) != old_m or len(scales) != old_m-1:
        raise ValueError("A genuine higher complete mode layout is required")
    q = float(rec["gauge_q"])
    all_rows = []
    cases = []

    def compare(name, left, right):
        a, b = np.asarray(left), np.asarray(right)
        identity = a.shape == b.shape and a.dtype == b.dtype and a.tobytes() == b.tobytes()
        delta = float(np.max(np.abs(a-b))) if a.size and a.shape == b.shape else 0.
        all_rows.append(dict(name=name, shape=list(a.shape), dtype=str(a.dtype),
                             bitwise_equal=bool(identity), max_absolute_difference=delta))

    try:
        for mode in (old_m, args.target_modes):
            if mode == old_m:
                params, pscale = p0.copy(), scales.copy()
            else:
                pscale = np.maximum(q**np.arange(2, mode+1), 1e-9)
                params = np.zeros(mode)
                params[0] = p0[0]
                params[1:old_m] = p0[1:]*scales/pscale[:old_m-1]
            corrections = params[1:] * pscale
            factory = material.make_factory(support.PlanarSupportCore, rec["core_settings"])
            original = factory(q, corrections, 3)
            edges = np.array([original.halfperiod-original.halfwidth-original.transition,
                              original.halfperiod-original.halfwidth,
                              original.halfperiod,
                              original.halfperiod+original.halfwidth,
                              original.halfperiod+original.halfwidth+original.transition])
            theta = np.unique(np.r_[np.linspace(0., 2*np.pi, 257), edges,
                                    edges+original.period, edges+2*original.period])
            local = theta-np.floor(theta/original.period)*original.period
            index = np.searchsorted(original._integration_grid, local, side="right")-1
            index = np.clip(index, 0, len(original._integration_grid)-2)
            pa, pb = original._integration_grid[index], local
            wb = np.linspace(original.halfwidth,
                             original.halfwidth+original.transition, 193)
            wi = np.searchsorted(original._transition_grid, wb, side="right")-1
            wi = np.clip(wi, 0, original.transition_cells-1)
            wa = original._transition_grid[wi]
            base_position = original._position_integral(pa, pb)
            base_weighted = original._weighted_integral(wa, wb)
            base_fields = original.evaluate(theta)
            base_theta = original._cache_theta.copy()
            base_cache = tuple(v.copy() for v in original._cache_jets)
            installation, restore_batches = batch.install(material, position_rows=64,
                                                            weighted_rows=64)
            try:
                new = factory(q, corrections, 3)
                for key in ("coefficients", "frequencies", "_gx", "_gw", "_kp", "k",
                            "_transition_grid", "_omega_grid", "_omega_end", "_beta_all",
                            "beta", "_integration_grid", "_position_grid", "_origin",
                            "reflection_roundoff", "rho_lower", "rho_upper"):
                    compare(f"M{mode}.constructor.{key}", getattr(original, key), getattr(new, key))
                compare(f"M{mode}.complete_position_integrals", base_position,
                        new._position_integral(pa, pb))
                compare(f"M{mode}.complete_weighted_integrals", base_weighted,
                        new._weighted_integral(wa, wb))
                fields = new.evaluate(theta)
                if fields.keys() != base_fields.keys():
                    raise ValueError("Original evaluate result fields changed")
                for key in fields:
                    compare(f"M{mode}.evaluate.{key}", base_fields[key], fields[key])
                compare(f"M{mode}.cache.theta", base_theta, new._cache_theta)
                for j, (left, right) in enumerate(zip(base_cache, new._cache_jets)):
                    compare(f"M{mode}.cache.parameter_jet_{j}", left, right)
                for j, (left, right) in enumerate(zip(base_cache, new.jet_parameter_derivatives(theta))):
                    compare(f"M{mode}.public.parameter_jet_{j}", left, right)
                cases.append(dict(modes=mode, complete_parameter_columns=mode,
                                  theta_count=len(theta), position_rows=len(pa),
                                  weighted_rows=len(wa), installation=installation))
            finally:
                restore_batches()
    finally:
        restore_dead()
        archive.close()
    passed = all(row["bitwise_equal"] for row in all_rows)
    report = dict(
        kind="actual_complete_material_integral_rows_small_comparison",
        status="passed_bitwise" if passed else "comparison_difference",
        source_run=str(args.source_run.resolve()), source_run_sha256=sha(args.source_run),
        raw_source_sha256=sha(raw), physical_source_sha256=sha(physical),
        source_role="converged_BVP_metric_gate_failed_not_accepted",
        source_modes=old_m, target_modes=args.target_modes,
        mathematical_field_changed=False, source_metric_gate_paid=False,
        BVP_executed=False, full_J_executed=False, full_reference_six_jets_executed=False,
        source_hashes={str(path.resolve()): sha(path) for path in
                       (Path(__file__), adapter_path, dead_path, core_path, support_path)},
        dead_array_installation=dead_record, cases=cases, comparisons=all_rows,
        seconds=time.monotonic()-begin,
        max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    )
    output = args.outdir/"comparison.json"
    output.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
    print(json.dumps(dict(status=report["status"], report=str(output.resolve()),
                         report_sha256=sha(output), comparisons=len(all_rows),
                         failed=sum(not r["bitwise_equal"] for r in all_rows),
                         seconds=report["seconds"], max_rss_kib=report["max_rss_kib"])))
    if not passed:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
