"""Verify the seven retained byte sources and restore archived aliases in a scratch tree."""
import argparse
import hashlib
import json
import os
import stat
from pathlib import Path, PurePosixPath


def local_path(root, name):
    rel = PurePosixPath(name)
    if rel.is_absolute() or not rel.parts or rel.as_posix() != name or ".." in rel.parts:
        raise ValueError(f"Invalid relative archive path {name!r}")
    path = root.joinpath(*rel.parts)
    if path.resolve() != path:
        raise ValueError(f"Symlink in restore path {path}")
    return path


def verify(path, group):
    status = path.stat()
    if not stat.S_ISREG(status.st_mode) or status.st_mode & 0o111 or status.st_size != group["n"]:
        raise ValueError(f"Wrong type, mode, or byte count for {path}")
    data = path.read_bytes()
    header = f"blob {len(data)}".encode() + bytes(1)
    if (hashlib.sha1(header + data).hexdigest() != group["git"]
            or hashlib.sha256(data).hexdigest() != group["raw256"]):
        raise ValueError(f"Hash mismatch at {path}")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("topic", type=Path, help="topic directory containing the seven canonical files")
    parser.add_argument("--check-all-originals", action="store_true")
    parser.add_argument("--restore-into", type=Path, help="separate scratch topic directory")
    args = parser.parse_args()
    spec = json.loads(args.manifest.read_text(encoding="utf-8"))
    root = args.topic.resolve()
    out = args.restore_into.resolve() if args.restore_into else None
    if out == root or (out and (root in out.parents or out in root.parents)):
        raise ValueError("Use a separate scratch tree for restoration")
    seen = set()
    aliases = total = 0
    for group in spec["groups"]:
        data = verify(local_path(root, group["canonical"]), group)
        names = [group["canonical"], *group["duplicates"]]
        for name in names:
            if name in seen:
                raise ValueError(f"Repeated archive path {name}")
            seen.add(name)
            if args.check_all_originals:
                verify(local_path(root, name), group)
            if out:
                dest = local_path(out, name)
                dest.parent.mkdir(parents=True, exist_ok=True)
                if not dest.exists():
                    with dest.open("xb") as stream:
                        stream.write(data)
                    os.chmod(dest, 0o644)
                verify(dest, group)
        aliases += len(group["duplicates"])
        total += len(group["duplicates"]) * len(data)
    if (len(spec["groups"]), aliases, total) != (7, 73, 192650):
        raise ValueError("Manifest totals do not match the archived cohort")
    print(f"Verified {len(seen)} archive paths from seven byte sources, {aliases} aliases, {total} duplicate bytes")


if __name__ == "__main__":
    main()
