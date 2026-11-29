#!/usr/bin/env python3
"""Start a fresh original M48 material BVP from a full nodal initial field."""
import argparse
import json
import os
from pathlib import Path
import sys

import numpy as np
from resume_f9f458c8_retained import digest, ref, restore_missing_inputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original_stage_command", type=Path)
    parser.add_argument("raw", type=Path)
    parser.add_argument("actual_source_record", type=Path)
    parser.add_argument("target_lambda", type=float)
    parser.add_argument("label")
    parser.add_argument("--halfwidth", type=float, help="Use this original material halfwidth for a new design window")
    args = parser.parse_args()
    if not 0 < args.target_lambda <= 1 or Path(args.label).name != args.label or args.label in (".", ".."):
        parser.error("a positive target at most one and a fresh directory name are required")
    record_path = args.original_stage_command.resolve(strict=True)
    old = json.loads(record_path.read_text())
    command = old["command"].copy()
    if Path(command[2]).name != "prefix_incremental_complete_ext4_driver.py":
        raise ValueError("The fresh J stage requires the original complete assembly driver")
    def option(flag):
        if command.count(flag) != 1:
            raise ValueError(f"Expected exactly one {flag}")
        return command.index(flag) + 1
    root = Path(command[option("--execution-root")]).resolve()
    source = args.raw.resolve(strict=True)
    provenance = args.actual_source_record.resolve(strict=True)
    work = root / (args.label + "-inputs")
    work.mkdir(mode=0o700)
    target = root / (args.label + "-run")
    if target.exists():
        raise FileExistsError(target)
    # The fresh full-J entry accepts the four arrays in C order, while SciPy
    # may save its complete nodal state in Fortran order. Preserve every bit.
    raw = work / "literal-state.npz"
    with np.load(source, allow_pickle=False) as archive:
        values = {name: np.ascontiguousarray(archive[name]) for name in ("x", "y", "p", "pscale")}
    with raw.open("xb") as stream:
        np.savez(stream, **values)
    config = json.loads(Path(command[option("--core-config")]).read_text())
    config["homotopy"] = args.target_lambda
    if args.halfwidth is not None:
        config["halfwidth"] = args.halfwidth
    core = work / "core-config.json"
    core.write_text(json.dumps(config, indent=2) + "\n")
    stage = work / "command.json"
    for flag, value in (("--core-rule-command-record", stage), ("--stage-command-record", stage),
                        ("--numerical-root", target), ("--outdir", target / "original-prefix"),
                        ("--raw-restart", raw), ("--literal-nodal-restart", raw), ("--core-config", core)):
        command[option(flag)] = str(value)
    bindings = old["source_hashes"].copy()
    restoration = root / "literal-source-restoration-20261129-b/restoration.json"
    restore_missing_inputs(bindings, json.loads(restoration.read_text()))
    for path in (raw, core, source, provenance, record_path, Path(__file__).resolve()):
        bindings[str(path)] = digest(path)
    record = dict(kind="original_full_material_BVP_from_a_complete_initial_field",
                  command=command, source_hashes=bindings, original_stage=ref(record_path),
                  initializer=ref(source), actual_source_record=ref(provenance),
                  target_lambda=args.target_lambda, accepted_at_target=False)
    stage.write_text(json.dumps(record, indent=2) + "\n")
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[key] = "2"
    os.execv(command[0], command)


if __name__ == "__main__":
    main()
