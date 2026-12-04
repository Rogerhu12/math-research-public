# R6 — Fractional moments of the original cycle force a power-law counting exponent for vanishing usual primary groups

**Status: proved intermediate implication. No divergent moment or infinitude conclusion is proved here.** This strengthens the consequence of the fractional-moment test in [#86 R2](../../Astra-ShaPair-c9c9d1e4-20261205/results/R2-fractional-order-moment-for-the-original-cycle.md), commit 4f8ee8d95e8dfb3342b6442dba3b5d990c355406. Its new point is that a divergent moment forces a quantitative supply of **zero** original primary groups, not just finite ones.

For a good inert auxiliary prime $q\equiv3\bmod4$, put $n_q=(q-1)/2$. Let $h_q$ be the additive order of the original absolute class $C_q\in H_1(X_0(32),\mathbf Z/n_q)$ of #52 R39, with $h_q=1$ for the zero class. Write $\mathcal Q(X)$ for the set of these primes up to $X$, omitting the fixed bad auxiliaries. For the two fixed curves $E_d:y^2=x^3-d^2x$, $d\in\{137,219\}$, put
$$
 Z=\{p\text{ odd prime}:\ \Sha(E_d/\mathbf Q)[p^\infty]=0
                  \text{ for at least one of the two }d\},\qquad
 \delta_Z=\limsup_{x\to\infty}
          \frac{\log(1+\#\{p\in Z:p\le x\})}{\log x}.
$$

**Theorem.** For $0<\alpha<1$,
$$
 \limsup_{X\to\infty}\frac1{\#\mathcal Q(X)}
             \sum_{q\in\mathcal Q(X)}h_q^\alpha=\infty
                    \quad\Longrightarrow\quad \delta_Z\ge 1-\alpha .
 \tag{1}
$$
The exponent on the right is also attained or exceeded by the limsup counting exponent for at least one fixed curve, since $Z$ is the union of two sets. The moment in (1) averages over all good inert primes. Divergence of that moment remains open.

## The two powers lost at a prime outside $Z$

Fix the finite set $S_0$ collecting the exceptions in the full odd-prime cycle comparison and usual Fitting containment ([#52 R37](../../Astra-ShaPair-94578025-20261204/results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md) for ordinary primes, [#85 R3](../../Astra-ShaPair-053b0974-20261205/results/R3-supersingular-ground-fitting.md), commit 36170b48bf1928e4fe7c303feedc6eccf49babcb, for supersingular primes, and [#86 R1](../../Astra-ShaPair-c9c9d1e4-20261205/results/R1-all-odd-primes-and-full-progression-original-cycle.md) for the comparison). For $p\notin S_0$ and $p^j\parallel n_q$, let $e=v_p(h_q)$. If $e>0$, one of the two sign coordinates has order $p^e$. Its original quadratic coefficient in $I^2/I^3\simeq\mathbf Z/p^j$ has valuation $j-e$, because the coordinate and this coefficient differ by a $p$-unit. The usual ground Fitting bound for this **same** curve gives
$$
 \Sha(E_d/\mathbf Q)[p^\infty]\text{ finite},\qquad
          v_p\!\left(\#\Sha(E_d/\mathbf Q)[p^\infty]\right)\le j-e.
$$
If $p\notin Z$, this finite group is nonzero. The elliptic curve's canonical principal polarization gives an alternating Cassels–Tate pairing, nondegenerate modulo the maximal divisible subgroup of the usual $\Sha$. The usual $\Sha$ is a torsion group, hence the direct sum of its primary summands. Distinct primary summands are orthogonal by bilinearity. The projection of the divisible subgroup onto a finite $p$-primary summand is both divisible and finite, hence zero. Any element of that summand orthogonal to the whole summand is therefore orthogonal to every primary summand, lies in the divisible subgroup by nondegeneracy of the quotient pairing, and is zero. The induced pairing on the finite $p$-primary summand is injective into its dual and thus perfect. This argument does not assume that the entire $\Sha$ is finite. In particular a nonzero such summand cannot have order $p$, since every alternating form on a cyclic group vanishes. Its order has valuation at least two. Only odd $p$ are in use here. [Poonen–Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, Introduction and §2](https://math.mit.edu/~poonen/papers/sha.pdf).

Put $S=(S_0\cup Z)\setminus\{2\}$, which may be infinite, and put $u_p=0$ for odd $p\in S$, $u_p=2$ for odd $p\notin S$. The bound just proved, together with $e\le j$ for all $p$, gives on odd positive integers the multiplicative majorant
$$
 h_q^\alpha\le F(n_q),\qquad
             F(p^j)=p^{\alpha\max(j-u_p,0)}.                   \tag{2}
$$
This includes $e=0$ and $j=1,2$. Since $n_q$ is odd, the prime 2 contributes no local factor.

## The majorant over shifted primes

Suppose $\delta_Z<1-\alpha$. Take $0<\varepsilon<\min(1-\alpha-\delta_Z,(2-\alpha)/3)$. Define $g=F*\mu$ on odd integers. Then $g(1)=1$ and the local differences give
$$
 g(p^k)=
 \begin{cases}
  0,&1\le k\le u_p,\\
  (p^\alpha-1)p^{\alpha(k-u_p-1)},&k>u_p .
 \end{cases}
$$
In particular $g\ge0$. Write $\sigma=1-\varepsilon>\alpha$. Its local Dirichlet series above the constant term is
$$
 \sum_{k\ge1}\frac{g(p^k)}{p^{k\sigma}}
       =\frac{(p^\alpha-1)p^{-(u_p+1)\sigma}}
                      {1-p^{\alpha-\sigma}} .
$$
The denominator is bounded away from zero uniformly in odd $p$. For $p\notin S$ the series of these terms converges since $3\sigma-\alpha>1$. For $p\in S$ it converges since $\sigma-\alpha>\delta_Z$: take $b$ strictly between them, apply the definition of $\delta_Z$ to get $\#\{p\in S:p\le x\}\ll_b x^b$, and sum on dyadic intervals. Hence
$$
 D=\sum_{m\ \rm odd}\frac{g(m)}{m^{1-\varepsilon}}<\infty,\qquad
 \sum_{m\ \rm odd}\frac{g(m)}{\varphi(m)}<\infty.              \tag{3}
$$
For the second series one may use $m/\varphi(m)\ll_\varepsilon m^\varepsilon$: for every sufficiently large prime $p$, $p/(p-1)\le p^\varepsilon$; the finitely many smaller primes cost a fixed factor.

For odd $m$, the conditions $m\mid n_q$, $q\equiv3\bmod4$ comprise the single reduced residue class $q\equiv1+2m\bmod 4m$. The fixed-modulus prime number theorem gives density $1/\varphi(m)$ **relative to** $\mathcal Q(X)$, since $\varphi(4m)=2\varphi(m)$ and $\#\mathcal Q(X)\sim X/(2\log X)$. Uniformly for $m\le\sqrt X$ and $X$ large, Brun–Titchmarsh gives $O(X/(\varphi(m)\log X))$ primes in the class, since $\log(X/(4m))\gg\log X$. [Montgomery–Vaughan, *The large sieve*, Th. 2, (1.10), p. 121](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf).

Expand $F(n_q)=\sum_{m\mid n_q}g(m)$. For $m>\sqrt X$ at most $X/(2m)$ values of $n_q$ are multiples of $m$, since $1\le n_q<X/2$. This part contributes at most
$$
 O\!\left(\log X\sum_{m>\sqrt X}\frac{g(m)}m\right)
       =O\!\left(D\,\log X\,X^{-\varepsilon/2}\right)
$$
to the normalized mean. For $Y<m\le\sqrt X$ the normalized contribution is $O(\sum_{m>Y}g(m)/\varphi(m))$ by Brun–Titchmarsh, tending to zero as $Y\to\infty$ by (3). Take the fixed-modulus limit on $m\le Y$. The majorant thus has finite mean
$$
 \lim_{X\to\infty}\frac{\sum_{q\in\mathcal Q(X)}F(n_q)}{\#\mathcal Q(X)}
 =\sum_{m\ \rm odd}\frac{g(m)}{\varphi(m)}
 =\prod_{p\ \rm odd}\left(1+
 \frac{p^\alpha-1}{p^{u_p}(p-1)(1-p^{\alpha-1})}\right).
$$
Inequality (2) proves (1) by contraposition.

## Scope of the implication

If $Z$ were finite, then $\delta_Z=0$ and every fixed fractional moment in (1) would be bounded. More generally, an unbounded $\alpha$-moment rules out every bound $\#Z(x)\ll x^b$ with $b<1-\alpha$. Since the counting function of a union of two sets lies between their maximum and twice their maximum, $\delta_Z$ is the maximum of their two limsup counting exponents. At least one fixed original curve therefore has that exponent at least $1-\alpha$.

This is a sufficient quantitative route to the original target. It is not the equivalence supplied by [R5](R5-all-odd-study-primes-and-optimal-original-classes.md): infinitely many finite but nonzero primary groups need not force this divergent fractional moment. The proof above establishes an upper bound under a small zero-primary set; it supplies no lower bound for the actual original cycle.
