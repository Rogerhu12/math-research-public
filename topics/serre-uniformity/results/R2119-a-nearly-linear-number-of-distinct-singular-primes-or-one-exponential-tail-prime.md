# A nearly linear number of distinct singular primes or one exponential-tail prime

**Theorem (proved).** Fix $0<\varepsilon<1/4$. Use [the all-level compulsory multiplicity theorem](R2119-unconditional-in-the-inert-level-nearly-quadratic-singular-multiplicity.md), with all its hypotheses on the actual pair and local characters. At **every** sufficiently large inert $p$, the conductor away from $6p$ satisfies at least one of the following.

1. Some prime factor satisfies $q^{2a}=1\bmod p$ for some $a\mid p-1$, $a\le A_*=\exp((\log\log p)^2)$.
2. Some prime factor belongs to a Chebotarev set of relative density at most $\exp(-p^\varepsilon)$ in **every** nonempty Frobenius condition in **any** finite solvable Galois extension of $\mathbf Q$.
3. There are at least $p^{1-2\varepsilon}$ distinct prime factors at each of which some irreducible residual system of the test is singular.

The sets in 1 and 2 are independent of the actual curve. The set in 1 has density $\le 2 A_*^2/(p-1)$. In the four dyadically ramified families it can be omitted if $\operatorname{ord}_p(2)>2A_*$, missing only $X^{o(1)}$ levels up to $X$. No power-saving exception in the level is used in the three-way alternative.

## 1. The single-system estimate with moving index

Put $n=p-1$ and take $\xi$ primitive modulo $p$. For each $s\bmod n$ with $a=\gcd(s,n)\le A_*$ use the principal pair for $\xi^s$. There are $O(p)$ complex lines at each such label, including all five families, by the invariant-space dimensions. For each line with irreducible residual representation the projective image has the large form of [the inversion theorem](R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md): the same proof excludes dihedral groups since the projective inertia order $m=n/\gcd(2s,n)$ exceeds five and divides $p-1$. Write the projective field size as $Q=3^j$, and let $h$ be the least positive integer with $3^h\equiv\pm1\bmod m$. Then $h\mid j$.

For the enlarged bad event of §1 of [the concentration theorem](R2119-an-all-level-concentration-bound-for-weighted-singular-principal-series.md), write $p+1=T m+2$ with $T=\gcd(2s,n)\le2A_*$ and $Q=km+\delta$, $\delta=\pm1$. A split bad invariant requires the order of $z^2$ to divide both $p+1$ and $Q+\delta'$ for a sign $\delta'$. Their gcd divides
$$
                               2k-T(\delta+\delta').
$$
This cannot vanish, since $k\ge1$ and vanishing would give $Q=p$. The number of invariant values is consequently $O(\min(p,k+T))$, including zero. As $Q\ge m-1$ and $m=n/T$, the failure proportion on every simple-group coset is
$$
                    \ll \min(A_*^2/p,\ p\,3^{-h}).                    \tag{1}
$$
Reducible systems can fail only under 1, by the trace computation of [the nonprimitive inversion proof](R2119-a-sparse-level-exception-and-uniform-solvable-fibre-density-for-the-stacked-test.md). At two in the ramified families reducibility itself forces $2^{2a}=1\bmod p$. The number of primes up to $X$ violating the stated order condition is at most the sum of the logarithms of $2^r-1$ for $1\le r\le 2\exp((\log\log X)^2)$ divided by $\log 2$, hence $X^{o(1)}$.

## 2. Concentration over all principal indices

Let $D(q)$ be the number of labelled irreducible lines failing the enlarged test at $q$, divided by $C_0 p$ with $C_0$ large enough that each label has weight at most one. Work with all five families. Group the labels by orbits of $\xi^{2s}$ under cubing and inversion. Each class $i$ has size $s_i\le4h_i$ where $h_i$ is its common $h$. The proof of independence in §2 of the concentration theorem applies verbatim: a diagonal between two projective factors forces the same inertia-ratio orbit, even for unequal initial principal orders. Conditional on an element of the prescribed solvable extension enlarged by the quadratic quotient fields, the bad class weights $Y_i$ are independent, each bounded by $4h_i$, and satisfy
$$
                      \mathbf E Y_i\ll s_i\min(A_*^2/p,p\,3^{-h_i}).
$$

Take $y=p^{3\varepsilon/2}$ and $\lambda=\log y/(64\log p)$. Since $\sum_i s_i\le p$, the exponential-moment calculation gives
$$
 \log\mathbf E e^{\lambda D(q)}
   \ll \lambda A_*^2 \max_{h\ge1}
                 \min(1,p^2 3^{-h})e^{4h\lambda}
   \ll \lambda A_*^2 y^{1/4}=o(\lambda y).
$$
Define the set in 2 by $D(q)\ge y$, excluding $q\mid6p$. Exponential Markov and Chebotarev give the asserted relative density after averaging over any allowed solvable condition.

If neither 1 nor 2 occurs, every actual prime can account for at most $C_0 p^{1+3\varepsilon/2}$ lines and no reducible one. Since the union accounts for at least $p^{2-o(1)}$ by the cited all-level theorem, the number of different primes with a failing irreducible line is at least $p^{1-3\varepsilon/2-o(1)}\ge p^{1-2\varepsilon}$. This proves 3. Even the exponential upper bound on a prime density does not by itself rule out a factor of an actual conductor.
