"""Compare four returned H150 displacement fields under matched amplitude/phase controls."""
import argparse
import csv
import gzip
import itertools
import json
import math
from pathlib import Path

import amplitude_thickness_competitors_4f20805d as saved

TAGS = ("010", "020", "040", "060")
STEM = "free_shell_H150_four_thickness_competitors_4f20805d"
TOL = 1e-14  # J, the absolute sign tolerance in the original two-thickness comparison
QLEVELS = ("native", "fine")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_signed_cases():
    data, sources, controls, endpoint_coarse = {}, {}, {}, {}
    for tag in TAGS:
        data[tag], sources[tag] = saved.load_case(tag)
        root = saved.BASE / "results/runs" / saved.RUN / ("extension-1-free-all-H150-h" + tag + "-K17")
        receipt = json.loads((root / "run.json").read_bytes())
        require(receipt["case"] == "free-all-H150-h" + tag + "-K17", "Wrong case")
        for kind in ("amplitude", "cycle"):
            doc, rows = data[tag][kind]
            expected = 250 if kind == "amplitude" else 74
            ref = data["010"][kind][0]
            for k in ("size", "scale", "nr", "nt", "K", "M", "n_coeff", "C0_mm", "raw_angles_deg",
                      "intervals", "step_deg", "kind", "stationarity_gate"):
                require(doc[k] == ref[k], "Different control, trial space, or native grid: " + k)
            for k in ("source_revision", "script_sha256", "input_sha256", "parameter_sha256", "numpy"):
                require(doc["provenance"][k] == ref["provenance"][k], "Different producer: " + k)
            require(doc["h_mm"] == int(tag) / 100 and len(rows) == expected, "Thickness or coverage")
            native_name, = [n for n in receipt["outputs"] if n.startswith("4f20805d-" + kind) and n.endswith(".json")]
            rb_name = native_name[:-5] + "-readback.json.gz"
            rb_path = root / "output" / rb_name
            sources[tag][rb_name] = saved.sha(rb_path)
            require(sources[tag][rb_name] == receipt["outputs"][rb_name]["sha256"], "Readback digest")
            with gzip.open(rb_path, "rt") as f:
                rb = json.load(f)
            require(rb["complete"] and rb["request"]["path_sha256"] == sources[tag][native_name]
                    and rb["request"]["checkpoint_signature"] == doc["checkpoint_signature"]
                    and rb["producer"] == doc["provenance"] and len(rb["records"]) == expected, "Wrong fields")
            require([(v["nr"], v["nt"], v["gauss_order"], v["hotspot_rounds"])
                     for v in (rb["readback_grids"]["1"], rb["readback_grids"]["2"])]
                    == [(48, 128, 4, 1), (96, 256, 4, 1)], "Different audit grids")
            max_ring_error, max_ray_error, min_registration = 0., 0., math.inf
            for i, (s, row, q) in enumerate(zip(doc["states"], rows, rb["records"], strict=True)):
                require(i == q["ordinal"] and row["x_sha256"] == q["x_sha256"]
                        and all(s[k] == q[k] == ref["states"][i][k] for k in ("branch", "degree", "index", "target_mm")),
                        "Different state/control identity")
                require(saved.part(row, True) == saved.part(q["fine"], True), "Different fine energies")
                if ((kind == "amplitude" and s["degree"] == 30 and s["target_mm"] == 0. and s["branch"] == "from-full")
                        or (kind == "cycle" and s["degree"] == 30 and s["branch"] == "forward")):
                    endpoint_coarse[tag, kind] = saved.part(q["coarse"], True)
                ring = q["controls_fine"]["native_ring_C_S_mm"]
                max_ring_error = max(max_ring_error, abs(ring[0] - s["C_mm"]), abs(ring[1] - s["S_mm"]))
                radial_error = abs(s["C_mm"] - s["target_mm"]) if kind == "amplitude" else max(0., -s["C_mm"])
                max_ray_error = max(max_ray_error, radial_error, abs(s["S_mm"]))
                min_registration = min(min_registration, s["registration_min_eigen_mm2"])
            require(max(max_ring_error, max_ray_error) <= 1e-7 and min_registration > 0, "Control feasibility")
            controls[tag + "_" + kind] = dict(max_saved_ring_replay_error_mm=max_ring_error,
                                              max_native_control_error_mm=max_ray_error,
                                              min_registration_eigenvalue_mm2=min_registration)
    return data, sources, controls, endpoint_coarse


def record(data, tag, kind, i, level):
    doc, fine = data[tag][kind]
    return saved.part(fine[i] if level == "fine" else doc["states"][i], level == "fine")


def limits(rows):
    return min(rows, key=lambda v: v[0]), max(rows, key=lambda v: v[0])


def witness(row):
    excess, target_tag, i, source_tag, j, own, alternate, degree, branch, alt_branch, fraction = row
    return dict(excess_J=excess, target_tag=target_tag, target_ordinal=i, source_tag=source_tag,
                source_ordinal=j, own_J=own, alternative_J=alternate, degree=degree,
                target_branch=branch, source_branch=alt_branch, fixed_C_fraction=fraction)


