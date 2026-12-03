"""Summarize signed held-cycle fields and a time-stamped GitHub Actions snapshot."""
import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path

TAG = "4f20805d"
PRIMARY = "46926975423"
CHILD = "46979218720"
OLDER = "46978155586"
H020_CHILD = "47024586442"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def native(records):
    return {
        "returned": len(records),
        "stationary": sum(r["stationary"] for r in records),
        "proper_pose": sum(r["proper_pose"] for r in records),
        "stability": dict(sorted(Counter(r["stability_status"] for r in records).items())),
    }


def metrics(row):
    for name, value in row["comparison"].items():
        yield ("global", "", name), value["coarse"], value["fine"], value["quiet_floor"], value["passes"]
    for region, fields in row["regional_comparison"].items():
        for name, value in fields.items():
            coarse = row["coarse"]["regional_strains"][region][name]
            fine = row["fine"]["regional_strains"][region][name]
            yield ("regional", region, name), coarse, fine, 2e-5, value["passes"]


def independent(records):
    peaks = {}
    for row in records:
        for key, _, fine, _, _ in metrics(row):
            peaks[key] = max(peaks.get(key, 0), abs(fine))
    out = {}
    for group in ("loaded", "release"):
        rows = [r for r in records if r["group"] == group]
        counts = {name: Counter() for name in ("receipt_quiet_floor", "fine_quiet_floor", "fine_strict")}
        zeros = {}
        for row in rows:
            tests = {name: {"global": [], "regional": []} for name in counts}
            for key, coarse, fine, floor, archived in metrics(row):
                kind, _, name = key
                difference = abs(coarse - fine)
                tests["receipt_quiet_floor"][kind].append(archived)
                quiet = max(abs(coarse), abs(fine)) <= floor
                tests["fine_quiet_floor"][kind].append(difference <= (floor if quiet else .02 * abs(fine)))
                tests["fine_strict"][kind].append(difference <= .02 * abs(fine) if fine else None)
                if fine == 0:
                    unit = "J" if name.endswith("_J") else "strain"
                    stat = zeros.setdefault(unit, {"count": 0, "max_absolute": 0., "max_peak_normalized": None,
                                                   "without_nonzero_metric_peak": 0})
                    stat["count"] += 1
                    stat["max_absolute"] = max(stat["max_absolute"], difference)
                    if peaks[key]:
                        stat["max_peak_normalized"] = max(stat["max_peak_normalized"] or 0., difference / peaks[key])
                    else:
                        stat["without_nonzero_metric_peak"] += 1
            for method, groups in tests.items():
                for name, values in {**groups, "joint": groups["global"] + groups["regional"]}.items():
                    status = "fail" if False in values else "undefined" if None in values else "pass"
                    counts[method][f"{name}_{status}"] += 1
            assert all(tests["receipt_quiet_floor"]["global"]) == row["passes_global_discrete_2pct"]
            assert all(sum(tests["receipt_quiet_floor"].values(), [])) == row["passes_discrete_2pct"]
        out[group] = {"read": len(rows), **{k: dict(sorted(v.items())) for k, v in counts.items()},
                      "fine_zero_metrics": zeros}
    return out


