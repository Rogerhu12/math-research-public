"""Restore the hash-pinned native sources used in the original q151 workflow."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

SCRIPTS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SCRIPTS))
from smallcut_prefix_sweep import restore_extra


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    files = [SCRIPTS / "prefix_recovery_manifest.json", SCRIPTS / "smallcut_manifest_patch.json",
             SCRIPTS / "nonlinear_tail/adaptive_coupled_seed_deliverable/sources_manifest.json"]
    rows = [r for path in files for r in json.loads(path.read_text())["files"]]
    for rev in sorted({r["revision"] for r in rows}):
        local = subprocess.run(["git", "-C", args.repo, "cat-file", "-e", rev + "^{commit}"],
                               stderr=subprocess.DEVNULL)
        if local.returncode:
            subprocess.run(["git", "-C", args.repo, "fetch", "--filter=blob:none", "--depth=1",
                            "--no-tags", "origin", rev], check=True)
    for path in files:
        restore_extra(args.repo, args.out, path)
    print(args.out.resolve() / "bundle/topics/visible-flexible-closed-surface")


if __name__ == "__main__":
    main()
