"""Ordinary root15 retirement from a complete unchanged scientific generation chain.
Only metadata and whole-byte identities are evaluated. No science or replay runs.
"""
import json
import os
import subprocess

KEY = "retire_reproducible_outputs"
SCHEMA = "completed-reproducible-scientific-outputs-root15-retirement-v1"
PREFIX = "topics/visible-flex-larger-amplitude/notes/r771-convex-meridian-46171324381-1-"

# The original R771 family and its exact limits remain unchanged.
# Additional families are individually reviewed ended generation chains.
FAMILIES = {
    46171324381: ("R771", 18, 385275, PREFIX),
    46175515918: ("R774", 12, 340418,
        "topics/visible-flex-larger-amplitude/notes/r774-shared-pose-retry-46175515918-1-"),
    46162184631: ("R764", 12, 393487,
        "topics/visible-flex-larger-amplitude/notes/r764-corrugated-whole-46162184631-1-"),
    46165595977: ("R766", 24, 394107,
        "topics/visible-flex-larger-amplitude/notes/r766-cyclic-ring-46165595977-1-"),
    46156613563: ("R758", 4, 142017,
        "topics/visible-flex-larger-amplitude/notes/r758-curved-crown-46156613563-1-"),
    46158942274: ("R760", 4, 168979,
        "topics/visible-flex-larger-amplitude/notes/r760-curved-crown-46158942274-1-"),
    46161216634: ("R762", 4, 238162,
        "topics/visible-flex-larger-amplitude/notes/r762-gauged-crown-46161216634-1-"),
    46314558856: ("Run125", 3, 120064,
        "topics/visible-flex-larger-amplitude/notes/run125-two-height-finite-static-spheres-"),
    46324843741: ("Run132", 3, 174386,
        "topics/visible-flex-larger-amplitude/notes/run132-phase-dependent-fixed-initial-spheres-"),
    46329533400: ("Run135", 4, 178106,
        "topics/visible-flex-larger-amplitude/notes/run135-concave-grip-and-cartesian-closed-torus-"),
    46145189191: ("Run38", 1, 46871,
        "topics/visible-flex-larger-amplitude/notes/run38-bent-disk-killing-"),
    46148644102: ("Run40", 1, 62928,
        "topics/visible-flex-larger-amplitude/notes/run40-bent-end-phase-"),
    46151180968: ("Run41", 1, 74308,
        "topics/visible-flex-larger-amplitude/notes/run41-bent-end-fan-"),
    46591744290: ("Run157-A1", 3, 265227,
        "topics/visible-flex-larger-amplitude/notes/run157-original-reports-46591744290/scientific/audit/F"),
    46255233533: ("Run116Repaired", 1, 50007,
        "topics/visible-flex-larger-amplitude/notes/run116-signed-area-normal-spheres-"),
    46232275499: ("Run99", 1, 50081,
        "topics/visible-flex-larger-amplitude/notes/run99-safe-five-arc-physical-torus-"),
    46321068599: ("Run128NaturalFailure", 4, 48231,
        "topics/visible-flex-larger-amplitude/notes/run128-concave-grip-and-cartesian-closed-torus-"),
    46221177238: ("Run84", 1, 48835,
        "topics/visible-flex-larger-amplitude/notes/run84-wide-periodic-lip-reach-"),
    46230662285: ("Run94", 1, 35943,
        "topics/visible-flex-larger-amplitude/notes/run94-central-cylinder-free-disks-and-shoulders-"),
    46397415599: ("Run142", 3, 58345,
        "topics/visible-flex-larger-amplitude/notes/run142-thick-dwell-spatial-spheres-"),
    46235375156: ("Run105", 1, 62146,
        "topics/visible-flex-larger-amplitude/notes/run105-finite-polynomial-core-torus-"),
    46240685107: ("Run108", 1, 66472,
        "topics/visible-flex-larger-amplitude/notes/run108-retained-four-mass-torus-"),
    46240787162: ("Run109", 1, 77487,
        "topics/visible-flex-larger-amplitude/notes/run109-true-anchor-covariance-torus-"),
    46296788551: ("Run124CompletedBranches", 3, 151302,
        "topics/visible-flex-larger-amplitude/notes/run124-fixed-analytic-guide-complete-spheres-"),
    46203673392: ("Run68", 1, 34284,
        "topics/visible-flex-larger-amplitude/notes/run68-joint-periodic-quarters-"),
    46219235403: ("Run82", 1, 69920,
        "topics/visible-flex-larger-amplitude/notes/run82-entire-periodic-temporal-lips-"),
}

