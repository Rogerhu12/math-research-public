#!/usr/bin/env python3
"""Restore the frozen d12/f225 or accepted q098 ready state from its immutable primary."""

import argparse
import gzip
import hashlib
import json
import os
import tempfile
from pathlib import Path
import subprocess


SNAPSHOT = "8ef38046e8b04adc6da1093c0730e1fc8747c2c9"
NOTES = "topics/visible-flex-larger-amplitude/notes/"
F225 = NOTES + "2026-11-12-closure-newg-strong-m20-frozen-d12-f225-"
RECOVERIES = {
    F225 + "ready.json": (F225 + "response.json.gz", ("ready",)),
    NOTES + "2026-11-13-strong-q098-accepted-ready-extracted.json": (
        NOTES + "2026-11-13-strong-q098-m28-newjac-actual-r1.json.gz",
        ("actual_tail", "ready"),
    ),
}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def check(data, size, sha256, blob):
    actual = (len(data), hashlib.sha256(data).hexdigest(),
              hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest())
    if actual != (size, sha256, blob):
        raise ValueError(f"Failed byte identity check: {actual}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--verify-only", action="store_true")
    mode.add_argument("--dest", type=Path, help="Root under which to restore the original relative path")
    parser.add_argument("--check-current", action="store_true", help="Check the pre-retirement HEAD tree as well")
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    if manifest["format"] != "larger-ready-extraction-recovery-v1" or manifest["snapshot"] != SNAPSHOT:
        raise ValueError("Expected the immutable ready-state recovery manifest")
    row, = manifest["rows"]
    primary_path, member_path = RECOVERIES[row["path"]]
    if row["primary"] != primary_path:
        raise ValueError("Unexpected source or target path")
    source = git(args.repo, "show", SNAPSHOT + ":" + row["primary"])
    check(source, row["primary_bytes"], row["primary_sha256"], row["primary_git_blob"])
    primary = json.loads(gzip.decompress(source))
    state = primary
    for name in member_path:
        state = state[name]
    output = (json.dumps(state, indent=2) + "\n").encode("utf-8")
    check(output, row["bytes"], row["sha256"], row["sha"])
    expected = f'{row["mode"]} blob {row["sha"]}\t{row["path"]}\n'.encode()
    if git(args.repo, "ls-tree", SNAPSHOT, "--", row["path"]) != expected:
        raise ValueError("Original snapshot target identity changed")
    if args.check_current and git(args.repo, "ls-tree", "HEAD", "--", row["path"]) != expected:
        raise ValueError("Current pre-retirement target identity differs")
    if args.dest is not None:
        target = args.dest / row["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=target.parent) as stream:
            stream.write(output)
            stream.flush()
            try:
                os.link(stream.name, target)
            except FileExistsError:
                if target.read_bytes() != output:
                    raise ValueError(f"Refusing to replace distinct contents at {target}")
    print("VERIFIED", row["path"], len(output), row["sha"], row["sha256"])


if __name__ == "__main__":
    main()