def summarize(rows):
    low, high = limits(rows)
    return dict(tests=len(rows), lower_pairs=sum(v[0] < -TOL for v in rows),
                targets_with_lower=len({(v[1], v[2]) for v in rows if v[0] < -TOL}),
                tests_within_sign_tolerance=sum(abs(v[0]) <= TOL for v in rows),
                largest_resolved_lowering_J=max(0., -low[0]) if low[0] < -TOL else 0.,
                least_excess=witness(low), greatest_excess=witness(high))


def competitors(data):
    small_table, totals = [], {}
    for kind, level in itertools.product(("amplitude", "cycle"), QLEVELS):
        cohorts = {"same_history": [], "both_histories": []}
        for target, source in itertools.permutations(TAGS, 2):
            td = data[target][kind][0]
            sd = data[source][kind][0]
            ratio = td["h_mm"] / sd["h_mm"]
            groups = {}
            for j, s in enumerate(sd["states"]):
                groups.setdefault((s["degree"], s["target_mm"]), []).append(j)
            pair = {mode: [] for mode in cohorts}
            for i, t in enumerate(td["states"]):
                own = record(data, target, kind, i, level)[2]
                matches = groups[(t["degree"], t["target_mm"])]
                require(len(matches) == 2, "Both histories must match the physical control")
                require(sum(sd["states"][j]["branch"] == t["branch"] for j in matches) == 1, "History pairing")
                for j in matches:
                    alt = sd["states"][j]
                    m, b, _ = record(data, source, kind, j, level)
                    energy = ratio * m + ratio**3 * b
                    frac = t["target_mm"] / td["C0_mm"] if kind == "amplitude" else None
                    v = (energy - own, target, i, source, j, own, energy, t["degree"],
                         t["branch"], alt["branch"], frac)
                    pair["both_histories"].append(v)
                    if alt["branch"] == t["branch"]:
                        pair["same_history"].append(v)
            for mode, rows in pair.items():
                cohorts[mode].extend(rows)
                stats = summarize(rows)
                lo, hi = stats.pop("least_excess"), stats.pop("greatest_excess")
                row = dict(kind=kind, level=level, matching=mode, target_h_mm=td["h_mm"],
                           source_h_mm=sd["h_mm"], **stats)
                for suffix, w in (("min", lo), ("max", hi)):
                    row.update({suffix + "_" + key: w[key] for key in
                                ("excess_J", "target_ordinal", "source_ordinal", "degree", "target_branch",
                                 "source_branch", "fixed_C_fraction", "own_J", "alternative_J")})
                small_table.append(row)
        totals[kind + "_" + level] = {mode: summarize(rows) for mode, rows in cohorts.items()}
    return small_table, totals


def reference():
    base = saved.BASE / "results/runs/46709564962/phase-fine"
    angles, summary = base / "phase_q151_n512_g4.csv", base / "phase_summary_n512_g4.json"
    require(saved.sha(angles) == saved.PHASE_SHA, "Prescribed phase path changed")
    require(saved.sha(summary) == "12a629540698aae0c058220f24a614842cf926a8f05fb21e01b12b3be7e00071", "Prescribed bending reference changed")
    meta = json.loads(summary.read_bytes())["models"]["q151"]
    with angles.open(newline="") as f:
        path = [(float(s["alpha_deg"]), float(s["Um_J"]), float(s["Ub_J"])) for s in csv.DictReader(f)]
    return meta, path, {p.name: saved.sha(p) for p in (angles, summary)}


