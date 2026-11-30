"""Restore one archived unified comparison from the exact two original Git files."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def verify(data, expected):
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if (len(data), blob, hashlib.sha256(data).hexdigest()) != (
            expected["bytes"], expected["git_blob_sha"], expected["sha256"]):
        raise ValueError("historical whole-file identity differs")


def source(repo, spec):
    version = spec["commit"] + ":" + spec["path"]
    result = subprocess.run(["git", "-C", str(repo), "cat-file", "blob", version],
                            stdout=subprocess.PIPE, check=True)
    verify(result.stdout, spec)
    return result.stdout.decode("utf-8").splitlines(keepends=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("comparison", type=Path)
    parser.add_argument("--repo", default=".", type=Path)
    args = parser.parse_args()
    record = json.loads(args.comparison.read_bytes())
    old, new = record["before"], record["after"]
    patch = "".join(difflib.unified_diff(source(args.repo, old), source(args.repo, new),
                                         old["label"], new["label"], n=record["context_lines"])).encode()
    verify(patch, record["original_comparison"])
    sys.stdout.buffer.write(patch)


if __name__ == "__main__":
    main()
