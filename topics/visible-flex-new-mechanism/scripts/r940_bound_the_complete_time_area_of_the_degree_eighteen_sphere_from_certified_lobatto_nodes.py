"""Enclose the whole physical T18 area from the 28 certified material integrals."""
import argparse
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx


def binary_point(value):
    numerator, denominator = float(value).as_integer_ratio()
    return arb(numerator) / denominator


def load_areas(extra, base):
    nodes = {row["angle_knot"]: arb(row["area"]) for row in json.loads(extra.read_text())}
    if base.is_file():
        result = json.loads(base.read_text())
        for index, row in enumerate(result["nodes"]):
            nodes[6 * index] = arb(row[0])
    else:
        for index in range(10):
            disk = base / f"lobatto-{index}" / "directed-area-and-integrated-mean-curvature-of-the-true-calibrated-sphere.json"
            row = json.loads(disk.read_text())
            if row["angular_range"] != [0, 120]:
                raise ValueError("expected a complete physical surface certificate")
            nodes[6 * index] = arb(row["area"])
    if sorted(nodes) != list(range(0, 55, 2)):
        raise ValueError("expected each of the 28 distinct half-time knots")
    return [nodes[i] for i in sorted(nodes)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("extra_nodes", type=Path)
    parser.add_argument("ten_node_report", type=Path)
    parser.add_argument("--precision", default=192, type=int)
    parser.add_argument("--angular-pieces", default=8192, type=int)
    parser.add_argument("--strip-width", default=".000001")
    args = parser.parse_args()
    ctx.prec = args.precision
    areas = load_areas(args.extra_nodes, args.ten_node_report)
    error = arb(".000610")
    waist_width = arb(args.strip_width)
    if not 0 <= waist_width <= arb(".000001"):
        raise ValueError("the geometric budget here is priced only through one microunit")
    grid = args.angular_pieces
    if grid <= 0:
        raise ValueError("positive angular subdivision required")
    pi = arb.pi()
    # Integrated half-trace proxy T satisfies 0 <= T-area <= gap.
    reference_area_upper = areas[0].upper() / (1 - error)
    gap = reference_area_upper * error**2 / (2 * (1 - error))
    data = np.array([float(a.mid()) for a in areas]) + .5 * float(gap.mid())
    x = np.cos(np.pi * np.arange(28) / 27)
    coefficients = np.polynomial.chebyshev.chebfit(x, data, 18)
    trial = [binary_point(c) for c in coefficients]

    def evaluate(angle):
        # All cosine coefficients are the actual frozen binary trial, not fit enclosures.
        return sum(c * (k * angle).cos() for k, c in enumerate(trial))

    residual = arb(0)
    for i, area in enumerate(areas):
        proxy = area.union(area + gap)
        value = abs(proxy - evaluate(pi * i / 27))
        residual = residual.union(value).upper()
    derivative = sum(k * abs(c) for k, c in enumerate(trial))
    enclosure = evaluate(pi / (2 * grid))
    for i in range(1, grid):
        enclosure = enclosure.union(evaluate(pi * (2 * i + 1) / (2 * grid)))
    enclosure += arb(0, 1) * derivative * pi / (2 * grid)
    # The degree-18 cosine remainder is bounded by twice its nodal maximum.
    proxy = enclosure + arb(0, 1) * 2 * residual
    area = proxy - arb(0).union(gap)
    # The former complete perimeter bound P(0)<16.898 propagates by sqrt(metric ratio).
    perimeter_upper = arb("16.898") * ((1 + error) / (1 - error)).sqrt()
    initial_area_lower = areas[0].lower()
    corrected_area = area + arb(0).union(2 * waist_width * perimeter_upper)
    lower_scale = (initial_area_lower / corrected_area.upper()).sqrt()
    local_error = arb(".000610001")
    ratio = (1 + local_error) * corrected_area.upper() / ((1 - local_error) * corrected_area.lower())
    normalized_error = (ratio - 1) / (ratio + 1)
    print(json.dumps({
        "physical_area": str(area),
        "half_trace_proxy_gap": str(gap),
        "nodal_proxy_residual_upper": str(residual.upper()),
        "fixed_strip_area_enclosure_before_preparation": str(corrected_area),
        "minimum_normalizing_scale_before_preparation": str(lower_scale.lower()),
        "normalized_radius_lower_before_preparation": str((arb(".298832") * lower_scale).lower()),
        "common_metric_error_upper_before_preparation": str(normalized_error.upper()),
        "certificate_inputs": "T18 610 ppm, true 28 directed physical surface areas, degree 36 Gram, mirror-complement symmetry",
        "trial_chebyshev_binary64": [float(c).hex() for c in coefficients],
    }, indent=2))


if __name__ == "__main__":
    main()
