# The 960 oriented embeddings and their actual genus signs in R17

For the [R17 joint period](../results/R17-single-genus-period-for-both-original-point-operators.md), each pure quaternion $J=ai+bj+ck$ of norm $30003$ from the marked class sum gives a nonzero nilpotent matrix $N_J$ modulo $137$: its square is zero, and divisibility by $137$ would force $137^2\mid30003$. Use the integral split model $i=\operatorname{diag}(37,-37)$, $j=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ modulo $137$, since $37^2=-1$ there. For $J_*=67i+67j+145k$ choose any $U$ conjugating $N_{J_*}$ into $N_J$. Then the actual genus character in the marked sum is
$$
                   \eta(C)=\left(\frac{\det U}{137}\right).
$$
In fact $H=g b_C^{-1}$ carries $J_*$ to $J$. The idele $H t_C$ still does so, and at every odd prime belongs to the integral local unit group by the R31 ideal construction. Global triviality on positive rational norms allows multiplying $t_C$ by $H$ in the computation of $\chi_{137}\circ N$. Away from $137$ the odd factors are now unramified characters on units, the dyadic character is trivial because $(137/2)=1$, and the real factor is trivial. Thus the remaining local factor is the Legendre character of the determinant of this conjugator at $137$. Any other conjugator differs by a centralizer element of the nilpotent Jordan block, which has square determinant. One may use the cyclic bases $(N_Ju,u)$ and $(N_{J_*}v,v)$: their determinant ratio is the required square class. At least one standard basis vector is cyclic since the nilpotent has rank one.

Every integral pure Hurwitz quaternion has integral coordinates, and for $a^2+b^2+c^2=30003$ all are odd by reduction modulo $8$. Hence each gives a full integral embedding by sending the square root to this quaternion. The conjugation action of $\Gamma$ is the order-24 group of signed permutation matrices of determinant one: the norm-one Hurwitz units give the 12 tetrahedral rotations (generated projectively by $i,j,(1+i+j+k)/2$), and $1+i$ gives a quarter turn about the first axis. Distinct ideal classes give distinct oriented $\Gamma$-orbits: if two transports agree, their rational comparison centralizes $J_*$ and belongs to $k^\times$. At all odd places the ideal-class ideles then differ by that principal scalar and by units in the optimally embedded quadratic order, and at two the single possible ideal factor is principal. The class number is $40$, as is checked in the code below by enumerating primitive reduced positive binary forms of discriminant $-30003$. For a reduced form $(a,b,c)$ the inequalities $|b|\le a\le c$ imply $a\le\sqrt{30003/3}$; impose $b^2+30003=4ac$ and keep $b\ge0$ on either boundary $|b|=a$ or $a=c$. These are complete reduced representatives by Gauss reduction. The direct enumeration below finds exactly $40$ orbits, each of size $24$, so every triple is represented. This verifies the full labelled enumeration independently of the choice of ideal representatives. The equality of the two class-sign counts follows also from the nontrivial genus character. This is a fixed-discriminant enumeration and gives no assertion about the study or auxiliary primes.

The following Python 3 code uses only the standard library. Its output is `960 {-1: 20, 1: 20}`.

```python
"""Exact enumeration of the oriented Hurwitz embeddings for discriminant -30003."""
from collections import Counter
from itertools import permutations, product
from math import isqrt, gcd

D = 30003
ell = 137
root = 37
base = (67, 67, 145)
assert root * root % ell == ell - 1


def embeddings():
    triples = set()
    for a in range(-isqrt(D), isqrt(D) + 1):
        for b in range(-isqrt(D - a*a), isqrt(D - a*a) + 1):
            z = D - a*a - b*b
            c = isqrt(z)
            if c*c == z:
                triples.update(((a,b,c), (a,b,-c)))
    return triples


def orbit(t):
    rotated = set()
    for perm in permutations(range(3)):
        inv = sum(perm[i] > perm[j] for j in range(3) for i in range(j))
        for x,y,z in product((1,-1), repeat=3):
            if x*y*z == (-1)**inv:
                rotated.add(tuple(s*t[i] for s,i in zip((x,y,z), perm)))
    return rotated


def cyclic_det(t):
    a,b,c = t
    # J = [[a*i, -b-c*i], [b-c*i,-a*i]].
    # The determinants of (J e_i, e_i) for i=1,2.
    for value in (c*root-b, -b-c*root):
        if value % ell:
            return value % ell
    raise ValueError("Nonzero square-zero matrix must have a cyclic coordinate vector")


def label(t):
    ratio = cyclic_det(t) * pow(cyclic_det(base), -1, ell) % ell
    return 1 if pow(ratio, (ell-1)//2, ell) == 1 else -1


def reduced_forms():
    out = []
    for a in range(1, isqrt(D//3) + 1):
        for b in range(-a, a+1):
            if (b*b + D) % (4*a):
                continue
            c = (b*b + D) // (4*a)
            if c < a or gcd(a, gcd(abs(b), c)) != 1:
                continue
            if (abs(b) == a or a == c) and b < 0:
                continue
            out.append((a,b,c))
    return out


if __name__ == "__main__":
    assert len(reduced_forms()) == 40
    rows = embeddings()
    assert all(all(c % 2 for c in t) for t in rows)
    remaining = rows.copy()
    classes = Counter()
    while remaining:
        t = min(remaining)
        packet = orbit(t)
        assert len(packet) == 24 and packet <= remaining
        assert {label(u) for u in packet} == {label(t)}
        classes[label(t)] += 1
        remaining -= packet
    print(len(rows), dict(sorted(classes.items())))
```
