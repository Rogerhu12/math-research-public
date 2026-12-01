"""One Gaussian coefficient at p=199 from the short model y^2=x^3+a*x+b.

Run with Python 3.8+ and no dependencies. This tests the local coefficient
identity of R1756. It does not test the two global Bernoulli conditions.
"""

from collections import defaultdict
from math import comb
import json


P = 199
CUTOFF = P - 3


def inv(x):
    return pow(x % P, -1, P)


def delta(poly):
    """6*b*d/da - (4/3)*a^2*d/db on the supplied polynomial."""
    out = defaultdict(int)
    for (i, j), v in poly.items():
        if i:
            out[i-1, j+1] += 6 * i * v
        if j:
            out[i+2, j-1] -= 4 * inv(3) * j * v
    return {ij: v % P for ij, v in out.items() if v % P}


def at_gaussian(poly):
    return sum(v for (i, j), v in poly.items() if j == 0) % P


# x = z^(-2) + sum c_w*z^(w-2), c_w=(w-1)*G_w. The coefficient
# ring is F_p[a,b]/(b^4) only during the x-recursion. No omitted
# monomial can contribute at b=0 after at most three applications of delta.
c = [{}, {}, {}, {}, {(1, 0): -inv(5)}, {}, {(0, 1): -inv(7)}]
for w in range(7, CUTOFF+1):
    total = defaultdict(int)
    for v in range(4, w-3):
        for (i, j), f in c[v].items():
            for (s, t), g in c[w-v].items():
                if j+t <= 3:
                    total[i+s, j+t] += f*g
    factor = 6 * inv((w+1)*(w-6)) if total else 0
    c.append({ij: factor*x % P for ij, x in total.items() if factor*x % P})
    assert all(4*i + 6*j == w for i, j in c[w])


def G(w):
    return {ij: x*inv(w-1) % P for ij, x in c[w].items()}


g = G(P-9)
d1 = at_gaussian(delta(G(P-5)))
d2 = at_gaussian(delta(g))
d3 = at_gaussian(delta(delta(delta(g))))
assert (d1, d2) == (0, 74)  # archived p=199 row, used only as a check
s4 = (d3 - 25*inv(3)*d2) * inv(126) % P

# Independent S4 check without delta or the Kronecker heat relation:
# H_r=z^r*sigma^(r)/sigma, W=z*zeta. H_(r+1)=(z*d/dz-r+W)*H_r.
W = [1] + [0]*CUTOFF
for w in range(4, CUTOFF+1):
    W[w] = -at_gaussian(G(w)) % P
H = [1] + [0]*CUTOFF
for r in range(4):
    H = [((i-r)*H[i] + sum(W[j]*H[i-j] for j in range(i+1))) % P
         for i in range(CUTOFF+1)]
assert H[CUTOFF] == s4  # z^(p-7) in sigma''''/sigma
beta = comb((P-1)//2, (P-3)//4) % P
candidate = -9*s4*inv(2*beta**2*d2) % P
assert candidate*(s4*inv(2*beta**3) + d2*candidate*inv(9*beta)) % P == 0
legendre = pow(candidate, (P-1)//2, P)
descent = {0: "center", 1: "t^p=t", P-1: "t^p=-t"}[legendre]

print(json.dumps({"p": P, "delta_G_p_minus_5": d1, "delta_G_p_minus_9": d2,
                  "delta3_G_p_minus_9": d3, "S4": s4, "S4_sigma_check": H[CUTOFF],
                  "beta": beta, "T_candidate": candidate, "quartic_descent": descent,
                  "bernoulli_conditions_tested": False}, sort_keys=True))
