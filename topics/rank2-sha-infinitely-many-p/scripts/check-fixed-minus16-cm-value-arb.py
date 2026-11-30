"""Sage/Arb certificate for f_389a1((-159+2i)/389); run with sage -python."""

import hashlib
import json

from sage.all import ComplexBallField, EllipticCurve, GF, QQ, QuadraticField, RealBallField, ZZ, gcd


def main():
    conductor = ZZ(389)
    curve = EllipticCurve(QQ, [0, 1, 1, -2, 0])
    assert tuple(curve.a_invariants()) == (0, 1, 1, -2, 0)
    assert curve.discriminant() == conductor and curve.conductor() == conductor

    # The primitive form [389,318,65] has discriminant -16.  In Z+Z*tau,
    # (17-10i)/389 = -2-5*tau, so the native <1/389> is horizontal.
    field = QuadraticField(-1, "i")
    i = field.gen()
    tau_exact = (-159 + 2*i)/conductor
    assert gcd([conductor, ZZ(318), ZZ(65)]) == 1
    assert 318**2 - 4*conductor*65 == -16
    assert conductor*tau_exact**2 + 318*tau_exact + 65 == 0
    assert (17-10*i)/conductor == -2-5*tau_exact and (17-10*i).norm() == conductor

    bits = 256
    real = RealBallField(bits)
    complex_ball = ComplexBallField(bits)
    i_ball = complex_ball(0, 1)
    tau = (-159 + 2*i_ball)/conductor
    parameter = (2*real.pi()*i_ball*tau).exp()
    radius = (-4*real.pi()/conductor).exp()
    assert 0 < radius and radius < 1

    for cutoff in (3072, 6144, 12288):
        coeff = curve.anlist(cutoff)
        assert len(coeff) == cutoff+1 and coeff[1:6] == [1, -2, -2, 2, -3]
        counts = {}
        for ell in (2, 3, 5):
            count = 1 + sum((y*y+y-x*x*x-x*x+2*x) % ell == 0
                            for x in range(ell) for y in range(ell))
            assert count == curve.change_ring(GF(ell)).cardinality()
            assert coeff[ell] == ell+1-count
            counts[ell] = int(count)
        # Exact integral a_n at every index, including multiples of 389.
        # Modularity identifies these L-series coefficients with the newform.
        acc = complex_ball(0)
        for n in range(cutoff, 0, -1):
            acc = coeff[n] + parameter*acc
        partial = parameter*acc
        # Deligne at good primes and the Steinberg factor at 389 give
        # |a_n| <= d(n)*sqrt(n) <= 2n.  All operations here use Arb.
        tail = 2*radius**(cutoff+1)*((cutoff+1)-cutoff*radius)/(1-radius)**2
        separation = abs(partial)-tail
        if separation > 0:
            # Print a rational lower bound for the absolute value of the full sum.
            lower_exponent = next((j for j in range(1025)
                                   if separation > real(2)**(-j)), None)
            if lower_exponent is None:
                continue
            coeff_bytes = ",".join(str(x) for x in coeff[1:]).encode("ascii")
            output = {
                "curve": "389a1", "ainvs": [0, 1, 1, -2, 0], "N": 389,
                "discriminant": 389, "binary_form": [389, 318, 65],
                "tau": "(-159+2i)/389", "horizontal_generator": "17-10i",
                "bits": bits, "M": cutoff, "small_point_counts": counts,
                "a1_to_a5": [int(x) for x in coeff[1:6]],
                "coefficients_sha256": hashlib.sha256(coeff_bytes).hexdigest(),
                "exp_minus_4pi_over_389": str(radius),
                "partial_real": str(partial.real()), "partial_imag": str(partial.imag()),
                "tail_upper_enclosure": str(tail),
                "strict_full_abs_lower": "2^(-%d)" % lower_exponent,
                "certified_nonzero": True,
            }
            print("RESULT " + json.dumps(output, sort_keys=True), flush=True)
            return
    raise ArithmeticError("No strict positive lower bound at the reported precision and cutoffs")


if __name__ == "__main__":
    main()
