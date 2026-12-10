"""Preload only the exact completed publication records in the signed registry.

Each destination is checked before any replacement. Every required Git body
is verified in full before writing. Existing files must be byte-identical to
the fixed original or its registered pointer. No scientific values are read.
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
SOURCE = "6da6aa19db0a71a499b2899f1980467bbf0fd39b"
REGISTRY = "results/source_receipts/historical_publication_records_6da6aa19_4f20805d.json"
REGISTRY_SHA256 = "1037fc3847ee7b5c82bab6c208495146690e0f243b7fe78525229188948272a7"
REGISTRY_BYTES = 16951
REGISTRY_BLOB = "c5afa710f172a1349227056292fc41061a391983"
HELPER = "scripts/restore_historical_publication_records_6da6aa19_4f20805d.py"
SCHEMA = "q151-immutable-completed-publication-and-catalog-records-v1"
POINTER_SCHEMA = "q151-immutable-completed-publication-record-location-v1"
EXPECTED_FILES = 35
EXPECTED_BYTES = 609232
ARCHIVE_INDEPENDENT_CASES = (
            "inspect-inactive-whole-intermediate-bodies-for-reproducible-outputs",
            "H080-soft-free-measured-3023-columns-at-265-and-275-after-5-3-accepted-steps",
            "match-complete-same-name-outputs-of-prior-shell-steps",
            "H080-sync657-rotate-18-with-exact-small-products-and-original-step-check",
            "H080-sync657-measure-the-48-plus-13-SHELL-update-scales",
            "H080-sync657-compare-the-three-signed-models-from-the-original-direction-pages",
            "H080-sync657-equilibrated-quadratics-in-the-original-ball",
            "plot-H060-yaw-only-two-fixed-pad-equator-and-lateral-offset",
            "H060-free80-saved-gradient-against-the-original-4113-and-108-columns",
            "H150-short-axis-tangency-check-the-natural-support-against-material-jets",
            "read-H060-free80-F51-after-original-4436-ordered-material-input",
            "compare-H060-8192-geometry-on-all-48-phase-arguments",
            "inspect-repeated-unmodified-material-input-and-search-bodies",
            "recover-H020-verified-K16-native-configuration-after-the-K12-original",
            "recover-H020-staged-reference-with-exact-K12-controls-and-embedded-blocks",
            "read-H080-sync657-measured-search-and-original-dot-product-checks",
            "inspect-unreferenced-transport-and-batch-records",
            "read-H020-exact-intermediate-natural-matrices-from-the-K36-archive",
            "read-H080-sync657-uniform-search-at-recorded-and-live-dot-products",
            "read-H020-K12-original-natural-metric-from-the-preserved-F15-geometry",
            "read-H080-sync657-solver-exception-from-the-uniform-trial-reader",
            "H060-recovered-M28-metric-on-the-embedded-physical-TOTAL",
            # These read-only reductions open their own original job archives.
            "read-H060-original-ordered-paired-material-fold-671",
            # These read-only reductions open their own original job archives.
            "H060-original-ordered-paired-material-fold-655_658_663_669",
            # These read-only reductions open their own original job archives.
            "read-H060-original-paired-lane-3724-4436-after-643c",
            "read-H020-i14-original-material-pair-after-650",
            # Undeformed natural charts use the four frozen material fields.
            "recover-H020-original-K12-K36-inputs-with-stage-specific-raw-targets",
            # Self-contained original ZIP preservation; no optimizer diagnostics.
            "preserve-H080-free50-original-K32-K36",
            "preserve-H080-free50-original-1863-1866",
            "preserve-H080-free50-original-1869-displacement-frame",
            # Natural frame inputs: only frozen geometry and signed source documents.
            "H060-M28-reference-at-the-registered-natural-six-control-rows",
            # These read-only reductions open their own original job archives.
            "read-H060-original-paired-lane-3011-3724-after-643b",
            "inspect-historical-intermediate-receipt-usage",
            "rules-refresh",
            "inspect-owned-publication-receipts-for-required-capacity",
            "inspect-exact-historical-material-body-duplicates-for-capacity",
            "inspect-historical-note-and-run-body-capacity",
            "read-actual-H060-second-cancellation-context",
            "read-actual-H060-observed-worker-cancellation-context",
            "read-H080-sync657-actual-592-failure-context",
            "read-H080-sync657-615-reader-failure-context",
            "read-H080-sync657-615-verified-solver-error",
            "read-H040-return105-70-real-steps-predict-held-out-gradients",
            "read-H040-return105-stored-positive-block-model-on-70-steps",
            "inspect-H080-sync657-saved-652-models-and-W-step-scale",
            "read-H060-original-M28-recorded-runtime-and-frozen-source-identities")
ALLOWED = {
    "results/runs/48435283307/extension-10-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-11-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-12-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-13-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-14-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-15-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-2-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-3-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-4-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-5-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-6-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-7-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-8-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48435283307/extension-9-rules-refresh/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48461811056/extension-1-read-actual-H060-observed-worker-cancellation-context/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48463587202/extension-1-read-actual-H060-observed-worker-cancellation-context/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48466584917/extension-1-preserve-H080-return310-original-1024-source-before-expiry/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48469979027/extension-1-preserve-H080-plus12-plus3-original-inputs/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48485303681/extension-1-read-H060-original-M28-recorded-runtime-and-frozen-source-identities/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48485699913/extension-1-read-H060-original-M28-recorded-runtime-and-frozen-source-identities/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48486598256/extension-1-read-H060-original-M28-recorded-runtime-and-frozen-source-identities/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48489744851/extension-1-read-H060-original-M28-recorded-runtime-and-frozen-source-identities/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/runs/48499619982/extension-1-read-H080-sync657-615-verified-solver-error/source_manifest_merge_4f20805d.json": "publication_merge_receipt",
    "results/source_receipts/archived_completed_launch_sources_300_to_306_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/archived_completed_launch_sources_307_to_310_and_313_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/archived_completed_publication_sources_271_to_293_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/archived_completed_rules_publication_and_transport_45_47_48_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/archived_completed_rules_transport_18_to_38_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/archived_completed_rules_workflow_publication_receipts_308_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/archived_historical_delivery_and_preservation_merge_receipts_590_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/archived_historical_publication_merge_receipts_through_R42_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/archived_historical_rules_refresh_publication_merge_receipts_R43_to_R48_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/archived_publication_transactions_206_to_225_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/archived_publication_transactions_226_to_245_4f20805d.json": "completed_publication_catalog",
    "results/source_receipts/publication_merge_capacity_595_4f20805d.json": "completed_publication_catalog",
}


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
    }, "Different publication-record registry bytes")
    checked_utf8(raw, REGISTRY)
    document = json.loads(raw)
    require(document.get("schema") == SCHEMA and document.get("owner_session") == OWNER
            and document.get("source_commit") == SOURCE
            and document.get("original_bytes") == EXPECTED_BYTES,
            "Different publication-record registry scope")
    items = document.get("files")
    require(isinstance(items, list) and len(items) == EXPECTED_FILES,
            "Different publication-record registry length")
    seen = set()
    for item in items:
        require(isinstance(item, dict), "Invalid publication-record registry row")
        path = item.get("path")
        require(isinstance(path, str), "Invalid publication-record path type")
        require(path in ALLOWED and item.get("record_type") == ALLOWED[path],
                "Not a registered administrative path or type")
        require(path not in seen, "Duplicate publication-record path")
        seen.add(path)
        require(item.get("git_mode") == "100644"
                and type(item.get("bytes")) is int and 1000 < item["bytes"] < 100000
                and isinstance(item.get("sha256"), str)
                and re.fullmatch(r"[0-9a-f]{64}", item["sha256"]) is not None
                and isinstance(item.get("git_blob"), str)
                and re.fullmatch(r"[0-9a-f]{40}", item["git_blob"]) is not None,
                "Invalid publication-record identity")
        require(identity(pointer_bytes(item)) == item.get("pointer"),
                "Different deterministic publication-record pointer")
    require(sum(item["bytes"] for item in items) == EXPECTED_BYTES,
            "Different publication-record original-byte total")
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
    raise ValueError("Unexpected bytes at registered publication-record path: " + item["path"])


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
            raise RuntimeError("Could not fetch the fixed publication-record donor") from last
    require(git(root, "cat-file", "-t", SOURCE).strip() == b"commit",
            "Fixed publication-record donor is not a commit")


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
    require(observed == expected, "Different immutable publication-record source tree")


def retrieve_originals(root, items):
    # One bounded batch, same options as the repository prefetcher. Failure
    # leaves the original signed single-path Git reads below as fallback.
    objects = sorted({item["git_blob"] for item in items})
    require(0 < len(objects) <= 64, "Different completed-publication batch")
    try:
        git(root, "fetch", "--quiet", "--no-tags", "--no-write-fetch-head",
            "--filter=blob:none", "--depth=1", "origin", *objects, timeout=45)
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
            raise RuntimeError("Could not read a registered publication record") from last
        require(identity(raw) == original_identity(item),
                "Different publication record at immutable source: " + item["path"])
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
        "schema": "q151-completed-publication-record-restoration-v1",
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
            descriptor, name = tempfile.mkstemp(prefix=".q151-publication-restore-",
                                                 dir=str(destination.parent))
            temporary = Path(name)
            staged.append((item, temporary, destination))
            with os.fdopen(descriptor, "wb") as stream:
                os.fchmod(stream.fileno(), 0o644)
                require(stream.write(bodies[item["path"]]) == item["bytes"],
                        "Short publication-record staging write")
                stream.flush()
                os.fsync(stream.fileno())
            require(identity(temporary.read_bytes()) == original_identity(item),
                    "Different staged publication record")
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
                "Publication-record restoration left a pointer")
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
