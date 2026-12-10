"""Emit or verify the three original full-sphere Green producers."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORDS = json.loads((ROOT / "sources.json").read_text())


def restore(name):
    if name == "empty":
        return b""
    word = WORDS[name]
    lines = restore(word["base"]).decode().splitlines(keepends=True)
    for start, count, inserted in reversed(word["edits"]):
        lines[start:start + count] = inserted.splitlines(keepends=True)
    data = "".join(lines).encode()
    header = b"blob " + str(len(data)).encode() + b"\0"
    if len(data) != word["bytes"] or hashlib.sha1(header + data).hexdigest() != word["sha"]:
        raise ValueError("Source mismatch for " + name)
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?", choices=WORDS)
    parser.add_argument("--emit", type=Path)
    args = parser.parse_args()
    if args.name and args.emit:
        args.emit.write_bytes(restore(args.name))
    elif not args.name and args.emit is None:
        for key in WORDS:
            print(key, len(restore(key)), WORDS[key]["sha"])
    else:
        parser.error("Give both a source name and --emit, or neither to verify all sources.")
