"""Restore the exact registered historical intermediate receipt bodies.

The registry is a closed list of independently inventoried older intermediate receipts.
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
SOURCE = "3a8b6053b03f31328b2a734e543de767992d4cfd"
REGISTRY = "results/source_receipts/historical_intermediate_receipts_capacity_4f20805d.json"
REGISTRY_SHA256 = "35759125069a25538fec8c0a89137866a28ab8318413f0d54bf0884dfe7d2257"
REGISTRY_BYTES = 16192
REGISTRY_BLOB = "78b3722e41ddb7d2905a6b7ba8beeb2ae8a8a160"
HELPER = "scripts/restore_historical_intermediate_receipts_from_fixed_git_4f20805d.py"
SCHEMA = "q151-original-intermediate-receipts-v1"
POINTER_SCHEMA = "q151-original-intermediate-receipt-pointer-v1"
EXPECTED_FILES = 32
EXPECTED_BYTES = 1107596
PATH_PATTERN = re.compile(
    r"results/source_receipts/(?:H010|a(?:30|45|60|90))_[A-Za-z0-9_.-]+_4f20805d\.json"
)
EXCLUDED = ("H020", "H040", "H060", "H080", "H150", "D150")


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
    }, "Different intermediate-receipt registry bytes")
    checked_utf8(raw, REGISTRY)
    document = json.loads(raw)
    require(document.get("schema") == SCHEMA and document.get("owner_session") == OWNER
            and document.get("source_commit") == SOURCE
            and document.get("original_bytes") == EXPECTED_BYTES,
            "Different intermediate-receipt registry scope")
    items = document.get("files")
    require(isinstance(items, list) and len(items) == EXPECTED_FILES,
            "Different intermediate-receipt registry length")
    seen = set()
    for item in items:
        require(isinstance(item, dict), "Invalid intermediate-receipt registry row")
        path = item.get("path")
        require(isinstance(path, str), "Invalid intermediate-receipt path type")
        match = PATH_PATTERN.fullmatch(path)
        require(match is not None
                and not any(part in ("", ".", "..") for part in path.split("/"))
                and not any(word in path for word in EXCLUDED),
                "Out-of-scope intermediate-receipt path")
        require(path not in seen, "Duplicate intermediate-receipt path")
        seen.add(path)
        require(item.get("git_mode") == "100644"
                and item.get("record_type") == "historical_intermediate_receipt"
                and type(item.get("bytes")) is int and 10000 < item["bytes"] < 100000
                and isinstance(item.get("sha256"), str)
                and re.fullmatch(r"[0-9a-f]{64}", item["sha256"]) is not None
                and isinstance(item.get("git_blob"), str)
                and re.fullmatch(r"[0-9a-f]{40}", item["git_blob"]) is not None,
                "Invalid intermediate-receipt identity")
        require(identity(pointer_bytes(item)) == item.get("pointer"),
                "Different deterministic intermediate-receipt pointer")
    require(sum(item["bytes"] for item in items) == EXPECTED_BYTES,
            "Different intermediate-receipt original-byte total")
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
    raise ValueError("Unexpected bytes at registered intermediate-receipt path: " + item["path"])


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
            raise RuntimeError("Could not fetch the fixed intermediate-receipt donor") from last
    require(git(root, "cat-file", "-t", SOURCE).strip() == b"commit",
            "Fixed intermediate-receipt donor is not a commit")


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
    require(observed == expected, "Different immutable intermediate-receipt source tree")


def retrieve_originals(root, items):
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
            raise RuntimeError("Could not read a registered intermediate receipt") from last
        require(identity(raw) == original_identity(item),
                "Different intermediate receipt at immutable source: " + item["path"])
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
        "schema": "q151-original-intermediate-receipts-restore-v1",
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
                        "Short intermediate-receipt staging write")
                stream.flush()
                os.fsync(stream.fileno())
            require(identity(temporary.read_bytes()) == original_identity(item),
                    "Different staged intermediate receipt")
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
                "Intermediate-receipt restoration left a pointer")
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
