"""Literal whole-file recovery of completed derived family summaries.
This administration preserves all first-hand returns and scientific input files.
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
    recipe = spec["reproduction"]
    cases = recipe.get("cases", [])
    rows = spec.get("delete_entries", [])
    run_ids = [c["run"] for c in cases]
    if (spec.get("schema") != SCHEMA or not cases or len(rows) != len(cases) or
        any(type(r) is not int or r <= 0 for r in run_ids) or len(set(run_ids)) != len(run_ids)):
        raise ValueError("Expected complete distinct derived-family recovery cases")
    if recipe["artifact_dependence"] or recipe["scientific_arithmetic"] or recipe["scientific_source_execution"]:
        raise ValueError("This operation is literal whole-byte recovery only")
    targets = {publisher.path_ok(r["path"]): r for r in rows}
    if len(targets) != len(cases):
        raise ValueError("Duplicate retirement target")
    for case in cases:
        expected = case["expected_current_output"]
        target = publisher.path_ok(expected["path"])
        row = targets[target]
        if not target.startswith(publisher.TOPIC + "notes/") or not target.endswith(".json"):
            raise ValueError("Only the specified ended topic summaries are selected")
        for small, full in (("bytes", "expected_bytes"), ("git_blob_sha", "expected_git_blob_sha"), ("sha256", "expected_sha256")):
            if expected[small] != row[full]:
                raise ValueError("The original output identities disagree")
        if not 0 < expected["bytes"] < 100000:
            raise ValueError("Expected one complete small output")
        if case["command"]["executable"] != "node":
            raise ValueError("The reviewed projection uses Node")
        for x in case["complete_independent_inputs"]:
            publisher.path_ok(x["path"])
            if x["path"] in targets or not 0 < x["bytes"] < 100000 or not re.fullmatch("[0-9a-f]{40}", x["commit"]):
                raise ValueError("An independent full historical input identity is missing")
    for wanted in spec["ordinary_cli_files"]:
        found = [f for f in item.get("files", []) if f["path"] == wanted["path"]]
        if len(found) != 1 or any(found[0][k] != wanted[k] for k in ("bytes", "git_blob_sha", "sha256")):
            raise ValueError("The complete recovery source and note must be retained")
    for attachment in spec["required_control_attachments"]:
        publisher.source(attachment)
    projection = recipe["projection_source"]
    if not projection["path"].endswith(".mjs") or not any(
            f["path"] == projection["path"] and f["git_blob_sha"] == projection["git_blob_sha"]
            for f in spec["ordinary_cli_files"]):
        raise ValueError("The exact complete projection source is absent")
    receipt = publisher.path_ok(cfg["receipt_path"])
    if not receipt.startswith(publisher.TOPIC + "notes/") or cfg["receipt_max_bytes"] != 10000:
        raise ValueError("The actual full identity receipt needs its declared topic allowance")
    return cfg, spec, recipe, cases, targets

def retained_metadata(spec, recipe, cases):
    proof = recipe.get("complete_fixed_input_metadata_proof")
    if proof is None:
        proof = recipe["current_and_fixed_input_metadata_proof"]
    if "original_scientific_sources" in spec:
        frozen = spec["original_scientific_sources"]["fixed_path_role_metadata"]
    else:
        frozen = [x for case in cases for x in case["original_science"]["complete_source_and_parameters"]]
    retained = {}
    for x in [*proof, *frozen]:
        current = x.get("current_representation", x.get("current_identity", x))
        row = {"path": x["path"], "bytes": current["bytes"], "git_blob_sha": current["git_blob_sha"]}
        if row["path"] in retained and retained[row["path"]] != row:
            raise ValueError("Conflicting retained current input identities")
        retained[row["path"]] = row
    return list(retained.values()), frozen

def prepare(item, publisher):
    cfg, spec, recipe, cases, targets = prepared(item, publisher)
    item["_reproducible_retirement_paths"] = [*targets, cfg["receipt_path"]]

def check(repo, item, head, when, publisher):
    cfg, spec, recipe, cases, targets = prepared(item, publisher)
    originals = {}
    for name, row in targets.items():
        if publisher.file_at(repo, head, name) != row["expected_git_blob_sha"]:
            raise ValueError("A complete current derived summary changed")
        dest = publisher.safe_destination(repo, name)
        originals[name] = publisher.identity(dest.read_bytes(), {
            "path": name, "bytes": row["expected_bytes"],
            "git_blob_sha": row["expected_git_blob_sha"], "sha256": row["expected_sha256"]})
    if publisher.file_at(repo, head, cfg["receipt_path"]) is not None:
        raise ValueError("Actual recovery receipt already exists outside this idempotent item")
    retained, frozen_roles = retained_metadata(spec, recipe, cases)
    prior_source_bytes = 0
    if "prerequisite" in spec:
        prior = spec["prerequisite"]["prior_two_run_source"]
        if publisher.file_at(repo, head, prior["path"]) != spec["prerequisite"]["require_current_source_git"]:
            raise ValueError("The complete prior shared recovery source is not current")
        if prior["git_blob_sha"] != spec["prerequisite"]["require_current_source_git"]:
            raise ValueError("The prior recovery source identities disagree")
        publisher.identity(publisher.safe_destination(repo, prior["path"]).read_bytes(), prior)
        prior_source_bytes = prior["bytes"]
    for x in retained:
        name = publisher.path_ok(x["path"])
        if publisher.file_at(repo, head, name) != x["git_blob_sha"]:
            raise ValueError("An original current input/source changed: " + name)
        if int(publisher.line(repo, "cat-file", "-s", x["git_blob_sha"])) != x["bytes"]:
            raise ValueError("An original current whole-file size changed: " + name)
    inputs = [x for case in cases for x in case["complete_independent_inputs"]]
    for commit in sorted({x["commit"] for x in [*inputs, *frozen_roles]}):
        publisher.call(repo, "fetch", "--filter=blob:none", "--depth=1", "origin", commit)
    for x in [*inputs, *frozen_roles]:
        if publisher.line(repo, "rev-parse", x["commit"] + ":" + x["path"]) != x["git_blob_sha"]:
            raise ValueError("A fixed complete original path differs: " + x["path"])
        if int(publisher.line(repo, "cat-file", "-s", x["git_blob_sha"])) != x["bytes"]:
            raise ValueError("A fixed complete original size differs: " + x["path"])
    projection = recipe["projection_source"]
    node = subprocess.check_output(["node", "--version"], text=True, timeout=30).strip()
    actual_cases = []
    with tempfile.TemporaryDirectory(prefix="complete-two-family-recovery-", dir=os.environ["RUNNER_TEMP"]) as temp:
        script = Path(temp) / "recover.mjs"
        script.write_bytes(publisher.source(projection))
        for case in cases:
            target = case["expected_current_output"]["path"]
            output = Path(temp) / ("run" + str(case["run"]) + ".json")
            actual = subprocess.run(
                ["node", str(script), "--run", str(case["run"]), "--repo", str(repo), "--output", str(output)],
                cwd=repo, env=publisher.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=600)
            if actual.returncode:
                raise RuntimeError("Complete literal recovery failed: " + actual.stderr.decode(errors="replace")[-2200:])
            report = json.loads(actual.stdout)
            raw = originals[target]
            if output.read_bytes() != raw:
                raise ValueError("The entire restored output differs from the current original")
            if (report.get("completed") is not True or report.get("scientific_execution") is not False or
                str(report.get("run")) != str(case["run"]) or report["bytes"] != len(raw) or
                report["sha256"] != publisher.sha(raw) or report["git_blob_sha"] != publisher.gitsha(raw)):
                raise ValueError("The actual complete identity receipt differs")
            actual_cases.append({
                "run": case["run"], "actual_exit_code": actual.returncode,
                "actual_reprojection_completed_utc": publisher.timestamp(),
                "retired_output": {"path": target, "bytes": len(raw),
                    "git_blob_sha": publisher.gitsha(raw), "sha256": publisher.sha(raw)},
                "complete_independent_inputs": [
                    {k: x[k] for k in ("path", "commit", "bytes", "git_blob_sha", "sha256")}
                    for x in case["complete_independent_inputs"]],
                "whole_reproduced_bytes_equal_original": True})
    receipt = {
        "schema": "actual-complete-family-terminal-recovery-and-retirement-v1",
        "classification": spec["classification"],
        "actual_public_run": os.environ["GITHUB_RUN_ID"],
        "actual_attempt": os.environ["GITHUB_RUN_ATTEMPT"],
        "actual_control_commit": os.environ["GITHUB_SHA"],
        "actual_main_before_ordinary_commit": head,
        "actual_pull_utc": when, "actual_node": node,
        "complete_qualification_specification": cfg["spec"],
        "complete_recovery_source": projection,
        "actual_cases": actual_cases,
        "complete_scientific_role_paths_verified": len(frozen_roles),
        "current_inputs_and_sources_verified": len(retained),
        "current_complete_delivery_representations_unchanged": True,
        "scientific_execution": False, "scientific_arithmetic": False,
        "gross_topic_bytes_retired": sum(len(x) for x in originals.values()),
        "complete_recipe_and_note_bytes": sum(x["bytes"] for x in spec["ordinary_cli_files"]),
        "prior_existing_recovery_source_bytes": prior_source_bytes,
        "incremental_recipe_and_note_bytes": sum(x["bytes"] for x in spec["ordinary_cli_files"]) - prior_source_bytes,
        "operation": "Ordinary CLI retirement of only the completely recovered named derived summaries. All first-hand notes, sources, parameters and real input parents remain unchanged."
    }
    data = (json.dumps(receipt, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode()
    if len(data) > cfg["receipt_max_bytes"]:
        raise ValueError("The complete actual receipt exceeds its reserved allowance")
    publisher.emit("complete_family_terminal_summaries_recovered", runs=[c["run"] for c in cases],
                   bytes=sum(len(x) for x in originals.values()), scientific_execution=False)
    return {name: (len(raw), publisher.sha(raw)) for name, raw in originals.items()}, {cfg["receipt_path"]: data}
