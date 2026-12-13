# R3008 — A global height bound for the real Heegner point quotient including the common auxiliary Sha divisor and projective coincidence depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-global-height-bound-for-the-real-heegner-point-quotient-including-the-common-auxiliary-sha-divisor-and-projective-coincidence-depths.md)。以下保留全部证明正文。

# A global height bound for the real Heegner point quotient including the common auxiliary Sha divisor and projective coincidence depths

Let $A:y^2=x^3+225$, $C:y^2=x^3+25$ and $K=\mathbf Q(\sqrt{-3})$. Use the positive-proportion family of split conductors $q\asymp X$ with angular order $p=P^+(q-1)>X^\beta$, $2/3<\beta<0.6759$, of [the common two-curve comparison](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md). Write $n=p-1$, $M=K(\mu_p)$, $H=M^+$, $F/K$ for the degree-$p$ angular field, $L$ for a reflection subfield and $J_W=\ker(\operatorname{Res}_{L/\mathbf Q}W\to W)$ for $W=A,C$. Write
$$
 \mathfrak A_W=[\Sha(J_W/K)]_M,\qquad
 \mathfrak G=\gcd(\mathfrak A_A,\mathfrak A_C)
$$
as integral ideals in the full CM coefficient ring $\mathcal O_M$, with the minimum of the two valuations in the gcd. The absolute norm of $\mathfrak A_W$ is the order of the finite usual Tate–Shafarevich group.

Take [the real quotient of the two actual Heegner point traces](../notes/2026-12-13-one-real-heegner-point-quotient-generates-the-square-root-of-the-relative-usual-tate-shafarevich-order-ideal-at-all-large-coefficient-places.md), $Z\in H^\times$. For the $n$ complex embeddings extending our CM type write $x_{W,j}=L_K(\psi_W\chi^j,1)/\Omega_W>0$, with the fixed original periods of [the real radicand formula](../notes/2026-12-13-a-totally-positive-central-value-radicand-for-the-absolute-auxiliary-sha-ideal-and-vanishing-of-its-tautological-class-group-component.md). Thus $Z_j^2=kx_{A,j}/x_{C,j}$ with $k>0$ fixed. Write $h$ for absolute logarithmic projective Weil height. All big-O constants are independent of the conductors in this family.

**Theorem.** The simultaneous global estimate is
$$
 \begin{split}
 h(Z)+\frac{\log N\mathfrak G}{4n}
 &=\frac14\log q+
   \frac1{2n}\sum_{j=1}^n\log\max(kx_{A,j},x_{C,j})+O(1)\\
 &\le \frac14\log q-
        \left(\frac14-\eta\right)\log\log q+O_{\beta,\eta}(1)
             \qquad(\eta>0).                                      \tag{1}
 \end{split}
$$
This includes finite denominators at every prime. If $u\in\mathbf P^1(H)$ differs from $Z$, and $\lambda_w(Z,u)$ is the intersection length of their sections over $\mathcal O_{H,w}$, then
$$
 \frac1n\sum_{w\mid q}\lambda_w(Z,u)\log q
       +\frac{\log N\mathfrak G}{4n}
 \le \frac14\log q-
       \left(\frac14-\eta\right)\log\log q + h(u)+O_{\beta,\eta}(1). \tag{2}
$$
The left side may also include the nonnegative terms $\lambda_v(Z,u)\log Nv/n$ at any further finite places $v$ of $H$. In particular the same bound simultaneously permits arbitrarily deep comparison at the order prime $p$ and comparison at all the primes over $q$.

Four projective targets, each different from $Z$ and of total height at most $(1-\kappa)\log\log q$, are all avoided in reduction at $\gg_{\beta,\kappa}n\log\log q/\log q$ places above $q$ for each fixed $\kappa>0$. For *two* targets of the same total height bound, simultaneously avoiding places can in addition be required to have both conductor-primary Sha components zero. The targets may depend on $p,q$ and have arbitrary denominators.

## Height at the finite places

The old comparison must be controlled before taking the height, since an equality of fractional ideals after inverting a fixed set does not suffice. Let $v$ run over the finite primes of $M$ and normalize the integral valuations by $v(\varpi_v)=1$. The all-place comparison used here is
$$
  \sum_{v}\left|2v(Z)-v(\mathfrak A_A)+v(\mathfrak A_C)\right|
                                  \log Nv=O(n).                       \tag{3}
$$
To see it, use the equivariant CM BSD quotient over $K$ of the real point comparison cited above. Its left and right ideals agree away from a fixed set. The two Mordell–Weil groups and their duals vanish. At the two new bad places over $q$ both rational component groups have order one, and the normalized differential comparison identifies the Néron lattices there. It also identifies those lattices at all base places outside 3: the comparison becomes a genuine isomorphism over the unramified cubic-root extension locally, up to the unit $\sqrt[3]3$. This is the integral comparison of that note. Its Betti comparison and its fixed real period scalar introduce only the prime support and valuations of fixed scalars.

