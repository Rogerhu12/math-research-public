"""Find exact quartic-shell seeds. Run arithmetic in the public research Actions."""
from math import gcd, isqrt


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def dyadic(p, a, m, s):
    # In O_H/4 use w^2=w+(p-1)/4.  s is divisible by four.
    h = (p - 1) // 4
    c = (a - m + s) // 2
    for sign in (-1, 1):
        for x in range(4):
            for y in range(4):
                if not (x % 2 or y % 2):
                    continue
                if ((x*x + h*y*y - sign*c) % 4 == 0
                        and (2*x*y + y*y - sign*m) % 4 == 0):
                    return sign, x, y
    return None


def gaussian(p, r):
    for y in range(1, isqrt(r) // p + 1):
        t = r - (p*y)**2
        x = isqrt(t)
        if x and x*x == t:
            return x, y
    return None


def search(p, a, b, limit):
    assert p == a*a + b*b and is_prime(p) and p % 8 == 5
    s = 4
    for m in range(3, limit, 4):
        if m == 3 or not is_prime(m) or pow(m, (p-1)//2, p) != p-1:
            continue
        d = p*(m-1)**2 - b*b
        if d % (s*s):
            continue
        r = d // (s*s)
        if r <= p*p or r % 4 != 1 or m*r % 8 != 3:
            continue
        if gcd(r, 6*p*m*b) != 1 or gcd(m, 6*p*a*b) != 1:
            continue
        root = dyadic(p, a, m, s)
        if root is None:
            continue
        xy = gaussian(p, r)
        if xy is None or not is_prime(r):
            continue
        print("CERT", "p A B m s r dyadic_sign x y Gaussian_x Gaussian_y",
              p, a, b, m, s, r, *root, *xy, flush=True)
        return True
    return False


if __name__ == "__main__":
    found = False
    for p, a, b in ((53, 7, 2), (101, 1, 10), (61, 5, 6),
                     (109, 3, 10), (149, 7, 10)):
        if search(p, a, b, 120000):
            found = True
            break
    assert found, "No seed in this search range."