def endpoints(data, meta, prescribed_path, endpoint_coarse):
    values = []
    powers = []
    for tag in TAGS:
        ad, af = data[tag]["amplitude"]
        cd, cf = data[tag]["cycle"]
        h = ad["h_mm"]
        scale = h / .6
        zero, = [i for i, s in enumerate(ad["states"]) if s["degree"] == 30 and s["branch"] == "from-full"
                 and s["target_mm"] == 0.]
        well, = [i for i, s in enumerate(cd["states"]) if s["degree"] == 30 and s["branch"] == "forward"]
        zeros = [i for i, s in enumerate(ad["states"]) if s["target_mm"] == 0.]
        require(len(zeros) == 10, "Incomplete zero-amplitude histories")
        ref = [(a, scale*m + scale**3*b) for a, m, b in prescribed_path]
        root, = [u for a, u in ref if abs(a) < 1e-10]
        max_angle, max_u = max(ref, key=lambda v: v[1])
        bend_barrier = scale**3 * meta["bending_max_J"]
        total_barrier = max_u - root
        item = dict(h_mm=h, zero_ordinal=zero, zero_x_sha256=af[zero]["x_sha256"],
                    phase_well_ordinal=well, phase_well_x_sha256=cf[well]["x_sha256"],
                    phase_well_C_over_C0=cd["states"][well]["C_over_C0"],
                    phase_well_negative_modes=cd["states"][well]["negative_modes"],
                    zero_native_projected_inf=ad["states"][zero]["projected_gradient"],
                    phase_well_native_projected_inf=cd["states"][well]["projected_gradient"],
                    zero_fine_projected_inf=float(af[zero]["fine_residual"]),
                    phase_well_fine_projected_inf=float(cf[well]["fine_residual"]),
                    stationarity_limit=ad["stationarity_gate"], prescribed_bending_reference_J=bend_barrier,
                    prescribed_total_peak_minus_start_J=total_barrier, prescribed_total_peak_degree=max_angle)
        for level in QLEVELS:
            m, b, u = record(data, tag, "amplitude", zero, level)
            wm, wb, wu = record(data, tag, "cycle", well, level)
            totals = [record(data, tag, "amplitude", i, level)[2] for i in zeros]
            item[level] = dict(zero_membrane_J=m, zero_bending_J=b, zero_total_J=u,
                               zero_M_over_h_J_per_mm=m/h, zero_B_over_h3_J_per_mm3=b/h**3,
                               ten_zero_states_total_energy_spread_J=max(totals)-min(totals),
                               well_membrane_J=wm, well_bending_J=wb, well_total_J=wu,
                               zero_minus_well_J=u-wu, zero_minus_well_over_prescribed_bending=(u-wu)/bend_barrier,
                               zero_minus_well_over_prescribed_total=(u-wu)/total_barrier)
        # Compare the endpoint difference itself on the independently sampled coarse and fine charts.
        cm, cb, cu = endpoint_coarse[tag, "amplitude"]
        cwm, cwb, cwu = endpoint_coarse[tag, "cycle"]
        coarse_gaps = {"membrane_J": cm-cwm, "bending_J": cb-cwb, "total_J": cu-cwu}
        change = {}
        for key, coarse in coarse_gaps.items():
            fine = item["fine"]["zero_" + key] - item["fine"]["well_" + key]
            diff = abs(fine-coarse)
            relative = diff / abs(fine) if fine != 0 else None
            change[key] = dict(coarse_J=coarse, fine_J=fine, absolute_change_J=diff,
                               relative_to_fine=relative, within_2pct=relative <= .02 if relative is not None else None)
        item["fixed_zero_minus_well_quadrature"] = change
        if values:
            prior = values[-1]
            pair = dict(from_h_mm=prior["h_mm"], to_h_mm=h)
            for level in QLEVELS:
                pair[level] = {}
                for key in ("zero_membrane_J", "zero_bending_J", "zero_total_J", "zero_minus_well_J"):
                    lo, hi = prior[level][key], item[level][key]
                    pair[level][key] = math.log(hi / lo) / math.log(h / prior["h_mm"]) if min(lo, hi) > 0 else None
            powers.append(pair)
        values.append(item)
    return values, powers


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    require(saved.sha(Path(saved.__file__)) == "a4b178b64cf2ed5fa0fd4e35b215d988a0a820e29493d966e30c142dd11ef952",
            "Original signed-source loader changed")
    data, sources, control_checks, endpoint_coarse = load_signed_cases()
    table, totals = competitors(data)
    meta, path, reference_sources = reference()
    zeros, powers = endpoints(data, meta, path, endpoint_coarse)
    args.out.mkdir(parents=True, exist_ok=True)
    csv_path = args.out / (STEM + ".csv")
    with csv_path.open("w", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=table[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)
    result = dict(schema="q151-four-thickness-feasible-competitors-v1", source_revision=saved.REV,
                  run=saved.RUN, grid=[48,128,17,5], fine_quadrature=[96,256], source_sha256=sources,
                  prescribed_reference_sha256=reference_sources, script_sha256=saved.sha(Path(__file__)),
                  original_loader_sha256=saved.sha(Path(saved.__file__)), counts=totals,
                  sign_tolerance_J=TOL, formula="excess = (h_target/h_source)*U_membrane(source) + (h_target/h_source)^3*U_bending(source) - U_total(target)",
                  control_checks=control_checks, zero_and_30_degree_well=zeros, adjacent_effective_powers=powers,
                  zero_source="30-degree from-full path, zero target amplitude; agreement across all ten zero controls is reported.",
                  well_source="30-degree forward phase-only local stationary solution on the native grid.",
                  interpretation="A negative excess below tolerance gives a feasible lower-energy saved field at the target thickness; its existence can refute global minimality but is consistent with local stationarity. Absence of such a competitor concerns only the stored fields. Signed material-ring controls are common to all four H150 cases. The energy gap from the phase well to a fixed zero-amplitude endpoint is not an activation barrier. Effective powers describe neighboring sampled thicknesses; the relaxed field changes across thickness.",
                  matching="same_history uses the matching source branch; both_histories tests both source branches and includes same_history. Both use exactly the same prescribed material C and azimuth for amplitude, or the same azimuth with free nonnegative C for phase. Native and fine are separate quadratures of each recorded field.",
                  finite_space_converged=False, new_integrations=0, new_equilibria=0, comparison_csv=csv_path.name,
                  comparison_csv_sha256=saved.sha(csv_path))
    (args.out / (STEM + ".json")).write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps({k: [v["both_histories"]["lower_pairs"], v["both_histories"]["tests"]] for k, v in totals.items()}))


if __name__ == "__main__":
    main()
