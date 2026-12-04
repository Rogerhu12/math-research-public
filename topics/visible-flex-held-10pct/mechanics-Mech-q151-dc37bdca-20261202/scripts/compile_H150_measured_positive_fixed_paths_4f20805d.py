"""Read one H150 thickness, keeping every positive state and its actual parent."""
import argparse
from pathlib import Path
import hashlib
import subprocess
import sys

import compile_original48_H150_h010_h020_actual_positive_curves_4f20805d as common


def read_series(base, plan):
    def read(key):
        item = plan[key]
        return common.checked(base / item["path"], item["sha256"])

    import json
    h = plan["h_mm"]
    prefix = f"H150_h{round(100*h):03d}"
    anchors = common.csv_rows(read("free_anchors"))
    reference = next(row for row in anchors if row["case"] == prefix + "-zero90")
    C0 = float(reference["C0_mm"])
    natural = next(row for row in common.csv_rows(read("natural_reference"))
                   if row["kind"] == "analytic_natural_field" and int(row["angle_deg"]) == 0
                   and int(row["i_from_full"]) == 0)
    common.require(float(natural["total_J"]) == 0 and abs(float(natural["G5_C_mm"]) - C0) < 1e-12,
                   "Different zero-displacement H150 natural configuration")
    fields = {(h, 0, 0): dict(C_mm=C0, S_mm=0., U_J=0., Um_J=0., Ub_J=0., radial_force_N=0.,
              torque_Nm=0., mid_abs=0., exterior_abs=0., interior_abs=0., surface_max_abs=0.,
              B_registered_rms_mm=None, x_sha256=natural["x_sha256"], incoming_x_sha256=None,
              point_sha256=plan["natural_reference"]["sha256"], G3_projected_inf=0.,
              G5_projected_inf=0., energy_force_2pct=None, mid_and_each_face_2pct=None)}

    def add(angle, index, observables, x, previous, source, g3, g5, force, faces):
        key = (h, angle, index)
        common.require(key not in fields and g3 <= 2e-5 and g5 <= 2e-5,
                       "Duplicate control or unqualified source equilibrium")
        fields[key] = dict(**common.from_table(observables), x_sha256=x, incoming_x_sha256=previous,
                           point_sha256=source, G3_projected_inf=g3, G5_projected_inf=g5,
                           energy_force_2pct=force, mid_and_each_face_2pct=faces)

    for point in json.loads(read("full_anchors"))["states"]:
        if point["h_mm"] == h:
            g3, g5 = point["G3"], point["G5"]
            common.require(g3["stationarity_pass"] and g5["stationarity_pass"], "Unqualified full endpoint")
            add(point["degree"], 0, g5, point["actual_L2_field"]["x_sha256"], None,
                point["source_result_sha256"], g3["projected_inf"], g5["projected_inf"],
                point["source_force_energy_and_amplitude_2pct"],
                point["source_midsurface_and_maximum_face_2pct"] and all(point["source_each_physical_face_2pct"].values()))

    for row in common.csv_rows(read("first_two")):
        if float(row["h_mm"]) == h:
            common.require(row["size"] == "H150" and float(row["scale"]) == 1
                           and int(row["index"]) in (1,2) and row["stationarity_both"] == "true",
                           "Different first two signed controls")
            add(int(row["degree"]), int(row["index"]), row, row["x_sha256"], row["incoming_x_sha256"],
                row["source_sha256"], float(row["G3_full_inf"]), float(row["G5_full_inf"]),
                row["energy_force_amplitude_2pct"] == "true",
                all(row[k] == "true" for k in ("mid_and_cross_face_2pct", "exterior_2pct", "interior_2pct")))

    for batch in plan["groups"]:
        directory = base / batch["output"]
        source = common.document(directory / "source.json", batch["source_sha256"])
        summary = common.document(directory / "path_summary.json", batch["summary_sha256"])
        common.checked(base / batch["physics_plan"], batch["physics_plan_sha256"])
        common.require(source["native_grid"] == [48,128] and source["contract"] == summary["contract"]
                       and source["parameter_sha256"] == batch["physics_plan_sha256"]
                       and len(summary["states"]) == batch["total_recorded_states"], "Wrong path producer")
        chosen = 0
        for label, record in summary["states"].items():
            if not label.startswith(prefix + "-"):
                continue
            p = common.document(directory / record["result"], record["result_sha256"])
            common.require(p["h_mm"] == h and p["size"] == "H150" and p["scale"] == 1
                           and p["n_coeff"] == 2985 and p["G5_source_blocks"] == 556
                           and p["label"] == label and p["contract"] == summary["contract"]
                           and p["field"] == record["field"] and p["control"]["target_mm"] is not None
                           and record["chain_source_qualified"] and p["chain_source_qualified"]
                           and p["source_stationarity_both"], "Unqualified source field " + label)
            delta = p["quadrature"]
            add(p["degree"], p["index"], p["G5"], p["field"]["x_sha256"],
                p["actual_previous_parent"]["field"]["x_sha256"], record["result_sha256"],
                p["G3"]["projected_inf"], p["G5"]["projected_inf"], delta["energy_force_amplitude_2pct"],
                delta["membrane_and_cross_surface_peak_2pct"] and all(delta["each_physical_face_2pct"].values()))
            chosen += 1
        common.require(chosen == batch["selected_states"], "Missing selected actual fields")
    expected = {(h, deg, i) for deg in (0,30,45,60,90) for i in range(24)}
    common.require(set(fields) == expected, "The five complete positive-control histories are required")
    return fields, anchors


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--plan", type=Path, required=True)
    ap.add_argument("--plan-sha", required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    plan = common.document(args.base / args.plan, args.plan_sha)
    for name, checksum in plan["operators"].items():
        common.checked(args.base / "scripts" / name, checksum)
    fields, anchors = read_series(args.base, plan)
    args.out.mkdir(parents=True, exist_ok=True)
    common.one(args.out, plan["h_mm"], fields, anchors, args.plan_sha)
    stem = f"H150_h{round(100*plan['h_mm']):03d}_L2_120_positive_fixed_amplitudes"
    summary = args.out / (stem + ".json")
    renderer = args.base / "scripts" / "plot_actual_original48_positive_curve_summary_4f20805d.py"
    subprocess.run([sys.executable, str(renderer), "--table", str(args.out / (stem + ".csv")),
                    "--summary", str(summary), "--summary-sha", hashlib.sha256(summary.read_bytes()).hexdigest(),
                    "--out", str(args.out)], check=True)


if __name__ == "__main__":
    main()
