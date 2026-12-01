#!/usr/bin/env python3
"""Restore one whole historical Run84, Run94 or Run142 report; no scientific execution."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess

SCHEMA = "completed-run84-run94-run142-reproducible-report-retirement-v1"
MANIFESTS = {
    "e18d7fe1cc589aca4565444e425bae1766b97ea729cdb2179b05e6d1c67723c2": (
        84, 1, "topics/visible-flex-larger-amplitude/notes/run84-wide-periodic-lip-reach-"),
    "aef14fd7e57d90cb6d0b2675d393168e5c4a60d165596e39c42d536d332c4008": (
        94, 1, "topics/visible-flex-larger-amplitude/notes/run94-central-cylinder-free-disks-and-shoulders-"),
    "49dc9ff13c16547f25180d505caf243cbd6cd51356e2af43ad90e246e9c44831": (
        142, 3, "topics/visible-flex-larger-amplitude/notes/run142-thick-dwell-spatial-spheres-"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--index", type=int, required=True)
    parser.add_argument("--variant", choices=("current", "original"), default="original")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.manifest.stat().st_size >= 100000:
        raise ValueError("Expected the complete small committed manifest")
    manifest_bytes = args.manifest.read_bytes()
    digest = sha256(manifest_bytes).hexdigest()
    if digest not in MANIFESTS:
        raise ValueError("Complete manifest identity differs")
    run_number, count, prefix = MANIFESTS[digest]
    manifest = json.loads(manifest_bytes)
    if (manifest["schema"] != SCHEMA or manifest["run_number"] != run_number or
        len(manifest["outputs"]) != count):
        raise ValueError("Unexpected retirement scope")
    if not 0 <= args.index < len(manifest["outputs"]):
        raise ValueError("Output index outside the complete scope")
    item = manifest["outputs"][args.index]
    name = item["path"]
    if not name.startswith(prefix) or not name.endswith(".json"):
        raise ValueError("Output path outside the fixed original run")
    identity = item[args.variant]
    if not 0 < identity["bytes"] < 100000:
        raise ValueError("Expected an original complete small text file")
    repo = args.repo.resolve()
    output = args.output.resolve()
    if output.exists():
        raise ValueError("Recovery output must be a new file")

    def git(*argv):
        return subprocess.run(["git", "-C", str(repo), *argv],
                              check=True, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE).stdout

    reference = identity["commit"] + ":" + name
    oid = git("rev-parse", reference).decode("ascii").strip()
    if oid != identity["git_blob_sha"]:
        raise ValueError("Fixed historical path identity differs")
    size = int(git("cat-file", "-s", oid))
    if size != identity["bytes"] or size >= 100000:
        raise ValueError("Historical metadata size differs")
    raw = git("cat-file", "blob", oid)
    computed_git = sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
    if len(raw) != size or sha256(raw).hexdigest() != identity["sha256"] or computed_git != oid:
        raise ValueError("Complete historical bytes differ")
    with output.open("xb") as stream:
        stream.write(raw)
    print(json.dumps({"completed": True, "operation": "whole historical Git recovery",
                      "scientific_execution": False, "variant": args.variant,
                      "index": args.index, "path": name, "output": str(output),
                      "bytes": len(raw), "sha256": identity["sha256"], "git_blob_sha": oid},
                     separators=(",", ":")))


if __name__ == "__main__":
    main()
