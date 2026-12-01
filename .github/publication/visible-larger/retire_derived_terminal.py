"""Retire only an ended scientific field projection with complete independent inputs.
The original first-hand scientific returns, code and parameters are preserved.
No numerical source, solver, AST or scientific preflight is executed here.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

KEY = "retire_reproducible_outputs"
SCHEMA = "readme15-completed-derived-terminal-summary-retirement-v1"

def prepared(item, publisher):
    cfg = item[KEY]
    spec = json.loads(publisher.source(cfg["spec"]))
    if spec.get("schema") != SCHEMA or len(spec.get("delete_entries", [])) != 1:
        raise ValueError("Expected one complete derived-terminal recovery specification")
    row = spec["delete_entries"][0]
    target = publisher.path_ok(row["path"])
    if not target.startswith(publisher.TOPIC + "notes/") or not target.endswith(".json"):
        raise ValueError("Only the specified completed topic summary may be retired")
    if not 0 < row["expected_bytes"] < 100000 or not re.fullmatch("[0-9a-f]{64}", row["expected_sha256"]):
        raise ValueError("A complete small current-output identity is required")
    recipe = spec["reproduction"]
    if recipe["artifact_dependence"] or recipe["scientific_arithmetic"] or recipe["scientific_source_execution"]:
        raise ValueError("This hook only performs the complete literal projection")
    inputs = recipe["complete_independent_inputs"]
    if not inputs or any(x["path"] == target for x in inputs):
        raise ValueError("The target is not an independent recovery input")
    for x in inputs:
        publisher.path_ok(x["path"])
        if not 0 < x["bytes"] < 100000 or not re.fullmatch("[0-9a-f]{40}", x["commit"]):
            raise ValueError("The whole historical input identity is incomplete")
    for wanted in spec["ordinary_cli_files"]:
        candidates = [x for x in item.get("files", []) if x["path"] == wanted["path"]]
        if len(candidates) != 1 or any(candidates[0][k] != wanted[k] for k in ("bytes", "git_blob_sha", "sha256")):
            raise ValueError("The complete recovery source or note is not part of the ordinary commit")
    source = recipe["projection_source"]
    if recipe["command"]["executable"] != "node" or not source["path"].endswith(".mjs"):
        raise ValueError("The reviewed literal projection uses the declared Node source")
    if not any(x["path"] == source["path"] and x["git_blob_sha"] == source["git_blob_sha"] for x in spec["ordinary_cli_files"]):
        raise ValueError("The exact projection source must be retained")
    receipt = publisher.path_ok(cfg["receipt_path"])
    if not receipt.startswith(publisher.TOPIC + "notes/") or cfg["receipt_max_bytes"] != 6000:
        raise ValueError("The complete actual receipt needs its declared topic allowance")
    return cfg, spec, recipe, row

def prepare(item, publisher):
    cfg, spec, recipe, row = prepared(item, publisher)
    item["_reproducible_retirement_paths"] = [row["path"], cfg["receipt_path"]]

def check(repo, item, head, when, publisher):
    cfg, spec, recipe, row = prepared(item, publisher)
    target = row["path"]
    if publisher.file_at(repo, head, target) != row["expected_git_blob_sha"]:
        raise ValueError("The current derived report changed")
    dest = publisher.safe_destination(repo, target)
    if dest.stat().st_size != row["expected_bytes"]:
        raise ValueError("The current whole report size changed")
    original = publisher.identity(dest.read_bytes(), {
        "path": target, "bytes": row["expected_bytes"],
        "git_blob_sha": row["expected_git_blob_sha"], "sha256": row["expected_sha256"]})
    if publisher.file_at(repo, head, cfg["receipt_path"]) is not None:
        raise ValueError("The actual receipt already exists outside this idempotent publication")
    for retained in recipe["all_inputs_current_and_unchanged"]:
        name = publisher.path_ok(retained["path"])
        if publisher.file_at(repo, head, name) != retained["git_blob_sha"]:
            raise ValueError("A retained original input/source changed: " + name)
        if int(publisher.line(repo, "cat-file", "-s", retained["git_blob_sha"])) != retained["bytes"]:
            raise ValueError("A retained original metadata size changed: " + name)
    inputs = recipe["complete_independent_inputs"]
    for commit in sorted({x["commit"] for x in inputs}):
        publisher.call(repo, "fetch", "--filter=blob:none", "--depth=1", "origin", commit)
    for x in inputs:
        if publisher.line(repo, "rev-parse", x["commit"] + ":" + x["path"]) != x["git_blob_sha"]:
            raise ValueError("The full independent historical input path changed")
        if int(publisher.line(repo, "cat-file", "-s", x["git_blob_sha"])) != x["bytes"]:
            raise ValueError("The full independent historical input size changed")
    node = subprocess.check_output(["node", "--version"], text=True, timeout=30).strip()
    projection = recipe["projection_source"]
    with tempfile.TemporaryDirectory(prefix="complete-terminal-reprojection-", dir=os.environ["RUNNER_TEMP"]) as temp:
        script = Path(temp) / "recover.mjs"
        output = Path(temp) / "whole-original-summary.json"
        script.write_bytes(publisher.source(projection))
        actual = subprocess.run(["node", str(script), "--repo", str(repo), "--output", str(output)],
                                cwd=repo, env=publisher.env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, timeout=600)
        if actual.returncode:
            raise RuntimeError("Complete literal reprojection failed: " + actual.stderr.decode(errors="replace")[-2200:])
        report = json.loads(actual.stdout)
        restored = output.read_bytes()
        if restored != original:
            raise ValueError("Every restored byte must equal the current complete derived report")
        if (report.get("completed") is not True or report.get("scientific_execution") is not False or
            report["bytes"] != len(original) or report["sha256"] != publisher.sha(original) or
            report["git_blob_sha"] != publisher.gitsha(original)):
            raise ValueError("The actual complete output identity receipt differs")
    receipt = {
        "schema": "actual-complete-derived-terminal-reprojection-and-retirement-v1",
        "classification": spec["classification"],
        "actual_public_run": os.environ["GITHUB_RUN_ID"],
        "actual_attempt": os.environ["GITHUB_RUN_ATTEMPT"],
        "actual_control_commit": os.environ["GITHUB_SHA"],
        "actual_main_before_ordinary_commit": head,
        "actual_pull_utc": when,
        "actual_complete_reprojection_utc": publisher.timestamp(),
        "actual_node": node,
        "retired_output": {"path": target, "bytes": len(original),
                           "git_blob_sha": publisher.gitsha(original), "sha256": publisher.sha(original)},
        "complete_independent_inputs": inputs,
        "complete_recovery_source": projection,
        "complete_qualification_specification": cfg["spec"],
        "actual_exit_code": actual.returncode,
        "whole_reproduced_bytes_equal_original": True,
        "original_first_hand_returns_and_scientific_sources_unchanged": True,
        "scientific_source_imported_or_executed": False,
        "scientific_arithmetic": False,
        "gross_topic_bytes_retired": len(original),
        "complete_recipe_and_note_bytes": sum(x["bytes"] for x in spec["ordinary_cli_files"]),
        "operation": "Ordinary CLI deletion only of the completed derived field projection; original first-hand data, all scientific sources and parameters remain intact."
    }
    data = (json.dumps(receipt, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode()
    if len(data) > cfg["receipt_max_bytes"]:
        raise ValueError("The complete actual receipt exceeds its declared allowance")
    publisher.emit("complete_scientific_terminal_reprojection", path=target, bytes=len(original),
                   sha256=publisher.sha(original), scientific_execution=False)
    return {target: (len(original), publisher.sha(original))}, {cfg["receipt_path"]: data}
