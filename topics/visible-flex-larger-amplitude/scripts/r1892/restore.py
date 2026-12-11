"""Restore the three actual moving-rim Python producers from their original immutable workflow text."""
import argparse
import ast
import json
import subprocess
import textwrap
from pathlib import Path

WORKFLOW = ".github/workflows/larger-6b811939-osc-frozen-metric.yml"
COMMITS = {
    "original": "30e5bf8967c6dee8d7a7d992872d05d83dbae56d",
    "positive-transfer": "d1e16c9673f79afc9468743f55b639651a78b93b",
    "reciprocal": "35df481ef33226b82d35452764906cb05e8d16d9",
}

def workflow(repo, commit):
    target = commit + ":" + WORKFLOW
    exists = subprocess.run(["git", "-C", str(repo), "cat-file", "-e", target],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if exists.returncode:
        subprocess.run(["git", "-C", str(repo), "fetch", "--quiet", "--depth=1",
                        "--filter=blob:none", "origin", commit], check=True)
    return subprocess.check_output(["git", "-C", str(repo), "show", target]).decode("utf-8")

def literal(source):
    start = "          cat > mobile_rim_shoulders.py <<'PY_MOBILE'\n"
    stop = "\n          PY_MOBILE\n"
    if source.count(start) != 1:
        raise ValueError("expected one literal original producer")
    return textwrap.dedent(source.split(start)[1].split(stop)[0]) + "\n"

def patched(original, source):
    lines = [line.strip() for line in source.splitlines() if line.strip().startswith("patches=json.loads(")]
    if len(lines) != 1:
        raise ValueError("expected one producer difference table")
    expr = ast.parse(lines[0]).body[0].value
    if len(expr.args) != 1 or expr.keywords:
        raise ValueError("invalid difference table")
    changes = json.loads(ast.literal_eval(expr.args[0]))
    result = original
    for before, after in changes:
        if before not in result:
            raise ValueError("unmatched original source in difference table")
        result = result.replace(before, after)
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--repo", default=Path("."), type=Path)
    args = parser.parse_args()
    cache = {name: workflow(args.repo, commit) for name, commit in COMMITS.items()}
    first = literal(cache["original"])
    for name, yaml_text in cache.items():
        directory = args.output / name
        directory.mkdir(parents=True, exist_ok=True)
        source = first if name == "original" else patched(first, yaml_text)
        ast.parse(source)
        for path, value in ((directory/"producer.py", source), (directory/"workflow.yml", yaml_text)):
            if path.exists() and path.read_text() != value:
                raise ValueError("different file exists: " + str(path))
            path.write_text(value)
if __name__ == "__main__":
    main()
