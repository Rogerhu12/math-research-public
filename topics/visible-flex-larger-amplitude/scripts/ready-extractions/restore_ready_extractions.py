#!/usr/bin/env python3
"""Restore four derived ready JSON files by historical extraction, without a solver.

Example:
  python restore_ready_extractions.py --repo /path/to/partial-clone \
    --manifest ready-extraction-manifest.json --dest /path/to/scratch-output

Before ordinary deletion, use --verify-only --check-current instead of --dest.
Only object identities and byte counts are printed. Large payloads remain native.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import tempfile


def git(repo: Path, *args: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo), *args], check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    return result.stdout


def relative_path(value: str) -> str:
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise ValueError("Unsafe manifest path")
    return path.as_posix()


def identity(data: bytes) -> dict:
    return {
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(data)).encode("ascii") + b"\0" + data
        ).hexdigest(),
    }


def check(data: bytes, size: int, sha256: str, git_blob: str, label: str) -> dict:
    actual = identity(data)
    expected = {"bytes": size, "sha256": sha256, "git_blob": git_blob}
    if actual != expected:
        raise ValueError("Byte identity mismatch for " + label)
    return actual


def historical_blob(repo: Path, snapshot: str, path: str) -> bytes:
    return git(repo, "show", "--no-ext-diff", "--no-textconv",
               snapshot + ":" + relative_path(path))


def check_tree_entry(repo: Path, revision: str, row: dict) -> None:
    path = relative_path(row["path"])
    lines = git(repo, "ls-tree", revision, "--", path).decode("utf-8").splitlines()
    if len(lines) != 1:
        raise ValueError("Missing or ambiguous target tree entry: " + path)
    metadata, actual_path = lines[0].split("\t", 1)
    mode, kind, blob = metadata.split()
    if (mode, kind, blob, actual_path) != (row["mode"], "blob", row["sha"], path):
        raise ValueError("Target tree identity changed: " + path)


def recover(repo: Path, manifest: dict, check_current: bool) -> tuple[list, dict]:
    if manifest["format"] != "larger-ready-extraction-recovery-v1":
        raise ValueError("Unsupported recovery format")
    snapshot = manifest["snapshot"]
    if len(snapshot) != 40 or any(c not in "0123456789abcdef" for c in snapshot):
        raise ValueError("An immutable SHA-1 commit is required")
    if len(manifest["rows"]) != 4:
        raise ValueError("This recovery covers exactly four audited outputs")
    if manifest["serializer"] != {
        "module": "json", "member": ["actual_tail", "ready"], "indent": 2,
        "allow_nan": False, "ensure_ascii": True, "encoding": "utf-8",
        "trailing_newline": True,
    }:
        raise ValueError("Serializer parameters changed")

    producer = manifest["producer"]
    producer_bytes = historical_blob(repo, snapshot, producer["path"])
    producer_receipt = check(
        producer_bytes, producer["bytes"], producer["sha256"],
        producer["sha"], "historical original producer",
    )
    # The producer is verified as an immutable source, never imported or executed.
    recovered = []
    for row in manifest["rows"]:
        path = relative_path(row["path"])
        if not path.startswith(manifest["root"] + "/"):
            raise ValueError("Target lies outside the audited topic")
        check_tree_entry(repo, snapshot, row)
        packed = historical_blob(repo, snapshot, row["primary"])
        primary_receipt = check(
            packed, row["primary_bytes"], row["primary_sha256"],
            row["primary_git_blob"], row["primary"],
        )
        primary = json.loads(gzip.decompress(packed))
        # Exact original extraction expression; no scientific computation.
        data = (json.dumps(primary["actual_tail"]["ready"],
                           indent=2, allow_nan=False) + "\n").encode()
        output_receipt = check(
            data, row["bytes"], row["sha256"], row["sha"], path
        )
        if check_current:
            check_tree_entry(repo, "HEAD", row)
            current = (repo / path).read_bytes()
            check(current, row["bytes"], row["sha256"], row["sha"],
                  "current working tree " + path)
        recovered.append((row, data, {
            "path": path, "primary": primary_receipt,
            "restored": output_receipt,
            "current_verified": check_current,
        }))
    total = sum(len(data) for _, data, _ in recovered)
    if total != manifest["gross_deleted_bytes"] or total != 579773:
        raise ValueError("Audited total byte count changed")
    return recovered, producer_receipt


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--dest", type=Path)
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--check-current", action="store_true")
    args = parser.parse_args()
    if args.verify_only == (args.dest is not None):
        parser.error("Choose exactly one of --verify-only or --dest")
    repo = args.repo.resolve(strict=True)
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    recovered, producer_receipt = recover(repo, manifest, args.check_current)

    if args.dest is not None:
        destination = args.dest.resolve()
        plans = []
        # Validate all destinations before writing any output.
        for row, data, receipt in recovered:
            target = (destination / relative_path(row["path"])).resolve()
            if not target.is_relative_to(destination):
                raise ValueError("Destination resolves outside output root")
            if target.exists() and target.read_bytes() != data:
                raise ValueError("Refusing to replace different existing file: " +
                                 str(target))
            plans.append((target, data))
        for target, data in plans:
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                continue
            temporary = None
            try:
                with tempfile.NamedTemporaryFile(
                    dir=target.parent, prefix=".ready-restore-", delete=False
                ) as handle:
                    temporary = Path(handle.name)
                    handle.write(data)
                    handle.flush()
                    os.fsync(handle.fileno())
                os.chmod(temporary, 0o644)
                os.replace(temporary, target)
            finally:
                if temporary is not None and temporary.exists():
                    temporary.unlink()
    print(json.dumps({
        "operation": "verify-only" if args.verify_only else "restore",
        "snapshot": manifest["snapshot"],
        "producer_verified": producer_receipt,
        "science_executed": False,
        "files": [receipt for _, _, receipt in recovered],
        "total_bytes": sum(len(data) for _, data, _ in recovered),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
