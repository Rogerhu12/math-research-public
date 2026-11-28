#!/usr/bin/env python3
"""Apply exact true-core tail bounds to a complete metric-failing return.

This independent reader never invokes or weakens accepted_original. Its input
role is a fully returned original finite design with an actual failed metric
gate. The theorem only consumes its complete finite support coefficients.
The original accepted-only Fourier-tail entry and all solver gates stay frozen.
"""
import os
for _name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_name] = "1"

import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import resource
import sys
import time

import numpy as np


HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parents[2]
BOUND_PATH = HERE/"true_material_core_finite_fourier_tail.py"
BOUND_SHA = "cfcff38a76df3bd6dc01c3ed0d2c39d195a06cfc7f608c647d3937644619ac2d"


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def option(record, flag):
    command = record["command"]
    if command.count(flag) != 1:
        raise ValueError("A unique actual original command option is required: "+flag)
    return command[command.index(flag)+1]


def returned_core_source(path):
    record = json.loads(path.read_text())
    raw = record["raw_return"]
    metric = record["prefix_audit"]["metric_l1"]
    bc = record["prefix_audit"]["physical_bc_max"]
    if (record.get("solver_success") is not True or raw.get("success") is not True
            or raw.get("status") != 0 or not math.isfinite(raw["rms"])
            or not 0 <= raw["rms"] <= record["gates"]["tol"]
            or not math.isfinite(bc) or not 0 <= bc <= record["gates"]["physical_bc_tol"]
            or not math.isfinite(metric) or not metric > 1e-6
            or record.get("fixed_metric_refinement") is not False
            or record.get("actual_tail_requested") is not False):
        raise ValueError("Require a complete original BVP/RMS/BC return with the actual failed metric gate")
    for group in ("source_hashes", "inputs"):
        if not record.get(group):
            raise ValueError("The actual complete return has no provenance: "+group)
        for name, expected in record[group].items():
            if sha(name) != expected:
                raise ValueError("A bound original source or input changed: "+name)
    portable = (SCRIPTS/"resume_m3/portable_prefix_continue.py").resolve()
    provider = (SCRIPTS/"resume_m3/material_support_factory.py").resolve()
    if (Path(record["command"][1]).resolve() != portable
            or Path(option(record,"--core-module")).resolve() != provider
            or record["source_hashes"].get(str(portable)) != sha(portable)
            or record["inputs"].get(str(provider)) != sha(provider)
            or any(flag in record["command"] for flag in ("--skip-audit","--probe-only","--tail-config"))):
        raise ValueError("The returned source is not the actual original linear-DN support design")
    settings = json.loads(Path(option(record,"--core-config")).read_text())
    profile = json.loads(Path(option(record,"--profile")).read_text())
    chart = json.loads(Path(option(record,"--chart")).read_text())
    port = json.loads(Path(option(record,"--port")).read_text())
    if (settings != record["core_settings"] or profile != record["physical_profile"]
            or chart != record["angular_chart"]
            or port["parameters"] != record["physical_tail_parameters"]
            or dict(port["cut"],_prefix_bridge=profile["prefix_bridge"]) != record["physical_tail_cut"]):
        raise ValueError("The actual full physical problem changed")
    raw_path = path.parent/raw["file"]
    physical = path.parent/"physical.npz"
    if sha(raw_path) != raw["sha256"] or sha(physical) != record["physical_sha256"]:
        raise ValueError("The returned complete raw or physical bytes changed")
    modes = int(record["modes"])
    with np.load(raw_path,allow_pickle=False) as saved:
        x,y,p,scale,rms = (saved[key].copy() for key in ("x","y","p","pscale","rms"))
        if (x.ndim != 1 or len(x) != raw["nodes"] or x[0] != 0 or x[-1] != 1
                or np.any(np.diff(x) <= 0) or y.shape != (3*modes+1,len(x))
                or p.shape != (modes,) or scale.shape != (modes-1,)
                or saved["cubic_c"].shape != (4,len(x)-1,3*modes+1)
                or not np.array_equal(saved["cubic_x"],x)
                or rms.shape != (len(x)-1,) or float(max(rms)) != raw["rms"]
                or np.any(rms < 0) or np.any(scale <= 0)
                or not np.array_equal(p,np.asarray(raw["parameters"]))
                or not np.array_equal(scale,np.asarray(record["parameter_scales"]))
                or not all(np.all(np.isfinite(saved[key])) for key in
                           ("x","y","p","pscale","rms","cubic_x","cubic_c"))):
            raise ValueError("The complete returned state/parameter/cubic identity differs")
    with np.load(physical,allow_pickle=False) as saved:
        if (saved["x"].shape != x.shape or saved["c"].shape != (6,len(x)-1,3*modes+1)
                or not np.array_equal(saved["p"],p) or np.any(np.diff(saved["x"]) <= 0)
                or not all(np.all(np.isfinite(saved[key])) for key in ("x","c","p"))):
            raise ValueError("The complete physical return differs")
    if record["frozen_profile"] != dict(profile,delta=profile["delta"]+float(p[0])):
        raise ValueError("The actual additive delta identity differs")
    return record


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--returned-run",type=Path,required=True)
    parser.add_argument("--outdir",type=Path,required=True)
    parser.add_argument("--cutoffs",nargs="+",type=int,default=[97,121,145,193,289,577])
    args=parser.parse_args()
    if not args.cutoffs or any(value < 1 for value in args.cutoffs):
        raise ValueError("Positive finite material-frequency cutoffs are required")
    out=args.outdir.resolve()
    if out == REPO or REPO in out.parents:
        raise ValueError("Generated scalar evidence stays outside the repository")
    if sha(BOUND_PATH) != BOUND_SHA:
        raise ValueError("The already executed exact bound definition changed")
    started=time.monotonic()
    bounds=module("_held10_returned_core_exact_bounds",BOUND_PATH)
    window_path=HERE/"symmetric_beta_window_exact_certificate.py"
    if sha(window_path) != bounds.BETA_WINDOW_SHA:
        raise ValueError("The exact material-window definition changed")
    window=module("_held10_returned_core_exact_window",window_path)
    window.verify_original()
    source=args.returned_run.resolve()
    record=returned_core_source(source)
    settings=record["core_settings"]
    core=record["raw_return"]["core_summary"]
    coefficients=list(map(bounds.fq,core["physical_parameters"]))
    S,width,circle=(bounds.fq(settings[key]) for key in ("halfwidth","transition","target_curvature"))
    lam=bounds.fq(settings["homotopy"])
    if (len(coefficients) != record["modes"] or core["base_mode"] != 3
            or core["core_kind"] != "material-curvature-flattening"
            or settings["curvature_blend"] != 1 or core["curvature_blend"] != 1
            or not 0 < lam <= 1 or core["homotopy"] != settings["homotopy"]
            or (S,width,circle) != (bounds.fq(.675),bounds.fq(.3),bounds.Q(1,2))
            or coefficients[0] != bounds.fq(core["support_amplitude"])
            or coefficients[1:] != list(map(bounds.fq,record["raw_return"]["actual_core_corrections"]))
            or any(core[key] != settings[key] for key in ("halfwidth","transition","target_curvature",
                "quadrature_order","integration_cells","transition_cells"))):
        raise ValueError("The returned complete physical core parameters differ")
    cases=[bounds.bound_one(coefficients,lam,S,width,circle,r,args.cutoffs,window,4)
           for r in (4,6,8)]
    report=dict(schema="returned_metric_failing_complete_true_core_finite_Fourier_tail_v1",
        source_role="original_complete_BVP_RMS_BC_return_with_failed_metric_gate",
        source_run=str(source),source_run_sha256=sha(source),
        raw_sha256=record["raw_return"]["sha256"],physical_sha256=record["physical_sha256"],
        source_BVP_return_success=True,source_RMS=record["raw_return"]["rms"],
        source_metric=record["prefix_audit"]["metric_l1"],source_metric_gate_passed=False,
        source_physical_BC=record["prefix_audit"]["physical_bc_max"],
        original_accepted_validator_invoked_or_weakened=False,source_declared_accepted=False,
        source_modes=record["modes"],source_angular=record["angular"],source_settings=settings,
        source_lambda_exact=str(lam),complete_support_coefficients_exact=list(map(str,coefficients)),
        source_hashes={str(path.resolve()):sha(path) for path in
                       (Path(__file__),BOUND_PATH,window_path,bounds.SCRIPTS/"resume_transfer/material_flattened_support_core.py")},
        window_cases=cases,
        complete_bound_arithmetic="exact Fraction; displayed floats are not certificate endpoints",
        actual_curve_sampled=False,finite_GL_error_paid=False,
        computational_psi_Gram_frequency_or_error_identified=False,
        current_window_or_BVP_input_changed=False,new_field_or_refinement_accepted=False,
        Jacobian_BVP_or_native_called=False,
        seconds=time.monotonic()-started,maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    out.mkdir(parents=True,exist_ok=False)
    path=out/"report.json"
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps(dict(report=str(path),report_sha256=sha(path),source_sha256=sha(__file__),
        source_run_sha256=sha(source),source_metric_gate_passed=False,
        summary=[dict(r=row["r"],A_display=float(bounds.Q(row["A_exact"])),
            first_cutoff=row["finite_material_frequency_tails"][0]["absolute_material_u_frequency_cutoff"],
            first_cutoff_Gamma_C2_tail_upper_display=row["finite_material_frequency_tails"][0]["derivatives"][2]["Gamma_uniform_Euclidean_tail_upper_display"])
                 for row in cases],seconds=report["seconds"],maximum_rss_KiB=report["maximum_rss_KiB"],
        Jacobian_BVP_or_native_called=False)))


if __name__ == "__main__":
    main()
