"""Inspect owned administrative publication receipts without changing the tree.

Only the source_manifest_merge_4f20805d.json basename, full owned receipt
schema and session are eligible. Git object identity and SHA-256 are checked
against the actual checked-out bytes. No artifact, shell field or array is read.
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha1, sha256
import json
import os
import re
from pathlib import Path
import stat
import subprocess

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
CASE = "inspect-owned-publication-receipts-for-required-capacity"
SCHEMA = "q151-owned-publication-capacity-inspection-v1"
SESSION = "Mech-q151-4f20805d-20261202"
NAME = "source_manifest_merge_4f20805d.json"
RECEIPT_SCHEMA = "q151-owned-manifest-publication-v1"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encoded(value):
    return (json.dumps(value, ensure_ascii=True, separators=(",", ":"),
                       sort_keys=True, allow_nan=False) + "\n").encode("utf-8")


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout


def is_pointer(doc):
    if doc.get("type") == "pointer" or doc.get("kind") == "pointer":
        return True
    for key in ("pointer", "is_pointer", "archived_pointer", "archive_pointer"):
        if doc.get(key):
            return True
    return False


def run(args):
    raw_plan = args.plan.read_bytes()
    require(sha256(raw_plan).hexdigest() == args.plan_sha256, "Changed inspection plan bytes")
    plan = json.loads(raw_plan)
    require(plan["schema"] == SCHEMA and plan["case"] == CASE and
            plan["session"] == SESSION and
            plan["entry"] == ["scripts/" + HERE.name, sha256(HERE.read_bytes()).hexdigest()],
            "Different registered administrative inspection")
    require(plan["receipt_basename"] == NAME and plan["receipt_schema"] == RECEIPT_SCHEMA and
            plan["scope"] == "results/runs" and plan["minimum_file_bytes_exclusive"] == 1000 and
            plan["required_bytes"] == 2000000 and plan["target_bytes"] == 3000000 and
            plan["maximum_selected_files"] == 160 and plan["report_maximum_bytes_exclusive"] == 95000,
            "Different bounded capacity-inspection scope")
    repo = Path(os.fsdecode(git(BASE, "rev-parse", "--show-toplevel")).strip()).resolve()
    relative_base = BASE.relative_to(repo).as_posix()
    head = git(repo, "rev-parse", "HEAD").decode("ascii").strip()
    # Deliberately do not use -l: it would request object sizes from Git.
    # Sizes below come from the already checked-out, tracked filesystem files.
    command = ["ls-tree", "-r", "-z", "--full-tree", head, "--", relative_base + "/"]
    records = git(repo, *command).split(b"\0")
    skipped = Counter()
    diagnostics = []
    candidates = []
    tracked_bytes = tracked_files = missing_files = 0
    matching_name_count = 0
    tracked_metadata_count = 0
    for record in records:
        if not record:
            continue
        metadata, raw_path = record.split(b"\t", 1)
        mode, kind, blob = metadata.decode("ascii").split()
        path = Path(os.fsdecode(raw_path))
        require(not path.is_absolute() and ".." not in path.parts, "Invalid tracked path")
        rel = path.relative_to(relative_base)
        if kind != "blob":
            skipped["tracked_nonblob"] += 1
            continue
        tracked_metadata_count += 1
        full = repo / path
        try:
            info = full.lstat()
        except FileNotFoundError:
            missing_files += 1
            continue
        if not stat.S_ISREG(info.st_mode) or mode not in ("100644", "100755"):
            skipped["tracked_nonregular"] += 1
            continue
        tracked_files += 1
        tracked_bytes += info.st_size
        if (len(rel.parts) != 5 or rel.parts[:2] != ("results", "runs") or
                not rel.parts[2].isdigit() or mode != "100644" or
                re.fullmatch(r"extension-[1-9][0-9]*-[A-Za-z0-9._-]+", rel.parts[3]) is None):
            continue
        if rel.name != NAME:
            continue
        matching_name_count += 1
        if info.st_size <= plan["minimum_file_bytes_exclusive"]:
            skipped["receipt_not_larger_than_1000_bytes"] += 1
            continue
        try:
            require(full.resolve().is_relative_to(repo), "Receipt resolves outside the checkout")
            raw = full.read_bytes()
            require(len(raw) == info.st_size, "Receipt changed size while being read")
            object_id = sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
            require(object_id == blob, "Working file differs from its tracked Git blob")
            doc = json.loads(raw)
            if not isinstance(doc, dict):
                skipped["receipt_not_json_object"] += 1
                continue
            if doc.get("schema") != RECEIPT_SCHEMA or doc.get("session") != SESSION:
                skipped["different_schema_or_session"] += 1
                continue
            if is_pointer(doc):
                skipped["pointer_record"] += 1
                continue
            candidates.append([rel.as_posix(), len(raw), blob, sha256(raw).hexdigest()])
        except (OSError, ValueError, UnicodeError, TypeError) as exc:
            skipped["receipt_validation_error"] += 1
            if len(diagnostics) < 12:
                diagnostics.append([rel.as_posix(), type(exc).__name__, str(exc)[:240]])
    candidates.sort(key=lambda row: (-row[1], row[0]))
    selected = []
    selected_bytes = 0
    for row in candidates:
        if len(selected) >= plan["maximum_selected_files"] or selected_bytes >= plan["target_bytes"]:
            break
        selected.append(row)
        selected_bytes += row[1]
    result = {
        "schema": SCHEMA + "/result",
        "session": SESSION,
        "case": CASE,
        "observed_utc": datetime.now(timezone.utc).isoformat(),
        "run_id": os.environ.get("GITHUB_RUN_ID"),
        "source_commit": head,
        "base_relative_to_repository": relative_base,
        "entry": plan["entry"],
        "plan": [args.plan.resolve().relative_to(BASE).as_posix(), args.plan_sha256],
        "enumeration": {"git_arguments": command, "git_object_sizes_requested": False,
                        "size_source": "lstat of tracked checkout files",
                        "all_attempts_in_scope": True},
        "tracked": {"metadata_blob_count": tracked_metadata_count,
                    "regular_files_present": tracked_files,
                    "present_regular_file_bytes": tracked_bytes,
                    "missing_checkout_files": missing_files,
                    "filesystem_size_census_complete": missing_files == 0 and
                        skipped["tracked_nonregular"] == 0 and skipped["tracked_nonblob"] == 0},
        "eligible": {"receipt_basename": NAME, "schema": RECEIPT_SCHEMA, "session": SESSION,
                     "matching_basename_count": matching_name_count,
                     "minimum_file_bytes_exclusive": 1000,
                     "verified_complete_receipt_count": len(candidates),
                     "verified_complete_receipt_bytes": sum(row[1] for row in candidates),
                     "all_selected_git_blob_and_sha256_verified": True},
        "selection": {"required_bytes": 2000000, "target_bytes": 3000000,
                      "maximum_files": 160, "columns": ["path_relative_to_engineering_base",
                          "bytes", "git_blob_sha1", "sha256"], "rows": selected,
                      "rule": "Largest complete owned receipts first; stop at target or file count."},
        "skipped": dict(skipped),
        "diagnostics": diagnostics,
        "scope": "Read-only administrative census. No tracked file is changed or removed; only the requested small report is written. Selection requires a later reversible archival registration; it is not an instruction to delete records or omit scientific inputs.",
        "scientific_imports": [],
        "scientific_acceptance_changed": False,
        "new_integrations": 0,
        "new_equilibria": 0,
        "tracked_file_mutations_performed": []
    }
    while True:
        selection = result["selection"]
        selection["selected_count"] = len(selected)
        selection["selected_bytes"] = sum(row[1] for row in selected)
        selection["verified_receipts_not_selected"] = len(candidates) - len(selected)
        selection["required_capacity_present_in_selection"] = selection["selected_bytes"] >= 2000000
        selection["target_capacity_present_in_selection"] = selection["selected_bytes"] >= 3000000
        payload = encoded(result)
        if len(payload) < plan["report_maximum_bytes_exclusive"]:
            break
        require(selected, "Inspection header alone exceeds the registered report limit")
        selected.pop()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(payload)
    print(json.dumps({"case": CASE, "report_bytes": len(payload),
                      "report_sha256": sha256(payload).hexdigest(),
                      "eligible_count": len(candidates),
                      "eligible_bytes": result["eligible"]["verified_complete_receipt_bytes"],
                      "selected_count": len(selected),
                      "selected_bytes": result["selection"]["selected_bytes"],
                      "required_capacity_present": result["selection"]["required_capacity_present_in_selection"]},
                     sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--out", type=Path, required=True)
    run(parser.parse_args())