def source(base, runs, run, name):
    item = next(j for j in runs[run]["jobs"] if j["name"] == name)
    artifacts = [a for a in runs[run]["artifacts"] if a["name"] == f"q151-extension-{run}-1-{name}"]
    result = {"run": run, "job": item["id"], "status": item["status"], "conclusion": item["conclusion"],
              "artifact": None, "counts": None, "independent": None}
    if not artifacts:
        return result
    assert len(artifacts) == 1
    artifact = artifacts[0]
    path = base / "results/runs" / run / f"extension-1-{name}" / "run.json"
    receipt = read(path)
    assert receipt["job"]["name"] == name and str(receipt["run_id"]) == run
    assert receipt["source_sha"] == artifact["run_head_sha"]
    outputs = receipt["outputs"]
    folder = path.parent / "output"
    def authenticated(name):
        data = (folder / name).read_bytes()
        assert len(data) == outputs[name]["bytes"] and sha(data) == outputs[name]["sha256"], name
        return data
    cycle = json.loads(authenticated("cycle.json"))
    loaded, releases = cycle["states"], cycle["releases"]
    assert [r["index"] for r in loaded] == list(range(len(loaded)))
    assert all(0 <= r["from_index"] < len(loaded) for r in releases)
    count = {"loaded": native(loaded), "release": native(releases),
             "sweeps": dict(Counter(r["direction"] for r in loaded)),
             "hand": dict(Counter(r["release"] for r in releases)),
             "last_index": loaded[-1]["index"], "last_angle_deg": loaded[-1]["theta_deg"],
             "expected_loaded": 145 if name.endswith("L2") else 73}
    result.update(artifact=artifact["id"], artifact_zip_sha256=artifact["digest"].removeprefix("sha256:"),
                  source=receipt["source_sha"], receipt=str(path.relative_to(base)), receipt_sha256=sha(path.read_bytes()),
                  cycle_sha256=outputs["cycle.json"]["sha256"], states_npz_sha256=outputs["states.npz"]["sha256"],
                  signed_npz_member_count=len(outputs["states.npz"]["npy_raw_payload_sha256"]), counts=count)
    if "readback.json.gz" in outputs:
        rb = json.loads(gzip.decompress(authenticated("readback.json.gz")))
        assert rb["all_requested_fields_read"] and rb["cycle_sha256"] == result["cycle_sha256"]
        assert rb["state_archive_sha256"] == result["states_npz_sha256"]
        data = independent(rb["records"])
        assert all(data[group]["read"] == count[group]["returned"] for group in data)
        for group in data:
            assert [r["index"] for r in rb["records"] if r["group"] == group] == list(range(data[group]["read"]))
        result.update(independent=data, readback_sha256=outputs["readback.json.gz"]["sha256"])
    return result


