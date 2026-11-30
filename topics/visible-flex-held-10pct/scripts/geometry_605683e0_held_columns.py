#!/usr/bin/env python3
"""Certify translated q20 tensor positions and the R82 material core gap."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import tensor_interval_geometry as iv
from tensor_interval_center import CoreLiftIntervals, lift_weights

np = iv.np
SCRIPTS = Path(__file__).resolve().parent
TENSOR_SHA = "e8d758d74170402e3a3f9a0031a30fd47cc7bed3fc6e67c0fa848c306bf6f315"


def m3_closed():
    report = SCRIPTS.parent / "notes/2026-11-28-new-prefix-continuous-geometry.json"
    oracle = json.loads(report.read_text())["oracle"]
    assert oracle["phase_controls_exact"] == ["0"] and oracle["zero_phase_specialization"]
    support = [Q(value) for value in oracle["anchor_support_exact"]]
    original_gap = 2 * sum(support[::2], Q())
    lam = Q(oracle["homotopy_exact"])
    rho = Q(oracle["rho_lower_exact"])
    k = Q(oracle["k_exact"])
    assert 0 < Q(oracle["beta_interval"][0]) <= Q(oracle["beta_interval"][1]) < Q(".729")
    curvature_difference = lam * max(k, 1 / rho - k, Q(".729"))
    # pi/3 < 355/339 and sec(pi/6) = 2/sqrt(3) < 231/200.
    gap = original_gap - curvature_difference * Q(355, 339)**2 * Q(231, 200) / 4
    half_column = Q(19, 500)
    diameter = Q("2.385016681039") + 2 * half_column
    reach = Q(10, 123)
    held = min(half_column + reach, gap)
    assert held / diameter > Q(".0482604") and reach / diameter > Q(".0330354")
    return dict(anchor_support_gap=str(original_gap), gap_lower=str(gap),
                half_column=str(half_column), diameter_upper=str(diameter),
                held_ratio_lower=str(held/diameter), reach_ratio_lower=str(reach/diameter))


def tensor_ranges(data, count):
    knots, jets = data["knots"], data["jets"]
    odd, even = data["odd"], data["even"]
    assert len(knots) == 1648 and np.all(np.diff(knots) > 0)
    assert jets.shape == (3, 89, 1648) and np.all(np.isfinite(jets))
    assert np.array_equal(odd, np.arange(1, 64, 2))
    assert np.array_equal(even, np.arange(2, 49, 2))
    assert np.array_equal(data["core_frequencies"], even)
    assert np.any(knots == float(data["lift_width"]))
    bern = iv.hermite_bernstein(knots, jets, 0)
    coeff = (bern[0].min(axis=0), bern[1].max(axis=0))
    cs, ss = iv.trig_intervals(odd, count)
    ce, _ = iv.trig_intervals(even, count)
    one = iv.exact(np.ones((1, count)))
    cz = tuple(np.concatenate((one[i], ce[i])) for i in range(2))
    charts = ((slice(0, 32), cs), (slice(32, 64), ss), (slice(64, None), cz))
    delta, center = CoreLiftIntervals(data, count).all_boxes()
    for first in range(0, len(knots) - 1, 16):
        end = min(first + 16, len(knots) - 1)
        xyz = [iv.linear_field((coeff[0][idx, first:end], coeff[1][idx, first:end]), basis)
               for idx, basis in charts]
        if knots[first] < float(data["lift_width"]):
            weights = lift_weights(knots[first:end], knots[first+1:end+1],
                                   float(data["lift_width"]), 0)
            for i in range(3):
                for j in range(3):
                    arc = (delta[0][0, j, None, :, i], delta[1][0, j, None, :, i])
                    weight = (weights[0][:, j, None], weights[1][:, j, None])
                    xyz[i] = iv.add(xyz[i], iv.mul(weight, arc))
        assert all(np.all(np.isfinite(arr)) for coord in xyz for arr in coord)
        yield xyz, center


def run_q20(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == TENSOR_SHA
    count = 512
    with np.load(path) as data:
        core = [Q(float(value)) for value in data["core_coefficients"]]
        gap = 2 * sum(core[::2], Q())
        center_x = iv.exact(1.0)
        for value in data["core_coefficients"]:
            center_x = iv.add(center_x, iv.exact(value))
        radius = np.zeros(81)
        distance = np.full(81, np.inf)
        for (x, y, z), center in tensor_ranges(data, count):
            abs_y = (np.maximum(0, np.maximum(y[0], -y[1])),
                     np.maximum(abs(y[0]), abs(y[1])))
            horizontal_gap = iv.add(iv.square(x), iv.square(iv.sub(abs_y, center_x)))
            horizontal_radius = iv.add(iv.square(x), iv.square(y))
            for i in range(81):
                shifted_z_squared = iv.square(iv.add(z, iv.exact(i / 256)))
                w = iv.add(horizontal_gap, shifted_z_squared)
                r = iv.add(horizontal_radius, shifted_z_squared)
                lower = iv.sqrt((np.maximum(w[0], 0), w[1]))[0].min()
                upper = iv.sqrt((np.maximum(r[0], 0), r[1]))[1].max()
                distance[i] = min(distance[i], lower)
                radius[i] = max(radius[i], upper)
    assert Q(distance[24]) > Q(".39954818") and Q(radius[24]) < Q("1.58446783")
    assert 1 + sum(map(abs, core), Q()) < Q("1.205")
    cases = []
    for error, tail_radius, tail_z, Dstar, held_ratio in (
        (".0025", "1.38236", "1.20019", "3.174", ".12425"),
        (".0105", "1.41775", "1.16392", "3.190", ".11861"),
    ):
        e = Q(error)
        choices = []
        for i in range(81):
            h = Q(i, 256)
            D = 2 * max(Q(radius[i]) + e, Q(tail_radius) + h, Q("1.205") + e + h)
            held = min(Q(distance[i])-2*e, gap-2*e, Q(tail_z)+h)
            choices.append(held/D)
        assert max(range(81), key=choices.__getitem__) == 24
        D = 2*(Q(radius[24]) + e)
        h = Q(3, 32)
        assert D / 2 > max(Q(tail_radius) + h, Q("1.205") + e + h)
        assert D < Q(Dstar) and choices[24] > Q(held_ratio)
        cases.append(dict(prefix_error=error, best_in_scanned_grid=24,
                          D_upper=str(D), held_ratio_lower=str(choices[24]),
                          sufficient_old_reach=str(Q(".03")*Q(Dstar))))
    # A different complete meridian can be consumed through scalar physical bounds.
    e, h, D = Q(".037"), Q(3, 32), Q("3.243")
    point_gap = min(Q(distance[24])-2*e, gap-2*e, Q(".98")+h)
    assert 2*(Q(radius[24])+e) < D and 2*(Q("1.205")+e+h) < D
    assert point_gap / D > Q(".10033")
    ports = []
    for L, lower_xy, low_z, high_z, max_gradient, normal, deviation in [
        (".31", ".26", "1.22", "1.32", ".9", ".435", ".17"),
        (".38", ".34", "1.15", "1.30", ".88", ".474", ".17"),
    ]:
        length, xy, low, high, gamma, nz, B = map(Q, (L, lower_xy, low_z, high_z,
                                                      max_gradient, normal, deviation))
        assert length**2-xy**2 < B**2 and 1-gamma**2 > nz**2
        assert low-B >= Q(".98")
        assert length**2+(high+B+h)**2 < (D/2)**2
        support = (low-B)*nz-length*gamma
        assert support > Q(".03")*D
        ports.append(dict(length=L, cut_minimum_xy=lower_xy, support_lower=str(support)))
    generalized = dict(prefix_one_sided_error=str(e), half_column=str(h),
                       whole_diameter_upper=str(D), held_ratio_lower=str(point_gap/D),
                       sufficient_old_reach=str(Q(".03")*D), alternative_ports=ports)
    return dict(wider_window=generalized,tensor_sha256=TENSOR_SHA, boxes=1647*count,
                brackets=center["validated_inverse_brackets"],
                quarter_turn_core_gap=str(gap), cases=cases,
                widths=[dict(h_index=i, witness_lower=float(distance[i]), radius_upper=float(radius[i]))
                        for i in range(81)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tensor", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    flags = parser.parse_args()
    result = {"q20": run_q20(flags.tensor), "m3": m3_closed()}
    flags.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
