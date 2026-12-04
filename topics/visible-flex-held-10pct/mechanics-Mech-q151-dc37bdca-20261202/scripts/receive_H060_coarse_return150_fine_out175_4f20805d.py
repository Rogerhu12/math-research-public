"""Compare true G5 histories at common controls and read the coarse return checkpoint."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
from zipfile import ZipFile

import numpy as np


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(ok, what):
    if not ok:
        raise ValueError(what)


def run_doc(base, plan):
    data = (base / plan["manifest"]).read_bytes()
    check(digest(data) == plan["sha256"], "Different producer")
    value = json.loads(data)
    check(value["source_sha"] == plan["source_commit"], "Different source")
    return value


def signed(z, run, member):
    data = z.read(member)
    record = run["outputs"][member]
    check(len(data) == record["bytes"] and digest(data) == record["sha256"], member)
    return data


def vector(z, manifest, ref, name, key):
    member = ref["member"]
    data = signed(z, manifest, member)
    check(digest(data) == ref["npz_sha256"], member)
    with np.load(io.BytesIO(data), allow_pickle=False) as npz:
        x = npz[name]
        check(x.shape == (3009,) and np.isfinite(x).all() and
              digest(x.tobytes()) == ref[key] == manifest["outputs"][member]["npy_raw_payload_sha256"][name + ".npy"], member)


KEYS = ("C_mm", "total_J", "membrane_J", "bending_J", "torque_Nm", "membrane_peak_abs",
        "exterior_peak_abs", "interior_peak_abs", "maximum_surface_abs")


def compare(table, deg, a, b, axis):
    for key in KEYS:
        x, y = a[key], b[key]
        absolute = abs(x - y)
        ratio = absolute / abs(y) if y else None
        table.append(dict(axis=axis, degree=deg, quantity=key, first=x, second=y, absolute_difference=absolute,
                          relative_to_second=ratio, passes_2pct=None if ratio is None else ratio <= .02,
                          first_x=a["field"]["x_sha256"], second_x=b["field"]["x_sha256"]))


def work(rows):
    return sum(.5 * (a["torque_Nm"] + b["torque_Nm"]) * math.radians(b["degree"] - a["degree"])
               for a, b in zip(rows, rows[1:]))


def receive(base, config, archives, output):
    plan = json.loads(config.read_bytes())
    first = run_doc(base, plan["first"])
    manifests = {}
    histories = {}
    mismatches, coarse_diagnostics = [], []
    for label, file in zip(("coarse", "fine"), archives):
        contract = plan[label]
        run = run_doc(base, contract)
        manifests[label] = run
        with file.open("rb") as f:
            check(file.stat().st_size == contract["zip_bytes"] and
                  hashlib.file_digest(f, "sha256").hexdigest() == contract["zip_sha256"], label)
        with ZipFile(file) as z:
            load = lambda n: json.loads(signed(z, run, n))
            summary = load("path_summary.json")
            rows = summary["actual_rows"]
            histories[label] = rows
            identity = load("history_identity.json")
            check(summary["contract"] == identity["contract"] and rows[0]["field"]["analytic_undeformed_A"]
                  and not summary["full_control_history_complete"] and all(r["source_stationarity_both"] for r in rows[1:]), label)
            if label == "fine":
                check([r["degree"] for r in rows] == [2.5 * i for i in range(71)], "Fine controls")
                continue
            check([r["degree"] for r in rows] == list(range(0,181,5)) + list(range(175,149,-5)), "Coarse controls")
            for i, r in enumerate(rows[1:], 1):
                point = load(r["document"])
                check(point["field"] == r["field"] and r["document_sha256"] == run["outputs"][r["document"]]["sha256"], r["document"])
                vector(z, run, point["field"], "x", "x_sha256")
                prev = rows[i-1]
                parent = point["actual_previous_parent"]
                if i == 1:
                    check(parent["kind"] == "natural_A_to_direct_material_F5" and
                          parent["natural_A_x_sha256"] == prev["field"]["x_sha256"], "First point")
                else:
                    check(parent == {k:prev[k] for k in ("index","degree","field","node_contract","document_sha256")}, "Previous point")
                for rule in ("G3","G5"):
                    g = point[rule+"_force"]
                    v = point[rule]
                    check(g["x_sha256"] == r["field"]["x_sha256"] and v["constraint_pose_pass"] and
                          v["stationarity_pass"] and max(v["projected_inf"],v["old_L1_reference_projected_inf"]) <= v["stationarity_gate"],
                          r["document"] + " " + rule)
                    if i == 1:
                        # The first pair remains in its original producer. The new archive carries the accepted point and field.
                        record = first["outputs"][g["member"]]
                        check(record["sha256"] == g["npz_sha256"] and record["npy_raw_payload_sha256"]["g.npy"] == g["g_payload_sha256"], "Original 5-degree gradient")
                    else:
                        vector(z, run, g, "g", "g_payload_sha256")
                for key, m in point["source_quadrature"]["all_observables"].items():
                    if m["passes_fine_2pct"] is not True:
                        mismatches.append(dict(index=i,degree=r["degree"],quantity=key,**m))
                coarse_diagnostics.append(dict(index=i,degree=r["degree"],leg=r["leg"],x=r["field"]["x_sha256"],
                                               G3_ginf=point["G3"]["projected_inf"],G5_ginf=point["G5"]["projected_inf"],
                                               B_registered_rms_mm=point["G5"]["B_registered_rms_mm"]))
            replay = load("boundary_replay/receipt.json")
            check([p["index"] for p in replay["completed_boundary_points"]] == list(range(9,28)) and
                  all(rows[p["index"]]["field"]["x_sha256"] == p["x_sha256"] for p in replay["completed_boundary_points"]), "Boundary replay")
            stop = load("points/cycle_043/progress.json")
            parent = stop["actual_previous_parent"]
            check(parent["index"] == 42 and parent["field"] == rows[42]["field"] and stop["field"]["iteration"] == 1, "Return resume")
            vector(z,run,stop["field"],"x","x_sha256")
            cache = load("points/cycle_043/corrector_resume_cache.json")
            arn = "points/cycle_043/corrector_resume_cache.npz"
            with z.open(arn) as buffered:
                file_digest = hashlib.file_digest(buffered, "sha256").hexdigest()
                check(file_digest == run["outputs"][arn]["sha256"], arn)
                buffered.seek(0)
                with ZipFile(buffered) as packed:
                    payloads = {}
                    for member in packed.namelist():
                        with packed.open(member) as stream:
                            version = np.lib.format.read_magic(stream)
                            check(version in ((1,0),(2,0)), member)
                            read_header = np.lib.format.read_array_header_1_0 if version == (1,0) else np.lib.format.read_array_header_2_0
                            shape, fortran_order, dtype = read_header(stream)
                            check(not dtype.hasobject, member)
                            payloads[Path(member).stem] = hashlib.file_digest(stream, "sha256").hexdigest()
                    check({k+".npy":v for k,v in payloads.items()} == run["outputs"][arn]["npy_raw_payload_sha256"], "Return numerical cache")
            pending = dict(index=43,degree=145,leg="return",x=stop["field"],last_iteration=stop["history"][-1],
                           cache_sha256=file_digest,cache_contents=payloads)
    coarse, fine = histories["coarse"], histories["fine"]
    table = []
    for i in range(1,36):
        compare(table,coarse[i]["degree"],coarse[i],fine[2*i],"out_5_vs_2p5")
    common = table.copy()
    for r in coarse[37:]:
        compare(table,r["degree"],coarse[int(r["degree"]/5)],r,"out_vs_return_5")
    outside = [q for q in common if q["passes_2pct"] is not True]
    check(all(45 <= q["degree"] <= 135 and q["quantity"] in ("C_mm","torque_Nm") for q in outside), "Different step failures")
    other = [q for q in common if not (45 <= q["degree"] <= 135 and q["quantity"] in ("C_mm","torque_Nm"))]
    result = dict(source=config.name, producers=plan, accepted_coarse=43,accepted_fine=71, coarse_loaded_fields=coarse_diagnostics,
                  coarse_source_exceptions=mismatches, coarse_source_comparisons=420, common_counts=dict(
                      total=len(common), passed=sum(q["passes_2pct"] is True for q in common), relative_failed=sum(q["passes_2pct"] is False for q in common),
                      undefined=sum(q["passes_2pct"] is None for q in common), other_count=len(other), largest_other=max(other,key=lambda q:q["relative_to_second"]),
                      amplitude_maximum_absolute_exception_mm=max(q["absolute_difference"] for q in outside if q["quantity"]=="C_mm"),
                      torque_maximum_absolute_exception_Nm=max(q["absolute_difference"] for q in outside if q["quantity"]=="torque_Nm")),
                  confirmed_boundary=dict(count=len(replay["completed_boundary_points"]),first=replay["completed_boundary_points"][0],
                      last=replay["completed_boundary_points"][-1], source=replay["source"],next_evaluated_control=replay["evaluated_controls"][-1]),
                  trapezoidal_drive_work_J=dict(coarse_out_to175=work(coarse[:36]),fine_out_to175=work(fine),coarse_out_to180=work(coarse[:37]),
                      coarse_return180_to150=work(coarse[36:]),full_cycle_work=None),coarse_return_pending=pending)
    output.mkdir(parents=True,exist_ok=True)
    stem="H060_actual_coarse_return150_and_fine_out175_4f20805d"
    (output/(stem+".json")).write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    with (output/(stem+".csv")).open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=table[0],lineterminator="\n");writer.writeheader();writer.writerows(table)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("base","plan","coarse-zip","fine-zip","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    a=parser.parse_args()
    receive(a.base,a.plan,(a.coarse_zip,a.fine_zip),a.out)
