"""Recheck the actual physical frontier receipt and continue only the still-unpaid geometric cells."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("torus_outputs", HERE / "3f95_short_toroidal_stage_outputs.py")
outputs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(outputs)


def signal(stage, **kw):
    print(json.dumps(dict(stage=stage, **kw), separators=(",", ":")), flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ("manifest", "fitted96", "position", "prior", "out"):
        ap.add_argument("--" + k, type=Path, required=True)
    ap.add_argument("--expected-receipt", help="Optionally require a previously reported original final.json SHA-256")
    ap.add_argument("--levels", type=int, default=3)
    ap.add_argument("--angular", type=int, default=32768)
    ap.add_argument("--heap-mb", type=int, default=2200)
    args = ap.parse_args()
    if not 1 <= args.levels <= 6 or not 512 <= args.angular <= 32768 or args.angular & (args.angular-1):
        ap.error("Use 1..6 new levels and a supported power-of-two angular resolution")
    old = outputs.cover(args.prior)
    if args.expected_receipt and args.expected_receipt != old["receipt"]:
        raise ValueError(("The original physical frontier has a different receipt", old["receipt"]))
    original = outputs.read(args.prior / "identity.json")
    if original["mode"] not in ("geometry", "both"):
        raise ValueError("The source has no certified geometric leaves")
    if args.angular < old["angular"]:
        raise ValueError("The requested angular resolution is below the actual predecessor")
    signal("exact_original_geometric_frontier", **old)
    args.out.mkdir(parents=True, exist_ok=True)
    if (args.out / "final.json").exists():
        previous_output = outputs.read(args.out / "identity.json")
        retained = outputs.cover(args.out)
        if (previous_output.get("prior_geometry_sha256") != old["receipt"]
                or retained["field"] != old["field"] or retained["packet"] != old["packet"]
                or previous_output["angles"] != args.angular):
            raise ValueError("Output directory already belongs to a different physical continuation")
        signal("existing_complete_or_remaining_geometric_frontier", **retained)
        sys.exit(0 if retained["whole"] else 1)
    cmd = ["node", f"--max-old-space-size={args.heap_mb}", str(HERE / "3f95_short_toroidal_composite_directed.cjs"),
           str(args.manifest), str(args.fitted96), str(args.position), str(args.out), "geometry", str(args.levels),
           str(2*old["finest"]), str(args.angular), str(original["goal"]), str(args.angular),
           str(args.prior), old["receipt"]]
    p = subprocess.run(cmd)
    if not (args.out / "final.json").is_file():
        raise RuntimeError(("No genuine continued geometry coverage receipt was produced", p.returncode))
    new = outputs.cover(args.out)
    if (p.returncode != (0 if new["whole"] else 1) or new["field"] != old["field"]
            or new["coefficient"] != old["coefficient"] or new["target"] != old["target"]
            or new["full_gram_upper"] != old["full_gram_upper"]):
        raise ValueError("The resumed physical geometry did not retain its original source and metric result")
    signal("actual_complete_or_remaining_geometric_frontier", **new)
    sys.exit(p.returncode)


if __name__ == "__main__":
    main()
