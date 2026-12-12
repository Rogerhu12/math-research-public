# R2461 — A strict quarter bound with a square-root gap for the actual one-sided period and the original Selmer dimension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-strict-quarter-bound-with-a-square-root-gap-for-the-actual-one-sided-period-and-the-original-selmer-dimension.md)。以下保留全部证明正文。

# A strict quarter bound with a square-root gap for the actual one-sided period and the original Selmer dimension

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$. Take $2/3<\beta<0.6759$. Use the order-$r$ quotient on either side of a split auxiliary $q$, where $r=P^+(q-1)>X^\beta$ and $q\asymp X$, and let $d$ be the actual one-sided CM marking at that prime. For a nonidentity character $\theta$ set $u=v_{\zeta_r-1}d(\theta)$, normalized by $v_{\zeta_r-1}(\zeta_r-1)=1$.

**Theorem.** On $\gg_\beta X/\log X$ such $q\le X$ one has simultaneously on both sides, for every nonidentity $\theta$ and at every place above $r$,
$$
 \dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)
        \le u\le \frac{r-1}{4}-\frac{\sqrt r}{2}
                         +O_\beta(r^{1/6}).                           \tag{1}
$$
One may keep a positive lower logarithmic density of study primes $r$ with at least $r^\gamma$ distinct such witnesses for each, for a fixed $\gamma>0$. In particular the first nonzero binomial moment modulo $r$ of each of these original one-sided orbits occurs strictly before the quarter index. The previous [one-sided norm bound](../notes/2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md) was $(1/(4\beta)+o(1))(r-1)$.

## Excluding integral division at the middle index

Write $h=(r-1)/2$ and $S=\lambda d^\iota d$. Use [the simultaneous large entry and energy estimate](../notes/2026-12-12-a-power-saving-energy-bound-and-a-large-entry-of-the-same-integral-one-sided-self-correlation.md), removing the power-saving exceptional set there. Multiply $S$ by a nonzero scalar from a fixed finite list to get an integer vector $a$ of sum zero, using the fixed denominators and the rational lines in that estimate. The common scalar is a unit at all sufficiently large $r$. With $\epsilon$ sufficiently small in that estimate one gets
$$
  \max|a_i|\gg\sqrt q,\qquad
  T:=\frac1r\sum_i a_i^2\ll_\epsilon q^\epsilon(q/r)^{4/3}
                       =o(\sqrt q),\qquad T\ll_\beta r^{2/3}.       \tag{2}
$$
Indeed $4(1-\beta)/3<1/2$ and $4(1-\beta)/(3\beta)<2/3$. The nonzero zero-sum vector gives nonzero values at every primitive root, by irreducibility of the prime cyclotomic polynomial. At $r$ the coefficients of $d$ are integral over an unramified extension, by good reduction and the prime-to-$r$ torsion formula. Cyclotomic inversion fixes these coefficients locally and preserves the valuation. Thus
$$
                   v_{\zeta_r-1} a(\zeta_r)=2u.
$$

We use the [quadratic Gauss transform](../notes/2026-12-12-the-halfway-gap-and-a-sparse-integral-gauss-quotient-for-the-actual-tame-period.md) with the actual energy in place of a uniform coefficient bound. In the cyclic convolution ring let $G$ have coefficients $(i/r)$, the quadratic symbol extended by zero, and put $c=G^\iota a$. Then
$$
         Gc=r a,\qquad \sum_i c_i^2=r^2T,\qquad
         v_{\zeta_r-1}c(\zeta_r)=h+2u.
$$
If $2u\ge h$, all $c_i$ are congruent modulo $r$. Subtracting the same representative of their common fractional part, chosen nearest to zero, from each $c_i/r$ gives an integral vector $b$ with $Gb=a$ and $\sum b_i^2\le4T$. This implies
$$
               \max|a_i|\le\sum_j|b_j|\le\sum_j b_j^2\le4T,
$$
contradicting (2). The large entry is essential here. The energy estimate alone would allow the sparse integral alternative.

Thus $2u<h$. The polynomial interpolating the $c_i\bmod r$ has exact degree $k=h-2u$, by the binomial moment calculation in the Gauss transform. The complete additive Weil bound and the real-part inequality give
$$
              (k-1)\sqrt r\ \ge\
              \left|\sum_i e^{2\pi\mathrm i c_i/r}\right|
                        \ge r-2\pi^2T .
$$
Solving with (2) proves the upper bound in (1).

## Original Selmer dimension and the supply of witnesses

Here $r$ is regular at $q$. Otherwise the determinant-one CM action modulo $r$ with a fixed vector would be the identity, giving $r^2\mid\#E(\mathbf F_q)$, impossible for large $X$ by Hasse. One may include or omit the opposite conductor-prime Euler at will since its augmentation is a unit. By the [integral determinant comparison at arbitrary admissible one-sided conductors](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md), the marked element is an integral multiple of the determinant of the usual finite Selmer complex. At the residual augmentation the cokernel dimension over the CM residue field is $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$: over $K$ the two rational signs are identified by $[\sqrt{-3}]$, and taking one CM coefficient gives dimension $s$ in either splitting type. Equivalently this is the dimension of the residual dual finite group by duality. In a square presentation, unit pivots can be removed until an $s$ by $s$ matrix with entries in the maximal ideal remains. Specialization to $\theta$ sends that ideal into $(\zeta_r-1)$, giving $u\ge s$. Because $u<r-1$, it is the first binomial moment index modulo $r$ also before projection, by reducing the cyclic labels modulo $r$.

Use the splitting population in the one-sided norm proof. Dropping a small fixed lower fraction of the range $q\le X$ and applying (2) on the remaining finitely many dyadic intervals preserves $\gg_\beta X/\log X$ such $q$. That proof's two-linear-form upper-bound sieve removes $r>X^{1-2\gamma}$ at a cost $O(\gamma X/\log X)+O(X/\log^2 X)$. Choose $\gamma$ sufficiently small. Indices up to $X^{1-2\gamma}$ with fewer than $X^\gamma$ witnesses account for at most $X^{1-\gamma}$ primes. For every remaining index the ordinary Brun–Titchmarsh inequality bounds its number of witnesses above by $O_\gamma(X/(r\log X))$. Thus these indices have reciprocal sum bounded below by a positive constant in $(X^\beta,X]$. Summing over disjoint such intervals proves the stated lower logarithmic density. The strict quarter bound still allows a residual dimension at least four and does not decide infinitude of finite usual primaries.
