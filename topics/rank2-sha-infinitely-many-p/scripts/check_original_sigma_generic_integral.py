"""Check the six-factor and original-coordinate reductions at pi=1+68 sqrt(-3)."""

from math import comb, factorial, isqrt

p = 13873
B = 17
modulus = p * p
last = (p - 7) // 6
assert p == 1 + 3 * 68**2
assert all(p % q for q in range(2, isqrt(p) + 1))


def inv(a):
    return pow(a, -1, modulus)


# c_n in z^2 wp(z), and n [t^n] log(sigma(z)/z), t=z^6.
c = [1]
log_derivative = [0]
for n in range(1, last + 1):
    if n == 1:
        coefficient = -B * inv(7)
    else:
        convolution = sum(c[j] * c[n - j] for j in range(1, n))
        coefficient = 6 * convolution * inv((6 * n + 1) * (6 * n - 6))
    c.append(coefficient % modulus)
    log_derivative.append((-c[n] * inv(6 * (6 * n - 1))) % modulus)

# S/z^6 through the actual product of six scaled sigmas.
powers = [-27, 64, -1728]
previous, current = 2, -286
weighted = [0]
product = [1]
for n in range(1, last + 1):
    total = 1 + sum(pow(base, n, modulus) for base in powers) + current
    previous, current = current, (-286 * current - 117649 * previous) % modulus
    weighted.append(total * log_derivative[n] % modulus)
    coeff = sum(weighted[j] * product[n - j] for j in range(1, n + 1))
    product.append(coeff * inv(n) % modulus)

# Independently expand the original P_4 and sigma^34; c and log_derivative
# are the common elliptic curve input to the two different factorizations.
def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % modulus
    return out


poly = multiply(multiply([1, B], [1, -8 * B]),
                [1, -4 * B * inv(7), 16 * B**2 * inv(7)])
g = [0]
for n in range(1, last + 1):
    g.append(34 * sum(log_derivative[j] * c[n - j] for j in range(1, n + 1)) % modulus)
original = 0
for h, coeff in enumerate(poly):
    k = 14 - 3 * h
    f = [1]
    # u=z²wp, A=sigma/z.  u (t d/dt)(A^34 u^k)
    # = [34 u t A'/A + k t u'] A^34 u^k.
    for n in range(1, last - h + 1):
        val = sum((g[j] + ((k + 1) * j - n) * c[j]) * f[n - j] for j in range(1, n + 1))
        f.append(val * inv(n) % modulus)
    original = (original + coeff * f[-1]) % modulus

assert original == product[last] == 16730838
h = factorial(p - 1) % modulus * original % modulus
assert h == 175729291 == 12667 * p
hasse = comb((p - 1) // 2, (p - 1) // 6) * pow(B, (p - 1) // 6, p) % p
assert hasse == 2
c_mod_p = pow(2, -1, p)
# Omega_p^(p-1) * Hasse = 1, and ((1+p)^(p-1)-1)/p = -1 mod p.
J = -(h // p) * pow(hasse, -1, p) % p
generic = (1 - c_mod_p) * J % p
assert (J, generic) == (603, 7238)
print(p, original, h, hasse, J, generic)
