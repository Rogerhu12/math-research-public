"""Recover the two R1820 producer capsules from exact predecessor lines and new literals."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def object_id(raw):
    prefix = b"blob " + str(len(raw)).encode() + b"\0"
    return hashlib.sha1(prefix + raw).hexdigest()


def restore(raw, parent, recipe, output):
    if object_id(raw) != parent:
        raise ValueError("predecessor identity mismatch")
    code, = json.loads(raw).values()
    lines = code.splitlines(keepends=True)
    parts = [b if isinstance(b, str) else "".join(lines[b[0]:b[1]]) for b in recipe["blocks"]]
    result = json.dumps({recipe["name"]: "".join(parts)}, ensure_ascii=False, separators=(",", ":")).encode()
    if len(result) != recipe["bytes"] or object_id(result) != recipe["target"]:
        raise ValueError("original producer was not recovered")
    (output / (recipe["target"] + ".json")).write_bytes(result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output_directory", type=Path)
    output = parser.parse_args().output_directory
    output.mkdir(parents=True, exist_ok=True)
    here = Path(__file__).resolve().parent
    recipes = json.loads((here / "producer-line-edits.json").read_text())
    parent = "60fc0fd6137bcb5940cf03cd9b31a2f5eaef2bcb"
    with tempfile.TemporaryDirectory() as temp:
        subprocess.run([sys.executable, str(here.parent / "r1816" / "restore_waist_sources.py"), temp], check=True)
        restore((Path(temp) / (parent + ".json")).read_bytes(), parent, recipes[0], output)
    restore((here / "projected-determinants-source.json").read_bytes(), "33295be59c695d6cba01d4fb6d3e054cd713d5da", recipes[1], output)


if __name__ == "__main__":
    main()
