# One integral correction restoring the original study window at every marked prime in an interval

Keep the fixed coefficient field $F$ and the [class-polynomial multiplier](2026-12-10-class-polynomials-removing-the-first-horizontal-poles-and-their-transfer-at-a-different-study-prime.md) $M_N$. It has degree $d=O(N/\log N)$, logarithmic height $O(N)$ and constant term one. There is a polynomial $B_N\in\mathcal O_F[t]$, depending only on $M_N$ and $N$, with
$$
 B_N(0)=1,\qquad \deg B_N\le N,\qquad
      \max_{\sigma,i}\log^+|\sigma([t^i]B_N)|=O_F(N),              \tag{1}
$$
such that the three series $v_N=B_N M_N f$, for $f=f_+,f_-,f_0$, retain the common denominator and archimedean bounds of the class-polynomial theorem. The unchanged marked coefficient itself satisfies
$$
 \begin{aligned}
 [t^p]v_N&\equiv [t^p]f_+ \pmod p && (f=f_+,\ p\text{ split}),\\
 [t^{p+2}]v_N&\equiv [t^{p+2}]f_- \pmod p && (f=f_-,\ p\text{ inert})
 \end{aligned}                                                     \tag{2}
$$
for every sufficiently large study prime $N/2\le p\le N-2$, simultaneously at all places of $F$ above $p$. The construction uses no coefficient of the Heegner differential.

Indeed let $P_N$ be the product of the rational primes in the interval, excluding the fixed bad set. By the discriminant separation in the class-polynomial theorem, all reciprocal orbit coordinates appearing in $M_N$ are units at every place over these primes. The polynomial is integral there with unit leading coefficient and constant one. Its image in $(\mathcal O_F/P_N)[t]/(t^{N+1})$ has a unique inverse. Lift that inverse coefficientwise to $\mathcal O_F[t]$, with constant exactly one. To bound the lifts, use a fixed integral basis of $\mathcal O_F$ over $\mathbf Z$ and choose every basis coordinate in $[0,P_N-1]$. A single bound on each coefficient works at every archimedean embedding by the triangle inequality in this basis. Since $\log P_N\le O(N)$, this proves (1), independently of the degree of $M_N$ and the heights of its characteristic-zero inverse coefficients.

For each $p\mid P_N$ the nonconstant coefficients of $B_NM_N$ through degree $N$ are zero modulo $p$. Multiplication consequently preserves the truncation of any $p$-integral series to any integral window through degree $N$. Apply this through degree $p$ or $p+2$, where the marked original series is integral by its seventh-order zero and the horizontal estimates. This proves (2). At all finite places multiplication by $B_N$ never enlarges the common clearing denominator. At every archimedean place the possible increase in the logarithm of a coefficient maximum is at most $O_F(N)+\log(N+1)$ by convolution. Thus the inverse in (2) costs $O(N)$ in archimedean logarithmic size; it adds nothing to the fractional-factorial denominator estimate.

There is a degree cost to preserving a whole window independently of its input. At any one of these primes for which $d>0$, the leading coefficient of $M_N$ is a unit. If $B(0)=1$ and $M_N B\equiv1\bmod (p,t^{N+1})$ with $\deg B\le N-d$, then their reductions have product exactly one in the polynomial ring over each residue field above $p$. This is incompatible with the positive degree of the reduction of $M_N$. In particular the correction for the whole window has degree at least $N-d+1$. The smaller-degree transport in formula (7) of the class-polynomial theorem instead uses one specified coefficient functional.

The new series depend on the window. The congruences apply to all study primes in that window, retaining their individual ordinary or inert marked readouts. A lower estimate for these residues, or an upper bound on their simultaneous divisibility sharp enough for the original Sha problem, is still needed.
