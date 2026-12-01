"""Refine the previous physical intervals using measured relative metric error."""
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq

from audit import jets, read_field
from regular_cap_darboux import digest, write
import solve


def install(source, packet, target, output, align_breaks=False):
    _, old, flow, sol = read_field(source, packet)
    x = sol.x
    n = max(256, 8 * old.M)
    basis = flow.basis(n)
    # Cover each side of both Gauss points and the segment midpoint.
    fractions = np.array([.125, .25, .375, .5, .625, .75, .875])
    positions = (x[:-1, None] + np.diff(x)[:, None] * fractions).ravel()
    errors = np.empty(len(positions))
    for start in range(0, len(positions), 12):
        idx = slice(start, start + 12)
        s = positions[idx]
        _, fs, ft, *_ = jets(old, flow, sol, s, np.zeros(len(s)), n, basis)
        ft /= flow.profile(s)[0][:, None, None]
        E = np.sum(fs * fs, axis=2) - 1
        F = np.sum(fs * ft, axis=2)
        G = np.sum(ft * ft, axis=2) - 1
        errors[idx] = np.max((np.abs(E + G) + np.hypot(E - G, 2 * F)) / 2, axis=1)
    maxima = errors.reshape(-1, len(fractions)).max(axis=1)
    subdivisions = np.clip(np.ceil((maxima / target) ** (1/3)).astype(int), 1, 6)
    i = int(maxima.argmax())
    report = dict(prior=digest(packet / "state.npz"), target=target, angles=n,
                  native_knots=len(x), new_initial_nodes=int(sum(subdivisions) + 1),
                  max_sample=float(maxima[i]), worst=[float(x[i]), float(x[i + 1])],
                  split_histogram={str(k): int((subdivisions == k).sum()) for k in range(1, 7)})
    write(output, report)
    original = solve.warm

    def refined(cls, port, obj, parent):
        coordinate, y, p = original(cls, port, obj, parent)
        assert Path(parent) == packet and len(coordinate) == len(x)
        new_points = [np.linspace(coordinate[j], coordinate[j + 1], count + 1)[1:-1]
                      for j, count in enumerate(subdivisions) if count > 1]
        new = np.sort(np.concatenate([coordinate, *new_points]))
        if align_breaks:
            locations = np.unique(np.r_[flow.breaks, .75*flow.end, flow.spline.x*flow.end])
            placements = []
            for cut in locations[(locations > x[0]) & (locations < x[-1])]:
                phys = obj.chart(new, p[0])[0]
                idx = int(np.argmin(abs(phys - cut)))
                if abs(phys[idx] - cut) <= 1e-12:
                    continue
                j = int(np.searchsorted(phys, cut))
                at = lambda u: float(obj.chart(np.array([u]), p[0])[0][0] - cut)
                root = brentq(at, new[j-1], new[j], xtol=5e-324)
                new = np.sort(np.r_[new, root])
                placements.append([float(cut), root, at(root)])
            report.update(physical_breaks_added=placements, new_initial_nodes=len(new))
            write(output, report)
        if len(new) == len(coordinate):
            return coordinate, y, p
        interpolant = CubicHermiteSpline(coordinate, y, obj.fun(coordinate, y, p), axis=1)
        return new, interpolant(new), p

    solve.warm = refined
