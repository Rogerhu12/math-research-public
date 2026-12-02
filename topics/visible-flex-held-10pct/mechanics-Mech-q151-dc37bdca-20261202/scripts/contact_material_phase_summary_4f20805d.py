#!/usr/bin/env python3
"""Summarize actual material-sliding readbacks without solving a shell state."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path


BASE = Path(__file__).resolve().parent.parent
DEFAULT_PRODUCER_RECEIPT = BASE/"results/runs/46921753317/extension-1-contact-h060-compliant-free-L1/run.json"
PRODUCER_RECEIPT_SHA256 = "fe008cf28e117a5441d3ad7a35757a8094106a7d556f744d15ca55b00067bdef"
FIELD_INPUTS = ("15391484434/tensor.npz", "15391678210/cap-field.npz", "joined/cartesian-cap-basis.npz")


def read(path):
    def invalid(text):
        raise ValueError("Non-finite JSON constant: " + text)
    return json.loads(path.read_text(), parse_constant=invalid)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_producer(path, actual, observed_source):
    checksum = digest(path)
    require(checksum == PRODUCER_RECEIPT_SHA256, "Original held-cycle producer receipt SHA-256 differs")
    receipt = read(path)
    require(str(receipt["run_id"]) == str(observed_source["run_id"]) and
            receipt["case"] == "contact-h060-compliant-free-L1" and
            receipt["source_sha"] == observed_source["commit"] and receipt["solver_step"] == "success",
            "Producer identity differs")
    for key, member in (("cycle_sha256", "cycle.json"), ("states_sha256", "states.npz")):
        require(actual[key] == receipt["outputs"][member]["sha256"], "Different held-cycle source member: " + member)
    wanted = {name:receipt["source_fields_sha256"][name] for name in FIELD_INPUTS}
    require(actual["geometry_input_sha256"] == wanted,
            "Material reader geometry hashes differ from the three original producer inputs")
    return dict(file=str(path), sha256=checksum, run_id=receipt["run_id"], case=receipt["case"],
                source_commit=receipt["source_sha"], source_request_sha256=receipt["request_sha256"],
                checked_geometry_sha256=wanted, cycle_sha256=actual["cycle_sha256"],
                states_sha256=actual["states_sha256"])


def compare(a, b, tolerance=.02, quiet=1e-12):
    a, b = float(a), float(b)
    require(math.isfinite(a) and math.isfinite(b), "Non-finite comparison")
    absolute, scale = abs(a-b), max(abs(a), abs(b))
    return dict(first=a, second=b, absolute_difference=absolute,
                relative_difference=absolute/scale if scale > quiet else None,
                quiet_floor=quiet,
                passes=absolute <= (tolerance*scale if scale > quiet else quiet))


def state_map(data):
    states = data["states"]
    keys = [s["release_index"] for s in states]
    require(len(keys) == len(set(keys)), "Duplicate release indices")
    return {key: (index, row) for index, (key, row) in enumerate(zip(keys, states))}


def derivative(row, degree):
    matches = [r for r in row["derivatives"] if abs(r["halfwidth_deg"]-degree) < 1e-12]
    require(len(matches) == 1, "Missing unique phase derivative")
    return matches[0]


def sample(row, degree):
    matches = [r for r in row["path"] if abs(r["beta_deg"]-degree) < 1e-12]
    require(len(matches) == 1, "Missing unique phase sample")
    return matches[0]


def verify_derivative(row, degree):
    plus, minus = sample(row, degree), sample(row, -degree)
    step = math.radians(degree)
    pair = plus["delta_total_J"] + minus["delta_total_J"]
    d = derivative(row, degree)
    require(abs(pair / step**2 - d["curvature_total_Nm_per_rad"]) < 1e-9,
            "Stored curvature differs from the paired energy increments")
    require(abs((plus["delta_total_J"]-minus["delta_total_J"]) / (2*step)
                - d["slope_total_Nm"]) < 1e-11,
            "Stored slope differs from the paired energy increments")
    return dict(plus_delta_J=plus["delta_total_J"],
                minus_delta_J=minus["delta_total_J"],
                paired_second_difference_J=pair,
                minimum_sampled_delta_J=min(plus["delta_total_J"], minus["delta_total_J"]))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--uniform", required=True, type=Path)
    p.add_argument("--source", required=True, type=Path)
    p.add_argument("--observed", required=True, type=Path)
    p.add_argument("--phase-reference", required=True, type=Path)
    p.add_argument("--parameters", type=Path)
    p.add_argument("--producer-receipt", type=Path, default=DEFAULT_PRODUCER_RECEIPT,
                   help="immutable original L1 Actions run.json")
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--csv", required=True, type=Path)
    args = p.parse_args()
    uniform, source, observed, reference = map(read,
        (args.uniform, args.source, args.observed, args.phase_reference))
    require(len(uniform["levels"]) >= 2 and len(source["levels"]) >= 1,
            "Actual adjacent uniform and source-span levels are required")
    for key in ("cycle_sha256", "states_sha256", "source_model_sha256",
                "geometry_input_sha256", "physical_parameters"):
        require(uniform[key] == source[key], "Readback parent differs: " + key)
    original = observed["source"]
    producer = verify_producer(args.producer_receipt, source, original)
    require(source["source_model_sha256"]["free_shell_4f20805d.py"]
            == original["frozen_free_shell_sha256"], "Original affine source mismatch")
    par = source["physical_parameters"]
    require(par["h"] == original["h_mm"] and par["gap"] == original["gap"]
            and par["end"] == original["lower_end"], "Physical source differs")
    require(source["levels"][-1]["quadrature"]["source_knots"],
            "Source readback does not split original meridional intervals")
    for a, b in zip(uniform["levels"], uniform["levels"][1:]):
        qa, qb = a["quadrature"], b["quadrature"]
        require(not qa["source_knots"] and not qb["source_knots"],
                "Uniform levels mislabeled")
        for key in ("nr", "nt", "contact_radial_panels", "contact_angular_nodes"):
            require(qb[key] == 2*qa[key], "Uniform refinement differs: " + key)
    um, sm = state_map(uniform), state_map(source)
    require(set(um) == set(sm) == {s["release_index"] for s in observed["states"]},
            "Readback release state sets differ")
    accepted_k = reference["models"]["q151"]["initial_stiffness_Nm_per_rad"]
    result = dict(schema="q151-material-sliding-summary-v1",
        session="Mech-q151-4f20805d-20261202",
        scope="Fixed saved polar-release fields; no equilibrium solve or projection.",
        variation=source["variation"], relative_tolerance=.02,
        provenance=dict(parent=original, producer_receipt=producer, cycle_sha256=source["cycle_sha256"],
            states_sha256=source["states_sha256"],
            original_affine_map_sha256=source["source_model_sha256"],
            geometry_input_sha256=source["geometry_input_sha256"],
            uniform_readback=dict(file=str(args.uniform), sha256=digest(args.uniform),
                script_sha256=uniform["script_sha256"]),
            source_span_readback=dict(file=str(args.source), sha256=digest(args.source),
                script_sha256=source["script_sha256"]),
            observation=dict(file=str(args.observed), sha256=digest(args.observed)),
            accepted_phase_reference=dict(file=str(args.phase_reference),
                sha256=digest(args.phase_reference), initial_curvature_Nm_per_rad=accepted_k),
            summarizer_sha256=digest(Path(__file__))),
        states=[], complete_hand_cycle_accepted=False,
        engineering_release_endpoint_accepted=False)
    if args.parameters:
        result["provenance"]["parameters"] = dict(
            file=str(args.parameters), sha256=digest(args.parameters))
    csv_rows = []
    for old in observed["states"]:
        key = old["release_index"]
        ui, us = um[key]
        si, ss = sm[key]
        for name in ("x_sha256", "theta_deg", "from_index", "native_total_potential_J"):
            require(us[name] == ss[name], "Saved state identity differs: " + name)
        require(ss["theta_deg"] == old["theta_deg"]
                and ss["from_index"] == old["source_loaded_index"],
                "Observed state labels differ")
        rows = [level["states"][ui] for level in uniform["levels"]]
        fine, split = rows[-1], source["levels"][-1]["states"][si]
        degrees = sorted(d["halfwidth_deg"] for d in split["derivatives"])
        require(len(degrees) >= 2, "At least two independent phase widths required")
        small, large = degrees[0], degrees[1]
        require(abs(large - 2*small) < 1e-12, "Smallest phase width was not halved")
        phase = compare(derivative(split, large)["curvature_total_Nm_per_rad"],
                        derivative(split, small)["curvature_total_Nm_per_rad"], quiet=1e-7)
        quad = [dict(halfwidth_deg=small, metrics=compare(
                    derivative(a, small)["curvature_total_Nm_per_rad"],
                    derivative(b, small)["curvature_total_Nm_per_rad"], quiet=1e-7))
                for a, b in zip(rows, rows[1:])]
        cross = compare(derivative(fine, small)["curvature_total_Nm_per_rad"],
                        derivative(split, small)["curvature_total_Nm_per_rad"], quiet=1e-7)
        paired = verify_derivative(split, small)
        zero = sample(split, 0.)
        record = dict(release_index=key, from_index=ss["from_index"],
            theta_deg=ss["theta_deg"], x_sha256=ss["x_sha256"],
            smallest_halfwidth_deg=small,
            source_zero_phase={k:zero[k] for k in
                ("membrane_J", "bending_J", "contact_J", "finger_J", "total_potential_J")},
            native_total_potential_J=ss["native_total_potential_J"],
            source_native_energy=compare(zero["total_potential_J"], ss["native_total_potential_J"]),
            phase_step=phase, adjacent_uniform=quad, uniform_vs_source=cross,
            paired_energy=paired, observation_recovery=[], direction_only=True,
            engineering_release_endpoint_accepted=False)
        passes = phase["passes"] and cross["passes"] and all(x["metrics"]["passes"] for x in quad)
        curvatures = [derivative(r, small)["curvature_total_Nm_per_rad"] for r in rows+[split]]
        record["resolved_negative_material_sliding_direction"] = (
            passes and max(curvatures) < 0 and paired["minimum_sampled_delta_J"] < 0)
        record["positive_in_this_direction_only"] = passes and min(curvatures) > 0
        if key == 3:
            record["accepted_initial_curvature_comparison"] = compare(
                derivative(split, small)["curvature_total_Nm_per_rad"], accepted_k, quiet=1e-7)
        for level_number, level in enumerate(uniform["levels"]):
            row = level["states"][ui]
            for d in row["derivatives"]:
                degree = d["halfwidth_deg"]
                table = old.get("uniform%d_curvatures_Nm_per_rad" % level["quadrature"]["nr"], {})
                found = [value for label,value in table.items() if float(label) == degree]
                if found:
                    record["observation_recovery"].append(dict(
                        grid="uniform", nr=level["quadrature"]["nr"],
                        halfwidth_deg=degree, absolute_curvature_difference=
                        abs(d["curvature_total_Nm_per_rad"]-found[0])))
                csv_rows.append(dict(release_index=key,theta_deg=ss["theta_deg"],
                    quadrature="uniform",nr=level["quadrature"]["nr"],nt=level["quadrature"]["nt"],
                    halfwidth_deg=degree,slope_Nm=d["slope_total_Nm"],
                    curvature_Nm_per_rad=d["curvature_total_Nm_per_rad"],
                    input_sha256=digest(args.uniform)))
        for d in split["derivatives"]:
            degree = d["halfwidth_deg"]
            matches = [x for x in old["source_knots_derivatives"] if x["halfwidth_deg"] == degree]
            if matches:
                record["observation_recovery"].append(dict(grid="source-spans",
                    halfwidth_deg=degree,absolute_curvature_difference=
                    abs(d["curvature_total_Nm_per_rad"]-matches[0]["curvature_Nm_per_rad"])))
            csv_rows.append(dict(release_index=key,theta_deg=ss["theta_deg"],
                quadrature="source-spans",nr=source["levels"][-1]["quadrature"]["nr"],
                nt=source["levels"][-1]["quadrature"]["nt"],halfwidth_deg=degree,
                slope_Nm=d["slope_total_Nm"],curvature_Nm_per_rad=d["curvature_total_Nm_per_rad"],
                input_sha256=digest(args.source)))
        result["states"].append(record)
    result["max_observation_recovery_curvature_difference"] = max(
        x["absolute_curvature_difference"] for s in result["states"] for x in s["observation_recovery"])
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.csv.parent.mkdir(parents=True, exist_ok=True)
    with args.csv.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(csv_rows[0]))
        writer.writeheader()
        writer.writerows(csv_rows)
    result["csv_sha256"] = digest(args.csv)
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    print(json.dumps(dict(states=len(result["states"]),
        negative_direction_indices=[s["release_index"] for s in result["states"]
                                    if s["resolved_negative_material_sliding_direction"]],
        max_curvature_recovery_difference=result["max_observation_recovery_curvature_difference"],
        complete_hand_cycle_accepted=False)))


if __name__ == "__main__":
    main()
