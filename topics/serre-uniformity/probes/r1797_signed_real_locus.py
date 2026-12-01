"""New-prime signed angular roots and their actual E0/Fp locus. Public Actions only."""
import argparse
import json
from math import isqrt
from r1797_signed_angular_lifts import Angular, MARKS, inv, slope


def add_e(left, right, p):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u and (y + v) % p == 0:
        return None
    lam = ((3*x*x) * inv(2*y, p) if left == right
           else (v-y) * inv(u-x, p)) % p
    new_x = (lam*lam-x-u) % p
    return new_x, (lam*(x-new_x)-y) % p


def scale_e(point, n, p):
    out = None
    while n:
        if n & 1:
            out = add_e(out, point, p)
        n //= 2
        if n:
            point = add_e(point, point, p)
    return out


def order_e(point, p):
    n = p+1
    assert scale_e(point, n, p) is None
    factors = []
    remaining = n
    for ell in range(2, isqrt(n)+1):
        if remaining % ell == 0:
            factors.append(ell)
            while remaining % ell == 0:
                remaining //= ell
    if remaining > 1:
        factors.append(remaining)
    for ell in factors:
        while n % ell == 0 and scale_e(point, n//ell, p) is None:
            n //= ell
    return n


def run(p):
    assert p > 107 and p % 12 == 11
    assert all(p % d for d in range(2, isqrt(p)+1))
    angular = Angular(p, False)
    roots = []
    for c in range(p):
        o3, o5 = angular.values(c)
        s3, s5 = (slope(c, j, p) for j in (3, 5))
        if (s5*o3-s3*o5) % p:
            continue
        digit = (-o3*inv(s3, p) if s3 else -o5*inv(s5, p)) % p
        lift = c+p*digit
        assert angular.values(lift) == (0, 0)
        a = (c*c-1) % p
        h2 = (a*a-a+1) % p
        character = pow(h2, (p-1)//2, p)
        row = {"C":c, "C_mod_p2":lift, "a":a, "h2":h2,
               "locus": "original" if character == 1 else ("twist" if character == p-1 else "branch")}
        if character == 1:
            h = pow(h2, (p+1)//4, p)
            assert h*h % p == h2
            point = (a, c*h % p)
            assert (point[1]*point[1]-point[0]**3-1) % p == 0
            row["order_on_E0_Fp"] = order_e(point, p)
        roots.append(row)
    fixed = []
    for d,c in MARKS:
        o3,o5 = angular.values(c)
        s3,s5 = (slope(c,j,p) for j in (3,5))
        inert = pow((-d) % p, (p-1)//2, p) == p-1
        a = (c*c-1) % p
        h2 = (a*a-a+1) % p
        character = pow(h2, (p-1)//2, p)
        if inert:
            assert character == 1
        fixed.append({"d":d,"C":c,"d_inert":inert,"h2_character":character,
                      "O3":o3,"O5":o5,"pure_odd":(s5*o3-s3*o5)%p})
    print(json.dumps({"p":p,"odd_roots":roots,"fixed_inputs":fixed},sort_keys=True),flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--primes",nargs="+",type=int,required=True)
    args=parser.parse_args()
    for p in args.primes:
        run(p)


if __name__ == "__main__":
    main()
