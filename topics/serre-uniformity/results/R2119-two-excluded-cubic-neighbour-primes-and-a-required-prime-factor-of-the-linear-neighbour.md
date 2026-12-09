# Two excluded cubic-neighbour primes and a required prime factor of the linear neighbour

Use the four fixed curves $M_d:y^2=x^3+(3d)^3$, their generators $G_d$, and the reconstruction in [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md). Let $B_r^2$ be the denominator of $x([r]G_d)$. Suppose $B_r=Z^p>1$ for prime index $r>3$ and prime exponent $p>37$ in the reconstructed branch, so the actual rational non-CM $F_r$ and the fixed CM $A_d$ have isomorphic $p$-torsion. Their invariants are $j_r=(-4x([r]G_d)/d)^3$ and $j_A=(-4x(G_d)/d)^3$. Write $\delta=\pm1$ for the residue of $r$ modulo 3 and put

$$
 n=|\delta r-1|/6,\qquad V_r=(r^2+\delta r+1)/3,\qquad
 X=1+(r/p)^2.

$$

1. For **every** such pair, $7\nmid V_r$ and $19\nmid V_r$. The assertion here needs no bound on $r/p$; one fixed auxiliary prime for each of eight rows below tests both possible roots. The finite local trace tests are a calculation on the four fixed curves.
2. For the sufficiently large original pairs with $n>1$, one has

$$
       \min\{\log\log p,\ \log P^-(n)\}\ll_d X .                       \tag{1}

$$
Consequently, whenever $n$ is a prime power, $r\gg_d p\sqrt{\log\log p}$ for large original $p$. The same conclusion holds if $P^-(n)$ is at least a fixed positive power of $\log p$, with the constant allowed to depend on that power. This applies to both congruence classes of the prime complementary factor, including those that passed the oriented congruence modulo 7 or 19.
3. At any fixed upper bound $D$ for $r/p$, and all sufficiently large original pairs therein, both $n$ and $V_r$ have a prime factor bounded in terms of $d,D$ and another prime factor tending to infinity. The four factors are distinct since $\gcd(n,V_r)=1$. The large factors are $\gg_d\sqrt{\log p}$ in $n$ and $\gg_d\log p$ in $V_r$, with sufficiently large $p$ for the given $D$. In particular this rules out the entire case in which $n$ has just one distinct prime factor, even when $V_r$ has arbitrarily many prime factors.

## The local calculation

Set $u=-\delta r$, so $u\equiv5\bmod6$ and $V_r=(u^2-u+1)/3$; the ordinate sign in $[u]G_d$ does not change $j_r$. If $7\mid V_r$ the two residues of $u$ modulo 42 are $5,17$. If $19\mid V_r$ the two residues modulo 114 are $-7,-49$. This follows by evaluating $u^2-u+1$ modulo 7 or 19 and combining with the class modulo 6.

In the table $q$ is a fixed auxiliary prime, $m$ is the order of $G_d\bmod q$, $s_1,s_2$ are the two indicated residues and $j_i=(-4x([s_i]G_d)/d)^3\bmod q$. All three invariants in each row avoid 0 and 1728 modulo $q$. The last entries give the three Frobenius traces of the particular models $Y^2=X^3+3hX+2h$, where $h=j/(1728-j)$, in the same order as the invariants.

| $d$ | prohibited divisor | $q$ | $m$ | $s_1,s_2$ | $j_A,j_1,j_2$ | traces |
|---:|---:|---:|---:|:---|:---|:---|
| 19 | 7  | 31 | 14 | 5, 17 | 4, 16, 15 | 0, −6, −6 |
| 43 | 7  | 19 | 14 | 5, 17 | 7, 11, 12 | 0, 6, −6 |
| 67 | 7  | 41 | 21 | 5, 17 | 32, 13, 25 | 0, −6, 6 |
| 163 | 7 | 31 | 14 | 5, 17 | 4, 16, 15 | 0, −6, −6 |
| 19 | 19 | 79 | 38 | −7, −49 | 64, 18, 14 | 0, −12, 6 |
| 43 | 19 | 61 | 38 | −7, −49 | 9, 27, 53 | 0, 12, −6 |
| 67 | 19 | 61 | 38 | −7, −49 | 41, 58, 37 | 0, −6, −6 |
| 163 | 19 | 79 | 38 | −7, −49 | 17, 67, 33 | 0, −6, 6 |

Indeed $m\mid6\ell$ in the row for $\ell=7,19$; hence $[u]G_d=[s_i]G_d$ in the indicated reduction. A curve with this integral unit invariant, different from 1728 modulo $q$, is locally a quadratic twist of a good model. For $q\ne p$ the actual $F_r[p]$ is unramified since $A_d$ has good reduction. A ramified quadratic twist would have nontrivial scalar inertia at the odd prime $p$, so $F_r$ has good reduction there as well. Therefore a residual isomorphism forces the *squares* of the two displayed traces to agree modulo $p$, regardless of the twists. The discrepancy has absolute value 36 or 144 and has no prime factor greater than 3. If $q=p$, the reference has supersingular reduction (trace zero in the table); the candidate has potentially good ordinary reduction (trace $\pm6$ or $\pm12$). A quadratic twist of ordinary good inertia preserves its ordinary line over the algebraic closure, with tame projective inertia of order $p-1$, whereas good supersingular inertia of $A_d$ has projective order $p+1$. This excludes the equality at the coefficient prime as well. Alternatively the known mandatory potential supersingularity for the actual curve suffices.

