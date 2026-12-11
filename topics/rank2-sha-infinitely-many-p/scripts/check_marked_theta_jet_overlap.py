#!/usr/bin/env python3
"""Check coefficient overlap for the complete degree-90 E225 section.

The subsidiary certificate is finite linear algebra, independent of any
claimed identification of the quaternionic projections. Run in Actions.
"""
from fractions import Fraction
from math import factorial

from check_original_fixed_prime_euler_budgets import theta_coefficients

MODULUS = 1009
ORDER = 36


def rational_residue(value):
    value = Fraction(value)
    return value.numerator * pow(value.denominator, -1, MODULUS) % MODULUS


def multiply(left, right):
    return [
        sum(left[i] * right[k - i] for i in range(k + 1)) % MODULUS
        for k in range(ORDER + 1)
    ]


def basis_columns():
    # q = z^6, x = z^-2 X(q), X(0)=1; x'^2=4(x^3+1), x''=6x^2.
    x = [1, rational_residue(Fraction(-1, 7))]
    for k in range(2, ORDER + 1):
        denominator = (6 * k - 2) * (6 * k - 3) - 12
        conv = sum(x[i] * x[k - i] for i in range(1, k))
        x.append(6 * conv * pow(denominator, -1, MODULUS) % MODULUS)
    # -(log sigma)''=x, so log S=-90 sum X_k q^k/((6k)(6k-1)).
    dlog = [0] + [
        -15 * x[k] * pow(6 * k - 1, -1, MODULUS) % MODULUS
        for k in range(1, ORDER + 1)
    ]
    sigma = [1]
    for k in range(1, ORDER + 1):
        sigma.append(sum(dlog[i] * sigma[k-i] for i in range(1,k+1))
                     * pow(k, -1, MODULUS) % MODULUS)
    cube = multiply(multiply(x, x), x)
    core = sigma
    columns = []
    for j in range(16):
        shift = 15 - j
        columns.append(([0] * shift + core)[:ORDER+1])
        core = multiply(core, cube)
    return columns


def independent_rows(columns, indices):
    echelon = {}
    selected = []
    for k in indices:
        row = [col[k] for col in columns]
        for j in sorted(echelon):
            scalar = row[j]
            row = [(x - scalar * y) % MODULUS for x, y in zip(row, echelon[j])]
        pivot = next((j for j, entry in enumerate(row) if entry), None)
        if pivot is None:
            continue
        scale = pow(row[pivot], -1, MODULUS)
        echelon[pivot] = [x * scale % MODULUS for x in row]
        selected.append(k)
    return selected


def main():
    # The previous exact implementation uses w=x^-1/2 and Lagrange inversion.
    _, hurwitz = theta_coefficients(ORDER)
    original = [Fraction(hurwitz[6*k], factorial(6*k)) for k in range(ORDER+1)]
    columns = basis_columns()
    # Independent reconstruction of C in z, using the old polynomial coefficients.
    # The helper returns s^15 P(s^-1) in increasing powers of s=w^6.
    from check_original_fixed_prime_euler_budgets import original_polynomial
    poly = original_polynomial(ORDER)
    for k in range(ORDER+1):
        reconstructed = sum(rational_residue(poly[15-j]) * columns[j][k]
                            for j in range(16)) % MODULUS
        assert reconstructed == rational_residue(original[k]), (k, reconstructed)
    good = [k for k in range(1, ORDER+1) if original[k]]
    selected = independent_rows(columns, good)
    assert len(selected) == 16, selected
    print("field", MODULUS, "order", ORDER, "rank", len(selected))
    print("independent positive indices with nonzero original coefficient",
          [6*k for k in selected])
    print("complete CM section reconstructed in both local coordinates")


if __name__ == "__main__":
    main()

