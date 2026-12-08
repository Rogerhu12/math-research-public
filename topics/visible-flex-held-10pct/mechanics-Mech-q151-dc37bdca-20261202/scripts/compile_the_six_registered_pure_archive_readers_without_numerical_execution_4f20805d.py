"""Compile the fixed pure archive readers without running any shell calculation."""
import argparse
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]


def signed(path, expected):
    if path.is_symlink() or not path.is_file():
        raise ValueError("Different source file mode: " + str(path))
    raw = path.read_bytes()
    if len(raw) >= 100000 or hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("Different bounded source: " + str(path))
    return raw


def run(args):
    plan = json.loads(signed(args.plan, args.plan_sha256))
    if plan["scope"] != "Compile source only; do not import or execute any physical or readback module":
        raise ValueError("Different source-only verification scope")
    seen = set()
    records = []
    for row in plan["readers"]:
        name = row["path"]
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts or relative.parts[0] != "scripts" or relative.suffix != ".py" or name in seen:
            raise ValueError("Unknown or duplicate source path")
        seen.add(name)
        path = BASE / relative
        raw = signed(path, row["sha256"])
        if len(raw) != row["bytes"]:
            raise ValueError("Different source byte count")
        compile(raw, str(path), "exec", dont_inherit=True)
        records.append(dict(path=name, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(), compiled=True))
    if len(records) != 6:
        raise ValueError("Different registered reader count")
    result = dict(scope=plan["scope"], source_compilation=records,
                  physical_archives_read=0, numerical_integrations=0, equilibrium_solves=0,
                  limit="Compilation verifies Python syntax. Actual archive execution and numerical source checks remain with each reader.")
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "pure_archive_reader_source_compilation.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--plan", type=Path, required=True)
    cli.add_argument("--plan-sha256", required=True)
    cli.add_argument("--out", type=Path, required=True)
    run(cli.parse_args())
