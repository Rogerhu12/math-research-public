"""Restore 72 exact archived intermediate output files.

The registry covers 63 fixed historical directories.
Scientific JSON bodies are never parsed. Every destination is checked before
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
SOURCE = "2f82ecc220c84e87c191bf897e549536bd85a0a8"
REGISTRY = "results/source_receipts/historical_intermediate_pages_2f82ecc2_a_4f20805d.json"
REGISTRY_SHA256 = "0ca1d34965c4ca1e62a440c0e031db39007636bd02b0888cca483b21903c1a34"
REGISTRY_BYTES = 37158
REGISTRY_BLOB = "caf8524b8c1c7ef2b3c3e6b82c07feb91e06f544"
HELPER = "scripts/restore_historical_intermediate_pages_2f82ecc2_a_4f20805d.py"
SCHEMA = "q151-exact-git-historical-complete-outputs-v1"
POINTER_SCHEMA = "q151-exact-git-historical-complete-output-pointer-v1"
EXPECTED_FILES = 72
EXPECTED_BYTES = 1217301
ALLOWED_DIRECTORIES = (
    "results/runs/47054153314/extension-1-H150-K25-h010-h060-first-reception/output/results",
    "results/runs/47077499725/extension-1-fold-source-a30-K21-actual-native-G3-G5/output/originals/native_h020_h080/h020",
    "results/runs/47077499725/extension-1-fold-source-a30-K21-actual-native-G3-G5/output/originals/native_h020_h080/h080",
    "results/runs/47078461543/extension-1-H010-alpha5-one-true-F5-plus-returned-originals/output/free_originals/free-all-D150-h060-K25",
    "results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output",
    "results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output",
    "results/runs/47213375578/extension-1-H060-actual-one-F5-to-fixed-canonical-material-F5-geometry/output",
    "results/runs/47283505948/extension-1-contact-H060-fixed-sync-and-compliant-free-sync-11-signed-source-fields/output",
    "results/runs/47350839421/extension-1-contact-H060-soft-free-out270-checked-phase-saved-G5-readback-spectrum/output",
    "results/runs/47398254849/extension-1-contact-H040-soft-sync-out115-continue-signed-G5-and-two-fingers/output",
    "results/runs/47428008708/extension-1-H080-full90-exterior-peak-location-on-two-solved-fields/output/H150",
    "results/runs/47452515898/extension-1-contact-H040-fixed-sync-return105-current-632-after-measured-Newton-budget/output",
    "results/runs/47457971285/extension-1-contact-H020-soft65-sync-mapped-current-Newton-from-139-budget/output",
    "results/runs/47458606490/extension-1-contact-H060-fixed-free-actual25-current-material-to-first-return/output",
    "results/runs/47468647546/extension-1-contact-H080-fixed-free-natural-A-phase633-kp256-out360-return0/output",
    "results/runs/47474448774/extension-1-contact-H040-fixed-sync-632-from-natural-A-to-first-complete-return/output",
    "results/runs/47474448774/extension-1-contact-H080-soft-free-from-natural-A-phase635-out360-return0/output",
    "results/runs/47474448774/extension-1-contact-H080-soft-sync-from-natural-A-phase634-out360-return0/output",
    "results/runs/47475712151/extension-1-contact-H020-fixed-sync-632-own-source-natural-A-full-first-return/output",
    "results/runs/47475712151/extension-1-contact-H040-fixed-free-natural-A-phase633-fine-pads-out360-return0/output",
    "results/runs/47476804447/extension-1-contact-H020-compliant-free-from-A-phase635-out360-return0/output",
    "results/runs/47476804447/extension-1-contact-H020-fixed-free-from-A-phase633-out360-return0/output",
    "results/runs/47476804447/extension-1-contact-H040-soft-sync-634-own-source-natural-A-full-first-return/output",
    "results/runs/47476804447/extension-1-contact-H080-fixed-sync-from-A-phase632-out360-return0/output",
    "results/runs/47480109520/extension-1-contact-H040-soft-free-natural-A-phase635-fine-pads-original-penalty-replay/output",
    "results/runs/47481123765/extension-1-H020-return155-actual-iteration3-mapped-current-source/output",
    "results/runs/47483578121/extension-1-contact-H060-fixed-sync632-from-real-i2-first-return144/output",
    "results/runs/47483578121/extension-1-contact-H060-soft-free635-from-real-i0-first-return144/output",
    "results/runs/47491015309/extension-1-contact-H060-fixed-free-actual30-through-first-return-with-current-G5-products/output",
    "results/runs/47496293428/extension-1-H080-return135-from-actual-return140-and-stopped33-with-own-zero-face/output/return_face_135",
    "results/runs/47496293428/extension-1-contact-H060-soft-sync-real15-low-material-search-typed-file-paths/output",
    "results/runs/47496293428/extension-1-contact-H080-fixed-free-real30-low-search-and-mapped-file-paths/output",
    "results/runs/47504220341/extension-1-contact-H020-fixed-sync-first-return-from-actual-2-chronological/output",
    "results/runs/47504220341/extension-1-contact-H080-soft-sync-actual35-original-36-and-own-outer-to-first-return/output",
    "results/runs/47506555501/extension-1-contact-H020-fixed-free-first-return-from-actual-3-chronological/output",
    "results/runs/47506555501/extension-1-contact-H020-soft-free-first-return-from-actual-3-chronological/output",
    "results/runs/47506555501/extension-1-contact-H080-fixed-sync-first-return-from-actual-5-chronological/output",
    "results/runs/47522775808/extension-1-contact-H060-soft-sync-real-i5-and-next-iterate-to-first-return/output",
    "results/runs/47522775808/extension-1-contact-H080-fixed-free-real-i8-and-next-iterate-to-first-return/output",
    "results/runs/47527596385/extension-1-contact-H020-soft-sync-real-i4-G5-material-carry-to-first-return/output",
    "results/runs/47529887235/extension-1-contact-H080-soft-sync-real-i12-from-measured-191-to-first-return/output",
    "results/runs/47530530083/extension-1-contact-H040-fixed-free-real-i8-from-measured-191-to-first-return/output",
    "results/runs/47601112973/extension-39-rules-refresh/output",
    "results/runs/47601112973/extension-40-rules-refresh/output",
    "results/runs/47601112973/extension-41-rules-refresh/output",
    "results/runs/47601112973/extension-42-rules-refresh/output",
    "results/runs/47614250459/extension-1-H020-30-same-source-fixed-curve-after-two-accepted-valley-neighbors/output",
    "results/runs/47712100813/extension-1-read-completed-302-303-contact-and-a60-original-numerical-documents/output/H040_soft_sync120_startup",
    "results/runs/47973766151/extension-1-read-H060-native-145-state-members-in-three-signed-paired-work-archives/output",
    "results/runs/48142297821/extension-1-H020-soft-free295-eight-steps-1386-tiles-and-new-group-minimum-work/output",
    "results/runs/48275867704/extension-1-H020-soft-free295-eleven-steps-original-summary-and-measured-total-secants/output",
    "results/runs/48304325804/extension-1-H080-return310-eleven-steps-13-tiles-preserved-M20-frame/output",
    "results/runs/48348392794/extension-1-H020-soft-free295-twelve-steps-and-1896-measured-total-secant-tiles/output",
    "results/runs/48350524652/extension-1-read-H080-sync657-full-W-and-saved-arrays-with-preserved-geometry/output",
    "results/runs/48364560291/extension-1-read-H080-return310-after-557-preserved-M20-frame-and-thirteen-tiles/output",
    "results/runs/48371563198/extension-1-H080-return310-twelve-steps-781-short-tiles-preserved-M20-frame/output",
    "results/runs/48379651504/extension-1-H060-plain-M28-original-shell-ordered-natural-reference/output/plain_M28_natural",
    "results/runs/48379651504/extension-1-H080-sync657-48-steps-positive32-paired-work-with-original-coupled-directions/output",
    "results/runs/48382204806/extension-1-H080-return310-twelve-steps-781-tiles-preserved-M20-frame-and-phase/output",
    "results/runs/48399218635/extension-1-H040-soft-free270-seven-steps-1824-tiles-recovered-M16-phase-frame/output",
    "results/runs/48399218635/extension-1-H080-return310-twelve-steps-781-tiles-preserved-M20-frame-and-phase/output",
    "results/runs/48409837361/extension-1-read-H020-free295-after-the-573-twelve-step-total-secant-continuation/output",
    "results/runs/48419879908/extension-1-H020-soft-free295-thirteen-steps-and-432-paired-material-tiles/output",
)
PATH_PATTERN = re.compile(
    r"results/runs/([1-9][0-9]*)/extension-[1-9][0-9]*-[A-Za-z0-9._-]+/"
    r"output/(?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+\.json"
)
EXCLUDED = (
    "/states/", "/reference_matrices/", "/captured_pad_weights/",
    "/natural_frame/", "/path_objects/", "/release_source/",
    "normalized_source_column_samples", "common_material_angles",
    "/W1_native_material_capture/",
)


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
        match = PATH_PATTERN.fullmatch(path)
        require(match is not None and int(match.group(1)) < 48444734063
                and path.rsplit("/", 1)[0] in ALLOWED_DIRECTORIES
                and not any(part in ("", ".", "..") for part in path.split("/"))
                and not any(word in path for word in EXCLUDED),
                "Out-of-scope complete-output path")
        require(path not in seen, "Duplicate complete-output path")
        seen.add(path)
        require(item.get("git_mode") == "100644"
                and item.get("record_type") == "historical_complete_output"
                and type(item.get("bytes")) is int and 2000 < item["bytes"] < 100000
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
