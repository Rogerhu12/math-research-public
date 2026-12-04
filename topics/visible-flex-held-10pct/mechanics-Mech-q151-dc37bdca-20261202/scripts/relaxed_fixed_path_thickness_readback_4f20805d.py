"""Read signed tables; distinguish frozen-field Koiter powers from relaxation.

This performs scalar algebra on the signed legacy F15 tables.  It neither
integrates a new field nor establishes stationarity in the later joint spaces.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def number(value):
    return None if value is None or value == "" else float(value)


def flag(value):
    if value is None or value == "":
        return None
    assert value.lower() in ("true", "false", "0", "1")
    return value.lower() in ("true", "1")


def read_source(task, source, c0):
    raw = (task / source["path"]).read_bytes()
    assert digest(raw) == source["sha256"], source["path"]
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))
    assert len(rows) == 125
    out = {}
    for row in rows:
        old_h060 = "angle_deg" in row
        names = ("angle_deg", "i_from_full", "G5_C_mm", "total_J",
                 "membrane_J", "bending_J", "G3_full_inf", "G5_full_inf",
                 "G3_G5_energy_force_2pct", "G3_G5_each_face_2pct") if old_h060 else (
                 "degree", "i", "C_mm", "U_J", "Um_J", "Ub_J",
                 "G3_projected_inf", "G5_projected_inf", "energy_force_2pct",
                 "mid_and_each_face_2pct")
        a, i, c, u, um, ub, g3, g5, energy, faces = names
        key = (int(row[a]), int(row[i]))
        assert key not in out
        record = dict(angle_deg=key[0], i_from_full=key[1],
                      measured_C_mm=float(row[c]), total_J=float(row[u]),
                      membrane_J=float(row[um]), bending_J=float(row[ub]),
                      own_space_G3_inf=number(row.get(g3)),
                      own_space_G5_inf=number(row.get(g5)),
                      old_source_energy_force_2pct=flag(row.get(energy)),
                      old_source_each_face_2pct=flag(row.get(faces)),
                      x_sha256=row["x_sha256"],
                      old_point_or_origin=row.get("origin", row.get("point_sha256")))
        assert abs(record["measured_C_mm"] - c0 * (1-key[1]/24)) < 1e-6
        assert abs(record["total_J"] - record["membrane_J"] - record["bending_J"]) < 1e-13
        assert record["membrane_J"] >= 0 and record["bending_J"] >= 0
        out[key] = record
    assert set(out) == {(a, i) for a in (0, 30, 45, 60, 90) for i in range(25)}
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    plan_bytes = args.plan.read_bytes()
    plan = json.loads(plan_bytes)
    sources = sorted(plan["sources"], key=lambda x: x["h_mm"])
    tables = {s["h_mm"]: read_source(args.task, s, plan["C0_mm"]) for s in sources}
    key = (plan["example_angle_deg"], plan["example_i_from_full"])
    ref_h = plan["frozen_reference_h_mm"]
    reference = tables[ref_h][key]
    example = []
    previous = None
    for source in sources:
        h = source["h_mm"]
        row = dict(h_mm=h, **tables[h][key])
        ratio = h/ref_h
        row.update(frozen_reference_h_mm=ref_h,
                   frozen_reference_x_sha256=reference["x_sha256"],
                   frozen_membrane_J=reference["membrane_J"]*ratio,
                   frozen_bending_J=reference["bending_J"]*ratio**3,
                   membrane_adjacent_log_slope=None,
                   bending_adjacent_log_slope=None,
                   source_csv=source["path"], source_sha256=source["sha256"])
        if previous is not None:
            for component in ("membrane", "bending"):
                row[component+"_adjacent_log_slope"] = math.log(
                    row[component+"_J"]/previous[component+"_J"])/math.log(h/previous["h_mm"])
        example.append(row)
        previous = row

    # Each integral is the one already recorded for its original field.  These
    # cross-thickness numbers do not constitute new common-rule integrations.
    comparisons = []
    for target in sources:
        ht = target["h_mm"]
        for source in sources:
            hs = source["h_mm"]
            if hs == ht:
                continue
            values = []
            for control, field in tables[hs].items():
                ratio = ht/hs
                trial = field["membrane_J"]*ratio + field["bending_J"]*ratio**3
                value = tables[ht][control]["total_J"]
                values.append((trial-value, control, trial, value))
            minimum = min(values)
            comparisons.append(dict(source_h_mm=hs, target_h_mm=ht, controls=len(values),
                negative_differences=sum(v[0] < 0 for v in values),
                minimum_trial_minus_target_J=minimum[0],
                minimum_angle_deg=minimum[1][0], minimum_i_from_full=minimum[1][1],
                maximum_trial_minus_target_J=max(v[0] for v in values)))

    out = args.out
    (out/"results").mkdir(parents=True, exist_ok=True)
    (out/"figures").mkdir(parents=True, exist_ok=True)
    stem = "relaxed_fixed_path_thickness_readback_4f20805d"
    csv_path = out/"results/relaxed_half45_thickness_components_4f20805d.csv"
    with csv_path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(example[0]))
        writer.writeheader()
        writer.writerows(example)
    result = dict(schema="q151-signed-legacy-field-thickness-algebra-v1",
        session=plan["session"], source_commit=plan["source_commit"],
        source_scope="Original public engineering CSV tables only",
        script_sha256=digest(Path(__file__).read_bytes()), plan_sha256=digest(plan_bytes),
        sources=sources, scalar_controls=625,
        frozen_field_law=dict(membrane="Um(X,h)=Um(X,hr)*(h/hr)",
                              bending="Ub(X,h)=Ub(X,hr)*(h/hr)^3"),
        example=example, cross_thickness_algebra=comparisons,
        cross_thickness_comparisons=sum(v["controls"] for v in comparisons),
        cross_thickness_negative_differences=sum(v["negative_differences"] for v in comparisons),
        limits=[
            "Only scalar recombination of each original field's recorded integrals; no new common-rule integration.",
            "Legacy F15 fields: later measured material directions invalidate joint-space stationarity at the sampled half amplitudes.",
            "No new displacement-space convergence, global-minimum claim, escape barrier, or critical thickness follows.",
            "Blank original gradients or source checks stay null; they are not converted to zero or pass.",
            "The pure powers apply to one fixed geometric field, not to differently relaxed fields at different thicknesses."],
        csv=dict(path="results/"+csv_path.name, bytes=csv_path.stat().st_size,
                 sha256=digest(csv_path.read_bytes())))
    (out/"results"/(stem+".json")).write_text(
        json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)+"\n")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import NullFormatter
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.5), layout="constrained")
    h = [r["h_mm"] for r in example]
    for axis, component, color, power in zip(axes, ("membrane", "bending"),
                                            ("#166ca4", "#b75617"), (1, 3)):
        axis.loglog(h, [r[component+"_J"] for r in example], "o-", color=color,
                    linewidth=2, label="Separately relaxed legacy F15 fields")
        axis.loglog(h, [r["frozen_"+component+"_J"] for r in example], "--",
                    color="#42464d", linewidth=1.7, label=f"Frozen h=0.6 field: h^{power}")
        axis.set_title(component.capitalize()+" energy", loc="left", fontweight="bold")
        axis.set_xlabel("Thickness h [mm]")
        axis.set_ylabel("Energy [J]")
        axis.set_xticks(h, [str(v) for v in h])
        axis.xaxis.set_minor_formatter(NullFormatter())
        axis.grid(True, which="major", alpha=.2)
        axis.legend(fontsize=8, loc="best")
    fig.suptitle("H150: fixed orientation 45 deg, C/C0 = 1/2\n"
                 "Legacy F15 readback; joint material-space convergence remains open",
                 fontsize=12)
    fig.savefig(out/"figures/relaxed_half45_and_frozen_field_thickness_4f20805d.png", dpi=160)
    plt.close(fig)
    print(json.dumps(dict(controls=625, cross_comparisons=result["cross_thickness_comparisons"],
        negative_differences=result["cross_thickness_negative_differences"],
        membrane_slopes=[r["membrane_adjacent_log_slope"] for r in example[1:]],
        bending_slopes=[r["bending_adjacent_log_slope"] for r in example[1:]])))


if __name__ == "__main__":
    main()
