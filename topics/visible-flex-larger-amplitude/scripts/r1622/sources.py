"""Restore each frozen source using the published common material and verify its Git identity."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
MAP = json.loads((HERE / "physical_sources.json").read_text())
def oid(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def restore(name):
    if name == "empty":
        return b""
    if name == "r1604:physical_normal.py":
        return (HERE.parent / "r1604" / "physical_normal.py").read_bytes()
    if name.startswith("r1614:"):
        with tempfile.TemporaryDirectory() as work:
            out = Path(work) / "material.py"
            subprocess.run([sys.executable, str(HERE.parent / "r1614" / "sources.py"),
                            name.split(":", 1)[1], "--emit", str(out)], check=True,
                           stdout=subprocess.DEVNULL)
            return out.read_bytes()
    word = MAP[name]
    lines = restore(word["base"]).decode().splitlines(keepends=True)
    for start, count, inserted in reversed(word["edits"]):
        lines[start:start + count] = inserted.splitlines(keepends=True)
    data = "".join(lines).encode()
    if len(data) != word["bytes"] or oid(data) != word["sha"]:
        raise ValueError(f"source identity mismatch for {name}")
    return data

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?", choices=MAP)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--emit", type=Path)
    args = parser.parse_args()
    if args.verify:
        for name in MAP:
            print(name, oid(restore(name)))
        return
    if not args.name:
        parser.error("select a source name or --verify")
    data = restore(args.name)
    if args.emit:
        args.emit.write_bytes(data)
        return
    exec(compile(data, args.name + ".py", "exec"), {"__name__": "__main__"})

if __name__ == "__main__":
    main()
