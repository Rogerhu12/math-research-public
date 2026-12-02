"""Actual finite-disk Hessian decreases on three successive original RK pairs."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from height_defect_redistribution import (
    BLOCK, CIRCLES, M, N, ROOTS, correction_bounds, distribute,
    fup, physical_row, radial_value, span_bounds,
)
from redistributed_cartesian_disk import CONTINUOUS, disk_geometry

CIRCLE_IDS = [
    "733db96daa439d4d4adeb79efd07ae9eb3e4d51ec3eec0831651375267503752",
    "7264c1e1408a5dc163a4705ba724e8db53ebab989e47a07d645b06b83aaeec54",
    *CIRCLES,
]
ROOT_IDS = [
    "a4652023adfc1770731a698beff13fb2f6cf56d3dfba5019c7187289d6eb76c6",
    "fce7e0e5efdd0938e5885f1498704d30ff69c1a7d3244aad6abb3472e09f20d3",
    *ROOTS,
]
REPORT_IDS = [
    "63e97dbc5595cb272aacd0569ed9b7bf648fe1f6f6c296e5db54c18f570429d7",
    "9b8b50a4dc48ae099aaa801991e5b363c587fac8a72d5c3dfded009f0111b7bd",
    *CONTINUOUS,
]


def file_sha(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def load(path, level):
    if level == 0:
        report_dir = path / "continuous-cores/depth-8"
        circles = report_dir / "computational-circles.npz"
        terminal = path / "canonical8/terminal/circles.json"
        binding = path / "registered-eight/binding.json"
    else:
        report_dir = path
        circles = path / "circles/computational-circles.npz"
        terminal = path / "canonical/terminal/circles.json"
        binding = path / "portable-native/binding.json"
    continuous = report_dir / "continuous.json"
    assert file_sha(continuous) == REPORT_IDS[level]
    report = json.loads(continuous.read_text())
    assert report["source_state"] == ROOT_IDS[level]
    assert file_sha(binding) == report["scientific_inputs"]["binding"]
    assert file_sha(circles) == report["scientific_inputs"]["circles"] == CIRCLE_IDS[level]
    h = Q(json.loads(binding.read_text())["h"])
    scales = tuple(map(Q, report["registration_L_bounds"]))
    cuff = Q(json.loads(terminal.read_text())["next_radius"])
    assert list(map(Q, report["rotational_through_bounds"])) == [h*cuff*x for x in scales]
    with np.load(circles) as circle:
        raw = circle["nodes"]
        assert circle["source_state"].item() == report["source_state"]
        assert circle["metric"].item() == report["metric"] and circle["field"].item() == report["field"]
    assert raw.shape == (N+1, 3*M+4) and np.array_equal(raw[:,0], np.arange(N+1))
    radii = [cuff]+[Q(float(v)) for v in raw[::-1,1]]
    original = [[Q(0)]*(3*M+2)] + [[Q(float(v)) for v in row] for row in raw[::-1,2:]]
    start = len(radii)-1-BLOCK
    repaired = distribute(radii, original, start)
    changes = correction_bounds(radii[start:], original[start:], repaired[start:], h, scales[0])
    return report, (radii, h, scales), repaired, disk_geometry(report, changes)


def compare(spec, coarse, fine):
    radii, h, (lower, upper) = spec
    delta = [[b-a for a,b in zip(x,y,strict=True)] for x,y in zip(coarse,fine,strict=True)]
    size = len(radii)-1
    hessian = (Q(0), -1)
    signed_mean_height = Q(0)
    height = slope = Q(0)
    for j, (lo,hi) in enumerate(zip(radii[:-1],radii[1:],strict=True)):
        row = physical_row(delta[j],h)
        following = physical_row(delta[j+1],h)
        u, _, p, z, mean, second = span_bounds(h*lo,h*hi,row,following)
        width = h*(hi-lo)
        height = max(height, (abs(signed_mean_height) + width*mean + z) / (lower*(h*lo)**2))
        slope = max(slope, (u+p)/(lower*h*lo))
        hessian = max(hessian, (second/lower,size-j))
        signed_mean_height += width*((row[3]+following[3])/2+width*(row[4]-following[4])/12)
    assert hessian[1] == 197
    j = size-hessian[1]
    witness = max((abs(radial_value(radii[j],radii[j+1],delta[j],delta[j+1],Q(k,16))) /
                   (h*upper), k) for k in range(17))
    return height, slope, hessian[0], witness[0], witness[1]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dirs", type=Path, nargs=4, metavar="DIRECTORY")
    args = p.parse_args()
    inputs = [load(path, n) for n, path in enumerate(args.dirs)]
    reports, specs, states, geometries = zip(*inputs, strict=True)
    assert all(s == specs[0] for s in specs)
    assert all((v["field"],v["metric"],v["frame_gauge"]) ==
               (reports[0]["field"],reports[0]["metric"],reports[0]["frame_gauge"]) for v in reports)
    pairs = []
    bounds = []
    for j in range(3):
        height, slope, vertical, witness, tick = compare(specs[0],states[j],states[j+1])
        horizontal = sum(Q(r["maxima"]["horizontal_hessian_change"]["dyadic_upper"])
                         for r in reports[j:j+2])
        cart = vertical + horizontal
        bounds.append((witness, cart))
        pairs.append(dict(
            layers=[16 << j,32 << j], vertical_height_over_r2_upper=fup(height),
            vertical_gradient_over_r_upper=fup(slope), vertical_hessian_upper=fup(vertical),
            cartesian_hessian_upper=fup(cart), cartesian_hessian_lower_exact=str(witness),
            lower_witness_circle_pair=[197,196], lower_witness_fraction=str(Q(tick,16)),
        ))
    ratios = [bounds[j][0]/bounds[j+1][1] for j in (0,1)]
    print(json.dumps(dict(field=reports[0]["field"], metric=reports[0]["metric"],
        roots=ROOT_IDS, reports=REPORT_IDS, circles=CIRCLE_IDS, disk_geometry=geometries,
        pairs=pairs, actual_hessian_improvement_lower_exact=list(map(str,ratios)),
        actual_hessian_improvement_lower_integer=[int(v) for v in ratios]), indent=2))


if __name__ == "__main__":
    main()
