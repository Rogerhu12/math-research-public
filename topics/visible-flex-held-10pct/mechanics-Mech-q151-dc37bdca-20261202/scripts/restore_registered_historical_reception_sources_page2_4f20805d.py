"""Restore the exact registered historical reception sources; no program is executed."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess

TASK = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
BASE = Path(__file__).resolve().parents[1]
REGISTRY = "parameters/registered_historical_reception_source_locations_page2_4f20805d.json"
REGISTRY_BYTES = 51457
REGISTRY_SHA256 = "9f6ebd802e2f3842dd8ffc6aa720bab462e6074d7c1226a4cfc3c3441d067906"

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
    table_path = BASE / REGISTRY
    raw = ordinary(table_path)
    require(len(raw) == REGISTRY_BYTES and sha256(raw).hexdigest() == REGISTRY_SHA256,
            "Different signed completed-reception location table")
    table = json.loads(raw)
    require(table["schema"] == "q151-immutable-historical-reception-source-locations-v1"
            and table["task"] == TASK and re.fullmatch("[0-9a-f]{40}", table["source"]),
            "Different immutable source declaration")
    root = Path(git(BASE, "rev-parse", "--show-toplevel").decode().strip()).resolve()
    require(BASE.relative_to(root).as_posix() == TASK, "Different engineering task directory")
    require((BASE / "scripts").is_dir() and not (BASE / "scripts").is_symlink(),
            "Different receiving-program parent")
    entries = {}
    for row in table["entries"]:
        require(len(row) == 7, "Different location record")
        name, size, digest, blob, psize, pdigest, pblob = row
        parts = PurePosixPath(name).parts
        require(len(parts) == 2 and parts[0] == "scripts"
                and re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*\.(?:mjs|py)", parts[1])
                and name not in entries and all(type(v) is int and 0 < v < 100000 for v in (size, psize))
                and all(re.fullmatch("[0-9a-f]{64}", v) for v in (digest, pdigest))
                and all(re.fullmatch("[0-9a-f]{40}", v) for v in (blob, pblob)),
                "Invalid or repeated completed-reception path")
        entries[name] = row
    chosen = list(entries) if not args.only else args.only
    require(len(chosen) == len(set(chosen)) and all(name in entries for name in chosen),
            "Unknown or repeated requested original")
    pending = []
    originals = 0
    for name in chosen:
        row = entries[name]
        actual = identity(ordinary(BASE / name))
        if actual == tuple(row[1:4]):
            originals += 1
        else:
            require(actual == tuple(row[4:7]), "Local content differs from both exact original and location: " + name)
            pending.append(name)
    if args.verify_only or not pending:
        print(json.dumps(dict(verified_originals=originals, verified_locations=len(pending),
                              restored_programs=0, numerical_recomputations=0, executed_receivers=0)))
        return
    source = table["source"]
    probe = subprocess.run(["git", "cat-file", "-e", source + "^{commit}"], cwd=root,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if probe.returncode:
        git(root, "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", source)
    paths = [TASK + "/" + name for name in pending]
    for name, path in zip(pending, paths, strict=True):
        oid = git(root, "rev-parse", source + ":" + path).decode().strip()
        require(oid == entries[name][3], "Different immutable-source path identity: " + name)
        require(identity(ordinary(BASE / name)) == tuple(entries[name][4:7]),
                "Location changed before exact restoration: " + name)
    git(root, "restore", "--source=" + source, "--worktree", "--", *paths)
    for name in pending:
        require(identity(ordinary(BASE / name)) == tuple(entries[name][1:4]),
                "Restoration did not produce the exact original: " + name)
    print(json.dumps(dict(source=source, verified_originals=originals,
                          restored_programs=len(pending), numerical_recomputations=0, executed_receivers=0)))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", action="append", help="One registered task-relative script path; repeat as needed.")
    parser.add_argument("--verify-only", action="store_true")
    run(parser.parse_args())
