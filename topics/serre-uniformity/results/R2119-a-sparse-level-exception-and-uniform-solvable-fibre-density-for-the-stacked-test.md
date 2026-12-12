# A sparse level exception and uniform solvable fibre density for the stacked test

**Theorem (proved).** Fix $A>0$. There is a set of exceptional levels of counting function
$$
                   \ll_A X\exp(-c\sqrt{\log X\log\log X})              \tag{1}
$$
for an absolute $c>0$. At every sufficiently large nonexceptional prime $p\equiv2\bmod3$ the following holds for **all** actual pairs and low types in [the stacked pairing theorem](R2119-a-carmichael-bound-for-unbounded-conductors-by-stacking-principal-series.md). If the ring conductor away from $6p$ has only primes with local unit character of order three, then **at least one** of them belongs to the following set, defined independently of the original pair.

* A Chebotarev set $\mathcal B_p$ of natural density $O(p^{-A})$, with the same upper bound for its relative density under any nonempty Frobenius condition in any finite solvable Galois extension of $\mathbf Q$.
* Only in the norm-seven case, one must also allow the union of the classes
$$
                q^{2a}\equiv1\bmod p,\qquad
                           a\mid p-1,\quad a\le p^{1/3}.             \tag{2}
$$
Its unconditional density is at most $p^{-2/3+o(1)}$.

The conclusion includes integral points. The exceptional count is for the **levels** $p$; the densities are in the conductor primes $q$ at fixed $p$. In particular the theorem does not give a density statement for the prime factors of a prospective exceptional point.

## 1. Levels still allowed by the Carmichael bound

For $p\le X$ put $Y=\exp(\sqrt{\log X\log\log X})$. The number with $3^{v_3(p+1)}>Y$ is at most $X/Y+1$ by divisibility by a fixed power of three. The number with $\tau(p-1)>Y$ is $O(X\log X/Y)$ by the divisor sum. For all others, the asserted necessary bound (2) of the stacked pairing theorem would give
$$
                     \lambda(d)\le Y^{C_2}
$$
with $C_2$ absolute, since $g\le108Y$. For every prime $r\mid d$ one has $r-1\mid\lambda(d)$ by projection. Thus every prime divisor of $p+1=gd$ is at most $Y^{C_3}$ for some absolute $C_3$.

For completeness put $Z=Y^{C_3}$, $u=b\sqrt{\log\log X/\log X}$ with $0<b<1/(4C_3)$. The count of such smooth integers up to $X+1$ is at most
$$
                    (X+1)^{1-u}\prod_{r\le Z}(1-r^{-1+u})^{-1},
$$
where the product is over primes. Its Euler factor product has logarithm $O(Z^u\log\log(3Z))=o(\sqrt{\log X\log\log X})$ by the elementary prime harmonic bound, as $u<1/4$ for large $X$. This proves (1) for the set of levels admitting **any** $d\mid N$ with the required index bound and Carmichael inequality. The thresholds $Y,Z$ are merely used to count that fixed set.

## 2. Nonprimitive principal types

For every $a$ of (2) use the principal characters of order $m=(p-1)/a$. At the joint place above three their inertia orders remain $m$, with projective orders $m'=m/\gcd(2,m)$. This tends uniformly to infinity and divides $p-1$. Consequently the dihedral exclusion and large-image alternative of [the simultaneous inversion theorem, §1](R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md) apply unchanged: projective inertia is fixed by Frobenius, whereas the only possible quadratic sign field is inert at $p$. For a reducible system the character $\lambda$ in that proof now has order $m$ modulo $p$, so the same trace calculation forces $\lambda(q)^2=1$, exactly $q^{2a}=1\bmod p$. At two the impossibility of reducibility for dyadically ramified systems uses $\lambda(2)^2\ne1$, which is **not automatic** for nonprimitive characters. Discard also the $p$ dividing $2^{2a}-1$ for some $1\le a\le X^{1/3}$ when counting up to $X$ (define the exceptional set using $a\le p^{1/3}$). There are $O(X^{2/3})$ by summing the logarithms. This restores the dyadic exclusion. The bound for (2) follows from $\sum_a 2a/(p-1)\le 2p^{1/3}\tau(p-1)/(p-1)$.

In a large projective image over $\mathbf F_{3^j}$ one has $m'\mid3^j\pm1$. Discard the levels admitting this divisibility for any of these $a$ and $j\le(A+3)\log_3 p$. Their number up to $X$ is $O_A(X^{1/3+o(1)})$: $p-1$ is $a$ or $2a$ times a divisor of one of $O_A(\log X)$ integers of polynomial size. On the remaining levels the conditional failure proportion of the test for each large-image system is $O(p/3^j)$, by §2 of the cited theorem. There are still only $O(p^2)$ systems including embeddings **in total** by dimension at the five fixed multiples of $p^2$. The union of their large-image failures gives $\mathcal B_p$ and satisfies the claimed bound on every solvable fibre. All added exceptional levels satisfy (1).

If no factor were in the indicated sets, the hypotheses of the stacked pairing theorem would hold, contradicting §1. This proves the assertion.
