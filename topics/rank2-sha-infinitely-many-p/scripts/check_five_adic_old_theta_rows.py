"""Exact checks for the two original E_25 and E_-200 theta sections."""

from hashlib import sha256
import json
from pathlib import Path

import sympy as sp


TOPIC = Path("topics/rank2-sha-infinitely-many-p")
SOURCE = TOPIC / "notes" / (
    "2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-"
    "the-second-rank-two-curve.md"
)
SOURCE_DIGEST = "7fde27ff311c421e5727445dfa2c4ee232ef8eaa6b7da7167fd700e61f48b037"


def require(value, message):
    if not value:
        raise ArithmeticError(message)


def equal(left, right, label):
    require(sp.cancel(left - right) == 0, label)


def verify_five_adic_matrix():
    z = sp.Symbol("z")
    phi = sp.cyclotomic_poly(15, z)

    def reduce15(value):
        num, den = sp.fraction(sp.cancel(value))
        inverse = sp.invert(den, phi, z, domain=sp.QQ)
        return sp.rem(num * inverse, phi, z, domain=sp.QQ)

    # z=e^(2*pi*i/15), psi_5(1/5)=z^-3, omega=z^5.
    def zeta(n):
        return reduce15(z ** ((-3 * n) % 15))

    omega = z**5
    sqrt5 = reduce15(1 + 2 * (zeta(1) + zeta(-1)))
    require(reduce15(sqrt5**2 - 5) == 0, "positive real sqrt(5) model")
    inv5 = reduce15(1 / sqrt5)
    matrix = [
        [
            reduce15(inv5 * (zeta(4 * (i*i + j*j) + i*j)
                             - zeta(4 * (i*i + j*j) - i*j)))
            for j in (1, 2)
        ]
        for i in (1, 2)
    ]
    a, b = matrix[0]
    c, d = matrix[1]
    for actual, expected in (
        (a, inv5 * (zeta(4) - zeta(2))),
        (b, inv5 * (zeta(2) - zeta(3))),
        (c, b),
        (d, inv5 * (zeta(1) - zeta(3))),
        (a + d, 1),
        (a*d - b*c, 1),
    ):
        require(reduce15(actual - expected) == 0, "finite Weyl matrix")

    expect = reduce15(-omega**2)
    ratio = reduce15((expect - a) / b)
    require(reduce15(a + b * ratio - expect) == 0, "first eigenvector entry")
    require(reduce15(c + d * ratio - expect * ratio) == 0, "second eigenvector entry")
    require(reduce15(-omega * expect - 1) == 0, "actual old splitting character")
    require(reduce15(ratio.subs(z, z**14) - ratio) == 0, "complex conjugation")
    return {"trace": 1, "determinant": 1, "slope_in_Qzeta15": str(ratio)}


def verify_reference(X, y, J, L):
    P = sp.Poly(J * L, X)
    a = P.LC()
    H = P.as_expr().subs(X, y*y - 1)
    shifted = sp.cancel(((y + 1)/2)**10 * H.subs(y, (y-3)/(y+1)))
    equal(H + shifted + shifted.subs(y, -y), 0, "full order-three trace")
    p0 = P.eval(0)
    pm4 = P.eval(-4)
    require((p0, pm4) == (-512, 124416), "two order-three fibers")
    equal(512 * (P.nth(4) - 5*a),
          -45*p0 + 56*P.diff().eval(0) - 32*P.diff().diff().eval(0),
          "coefficient relation (10)")
    return {"values_at_0_minus4": [int(p0), int(pm4)],
            "full_order_three_trace": 0, "degree": P.degree()}


