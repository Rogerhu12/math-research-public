# R2731 — Near-linear exterior Kummer rank on the original star-eligible prime rows for almost all moving study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-near-linear-exterior-kummer-rank-on-the-original-star-eligible-prime-rows-for-almost-all-moving-study-primes.md)。以下保留全部证明正文。

# Near-linear exterior Kummer rank on the original star-eligible prime rows for almost all moving study primes

Let $0<\epsilon<1/20$ and
$$
                     X^{2/5+\epsilon}\le T\le X^{1/2-\epsilon}.
$$
For every fixed $B>0$, all but $O_{B,\epsilon}(T/\log^B X)$ primes $t\in[T,2T]$ have the following property. Use only strong-ray row primes $X<q\le2X$ for which
$$
                       t\parallel q-1,\qquad t\nmid a_q(E_{225})-2. \tag{1}
$$
The actual **starred** norm-one representatives $W_q^{a_q(E_{225})-2}$ on these rows span a space of dimension
$$
                               \gg_\epsilon X/(t\log^3 X)           \tag{2}
$$
in $K^\times/K^{\times t}$ even modulo all elements supported on primes of norm at most $\sqrt{3X}$. On the $\mathbf F_t$-relations of all the [short starred representatives](../notes/2026-12-12-every-split-angular-product-from-periodic-directions-of-norm-at-most-the-square-root-of-three-halves-times-the-prime.md) from these same rows the lower bound (2) still holds, for large $X$. All row residue groups therefore admit a quotient of order exactly $t$, and the original star exponent is invertible in that quotient. Unlike a rank statement on arbitrary row primes, these rows simultaneously satisfy the two residue tests needed to detect the given moving $t$.

Here $K=\mathbf Q(\sqrt{-3})$ and $W_q$ is the true angular lift of $Z_q^2$ modulo roots of unity. Squaring and the quotient by the six global units preserve the $t$th-power test at these $t$. Independence in this theorem concerns oriented exterior valuations; the theorem does not assert a nontrivial value in the individual diagonal residue groups.

## Counting the eligible rows after the short-window exceptional set

Put $H=X^{4/5+\epsilon}$ and partition the middle portion of $[X,2X]$ into consecutive row intervals of length $H$, discarding at most two partial end intervals. The partition can extend past the endpoints of a fixed middle interval, so as to cover, for example, the whole of $[4X/3,5X/3]$. By [the short-window primitive valuation](../notes/2026-12-12-one-fixed-primitive-exterior-valuation-within-a-power-saving-distance-of-almost-every-original-prime-index.md), except for a set $\mathcal E$ of size $O_{D,\epsilon}(X/\log^D X)$, every strong-ray prime $q$ in one of these row intervals $[Y,Y+H]$ has $\gg_\epsilon H/\log^2 X$ different marked columns $\ell\in[Y-2H,Y-H]$ with the very same nonzero integer valuation $D_*$. All these $\ell$ have a generator $\rho$ congruent to the same fixed active element $\beta_0$ modulo $720\mathcal O_K$.

