"""Resume only genuinely returned four-mode states with spectral radial solves."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np

from r935_spectral_half_line_and_consistent_polar_work import SpectralGrid, SpectralWorks


def run(old, received, cfg, out, group):
    begin = monotonic_ns()
    excluded = 0
    doc = dict(identity=cfg["identity"], group=group, static=cfg["static"],
               received=cfg["received"][str(group)], states=[],
               certification="floating spectral diagnostic; no interval or full-surface claim")

    def io(fn):
        nonlocal excluded
        t = monotonic_ns()
        try:
            return fn()
        finally:
            excluded += monotonic_ns()-t

    def save():
        doc["exclusive_science_ns"] = monotonic_ns()-begin-excluded
        def write():
            out.mkdir(parents=True, exist_ok=True)
            temp = out/"summary.tmp"
            temp.write_text(json.dumps(doc, separators=(",", ":"), allow_nan=False)+"\n")
            temp.replace(out/"summary.json")
        io(write)

    def emit(label, data):
        io(lambda: print("R935_SPECTRAL_WORK", group, label,
                         json.dumps(data, separators=(",", ":"), allow_nan=False), flush=True))

    sigma = Fraction(old["sigma"])
    doc["sigma"] = str(sigma)
    assert sigma > 0
    opts = cfg["search"]
    rows = [r for r in received["states"]
            if r.get("levels") and "response" in r["levels"][-1]
            and len(r["levels"]) == cfg["received_levels"]]
    try:
        if group == 0:
            base = []
            doc["unchanged_authenticated_parent"] = base
            for n, length in opts["levels"]:
                grid = SpectralGrid(old, cfg, n, length)
                indices = [grid.closest(j) for j in (3, 13)]
                work = SpectralWorks(grid, opts["angles"], [3, 13], indices, sigma)
                rec = work.data([])
                row = dict(count=n, length=length, indices=indices,
                           primary_eigenvalues=[grid.mode(j, i)[0] for j, i in zip((3, 13), indices)],
                           linear=work.linear_diagnostic(), response=rec)
                base.append(row)
                emit("unchanged_parent", dict(count=n, length=length,
                     eigenvalues=row["primary_eigenvalues"], linear=row["linear"],
                     reciprocity=rec["quartic_reciprocity"],
                     roots=[dict(x=r["x"],canonical_x=r["approximate_equatorial_ratio"],s=r["s"])
                            for r in rec["roots"]]))
                save()
        for original in rows:
            modes, indices = original["modes"], original["indices"]
            c = np.array(original["levels"][-1]["coefficients"], dtype=float)
            row = dict(rank=original["rank"], modes=modes, indices=indices,
                       received_coefficients=c.tolist(), levels=[])
            doc["states"].append(row)
            for n, length in opts["levels"]:
                grid = SpectralGrid(old, cfg, n, length)
                before = c.copy()
                c, fit = grid.fit(modes, indices, c, opts)
                stage = dict(count=n, length=length, coefficients=c.tolist(),
                             coefficient_change=float(np.linalg.norm(c-before)), spectral=fit)
                row["levels"].append(stage)
                if fit["norm"] > opts["response_tolerance"]:
                    emit("spectral_unresolved", dict(rank=row["rank"],count=n,norm=fit["norm"]))
                    save()
                    break
                work = SpectralWorks(grid, opts["angles"], modes, indices, sigma)
                rec = work.data(modes[2:])
                stage["response"], stage["linear"] = rec, work.linear_diagnostic()
                emit("returned_state", dict(rank=row["rank"],modes=modes,count=n,length=length,
                     spectral_norm=fit["norm"],coefficient_change=stage["coefficient_change"],
                     reciprocity=rec["quartic_reciprocity"],
                     quadratic_identity=rec["quadratic_rotation_identity_relative_error"],
                     linear=stage["linear"],
                     roots=[dict(x=r["x"],canonical_x=r["approximate_equatorial_ratio"],s=r["s"],
                            extra=[[a["pairings"][str(j)] for j in modes[2:]] for a in r["axes"]])
                            for r in rec["roots"]]))
                save()
        doc["status"] = "all actual returned states processed"
    finally:
        save()
        emit("exclusive_science_ns", doc["exclusive_science_ns"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for key in ("static", "received", "config", "out"):
        parser.add_argument("--"+key, type=Path, required=True)
    parser.add_argument("--group", type=int, required=True)
    args = parser.parse_args()
    run(json.loads(args.static.read_text()), json.loads(args.received.read_text()),
        json.loads(args.config.read_text()), args.out, args.group)
