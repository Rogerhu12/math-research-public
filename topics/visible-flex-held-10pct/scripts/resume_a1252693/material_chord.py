#!/usr/bin/env python3
"""Exact two-material-point displacement certificate for the original q151/M20.

This consumes the already certified complete geometry of the same tensor.
It does not certify convergence for the flattened metric.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

import numpy as np

TENSOR = "8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07"
BASIS = "96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e"
CAP = "0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("tensor", "geometry", "joined"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    assert hashlib.sha256(args.tensor.read_bytes()).hexdigest() == TENSOR
    geom = json.loads(args.geometry.read_text())
    join = json.loads(args.joined.read_text())
    assert geom["data_sha256"] == join["tensor"] == TENSOR
    assert join["basis"] == BASIS and join["cap"] == CAP
    assert join["common_twojet"] and geom["success"] and geom["failed_boxes"] == 0
    assert geom["covered_radial_min"] == 0 and geom["excluded_center_width"] == 0
    assert geom["thresholds"]["curvature"] == 3.25
    assert geom["bounds"]["support_lower"] > .45205
    assert geom["bounds"]["radius_upper"] < 1.4972735
    assert join["radius"] < 1.258055 and join["max_curvature"] < .582
    assert join["support"] > 1.1713
    assert join["pole"]["full_local_curvature"] < .755
    assert join["pole"]["local_support"] > 1.2319
    assert join["pole"]["local_radius"] < 1.232
    with np.load(args.tensor) as tensor:
        frequencies = tensor["core_frequencies"]
        coefficients = tensor["core_coefficients"]
        assert np.array_equal(frequencies, np.arange(2, 41, 2))
        gap = 2 * sum(Q.from_float(float(c)) for m, c in zip(frequencies, coefficients)
                      if int(m) % 4 == 2)
    assert gap == Q(5975628869081438759633544649, 19807040628566084398385987584)
    diameter = Q(2994547, 1000000)
    reach = Q(4, 13)
    assert gap / diameter > Q(10074717, 100000000)
    assert reach / diameter > Q(10275086, 100000000)
    result = {
        "tensor": TENSOR, "cap_basis": BASIS, "material_chord_lower_exact": str(gap),
        "diameter_upper_exact": str(diameter), "reach_lower_exact": str(reach),
        "material_ratio_lower_exact": str(gap / diameter),
        "reach_ratio_lower_exact": str(reach / diameter),
        "scope": "Finite C2 phase family geometry and material lower bound only; "
                 "the fixed new flat-pole metric refinement is not established by this computation."
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