Let $F$ be the ray field of $720\mathcal O_K$. A strong-ray prime splits completely in $F$. The extension $F/\mathbf Q$ is Galois and is abelian over $K$. Hence the largest abelian subgroup meeting the identity class has index at most two. The level in [Murty and Petersen, Theorem 0.2](https://www.math.fsu.edu/~aluffi/archive/paper443.pdf) is at least $1/2$ with the usual arbitrarily small exponent loss. For $t$ in our range the cyclotomic field $\mathbf Q(\mu_t)$ meets $F$ trivially, by disjoint finite ramification. Applying this theorem on the fixed middle interval with congruence $q\equiv1\bmod t$ gives $\gg X/(t\log X)$ such primes, for all but $O_{D,\epsilon}(T/\log^D X)$ of the primes $t\in[T,2T]$, for any prescribed $D$. Indeed a failing modulus costs $\gg X/(T\log X)$ in the sum of errors, while a larger arbitrary logarithmic saving is available in the theorem.

The exceptional set from the short windows may be removed with the same type of loss in $t$. Every $q\in\mathcal E$ has $O_\epsilon(1)$ distinct divisors $t\in[T,2T]$ of $q-1$ because $T\ge X^{2/5+\epsilon}$. Thus the sum over $t$ of the number of excluded rows is $O_{D,\epsilon}(X/\log^D X)$. The number of $t$ for which this costs a fixed proportion of the above lower bound is again $O_{B,\epsilon}(T/\log^B X)$ after increasing $D$.

For each remaining $t$, the primes $q\equiv1\bmod t^2$ cost $O(X/t^2+1)$ rows. On the strong ray $a_q(E_{225})=\pi+\bar\pi$ for a generator $\pi\equiv1\bmod720$, and the original star exponent is $a_q(E_{225})-2$. When $q\equiv1\bmod t$, this exponent vanishes modulo $t$ exactly when $\pi\equiv1\bmod t\mathcal O_K$. Indeed the characteristic polynomial modulo $t$ is then $(U-1)^2$; substituting $\pi$ and using that $\mathcal O_K/t$ is reduced gives the assertion, in both split and inert cases. The number of possible $\pi$ in the disk $N\pi\le2X$ in this lattice coset is $O(1+\sqrt X/t+X/t^2)$ by elementary planar counting. Both deletions are $o(X/(t\log X))$ in the stated range. This proves the required lower bound for the number of good rows satisfying (1).

## A small spectral norm for every diagonal block

Use the fixed cusp form and coefficients $b(n)$ from [the prime exterior valuation matrix](../notes/2026-12-12-a-nearly-linear-rank-of-the-original-prime-angular-values-modulo-the-entire-group-of-short-directions.md). For a row interval $[Y,Y+H]$ take all its retained rows, of number $s$, and the column primes in $[Y-2H,Y-H]$ of the indicated old class. In this rectangular block we have $\ell>q/2$ for large $X$ and exactly
$$
                             M(q,\ell)=v_{(\rho)}Q_q=b(q-\ell).
$$
Every good row has $\gg_\epsilon H/\log^2 X$ entries equal to $D_*$, so its block has sum of squared entries $\gg_\epsilon sH/\log^2 X$. The convolution with $b(n)e^{-2\pi n/H}$ has operator norm $O(\sqrt H)$ by the weight-one cusp bound. Restriction to these coordinates and row and column multiplication by $e^{2\pi(q-Y)/H}$ and $e^{-2\pi(\ell-Y)/H}$ recover the unweighted matrix with bounded factors. This works even for the $t$-dependent, sparsely selected rows. Consequently the rational block rank $r$ satisfies
$$
                      r\gg_\epsilon s/\log^2 X,\qquad
                                 \|M\|_{\rm op}\le C\sqrt H.        \tag{3}
$$

For every nonzero block choose an $r$-rowed nonsingular minor. Its determinant has absolute value at most $(C\sqrt H)^r$, and its valuation at $t$ is at least $r-\operatorname{rank}_{\mathbf F_t}M$ by Smith normal form. Thus
$$
             \operatorname{rank}_{\mathbf F_t}M
              \ge r\left(1-\frac{\log(C\sqrt H)}{\log t}\right)
              \gg_\epsilon r.                                      \tag{4}
$$
The last bound holds individually throughout the stated range because $\sqrt H=X^{2/5+\epsilon/2}$ and $t\ge X^{2/5+\epsilon}$. In particular passing from rational rank to mod-$t$ rank here incurs no additional exceptional study primes.

Retain one residue class of row-block indices modulo three that captures at least one third of the eligible rows. For two successive retained blocks, every column in the later block is at least as large as every earlier row prime. Equality is impossible since the row and column prime norm residues modulo $720$ differ. The exterior valuation matrices therefore form a lower block triangular matrix: a larger column prime cannot divide a coordinate of smaller total norm. Select a full mod-$t$ minor from each nonzero diagonal block. Their product is the determinant of the combined minor, so the mod-$t$ ranks in (4) add. In view of (3) and the preceding row count, this gives $\gg_\epsilon X/(t\log^3 X)$ independent exterior rows.

All column norms are $\asymp X$ and thus exceed $\sqrt{3X}$. Replacing each $Q_q$ by the genuine starred $W_q$ multiplies its row by $\pm(a_q(E_{225})-2)/3$, a unit modulo $t$ by (1). Exterior valuations factor through $K^\times/K^{\times t}$, giving (2) even after quotient by all short-support elements. Finally the group on all prime ideals of norm at most $\sqrt{3X}$ contributes at most $O(\sqrt X/\log X)$ dimensions, including the global units. This is $o(X/(t\log^3 X))$ since $t\le2X^{1/2-\epsilon}$. The subspace of relations among any chosen short starred lifts has at most this codimension, so restricting to it retains (2).

The nonzero exterior minors compare two genuine representatives on the same detectable rows and in the same characteristic as the residue test. Turning this comparison into a non-$t$th-power residue at one of those rows would give a successful study prime for the original usual-primary criterion.