def terminal_scope(spec, original_run):
    run = spec["actual_terminal_run"]
    if run["status"] != "completed":
        return False
    if original_run == 46321068599:
        # These four original processes naturally returned the same recorded
        # numerical exception. An outer failed job alone never qualifies.
        expected = {
            141529067491: "standard-reverse",
            141529067641: "enriched-forward",
            141529067785: "enriched-reverse",
            141529067812: "standard-forward",
        }
        jobs = run["jobs"]
        if (run["conclusion"] != "failure" or run.get("attempt") != 1 or
            run.get("source_commit") != "eb072389ea2317712b00db422d63def2e1f55a94" or
            len(jobs) != 4 or {j["id"] for j in jobs} != set(expected)):
            return False
        for job in jobs:
            result = job.get("original_scientific_return", {})
            if (job["status"] != "completed" or job["conclusion"] != "failure" or
                job.get("mode") != expected[job["id"]] or
                result.get("terminal") is not True or
                result.get("phase") != "scientific-return" or
                result.get("supervisor_exit") != 1 or result.get("worker_exit") != 1 or
                result.get("exception") !=
                    "ValueError: Integers to negative integer powers are not allowed." or
                result.get("returned_reports") != 0 or
                result.get("verified_whole_meshes") != 0):
                return False
        paths = {
            "topics/visible-flex-larger-amplitude/notes/"
            "run128-concave-grip-and-cartesian-closed-torus-" + mode +
            "-46321068599-1.json" for mode in expected.values()
        }
        return {row["path"] for row in spec["delete_entries"]} == paths
    if original_run != 46296788551:
        return run["conclusion"] == "success"
    # Only the three original successful jobs are ended. The fourth scientific
    # process has unknown exits and remains protected even though its job ended.
    expected = {
        141452477170: "standard-reverse",
        141452477223: "enriched-forward",
        141452477231: "enriched-reverse",
    }
    jobs = run["jobs"]
    if (run["conclusion"] != "cancelled" or len(jobs) != 3 or
        {j["id"] for j in jobs} != set(expected)):
        return False
    for job in jobs:
        result = job.get("original_scientific_return", {})
        if (job["status"] != "completed" or job["conclusion"] != "success" or
            job.get("mode") != expected[job["id"]] or
            result.get("terminal") is not True or
            result.get("supervisor_exit") != 0 or result.get("worker_exit") != 0):
            return False
    paths = {
        "topics/visible-flex-larger-amplitude/notes/"
        "run124-fixed-analytic-guide-complete-spheres-" + mode +
        "-46296788551-1.json" for mode in expected.values()
    }
    return {row["path"] for row in spec["delete_entries"]} == paths


def prepared(item, publisher):
    cfg = item[KEY]
    spec = json.loads(publisher.source(cfg["spec"]))
    rows = spec.get("delete_entries", [])
    original_run = spec.get("actual_terminal_run", {}).get("id")
    if spec.get("schema") != SCHEMA or original_run not in FAMILIES:
        raise ValueError("Only the explicitly reviewed ended generation chains are supported")
    family, count, total_bytes, prefix = FAMILIES[original_run]
    if len(rows) != count:
        raise ValueError("The reviewed complete " + family + " retirement scope differs")
    targets = {publisher.path_ok(x["path"]): x for x in rows}
    if (len(targets) != count or sum(x["expected_bytes"] for x in rows) != total_bytes or
        any(not p.startswith(prefix) or not p.endswith(".json") for p in targets)):
        raise ValueError("Only the declared ended original " + family + " outputs are selected")
    for x in rows:
        if not 0 < x["expected_bytes"] < 100000:
            raise ValueError("Expected complete small original text outputs")
    if (spec["actual_terminal_run"]["id"] != original_run or
        not terminal_scope(spec, original_run) or
        spec["actual_input_closure"]["external_scientific_files"] or
        spec["actual_input_closure"]["artifact_required"] or
        spec["actual_input_closure"]["unique_unknown_or_unreturned_state_required"]):
        raise ValueError("The actual completed source and independent input chain differs")
    for wanted in spec["ordinary_cli_files"]:
        found = [x for x in item.get("files", []) if x["path"] == wanted["path"]]
        if len(found) != 1 or any(found[0][k] != wanted[k] for k in ("bytes", "git_blob_sha", "sha256")):
            raise ValueError("The complete generation manifest, reader and explanation must be retained")
    for attachment in spec["required_control_attachments"]:
        publisher.source(attachment)
    for row in [*spec["complete_source_closure"], *spec["retained_files"]]:
        if publisher.path_ok(row["path"]) in targets:
            raise ValueError("An original scientific input or conclusion cannot be retired")
    receipt = publisher.path_ok(cfg["receipt_path"])
    if not receipt.startswith(publisher.TOPIC + "notes/") or cfg["receipt_max_bytes"] != 10000:
        raise ValueError("The actual identity receipt must use its declared topic allowance")
    return cfg, spec, targets

