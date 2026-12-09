"""Full-north-wing trial extensions for all 355 material turning values.

The outputs are explicit trial polynomials for a posteriori testing. Neither
the numerical Schur matrix nor a small restricted residual certifies a DtN.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import legendre as leg
from scipy.linalg import solve

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_remote_positive_trials import CAP, CUT, FACE

HEAD = 355
BATCH = 16
MARGIN = 48
NATIVE = 709
ORDER = 8
XI, WEIGHT = leg.leggauss(8)


def mesh():
    extent = CUT["north"] - FACE["north"]
    distance = [0.]
    for end, count in ((.001, 12), (.008, 24), (.03, 32), (.08, 25),
                       (.20, 20), (.50, 18), (1., 16), (2., 16), (extent, 45)):
        distance.extend(np.linspace(distance[-1], end, count + 1)[1:])
    nodes = FACE["north"] + np.asarray(distance)
    nodes[-1] = CUT["north"]
    if np.any(np.diff(nodes) <= 0):
        raise ValueError("invalid full positive meridian")
    return nodes


def make_moments(archive, out):
    nodes = mesh()
    bank = CollarBank(archive, nodes[0], nodes[-1])
    if sorted(bank.files.values()) != sorted(BANK_SHA):
        raise ValueError("the 24 original angular banks are required")
    moments = np.zeros((len(nodes) - 1, ORDER + 1, 4, NATIVE))
    cell = 0
    used = 0
    for e, (lo, hi) in enumerate(zip(nodes, nodes[1:])):
        left = lo
        while left < hi:
            a, b = bank.rows[cell][0][:2]
            right = min(hi, b)
            if not a <= left < right:
                raise ValueError("gap in signed native coefficient clock")
            h = right - left
            x = ((left - lo) + (right - hi) + h * XI) / (hi - lo)
            y = ((left - a) + (right - b) + h * XI) / (b - a)
            native = np.column_stack((np.ones_like(y), y, y * y, y**3))
            factors = leg.legvander(x, ORDER).T @ ((.5 * h * WEIGHT)[:, None] * native)
            moments[e] += np.einsum("kd,cdj->kcj", factors, bank.coeff(cell)[:, :, :NATIVE])
            used += 1
            left = right
            if right == b:
                cell += 1
    if cell not in (len(bank.rows), len(bank.rows) - 1):
        raise ValueError("incomplete positive coverage")
    out.mkdir(parents=True, exist_ok=True)
    path = out / "north-physical-legendre-moments.npz"
    np.savez_compressed(path, nodes=nodes, moments=moments, hashes=sorted(bank.files.values()))
    receipt = dict(basis="P_k((2t-l-r)/(r-l)), k=0..8",
                   range=[float(nodes[0]), float(nodes[-1])], counts=list(moments.shape),
                   nativeCount=len(bank.rows), intersections=used, sha256=digest(path),
                   banks=bank.files, capModel=CAP["north"])
    (out / "north-physical-legendre-moments.json").write_text(json.dumps(receipt))
    print("NORTH_MOMENTS", json.dumps(receipt), flush=True)


def basis():
    # Endpoint L/R followed by (P_d-P_{d-2})/(2d-1), d=2,3,4.
    values = np.zeros((5, 5))
    values[0, :2] = [.5, -.5]
    values[1, :2] = [.5, .5]
    for d in range(2, 5):
        values[d, d - 2] = -1 / (2 * d - 1)
        values[d, d] = 1 / (2 * d - 1)
    slopes = np.array([np.pad(2 * leg.legder(v), (0, 1)) for v in values])
    return values, slopes


VALUES, SLOPES = basis()


def products(first, second):
    result = np.zeros((5, 5, ORDER + 1))
    for i, u in enumerate(first):
        for j, v in enumerate(second):
            q = leg.legmul(u, v)
            result[i, j, :len(q)] = q
    return result


DD = products(SLOPES, SLOPES)
DV = products(SLOPES, VALUES)
VV = products(VALUES, VALUES)


def element(moment, width, modes):
    i, j = modes[:, None], modes[None, :]
    diff, total = abs(i - j), i + j
    normalize = np.where(modes == 0, np.sqrt(.5), 1.)
    scale = normalize[:, None] * normalize[None, :]
    # Stored coefficients are the cosine/sine half-Fourier convention of
    # CollarBank.element. The original signed model is identically zero
    # at indices >=709. The physical all-mode residual is separate.
    pad = max(0, int(2 * modes[-1] + 1 - NATIVE))
    def radial(product, channel):
        a = np.einsum("abk,km->abm", product, moment[:, channel], optimize=True)
        return np.pad(a, ((0, 0), (0, 0), (0, pad)))
    d = radial(DD, 0) / width**2
    s = radial(DV, 1) / width
    g = radial(VV, 2)
    v = radial(VV, 3)
    angular = -9 * i * j * (g[:, :, diff] - g[:, :, total])
    mixed = 3 * j * (s[:, :, total] + np.sign(j - i) * s[:, :, diff])
    block = (-(d[:, :, diff] + d[:, :, total]) + mixed +
             mixed.transpose(1, 0, 3, 2) + angular -
             (v[:, :, diff] + v[:, :, total])) * scale
    n = len(modes)
    block = block.transpose(0, 2, 1, 3).reshape(5*n, 5*n)
    return .5 * (block + block.T)


def make_trials(folder, out, number):
    path = folder / "north-physical-legendre-moments.npz"
    receipt = json.loads((folder / "north-physical-legendre-moments.json").read_text())
    if digest(path) != receipt["sha256"] or sorted(receipt["banks"].values()) != sorted(BANK_SHA):
        raise ValueError("inconsistent mother moments")
    with np.load(path, allow_pickle=False) as data:
        nodes, moments = data["nodes"], data["moments"]
    if not np.array_equal(nodes, mesh()) or moments.shape != (len(nodes)-1, ORDER+1, 4, NATIVE):
        raise ValueError("wrong radial basis or Fourier convention")
    launches = np.arange(BATCH * number, min(HEAD, BATCH * (number + 1)))
    if not len(launches) or launches[0] < 0:
        raise ValueError("invalid material block")
    modes = np.arange(max(0, launches[0] - MARGIN), launches[-1] + MARGIN + 1)
    n, cells = len(modes), len(nodes) - 1
    diagonal = np.zeros((cells + 1, n, n))
    link = np.empty((cells, n, n))
    bubbles = np.empty((cells, 3*n, 2*n))
    for e, h in enumerate(np.diff(nodes)):
        a = element(moments[e], h, modes)
        bubbles[e] = -solve(a[2*n:, 2*n:], a[2*n:, :2*n], assume_a="sym")
        s = a[:2*n, :2*n] + a[:2*n, 2*n:] @ bubbles[e]
        s = .5 * (s + s.T)
        diagonal[e] += s[:n, :n]
        diagonal[e+1] += s[n:, n:]
        link[e] = s[:n, n:]
    diagonal[-1] += np.diag(3 * CAP["north"] * modes)
    # The prescribed endpoint is the first one; the other endpoint is
    # free with the complete model cap term. Keep its physical mean.
    transfer = np.empty_like(link)
    for e in range(cells - 1, -1, -1):
        transfer[e] = -solve(diagonal[e+1], link[e].T, assume_a="sym")
        update = link[e] @ transfer[e]
        diagonal[e] += .5 * (update + update.T)
    heights = np.zeros((cells+1, n, len(launches)))
    heights[0, launches - modes[0], np.arange(len(launches))] = 1.
    trial = np.empty((cells, 5, n, len(launches)))
    for e in range(cells):
        heights[e+1] = transfer[e] @ heights[e]
        trial[e, 0] = heights[e]
        trial[e, 1] = heights[e+1]
        trial[e, 2:] = (bubbles[e] @ heights[e:e+2].reshape(2*n, -1)).reshape(3, n, -1)
    pressure = diagonal[0] @ heights[0]
    if not np.isfinite(trial).all() or not np.isfinite(pressure).all():
        raise ArithmeticError("nonfinite trial")
    jump = float(np.max(abs(trial[:-1, 1] - trial[1:, 0])))
    if jump or not np.array_equal(trial[0, 0], np.eye(n)[:, launches - modes[0]]):
        raise ArithmeticError("nonconforming height")
    out.mkdir(parents=True, exist_ok=True)
    dest = out / f"north-material-turn-trials-{number:02d}.npz"
    np.savez_compressed(dest, nodes=nodes, modes=modes, launches=launches, coefficients=trial,
                        outerHeight=heights[-1], modelRestrictedOutwardPressure=pressure,
                        legendreCoefficients=VALUES, momentSHA=receipt["sha256"])
    detail = dict(block=number, first=int(launches[0]), last=int(launches[-1]),
                  modes=[int(modes[0]), int(modes[-1])], shape=list(trial.shape),
                  degree=4, meanIncluded=bool(modes[0] == 0), literalC0jump=jump,
                  fieldMax=float(np.max(abs(trial))), farHeightMax=float(np.max(abs(heights[-1]))),
                  cap=CAP["north"], sha256=digest(dest), momentSHA256=receipt["sha256"],
                  scope="trial only, outward north-turn model pressure before true-field residual")
    (out / f"north-material-turn-trials-{number:02d}.json").write_text(json.dumps(detail))
    print("NORTH_MATERIAL_TRIAL", json.dumps(detail), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="task", required=True)
    for action in ("moments", "trials"):
        mode = sub.add_parser(action)
        mode.add_argument("input", type=Path)
        mode.add_argument("output", type=Path)
        if action == "trials":
            mode.add_argument("block", type=int)
    args = p.parse_args()
    if args.task == "moments":
        make_moments(args.input, args.output)
    else:
        make_trials(args.input, args.output, args.block)
