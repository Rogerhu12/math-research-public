#!/usr/bin/env python3
"""First exact return on the new whole-AD0 one-parameter source.
No old matrix/elimination input is reconstructed or replayed.
"""
from __future__ import annotations

import signal
signal.alarm(120)

import resource
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

from flint import fmpq, fmpq_poly

START = time.process_time()
COUNTS = {"rational_normalizations": 0, "exact_divisions": 0,
          "polynomial_bezout_steps": 0, "unit_factor_removals": 0}
PZERO = fmpq_poly([])
PONE = fmpq_poly([1])
Z = fmpq_poly([0, 1])


def poly(x):
    return x if isinstance(x, fmpq_poly) else fmpq_poly([x])


def exact_div(a, b):
    q, r = divmod(a, b)
    if r or q*b != a:
        raise ArithmeticError("nonexact polynomial division or multiplication return")
    COUNTS["exact_divisions"] += 1
    return q


class RF:
    __slots__ = ("n", "d")

    def __init__(self, n=0, d=1):
        if isinstance(n, RF):
            if d != 1:
                raise TypeError("RF copy with new denominator")
            self.n, self.d = n.n, n.d
            return
        n, d = poly(n), poly(d)
        if not d:
            raise ZeroDivisionError("zero rational denominator")
        if not n:
            self.n, self.d = PZERO, PONE
            return
        g = n.gcd(d)
        n, d = exact_div(n, g), exact_div(d, g)
        lc = d[d.degree()]
        self.n, self.d = n * (fmpq(1) / lc), d * (fmpq(1) / lc)
        COUNTS["rational_normalizations"] += 1

    def __bool__(self):
        return bool(self.n)

    def __neg__(self):
        return RF(-self.n, self.d)

    def __add__(self, other):
        if isinstance(other, Quad):
            return other + self
        other = RF(other)
        g = self.d.gcd(other.d)
        ld, rd = exact_div(self.d, g), exact_div(other.d, g)
        return RF(self.n * rd + other.n * ld, ld * other.d)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-coerce(other))

    def __rsub__(self, other):
        return coerce(other) + (-self)

    def __mul__(self, other):
        if isinstance(other, Quad):
            return other * self
        other = RF(other)
        g1, g2 = self.n.gcd(other.d), other.n.gcd(self.d)
        return RF(exact_div(self.n, g1) * exact_div(other.n, g2),
                  exact_div(self.d, g2) * exact_div(other.d, g1))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = RF(other)
        if not other.n:
            raise ZeroDivisionError("zero rational divisor")
        return self * RF(other.d, other.n)

    def __rtruediv__(self, other):
        return RF(other) / self

    def __pow__(self, n):
        if n < 0:
            return (RF(self.d, self.n)) ** (-n)
        ans, base = RF(1), self
        while n:
            if n & 1:
                ans = ans * base
            base = base * base
            n >>= 1
        return ans

    def __eq__(self, other):
        if isinstance(other, Quad):
            return other == self
        other = RF(other)
        return self.n * other.d == other.n * self.d


ETA = None


