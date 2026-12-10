"""Verify the retained originals and restore exact duplicate paths from the manifest."""
import argparse
import hashlib
import json
from pathlib import Path


def check_bytes(data, entry, path):
    size = len(data)
    blob = hashlib.sha1(b"blob " + str(size).encode() + b"\0" + data).hexdigest()
    if (
        size != entry["bytes"]
        or blob != entry["git_blob"]
        or hashlib.sha256(data).hexdigest() != entry["sha256"]
    ):
        raise ValueError(f"Unexpected bytes at {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", type=Path, help="root directory of the topic")
    parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name("duplicate-byte-map.json"))
    parser.add_argument("--write", action="store_true", help="materialize missing exact duplicate paths")
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text())
    if manifest["version"] != 1:
        raise ValueError("Unknown manifest version")
    root = args.topic.resolve(strict=True)
    def target(name):
        p = root / name
        if p.is_symlink() or not p.resolve().is_relative_to(root):
            raise ValueError(f"Invalid duplicate path {name}")
        return p
    copied = present = missing = total = 0
    for group in manifest["groups"]:
        original = target(group["canonical"])
        data = original.read_bytes()
        check_bytes(data, group, original)
        for name in group["copies"]:
            path = target(name)
            total += len(data)
            if path.exists():
                check_bytes(path.read_bytes(), group, path)
                present += 1
            elif args.write:
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("xb") as fp:
                    fp.write(data)
                copied += 1
            else:
                missing += 1
    print(f"{len(manifest['groups'])} retained originals, {present} present copies, "
          f"{copied} restored, {missing} available to restore, {total} duplicate bytes")


if __name__ == "__main__":
    main()
