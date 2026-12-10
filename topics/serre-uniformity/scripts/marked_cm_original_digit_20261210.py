import os
from functools import cache
from math import isqrt


def character(a, p):
    z = pow(a % p, (p - 1) // 2, p)
    return -1 if z == p - 1 else z


def supersingular(j, p):
    if j == 0:
        return p % 3 == 2
    if j == 1728 % p:
        return p % 4 == 3
    k = j * pow(1728 - j, -1, p) % p
    return sum(character(x**3 + 3*k*x + 2*k, p) for x in range(p)) == 0


@cache
def sign_series(p):
    mod = p**3
    n = p*(p+1)//2
    pentagonal = []
    for k in range(1, isqrt(n)+2):
        for sign in (-1, 1):
            pentagonal.append((k*(3*k+sign)//2, (-1)**k))
    partitions = [1]
    for i in range(1, n+1):
        partitions.append(-sum(c*partitions[i-j] for j, c in pentagonal if j <= i) % mod)

    def multiply(a, b):
        return [sum(x*y for x, y in zip(a[:i+1], b[i::-1])) % mod for i in range(n+1)]

    eta2 = multiply(partitions, partitions)
    eta4 = multiply(eta2, eta2)
    eta12 = multiply(multiply(eta4, eta4), eta4)
    eisenstein = [1] + [0]*n
    for k in range(1, n+1):
        value = -504*pow(k, 5, mod)
        for j in range(k, n+1, k):
            eisenstein[j] += value
    eisenstein = [x % mod for x in eisenstein]
    return multiply(eta12, eisenstein)


def digits(p, u, anchors):
    mod = p**3
    m2 = p*p
    g = sign_series(p)
    limit = p*(p+1)
    logcoeff = [0]*(limit+1)
    for n in range(1, limit+1):
        fn = -u if n == 1 else (g[n//2] if n % 2 == 0 else 0)
        conv = sum(g[k]*logcoeff[n-2*k] for k in range(1, (n+1)//2))
        logcoeff[n] = (-n*fn + u*logcoeff[n-1] - conv) % mod
    c = [1]
    for n in range(1, p+2):
        z = -sum(logcoeff[i*p]*c[n-i] for i in range(1, n+1)) % mod
        if n == p:
            assert z % p == 0
            c.append(z//p)
        else:
            c.append(z*pow(n,-1,mod) % mod)
    result = []
    for root in anchors:
        h = (root**3-1728) % m2
        assert character(h, p) == -1
        a, b = [0], [0]
        odd = 0
        for n in range(1, p+2):
            x = -n*g[n//2] if n % 2 == 0 else 0
            y = int(n == 1)
            x += h*b[n-1]
            y += a[n-1]
            for i in range(2, n, 2):
                x -= g[i//2]*a[n-i]
                y -= g[i//2]*b[n-i]
            a.append(x % m2)
            b.append(y % m2)
            odd += (c[p+1-n] - (u if n == 1 else 0))*b[n]
        assert odd % p == 0
        result.append(odd % m2 // p)
    return result


rows = [
    (59, (-15, -96), [(23,27,43)]),
    (71, (-96, -960), [(4,7,65), (8,2,7), (33,25,14)]),
    (79, (-32, -96), [(5,20,13), (30,54,23)]),
    (83, (-15, -32), [(27,79,64)]),
    (103, (-15, -96), [(35,100,9), (47,100,11)]),
    (107, (-32, -96), [(22,80,58)])
]
selected_prime = int(os.environ.get('SERRE_CM_PRIME', '0'))
for p, anchors, expected in rows:
    if selected_prime and p != selected_prime:
        continue
    candidates = [u for u in range(1, (p+1)//2) if supersingular((1728+u*u)%p, p)]
    actual = [(u, *digits(p, u, anchors)) for u in candidates]
    assert actual == expected and all(a != b for _, a, b in actual)
    print(p, actual)
