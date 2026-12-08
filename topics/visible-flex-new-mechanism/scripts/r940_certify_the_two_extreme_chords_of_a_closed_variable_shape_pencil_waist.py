"""Directed bounds for the complete closed waist and its two attached cap envelopes."""
from fractions import Fraction
import argparse
import json

from flint import arb, ctx


def number(value):
    fraction = Fraction(str(value))
    return arb(fraction.numerator) / fraction.denominator


def point_norm(x, y):
    return (x * x + y * y).sqrt()


def bound_value(value, upper=True):
    return str(value.upper() if upper else value.lower())


def evaluate_phase(t, n, big_angle, link):
    x = arb(0)
    y = arb(0)
    angle = arb(0)
    points = []
    half_turn = arb.pi() / 2
    for v in (1, -1):
        a = v * t
        for i in range(n):
            points.append((x, y))
            mid = (arb(i) + number("1/2")) / n
            w = (2 * (1 + 19 * mid) ** 2 - 401) / 399
            delta = half_turn * (1 + a).sqrt() * (1 + w) / (
                (1 + a * w).sqrt() + (1 - a).sqrt()
            )
            heading = angle + delta
            x += (big_angle / n) * heading.cos()
            y += (big_angle / n) * heading.sin()
        angle += 2 * half_turn * (1 + a).sqrt() / (
            (1 + a).sqrt() + (1 - a).sqrt()
        )
        points.append((x, y))
        x += link * angle.cos()
        y += link * angle.sin()
    points.append((x, y))
    return [point_norm(2 * px - x, 2 * py - y) for px, py in points]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("config")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    with open(args.config, encoding="utf8") as source:
        cfg = json.load(source)
    n = int(cfg["midpoint_cells_per_bend"])
    if n <= 0 or n % 2:
        raise ValueError("The marked opposite pair requires an even cell count")
    ctx.prec = int(cfg["precision_bits"])
    # Keep the linear formula for U exact for this particular ratio of 20.
    tmax = number("399/401")
    tlast = number("49/50")
    big_angle = 20 * arb.pi() / 21
    link = number("5/4")
    epsilon = number("1/500")
    q0 = evaluate_phase(-tmax, n, big_angle, link)
    q1 = evaluate_phase(tlast, n, big_angle, link)

    # On each true arc the unit tangent has arclength Lipschitz norm <= 1.
    # A midpoint panel of length h contributes at most h^2/4 to position.
    # Any point in the first half and the halfperiod displacement each
    # accumulate at most two arcs; a doubled centered chord uses three.
    integration = 6 * big_angle ** 2 / (4 * n)
    # At equal arclength parameter lambda on the ideal curve the smoothed
    # trace adds <= epsilon per arc; the same three-position estimate applies.
    smoothing = 6 * epsilon
    # A nonstationary point is within h/2 arclength of an arc endpoint.
    # Along a straight link the norm of an affine position is convex.
    transverse_diameter = max(x.upper() for x in q0) + integration + smoothing + big_angle / n
    chord_gain = (q1[n // 2] - q0[n // 2]) / 2 - integration - smoothing
    outward_drift = number("1/50")
    full_height = number("11/4")
    whole_diameter = ((transverse_diameter + 2 * outward_drift) ** 2 + full_height ** 2).sqrt()
    tube = number("41/50")
    gates = {
        "transverse_diameter_upper_below_7_36": transverse_diameter < number("7.36"),
        "whole_initial_diameter_upper_below_7_9": whole_diameter < number("7.9"),
        "split_pair_registration_lower_above_2_48": chord_gain > number("2.48"),
        "same_terminal_pair_above_three_tenths_D0": chord_gain > number("3/10") * whole_diameter,
        "continuous_tube_above_one_tenth_D0": tube > whole_diameter / 10,
    }
    result = {
        "precision_bits": ctx.prec, "midpoint_cells_per_bend": n,
        "ideal_point_checks_per_phase": len(q0),
        "per_chord_midpoint_error_upper": bound_value(integration),
        "per_chord_smoothing_error_upper": bound_value(smoothing),
        "true_first_waist_diameter_upper": bound_value(transverse_diameter),
        "true_whole_initial_diameter_upper": bound_value(whole_diameter),
        "same_material_pair_motion_lower": bound_value(chord_gain, False),
        "true_common_tube_lower": "41/50",
        "lower_ratio_mat_over_D0": bound_value(chord_gain / whole_diameter, False),
        "lower_ratio_reach_over_D0": bound_value(tube / whole_diameter, False),
        "gates": gates,
    }
    with open(args.out, "w", encoding="utf8") as output:
        json.dump(result, output, indent=2)
    print("R940_ACTUAL_CLOSED_PENCIL_WAIST", json.dumps(result))
    if not all(gates.values()):
        raise RuntimeError("directed threshold was not separated")


if __name__ == "__main__":
    main()
