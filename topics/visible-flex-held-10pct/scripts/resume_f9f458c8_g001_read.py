#!/usr/bin/env python3
"""Read accepted-stage scalar artifacts of the slow36 radial profile continuation from G=.001."""
import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path


def read(path):
    return json.loads(path.read_bytes())


def scalar_stage(directory, original_checks):
    name = re.fullmatch(r"held10-G001-a(\d+)-G[\d.]+-d[\d.]+-r[\d.e+-]+-b[\d.e+-]+-e[\d.e+-]+-M\d+-n\d+-46293277778-1-run([a-f0-9]{64})-raw([a-f0-9]{64})", directory.name)
    if name is None:
        raise ValueError("Unexpected accepted-stage artifact name")
    run_path = directory / "run.json"
    acceptance_path = directory / "acceptance.json"
    full = read(acceptance_path)
    record = read(run_path)
    raw, audit, gates = record["raw_return"], record["prefix_audit"], record["gates"]
    checks = original_checks(record)
    coefficients = full["physical_coefficients"]
    p, scale = full["parameters"], full["pscale"]
    m = int(record["modes"])
    run_sha = hashlib.sha256(run_path.read_bytes()).hexdigest()
    if (full["accepted"] is not True or not checks["solver_and_boundary_pass"]
            or full["run_sha256"] != run_sha or name[2] != run_sha
            or name[3] != full["raw_sha256"] or name[3] != raw["sha256"]
            or full["physical_sha256"] != record["physical_sha256"]
            or gates != full["gates"] or raw["rms"] != full["rms"]
            or raw["nodes"] != full["nodes"] or m != full["modes"]
            or audit["physical_bc_max"] != full["physical_bc"]
            or audit["metric_l1"] != full["metric"] or not 0 <= full["metric"] <= 1e-6
            or full["physical_delta"] != record["frozen_profile"]["delta"]
            or full["gauge"] != raw["core_summary"]["gauge_current"]
            or len(coefficients) != m or len(p) != m or len(scale) != m-1
            or coefficients != raw["core_summary"]["coefficients"]
            or p != raw["parameters"] or scale != record["parameter_scales"]
            or any(a != b*c for a,b,c in zip(coefficients[1:],p[1:],scale))
            or abs(math.fsum(coefficients[::2])-full["gauge"]) > 8*math.ulp(full["gauge"])):
        raise ValueError("Stored acceptance and original scalar return disagree for "+directory.name)
    return dict(ordinal=int(name[1]), source_run_id=46293277778, source_job_id=141441783304,
                artifact_name=directory.name, acceptance_sha256=hashlib.sha256(acceptance_path.read_bytes()).hexdigest(),
                accepted=full, original_finite_checks=checks,
                original_solver={key:raw.get(key) for key in ("success","status","message","nodes","rms","niter")},
                original_prefix_audit={k:v for k,v in audit.items() if isinstance(v,(int,float,bool))},
                original_resolution={k:record.get(k) for k in ("modes","angular","gauge_q","warp_reference")},
                source_solver_success=record["solver_success"], source_error=record.get("error"))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifacts",type=Path)
    parser.add_argument("out",type=Path)
    args=parser.parse_args()
    sys.path.insert(0,str(Path(__file__).resolve().parent/"resume_20261126"))
    from material_design_continue import original_finite_checks
    result=sorted((scalar_stage(d,original_finite_checks)
                   for d in args.artifacts.glob("held10-G001-a*") if d.is_dir()),key=lambda row:row["ordinal"])
    if not result:
        raise ValueError("No accepted-stage scalar artifacts were downloaded")
    for row in result:
        print(json.dumps({"native_accepted_stage":row},allow_nan=False,separators=(",",":")),flush=True)
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
