"""Rule-15 retirement of a completed reproducible scientific output.
This hook performs only full-byte recovery from fixed historical Git input.
It neither imports science nor changes a scientific source, parameter or budget.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

KEY = "retire_reproducible_outputs"
SCHEMA = "section15-complete-reproducible-scientific-output-retirement-v1"
TARGET = "topics/visible-flex-larger-amplitude/notes/2026-11-15-actual91-literal-key-results.json"

def specification(item, publisher):
    cfg = item[KEY]
    spec = json.loads(publisher.source(cfg["spec"]))
    if spec.get("schema") != SCHEMA or len(spec.get("delete_entries", [])) != 1:
        raise ValueError("The concrete complete scientific-output recovery specification changed")
    row = spec["delete_entries"][0]
    if row["path"] != TARGET or row["expected_git_blob_sha"] != "c8485ee2c227a4c992064e861f5d5d538556cffe" or row["expected_bytes"] != 110158:
        raise ValueError("Only the reviewed completed actual91 derived output is selected")
    if spec["classification"] != "Completed derived scientific key report, not an administrative-only output":
        raise ValueError("Scientific output classification must remain explicit")
    for planned in spec["ordinary_cli_files"]:
        same = [f for f in item.get("files", []) if f["path"] == planned["path"]]
        if len(same) != 1 or any(same[0][k] != planned[k] for k in ("bytes", "git_blob_sha", "sha256")):
            raise ValueError("The complete recovery source or note is missing from the ordinary publication")
    receipt = publisher.path_ok(cfg["receipt_path"])
    if not receipt.startswith(publisher.TOPIC + "notes/") or not receipt.endswith(".json"):
        raise ValueError("The actual complete recovery receipt belongs in the topic")
    if cfg["receipt_max_bytes"] != 4096:
        raise ValueError("The planned complete identity receipt allowance changed")
    return cfg, spec

def prepare(item, publisher):
    spec = json.loads(publisher.source(item[KEY]["spec"]))
    if spec.get("schema") == "completed-reproducible-scientific-outputs-root15-retirement-v1":
        from retire_complete_generation_chain import prepare as generation_prepare
        return generation_prepare(item, publisher)
    if spec.get("schema") == "readme15-completed-derived-terminal-summary-retirement-v1":
        if "cases" in spec["reproduction"]:
            from retire_derived_families import prepare as derived_prepare
        else:
            from retire_derived_terminal import prepare as derived_prepare
        return derived_prepare(item, publisher)
    cfg, spec = specification(item, publisher)
    item["_reproducible_retirement_paths"] = [publisher.path_ok(spec["delete_entries"][0]["path"]),
                                             publisher.path_ok(cfg["receipt_path"])]

def check(repo, item, head, when, publisher):
    spec = json.loads(publisher.source(item[KEY]["spec"]))
    if spec.get("schema") == "completed-reproducible-scientific-outputs-root15-retirement-v1":
        from retire_complete_generation_chain import check as generation_check
        return generation_check(repo, item, head, when, publisher)
    if spec.get("schema") == "readme15-completed-derived-terminal-summary-retirement-v1":
        if "cases" in spec["reproduction"]:
            from retire_derived_families import check as derived_check
        else:
            from retire_derived_terminal import check as derived_check
        return derived_check(repo, item, head, when, publisher)
    cfg, spec = specification(item, publisher)
    row = spec["delete_entries"][0]
    name = publisher.path_ok(row["path"])
    if publisher.file_at(repo, head, name) != row["expected_git_blob_sha"]:
        raise ValueError("The actual current scientific report changed before retirement")
    dest = publisher.safe_destination(repo, name)
    if dest.stat().st_size != row["expected_bytes"]:
        raise ValueError("The actual current whole-file size changed")
    current = dest.read_bytes()
    if publisher.gitsha(current) != row["expected_git_blob_sha"]:
        raise ValueError("The complete current scientific output bytes changed")
    if publisher.file_at(repo, head, cfg["receipt_path"]) is not None:
        raise ValueError("The recovery receipt already exists outside this idempotent publication")
    recipe = spec["reproduction"]
    original = recipe["sole_complete_data_dependency"]
    producer = recipe["producer"]
    conclusion = spec["whole_original_small_identity_evidence"][0]
    for protected in (producer, conclusion):
        if publisher.file_at(repo, head, protected["path"]) != protected["git_blob_sha"]:
            raise ValueError("A complete original source or scientific conclusion changed")
    publisher.call(repo, "fetch", "--filter=blob:none", "--depth=1", "origin", original["commit"])
    historical = original["commit"] + ":" + original["path"]
    if publisher.line(repo, "rev-parse", historical) != original["git_blob_sha"]:
        raise ValueError("The independent complete historical input identity differs")
    if int(publisher.line(repo, "cat-file", "-s", original["git_blob_sha"])) != original["bytes"]:
        raise ValueError("The independent complete historical input size differs")
    recovery = recipe["projection_source"]
    with tempfile.TemporaryDirectory(prefix="actual91-full-byte-recovery-", dir=os.environ["RUNNER_TEMP"]) as scratch:
        script = Path(scratch) / "recover_actual91_derived_key_report.py"
        output = Path(scratch) / "actual91-current-whole.json"
        script.write_bytes(publisher.source(recovery))
        argv = [sys.executable, str(script), "--repo", str(repo), "--output", str(output)]
        actual = subprocess.run(argv, cwd=repo, env=publisher.env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, timeout=600)
        if actual.returncode:
            raise RuntimeError("Complete historical byte recovery failed: " +
                               actual.stderr.decode(errors="replace")[-2200:])
        report = json.loads(actual.stdout)
        restored = output.read_bytes()
        if restored != current:
            raise ValueError("The entire recovered scientific report differs from the entire current report")
        observed_sha = publisher.sha(current)
        if (report["bytes"] != len(current) or report["sha256"] != observed_sha or
            report["git_blob_sha"] != row["expected_git_blob_sha"] or
            report["original_whole_sha256"] != recipe["expected_original_output"]["sha256"] or
            report["input_whole_sha256"] != original["sha256"] or
            report["scientific_execution"] is not False):
            raise ValueError("The actual full-byte recovery receipt disagrees")
    receipt = {
        "schema": "actual91-complete-derived-scientific-output-recovery-and-retirement-v1",
        "classification": spec["classification"],
        "actual_public_run": os.environ["GITHUB_RUN_ID"],
        "actual_public_attempt": os.environ["GITHUB_RUN_ATTEMPT"],
        "actual_control_commit": os.environ["GITHUB_SHA"],
        "actual_main_before_ordinary_commit": head,
        "actual_pull_utc": when,
        "actual_recovery_completed_utc": publisher.timestamp(),
        "actual_python": sys.version,
        "retired_output": {"path": name, "bytes": len(current), "git_blob_sha": publisher.gitsha(current),
                           "sha256": observed_sha},
        "complete_recovery_source": recovery,
        "independent_complete_input": {k: original[k] for k in ("path", "commit", "bytes", "git_blob_sha", "sha256")},
        "complete_original_output": recipe["expected_original_output"],
        "complete_qualification_specification": cfg["spec"],
        "actual_exit_code": actual.returncode,
        "whole_recovered_and_current_bytes_identical": True,
        "original_pretty_and_current_lexical_formats_both_verified": True,
        "scientific_source_imported_or_executed": False,
        "scientific_arithmetic": False,
        "original_conclusion_preserved": conclusion,
        "gross_topic_bytes_retired": len(current),
        "complete_recipe_and_note_bytes": sum(f["bytes"] for f in spec["ordinary_cli_files"]),
        "original_source_parameters_inputs_and_other_outputs_unchanged": True,
        "operation": "Delete only the completed derived output by ordinary CLI after this complete recovery; retain every original source, parameter, real scientific input and conclusion."
    }
    data = (json.dumps(receipt, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode()
    if len(data) > cfg["receipt_max_bytes"]:
        raise ValueError("The complete actual identity receipt exceeds its reserved bytes")
    publisher.emit("whole_scientific_output_byte_recovery", path=name, bytes=len(current),
                   sha256=observed_sha, current_git=publisher.gitsha(current), scientific_execution=False)
    return {name: (len(current), observed_sha)}, {cfg["receipt_path"]: data}
