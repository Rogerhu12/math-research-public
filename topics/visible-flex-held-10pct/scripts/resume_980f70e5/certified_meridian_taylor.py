#!/usr/bin/env python3
"""R277: the original two-turn meridian, with rational polynomial enclosures.

No floating quadrature, fitted radius, mpmath, or external package is used.
The JSON metadata numbers define their original binary64 rational words.
All subsequent operations use integers, Fractions, and outward intervals.

Main interface: Meridian().enclose(left, right, degree=14, max_width=None).
Each cell uses t=(ell-left)/(right-left). The three coefficient lists describe
r, d r/d ell, d^2 r/d ell^2, not derivatives in t. They come from one radius
Taylor polynomial. A knot_band has alternative analytic branches; it is NOT
asserted to be a single polynomial across the true C2 breakpoint.

Use coordinate='material' only for the fixed original material coordinate s.
Then the returned derivatives are with respect to s, and the radial metric
coefficient is h'(s)^2. The arc interface has radial coefficient exactly 1.
Generated coefficient packets are calculation artifacts and do not enter git.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cached_property
from hashlib import sha256
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import json
import sys
import time

# A degree-70 composition on a 2^-220 knot band has exact denominators longer
# than CPython's default decimal-string cap. These are generated integers.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

BITS = 320
SCALE = 1 << BITS
ANCHOR_DEGREE = 128
KNOT_BITS = 220
FIXED_SHA = "8653df55c241b30f7bab14d0441816e6e0b60a20d4eb296ec9ea8e80c5a1b77b"
PHYSICAL_SHA = "83686ff61f197e6f0eb7e41e383d18197f0573e98b4227aed56036d105951870"
BOUND_CUT = F.from_float(1.5949426040405668)


def ceildiv(a: int, b: int) -> int:
    assert b > 0
    return -((-a) // b)


def rational(x) -> F:
    """Reject implicit binary floats in query endpoints; accept exact JSON pairs."""
    if isinstance(x, F):
        return x
    if isinstance(x, int):
        return F(x)
    if isinstance(x, str):
        return F(x)
    if isinstance(x, (list, tuple)) and len(x) == 2:
        return F(int(x[0]), int(x[1]))
    raise TypeError("An endpoint must be an exact rational, string, or [num,den].")


def pair(x: F):
    x = F(x)
    return [str(x.numerator), str(x.denominator)]


@dataclass(frozen=True)
class I:
    lo: int
    hi: int

    def __post_init__(self):
        assert self.lo <= self.hi

    @staticmethod
    def of(x):
        if isinstance(x, I):
            return x
        x = rational(x)
        return I(x.numerator * SCALE // x.denominator,
                 ceildiv(x.numerator * SCALE, x.denominator))

    @staticmethod
    def interval(a, b):
        a, b = rational(a), rational(b)
        assert a <= b
        return I(I.of(a).lo, I.of(b).hi)

    @staticmethod
    def hull(xs):
        xs = list(xs)
        assert xs
        return I(min(x.lo for x in xs), max(x.hi for x in xs))

    def __add__(self, other):
        other = I.of(other)
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-I.of(other))

    def __rsub__(self, other):
        return I.of(other) + (-self)

    def __mul__(self, other):
        other = I.of(other)
        vals = [self.lo * other.lo, self.lo * other.hi,
                self.hi * other.lo, self.hi * other.hi]
        return I(min(vals) // SCALE, ceildiv(max(vals), SCALE))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = I.of(other)
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError("interval denominator contains zero")
        if other.hi < 0:
            return (-self) / (-other)
        vals = [F(a * SCALE, b) for a in (self.lo, self.hi)
                for b in (other.lo, other.hi)]
        low, high = min(vals), max(vals)
        return I(low.numerator // low.denominator,
                 ceildiv(high.numerator, high.denominator))

    def __rtruediv__(self, other):
        return I.of(other) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        if n == 0:
            return I.of(1)
        if n % 2 == 0:
            vals = [self.lo ** n, self.hi ** n]
            den = SCALE ** (n - 1)
            return I(0 if self.lo <= 0 <= self.hi else min(vals) // den,
                     ceildiv(max(vals), den))
        den = SCALE ** (n - 1)
        return I(self.lo ** n // den, ceildiv(self.hi ** n, den))

    def sqrt(self):
        assert self.lo >= 0
        low = isqrt(self.lo * SCALE)
        high = isqrt(self.hi * SCALE)
        if high * high < self.hi * SCALE:
            high += 1
        return I(low, high)

    def lower(self):
        return F(self.lo, SCALE)

    def upper(self):
        return F(self.hi, SCALE)

    def bound(self):
        return F(max(abs(self.lo), abs(self.hi)), SCALE)

    def widen(self, error):
        error = rational(error)
        assert error >= 0
        n = ceildiv(error.numerator * SCALE, error.denominator)
        return I(self.lo - n, self.hi + n)

    def exact_zero(self):
        return self.lo == self.hi == 0

    def encode(self, scale=F(1)):
        """Exact rational rescaling; no tiny-cell coefficients are rounded away."""
        scale = rational(scale)
        assert scale >= 0
        low, high = self.lo * scale.numerator, self.hi * scale.numerator
        den = SCALE * scale.denominator
        common = gcd(gcd(abs(low), abs(high)), den)
        return {"lo": str(low // common), "hi": str(high // common),
                "den": str(den // common)}


def atan_positive(x: F) -> I:
    """Alternating real atan series, with exact rational remainder."""
    x = rational(x)
    assert 0 <= x < 1
    power, total, k = x, F(0), 0
    tolerance = F(1, 1 << (BITS + 24))
    while power / (2 * k + 1) > tolerance:
        total += (-1 if k % 2 else 1) * power / (2 * k + 1)
        power *= x * x
        k += 1
    remainder = power / (2 * k + 1)
    return (I.interval(total - remainder, total) if k % 2
            else I.interval(total, total + remainder))


def sincos(x: I):
    """Real Taylor formula; derivative magnitudes are at most one."""
    nterms = 72
    xx = x * x
    st, ct = x, I.of(1)
    sine, cosine = st, ct
    for k in range(1, nterms):
        st = -st * xx / ((2 * k) * (2 * k + 1))
        ct = -ct * xx / ((2 * k - 1) * (2 * k))
        sine, cosine = sine + st, cosine + ct
    sine = sine.widen(x.bound() ** (2 * nterms + 1) / factorial(2 * nterms + 1))
    cosine = cosine.widen(x.bound() ** (2 * nterms) / factorial(2 * nterms))
    sine = I(max(sine.lo, -SCALE), min(sine.hi, SCALE))
    cosine = I(max(cosine.lo, -SCALE), min(cosine.hi, SCALE))
    return sine, cosine


def sine_coefficients(angle, p, q, degree):
    """Coefficients of sin(angle+p*x+q*x^2/2), through x^(degree-1)."""
    sine, cosine = sincos(angle)
    ss, cc = [sine], [cosine]
    for n in range(degree - 1):
        previous_s = ss[n - 1] if n else I.of(0)
        previous_c = cc[n - 1] if n else I.of(0)
        ss.append((p * cc[n] + q * previous_c) / (n + 1))
        cc.append((-p * ss[n] - q * previous_s) / (n + 1))
    return ss


def derivative_majorant(degree, P: F, Q: F) -> F:
    """B_d bounds |(d/dx)^d sin(theta(x))|/d!, not the unnormalised derivative.

    B_0=1, B_1=P, n B_n=P B_(n-1)+Q B_(n-2).
    Here P bounds |theta'| on the whole Taylor segment and Q bounds |theta''|.
    """
    assert P >= 0 and Q >= 0
    if degree == 0:
        return F(1)
    p, q = I.of(P), I.of(Q)
    previous, current = I.of(1), p
    for n in range(2, degree + 1):
        previous, current = current, (p * current + q * previous) / n
    return current.upper()


def poly_value(coefficients, x):
    out = I.of(0)
    for c in reversed(coefficients):
        out = out * x + c
    return out


def poly_derivative(coefficients):
    return [i * c for i, c in enumerate(coefficients) if i] or [I.of(0)]


def poly_add(a, b):
    out = [I.of(0)] * max(len(a), len(b))
    for j, c in enumerate(a):
        out[j] = out[j] + c
    for j, c in enumerate(b):
        out[j] = out[j] + c
    return out


def poly_multiply(a, b):
    out = [I.of(0)] * (len(a) + len(b) - 1)
    for j, u in enumerate(a):
        for k, v in enumerate(b):
            out[j + k] = out[j + k] + u * v
    return out


def poly_compose(a, b):
    out = [I.of(0)]
    for c in reversed(a):
        out = poly_add(poly_multiply(out, b), [c])
    while len(out) > 1 and out[-1].exact_zero():
        out.pop()
    return out


def poly_shift(a, center: F):
    center = I.of(center)
    return [sum((a[k] * comb(k, j) * center ** (k - j)
                 for k in range(j, len(a))), I.of(0)) for j in range(len(a))]


def dyadic_hull(a: F, b: F, bits=KNOT_BITS):
    unit = 1 << bits
    return (F(a.numerator * unit // a.denominator, unit),
            F(ceildiv(b.numerator * unit, b.denominator), unit))


class Meridian:
    def __init__(self, parameters=None):
        parameters = (Path(parameters) if parameters else
                      Path(__file__).resolve().parent / "parameters" / "keep-shoulder")
        fixed_bytes = (parameters / "fixed-target.json").read_bytes()
        physical_bytes = (parameters / "physical.json").read_bytes()
        assert sha256(fixed_bytes).hexdigest() == FIXED_SHA
        assert sha256(physical_bytes).hexdigest() == PHYSICAL_SHA
        fixed = json.loads(fixed_bytes)
        physical = json.loads(physical_bytes)["profile"]
        word = lambda x: I.of(F.from_float(x))
        self.R = word(fixed["physical_cut"]["radius"])
        self.W = word(fixed["physical_cut"]["backgroundSlope"])
        self.peak = word(fixed["frozen_peak"])
        self.caps = [word(x) for x in fixed["turn_caps"]]
        self.beat = word(.1)
        self.pi = 16 * atan_positive(F(1, 5)) - 4 * atan_positive(F(1, 239))
        self.final = -self.pi / 2 + atan_positive(F.from_float(fixed["physical_cut"]["backgroundSlope"]))
        self.rate = -1 / (1 + self.W ** 2).sqrt()
        start, radius = I.of(0), I.of(1)
        rows = []
        names = ("first_acceleration", "first_constant", "first_deceleration",
                 "second_acceleration", "second_constant", "second_deceleration")
        for first, last, cap, sign in ((I.of(0), self.peak, self.caps[0], 1),
                                      (self.peak, self.final, self.caps[1], -1)):
            duration = sign * (last - first) / (cap * (1 - self.beat))
            angle = first
            specs = ((self.beat * duration, I.of(0), sign * cap / (self.beat * duration)),
                     ((1 - 2 * self.beat) * duration, sign * cap, I.of(0)),
                     (self.beat * duration, sign * cap, -sign * cap / (self.beat * duration)))
            for length, p, q in specs:
                assert length.lo > 0
                row = dict(index=len(rows), name=names[len(rows)], start=start,
                           end=start + length, radius=radius, angle=angle,
                           p=p, q=q, cap=cap)
                ss = sine_coefficients(angle, p, q, ANCHOR_DEGREE)
                row["primitive"] = [I.of(0)] + [c / (j + 1) for j, c in enumerate(ss)]
                radius = radius + self.primitive(row, length)
                angle = angle + p * length + q * length ** 2 / 2
                start = start + length
                rows.append(row)
        length = (self.R - radius) / self.rate
        assert length.lo > 0
        self.end = start + length
        rows.append(dict(index=6, name="terminal_cone", start=start, end=self.end,
                         radius=radius, angle=self.final, p=I.of(0), q=I.of(0),
                         cap=I.of(0), rate=self.rate))
        self.pieces = rows
        self.stored_end = F.from_float(physical["stored_domain_end"])
        self.saved_rs = word(physical["exact_terminal_atlas_rs"])
        assert physical["exact_terminal_atlas_rss"] == 0
        self.lam = self.end / self.stored_end
        self.delta = self.saved_rs / self.rate - self.lam
        self.hp = self.lam + self.delta * I.interval(F(-64, 125), F(1))
        assert self.hp.lower() > F(999999999, 10 ** 9)
        assert self.hp.upper() < F(1000000001, 10 ** 9)
        L = I.of(self.stored_end)
        self.hpoly = [I.of(0), self.lam, I.of(0), -4 * self.delta / L ** 2,
                      7 * self.delta / L ** 3, -3 * self.delta / L ** 4]

    @staticmethod
    def primitive(row, u):
        magnitude = u.bound()
        P = row["p"].bound() + row["q"].bound() * magnitude
        B = derivative_majorant(ANCHOR_DEGREE, P, row["q"].bound())
        error = B * magnitude ** (ANCHOR_DEGREE + 1) / (ANCHOR_DEGREE + 1)
        return poly_value(row["primitive"], u).widen(error)

    def physical_taylor(self, row, left, degree):
        """Physical-offset coefficients at the exact rational left endpoint."""
        u = I.of(left) - row["start"]
        if row["index"] == 6:
            return [row["radius"] + u * self.rate, self.rate] + [I.of(0)] * (degree - 1)
        angle = row["angle"] + row["p"] * u + row["q"] * u ** 2 / 2
        p = row["p"] + row["q"] * u
        ss = sine_coefficients(angle, p, row["q"], degree)
        radius = row["radius"] + self.primitive(row, u)
        return [radius] + [c / (j + 1) for j, c in enumerate(ss)]

    def physical_remainders(self, row, center, extent, degree):
        if row["index"] == 6:
            return {"r": F(0), "rp": F(0), "rpp": F(0)}, F(0)
        u = I.of(center) - row["start"]
        P = (row["p"] + row["q"] * u).bound() + row["q"].bound() * extent
        B = derivative_majorant(degree, P, row["q"].bound())
        return {"r": B * extent ** (degree + 1) / (degree + 1),
                "rp": B * extent ** degree,
                "rpp": degree * B * extent ** (degree - 1)}, B

    def coordinate_jets(self, s):
        s = s if isinstance(s, I) else I.of(s)
        hp = poly_derivative(self.hpoly)
        return poly_value(self.hpoly, s), poly_value(hp, s), poly_value(poly_derivative(hp), s)

    @cached_property
    def arc_knots(self):
        return [dyadic_hull(row["start"].lower(), row["start"].upper())
                for row in self.pieces[1:]]

    @cached_property
    def material_knots(self):
        answer = []
        for row in self.pieces[1:]:
            target = row["start"]
            low, high = F(0), self.stored_end
            while high - low > F(1, 1 << (KNOT_BITS + 4)):
                mid = (low + high) / 2
                value = self.coordinate_jets(mid)[0]
                if value.hi < target.lo:
                    low = mid
                elif value.lo > target.hi:
                    high = mid
                else:
                    correction = (target - value) / self.hp
                    low = max(low, mid + correction.lower())
                    high = min(high, mid + correction.upper())
                    assert low <= high
            answer.append(dyadic_hull(low, high))
        return answer

    @staticmethod
    def encode_polynomials(coefficients, width):
        out = {}
        for name in ("r", "rp", "rpp"):
            out[name] = [c.encode(width ** j) for j, c in enumerate(coefficients)]
            coefficients = poly_derivative(coefficients)
        return out

    def cell(self, left, right, degree=14, coordinate="arc"):
        left, right = rational(left), rational(right)
        assert 0 <= left < right and degree >= 2
        width = right - left
        if coordinate == "arc":
            assert right <= self.end.lower()
            physical_left, physical_right = left, right
            center, extent = left, width
        elif coordinate == "material":
            assert right <= self.stored_end
            physical_left = self.coordinate_jets(left)[0].lower()
            physical_right = self.coordinate_jets(right)[0].upper()
            at_left = self.coordinate_jets(left)[0]
            center = (at_left.lower() + at_left.upper()) / 2
            extent = max(abs(physical_left - center), abs(physical_right - center))
        else:
            raise ValueError("coordinate must be arc or material")
        candidates = [row for row in self.pieces
                      if physical_right > row["start"].lower()
                      and physical_left < row["end"].upper()]
        assert candidates
        branches = []
        for row in candidates:
            coefficients = self.physical_taylor(row, center, degree)
            remainders, B = self.physical_remainders(row, center, extent, degree)
            if coordinate == "material":
                shift = poly_shift(self.hpoly, left)
                shift[0] = shift[0] - center
                coefficients = poly_compose(coefficients, shift)
                _, hp, hpp = self.coordinate_jets(I.interval(left, right))
                er, ep, epp = (remainders[k] for k in ("r", "rp", "rpp"))
                remainders = {"r": er, "rp": ep * hp.bound(),
                              "rpp": epp * hp.bound() ** 2 + ep * hpp.bound()}
            branch = dict(piece=row["index"], name=row["name"],
                          coefficients=self.encode_polynomials(coefficients, width),
                          remainders={k: pair(v) for k, v in remainders.items()},
                          normalized_sine_derivative_bound=pair(B),
                          physical_taylor_center=pair(center), physical_extent=pair(extent))
            branches.append(branch)
        return dict(left=pair(left), right=pair(right),
                    kind="ordinary" if len(branches) == 1 else "knot_band",
                    coordinate=coordinate, radius_taylor_degree=degree,
                    derivatives_in=coordinate, branches=branches)

    def enclose(self, left, right, degree=14, max_width=None, coordinate="arc"):
        """Cover exactly [left,right], splitting at rational bounds of TRUE knots.

        The alternatives on knot bands are full analytic continuations; a
        verifier must take a union/max over these branches, not choose one
        using a binary64 midpoint or reinterpret the band as one polynomial.
        """
        left, right = rational(left), rational(right)
        assert 0 <= left < right
        if coordinate == "arc":
            assert right <= self.end.lower()
            knots = self.arc_knots
        elif coordinate == "material":
            assert right <= self.stored_end
            knots = self.material_knots
        else:
            raise ValueError("coordinate must be arc or material")
        points = {left, right}
        for a, b in knots:
            if left < a < right:
                points.add(a)
            if left < b < right:
                points.add(b)
        points = sorted(points)
        output = []
        for a, b in zip(points, points[1:]):
            count = 1
            if max_width is not None:
                max_width = rational(max_width)
                assert max_width > 0
                ratio = (b - a) / max_width
                count = ceildiv(ratio.numerator, ratio.denominator)
            for j in range(count):
                aa = a + (b - a) * j / count
                bb = a + (b - a) * (j + 1) / count
                output.append(self.cell(aa, bb, degree, coordinate))
        assert rational(output[0]["left"]) == left
        assert rational(output[-1]["right"]) == right
        assert all(x["right"] == y["left"] for x, y in zip(output, output[1:]))
        return output

    def report(self):
        return dict(integer_interval_bits=BITS, anchor_radius_degree=ANCHOR_DEGREE,
                    knot_hull_bits=KNOT_BITS, fixed_sha256=FIXED_SHA,
                    physical_atlas_sha256=PHYSICAL_SHA, bound_cut=pair(BOUND_CUT),
                    physical_end=self.end.encode(), physical_terminal_rate=self.rate.encode(),
                    lambda_interval=self.lam.encode(), delta_interval=self.delta.encode(),
                    stored_domain_end=pair(self.stored_end),
                    material_hprime_bound=self.hp.encode(),
                    material_h_power_coefficients=[x.encode() for x in self.hpoly],
                    pieces=[dict(index=row["index"], name=row["name"],
                                 start=row["start"].encode(), end=row["end"].encode(),
                                 radius_at_start=row["radius"].encode(),
                                 angle_at_start=row["angle"].encode(),
                                 p=row["p"].encode(), q=row["q"].encode())
                            for row in self.pieces],
                    interpretation="arc: g=dell^2+r(ell)^2 du^2; material: g=h'(s)^2 ds^2+r(h(s))^2 du^2")


def coefficient_interval(row):
    return F(int(row["lo"]), int(row["den"])), F(int(row["hi"]), int(row["den"]))


def audit(profile):
    """Finite implementation checks, plus a full exact partition of [0,bound_cut]."""
    cells = profile.enclose(F(0), BOUND_CUT, max_width=F(1, 512))
    maxima = {key: F(0) for key in ("r", "rp", "rpp")}
    coefficient_radii = {key: F(0) for key in maxima}
    total_radii = {key: F(0) for key in maxima}
    kinds = {"ordinary": 0, "knot_band": 0}
    digest = sha256()
    for cell in cells:
        kinds[cell["kind"]] += 1
        h = rational(cell["right"]) - rational(cell["left"])
        for branch in cell["branches"]:
            rows = branch["coefficients"]
            for key in maxima:
                maxima[key] = max(maxima[key], rational(branch["remainders"][key]))
                coefficient_radius = sum((F(int(c["hi"]) - int(c["lo"]),
                                            2 * int(c["den"])) for c in rows[key]), F(0))
                coefficient_radii[key] = max(coefficient_radii[key], coefficient_radius)
                total_radii[key] = max(total_radii[key], coefficient_radius +
                                       rational(branch["remainders"][key]))
            for first, second in (("r", "rp"), ("rp", "rpp")):
                for j, c in enumerate(rows[second]):
                    u = coefficient_interval(rows[first][j + 1])
                    v = coefficient_interval(c)
                    assert v == tuple((j + 1) * x / h for x in u)
        digest.update(json.dumps(cell, sort_keys=True, separators=(",", ":")).encode() + b"\n")
    assert kinds["knot_band"] == 6
    assert total_radii["r"] < F("6.067e-36")
    assert total_radii["rp"] < F("4.874e-32")
    assert total_radii["rpp"] < F("3.654e-28")
    start = profile.cell(F(0), F(1, 512))["branches"][0]["coefficients"]
    assert coefficient_interval(start["r"][0]) == (F(1), F(1))
    assert coefficient_interval(start["rp"][0]) == (F(0), F(0))
    assert coefficient_interval(start["rpp"][0]) == (F(0), F(0))
    terminal = profile.cell(BOUND_CUT - F(1, 1024), BOUND_CUT)
    assert terminal["branches"][0]["piece"] == 6
    assert all(coefficient_interval(c) == (F(0), F(0))
               for c in terminal["branches"][0]["coefficients"]["rpp"])
    cut = profile.physical_taylor(profile.pieces[-1], BOUND_CUT, 14)[0]
    assert cut.lower() > F(".6156127417091887414")
    assert cut.upper() < F(".6156127417091895398")
    material = profile.enclose(BOUND_CUT - F(1, 1024), BOUND_CUT,
                               coordinate="material")
    assert material[0]["branches"][0]["piece"] == 6
    bands = [dict(left=x["left"], right=x["right"],
                  pieces=[b["piece"] for b in x["branches"]])
             for x in cells if x["kind"] == "knot_band"]
    assert all(rational(x["right"]) - rational(x["left"]) == F(1, 1 << KNOT_BITS)
               for x in bands)
    return dict(complete_partition=True, full_cells=len(cells), cell_kinds=kinds,
                full_cells_sha256=digest.hexdigest(),
                maximum_remainders={k: pair(v) for k, v in maxima.items()},
                maximum_remainder_decimal_display={k: float(v) for k, v in maxima.items()},
                maximum_coefficient_radius={k: pair(v) for k, v in coefficient_radii.items()},
                maximum_coefficient_radius_decimal_display={k: float(v) for k, v in coefficient_radii.items()},
                maximum_total_radius={k: pair(v) for k, v in total_radii.items()},
                maximum_total_radius_decimal_display={k: float(v) for k, v in total_radii.items()},
                all_derivative_coefficient_identities_exact=True,
                terminal_rpp_exactly_zero=True, original_R264_radius_interval_contains=True,
                radius_at_bound_cut=cut.encode(),
                radius_at_bound_cut_decimal_display=[float(cut.lower()), float(cut.upper())],
                knot_bands=bands,
                material_terminal_cell_sha256=sha256(json.dumps(material, sort_keys=True,
                    separators=(",", ":")).encode() + b"\n").hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--left", default="0")
    parser.add_argument("--right", default=str(BOUND_CUT))
    parser.add_argument("--degree", type=int, default=14)
    parser.add_argument("--max-width")
    parser.add_argument("--coordinate", choices=["arc", "material"], default="arc")
    parser.add_argument("--batch", type=Path)
    parser.add_argument("--audit", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    profile = Meridian()
    result = {"source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "profile": profile.report()}
    if args.audit:
        result["audit"] = audit(profile)
    else:
        requests = (json.loads(args.batch.read_text())["intervals"] if args.batch else
                    [dict(left=args.left, right=args.right)])
        result["requests"] = [dict(input=request, cells=profile.enclose(
            request["left"], request["right"], request.get("degree", args.degree),
            request.get("max_width", args.max_width),
            request.get("coordinate", args.coordinate))) for request in requests]
    args.out.write_text(json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n")
    print(json.dumps(dict(output=str(args.out), output_sha256=sha256(args.out.read_bytes()).hexdigest(),
                          source_sha256=result["source_sha256"], seconds=time.monotonic() - started,
                          audit=result.get("audit")), sort_keys=True))


if __name__ == "__main__":
    main()