class Quad:
    """Exact Q(z)[u]/(u^2-ETA), with no generic extension inversion."""
    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        if isinstance(a, Quad):
            if b:
                raise TypeError("Quad copy with odd coefficient")
            self.a, self.b = a.a, a.b
        else:
            self.a, self.b = RF(a), RF(b)

    def __bool__(self):
        return bool(self.a) or bool(self.b)

    def __neg__(self):
        return Quad(-self.a, -self.b)

    def __add__(self, other):
        other = Quad(other)
        return Quad(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-Quad(other))

    def __rsub__(self, other):
        return Quad(other) + (-self)

    def __mul__(self, other):
        other = Quad(other)
        return Quad(self.a * other.a + ETA * self.b * other.b,
                    self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Quad(other)
        if other.b:
            raise TypeError("generic quadratic-extension inverse forbidden")
        return Quad(self.a / other.a, self.b / other.a)

    def __pow__(self, n):
        if n < 0:
            raise TypeError("negative Quad power forbidden")
        ans, base = Quad(1), self
        while n:
            if n & 1:
                ans = ans * base
            base = base * base
            n >>= 1
        return ans

    def __eq__(self, other):
        other = Quad(other)
        return self.a == other.a and self.b == other.b


def coerce(x):
    return x if isinstance(x, (RF, Quad)) else RF(x)


def beta(x):
    return x * (x - fmpq(1, 2))


def gamma(x):
    return x * (x - fmpq(1, 2)) * (x - 1)


def sumq(items):
    ans = Quad(0)
    for x in items:
        ans = ans + x
    return ans


def even(x, name):
    x = Quad(x)
    if x.b:
        raise ArithmeticError("nonzero odd coefficient: " + name)
    return x.a


def odd_div_u(x, name):
    x = Quad(x)
    if x.a:
        raise ArithmeticError("nonzero even coefficient: " + name)
    return x.b


def poly_meta(p):
    payload = str(p).encode("utf-8")
    return {"degree": int(p.degree()),
            "terms": sum(bool(p[j]) for j in range(max(0, p.degree() + 1))),
            "bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest()}


def small_coefficients(p):
    data = [str(p[j]) for j in range(max(0, p.degree() + 1))]
    if len(json.dumps(data).encode("utf-8")) <= 16000:
        return data
    return None


def remove_paid(p, paid):
    """Exact polynomial stripping; no inversion of an unpaid factor."""
    rem = p
    steps = 0
    while rem and rem.degree() > 0:
        g = rem.gcd(paid)
        if g.degree() <= 0:
            return False, rem, steps
        rem = exact_div(rem, g)
        COUNTS["unit_factor_removals"] += 1
        steps += 1
    return bool(rem), rem, steps


def xgcd(a, b):
    r0, r1 = a, b
    s0, s1, t0, t1 = PONE, PZERO, PZERO, PONE
    while r1:
        q, r2 = divmod(r0, r1)
        r0, r1 = r1, r2
        s0, s1 = s1, s0 - q * s1
        t0, t1 = t1, t0 - q * t1
        COUNTS["polynomial_bezout_steps"] += 1
    if not r0:
        return PZERO, PZERO, PZERO
    inv = fmpq(1) / r0[r0.degree()]
    return r0 * inv, s0 * inv, t0 * inv


def main():
    global ETA
    ap = argparse.ArgumentParser()
    ap.add_argument("--output")
    args = ap.parse_args()

    z = RF(Z)
    A = z**2 - 2
    L = z**2 + z - 4
    ETA = z * A / (z + 2)
    # Every rational denominator below is supported by this paid polynomial.
    U = (Z * (Z - 1) * (Z + 1) * (Z - 2) * (Z + 2)
         * (Z**2 - 2) * (Z**2 + Z - 4))

    aw = -z * (z - 1)**2 * (z + 2) / (2 * A * L)
    dw = (z - 2) * (z + 1) / (2 * A)
    sw = (z - 1) * (z + 2) / L
    bw_odd = (z**2 - 3) * (z + 2) / (2 * A * L)
    bw = Quad(sw / 2, bw_odd)
    cw = Quad(sw / 2, -bw_odd)
    weights = [Quad(aw), bw, cw, Quad(dw)]

    # This is the actual G/e, not a similarity or a truncated matrix.
    X0 = (z**4 - z**3 - 3*z**2 + z + 4) / (2*z*(z - 1)*A)
    X1 = (z**2 - 3) / (2*(z - 1)*A)
    gx, gy = Quad(X0, -X1), Quad(X0, X1)
    gp = Quad(1 / (2*A), 1 / (2*ETA))
    gm = Quad(1 / (2*A), -1 / (2*ETA))
    zero, one = Quad(0), Quad(1)
    G = [[zero, gx, gy, zero],
         [gx, zero, one, gp],
         [gy, one, zero, gm],
         [zero, gp, gm, zero]]

    def tau(xs):
        return sumq(weights[i] * xs[i] for i in range(4))

    dvec = [sumq(G[i][j] * weights[j] for j in range(4)) for i in range(4)]
    F = tau(dvec) / 2

    # Complete original Euler on A,B,C, after the paid division by e^3.
    a, b, c, d = weights
    Pbinary = (gamma(b)*gx**3 + 3*beta(b)*c*gx**2*gy
               + 3*b*beta(c)*gx*gy**2 + gamma(c)*gy**3)
    V2T = gamma(b)*c*gx**2 + 2*beta(b)*beta(c)*gx*gy + b*gamma(c)*gy**2
    VT2 = gamma(b)*beta(c)*gx + beta(b)*gamma(c)*gy
    phi = even(gamma(a)*Pbinary + 3*beta(a)*V2T
               + 3*a*VT2 + gamma(b)*gamma(c), "original Euler")

    Pis, Nis = [], []
    for j in range(4):
        col = [G[i][j] for i in range(4)]
        m1 = tau(col)
        m2 = tau([x**2 for x in col])
        m3 = tau([x**3 for x in col])
        Pi = (m3 - 3*m1*m2 + 2*m1**3) / 2
        Dcol = [sumq(G[i][k]*weights[k]*col[k] for k in range(4))
                for i in range(4)]
        Ni = (tau([(dvec[i]-F)*col[i]**2 for i in range(4)]) / 2
              - m1*tau([dvec[i]*col[i] for i in range(4)])
              + F*m1**2 + tau([col[i]*Dcol[i] for i in range(4)]) / 4)
        Pis.append(Pi)
        Nis.append(Ni)

    tauP = tau(Pis)
    psi = [4*Nis[i]**3 - tauP*Pis[i]**2 for i in range(3)]
    raw = [phi,
           even(psi[0], "Psi_A"),
           even(psi[1]+psi[2], "Psi_B+Psi_C"),
           odd_div_u(psi[1]-psi[2], "(Psi_B-Psi_C)/u")]
    names = ["Euler", "Psi_A", "Psi_B_plus_Psi_C", "Psi_B_minus_Psi_C_over_u"]

    report = {
        "target": "new whole AD-zero original Euler and three complete node combinations",
        "status": "ORIGINAL_FOUR_SOURCES_READY",
        "resource_limit": {"cpu_alarm_seconds": 120, "address_space_bytes": 1024**3},
        "field": "QQ(z)[u]/(u^2-z*(z^2-2)/(z+2))",
        "paid_unit": "z*(z-1)*(z+1)*(z-2)*(z+2)*(z^2-2)*(z^2+z-4)",
        "sources": []
    }
    for name, f in zip(names, raw):
        ok, rem, steps = remove_paid(f.d, U)
        entry = {"name": name, "numerator": poly_meta(f.n),
                 "denominator": poly_meta(f.d), "denominator_paid": ok,
                 "denominator_stripping_steps": steps}
        report["sources"].append(entry)
        if not ok:
            report["status"] = "INCONCLUSIVE_UNPAID_DENOMINATOR"
            report["unpaid_denominator"] = poly_meta(rem)
            return finish(report, args.output)

    print(json.dumps({"stage": "ORIGINAL_FOUR_SOURCES_READY",
                      "cpu_seconds": time.process_time()-START,
                      "degrees": [int(f.n.degree()) for f in raw]}), flush=True)

    g, coeffs = PZERO, [PZERO for _ in raw]
    for i, f in enumerate(raw):
        ng, s, t = xgcd(g, f.n)
        coeffs = [s*v for v in coeffs]
        coeffs[i] += t
        g = ng

    returned = PZERO
    for h, f in zip(coeffs, raw):
        returned += h*f.n
    if returned != g:
        raise ArithmeticError("complete four-source Bezout multiplication failed")

    report["complete_bezout_multiplied_back"] = True
    report["gcd"] = poly_meta(g)
    report["gcd_coefficients_ascending"] = small_coefficients(g)
    if not g:
        report["status"] = "INCONCLUSIVE_ALL_SOURCES_ZERO"
        return finish(report, args.output)

    ok, remaining, steps = remove_paid(g, U)
    report["gcd_paid_stripping_steps"] = steps
    if not ok:
        report["status"] = "INCONCLUSIVE_NONUNIT_REMAINDER"
        report["remaining"] = poly_meta(remaining)
        report["remaining_coefficients_ascending"] = small_coefficients(remaining)
        return finish(report, args.output)

    exponent = max(0, int(g.degree()))
    target = U**exponent
    scale = exact_div(target, g)
    ordinary = [scale*h*f.d for h, f in zip(coeffs, raw)]
    full_return = RF(0)
    for h, f in zip(ordinary, raw):
        full_return += RF(h)*f
    if full_return != RF(target):
        raise ArithmeticError("literal original rational four-source return failed")

    report["status"] = "ORDINARY_PAID_UNIT_RETURN"
    report["literal_target"] = {"paid_unit_power": exponent,
                                "polynomial": poly_meta(target)}
    report["original_four_source_identity_multiplied_back"] = True
    report["ordinary_multiplier_metadata"] = [poly_meta(h) for h in ordinary]
    return finish(report, args.output)


def finish(report, output):
    report["cpu_seconds"] = time.process_time() - START
    report["counters"] = COUNTS
    text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if len(text.encode("utf-8")) > 64000:
        raise RuntimeError("small receipt bound exceeded")
    if output:
        Path(output).write_text(text, encoding="utf-8")
    print(text, end="", flush=True)
    signal.alarm(0)
    return 0


if __name__ == "__main__":
    sys.exit(main())

