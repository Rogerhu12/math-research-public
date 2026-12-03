#!/usr/bin/env python3
"""Bind the true meridian to one independent complete Cartesian trial."""
from pathlib import Path
from fractions import Fraction as F
import argparse
import gzip
import hashlib
import importlib.util
import json
import sys


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for part in iter(lambda: handle.read(1 << 20), b""):
            h.update(part)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trial", type=Path, required=True)
    ap.add_argument("--field", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--meridian-source", type=Path,
                    default=Path(__file__).with_name("certified_meridian_taylor.py"))
    ap.add_argument("--parameters", type=Path,
                    default=Path(__file__).parent / "parameters/keep-shoulder")
    ap.add_argument("--max-width", type=F, default=F(1, 512))
    args = ap.parse_args()
    with args.trial.open("rb") as f:
        assert f.readline() == b"HELD10-CARTESIAN-TRIAL-v1\n"
        trial = json.loads(f.readline())
        assert trial["components"] == 12 and trial["angular_step"] == 1
    assert digest(args.field) == trial["field_sha256"]
    field = json.loads(args.field.read_bytes())
    assert field["binding"]["raw"] == trial["curve"]
    assert field["binding"]["cut"] == trial["physical_end_hex"]
    assert field["binding"]["chart"] == trial["chart_end_hex"]
    spec = importlib.util.spec_from_file_location("held10_bound_meridian", args.meridian_source)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    profile = module.Meridian(args.parameters)
    grid = [F.from_float(x) for x in field["field"]["grid"]]
    actual_grid = grid[:-1] + [F.from_float(float.fromhex(trial["physical_end_hex"]))]
    chart_end = F.from_float(float.fromhex(trial["chart_end_hex"]))
    pair = lambda x: [str(x.numerator), str(x.denominator)]
    header = dict(version=1, field_sha256=trial["field_sha256"],
                  trial_sha256=digest(args.trial), curve=trial["curve"],
                  meridian_source_sha256=digest(args.meridian_source),
                  partition_source_sha256=digest(__file__),
                  coordinate="arc", max_width=pair(args.max_width),
                  fixed_sha256=module.FIXED_SHA, physical_sha256=module.PHYSICAL_SHA,
                  subcells=trial["subcells"], degree=trial["degree"], order=trial["order"],
                  components=12, angular_step=1,
                  physical_end=pair(actual_grid[-1]), chart_end=pair(chart_end))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    count = bands = 0
    previous = F(0)
    chain = hashlib.sha256()
    with gzip.open(args.out, "xb") as out:
        out.write((json.dumps(header, separators=(",", ":")) + "\n").encode())
        for index, (a, b) in enumerate(zip(actual_grid, actual_grid[1:])):
            for sub in range(trial["subcells"]):
                left = a + (b-a) * sub / trial["subcells"]
                right = a + (b-a) * (sub+1) / trial["subcells"]
                cuts = [left] + ([chart_end] if left < chart_end < right else []) + [right]
                for ca, cb in zip(cuts, cuts[1:]):
                    for cell in profile.enclose(ca, cb, degree=14, max_width=args.max_width):
                        assert module.rational(cell["left"]) == previous
                        previous = module.rational(cell["right"])
                        cell.update(original_cell=index, trial_subcell=sub,
                                    trial_left=pair(left), trial_right=pair(right),
                                    stored_left=pair(grid[index]), stored_right=pair(grid[index+1]))
                        data = (json.dumps(cell, separators=(",", ":")) + "\n").encode()
                        chain.update(data)
                        out.write(data)
                        count += 1
                        bands += cell["kind"] == "knot_band"
    assert previous == actual_grid[-1]
    receipt = dict(**header, cells=count, knot_bands=bands, full_partition=True,
                   cells_sha256=chain.hexdigest(), artifact_sha256=digest(args.out),
                   whole_shoulder_certificate=False, whole_frame_certificate=False)
    args.out.with_suffix(args.out.suffix + ".manifest.json").write_text(
        json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(dict(cells=count, knot_bands=bands, full_partition=True,
                         artifact_sha256=receipt["artifact_sha256"])))


if __name__ == "__main__":
    main()