def prepare(item, publisher):
    cfg, spec, targets = prepared(item, publisher)
    item["_reproducible_retirement_paths"] = [*targets, cfg["receipt_path"]]

def whole_identity(repo, ref, path, row, publisher):
    actual = publisher.line(repo, "rev-parse", ref + ":" + path)
    if actual != row["git_blob_sha"]:
        raise ValueError("A retained complete fixed path differs: " + path)
    size = int(publisher.line(repo, "cat-file", "-s", actual))
    if size != row["bytes"] or not 0 < size < 100000:
        raise ValueError("A complete original text size differs: " + path)
    # The authenticated size lookup above has materialized this whole Git blob.
    raw = subprocess.run(["git", "cat-file", "blob", actual], cwd=repo,
                         check=True, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, timeout=600).stdout
    publisher.identity(raw, {"path":path, "bytes":row["bytes"],
                            "git_blob_sha":row["git_blob_sha"], "sha256":row["sha256"]})
    return raw

def reviewed_source_versions(original_run, row):
    a, b = row["current"], row["fixed"]
    keys = ("bytes", "git_blob_sha", "sha256")
    if all(a[key] == b[key] for key in keys):
        return True
    # Two exact later source revisions are retained unchanged at current main.
    # The original Run142 generation uses ONLY its complete original fixed S.
    if (original_run != 46397415599 or
        b.get("commit") != "735be5e0f282b9c422b814938237eea3eeeccd75"):
        return False
    pairs = {
        "topics/visible-flex-larger-amplitude/scripts/resume_20261130/r1151_whole_gram_response.py": (
            (7994, "43d3f34791dbdebc254d24f06c1cf7859c179c9a", "9b681cde05c373be3aa485627be2b57a4d207c2d8530c2b63ac0a49330dcf839"),
            (8080, "871e1b92853eadcd2711fac0138c48cafa784d5a", "7e87636d343e2f6dcb3aa7fbb365ed2a611dab508e10d555487c6c0a7be600d6")),
        "topics/visible-flex-larger-amplitude/scripts/resume_20261128/observe_run142_thick_dwell.py": (
            (13501, "4f518a9165e6252353b6f53b131b8f790c12fec2", "0b442d4e19b2b19fdb3f24bbb855756a343328176a1fa46f6f186b6e939297ac"),
            (13372, "fa76af9f66dd1db800ee3f86f34165adb23a0c66", "4b8e22a3d1544b27faf98ebbbf6090b8eff3e45af3b6225b5b5984dd5b7e1e1c")),
    }
    pair = pairs.get(row["path"])
    return (pair is not None and tuple(a[key] for key in keys) == pair[0] and
            tuple(b[key] for key in keys) == pair[1])


