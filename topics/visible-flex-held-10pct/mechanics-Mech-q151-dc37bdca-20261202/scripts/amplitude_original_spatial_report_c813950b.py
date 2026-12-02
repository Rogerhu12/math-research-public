"""Reproduce the original H150/.6/30 degree coarse/fine receipt comparison from four scalar JSON files."""
import argparse
import csv
import gzip
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

from amplitude_collect import digest

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(Path(path).read_text())


def read_csv(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="") as f:
        return list(csv.DictReader(f))


def data_file(folder, name):
    matches = list(folder.glob(name + ".csv")) + list(folder.glob(name + ".csv.gz"))
    if len(matches) != 1:
        raise ValueError("Expected exactly one CSV for " + name)
    return matches[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    request = read_json(args.request)
    if len(request["receipts"]) != 4 or not args.out.is_dir() or any(args.out.iterdir()):
        raise ValueError("Need four fixed receipts and an empty output directory")
    files = []
    shapes = set()
    for info in request["receipts"]:
        p = ROOT / info["path"]
        if not p.resolve().is_relative_to(ROOT / "results") or p.suffix != ".json":
            raise ValueError("Unexpected receipt path")
        source = p.read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(source)).encode() + b"\0" + source).hexdigest()
        if digest(p) != info["sha256"] or blob != info["git_blob"]:
            raise ValueError("Original receipt digest mismatch")
        doc = json.loads(source)
        if (str(doc["run_id"]) != request["physics_run_id"] or doc["source_commit"] != request["physics_source_commit"]
                or doc["size"] != "H150" or doc["h_mm"] != .6 or doc["branch"] != "fixed"
                or len(doc["records"]) != 13 or any(r["alpha_deg"] != 30 for r in doc["records"])):
            raise ValueError("Original receipt physical scope mismatch")
        shapes.add((doc["level"], doc["continuation_direction"]))
        files.append(p)
    if len(shapes) != 4:
        raise ValueError("Inconsistent mesh and direction coverage")

    def run(script, *argv, capture=False):
        return subprocess.run([sys.executable, str(ROOT / "scripts" / script), *map(str, argv)],
                              check=True, cwd=ROOT, text=True, capture_output=capture)

    result = run("check_amplitude_mixed_sources_c813950b.py", capture=True)
    qa = json.loads(result.stdout)
    if qa["status"] != "passed" or qa["rejected_wrong_parent"] != 2:
        raise ValueError("Mixed-source software check failed")
    (args.out / "mixed_source_qa.json").write_text(json.dumps(qa, indent=2) + "\n")
    run("amplitude_collect.py", "--frame", "polar_caps", "--runs", *files, "--out", args.out)
    records = data_file(args.out, "amplitude_records")
    rows = read_csv(records)
    pairs = read_csv(data_file(args.out, "amplitude_adjacent"))
    qualified = [r for r in pairs if r["both_native_stationary"] == "True" and r["both_stable"] == "True"]
    if (len(rows), len(pairs), len(qualified)) != (52, 26, 14):
        raise ValueError("Unexpected numbers of original states or qualified spatial pairs")
    if any(r["spatial_check"] == "observables_pass" for r in rows):
        raise ValueError("Original spatial status no longer matches the four frozen inputs")
    run("amplitude_plots.py", "--records", records, "--out", args.out)
    if sorted(p.name for p in args.out.glob("*.png")) != ["amplitude_energy_H150.png"]:
        raise ValueError("Unexpected figure scope")
    metrics = {}
    for key in ("U_J", "Um_J", "Ub_J", "mid_peak_pct", "face_peak_pct", "outer_peak_pct",
                "inner_peak_pct", "face_vm_MPa", "dU_dC_N", "torque_Nmm"):
        values = [100 * float(row[key + "_relative_diff"]) for row in qualified
                  if row.get(key + "_relative_diff")]
        metrics[key] = dict(resolved=len(values), min_relative_pct=min(values), max_relative_pct=max(values),
                            count_within_2pct=sum(v <= 2 for v in values),
                            count_within_report_gate=sum(row[key + "_gate"]=="pass" for row in qualified))
    output = {p.name: dict(sha256=digest(p), bytes=p.stat().st_size) for p in sorted(args.out.iterdir())}
    if any(info["bytes"] > 5_000_000 for info in output.values()):
        raise ValueError("An output exceeds the 5 MB limit")
    manifest = dict(scope="H150, h=.6 mm, fixed alpha=30 degrees, L12x16 and L24x32, both continuations",
                    spatial_status="unresolved", native_sources=request["receipts"],
                    physics_run_id=request["physics_run_id"], physics_source_commit=request["physics_source_commit"],
                    analysis_run_id=os.environ.get("GITHUB_RUN_ID", "local"),
                    analysis_source_commit=request["source_ref"], request_sha256=digest(args.request),
                    launch_commit=os.environ.get("GITHUB_SHA"), python=platform.python_version(),
                    driver_sha256=digest(__file__), requirements_sha256=digest(ROOT/"requirements.txt"),
                    source_manifest_sha256=digest(ROOT/"SOURCE_MANIFEST.json"),
                    engineering_summary_sha256=digest(ROOT/"results/engineering_summary.json"),
                    numerical_states=len(rows), spatial_pairs=len(pairs), qualified_pairs=len(qualified),
                    passed_all_spatial_checks=0, released_amplitude_cycles=0, critical_thickness=None,
                    field_arrays_read=0, new_equilibrium_solves=0, qualified_spatial_metrics=metrics, files=output)
    (args.out / "postprocess.json").write_text(json.dumps(manifest, indent=2, allow_nan=False) + "\n")
    print(json.dumps(dict(status="complete_original_receipt_postprocess", states=len(rows),
                          qualified=len(qualified), spatial_status="unresolved", files=sorted(output))))


if __name__ == "__main__":
    main()
