"""One exact fixed-row calculation in Q(zeta_59)^+. Run with Python/SymPy."""

from collections import Counter
from math import gcd

from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form


P, D, K, A = 59, 2, 10, 2
N = (P - 1) // 2


def dickson(x):
    previous, current = 2, x
    for _ in range(1, K):
        previous, current = current, (x * current - D * previous) % P
    return current


def folded(a):
    residue = a % P
    return min(residue, P - residue)


def coordinates(terms):
    # u_r = zeta^r + zeta^-r. Basis (1,u_1,...,u_(N-1));
    # u_0=2 and u_N=-1-u_1-...-u_(N-1).
    coefficients = [0] * N
    for index, coefficient in terms.items():
        r = folded(index)
        if r == 0:
            coefficients[0] += 2 * coefficient
        elif r == N:
            coefficients = [c - coefficient for c in coefficients]
        else:
            coefficients[r] += coefficient
    return Matrix(coefficients)


def multiplication(element):
    columns = [coordinates(element)]
    for column in range(1, N):
        terms = Counter()
        for index, coefficient in element.items():
            terms[index + column] += coefficient
            terms[index - column] += coefficient
        columns.append(coordinates(terms))
    return Matrix.hstack(*columns)


def main():
    assert A * A % P == 3 * pow(D, K, P) % P
    values = (0, A, -A)
    pairs = {t: [r for r in range(1, N + 1) if dickson(r) == t % P]
             for t in values}
    assert dickson(0) not in {t % P for t in values}
    assert all(len(pairs[t]) == K // 2 for t in values)
    assert all(dickson(r) == dickson(-r) for r in range(P))

    b = {r: factor for t, factor in zip(values, (2, -1, -1)) for r in pairs[t]}
    g = {r: factor for t, factor in ((A, 1), (-A, -1)) for r in pairs[t]}
    mb, mg = multiplication(b), multiplication(g)
    norms = [int(m.det(method="domain-ge")) for m in (mb, mg)]
    norm_gcd = gcd(*norms)
    assert norm_gcd > 0
    # The full column-lattice index divides the determinant of every
    # full-rank square block. Their gcd is valid for modular HNF.
    hnf = hermite_normal_form(mb.row_join(mg), D=norm_gcd)
    index = int(hnf.det())
    assert index == P**5
    assert all(entry.is_integer for entry in P * hnf.inv())
    # The quotient has order p^5 and is killed by p, determining its Smith form.
    factors = [(1, N - 5), (P, 5)]

    print(f"p={P} D={D} k={K} a={A} c=1 s={-2 % P}")
    for t in values:
        print(f"t={t}: {pairs[t]}")
    print(f"norm_B={norms[0]} norm_G={norms[1]} gcd={norm_gcd}")
    print(f"hnf_index={index} smith={factors}")


if __name__ == "__main__":
    main()
