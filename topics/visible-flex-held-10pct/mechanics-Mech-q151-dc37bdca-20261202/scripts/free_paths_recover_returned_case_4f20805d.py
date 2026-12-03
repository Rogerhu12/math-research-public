"""Check returned NPZ bytes and state ancestry, then audit fixed-field quadrature."""
import argparse
from collections import Counter
import csv
import gzip
import hashlib
import io
import itertools
import json
import math
import re
import subprocess
from pathlib import Path
import zipfile

import numpy as np


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(test, label):
    if not test:
        raise ValueError(label)


def measures(level):
    return {**{k: level[k] for k in ("membrane_J", "bending_J", "shell_J")},
            **{k: item["strain"] for k, item in level["extrema"].items()}}


def fine_change(coarse, fine, peak):
    diff = abs(coarse - fine)
    return dict(coarse=coarse, fine=fine, absolute_difference=diff,
                relative_to_fine=diff / abs(fine) if fine else None,
                relative_to_path_fine_peak=diff / peak if peak else None)


def combined_status(statuses):
    if False in statuses:
        return False
    return None if None in statuses else True


def histogram(flags):
    return {"/".join(str(int(x)) for x in keys): flags[keys]
            for keys in itertools.product((False, True), repeat=3)}


def check_path(z, manifest, run, name, expected):
    doc = json.loads(z.read(name))
    rbname = name[:-5] + "-readback.json.gz"
    fixed = json.loads(gzip.decompress(z.read(rbname)))
    kind, states, records = doc["kind"], doc["states"], fixed["records"]
    sig = doc["checkpoint_signature"]
    source = doc["provenance"]
    contract = [source[k] for k in ("input_sha256", "script_sha256", "parameter_sha256", "settings", "numpy")]
    require(sha(json.dumps(contract, sort_keys=True).encode()) == sig, "Path signature mismatch")
    require(source["source_revision"] == run["source_sha"] and fixed["producer"] == source
            and sig == fixed["request"]["checkpoint_signature"]
            and manifest[name]["sha256"] == fixed["request"]["path_sha256"], "Producer or readback identity")
    require(doc["status"] == "complete_solver_grid" and fixed["complete"]
            and len(states) == len(records) == fixed["planned_states"] == fixed["producer_states"]
            and fixed["request"]["indices"] == list(range(len(states))), "Incomplete path")
    require(all(doc[k] == v for k, v in expected.items()),
            "Unexpected physical case")
    keys = tuple(measures(records[0]["fine"]))
    require(len(keys) == 9, "Global field coverage")
    peaks = {k: max(abs(measures(r["fine"])[k]) for r in records) for k in keys}
    gate = doc["stationarity_gate"]
    directory = "states/" + name[:-5] + "-checkpoints/" + sig[:16] + "/"
    parents, members, table = {}, set(), []
    counts, raw_combo, fine_combo, fail_by_metric, regional_failures = (Counter() for _ in range(5))
    zero_comparisons, worst, endpoints = [], {}, []
    for i, (s, r) in enumerate(zip(states, records, strict=True)):
        branch, angle, index = s["branch"], s["degree"], s["index"]
        filename = f"{branch}-{angle:g}-{index}.npz"
        require(r["filename"] == filename and r["ordinal"] == i and
                all(r[k] == s[k] for k in ("branch", "degree", "index", "target_mm")), "Control identity")
        group = (branch, angle) if kind == "amplitude" else "continuous-cycle"
        parent = parents.get(group, f"initial-{branch}-{angle:g}" if kind == "amplitude" else "natural-A")
        member = directory + filename
        require(member not in members, "Repeated state member")
        members.add(member)
        entry = manifest[member]
        buf = z.read(member)
        require(sha(buf) == r["npz_sha256"] == entry["sha256"] and len(buf) == entry["bytes"], "Wrong state bytes")
        with np.load(io.BytesIO(buf), allow_pickle=False) as arr:
            require(set(arr.files) == {"x", "parent", "record"}, "Checkpoint schema")
            hashes = {k + ".npy": sha(arr[k].tobytes()) for k in arr.files}
            require(hashes == entry["npy_raw_payload_sha256"] and hashes["x.npy"] == r["x_sha256"]
                    and arr["x"].shape == (doc["n_coeff"],) and np.isfinite(arr["x"]).all(), "Checkpoint payload")
            require(str(arr["parent"]) == r["parent"] == parent and json.loads(str(arr["record"])) == s,
                    "Parent chain or stored native record mismatch")
        parents[group] = hashes["x.npy"]

        native = s["projected_gradient"] <= gate
        fine = r["projected_gradient_fine"]["projected_inf"] <= gate
        global_old, region_old = r["global_2pct"], r["regional_2pct"]
        require(native == s["stationary"] and fine == r["fine_residual_within_native_gate"]
                and region_old == (not r["failed_regional_metrics"]), "Producer flag mismatch")
        lo, hi = measures(r["coarse"]), measures(r["fine"])
        require(lo.keys() == hi.keys() == peaks.keys(), "Global metric identities")
        if ((kind == "amplitude" and branch == "from-full" and index in (0, doc["intervals"]))
                or (kind == "cycle" and branch == "forward" and angle == 30)):
            tag = ("full" if index == 0 else "zero") if kind == "amplitude" else "well"
            endpoints.append(dict(role=tag, degree=angle, branch=branch, index=index, ordinal=i, C_mm=s["C_mm"],
                                  C_over_C0=s["C_over_C0"], mid_abs=s["mid_abs"], surface_abs=s["surface_abs"],
                                  native={k: s[k] for k in ("membrane_J", "bending_J", "total_J")},
                                  coarse=lo, fine=hi, native_projected_inf=s["projected_gradient"],
                                  fine_projected_inf=r["projected_gradient_fine"]["projected_inf"],
                                  native_negative_modes=s["negative_modes"]))
        changes = {k: fine_change(lo[k], hi[k], peaks[k]) for k in keys}
        statuses = []
        for k, change in changes.items():
            frac = change["relative_to_fine"]
            require(all(math.isfinite(v) for v in change.values() if v is not None), "Non-finite metric")
            statuses.append(None if frac is None else frac <= .02)
            if frac is None:
                zero_comparisons.append(dict(ordinal=i, metric=k, **change))
            elif frac > .02:
                fail_by_metric[k] += 1
            if frac is not None and (k not in worst or frac > worst[k]["relative_to_fine"]):
                worst[k] = dict(ordinal=i, branch=branch, degree=angle, **change)
        strict = combined_status(statuses)
        counts.update(dict(native_stationary=int(native), fine_stationary=int(fine), producer_global=int(global_old),
                           producer_regional=int(region_old), producer_all_three=int(global_old and region_old and fine),
                           strict_fine_global_pass=int(strict is True), strict_fine_global_fail=int(strict is False),
                           strict_fine_global_undefined=int(strict is None),
                           strict_global_and_producer_region_and_fine=int(strict is True and region_old and fine)))
        raw_combo[fine, global_old, region_old] += 1
        if strict is not None:
            fine_combo[fine, strict, region_old] += 1
        regional_failures.update(r["failed_regional_metrics"])
        row = dict(kind=kind, ordinal=i, branch=branch, degree=angle, index=index,
                   native_stationary=native, fine_stationary=fine, producer_global=global_old,
                   producer_regional=region_old, fine_relative_global=strict)
        relative = [c["relative_to_fine"] for c in changes.values() if c["relative_to_fine"] is not None]
        row["max_relative_to_fine"] = max(relative, default=None)
        row["max_absolute_energy_difference_J"] = max(changes[k]["absolute_difference"] for k in keys if k.endswith("_J"))
        row["max_absolute_strain_difference"] = max(changes[k]["absolute_difference"] for k in keys if not k.endswith("_J"))
        row["max_change_over_path_fine_peak"] = max((c["relative_to_path_fine_peak"] for c in changes.values()
                                                     if c["relative_to_path_fine_peak"] is not None), default=None)
        row["failed_fine_relative_global_metrics"] = "|".join(k for k, passed in zip(keys, statuses) if passed is False)
        row["zero_fine_metrics"] = "|".join(k for k, passed in zip(keys, statuses) if passed is None)
        table.append(row)
    require(members == {n for n in manifest if n.startswith(directory)}, "Unmatched states")
    return dict(kind=kind, original_sha256=manifest[name]["sha256"], readback_sha256=manifest[rbname]["sha256"],
                readback_grids={key: [v["nr"], v["nt"]] for key, v in fixed["readback_grids"].items()},
                checkpoint_signature=sig, checked_npz=len(members), checked_npy_payloads=3*len(members),
                checked_parent_links=len(members), independent_chains=len(parents), projected_gradient_limit=gate,
                native_and_readback_endpoints=endpoints,
                native_spectra_checked=sum(s["negative_modes"] is not None for s in states),
                native_checked_spectra_with_negative_modes=sum(bool(s["negative_modes"]) for s in states),
                counts=dict(counts), producer_fine_global_regional_combinations=histogram(raw_combo),
                fine_stationarity_strict_global_producer_region_combinations=histogram(fine_combo),
                global_fine_path_peaks=peaks, zero_fine_values=zero_comparisons,
                fine_relative_global_failures_by_metric=dict(fail_by_metric),
                producer_regional_failures_by_metric=dict(regional_failures), largest_fine_relative_by_metric=worst), table


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for flag in ("archive", "receipt", "parameters", "out"):
        p.add_argument("--" + flag, required=True, type=Path)
    args = p.parse_args()
    cfg = json.loads(args.parameters.read_bytes())
    require(sha(args.receipt.read_bytes()) == cfg["receipt_sha256"], "Official receipt SHA")
    require(sha(args.archive.read_bytes()) == cfg["artifact_sha256"]
            and args.archive.stat().st_size == cfg["artifact_bytes"], "Artifact ZIP identity")
    run = json.loads(args.receipt.read_bytes())
    require(str(run["run_id"]) == cfg["run"] and run["source_sha"] == cfg["revision"]
            and run["solver_step"] == "success" and run["case"] == cfg["case"], "Official run identity")
    target = re.fullmatch(r"free-all-(H150|D150)-h(\d{3})-K(17)", cfg["case"])
    require(target is not None, "Unrecognized physical case")
    size, thickness, basis_order = target.groups()
    expected = dict(size=size, h_mm=int(thickness)/100, nr=48, nt=128, K=int(basis_order), M=5)
    outputs = run["outputs"]
    with zipfile.ZipFile(args.archive) as z:
        names = z.namelist()
        require(set(names) == set(outputs) and len(names) == len(outputs), "Archive member set mismatch")
        for n in names:
            b = z.read(n)
            require(len(b) == outputs[n]["bytes"] and sha(b) == outputs[n]["sha256"], "Bad archive member " + n)
        producer = json.loads(z.read("free_paths_run.json"))
        require(producer["source_revision"] == run["source_sha"] and producer["status"] == "completed"
                and producer["phase"] == "done", "Incomplete producer")
        paths, rows = {}, []
        for path in producer["paths"]:
            result, table = check_path(z, outputs, run, path["file"], expected)
            require(path["kind"] == result["kind"] and len(table) == path["states"], "Wrong path count")
            paths[result["kind"]] = result
            rows.extend(table)
    require([paths[k]["checked_npz"] for k in ("amplitude", "cycle")] == [250, 74], "State coverage")
    zero, = (p for p in paths["amplitude"]["native_and_readback_endpoints"] if p["degree"] == 30 and p["role"] == "zero")
    well, = paths["cycle"]["native_and_readback_endpoints"]
    energy_gap = {}
    for k in ("membrane_J", "bending_J", "shell_J"):
        lo = zero["coarse"][k] - well["coarse"][k]
        hi = zero["fine"][k] - well["fine"][k]
        change = fine_change(lo, hi, None)
        change.pop("relative_to_path_fine_peak")
        native_key = "total_J" if k == "shell_J" else k
        change.update(native=zero["native"][native_key] - well["native"][native_key])
        energy_gap[k] = change
    out = dict(schema="q151-size-returned-archive-fine-gate-v1", key=cfg["case"], physical_settings=expected, archive_sha256=cfg["artifact_sha256"],
               run_receipt_sha256=cfg["receipt_sha256"], script_sha256=sha(Path(__file__).read_bytes()),
               source_revision=cfg["revision"], archive_members_verified=len(outputs), paths=paths,
               thirty_degree_zero_minus_well_fixed_field_energy_J=energy_gap,
               comparison_rule="abs(coarse-fine)/abs(fine) for finite nonzero fine values; zero gives null. Peak normalization uses maximum abs(fine) of the same metric on the same path.",
               combinations_key_order=["fine_stationarity", "global", "producer_regional"],
               regional_scope="Archived compact readbacks supply regional pass flags and failed names only. Numerical regional coarse/fine pairs and strict regional relative changes are unavailable.",
               new_equilibrium_solves=0, physical_case_converged=False)
    args.out.mkdir(parents=True, exist_ok=True)
    stem = f"free_shell_{size}_h{thickness}_K{basis_order}_archive_audit_4f20805d"
    (args.out / (stem + ".json")).write_text(json.dumps(out, indent=2, allow_nan=False) + "\n")
    with (args.out / (stem + ".csv")).open("w", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    # The complete physical ZIP is verified before any downstream reconstructed case output is accepted.
    project = Path(__file__).resolve().parents[1]
    native_script = project / cfg["script"]
    gate_script = project / cfg["text_gate_script"]
    require(sha(native_script.read_bytes()) == cfg["script_sha256"]
            and sha(gate_script.read_bytes()) == cfg["text_gate_script_sha256"]
            and sha(Path(__file__).read_bytes()) == cfg["audit_script_sha256"], "Reproduction program identity")
    reference = project / cfg["argv"][1]
    require(sha(reference.read_bytes()) == cfg["source_text_sha256"]["phase_reference"], "Reference identity")
    expected_outputs = cfg["summary_files"]
    summary, states, text_gate = [args.out / expected_outputs[k] for k in ("summary", "states_csv", "text_gate")]
    subprocess.run(["node", str(native_script), str(args.receipt), str(reference), str(summary), str(states),
                    str(cfg["artifact_id"]), cfg["artifact_sha256"]], check=True)
    subprocess.run(["node", str(gate_script), str(args.receipt), str(args.parameters), str(text_gate)], check=True)
    for key, path in (("summary", summary), ("states_csv", states), ("text_gate", text_gate)):
        require(sha(path.read_bytes()) == cfg["output_sha256"][key], "Reconstructed " + key + " digest differs")
    print(json.dumps({k: v["counts"] for k, v in paths.items()}))


if __name__ == "__main__":
    main()