def check(repo, item, head, when, publisher):
    cfg, spec, targets = prepared(item, publisher)
    originals = {}
    for path, x in targets.items():
        if publisher.file_at(repo, head, path) != x["expected_git_blob_sha"]:
            raise ValueError("A named complete derived output changed before ordinary retirement")
        raw = publisher.safe_destination(repo, path).read_bytes()
        originals[path] = publisher.identity(raw, {
            "path":path, "bytes":x["expected_bytes"], "git_blob_sha":x["expected_git_blob_sha"],
            "sha256":x["expected_sha256"]})
    if publisher.file_at(repo, head, cfg["receipt_path"]) is not None:
        raise ValueError("Receipt already exists outside this idempotent item")
    retained = {}
    for x in spec["complete_source_closure"]:
        a, b = x["current"], x["fixed"]
        if not reviewed_source_versions(spec["actual_terminal_run"]["id"], x):
            raise ValueError("An original scientific source changed outside its exact reviewed pair")
        retained[x["path"]] = a
    for x in spec["retained_files"]:
        if x["path"] in retained and any(retained[x["path"]][key] != x[key]
                                         for key in ("bytes", "git_blob_sha", "sha256")):
            raise ValueError("Conflicting complete retained evidence identities")
        retained[x["path"]] = x
    for path, row in retained.items():
        whole_identity(repo, head, path, row, publisher)
    commits = set(spec["history_restore_commits"].values())
    for x in spec["complete_source_closure"]:
        commits.add(x["fixed"]["commit"])
    commits.add(spec["parameter_inventory"]["fixed"]["commit"])
    for commit in sorted(commits):
        publisher.call(repo, "fetch", "--filter=blob:none", "--depth=1", "origin", commit)
    for x in spec["complete_source_closure"]:
        whole_identity(repo, x["fixed"]["commit"], x["path"], x["fixed"], publisher)
    pin = spec["parameter_inventory"]
    whole_identity(repo, pin["fixed"]["commit"], pin["path"], pin["fixed"], publisher)
    if publisher.file_at(repo, head, pin["path"]) != pin["current"]["git_blob_sha"]:
        raise ValueError("The complete current parameter inventory changed")
    manifest = json.loads(publisher.source(spec["optional_exact_history_recovery"]["manifest"]))
    if len(manifest["outputs"]) != len(targets):
        raise ValueError("Complete historical output binding count differs")
    for entry in manifest["outputs"]:
        path = entry["path"]
        if path not in targets:
            raise ValueError("Historical archive target differs")
        for variant in ("current", "original"):
            row = entry[variant]
            if (publisher.line(repo, "rev-parse", row["commit"] + ":" + path) != row["git_blob_sha"] or
                int(publisher.line(repo, "cat-file", "-s", row["git_blob_sha"])) != row["bytes"]):
                raise ValueError("A complete independently retained historical output differs")
        if any(entry["current"][key] != targets[path]["expected_" + key]
               for key in ("bytes", "git_blob_sha", "sha256")):
            raise ValueError("The manifest and actual current output differ")
    rows = [{"path":p, "bytes":len(raw), "git_blob_sha":publisher.gitsha(raw),
             "sha256":publisher.sha(raw)} for p, raw in originals.items()]
    receipt = {
        "schema":"actual-root15-complete-generation-chain-retirement-v1",
        "classification":spec["classification"],
        "actual_public_run":os.environ["GITHUB_RUN_ID"],
        "actual_attempt":os.environ["GITHUB_RUN_ATTEMPT"],
        "actual_control_commit":os.environ["GITHUB_SHA"],
        "actual_main_before_ordinary_commit":head,
        "actual_pull_utc":when,
        "actual_identity_checks_completed_utc":publisher.timestamp(),
        "complete_qualification_specification":cfg["spec"],
        "complete_generation_and_output_manifest":spec["optional_exact_history_recovery"]["manifest"],
        "actual_retired_complete_outputs":rows,
        "complete_source_roles_verified_current_and_fixed":len(spec["complete_source_closure"]),
        "complete_current_source_and_evidence_files_verified":len(retained),
        "fixed_and_current_parameter_inventory_full_identities_verified":True,
        "fixed_history_commits":spec["history_restore_commits"],
        "actual_original_scientific_run":spec["actual_terminal_run"]["id"],
        "actual_original_scientific_job":spec["actual_terminal_run"]["jobs"][0]["id"],
        "gross_topic_bytes_retired":sum(len(raw) for raw in originals.values()),
        "new_complete_topic_recipe_bytes":sum(x["bytes"] for x in spec["ordinary_cli_files"]),
        "scientific_execution":False,"scientific_replay":False,"archive_reader_execution":False,
        "eligibility":"Complete unchanged analytical source, original full parameters, real finished run and independent actual input chain; no new numerical replay was required.",
        "recording_stage":"Prepared after actual pull and whole identity checks, before the ordinary deletion commit. The actual resulting main commit and topic size are recorded by the publisher and root's subsequent real main observation.",
        "original_conclusions_full_sources_inputs_and_all_other_files_unchanged":True
    }
    data = (json.dumps(receipt, ensure_ascii=False, separators=(",",":"), allow_nan=False) + "\n").encode()
    if len(data) > cfg["receipt_max_bytes"]:
        raise ValueError("The complete actual administrative receipt exceeds its reserved bytes")
    publisher.emit("completed_scientific_generation_chain_retirement",
                   files=len(rows), bytes=sum(x["bytes"] for x in rows),
                   original_run=spec["actual_terminal_run"]["id"], scientific_execution=False)
    return {p:(len(raw),publisher.sha(raw)) for p,raw in originals.items()}, {cfg["receipt_path"]:data}
