# Individual prime-index coefficients of the original cubic test have factorial denominator on a positive proportion of study primes

Let $C(w)=\sum c_dw^d$ be the [fixed central test of the original curve](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md), and let $b_p$ be the least positive rational integer with $b_pc_{p-1}\in\mathcal O_K$. For the set $\mathcal P_X$ of split primes in $[X,2X]$ one has
$$
 \liminf_{X\to\infty}\frac1{|\mathcal P_X|}
          \sum_{p\in\mathcal P_X}\frac{\log b_p}{p\log p}
                   \ \ge\ c_*=\frac{5-\log 6}{24}.                   \tag{1}
$$
Consequently, for every $0<c<c_*$ a proportion at least $(c_*-c)/(1/2-c)-o(1)$ of these study primes satisfies $b_p\ge \exp(c\,p\log p)$. The upper bound $\log b_p\le(1/2+o(1))p\log p$ follows from the [full denominator theorem](2026-12-13-the-exact-denominator-growth-of-the-original-prime-index-cubic-series-for-usual-primary-finiteness.md). The external denominators underlying (1) occur in the individual coefficient tested for each such $p$.

## Counting the bad low digits

Let $\ell\equiv1\bmod3$ be an external prime, $e=\ell-1$, $q=\ell e$, and $\theta=\log\ell/\log X$. Write $p-1=r+ke$ with $0\le r<e$. In the range $X^\epsilon\le\ell\le X^{5/12-\epsilon}$ the [uniform split-place formula](2026-12-13-all-residue-classes-in-the-original-cubic-series-and-a-quarter-factorial-denominator-on-prime-indices-in-short-intervals.md) gives
$$
                  -v_\ell(c_{p-1})=k+2s,\quad
          s=\lfloor\log_\ell k\rfloor,\quad a=\lfloor k/\ell^s\rfloor, \tag{2}
$$
when $r>0$, $h_a\ne0$ and $A_r(k)\ne0\bmod\ell$ in the notation of that formula. Indeed the remaining factor $r+1-k$ is the reduction of $p$ and is a unit.

Consider the $\phi(q)/2$ reduced classes modulo $q$ with residue $1\bmod6$. Each allowed residue $r+1$ modulo $e$ has $\ell-1$ choices of $k\bmod\ell$. For $r>0$ the polynomial $A_r(k)$ excludes at most $r/6-1$ choices. For $r=0$ exclude them all. The total fraction of these reduced classes excluded is at most $1/12+o(1)$ uniformly as $\ell\to\infty$. In detail, for $0\le t\le1$ the number of $b\le te$ coprime to $e$ with $b\equiv1\bmod6$ is $t\phi(e)/2+O(2^{\omega(e)})$ by inclusion-exclusion over the prime divisors other than two and three. Partial summation gives an average $r=e(1/2+o(1))$. The fraction from $r=0$ is $2/\phi(e)$. These estimates are uniform, since $2^{\omega(e)}=e^{o(1)}$.

For each such bad reduced class, the interval Brun–Titchmarsh inequality bounds its number of primes in $[X,2X]$ by $2X/(\phi(q)\log(X/q))$, up to an immaterial endpoint. Since $|\mathcal P_X|\sim X/(2\log X)$, the proportion lost at the low digit for this $\ell$ is at most
$$
                         \frac{1}{6(1-2\theta)}+o(1).                 \tag{3}
$$
The error is uniform over the range under consideration. [H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134](https://doi.org/10.1112/S0025579300004708).

## The high digit and the mean over study primes

Remove fixed $\delta$-neighborhoods of the finitely many reciprocal integers $1/j$ on the exponent interval. Then $s\ge1$ is constant as $p$ ranges from $X$ to $2X$, and the largest $a$, denoted by $A$, exceeds a fixed positive power of $X$. The [interval zero bound for $h_a$](2026-12-13-a-positive-factorial-denominator-remains-on-the-actual-prime-indices-of-the-original-cubic-test.md) gives $O(\ell^s(1+A^{3/4}))$ values of $k$ with $h_a=0$. Each $k$ corresponds to at most $e$ integers $p$. This excludes $O(X/A^{1/4})=o(|\mathcal P_X|)$ further possibilities, uniformly for fixed $\epsilon,\delta$.

Thus a proportion at least $1-1/(6(1-2\theta))-o(1)$ of the study primes makes (2) hold. On this set $k/p=(1-o(1))/e$, uniformly. Sum (2) after multiplying by $\log\ell/(p\log p)$ and averaging over the study primes. The harmonic prime sum over split $\ell$ gives the measure $\tfrac12\,d\theta$ after normalization by $\log X$, by the prime number theorem modulo three and partial summation. Let $\delta$ and then $\epsilon$ tend to zero. The resulting lower constant is
$$
             \frac12\int_0^{5/12}
                 \left(1-\frac1{6(1-2t)}\right)dt
                      =\frac{5-\log6}{24}.
$$
The stated proportion above any smaller fixed $c$ now follows from the individual upper bound. This calculation uses only external primes $\ell\le X^{5/12}$. It gives no divisibility conclusion at the study place itself.
