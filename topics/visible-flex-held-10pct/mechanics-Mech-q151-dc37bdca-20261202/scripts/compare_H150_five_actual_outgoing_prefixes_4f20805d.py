"""Compare five wall thicknesses at the same five measured outward controls."""

import argparse
import csv
import hashlib
import json
from pathlib import Path


def read_source(base, spec):
    data = (base / spec["file"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != spec["sha256"]:
        raise ValueError(f"Different measured prefix: {spec['file']}")
    return json.loads(data)


def common_fields(data, spec):
    angles = (5, 10, 15, 20, 25)
    if spec["wall_mm"] == .6:
        actual = data["actual_rows"]["step5"]
        if not data["source_quad_gates_pass_for_all_received_points"]:
            raise ValueError("Unqualified G3/G5 source readings")
        c0 = actual[0]["C_mm"]
        records = [(point["degree"], point, point["field"]["x_sha256"])
                   for point in actual if point["source_stationarity_both"] and point["leg"] == "out"]
    else:
        if data["wall_mm"] != spec["wall_mm"] or data["geometry"] != "H150":
            raise ValueError("Different material thickness or dimensions")
        gates = data["accepted_source_axis"]
        if gates["passing"] != gates["applicable"]:
            raise ValueError("Incomplete two-rule comparison on accepted fields")
        c0 = data["analytic_start"]["C_mm"]
        records = [(point["degree"], point["G5"], point["field"]["x_sha256"])
                   for point in data["fields"] if point["accepted"]]
    selected = [row for row in records if row[0] in angles]
    if tuple(row[0] for row in selected) != angles or c0 <= 0:
        raise ValueError("Incomplete or repeated outward controls")
    return c0, selected


def comparison(base, plan):
    rows = []
    for spec in plan["sources"]:
        h = spec["wall_mm"]
        c0, fields = common_fields(read_source(base, spec), spec)
        for degree, field, xsha in fields:
            e, m, b = (field[key] for key in ("total_J", "membrane_J", "bending_J"))
            torque = field["torque_Nm"]
            rows.append(dict(thickness_mm=h, physical_angle_deg=degree, C_mm=field["C_mm"],
                C_over_C0=field["C_mm"]/c0, G5_total_J=e, G5_membrane_J=m, G5_bending_J=b,
                bending_fraction=b/e, G5_torque_Nm=torque, G5_two_face_abs_peak=field["maximum_surface_abs"],
                total_J_per_mm3_thickness=e/h**3, torque_Nm_per_mm3_thickness=torque/h**3,
                actual_x_sha256=xsha))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = comparison(args.base, json.loads(args.plan.read_bytes()))
    with args.out.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
