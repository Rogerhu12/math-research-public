"""Directed rational comparisons for the full flat disk and adjacent rising bridge."""
import argparse
import hashlib
import json
import sys
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def mul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    while len(out) > 1 and not out[-1]:
        out.pop()
    return out


def affine(p, offset, scale):
    return [
        sum(p[i] * comb(i, j) * offset ** (i-j) * scale ** j
            for i in range(j, len(p))) for j in range(len(p))
    ]


def bernstein(p):
    n = len(p) - 1
    return [sum(p[k] * Q(comb(j, k), comb(n, k))
                for k in range(j + 1)) for j in range(n + 1)]


def sincos(x, odd):
    # Taylor through degree 18, bounded by sup |f^(19)| <= 1.
    center = sum((-1)**(k//2) * x**k / factorial(k)
                 for k in range(1 if odd else 0, 19, 2))
    error = abs(x)**19 / factorial(19)
    return center - error, center + error


def main():
    args = argparse.ArgumentParser()
    args.add_argument("parameters", type=Path)
    args.add_argument("material", type=Path)
    cli = args.parse_args()
    cfg = json.loads(cli.parameters.read_bytes())
    parent = json.loads(cli.material.read_bytes())
    desc = parent["material_descriptor"]
    raw = json.dumps(desc, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    fixed = hashlib.sha256(raw).hexdigest()
    require(fixed == parent["fixed"] == cfg["fixed"], "wrong material")
    require(desc["port"] == ["1/80", "1/400", "1/640"], "different hard end")
    r = Q(desc["return_at_bridge"])
    plateau = Q(desc["bridge_plateau"])
    cr = Q(desc["bridge_speed"])
    tau = Q(51, 500)
    require(Q("1.3343") < r < Q("1.335"), "return radius bounds")
    require(0 < plateau-r < Q(".023"), "entire positive gain")
    pieces = [(Q(a), Q(b), list(map(Q, v)), list(map(Q, g)))
              for a, b, v, g in desc["right_polynomials"]]
    start = Q(desc["right_start"])
    require(start == Q(".6") == pieces[0][0] and cr > Q("2.86"), "right start or speed")
    require(len(pieces) == 3 and pieces[0][3] == [0], "plateau then two ramp pieces")
    ys, j = pieces[1][0], pieces[-1][1]
    require(Q(".97") < j < 1 and start < ys < j, "wrong radial range")
    delta = Q(0)
    previous = start
    for i, (a, b, speed, gain) in enumerate(pieces):
        require(start <= a < b <= j and a == previous, "right segments do not cover")
        previous = b
        require(min(bernstein(speed)) >= cr, "speed bound")
        if i:
            ramp = affine([0, 0, 0, 0, 35, -84, 70, -20], (a-ys)/(j-ys), (b-a)/(j-ys))
            require(mul(speed, ramp) == mul(gain, [Q(1)]), "gain is not the derivative of the expected radius")
        delta += (b-a) * sum(value/Q(k+1) for k, value in enumerate(gain))
    require(delta == plateau-r, "radius integral")
    require(cr*(j-start) > Q(".05"), "insufficient geodesic length")
    separation_squared = 4 * (r*r - Q(".4")**2 + (Q(47,40)-Q(".4")/400)**2)
    require(Q(3,100)**2 * separation_squared > tau*tau, "relative reach budget")

    # u=2 acos(.8/r), w=2 acos(.53/r), v=2 asin(.31/r), all in (0,pi).
    require(sincos(Q(".92"), False)[0] > Q(".80")/r, "u > 1.84")
    require(sincos(Q(".93"), False)[1] < Q(".80")/r, "u < 1.86")
    require(sincos(Q("1.165"), False)[1] < Q(".53")/r, "w < 2.33")
    require(sincos(Q(".24"), True)[0] > Q(".31")/r, "v < .48")
    sf = sincos(Q("1.86"), True)[0]
    require(sf > Q(".95"), "sin(1.86)")
    segment_sum = 2 * (Q("1.86")-sf + Q(".49")**3/6 + Q(".48")**3/6)
    pi_lower = Q("3.14")
    avg = (Q(1,400)+Q(1,640))/pi_lower + Q("1.335")*segment_sum/(4*pi_lower*tau)
    require(avg < 2, "boundary curvature budget")
    x = Q(1,2)
    require(tau*(x-x**3/3+x**5/5) < Q(".05"), "test distance exceeds available length")
    require(5 > (2+Q(".024")/tau)**2, "lower circumference increment")
    print(json.dumps({
        "fixed": fixed, "exact_material": True, "prescribed_hard_patches": True,
        "all_return_fillings": True, "gain_interval": ["0", ".023"],
        "r_interval": ["1.3343", "1.335"], "relative_reach_lower": str(tau),
        "curvature_mean_upper": str(avg), "required_gain_strictly_above": ".024",
        "excluded_exact_C2_at_relative_reach": True,
        "excluded_finite_relative_Gram_error_1e_6": False
    }, indent=2))


if __name__ == "__main__":
    main()
