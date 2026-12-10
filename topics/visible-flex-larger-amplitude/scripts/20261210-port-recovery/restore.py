#!/usr/bin/env python3
"""Restore the exact compact record of the completed 2026-11-12 13-port job."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def check(raw, identity):
    assert len(raw) == identity["bytes"]
    assert hashlib.sha256(raw).hexdigest() == identity["sha256"]
    if "gitblob" in identity:
        header = f"blob {len(raw)}\0".encode("ascii")
        assert hashlib.sha1(header + raw).hexdigest() == identity["gitblob"]


def compact_tokens(raw):
    result = bytearray()
    quoted = False
    escape = False
    for char in raw:
        if quoted:
            result.append(char)
            if escape:
                escape = False
            elif char == 92:
                escape = True
            elif char == 34:
                quoted = False
        elif char == 34:
            quoted = True
            result.append(char)
        elif char not in (9, 10, 13, 32):
            result.append(char)
    assert not quoted and not escape
    return bytes(result) + b"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--check-current", action="store_true")
    parser.add_argument("--dest", type=Path)
    args = parser.parse_args()
    if (args.dest is None) != args.verify_only:
        parser.error("choose exactly one of --dest or --verify-only")
    record = json.loads(args.manifest.read_text(encoding="utf-8"))
    assert record["format"] == "completed-port-norm-recovery-v1"
    topic = "topics/visible-flex-larger-amplitude/"
    path = record["path"]
    assert path.startswith(topic + "notes/") and ".." not in Path(path).parts
    old = record["snapshot"]
    primary = git(args.repo, "show", old + ":" + path)
    check(primary, record["archived_primary"])
    for source in record["source_run"]["producer_inputs"]:
        check(git(args.repo, "show", old + ":" + source["path"]), source)
    body = json.loads(primary)
    resources = record["source_run"]["fields"]
    assert body.pop("elapsed_seconds") == resources["elapsed_seconds"]
    assert body.pop("peak_RSS_KiB") == resources["peak_RSS_KiB"]
    mathematical = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
    assert hashlib.sha256(mathematical).hexdigest() == record["source_run"]["mathematical_payload_sha256"]
    body = compact_tokens(primary)
    check(body, record["current"])
    if args.check_current:
        assert git(args.repo, "show", "origin/main:" + path) == body
    if args.dest is not None:
        dest = args.dest.resolve()
        output = (dest / path).resolve()
        assert output.is_relative_to(dest)
        output.parent.mkdir(parents=True, exist_ok=True)
        if output.exists():
            assert output.read_bytes() == body
        else:
            with output.open("xb") as stream:
                stream.write(body)
    print("verified", path, len(body), record["current"]["sha256"])


if __name__ == "__main__":
    main()