The certificate uses only short finite-field arithmetic; the following Python reproduces the eight rows and checks the actual orders. The sign of each rational generator can be chosen freely, since all the evaluated functions use its abscissa.

~~~python
from math import isqrt

def row(d, A, ell, q):
    xg = 3*d*A
    yg = isqrt(xg**3 + (3*d)**3)
    assert yg*yg == xg**3 + (3*d)**3
    G = (xg % q, yg % q)

    def add(P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        x,y = P
        u,v = Q
        if x == u and (y+v) % q == 0:
            return None
        if x == u:
            slope = 3*x*x*pow(2*y, -1, q) % q
        else:
            slope = (v-y)*pow(u-x, -1, q) % q
        z = (slope*slope-x-u) % q
        return z, (slope*(x-z)-y) % q

    multiples = [None, G]
    while True:
        P = add(multiples[-1], G)
        if P is None:
            break
        multiples.append(P)
    m = len(multiples)
    assert (6*ell) % m == 0

    def j(a):
        P = multiples[a % m]
        assert P is not None
        return pow((-4*P[0]*pow(d, -1, q)) % q, 3, q)

    def trace(v):
        assert v not in (0, 1728 % q)
        h = v*pow(1728-v, -1, q) % q
        def legendre(z):
            s = pow(z % q, (q-1)//2, q)
            return s if s < 2 else -1
        return -sum(legendre(x**3 + 3*h*x + 2*h) for x in range(q))

    residues = (5, 17) if ell == 7 else (-7, -49)
    js = list(map(j, (1, *residues)))
    traces = list(map(trace, js))
    assert traces[0] == 0 and all(abs(a) in (6,12) for a in traces[1:])
    return m, js, traces

for ell in (7,19):
    for d,A,q7,q19 in ((19,8,31,79), (43,80,19,61),
                         (67,440,41,61), (163,53360,31,79)):
        q = q7 if ell == 7 else q19
        print(d, ell, q, row(d,A,ell,q))
~~~

## Application of the oriented comparison

Use §§4–5 of the [effective oriented comparison of the nonreal neighbour](R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences.md) and §6 of the [signed integer comparison of the linear neighbour](R2119-the-coefficient-and-the-index-cannot-coincide-in-the-four-original-mordell-sequences.md). Take $W=\exp(C_dX)$ with the common sufficiently large constant in those results. If $\log p\le C'_dW^4$, (1) follows immediately. Otherwise the full part $n_0$ of $n$ supported at primes at most $W$ is itself at most $W$; in the signed comparison

$$
 s=\delta(1+6b),\quad
 b=\operatorname{sgn}(\delta r-1)\Big(\frac{n/n_0}{3}\Big)n_0,\quad
 r-s\in6t\mathbf Z.

$$
The oriented comparison further gives $\operatorname{rad}((s^2+\delta s+1)/3)\mid r-s$, **including the bounded-norm exceptions to the full-ideal comparison**. If $n_0=1$, then $s$ is one of $7\delta,-5\delta$. Its neighbour norm is 19 or 7. The displayed radical divisibility transfers this very prime to $V_r$, in contradiction with the table. Therefore $n_0>1$, proving (1).

If $n$ is a prime power then in the same size range all of it divides $n_0$, so $n\le W$, giving $\log r\ll_d X$. For sufficiently large pairs $\log p\ll_d\log r$: with $B_r=Z^p>1$ the fixed-curve height estimate gives $p\log2\le \log B_r\ll_d r^2$. Thus already $\log\log p\ll_d X$; in either size range $r\gg_d p\sqrt{\log\log p}$ as $p$ grows. Finally in a bounded-ratio window $r\to\infty$, hence $n>n_0$ for large pairs, and its other prime factors obey the [quantitative divisor gap](R2119-a-divisor-gap-for-the-four-original-mordell-indices-and-the-reduction-order-at-the-coefficient-prime.md), §3. Its lower endpoint is fixed once d,D are fixed. In its upper endpoint, the coefficient of the quadratic ordinate-height term depends only on d; hence one can take a constant c_d times sqrt(log p), after increasing the threshold for p in terms of D. This justifies the indicated lower bound for a large prime factor. The corresponding statement for $V_r$ follows from the effective nonreal divisor gap, with $V_r\to\infty$. The identity $V_r=12n^2\pm6n+1$ proves the asserted coprimality. These conditions allow $n$ and $V_r$ each to have both small and large prime factors.

The finite certificate above is checked on eight fixed auxiliary fields, with both roots in each row; it is independent of a search over the original coefficient primes. The new coverage is the whole rough linear-neighbour branch via the oriented comparison, including all prime-power linear neighbours in the small-ratio window. General pairs with both a small and a large prime factor in each neighbour remain subject to the other recorded conditions.
