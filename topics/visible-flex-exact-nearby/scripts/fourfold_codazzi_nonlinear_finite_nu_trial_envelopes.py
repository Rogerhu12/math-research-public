"""Exact Bernstein/Wiener physical envelopes of the frozen NP septic.

Each of the four original binary64 arrays is a table of *exact dyadic
choices*. This consumer takes their already checked bytes as input and
bounds the two raw physical components and their moving-angle derivatives
in the original phi chart everywhere on the rational mesh. The phi-to-theta
coordinate conversion and the resulting material-angle Sobolev norms are
separate operations.
"""
from fractions import Fraction
from hashlib import sha256
from itertools import repeat
from math import comb, factorial, isfinite, isqrt, lcm
from pathlib import Path
from struct import Struct
import json

HEAD = 96
DIMENSION = 2 * HEAD + 1
ROW = Struct("<" + "d" * DIMENSION)
SCALE = 1 << 76
SQRT2_UP = Fraction(14142135623730951, 10**16)
NAMES = ("odd", "even", "odd_phi", "even_phi", "pair", "pair_phi", "mean")
PRODUCTS = ("pair_squared", "pair_times_pair_phi", "pair_squared_times_pair_phi",
            "pair_phi_squared", "pair_cubed")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       allow_nan=False, ensure_ascii=False) + "\n").encode()


def ceil_div(numerator, denominator):
    return -((-numerator) // denominator)


def scaled_upper(value):
    return ceil_div(value.numerator * SCALE, value.denominator)


def hypot_upper(x, y):
    square = x*x + y*y
    root = isqrt(square)
    return root if root*root == square else root + 1


def endpoint_controls(jets, step, orientation):
    """B_0..B_3 or B_7..B_4 in one shared exact integer denominator."""
    require(len(jets) == 4 and all(len(row) == DIMENSION for row in jets),
            "four full derivatives at one endpoint")
    data = [[value.as_integer_ratio() for value in row] for row in jets]
    dyadic = max(den for row in data for _, den in row)
    numerators = [[num * (dyadic // den) for num, den in row] for row in data]
    weights = [(orientation * step)**j * factorial(7-j) / factorial(7)
               for j in range(4)]
    denominator = lcm(*(weight.denominator for weight in weights))
    coefficients = [int(weight * denominator) for weight in weights]
    for index in range(4):
        control = [0] * DIMENSION
        for j in range(index+1):
            factor = coefficients[j] * comb(index, j)
            control = [old + factor * add for old, add in zip(control, numerators[j])]
        yield control, denominator * dyadic


def physical_bounds(control, denominator):
    """All fields at this control in ordinary physical coordinates.

    The normalized nonconstant sine/cosine basis is sqrt(2)*sin/cos(4j phi).
    The mean is the physical constant mode and has zero angular derivative.
    """
    absolute = list(map(abs, control))
    first, mean, second = absolute[:HEAD], absolute[HEAD], absolute[HEAD+1:]
    wave = [4*j for j in range(1, HEAD+1)]

    def bound(modes, angular, constant=0):
        frequencies = wave if angular else repeat(1)
        weighted = sum(magnitude*n for magnitude, n in zip(modes, frequencies))
        upper = SQRT2_UP.numerator * weighted + SQRT2_UP.denominator * constant
        return ceil_div(SCALE * upper, SQRT2_UP.denominator * denominator)

    u, v = bound(first, False), bound(second, False, mean)
    du, dv = bound(first, True), bound(second, True)
    return (u, v, du, dv, hypot_upper(u, v), hypot_upper(du, dv),
            ceil_div(mean * SCALE, denominator))


def products(values):
    pair, derivative = values[4:6]
    return (ceil_div(pair**2, SCALE), ceil_div(pair*derivative, SCALE),
            ceil_div(pair**2 * derivative, SCALE**2), ceil_div(derivative**2, SCALE),
            ceil_div(pair**3, SCALE**2))


def original_nodes():
    end = Fraction(9, 50)
    return sorted({Fraction(k, 4096) for k in range(int(4096*end)+1)}
                  | {Fraction(1, 20), end})


def consume(private, receipts, emit):
    require(SQRT2_UP*SQRT2_UP > 2, "certified rational upper bound on sqrt(2)")
    nodes = original_nodes()
    require(len(nodes) == 740 and nodes[0] == 0 and nodes[-1] == Fraction(9, 50),
            "the original NP mesh")
    arrays = []
    for order, receipt in enumerate(receipts):
        path = Path(private) / ("original_NP_endpoint_derivative_%d.f64" % order)
        raw = path.read_bytes()
        require(receipt == {"derivative":order, "shape":[len(nodes), DIMENSION],
                            "bytes":len(nodes) * ROW.size, "sha256":sha256(raw).hexdigest()}
                and len(raw) == len(nodes)*ROW.size, "complete original array receipt")
        rows = list(ROW.iter_unpack(raw))
        require(all(isfinite(x) for row in rows for x in row), "finite endpoint jets")
        require(all(x == 0 for x in rows[-1]), "frozen zero terminal jet")
        arrays.append(rows)
    require(len(arrays) == 4, "all four arrays")
    names = NAMES + PRODUCTS
    maxima = [0] * len(names)
    integrals = [Fraction(0)] * len(names)
    window_sums = {name: [Fraction(0)] * len(names) for name in ("prefix", "bump")}
    line_hash = sha256()
    for i, (left, right) in enumerate(zip(nodes, nodes[1:])):
        step = right-left
        require(0 < step <= Fraction(1,4096) and not left < Fraction(1,20) < right,
                "unbroken original certification window")
        row_bounds = [0] * len(NAMES)
        for endpoint, sign in ((i, 1), (i+1, -1)):
            jets = [order[endpoint] for order in arrays]
            for control, denominator in endpoint_controls(jets, step, sign):
                values = physical_bounds(control, denominator)
                row_bounds = list(map(max, row_bounds, values))
        row_bounds.extend(products(row_bounds))
        key = "prefix" if right <= Fraction(1,20) else "bump"
        for j, value in enumerate(row_bounds):
            maxima[j] = max(maxima[j], value)
            integrals[j] += step * value
            window_sums[key][j] += step * value
        record = {"cell":i, "interval":[str(left),str(right)], "upper":row_bounds}
        line_hash.update(canonical(record))
        emit("WINDOW", record)
    for j in range(len(names)):
        require(window_sums["prefix"][j] + window_sums["bump"][j] == integrals[j],
                "both closed radial windows cover the whole integral")
    summary = {"denominator":str(SCALE), "fields":names, "cells":len(nodes)-1,
               "maximum_numerators":maxima,
               "integral_numerators":[ceil_div(x.numerator,x.denominator) for x in integrals],
               "window_integral_numerators":{
                   k:[ceil_div(x.numerator,x.denominator) for x in sums]
                   for k,sums in window_sums.items()},
               "original_array_receipts":receipts, "window_rows_sha256":line_hash.hexdigest(),
               "mesh_sha256":sha256(canonical(list(map(str,nodes)))).hexdigest()}
    emit("SUMMARY", summary)
    return summary
