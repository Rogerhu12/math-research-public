"""Restore the 47 archived batch notes in this fixed registry.

Note bodies are never parsed. Every destination is checked before
any replacement, and every required Git body is fully verified before writes.
Only original bytes or this registry's exact pointer bytes are accepted.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import tempfile
import time

OWNER = "Mech-q151-4f20805d-20261202"
BASE_RELATIVE = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
SOURCE = "ffa9af47e03fa501fbed2704dca52e78fb4f965b"
REGISTRY = "results/source_receipts/historical_transport_and_batch_ffa9af47_a_4f20805d.json"
REGISTRY_SHA256 = "d9bbdf268bd3c1cbcf57de09187dff211e46dc77944160c89fd8846a16b63dfc"
REGISTRY_BYTES = 21124
REGISTRY_BLOB = "85f0443758c8adb94132a7f1f787778db59baded"
HELPER = "scripts/restore_historical_transport_and_batch_ffa9af47_a_4f20805d.py"
SCHEMA = "q151-exact-git-historical-complete-outputs-v1"
POINTER_SCHEMA = "q151-exact-git-historical-complete-output-pointer-v1"
EXPECTED_FILES = 47
EXPECTED_BYTES = 545965
ALLOWED = {
    "notes/batch592_saved_H080_basis_physical_continuation_and_H060_single_job_retry_4f20805d.json": "old_batch_registration",
    "notes/batch594_fresh_rules_pull_after_actual_startup_failure_4f20805d.json": "old_batch_registration",
    "notes/batch595_actual_completed_fields_and_original_pending_work_4f20805d.json": "old_batch_registration",
    "notes/batch597_exact_duplicate_preservation_and_capacity_inventory_4f20805d.json": "old_batch_registration",
    "notes/batch598_historical_complete_outputs_and_original_physical_restarts_4f20805d.json": "old_batch_registration",
    "notes/batch599_read_three_actual_588_archives_without_repeating_physics_4f20805d.json": "old_batch_registration",
    "notes/batch602_observed_cancellations_and_two_saved_neighbour_fields_4f20805d.json": "old_batch_registration",
    "notes/batch603_actual_H020_archive_and_closed_H060_step_logs_4f20805d.json": "old_batch_registration",
    "notes/batch604_second_parent_replays_and_actual_runtime_evidence_4f20805d.json": "old_batch_registration",
    "notes/batch605_saved_material_continuations_and_resource_stages_4f20805d.json": "old_batch_registration",
    "notes/batch606_original_return310_twelve_and_three_direction_inputs_4f20805d.json": "old_batch_registration",
    "notes/batch607_H020_actual_path_stop_and_missing_natural_reference_inputs_4f20805d.json": "old_batch_registration",
    "notes/batch608_literal_control_rows_and_resumed_native_publication_4f20805d.json": "old_batch_registration",
    "notes/batch609_actual_H060_stage_and_original_reference_access_binding_4f20805d.json": "old_batch_registration",
    "notes/batch610_original_saved_material_continuations_and_unbound_inputs_4f20805d.json": "old_batch_registration",
    "notes/batch611_original_control_rows_and_old_runtime_readback_4f20805d.json": "old_batch_registration",
    "notes/batch612_retry_the_unexecuted_old_H060_runtime_reader_4f20805d.json": "old_batch_registration",
    "notes/batch613_actual_F51_stage_readback_and_runtime_path_fix_4f20805d.json": "old_batch_registration",
    "notes/batch614_original_free50_readback_and_bounded_transport_4f20805d.json": "old_batch_registration",
    "notes/batch615_verified_F51_continuation_and_fixed_Git_capacity_4f20805d.json": "old_batch_registration",
    "notes/batch616_free50_actual_63_steps_and_pending_trial_4f20805d.json": "old_batch_registration",
    "notes/batch617_two_completed_H040_archives_and_original_readers_4f20805d.json": "old_batch_registration",
    "notes/batch618_free50_registered_inputs_and_657_readback_diagnostic_4f20805d.json": "old_batch_registration",
    "notes/batch619_H040_measured_fields_and_continuations_4f20805d.json": "old_batch_registration",
    "notes/batch620_H080_return310_pressure36_saved_field_observation_4f20805d.json": "old_batch_registration",
    "notes/batch621_H040_total_history_model_audit_4f20805d.json": "old_batch_registration",
    "notes/batch622_sync657_original_decisions_and_independent_reductions_4f20805d.json": "old_batch_registration",
    "notes/batch623_H040_held_out_total_gradients_and_positive_block_models_4f20805d.json": "old_batch_registration",
    "notes/batch624_return310_physical_trial_and_H060_F51_archive_4f20805d.json": "old_batch_registration",
    "notes/batch626_H080_two_neighbour_state_pointers_and_archive_checks_4f20805d.json": "old_batch_registration",
    "notes/batch627_H080_sync657_shift_and_future_H040_block_directions_4f20805d.json": "old_batch_registration",
    "notes/batch628_H060_verified_parent_and_H080_matrix_observations_4f20805d.json": "old_batch_registration",
    "notes/batch631_H060_common_normalization_observation_4f20805d.json": "old_batch_registration",
    "notes/batch632_H080_local_curvature_and_closed_progress_registry_4f20805d.json": "old_batch_registration",
    "notes/batch633_first_eight_H060_and_unqualified_265_replay_4f20805d.json": "old_batch_registration",
    "notes/batch635_retain_265_original_trial_and_both_finger_records_4f20805d.json": "old_batch_registration",
    "notes/batch636_H020_fourteen_steps_and_1540_tile_short_group_4f20805d.json": "old_batch_registration",
    "notes/batch638_verified_159_H060_first_three_material_lanes_4f20805d.json": "old_batch_registration",
    "notes/batch639_H060_original_low_projection_and_H020_restore_4f20805d.json": "old_batch_registration",
    "notes/batch640_H020_K36_source_archive_recovery_4f20805d.json": "old_batch_registration",
    "notes/batch641_H020_saved_1931_control_chain_4f20805d.json": "old_batch_registration",
    "notes/batch642_H020_original_reference_and_dual_pull_4f20805d.json": "old_batch_registration",
    "notes/batch643_H060_lanes_and_H020_paired_work_4f20805d.json": "old_batch_registration",
    "notes/batch644_original_H020_material_input_checks_and_historical_records_4f20805d.json": "old_batch_registration",
    "notes/batch645_H020_six_original_archives_and_failed_restore_read_4f20805d.json": "old_batch_registration",
    "notes/batch647_H020_K12_actual_input_difference_and_literal_control_tests_4f20805d.json": "old_batch_registration",
    "notes/batch649_measure_separate_H020_K12_through_K36_natural_chart_4f20805d.json": "old_batch_registration",
}
NOTE_PATTERN = re.compile(r"notes/batch([0-9]{3})_[A-Za-z0-9_.-]+_4f20805d\.json")
def require(condition, message):
    if not condition:
        raise ValueError(message)


def identity(raw):
    return {
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
        ).hexdigest(),
    }


def original_identity(item):
    return {key: item[key] for key in ("bytes", "sha256", "git_blob")}


def pointer_bytes(item):
    pointer = {
        "schema": POINTER_SCHEMA,
        "original": {
            "ref": SOURCE,
            "path": BASE_RELATIVE + "/" + item["path"],
            "bytes": item["bytes"],
            "sha256": item["sha256"],
            "git_blob": item["git_blob"],
        },
        "view": "https://github.com/Rogerhu12/math-research-public/blob/" + SOURCE + "/" + BASE_RELATIVE + "/" + item["path"],
        "registry": REGISTRY,
        "restore": HELPER,
    }
    return (json.dumps(pointer, ensure_ascii=True, separators=(",", ":")) + "\n").encode("utf-8")


def regular_file(base, relative):
    """Reject traversal, links and executable/nonregular target bodies."""
    parts = relative.split("/")
    require(parts and not any(p in ("", ".", "..") for p in parts),
            "Invalid registered relative path")
    parent = base
    for part in parts[:-1]:
        parent = parent / part
        require(stat.S_ISDIR(parent.lstat().st_mode),
                "Registered parent is not a real directory: " + relative)
    target = parent / parts[-1]
    info = target.lstat()
    require(stat.S_ISREG(info.st_mode) and not (stat.S_IMODE(info.st_mode) & 0o111),
            "Registered target is not a regular 100644 body: " + relative)
    return target


def checked_utf8(raw, label):
    try:
        raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        raise ValueError("Non-UTF-8 registered body: " + label) from None


def load_registry(base):
    raw = regular_file(base, REGISTRY).read_bytes()
    require(identity(raw) == {
        "bytes": REGISTRY_BYTES, "sha256": REGISTRY_SHA256, "git_blob": REGISTRY_BLOB,
    }, "Different complete-output registry bytes")
    checked_utf8(raw, REGISTRY)
    document = json.loads(raw)
    require(document.get("schema") == SCHEMA and document.get("owner_session") == OWNER
            and document.get("source_commit") == SOURCE
            and document.get("original_bytes") == EXPECTED_BYTES,
            "Different complete-output registry scope")
    items = document.get("files")
    require(isinstance(items, list) and len(items) == EXPECTED_FILES,
            "Different complete-output registry length")
    seen = set()
    for item in items:
        require(isinstance(item, dict), "Invalid complete-output registry row")
        path = item.get("path")
        require(isinstance(path, str), "Invalid complete-output path type")
        note = NOTE_PATTERN.fullmatch(path)
        require(path in ALLOWED and "merge" not in path.lower()
                and note is not None and 584 <= int(note.group(1)) <= 649,
                "Out-of-scope batch note")
        require(path not in seen, "Duplicate complete-output path")
        seen.add(path)
        require(item.get("git_mode") == "100644"
                and item.get("record_type") == ALLOWED[path]
                and type(item.get("bytes")) is int and 1800 < item["bytes"] < 100000
                and isinstance(item.get("sha256"), str)
                and re.fullmatch(r"[0-9a-f]{64}", item["sha256"]) is not None
                and isinstance(item.get("git_blob"), str)
                and re.fullmatch(r"[0-9a-f]{40}", item["git_blob"]) is not None,
                "Invalid complete-output identity")
        require(identity(pointer_bytes(item)) == item.get("pointer"),
                "Different deterministic complete-output pointer")
    require(sum(item["bytes"] for item in items) == EXPECTED_BYTES,
            "Different complete-output original-byte total")
    return items


def classify(base, item):
    target = regular_file(base, item["path"])
    raw = target.read_bytes()
    signature = identity(raw)
    if signature == original_identity(item):
        checked_utf8(raw, item["path"])
        return "original"
    if signature == item["pointer"] and raw == pointer_bytes(item):
        checked_utf8(raw, item["path"])
        return "pointer"
    raise ValueError("Unexpected bytes at registered complete-output path: " + item["path"])


def preflight(base, items):
    return {item["path"]: classify(base, item) for item in items}


def git(root, *arguments, timeout=180):
    """Capture Git output; never print transport configuration or stderr."""
    try:
        result = subprocess.run(
            ["git", *arguments], cwd=root, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, timeout=timeout, check=False,
        )
    except subprocess.TimeoutExpired:
        raise RuntimeError("Timed out reading the fixed Git source") from None
    if result.returncode:
        raise RuntimeError("Fixed-source Git operation failed (status "
                           + str(result.returncode) + ")")
    return result.stdout


def repository_root(base):
    root = Path(git(base, "rev-parse", "--show-toplevel").decode("utf-8").strip()).resolve()
    require(base.relative_to(root).as_posix() == BASE_RELATIVE,
            "Different engineering checkout location")
    return root


def ensure_source(root):
    capability = subprocess.run(
        ["git", "--no-lazy-fetch", "--version"], cwd=root,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30,
    )
    present = False
    if capability.returncode == 0:
        probe = subprocess.run(
            ["git", "--no-lazy-fetch", "cat-file", "-t", SOURCE], cwd=root,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30,
        )
        present = probe.returncode == 0 and probe.stdout.strip() == b"commit"
    if not present:
        last = None
        for attempt in range(4):
            try:
                git(root, "fetch", "--filter=blob:none", "--depth=1", "--no-tags",
                    "origin", SOURCE, timeout=240)
                last = None
                break
            except RuntimeError as error:
                last = error
                if attempt < 3:
                    time.sleep(2 ** attempt)
        if last is not None:
            raise RuntimeError("Could not fetch the fixed complete-output donor") from last
    require(git(root, "cat-file", "-t", SOURCE).strip() == b"commit",
            "Fixed complete-output donor is not a commit")


def verify_source_tree(root, items):
    paths = [BASE_RELATIVE + "/" + item["path"] for item in items]
    raw = git(root, "ls-tree", "-r", "-z", "--full-tree", SOURCE, "--", *paths)
    observed = {}
    for record in raw.split(b"\0"):
        if not record:
            continue
        header, path_bytes = record.split(b"\t", 1)
        mode, kind, oid = header.decode("ascii").split(" ")
        path = path_bytes.decode("utf-8", errors="strict")
        require(path not in observed, "Duplicate immutable source-tree path")
        observed[path] = (mode, kind, oid)
    expected = {
        BASE_RELATIVE + "/" + item["path"]: ("100644", "blob", item["git_blob"])
        for item in items
    }
    require(observed == expected, "Different immutable complete-output source tree")


def retrieve_originals(root, items):
    # Bounded batches, same options as the repository prefetcher. Failure
    # leaves the original signed single-path Git reads below as fallback.
    objects = sorted({item["git_blob"] for item in items})
    for offset in range(0, len(objects), 64):
        try:
            git(root, "fetch", "--quiet", "--no-tags", "--no-write-fetch-head",
                "--filter=blob:none", "--depth=1", "origin", *objects[offset:offset+64], timeout=45)
        except RuntimeError:
            pass
    bodies = {}
    for item in items:
        source_path = SOURCE + ":" + BASE_RELATIVE + "/" + item["path"]
        last = None
        for attempt in range(4):
            try:
                raw = git(root, "show", source_path)
                last = None
                break
            except RuntimeError as error:
                last = error
                if attempt < 3:
                    time.sleep(2 ** attempt)
        if last is not None:
            raise RuntimeError("Could not read a registered complete output") from last
        require(identity(raw) == original_identity(item),
                "Different complete output at immutable source: " + item["path"])
        checked_utf8(raw, item["path"])
        bodies[item["path"]] = raw
    return bodies


def restore(task=None, check_only=False):
    """Restore exact original paths, or perform only the local preflight.

    All targets must exist as exact original bodies or exact registered
    pointers. Unknown/missing/linked files are never overwritten. A failed
    later rename leaves a restartable mixture of those same allowed states.
    """
    base = (Path(task) if task is not None else Path(__file__).resolve().parents[1]).resolve()
    items = load_registry(base)
    root = repository_root(base)
    before = preflight(base, items)
    pending = [item for item in items if before[item["path"]] == "pointer"]
    result = {
        "schema": "q151-exact-git-historical-complete-output-restoration-v1",
        "owner_session": OWNER,
        "source_commit": SOURCE,
        "registry": REGISTRY,
        "registry_sha256": REGISTRY_SHA256,
        "verified_targets": len(items),
        "original_bytes_registered": EXPECTED_BYTES,
        "originals_before": len(items) - len(pending),
        "pointers_before": len(pending),
        "read_only": bool(check_only),
        "restored_bodies": 0,
        "restored_bytes": 0,
        "scientific_json_values_parsed": False,
        "new_integrations": 0,
        "new_equilibria": 0,
    }
    if check_only or not pending:
        return result
    ensure_source(root)
    verify_source_tree(root, items)
    bodies = retrieve_originals(root, pending)
    # Nothing above writes a registered target. Stage all complete bodies
    # before the second all-target preflight and the first atomic replacement.
    staged = []
    try:
        for item in pending:
            destination = regular_file(base, item["path"])
            descriptor, name = tempfile.mkstemp(prefix=".q151-complete-restore-",
                                                 dir=str(destination.parent))
            temporary = Path(name)
            staged.append((item, temporary, destination))
            with os.fdopen(descriptor, "wb") as stream:
                os.fchmod(stream.fileno(), 0o644)
                require(stream.write(bodies[item["path"]]) == item["bytes"],
                        "Short complete-output staging write")
                stream.flush()
                os.fsync(stream.fileno())
            require(identity(temporary.read_bytes()) == original_identity(item),
                    "Different staged complete output")
        # Reject every unexpected destination before replacing the first one.
        preflight(base, items)
        for item, temporary, destination in staged:
            state = classify(base, item)
            if state == "original":
                temporary.unlink()
                continue
            os.replace(temporary, destination)
            require(classify(base, item) == "original",
                    "Atomic restoration did not reproduce original bytes")
            result["restored_bodies"] += 1
            result["restored_bytes"] += item["bytes"]
        require(all(state == "original" for state in preflight(base, items).values()),
                "Complete-output restoration left a pointer")
    finally:
        for _, temporary, _ in staged:
            try:
                temporary.unlink()
            except FileNotFoundError:
                pass
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", type=Path, default=None)
    parser.add_argument("--check", action="store_true",
                        help="Verify the closed registry and local states without writes or donor fetch.")
    arguments = parser.parse_args()
    result = restore(arguments.task, check_only=arguments.check)
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
