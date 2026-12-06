"""Verify the gamma_2 degree-two correspondence and the seven fixed resultants."""

from itertools import permutations


# Evaluation of the monic determinant in Y.  Since each coefficient is a
# polynomial in X of degree at most six and in Y of degree at most three,
# the grid below proves its identity over Z, without a symbolic package.
def det3(rows):
    value = 0
    for p in permutations(range(3)):
        inversions = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
        value += (-1)**inversions * rows[0][p[0]] * rows[1][p[1]] * rows[2][p[2]]
    return value


def phi(x, y):
    return x**3 + y**3 - x**2 * y**2 + 495*x*y - 54000


# Multiplication by z has columns z, z^2 and X*z-16.  The matrix
# below represents Y-X^2+15z+X*z^2 in that same basis.
for x in range(7):
    for y in range(4):
        c = y - x*x
        rows = [[c, -16*x, -240], [15, c+x*x, -x], [x, 15, c+x*x]]
        assert det3(rows) == phi(x, y)


proof_prime = 2013265921
assert proof_prime == 15 * 2**27 + 1
assert pow(31, (proof_prime - 1)//2, proof_prime) == proof_prime - 1
assert pow(31, proof_prime - 1, proof_prime) == 1
w = pow(31, (proof_prime - 1)//48, proof_prime)
zeta = pow(w, 16, proof_prime)
assert w == 288916259 and zeta == 1314723123
assert pow(w, 24, proof_prime) == proof_prime-1 and zeta != 1
zeta2 = pow(zeta, 2, proof_prime)
for x in [20, -15, -32, -96, -960, -5280, -640320]:
    tested = 0
    for i in range(1, 48):
        u = pow(w, i, proof_prime)
        den = (zeta-u*zeta2) % proof_prime
        if not den:
            assert u == zeta2
            continue
        s = x * (1-u) * pow(den, -1, proof_prime) % proof_prime
        first = phi(x, zeta*s % proof_prime)
        second = phi(x, zeta2*s % proof_prime)
        assert pow(first, 48, proof_prime) != pow(second, 48, proof_prime)
        tested += 1
    assert tested == 46
    print(x, tested, 0)