def verify_rotation(X, Y, Z, C, J, B, S7, psi5, W, target):
    x, t, l, k = sp.symbols("x t l k")
    inputs = {t: Z/(4*Y), l: -C/(3*X), k: -C*B/(12*X*Y*Z**2)}
    equals = (
        (X*Z**3 + 256*Y**3, C*B),
        (3*X*t**2*k, -(X*t**3 + 4)),
        (t-l, S7/(12*X*Y)),
        (k, -(X*t**3 + 4)/(3*X*t**2)),
        (k, l * (X*l**3-8)/(4*(X*l**3+1))),
    )
    for left, right in equals:
        equal(sp.sympify(left).subs(inputs), sp.sympify(right).subs(inputs), "CM coordinate")

    def b(w):
        return w**2 + 2*w - 2

    def q4(w):
        return w**4 - 2*w**3 + 6*w**2 + 4*w + 4

    equal(J.subs(X, x**3), b(x)*q4(x), "four-division cancellation")
    raw = sp.Poly(q4(t*x)*b(l*x)*k*x*(k*x-2), x)
    keep = sum(raw.nth(i) * X**(i//3) for i in range(0, raw.degree()+1, 3))
    first = 2*k*X*(t-l)*(4*(3*t+l-k) - X*t**2*((k+2*l)*t + 3*l*k))
    equal(keep, first, "complete cubic projection before specialization")
    second = 2*k*X*(t-l)*(12*(t+l) - (X*t**3+4)*(l+k))
    equal((first - second).subs(inputs), 0, "specialized cubic projection")
    bracket = (C**2*B*(5*X**3 + 168*X**2 + 240*X + 320)
               - 768*Y**3*Z**2*(X**2 + 44*X + 16))
    equal(S7*bracket, psi5*W, "remaining integer factorization")
    full = X**3*(8-X)**5*J*Y**7*second.subs(inputs)
    scale = sp.cancel(full / target)
    require(scale.is_Rational is True and scale != 0, "whole projection scale")
    equal(full, scale*target, "whole target row")
    return {"rotation_exponents": [3, 6], "raw_to_target_scale": str(scale)}


def verify_divisions(X, Y, Z, C, J, L, B, S7, psi5, W, target):
    x, y = sp.symbols("x y")
    t = Z/(4*Y)
    delta_X = -C**3/(27*X**2)
    equal(27*X**2*(delta_X+4), -L, "primitive delta cubed")
    equal(16*Y**2*(t*t + t + 1), 3*S7, "the two original norm-seven factors")
    equal(729*X**4*S7.subs(X, delta_X), W, "pullback of the two norm-seven kernels")
    equal(64*Y**3*(X*t**3+4), C*B, "primitive six-division pullback")

    # Short Weierstrass division recurrences: psi_5 and psi_6.
    curve = y**2-x**3-1
    psi2 = 2*y
    psi3 = 3*x*(x**3+4)
    psi4 = 4*y*J.subs(X, x**3)
    recur5 = psi4*psi2**3 - psi3**3
    require(sp.rem(recur5 - psi5.subs(X, x**3), curve, y) == 0, "five-division")
    recur6 = sp.cancel(psi3*(recur5*psi2**2 - psi4**2)/psi2)
    factored6 = 6*x*y*(C*Z*B).subs(X, x**3)
    require(sp.rem(recur6 - factored6, curve, y) == 0, "six-division")
    equal(psi5 - 4*J**2, Z*B, "six-division nonzero kernels")
    # psi_1=1 and the product of the two odd CM functions has normalized polynomial x^2 W.
    product = psi4*psi5.subs(X, x**3)*factored6*x**2*W.subs(X, x**3)
    require(sp.rem(product - 24*target.subs(X, x**3), curve, y) == 0,
            "all six kernels, with their multiplicities")
    delta = sp.Symbol("delta")
    lead = 1*4*5*6*delta*(2+delta)*delta*(2-delta)
    require(sp.rem(lead, delta**2+3, delta) == -2520, "six-factor leading term")
    return {"norms": [1, 16, 25, 36, 21, 21], "sigma_product_linear_terms": -2520}


def main():
    require(sp.__version__ == "1.13.3", "unexpected SymPy version")
    source_hash = sha256(SOURCE.read_bytes()).hexdigest()
    require(source_hash == SOURCE_DIGEST, "source digest differs from the reviewed manuscript")
    X, y = sp.symbols("X y")
    Y, Z, C = X+1, X-8, X+4
    J = X**2 + 20*X - 8
    L = X**3 - 96*X**2 + 48*X + 64
    B = X**3 + 228*X**2 + 48*X + 64
    S7 = 7*X**2 - 4*X + 16
    psi5 = 32*Y**2*J - 27*X*C**3
    W = 7*C**6 + 108*X**2*C**3 + 11664*X**4
    t = Z/(4*Y)
    ref = sp.Poly(sp.cancel(2**30*Y**15*(J*L).subs(X, X*t**3)), X)
    tgt = sp.Poly(X*Y*Z*J*C*B*psi5*W, X)
    require((ref.degree(), ref.LC(), tgt.degree(), tgt.LC()) == (20, 1, 19, 35),
            "normalized target and reference polynomials")
    output = {
        "source_sha256": source_hash,
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "sympy_version": sp.__version__,
        "five_adic_matrix": verify_five_adic_matrix(),
        "reference": verify_reference(X, y, J, L),
        "rotation": verify_rotation(X, Y, Z, C, J, B, S7, psi5, W, tgt.as_expr()),
        "degrees_leading": [20, 1, 19, 35],
        "divisions": verify_divisions(X, Y, Z, C, J, L, B, S7, psi5, W, tgt.as_expr()),
    }
    encoded = json.dumps(output, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    print(encoded)
    print("output_sha256=" + sha256(encoded.encode("ascii")).hexdigest())


if __name__ == "__main__":
    main()
