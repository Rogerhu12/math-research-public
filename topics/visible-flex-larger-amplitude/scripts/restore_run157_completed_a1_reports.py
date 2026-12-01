#!/usr/bin/env python3
"""Restore one complete historical Run157 A1 audit report; no scientific execution."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess

MANIFEST_SHA256 = "586f5f1d2a1253f6a6c1f8ace911d57b24fb0678dfa99f06159f2be273140bce"
SCHEMA = "completed-run157-a1-reproducible-scientific-output-retirement-v1"
PREFIX = "topics/visible-flex-larger-amplitude/notes/run157-original-reports-46591744290/scientific/audit/F"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--index", type=int, required=True)
    parser.add_argument("--variant", choices=("current", "original"), default="current")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.manifest.stat().st_size >= 100000:
        raise ValueError("Expected the complete small committed manifest")
    manifest_bytes = args.manifest.read_bytes()
    if sha256(manifest_bytes).hexdigest() != MANIFEST_SHA256:
        raise ValueError("Complete manifest identity differs")
    manifest = json.loads(manifest_bytes)
    if manifest["schema"] != SCHEMA or len(manifest["outputs"]) != 3:
        raise ValueError("Unexpected retirement scope")
    if not 0 <= args.index < len(manifest["outputs"]):
        raise ValueError("Output index outside the complete scope")
    item = manifest["outputs"][args.index]
    name = item["path"]
    if not name.startswith(PREFIX) or not name.endswith(".json"):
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
