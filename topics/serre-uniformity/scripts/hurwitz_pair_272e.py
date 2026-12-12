"""Test complementary zero-digit determinants on rational supersingular fibres.

Use only the short Weierstrass equation, the recurrence from X''=6 X^2+2 A,
and ordinary modular arithmetic. No p-adic or modular forms libraries.
"""
import json


def residues(p, A, B):
    e = p*p - 1
    last = e + p - 3
    M = p**(p+12)
    c = [0]*(last+1)
    c[4] = (-A*pow(5, -1, M)) % M
    c[6] = (-B*pow(7, -1, M)) % M
    for n in range(8, last+1, 2):
        # c[n] stores X_{n-2} up to e-2, then p X_{n-2}.
        if n < e:
            z = 6*sum(c[i]*c[n-i] for i in range(4, n-3, 2))
        else:
            z = 6*sum(c[i]*c[n-i]*(p if max(i, n-i) < e else 1)
                      for i in range(4, n-3, 2))
        d = (n+1)*(n-6)
        while d % p == 0:
            assert z % p == 0
            z //= p
            M //= p
            d //= p
        c[n] = (z*pow(d, -1, M)) % M
    assert M >= p**3
    m = p*p

    def G(n):
        return c[n]*pow(n-1, -1, m) % m

    g, deep = {}, {}
    for a in range(4, p-2, 2):
        g[a] = G(a) % p
        assert G(p*a) % p == g[a]
        assert G(e+a) % p == (a-1)*g[a] % p
        v = (((a-1)*G(a)+G(p*a))*pow(a, -1, m)
             - G(e+a)*pow(e+a, -1, m)) % m
        assert v % p == 0
        deep[a] = v//p
    row = []
    for a in range(4, (p+1)//2, 2):
        b = p+1-a
        row.append((g[b]*deep[a]-g[a]*deep[b]) % p)
    return row


def main():
    for p in (41, 43, 47, 53, 59, 61, 67, 71):
        sq = [0]+[1 if pow(i, (p-1)//2, p) == 1 else -1 for i in range(1, p)]
        for j in range(p):
            if j == 0:
                A, B = 0, 1
            elif j == 1728 % p:
                A, B = 1, 0
            else:
                t = j*pow(1728-j, -1, p) % p
                A, B = 3*t % p, 2*t % p
            assert (4*(j-1728)*A**3+27*j*B**2) % p == 0
            if sum(sq[(x**3+A*x+B) % p] for x in range(p)):
                continue
            row = residues(p, A, B)
            second = residues(p, A+6*p*B, B-4*p*A*A*pow(3, -1, p))
            assert row == second
            print(json.dumps(dict(p=p, j=j, A=A, B=B, values=row),
                             sort_keys=True, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
