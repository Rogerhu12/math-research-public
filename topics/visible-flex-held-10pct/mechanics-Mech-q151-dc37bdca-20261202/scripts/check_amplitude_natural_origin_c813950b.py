"""Audit the natural origins against their canonical records and optional original ZIP arrays.

Run in a Git checkout of this engineering project. The optional ZIP directory contains
files named <artifact_id>.zip; incomplete availability is reported. No equilibrium solve.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import zipfile

PROJECT = Path(__file__).resolve().parents[1]
PACKET = PROJECT / "results/amplitude_c813950b/natural_origin_pair_audit"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def observed_ratio(coarse, fine, denominator_floor):
    if coarse == 0 and fine == 0:
        return "both_raw_zero_relative_undefined", None
    if abs(fine) <= denominator_floor:
        return "near_zero", None
    return "finite_relative", abs(coarse-fine) / abs(fine)


def source_at(ref, name):
    return subprocess.check_output(["git", "show", f"{ref}:./{name}"], cwd=PROJECT)


def check_arrays(archive_path, meta, row):
    import numpy as np

    with archive_path.open("rb") as file:
        archive_hash = hashlib.file_digest(file, "sha256").hexdigest()
    expected_zip = meta["zip_sha256"].removeprefix("sha256:")
    if archive_hash != expected_zip:
        raise ValueError(f"Unexpected ZIP hash for {archive_path}")
    member = meta["npy_path"]
    with zipfile.ZipFile(archive_path) as archive:
        names = [n for n in archive.namelist() if n == member or n.endswith("/"+member)]
        if len(names) != 1:
            raise ValueError(f"Expected one NPY member matching {member}")
        data = archive.read(names[0])
    if digest(data) != row["state_sha256"]:
        raise ValueError(f"Unexpected NPY hash for {member}")
    coeff = np.load(io.BytesIO(data), allow_pickle=False)
    if (coeff.shape != (int(row["coefficient_count"]),) or coeff.dtype.kind != "f" or
            not np.all(np.isfinite(coeff))):
        raise ValueError(f"Unexpected NPY coefficients for {member}")
    nonzero = int(np.count_nonzero(coeff))
    if nonzero == 0:
        raise ValueError(f"NPY disagrees with strictly positive recorded displacement RMS for {member}")
    return dict(dtype=coeff.dtype.str, count=len(coeff), nonzero=nonzero,
                max_abs=float(np.max(np.abs(coeff))), euclidean_norm=float(np.linalg.norm(coeff)),
                zip_sha256=archive_hash, npy_sha256=digest(data))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--zip-dir", type=Path)
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    meta = json.loads((PACKET/"sources.json").read_text())
    for name, expected in meta["output_sha256"].items():
        if digest((PACKET/name).read_bytes()) != expected:
            raise ValueError(f"Changed scalar packet file: {name}")
    with (PACKET/"states.csv").open() as f:
        states = {r["producer_run_id"]:r for r in csv.DictReader(f)}
    counts = dict(records=0, positive_RMS=0, finite_energy_and_torque=0, files_inspected=0)
    arrays = {}
    for src in meta["source_receipts"]:
        rid = str(src["run_id"])
        row = states[rid]
        raw = source_at(meta["data_commit"], src["source_path"])
        if digest(raw) != src["source_sha256"]:
            raise ValueError(f"Changed canonical file for {rid}")
        doc = json.loads(raw)
        rec = doc["records"][0]
        state = rec["state"]["sha256"]
        selection = rec["step_selection"]
        rb = rec["native_readback"]
        if not (rec["alpha_deg"] == 0 and (doc.get("anchor") or {}).get("kind") == "natural_A" and
                rec.get("parent_native_state_sha256") is None and rec["accepted_step"] and
                rec["frame_proper"] and rec["rigid_orbit_rank"] == 6 and
                rec["native_polish"]["native_stationarity_pass"] and
                rec["native_polish"]["stable_computed_tangent"] and
                rec["orientation_kkt_dual_residual"] <= 2e-5 and
                state == row["state_sha256"] == rb["state_sha256"] ==
                rec["native_polish"]["state_sha256"] == rec["solver_state_before_native_polish"]["sha256"] and
                rec["native_polish"]["history"] == [] and
                selection["projected_rms_mm"] == selection["predecessor_rms_mm"] > 0 and
                selection["predecessor_rms_mm"] == float(row["predecessor_rms_mm"]) and
                rb["U_J"] == float(row["U_J"]) > 0 and
                rb["torque_Nmm"] == float(row["torque_Nmm"]) != 0):
            raise ValueError(f"Unexpected natural-origin witness in {rid}")
        counts["records"] += 1
        counts["positive_RMS"] += 1
        counts["finite_energy_and_torque"] += 1
        if args.zip_dir is not None:
            filename = args.zip_dir / f"{src['artifact_id']}.zip"
            if filename.is_file():
                arrays[rid] = check_arrays(filename, src, row)
                counts["files_inspected"] += 1
            else:
                arrays[rid] = {"status":"ZIP not present"}
    with (PACKET/"pairs.csv").open() as f:
        pairs = list(csv.DictReader(f))
    if len(states) != 12 or len(pairs) != 6:
        raise ValueError("Expected twelve states and six adjacent-level pairs")
    for pair in pairs:
        for key in ("C_mm","U_J","torque_Nmm"):
            kind, relative = observed_ratio(float(pair["coarse_"+key]), float(pair["fine_"+key]),
                                            float(pair[key+"_relative_denominator_floor"]))
            stored = pair[key+"_relative_diff"]
            if (relative is None and stored != "") or (relative is not None and float(stored) != relative):
                raise ValueError(f"Relative entry changed for {pair['case']} / {key}")
            if (key == "C_mm" and (kind != "finite_relative" or relative != 0)) or (
                    key != "C_mm" and kind != "near_zero"):
                raise ValueError(f"Unexpected denominator class in {pair['case']} / {key}")
    edge_cases = [(0.,0.,1e-12,("both_raw_zero_relative_undefined",None)),
                  (1e-20,2e-20,1e-12,("near_zero",None)),
                  (4.,4.,1e-12,("finite_relative",0.)),
                  (2.,1.,1e-12,("finite_relative",1.))]
    for coarse, fine, floor, expected in edge_cases:
        if observed_ratio(coarse, fine, floor) != expected:
            raise ValueError("Denominator handling regression")
    result = dict(data_commit=meta["data_commit"], script_sha256=digest(Path(__file__).read_bytes()),
                  python=sys.version.split()[0], counts=counts, pairs=len(pairs),
                  denominator_cases=len(edge_cases), arrays=arrays, new_equilibria=0)
    text = json.dumps(result, indent=2, allow_nan=False)+"\n"
    if args.output:
        args.output.write_text(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
