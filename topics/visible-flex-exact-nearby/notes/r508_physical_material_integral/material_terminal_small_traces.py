"""Recover physical sine-free meridian traces of the small scalar matching directions.

The two cap-to-anchor sweeps retain each full graph transition. The temporary
edge tape can be discarded after both real half-interval solutions have been
reconstructed. Saved nodal values are numerical trial data.
"""
import argparse
import hashlib
import json
import tempfile
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, solve
from material_terminal_moments import Bank, MomentMeridian
from material_terminal_load_budget import radial_file


def file_hash(path):
    with path.open("rb") as reader:
        return hashlib.file_digest(reader, "sha256").hexdigest()


def forward(bank, method, times, reverse, jumps):
    indices = range(len(times) - 1)
    n = method.m + 1
    t = np.arange(n) * 3 * method.weight
    graph = np.diag((.143429934 if reverse else .225620999) * t)
    for i in indices:
        a, b = times[i:i + 2]
        ll, lr, rr, *_ = method.element(bank, min(a, b), max(a, b))
        if reverse:
            ll, lr, rr = rr, lr.T, ll
        transition = -solve(graph + ll, lr, assume_a="sym", check_finite=False)
        graph = rr + lr.T @ transition
        graph = (graph + graph.T) / 2
        jumps[i] = transition
        if (i + 1) % 400 == 0:
            print(f"half={int(reverse)} elements={i+1}", flush=True)
    return graph


def recover(bank, data, out, count):
    if count < 1 or count > 355:
        raise ValueError("invalid number of propagated directions")
    nodes = np.r_[data[:, 0], data[-1, 1]]
    center = bank.head["grid"][bank.head["anchor"]]
    hits = np.flatnonzero(nodes == center)
    if len(hits) != 1:
        raise ValueError("missing common gauge/trace anchor")
    cut = int(hits[0])
    t0, t1 = nodes[:cut + 1], nodes[:cut - 1:-1]
    e = MomentMeridian(354, 6)
    n = e.m + 1
    out.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as scratch:
        records = []
        for side, points in enumerate((t0, t1)):
            path = Path(scratch) / f"edge-{side}.bin"
            tape = np.memmap(path, mode="w+", dtype="<f8",
                             shape=(len(points) - 1, n, n))
            graph = forward(bank, e, points, bool(side), tape)
            records.append((tape, graph))
        g = [(graph / e.sqrtT[:, None]) / e.sqrtT[None, :]
             for _, graph in records]
        eig, vec = eigh(g[0] + g[1], check_finite=True)
        sel = np.argsort(np.abs(eig))[:count]
        trace = vec[:, sel] / e.sqrtT[:, None]
        # Every column has exactly the same chosen trace on the two sides.
        values = np.empty((len(nodes), n, count))
        values[cut] = trace
        for side, (tape, _) in enumerate(records):
            for i in range(len(tape) - 1, -1, -1):
                j = len(nodes) - 1 - i if side else i
                values[j] = tape[i] @ values[j + (-1 if side else 1)]
    if not np.isfinite(values).all():
        raise FloatingPointError("nonfinite selected trace")
    np.save(out / "nodes.npy", nodes)
    np.save(out / "values.npy", values)
    np.save(out / "anchor-graphs.npy", np.asarray(g))
    record = dict(radialCells=len(nodes)-1, anchorIndex=cut,
                  matchingEigenvalues=eig[sel].tolist(),
                  maximumNodeAmplitudes=np.abs(values).max(axis=(0, 1)).tolist(),
                  files={name:file_hash(out/name) for name in
                         ("nodes.npy", "values.npy", "anchor-graphs.npy")},
                  status="selected real trials, directed residual still required")
    print(json.dumps(record), flush=True)
    (out / "summary.json").write_text(json.dumps(record) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for key in ("clock", "head", "radial", "out"):
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument("--count", type=int, default=8)
    for key in ("bank", "low-border", "high-border"):
        parser.add_argument("--" + key, type=Path, action="append", required=True)
    a = parser.parse_args()
    if file_hash(a.clock) != "f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d":
        raise ValueError("different reference clock")
    B = Bank(a.bank, a.clock, a.head, None, a.low_border, a.high_border)
    recover(B, radial_file(a.radial), a.out, a.count)
