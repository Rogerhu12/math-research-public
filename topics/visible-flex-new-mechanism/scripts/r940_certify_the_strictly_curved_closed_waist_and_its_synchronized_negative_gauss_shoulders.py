"""Enclose all actual chords of the paired positive-curvature control."""
import argparse
import json
from fractions import Fraction
from math import comb

from flint import arb, ctx


def rat(word):
    p = Fraction(str(word))
    return arb(p.numerator) / p.denominator


def hull(a, b):
    return arb((a + b) / 2, (b - a).abs_upper() / 2)


def read_value(x, up):
    return str(x.upper() if up else x.lower())


def build_chart(n):
    eta = Fraction(1, 4000)
    extent = 1 - 2 * eta
    coefficients = [(-1) ** j * comb(5, j) for j in range(6)]
    norm = sum(Fraction(2 * c, 2 * j + 1) for j, c in enumerate(coefficients))

    def smoothed_positive(r):
        if r <= -eta:
            return Fraction(0)
        if r >= eta:
            return r
        x = r / eta
        total = Fraction(0)
        for j, c in enumerate(coefficients):
            total += c * (
                x * (x ** (2 * j + 1) + 1) / (2 * j + 1)
                - (x ** (2 * j + 2) - 1) / (2 * j + 2)
            )
        return eta * total / norm

    chart = []
    for i in range(n + 1):
        x = -1 + Fraction(2 * i, n)
        d = extent * (
            smoothed_positive(x + extent)
            - 2 * smoothed_positive(x)
            + smoothed_positive(x - extent)
        )
        uv = (x - d, x + d)
        chart.append(tuple(arb(q.numerator) / q.denominator for q in uv))
    return chart


def radius(x, y, t):
    return ((1 + t * y) / (1 + t * x)).sqrt()


def solve(chart, t, tmax, omega, link):
    c = (arb.pi() - 2 * omega * link) / 4
    angle = arb(0)
    x = arb(0)
    y = arb(0)
    points = []
    longest_cell = arb(0)
    for branch in range(2):
        extreme = tmax if branch == 0 else -tmax
        for first, second in zip(chart[:-1], chart[1:]):
            points.append((x, y))
            u = hull(first[branch], second[branch])
            v = hull(first[1 - branch], second[1 - branch])
            du = second[branch] - first[branch]
            if not du > 0:
                raise ArithmeticError(f"Nonpositive clock increment on branch {branch}, cell {len(points)}: {du}")
            step = c * du * radius(u, v, extreme)
            turn = c * du * radius(u, v, t)
            range_angle = hull(angle, angle + turn)
            x += step * range_angle.cos()
            y += step * range_angle.sin()
            longest_cell = max(longest_cell, step.upper())
            angle += turn
        points.append((x, y))
        total = omega * link
        # The heading error enters one common link tangent; do not subtract
        # two independently enclosed endpoint sinuses at small omega.
        length = 2 * (total / 2).sin() / omega
        x += length * (angle + total / 2).cos()
        y += length * (angle + total / 2).sin()
        angle += total
    points.append((x, y))
    return [((2*a-x)**2 + (2*b-y)**2).sqrt() for a,b in points], longest_cell


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("config")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    with open(args.config, encoding="utf8") as src:
        config = json.load(src)
    n = config["cells_each_bend"]
    if n % 25:
        raise ValueError("The material witness is the clock fraction 16/25")
    ctx.prec = config["precision_bits"]
    tmax, omega, link = rat("399/401"), rat("1/100"), rat("5/4")
    chart = build_chart(n)
    first, cell = solve(chart, -tmax, tmax, omega, link)
    last, _ = solve(chart, rat("49/50"), tmax, omega, link)
    taper = 6 * rat("1/500")
    # True link curvature is omega; distance from its endpoint chord
    # interpolant is at most omega L^2/8, doubled for opposite chords.
    diameter = max(x.upper() for x in first) + max(cell, omega * link**2 / 4) + taper
    q = n * 16 // 25
    displacement = (last[q] - first[q]) / 2 - taper
    D = ((diameter+rat("41/1000"))**2 + rat("291/100")**2).sqrt()
    # Two skins of drift <= 0.02; the extra .001 covers both exact
    # shoulders plus cutoffs for 0 <= l <= .08.
    rho = rat("41/50")
    Z, lam, kmin, M = rat("81/1000"), rat("3/200"), rat("1/40000"), arb(40010)
    J = (1 + lam**2 * Z**4 / 6).sqrt()
    Jl = lam**2 * Z**3 / 3
    beta = lam**2 * M * Z**3 / 3
    tau = lam * Z**2 / 2
    dx = lam**2 * M * Z**4 / 12
    es = J-1 + J*tau
    el = beta + rat("375/8")*dx
    # Smoothstep 10s^3-15s^4+6s^5 has |S'|<1.876, |S''|<5.774.
    eu = (es**2 + el**2).sqrt()
    min_metric = (1-eu)**2
    hss = J**2 + J*Jl
    hsl = Jl + J*lam*Z + rat("375/8")*es
    hll = (lam*Z)**2*M + 2*rat("375/8")*beta + arb(3610)*dx
    max_curvature = max(hss,hll) + hsl
    max_curvature /= min_metric
    dn = 2*(es+el+es*el)
    # The centered support of every waist oval is >=1 by its curvature
    # radius lower bound and central symmetry. |X| is bounded uniformly
    # by half its full perimeter plus the height.
    norm_x = arb(14)
    support = 1-rho-dx-dn*norm_x
    checks = {
        "uniform_mass_coordinates": M*M*(kmin*kmin-Jl*Jl)>J*J,
        "z_exits_after_008_arclength": Z/J>rat("8/100"),
        "normal_is_well_oriented": eu < rat("1/100"),
        "focal_both_signs": rho*max_curvature<1,
        "isotropic_inward_offset_support": support>0,
        "combined_shoulder_horizontal_drift": 2*dx < rat("1/1000"),
        "marked_motion_gt_3tenths": displacement>rat("3/10")*D,
        "whole_tube_gt_1tenth": rho>D/10,
    }
    out={"precision_bits":ctx.prec,"cells_each_bend":n,
         "initial_transverse_diameter_upper":read_value(diameter,True),
         "entire_initial_diameter_upper":read_value(D,True),
         "terminal_paired_motion_lower":read_value(displacement,False),
         "material_ratio_lower":read_value(displacement/D,False),
         "tube_ratio_lower":read_value(rho/D,False),
         "added_full_shoulder_abs_curvature_upper":read_value(max_curvature,True),
         "added_full_shoulder_flow_support_lower":read_value(support,False),
         "checks":checks}
    with open(args.out,"w",encoding="utf8") as dest:
        json.dump(out,dest,indent=2)
    print("R940_STRICT_CLOSED_PENCIL_SHOULDERS",json.dumps(out))
    if not all(checks.values()):
        raise ArithmeticError("complete gate did not separate")


if __name__=="__main__":
    main()
