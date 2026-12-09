"""Restore exact historical H040 semantic JSON records before their readers run."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess

TASK = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
BASE = Path(__file__).resolve().parents[1]
REGISTRY = "parameters/H040_return105_506_semantic_record_locations_4f20805d.json"
REGISTRY_BYTES = 1913
REGISTRY_SHA256 = "5ac7a1a86b7c0a8d9827b2bd1d71c302ac002eb4cb9cffb293687c7ffb3e27c2"
SOURCE = "f708e115827bd8e02d0251d6c800a0173e2337c0"
DIRECTORY = "results/runs/48169623466/extension-1-read-H040-return105-after-the-490-quality-continuation/output"
ACTUAL = "results/runs/48169623466/extension-1-read-H040-return105-after-the-490-quality-continuation/output/actual_H040_fixed_sync_return105_current_field_and_measured_search.json"
ACTUAL_IDENTITY = (81275, "f628d669b1bec89a65defadbba2ddf3190d4fab80ac9712f6869b2f281d00522", "2428e827d87d934862c3c1c756eba2983787492d")

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def identity(body):
    return (len(body), sha256(body).hexdigest(),
            sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest())

def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)

def ordinary(path):
    require(path.is_file() and not path.is_symlink(), "Missing or nonregular original/location: " + str(path))
    mode = path.stat().st_mode
    require(stat.S_ISREG(mode) and not mode & 0o111 and path.stat().st_size < 100000,
            "Different mode or oversized original/location: " + str(path))
    return path.read_bytes()

def run(args=None):
    if args is None:
        args = argparse.Namespace(only=None, verify_only=False)
    raw = ordinary(BASE / REGISTRY)
    require(len(raw) == REGISTRY_BYTES and sha256(raw).hexdigest() == REGISTRY_SHA256,
            "Different signed semantic-page location table")
    table = json.loads(raw)
    require(table["schema"] == "q151-exact-git-H040-return105-semantic-record-locations-v1"
            and table["task"] == TASK and table["source"] == SOURCE
            and table["actual"] == [ACTUAL, *ACTUAL_IDENTITY],
            "Different immutable semantic-page source")
    root = Path(git(BASE, "rev-parse", "--show-toplevel").decode().strip()).resolve()
    require(BASE.relative_to(root).as_posix() == TASK, "Different engineering task directory")
    folder = BASE
    for part in PurePosixPath(DIRECTORY).parts:
        folder = folder / part
        require(folder.is_dir() and not folder.is_symlink(), "Different semantic-page parent")
    actual_bytes = ordinary(BASE / ACTUAL)
    require(identity(actual_bytes) == ACTUAL_IDENTITY, "Different original signed readback")
    actual = json.loads(actual_bytes)
    records = (actual["actual_quality_producer"]["source"],
               actual["floating_point_source_audit"]["in_archive_evidence"],
               actual["floating_point_source_audit"]["audit"])
    original_pages = [(item["file"], item["bytes"], item["sha256"]) for item in records]
    require(len(original_pages) == 3 and len({row[0] for row in original_pages}) == 3,
            "Different original readback page inventory")
    registered = {DIRECTORY + "/" + name: (size, digest) for name, size, digest in original_pages}
    entries = {}
    for row in table["entries"]:
        require(len(row) == 7, "Different semantic-page location record")
        name, size, digest, blob, psize, pdigest, pblob = row
        path = PurePosixPath(name)
        require(path.parent.as_posix() == DIRECTORY and not path.is_absolute()
                and path.as_posix() == name and ".." not in path.parts
                and name in registered and registered[name] == (size, digest)
                and name not in entries and all(type(v) is int and 0 < v < 100000 for v in (size, psize))
                and all(re.fullmatch("[0-9a-f]{64}", v) for v in (digest, pdigest))
                and all(re.fullmatch("[0-9a-f]{40}", v) for v in (blob, pblob)),
                "Invalid, repeated or unsigned semantic page")
        entries[name] = row
    require(set(entries) == set(registered), "Incomplete original semantic-page table")
    chosen = list(entries) if not args.only else args.only
    require(len(chosen) == len(set(chosen)) and all(name in entries for name in chosen),
            "Unknown or repeated requested semantic page")
    paths = [TASK + "/" + name for name in chosen]
    before_index = git(root, "ls-files", "--stage", "--", *paths)
    pending = []
    originals = 0
    for name in chosen:
        row = entries[name]
        found = identity(ordinary(BASE / name))
        if found == tuple(row[1:4]):
            originals += 1
        else:
            require(found == tuple(row[4:7]), "Local content differs from both exact original and location: " + name)
            pending.append(name)
    if args.verify_only or not pending:
        print(json.dumps(dict(verified_originals=originals, verified_locations=len(pending),
                              restored_semantic_pages=0, numerical_recomputations=0)))
        return
    probe = subprocess.run(["git", "cat-file", "-e", SOURCE + "^{commit}"], cwd=root,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if probe.returncode:
        git(root, "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", SOURCE)
    pending_paths = [TASK + "/" + name for name in pending]
    for name, path in zip(pending, pending_paths, strict=True):
        oid = git(root, "rev-parse", SOURCE + ":" + path).decode().strip()
        require(oid == entries[name][3], "Different immutable-source page identity: " + name)
        require(identity(ordinary(BASE / name)) == tuple(entries[name][4:7]),
                "Location changed before exact restoration: " + name)
    git(root, "restore", "--source=" + SOURCE, "--worktree", "--", *pending_paths)
    for name in pending:
        require(identity(ordinary(BASE / name)) == tuple(entries[name][1:4]),
                "Restoration did not produce the exact original: " + name)
    require(git(root, "ls-files", "--stage", "--", *paths) == before_index,
            "Semantic-page restoration changed the index")
    print(json.dumps(dict(source=SOURCE, signed_readback=ACTUAL, verified_originals=originals,
                          restored_semantic_pages=len(pending), index_unchanged=True,
                          numerical_recomputations=0)))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", action="append", help="One registered task-relative page; repeat as needed.")
    parser.add_argument("--verify-only", action="store_true")
    run(parser.parse_args())