At the remaining base place over 3, the angular extension splits completely. Indeed this place is fixed by conjugation and its unramified Frobenius in the angular group equals its own inverse. On the split model the differential module of each $J_W$ is the elliptic differential module tensored with the same integral dual augmentation lattice. Consequently the ratio of the two lattices is the ratio of two fixed old rank-one elliptic lattices, extended to the common angular factor. It is bounded above and below by fixed rational scalar multiples independently of $p$. The old component groups at $2,3,5$ likewise occur on split angular models $W^n$ over the base completion, and their underlying cardinalities are the corresponding fixed elliptic component cardinalities to power $n$. The sum over all coefficient places of their nonnegative lengths times log norms is therefore $O(n)$, even without choosing individual component bases. Good base places have trivial components. Any fixed fractional scalar in the period or point normalizations contributes $O([M:\mathbf Q])=O(n)$ to the weighted absolute discrepancy (equivalently extend to its fixed field of definition and divide by relative degree). These statements prove (3) by the triangle inequality. They require no bound on the old primary part of either individual Sha group.

The function $t\mapsto\max(0,-t)$ is 1-Lipschitz. Since $N\mathfrak A_C=\#\Sha(J_C/K)$, (3) gives
$$
 \sum_{v}\max(0,-v(Z))\log Nv
   =\tfrac12\big(\log\#\Sha(J_C/K)-\log N\mathfrak G\big)+O(n).      \tag{4}
$$
The $n$ complex places of $M$ add
$\sum_j\log(\max(kx_{A,j},x_{C,j})/x_{C,j})$ to the unnormalized height. The [global toric norm formula](../notes/2026-12-13-an-exact-global-toric-norm-for-the-auxiliary-tate-shafarevich-group-and-three-quarters-empty-components-at-its-ramified-conductor.md) and its extension to $C$ in the common comparison give
$$
       \log\#\Sha(J_C/K)=n\log q+2\sum_j\log x_{C,j}+O(n).
$$
Adding this to (4) with the factor there and dividing by $[M:\mathbf Q]=2n$ proves the equality in (1). For $0<r<1$, the mean of $\max(kx_A,x_C)^r$ is bounded by $k^r$ times the mean of $x_A^r$ plus the mean of $x_C^r$. The two separate [fractional moment estimates used for the real quotient](../notes/2026-12-13-simultaneous-avoidance-of-two-prescribed-residues-by-the-actual-heegner-point-quotient-on-common-empty-conductor-components.md) bound this by $O_{\beta,r}((\log q)^{-(r-r^2)/2})$. Taking logarithms and dividing by $r$ bounds the mean log maximum by $-(1-r)\log\log q/2+O_{\beta,r}(1)$. Taking $r$ small proves the inequality.

## Projective comparison with adaptive targets

For local integral primitive coordinates $\mathbf z,\mathbf u$ put $\lambda_v=v(\det(\mathbf z,\mathbf u))$. This is well-defined including at poles and at the point at infinity. It is positive exactly when the two reductions in the projective line agree. In arbitrary global coordinates subtract from the wedge valuation the minimum coordinate valuation of each vector. The product formula for the nonzero global wedge, and the Archimedean bound $|\det(\mathbf z,\mathbf u)|\le2\|\mathbf z\|_\infty\|\mathbf u\|_\infty$, now give
$$
  \frac1n\sum_{v\ {\rm finite}}\lambda_v\log Nv
                          \le h(Z)+h(u)+\log 2.
$$
The $n$ places over $q$ have norm $q$. This proves (2), also with additional places, and its sum for four targets proves their simultaneous avoidance after taking $\eta$ sufficiently small.

For the strengthened two-target conclusion, let $a,c$ count the labels with positive respective $q$-lengths $h_A,h_C$ and $z$ the labels with both positive. The [individual conductor bound](../notes/2026-12-13-an-exact-global-toric-norm-for-the-auxiliary-tate-shafarevich-group-and-three-quarters-empty-components-at-its-ramified-conductor.md), also applied to $C$, gives
$$
 a,c\le\frac n4\left(1-\frac{\log\log q-O_\beta(1)}{\log q}\right).
$$
There are $n-a-c+z$ common empty labels. Moreover $\log N\mathfrak G\ge4z\log q$: each common positive label has two places in $M$ above it, and at both places the two group lengths are even and at least two by descent. For targets $u,v$ the two instances of (2) therefore bound the number of common empty labels agreeing with at least one target. Subtracting that upper bound from $n-a-c+z$ leaves at least
$$
      3z+\frac n{\log q}
           \big((1-2\eta)\log\log q-h(u)-h(v)-O_{\beta,\eta}(1)\big).
$$
This proves the assertion, including at least the stated logarithmic excess when the targets have total height below the threshold. If a target equals $Z$ in $H$, its coincidence divisor with itself is undefined and the exclusion is necessary. The formula bounds the global size of the moving true quotient and the space available for coincident local residues. A bound forcing its first angular coefficient to survive at infinitely many order primes is still missing.
