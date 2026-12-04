"""Read the positive-thickness reduced-force traces for two registered displacement spaces."""

import argparse
import csv
import hashlib
import json
from pathlib import Path


def read_sections(task, item):
    raw = (task / item["path"]).read_bytes()
    if len(raw) != item["bytes"] or hashlib.sha256(raw).hexdigest() != item["sha256"]:
        raise ValueError("Progress differs from the registered source")
    doc = json.loads(raw)
    if doc["angle_deg"] != item["angle_deg"] or doc["order"] != 3:
        raise ValueError("Unexpected control or source rule")
    for row in doc["trace"]:
        if row["projected_inf"] > doc["solver_tolerances"]["inner"]:
            continue
        if (row["physical_coefficients"] != item["physical_coefficients"]
                or row["source_blocks"] != 328 or not row["fixed_section_minimum_resolved"]):
            raise ValueError("Incomplete fixed section")
        h = row["h_mm"]
        r = row["force_N"]
        k = row["k_N_per_mm"]
        yield [item["run"], item["angle_deg"], row["physical_coefficients"],
               row["all_fixed_coefficients"], row["outer"], row["inner"], row["x_sha256"],
               row["projected_inf"], h, row["C_mm"], row["C_mm"] / doc["natural_C_mm"],
               r, row["relaxed_radial_force_N"], k, r/h, r/h**3, k/h, k/h**3,
               row["bending_J"] / row["energy_J"]]


def main():
    task = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", type=Path, default=task/"parameters/fold_center_45_60_observed_h_scaling_4f20805d.json")
    parser.add_argument("--out", type=Path, default=task/"results/source_receipts/fold_center_45_60_observed_h_scaling_4f20805d.csv")
    args = parser.parse_args()
    plans = json.loads(args.plan.read_bytes())
    rows = [row for item in plans["inputs"] for row in read_sections(task, item)]
    if len(rows) != 22 or len({row[6] for row in rows}) != len(rows):
        raise ValueError("Expected the 22 distinct evaluated sections")
    with args.out.open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["run_id", "angle_deg", "physical_dof", "fixed_section_dof",
                         "producer_outer", "producer_inner", "x_sha256", "projected_inf",
                         "h_mm", "C_mm", "C_over_C0", "r_N", "section_corrected_r_N",
                         "k_N_per_mm", "r_over_h_N_per_mm", "r_over_h3_N_per_mm3",
                         "k_over_h_N_per_mm2", "k_over_h3_N_per_mm4", "bending_fraction"])
        writer.writerows(rows)


if __name__ == "__main__":
    main()
