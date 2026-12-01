"""Signed Mordell angular tests R1797. Compute in a public Actions job."""
import argparse
from math import comb, isqrt

MARKS = ((19, 3), (43, 9), (67, 21), (163, 231))


def inv(x, modulus):
    return pow(x % modulus, -1, modulus)


def mul(left, right, n, modulus):
    """Coefficients 0 through n."""
    return [
        sum(left[i] * right[j - i] for i in range(max(0, j + 1 - len(right)),
                                                    min(j + 1, len(left)))) % modulus
        for j in range(n + 1)
    ]


def invert(series, n, modulus):
    assert series[0] == 1
    result = [1]
    for j in range(1, n + 1):
        result.append(-sum(series[i] * result[j - i]
                           for i in range(1, min(j, len(series) - 1) + 1)) % modulus)
    return result


def power(series, exponent, n, modulus):
    if exponent < 0:
        series = invert(series, n, modulus)
        exponent = -exponent
    out = [1]
    while exponent:
        if exponent & 1:
            out = mul(out, series, n, modulus)
        exponent //= 2
        if exponent:
            series = mul(series, series, n, modulus)
    return out


def exact_bin(i, modulus):
    return comb(2 * i, i) * pow(inv(-4, modulus), i, modulus) % modulus


def bin_lucas(i, p):
    out = 1
    m = (p - 1) // 2
    while i:
        i, digit = divmod(i, p)
        if digit > m:
            return 0
        out = out * comb(m, digit) % p
    return out


def elliptic_f(i, p, modulus):
    den = 6 * i + 1
    if den % p:
        val = bin_lucas(i, p) if modulus == p else exact_bin(i, modulus)
        return val * inv(den, modulus) % modulus
    assert den % (p*p) != 0
    lifted = exact_bin(i, modulus * p)
    assert lifted % p == 0
    return lifted // p * inv(den // p, modulus) % modulus


def log_prefix(f, n, p):
    deriv = [0]
    for j in range(1, n + 1):
        deriv.append((j * f[j] - sum(deriv[i] * f[j-i]
                                     for i in range(1, j))) % p)
    return [0] + [deriv[j] * inv(j, p) % p for j in range(1, n + 1)]


def ratio(c, j, modulus):
    a = c*c - 1
    if j == 3:
        return c * (1 - 2*a) % modulus
    assert j == 5
    return c * (8*a*a - 4*a + 3) * inv(3, modulus) % modulus


def slope(c, j, p):
    square = c*c % p
    if j == 3:
        return (inv(2, p) - square) % p
    return (-3*inv(8, p) + 3*square*inv(2, p) - square*square) % p


def convolution_with_geometric(b, a, modulus):
    out = []
    prev = 0
    for val in b:
        prev = (a*prev + val) % modulus
        out.append(prev)
    return out


class Angular:
    def __init__(self, p, direct=False):
        self.p = p
        self.p2 = p*p
        self.M = (p*p - 1) // 6
        e = p*p - 1
        low_bound = (5*p - 1) // 6
        self.b = [bin_lucas(i, p) for i in range((e+4)//2+1)]
        self.b2 = [exact_bin(i, self.p2) for i in range((5*p-1)//2+1)]
        f = [elliptic_f(i, p, p) for i in range(self.M)]
        g = invert(f, self.M - 1, p)
        g2 = mul(g, g, self.M - 1, p)
        self.high = {3: g2, 5: mul(g2, g2, self.M - 1, p)}
        self.log = log_prefix(f, low_bound, p)
        self.direct = direct
        if direct:
            f2 = [elliptic_f(i, p, self.p2) for i in range(low_bound+1)]
            self.direct_low = {}
            for j in (3, 5):
                n = j*p
                self.direct_low[j] = power(f2, -n, (n-1)//6, self.p2)
                direct_high = power(f, -(e+j), self.M-1, p)
                assert direct_high == self.high[j], (p, j, "high Frobenius comparison")

    def values(self, c):
        p, p2, e = self.p, self.p2, self.p2-1
        a = c*c-1
        conv = convolution_with_geometric(self.b, a, p)
        conv2 = convolution_with_geometric(self.b2, a, p2)
        out = []
        for j in (3, 5):
            r = ratio(c, j, p)
            r2 = ratio(c, j, p2)
            def q(h):
                return (r * self.b[h] - c * conv[h]) % p
            def q2(h):
                return (r2 * self.b2[h] - c * conv2[h]) % p2

            h = (e+j-1)//2
            assert q((j-1)//2) == 0
            high = inv(j-1, p) * sum(q(h-3*i)*v for i, v in enumerate(self.high[j]))
            h = (j*p-1)//2
            assert q2(h) % p == 0, (p, c, j, "low calibration")
            low = q2(h)//p * inv(j, p) - sum(
                q(h-3*i)*self.log[i] for i in range(1, h//3+1))
            if self.direct:
                numerator = sum(q2(h-3*i)*v for i, v in enumerate(self.direct_low[j])) % p2
                assert numerator % p == 0
                assert (numerator//p * inv(j, p) - low) % p == 0, (p, c, j, "low binomial")
            out.append((high-low) % p)
        return tuple(out)


def scan(p, direct):
    assert p > 37 and p % 12 == 11
    assert all(p % n for n in range(2, isqrt(p)+1))
    angular = Angular(p, direct)
    zeros = []
    sqrt_three = []
    for c in range(p):
        value = angular.values(c)
        s = tuple(slope(c, j, p) for j in (3, 5))
        assert any(s)
        determinant = (s[1]*value[0] - s[0]*value[1]) % p
        if not determinant:
            i = 0 if s[0] else 1
            digit = -value[i] * inv(s[i], p) % p
            lifted = c+p*digit
            assert angular.values(lifted) == (0, 0)
            zeros.append((c, lifted))
        if c*c % p == 3:
            # The even test for a=2 has the unique arithmetic lift a=2 (mod p²).
            # Use that theorem; do not rerun the earlier even scan.
            digit = -(c*c-3)//p * inv(2*c, p) % p
            lifted = c+p*digit
            assert (lifted*lifted-3) % (p*p) == 0
            sqrt_three.append((c, lifted, angular.values(lifted)))
    assert (0, 0) in zeros and (1, 1) in zeros and (p-1, p*p-1) in zeros
    assert sorted(((p-c) % p, (-c2) % (p*p)) for c,c2 in zeros) == zeros
    print(f"p={p} direct_low={direct} odd_roots_count={len(zeros)}")
    print("  odd_geometric_roots_and_unique_C_mod_p2", zeros)
    print("  full_odd_at_true_even_a2_lift", sqrt_three)
    for d,c in MARKS:
        row = angular.values(c)
        s = tuple(slope(c, j, p) for j in (3, 5))
        determinant = (s[1]*row[0] - s[0]*row[1]) % p
        assert angular.values(c+p) == tuple((v+t) % p for v,t in zip(row,s))
        # Scope is the stipulated inert, good-prime branch of R1797.
        inert = pow((-d) % p, (p-1)//2, p) == p-1
        print("  fixed", f"d={d} C={c} a={c*c-1} d_inert={inert}",
              f"O3={row[0]} O5={row[1]} pure_odd={determinant}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--primes", nargs="+", type=int, required=True)
    parser.add_argument("--direct-primes", nargs="*", type=int, default=[])
    args = parser.parse_args()
    assert set(args.direct_primes) <= set(args.primes)
    for p in args.primes:
        scan(p, p in args.direct_primes)


if __name__ == "__main__":
    main()
