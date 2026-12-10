"""Actual southern round-normal cuts of the rapid positive radial layer."""
import json
import sys
from pathlib import Path
import numpy as np
import r634_physical_outer_skirts as source

Ball = source.Ball


def intersect(value, lower, upper):
    a, b = value.hull()
    a = np.maximum(a, lower)
    b = np.minimum(b, upper)
    assert np.all(a <= b)
    return Ball.endpoints(a, b)


def envelopes(n, row):
    _, _, _, slope, q, p, _, jac = row
    frame, error, end, terminal_error = source.rotation([q/jac, -p/jac, slope/jac], n)
    frame_error = .00018840 + .0000002
    start_v = [Ball(x, frame_error) for x in (0., 1., 0.)]
    end_v = [Ball(x, frame_error + terminal_error) for x in end[:, 1]]
    axis = [x/Ball(.75).sqrt() for x in source.cross3(start_v, end_v)]
    components = [
        source.dot3(axis, [Ball(frame[:, k, j], error + frame_error) for k in range(3)])
        for j in range(3)
    ]
    a, v, z = components
    a = intersect(a, .9633, 1.)
    v = intersect(v, -.269, .269)
    z = intersect(z, -.269, .269)
    u = intersect(slope, .04466, .046)
    q = intersect(q + Ball(0., .055993), .64516, 1/.4209052 + 1e-10)
    j = (u*u + q*q).sqrt()
    e = (q*z - u*a)/j
    b = (q*a + u*z)/j
    return j, e, b, 1 - v*v, z, u


def main(ref, clock):
    n = 16384
    parent = source.load_data(ref, clock, n)
    rows = [row for row in parent if row[0] < 5.]
    assert len(rows) and max(row[0] for row in parent) > 5.
    arrays = [envelopes(n, row) for row in rows]
    max_e = max(source.hi(e) for _, e, _, _, _, _ in arrays)
    max_z = max(source.hi(z) for _, _, _, _, z, _ in arrays)
    min_b = min(source.lo(b) for _, _, b, _, _, _ in arrays)
    prices = []
    for m in range(25, 62):
        height = Ball(m) / 100
        if source.lo(height) <= max(max_e, max_z) or source.hi(height) >= min_b:
            continue
        bounds = []
        for j, e, b, r2, _, u in arrays:
            toward_pole = (r2 - height*height).sqrt()
            stop = j*(height*b - e*toward_pole)/r2
            bounds.append([source.lo(stop), source.hi(stop), source.lo(stop-u),
                           source.lo(j-stop), source.lo(toward_pole)])
        bounds = np.array(bounds)
        margins = [float(bounds[:, 0].min()), float(bounds[:, 1].max()),
                   float(bounds[:, 2].min()), float(bounds[:, 3].min()),
                   float(bounds[:, 4].min())]
        if margins[0] > 0 and margins[1] < .99 and min(margins[2:]) > 0:
            prices.append([m, *margins])
    print(json.dumps(dict(maxOldHeight=max_z, maxE=max_e, minB=min_b,
                          coveredRootRows=len(rows), passed=prices), allow_nan=False))
    assert prices


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))