def flat_level(record):
    count = record["counts"]
    def spectrum(group):
        return "/".join(str(count[group]["stability"].get(k, 0)) for k in
                        ("no_resolved_negative", "inconclusive", "unchecked"))
    def gate(group):
        data = record["independent"]
        if data is None:
            return ""
        checks = data[group]["fine_quiet_floor"]
        return "/".join(str(n) for n in [data[group]["read"], *(checks.get(k + "_pass", 0)
                            for k in ("global", "regional", "joint"))])
    return {"run": record["run"], "job": record["job"], "job_status": record["conclusion"] or record["status"],
            "artifact": record["artifact"], "outward": count["sweeps"].get("increasing", 0) if count else None,
            "return": count["sweeps"].get("decreasing", 0) if count else None,
            "waist": count["hand"].get("waist", 0) if count else None,
            "polar": count["hand"].get("polar", 0) if count else None,
            "stationary_loaded_release": f"{count['loaded']['stationary']}/{count['release']['stationary']}" if count else "",
            "spectrum_loaded": spectrum("loaded") if count else "", "spectrum_release": spectrum("release") if count else "",
            "independent_loaded_read_global_regional_joint": gate("loaded"),
            "independent_release_read_global_regional_joint": gate("release")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, required=True)
    parser.add_argument("--snapshot", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    snapshot = read(args.snapshot)
    runs = {**snapshot["runs"], **snapshot["related"]}
    sources, cases, table = {}, [], []
    def add(run, name):
        key = f"{run}/{name}"
        if key not in sources:
            sources[key] = source(args.base, runs, run, name)
        return key
    def request(run, name):
        jobs = [j for j in runs[run]["jobs"] if j["name"] == name]
        return {"run": run, "job": jobs[0]["id"] if jobs else None,
                "status": (jobs[0]["conclusion"] or jobs[0]["status"]) if jobs else "workflow_queued_job_not_listed"}
    for h in ("020", "040", "060", "080"):
        for gap in ("fixed", "compliant"):
            for end in ("free", "sync"):
                name = f"contact-h{h}-{gap}-{end}"
                l1 = add("46921753317" if h == "060" else "46923338874", name + "-L1")
                original = add(PRIMARY, name + "-L2")
                latest, requests = original, []
                if h == "060" and gap == "fixed":
                    child_name = "resume-" + name + "-L2"
                    for run in (CHILD, OLDER):
                        requests.append(request(run, child_name))
                    resumed = add(CHILD, child_name)
                    if sources[resumed]["counts"]:
                        latest = resumed
                elif h == "020" and gap == "fixed" and end == "free":
                    requests.append(request(H020_CHILD, "resume-" + name + "-L2"))
                cases.append({"case": name, "L1": l1, "L2_original": original, "L2_most_complete_return": latest,
                              "L2_requests": requests, "physically_accepted_full_cycle": False})
                row = {"h_mm": int(h) / 100, "gap": gap, "end": end}
                row.update({"L1_" + k: v for k, v in flat_level(sources[l1]).items()})
                row.update({"L2_" + k: v for k, v in flat_level(sources[latest]).items()})
                p = sources[original]
                row.update(L2_original_job=p["job"], L2_original_status=p["conclusion"] or p["status"],
                           L2_original_returned_loaded=p["counts"]["loaded"]["returned"] if p["counts"] else None,
                           L2_requests=" | ".join(f"{r['run']}/{r['job'] or 'unlisted'} {r['status']}" for r in requests),
                           full_cycle_accepted=False)
                table.append(row)
    assert len(cases) == 16
    evidence = [
        "parameters/extension_jobs_4f20805d_fourteenth.json",
        "parameters/contact_resume_h020_parent_4f20805d.json", "parameters/contact_resume_parents_4f20805d.json",
        "results/contact_footprint_manifest_4f20805d.json", "results/material_phase_recovered_4f20805d/material_phase_summary.json",
        "results/contact_L2_observed_4f20805d.json", "results/contact_fixed_free_resume_curve_4f20805d.json",
        snapshot["older_run_equivalence"]["K21_later_success_file"]]
    signed = {name: sha((args.base / name).read_bytes()) for name in evidence}
    assert signed[evidence[-1]] == snapshot["older_run_equivalence"]["K21_later_success_sha256"]
    out = {"schema": "q151-held-contact-matrix-snapshot-v1", "observed_utc": snapshot["fetched_utc"],
           "h020_request_observed_utc": snapshot["l2_resume_020_fetched_utc"],
           "older_requests_observed_utc": snapshot["older_resume_fetched_utc"], "snapshot_sha256": sha(args.snapshot.read_bytes()),
           "script_sha256": sha(Path(__file__).read_bytes()), "evidence_sha256": signed,
           "scope": [
               "Sixteen H150 mean-pose held cases. L1 step 10 deg, native 8x64 K6 M4. L2 step 5 deg, native 16x128 K12 M8. The forward count includes 0 and 360; reverse omits the turn.",
               "Null returned counts mean no published cycle artifact. In-progress runner checkpoints are unknown. Releases marked waist and polar are counted separately. The child includes the original prefix once.",
               "Native stationary, proper pose, and no resolved negative spectrum count different checks. Unchecked and inconclusive spectra remain separate. All full mechanical cycle acceptances remain open.",
               "The independent rows use the original 24x128 and 48x256 4-point Gaussian readbacks on fixed coefficients. The CSV records read/global pass/regional pass/joint pass counts using fine-denominator with the source absolute quiet floor. Blank means no independent table.",
               "receipt_quiet_floor reproduces the archived max-magnitude relative denominator and source absolute floor. fine_quiet_floor keeps the same quiet classification (both magnitudes at or below the floor), uses the archive's absolute check there and |fine| elsewhere. Floors are 1e-6 J and 2e-5 strain.",
               "fine_strict checks every nonzero fine value directly against 2%, without floors. At exact zero the relative result is undefined; a row containing zero and no failed nonzero tests is undefined. fine_zero_metrics includes absolute differences and differences normalized by same-metric fine peaks across this case, with zero-peak counts.",
               "Each CSV spectrum triple is no_resolved_negative/inconclusive/unchecked. The JSON retains all reported statuses. Absence of a full independent L1 readback allows selected diagnostics: h060 fixed/free and compliant/free have eight selected contact footprint points each; h060 compliant/free has selected polar-release material checks.",
               "Old run 46978155586 has two duplicate contact requests and one duplicate frozen-field K21 job. Later run 46979218720 has returned fixed/free and K21; its fixed/sync request was running. Cancelling only the older run would remove the standby copy and no unique output. The cancellation request at 03:08:57 UTC returned 403 (API rate limit).",
           ], "cases": cases, "sources": sources}
    args.out.mkdir(parents=True, exist_ok=True)
    path = args.out / f"held_contact_matrix_{TAG}"
    with path.with_suffix(".csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=table[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)
    path.with_suffix(".json").write_text(json.dumps(out, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
