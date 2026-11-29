#!/usr/bin/env python3
"""Lower-bound the curvature of the true R21 tail from two tangents on a mirror meridian."""
import argparse
import bisect
from collections import defaultdict
from fractions import Fraction
import gzip
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
BACKEND = "e334ed1e081a27811ab5bd350d5253a0d4ed6739449f6bbb9798eb60f52a1c8d"


def original():
    path = HERE / "3f95_short_r349_local_tail_curvature.py"
    spec = importlib.util.spec_from_file_location("original_tail_rows", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if module.sha(path) != BACKEND:
        raise ValueError("Different original tail consumer")
    return module


def inputs(old, work, nearby):
    for name, digest in old.EXPECTED.items():
        old.material(work, name, digest, nearby)
    meta = json.loads((work / old.MANIFEST).read_text())
    cert = json.loads((work / old.CERT).read_text())
    packet = json.loads((work / old.PACKET).read_text())
    if (cert["manifest_sha256"] != old.EXPECTED[old.MANIFEST]
            or cert["packet_sha256"] != old.EXPECTED[old.PACKET]
            or cert["packet_data_sha256"] != old.PACKET_SHA
            or cert["row_data_sha256"] != old.ROWS_SHA
            or packet["data_sha256"] != old.PACKET_SHA):
        raise ValueError("Original physical certificate identity mismatch")
    for item in meta["files"]:
        old.material(work, Path(item["path"]).name, item["sha256"], nearby)
    old.material(work, packet["data_file"], old.PACKET_SHA, nearby)
    row_path = old.material(work, cert["row_data_file"], old.ROWS_SHA, nearby)
    with gzip.open(row_path, "rt") as source:
        rows = json.load(source)
    stream = old.source()
    f = stream.frozen
    for name, key in (("db6f-audit-tail-metric-curvature.py", "script_sha256"),
                      ("db6f-audit-metric-polynomial.py", "polynomial_backend_sha256"),
                      ("db6f-audit-continuous-hermite.py", "interval_backend_sha256"),
                      ("db6f_tail_integrated.py", "reader_sha256")):
        if old.sha(HERE / name) != cert[key]:
            raise ValueError("Different original directed backend")
    geom = stream.StreamingExactIntegratedTail(work / old.MANIFEST)
    _, archive, _ = f.load_packet(work / old.PACKET, geom)
    with archive:
        data = {key: archive[key] for key in archive.files}
    if (geom.N != 18552 or len(rows) != 29023
            or not np.array_equal(data["span_index"], [row["span_index"] for row in rows])
            or any(i != row["packet_row"] or not row["curvature_resolved"] for i, row in enumerate(rows))):
        raise ValueError("Different actual closed-tail partition")
    return geom, f, data, rows


def safe_norm(f, vector):
    squared = vector[..., 0].square() + vector[..., 1].square() + vector[..., 2].square()
    return f.I(np.maximum(0., squared.lo), squared.hi).sqrt()


def witness(geom, f, data, rows, radius, neighbors, subdivisions):
    I, B = f.I, f.base
    span = bisect.bisect_right(geom.rq, radius)-1
    if not 0 <= span < geom.N:
        raise ValueError("Locator outside the actual finite Hermite tail")
    start = max(0, span-neighbors)
    stop = min(geom.N, span+neighbors+1)
    pieces = defaultdict(list)
    for key in np.flatnonzero((data["span_index"] >= start) & (data["span_index"] < stop)):
        key = int(key)
        i = int(data["span_index"][key])
        left, right = (f.exact(data[k][key]) for k in ("u_left", "u_right"))
        pieces[i].append((left, right, f.poly.target_scalar(data, "w", key), rows[key]["metric_operator_upper"]))
    for i in range(start, stop):
        parts = sorted(pieces[i], key=lambda p: p[0])
        if not parts or parts[0][0] != 0 or parts[-1][1] != 1 or any(a[1] != b[0] for a,b in zip(parts,parts[1:])):
            raise ArithmeticError("Incomplete physical packet partition")
        pieces[i] = parts

    # Axes 0 and pi have exactly +/-1 cosine modes and zero sine modes.
    ks = np.arange(1, geom.M+1)[:, None]
    zeros = I(np.zeros_like(ks, dtype=float))
    axes = [(I(np.ones_like(ks, dtype=float)), zeros), (I(np.where(ks % 2, -1., 1.)), zeros)]
    tangents = [[], []]
    rnodes = []
    lengths = [Fraction(0)]

    def add_point(i, u):
        # At coincident endpoints either interval row encloses the same value.
        wboxes = [f.value_range(f.restricted(wpoly, (u-a)/(b-a), (u-a)/(b-a)))
                  for a,b,wpoly,_ in pieces[i] if a <= u <= b]
        if not wboxes:
            raise ValueError("Uncovered physical endpoint")
        w = I(max(float(z.lo) for z in wboxes), min(float(z.hi) for z in wboxes))
        if w.lo > w.hi:
            raise ArithmeticError("Contradictory true endpoint slope intervals")
        Rr, Tr, Zr = geom.fields(i, u, u)[1]
        for target, trig in zip(tangents, axes):
            delta = f.vector_range((Rr, Tr, Zr), trig)[0]
            v = B.stack((1+delta[0], delta[1], w+delta[2]), 0)
            speed = safe_norm(f, v)
            if speed.lo <= 0:
                raise ArithmeticError("Degenerate mirror meridian")
            target.append(v/speed)
        rnodes.append(geom.rq[i]+u*geom.lq[i])

    for i in range(start, stop):
        for j in range(subdivisions):
            u, v = Fraction(j, subdivisions), Fraction(j+1, subdivisions)
            add_point(i, u)
            length = Fraction(0)
            for a,b,wpoly,epsilon in pieces[i]:
                l, h = max(a,u), min(b,v)
                if h <= l:
                    continue
                w = f.value_range(f.restricted(wpoly, (l-a)/(b-a), (h-a)/(b-a)))
                # R21's row Gram inequality holds on this entire physical subarc.
                speed = ((1+I(epsilon))*(1+w.square())).sqrt()
                length += geom.lq[i]*(h-l)*Fraction.from_float(float(speed.hi))
            if length <= 0:
                raise ArithmeticError("Nonpositive certified arc length upper bound")
            lengths.append(lengths[-1]+length)
    add_point(stop-1, Fraction(1))
    n = len(rnodes)
    jumps = sorted({*range(1, min(33,n)), *(step for step in (40,48,64,80,96,128,160,192,256,384,512) if step < n)})
    best = {"actual_curvature_lower": 0.}
    for axis, values in enumerate(tangents):
        t = B.stack(values, 0)
        for jump in jumps:
            chord = safe_norm(f,t[jump:]-t[:-jump])
            # 2 asin(c/2) >= c+c^3/24 on 0<=c<=2. Actual total turning
            # bounds that endpoint angle even if the planar arc changes its turning sign.
            c = I(np.maximum(0.,chord.lo))
            angle_lower = (c+c*c*c/24).lo
            lens = [x-y for x,y in zip(lengths[jump:], lengths[:-jump])]
            arc = B.stack([B.qbounds(q) for q in lens], 0)
            quot = I(np.maximum(0.,angle_lower))/arc
            k = int(np.argmax(quot.lo))
            lb = float(quot.lo[k])
            if lb > best["actual_curvature_lower"]:
                best = dict(actual_curvature_lower=lb, axis=("zero","pi")[axis],
                            radii=[str(rnodes[k]), str(rnodes[k+jump])],
                            arc_length_upper=str(lens[k]), tangent_chord_lower=float(chord.lo[k]),
                            endpoint_angle_lower=float(angle_lower[k]), jump=jump,
                            tangent_enclosures=[[t.lo[s].tolist(),t.hi[s].tolist()] for s in (k,k+jump)])
    return dict(physical_locator=str(radius), first_span=start, stop_span=stop, locator_span=span,
                exact_radii=n, subdivisions=subdivisions, tested_pairs=2*sum(n-j for j in jumps), best=best)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--source-directory", action="append", type=Path, default=[])
    ap.add_argument("--radius", type=Fraction, default=Fraction(4755477515419909,2**53))
    ap.add_argument("--neighbors", type=int, default=16)
    ap.add_argument("--subdivisions", type=int, default=8)
    a = ap.parse_args()
    if a.neighbors < 0 or a.subdivisions < 1:
        raise ValueError("Invalid physical search range")
    old = original()
    a.work.mkdir(parents=True, exist_ok=True)
    geom, f, data, rows = inputs(old, a.work, [*a.source_directory,old.NOTES])
    result = witness(geom, f, data, rows, a.radius, a.neighbors, a.subdivisions)
    result.update(scope="some actual point on the indicated R21 mirror subarc",
                  manifest=old.EXPECTED[old.MANIFEST], packet=old.PACKET_SHA,
                  rows_sha=old.ROWS_SHA, old_backend=BACKEND, source=old.sha(Path(__file__)))
    a.out.parent.mkdir(parents=True, exist_ok=True)
    with a.out.open("x") as out:
        json.dump(result,out,allow_nan=False,separators=(",",":"))
    print(json.dumps(result,allow_nan=False,separators=(",",":")),flush=True)


if __name__ == "__main__":
    main()
