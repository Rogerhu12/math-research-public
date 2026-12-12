# R2450 — A logarithmically sharpened three-quarter bound for the entire auxiliary primary on a positive proportion of split conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-logarithmically-sharpened-three-quarter-bound-for-the-entire-auxiliary-primary-on-a-positive-proportion-of-split-conductors.md)。以下保留全部证明正文。

# A logarithmically sharpened three-quarter bound for the entire auxiliary primary on a positive proportion of split conductors

Take $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Let $2/3<\beta<0.6759$. There are $\gg_\beta X/\log X$ good split primes $q\le X$, with $q\asymp_\beta X$ and $r=P^+(q-1)>X^\beta$, satisfying the following statements. Let $F/K$ be the degree-$r$ angular extension at $q$, $L$ its reflection field and $B=\ker(\operatorname{Res}_{L/\mathbf Q}E\to E)$.

**Theorem.** All nontrivial order-$r$ angular central values at this conductor are nonzero. The whole $\Sha(B/\mathbf Q)$ is finite and its $r$-primary group is elementary of dimension $w$ with
$$
 s_r=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)
       \le w\le\frac{r-1}{2\log r}
                         (\log q-\log\log q+O_\beta(1)).           \tag{1}
$$
Here $w$ is the actual augmentation order of the unaveraged toric polynomial modulo $r$. In particular $\beta=0.6758$ gives $w<0.74(r-1)$ for all sufficiently large retained $q$. The number of different study primes is $\gg_\beta X^\beta/\log X$. One may require, for some fixed $\eta>0$, at least $X^\eta$ distinct retained conductors for **each** retained $r$ in this assertion, preserving the lower bounds up to constants.

## Nonvanishing and the integer norm

Take the primes of [the angular Fourier estimate](../notes/2026-12-12-power-saving-fourier-moments-of-the-actual-central-values-on-large-prime-order-angular-orbits.md). At $u=1$ the limiting mean is strictly positive. Thus at least one $L(\psi\chi,1)\ne0$ on this order-$r$ orbit. The finite twists form one orbit over $K$ since $K\cap\mathbf Q(\mu_r)=\mathbf Q$. Algebraicity and equivariance of the critical values divided by the CM period, or equivalently the algebraic marked orbit evaluated at these characters, show nonvanishing for every nonidentity $\chi$. Conjugation of ideals also gives the nonvanishing of the other CM factors. Moreover $q$ is automatically regular: otherwise the CM Cartan and the determinant condition would give $E[r]\subset E(\mathbf F_q)$, whereas $r^2>(\sqrt q+1)^2$ for large $X$.

Write $A(\chi)$ for the full integer toric sum at the character. By [the unaveraged cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md), with its fixed positive normalization $C_E$,
$$
         |A(\chi)|^2=C_E q L(\psi\chi,1)L(\psi\chi^{-1},1).
$$
The product of $A(\chi)$ over the orbit is a nonzero rational integer, the cyclotomic norm from an integral group polynomial. By [the geometric mean estimate](../notes/2026-12-12-joint-fractional-moments-of-opposite-tame-central-values-and-logarithmic-decay-of-the-true-toric-mean.md),
$$
       \left|\prod_{\chi\ne1}A(\chi)\right|^{1/(r-1)}
             =\sqrt{C_Eq}\left(\prod_{\chi\ne1}L(\psi\chi,1)\right)^{1/(r-1)}
                         \ll_\beta\sqrt{q/\log q}.
$$
The $r$-valuation of the norm is exactly $v_{\zeta_r-1}A(\chi)$, since $r$ is totally ramified of residue degree one. Bounding the $r$-part by the nonzero absolute norm gives the upper bound (1). In particular the valuation is less than $r-1$. In the expansion at one of the polynomial on the cyclic quotient this is exactly its first nonzero degree modulo $r$ since coefficients divisible by $r$ contribute at least $r-1$ to the valuation. The numerical inequality uses $2(0.6758)(0.74)>1$.

## The actual primary group and multiplicity

The CM rank-zero theorem, the integral period and the norm polarization comparison in the cardinality formula and [the prime converse](../notes/2026-12-12-a-rank-zero-converse-produces-single-prime-toric-periods-of-exact-selmer-order-without-a-prior-successful-direction.md) only use regularity, nonvanishing and the order bound at this stage. They give finiteness, length $w$ over $\mathbf Q$, and the injection of the original Selmer space. For clarity over $K$ the primary length is $2w$, and the two reflection eigenspaces have equal order by the CM map of degree prime to $r$. On the rational factor the real cyclotomic CM-composite order acts, totally ramified of degree $r-1$ at $r$ with residue field $\mathbf F_r$. Thus a module of length $w<r-1$ is killed by $r$. This proves the assertions for the full auxiliary primary group. In particular the interpolation polynomial for the actual projected toric coefficients over $\mathbf F_r$ has degree $r-1-w>0.26(r-1)$ for the displayed numerical choice, by the power-sum identity of that formula.

To retain many conductors per study prime, first remove $r>X^{1-2\eta}$ for a sufficiently small fixed $\eta>0$. Writing $q=k r+1$ with $k\le X^{2\eta}$, the two-linear-form upper-bound sieve on $r,kr+1$ gives
$$
       \ll\frac{X}{\log^2 X}\sum_{k\le X^{2\eta}}
                               \frac1k\,\frac{k}{\varphi(k)}
                 \ll \eta X/\log X+X/\log^2 X .
$$
For odd $k$ there is no large prime pair; for even $k$ the local factor is bounded by a constant times $k/\varphi(k)$. The sieve is uniform here by taking $\eta$ small, exactly as in [the shifted-prime multiplicity argument](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md), with residue one. Removing indices with fewer than $X^\eta$ surviving conductors costs at most $X^{1-\eta}$. Finally at most $X^{1-\beta}$ conductors can correspond to each $r$. This proves the claimed simultaneous count.

The lower bound in (1) still allows $s_r\ge4$ and does not settle infinitude of finite original primaries. The arithmetic gain here is a fixed positive fraction of the residual dimension, together with a logarithmic saving in the integer norm.
