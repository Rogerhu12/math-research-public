"""Verify the composite Jacobi character by direct residue-field arithmetic."""

def factor(value):
    result = []
    prime = 2
    while prime * prime <= value:
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        if exponent:
            result.append((prime, exponent))
        prime = 3 if prime == 2 else prime + 2
    if value > 1:
        result.append((value, 1))
    return result


def gamma_factors(p):
    x = -p
    numerator = x ** (2 * p) + x ** p + 1
    denominator = x * x + x + 1
    norm, remainder = divmod(numerator, denominator)
    assert remainder == 0
    factors = []
    for ell, exponent in factor(norm):
        assert (ell - 1) % (3 * p) == 0
        omega_power = pow(x, p, ell)
        omega = pow(omega_power, -1, ell) if p % 3 == 1 else omega_power
        assert (omega * omega + omega + 1) % ell == 0
        u = x * omega % ell
        powers = {pow(u, j, ell): j for j in range(p)}
        assert len(powers) == p and pow(u, p, ell) == 1
        factors.append((ell, exponent, u, powers))
    return factors


def reading(p, factors, evaluate):
    total = 0
    for ell, exponent, u, powers in factors:
        value = evaluate(ell, u) % ell
        assert value != 0
        angular_value = pow(value, (ell - 1) // p, ell)
        total += exponent * powers[angular_value]
    return total % p


def verify(p):
    factors = gamma_factors(p)
    inverse_two = pow(2, -1, p)
    assert reading(p, factors, lambda ell, u: p) == 1
    assert reading(p, factors, lambda ell, u: u - 1) == -inverse_two % p
    chord_count = 0
    for left in range(p):
        for right in range(p):
            if left == right:
                continue
            actual = reading(p, factors, lambda ell, u: pow(u, left, ell) - pow(u, right, ell))
            assert actual == ((left + right) * inverse_two - 1) % p
            chord_count += 1
    interval_count = 0
    for start in range(p):
        for step in range(1, p):
            for length in range(1, p):
                def interval(ell, u):
                    return sum(pow(u, start + step * i, ell) for i in range(length))
                expected = start + step * (length - 1) * inverse_two
                assert reading(p, factors, interval) == expected % p
                interval_count += 1
    tested = 0
    for r in range(1, 12 * p + 1):
        if r % p == 0:
            continue
        expected = ((r - 2) * inverse_two, -r, 0, r * inverse_two, r, 2 * r)[r % 6]
        actual = reading(p, factors, lambda ell, u: pow(p, r, ell) - 1)
        assert actual == expected % p, (p, r, actual, expected % p)
        tested += 1
    print(f"p={p} prime factors with multiplicity={[(ell, e) for ell, e, _, _ in factors]} Lang exponents verified={tested} chords={chord_count} intervals={interval_count}")


if __name__ == "__main__":
    for study_prime in (5, 7):
        verify(study_prime)
