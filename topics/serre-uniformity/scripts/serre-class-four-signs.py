"""Exact Hasse and common class-character certificate for class number four.

The inputs are the Watkins discriminant limit and the proved local constraints.
Python standard library only. No probabilistic primality test or floating point.
"""
from functools import lru_cache
from math import gcd, isqrt


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors.append(n)
    return tuple(factors)


def fundamental_radicand(D):
    if D % 4 == 3:
        d = D
    elif D % 4 == 0 and D // 4 % 4 in (1, 2):
        d = D // 4
    else:
        return None
    return d if all(d % (r * r) for r in prime_factors(d)) else None


def class_number(D):
    total = 0
    for a in range(1, isqrt(D // 3) + 1):
        for b in range(-a, a + 1):
            u = b * b + D
            if u % (4 * a):
                continue
            c = u // (4 * a)
            if a > c or (b < 0 and (a == abs(b) or a == c)):
                continue
            if gcd(gcd(a, b), c) == 1:
                total += 1
    return total


def legendre(n, p):
    a = pow(n % p, (p - 1) // 2, p)
    return -1 if a == p - 1 else a


def nth_trace(t, n, k):
    """Trace of the k-th power for trace t and norm n."""
    a, b = 2, t
    for _ in range(k):
        a, b = b, t * b - n * a
    return a


def products(primes):
    result = [1]
    for r in primes:
        result += [m * r for m in result]
    return tuple(sorted(result))


@lru_cache(maxsize=None)
def witness_for_split_ideal(d, D, q):
    # (beta) is a product of one prime over q and ramified prime ideals,
    # whose rational norm product is m. beta=(x+y*sqrt(-d))/2.
    # The first successful m suffices, including m=1 for a principal q.
    for m in products(prime_factors(D)):
        for y in range(1, isqrt(4 * m * q // d) + 1):
            u = 4 * m * q - d * y * y
            x = isqrt(u)
            if x * x != u or (x - y) % 2:
                continue
            if D % 4 == 0 and y % 2:
                continue
            if x == 0:
                raise ArithmeticError(("unexpected pure ramified generator", D, q, m))
            t, rem = divmod(x * x - d * y * y, 2 * m)
            assert not rem
            sign = -1 if 2 * d % 4 == 2 and D % 4 == 0 and m % 2 == 0 else 1
            return m, x, y, t, sign
    raise ArithmeticError(("missing ambiguous ideal class", D, q))


@lru_cache(maxsize=None)
def differences(D, d, q):
    m, x, y, t, sign = witness_for_split_ideal(d, D, q)
    rhs = sign * nth_trace(t, q * q, 6)
    return tuple(nth_trace(a, q, 12) - rhs
                 for a in range(isqrt(4 * q) + 1))


def local_candidate(d, D, p):
    if p <= 37 or legendre(-d, p) != -1:
        return False
    if any(r > 2 and legendre(-p, r) != 1 for r in prime_factors(D)):
        return False
    if D % 4 == 0:
        if d % 2 and p % 4 != 3:
            return False
        if d % 2 == 0 and (d % 8 != 2 or p % 8 not in (5, 7)):
            return False
    return True


def survives_at(D, d, p, q):
    if q == p or q % p == 1:
        # These are the coefficient and possible split-pole exceptions.
        return True
    for a, n in enumerate(differences(D, d, q)):
        # In a nonsplit Cartan, a residue characteristic polynomial
        # has nonsquare discriminant or a repeated scalar root.
        if n % p == 0 and legendre(a * a - 4 * q, p) != 1:
            return True
    return False


primes = [q for q in range(5, 4001) if prime_factors(q) == (q,)]
all_h4 = []
for D in range(3, 1556):
    d = fundamental_radicand(D)
    if d is not None and class_number(D) == 4:
        all_h4.append(D)
assert len(all_h4) == 54 and max(all_h4) == 1555
remaining_D = [D for D in all_h4
               if not any(r % 4 == 1 for r in prime_factors(D))
               and not (D % 4 == 0 and fundamental_radicand(D) % 8 == 6)
               and D % 8 != 7 and (-D) % 3 != 1]
print("fields", len(all_h4), "after_global_local_filters", remaining_D, flush=True)
assert remaining_D == [84, 132, 168, 228, 372, 483, 532, 627, 708, 1012]

for D in remaining_D:
    d = fundamental_radicand(D)
    assert len(prime_factors(D)) == 3
    split = [q for q in primes if legendre(-d, q) == 1]
    q0 = next(q for q in split if q < 37 and witness_for_split_ideal(d, D, q)[0] != 1)
    values = differences(D, d, q0)
    assert all(values)
    candidate = sorted({p for n in values for p in prime_factors(abs(n))
                        if local_candidate(d, D, p)})
    kept = candidate
    cuts = []
    for q in split:
        newer = [p for p in kept if survives_at(D, d, p, q)]
        if newer != kept:
            cuts.append((q, sorted(set(kept) - set(newer))))
        kept = newer
        if not kept:
            break
    print(f"D={D} first={q0} class={witness_for_split_ideal(d,D,q0)} "
          f"initial={candidate} cuts={cuts} remaining={kept}", flush=True)

    for p in kept:
        for q in split:
            if q==p or q%p==1:
                continue
            if not any(n%(p*p)==0 and legendre(a*a-4*q,p)!=1
                       for a,n in enumerate(differences(D,d,q))):
                print("DEPTH_ONE", D,p,q)
                break
        else:
            print("NO_DEPTH_CUT",D,p)
