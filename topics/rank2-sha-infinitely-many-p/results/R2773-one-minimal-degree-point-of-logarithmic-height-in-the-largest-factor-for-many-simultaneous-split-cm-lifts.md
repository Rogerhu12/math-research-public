# R2773 — One minimal-degree point of logarithmic height in the largest factor for many simultaneous split CM lifts

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-minimal-degree-point-of-logarithmic-height-in-the-largest-factor-for-many-simultaneous-split-cm-lifts.md)。以下保留全部证明正文。

# One minimal-degree point of logarithmic height in the largest factor for many simultaneous split CM lifts

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Take a nonempty finite set $I$ of distinct sufficiently large split rational primes. Write $d_i=p_i^{a_i}$ with $a_i\ge1$, $n=\prod_i d_i$ and choose a CM generator $\beta_i$ of one prime power of norm $d_i$ above $p_i$. Let
$$
              v_i\in\operatorname{Sel}_{\beta_i}(E/K)
$$
be arbitrary usual lifts whose images in the Weil–Châtelet group have **exact order** $d_i$. In particular we may take the one-sided projections of any given rational lifts with the indicated exact orders, scaled as in (3) of [the original-field construction](../notes/2026-12-12-small-point-representatives-over-the-original-ground-field-from-the-arakelov-slopes-of-the-actual-selmer-coverings.md).

There is **one** nontorsion $Q$ over $D=K(Q)$ with
$$
 \begin{gathered}
 [D:K]=n,\qquad
 \kappa_{\beta_i}(Q)=v_i|_D\quad(i\in I),\qquad
 \operatorname{Tr}_{D/K}Q=0,\\
 \widehat h(Q)\ \le\
       \frac12\log\left(\sum_{i\in I}
                  d_i^{\,1/2+1/(p_i-1)}\right)+O_E(1).               \tag{1}
 \end{gathered}
$$
Every two distinct conjugates of $Q$ have nontorsion difference. The constant does not depend on the number of factors or the lifts. In particular, at squarefree level the sum in (1) can be replaced by $\sum_i\sqrt{p_i}$. For primes up to $X$ with $a_i=1$ the bound is at most $\tfrac34\log X+O_E(1)$ even if $\log n$ is of order $X$. There is no requirement that $p_i$ avoid divisors of $p_j-1$.

## One short section off the last invariant space

Let $\pi_i:X_i\to E$ be the covering for $v_i$ with deck group $G_i=E[\beta_i]$. Use the canonical rigidified line $\overline{\mathcal P}$ for $[O]$ and the integral sections for $\pi_i^*\overline{\mathcal P}$ of the original-field construction. Over the same fixed Galois extension of good reduction every such cover is the finite flat twist of its isogeny. In the original real lattice of dimension $D_i=2d_i$, take the norm given by the sum of the squared archimedean $L^2$ norms followed by a square root. The semistability, fixed trace descent and Minkowski bounds of (5)–(6) there give, with constants uniform in $i$,
$$
        \lambda_1\ge c d_i^{-1/4},\qquad
        \prod_{j\le D_i}\lambda_j\le(C d_i^{1/4})^{D_i}.
$$
Write $b=D_i/p_i$. Bounding the first $b$ factors from below by the first minimum and the rest by $\lambda_{b+1}$ gives
$$
           \lambda_{b+1}\le C' d_i^{1/4+1/(2(p_i-1))}.
$$
Here $D_i/(D_i-b)$ is bounded. On the section space the subgroup $H_i\subset G_i$ of order $p_i$ has invariant space of dimension $d_i/p_i$ over $K$: the bundle is a pullback from the quotient and the invariant sections descend. This subgroup is defined over $K$. Thus among $b+1$ independent real lattice vectors of the indicated length there is an integral section $s_i$ outside that invariant space.

## Addition on the common curve

Let $X=\prod_E X_i$ with projections $f_i$, and let $\pi:X\to E$ be the structure covering. Over the algebraic closure, the isogeny $[\beta]$, $\beta=\prod_i\beta_i$, identifies its source with this fiber product via the maps $[\beta/\beta_i]$: the kernels have coprime orders, and both covers of $E$ have degree $n$. Thus $X$ is a geometrically connected torsor under $E$, killed in cohomology by $\beta$. Its period is $n$, since its image under each $[\beta/\beta_i]$ is the torsor of period $d_i$. Its cover group is $G=\prod_i G_i$ with the indicated projection convention.

All $f_i^*s_i$ are sections of exactly the same line $\pi^*\overline{\mathcal P}$. They are integral over the fixed good base because the maps extend on the finite flat twists, as can also be checked by trivializing the torsors. At infinity pullback preserves the $L^2$ norm by normalized Haar measure. Choose signs $\epsilon_i=\pm1$ and put
$$
                 s=\sum_i\epsilon_i f_i^*s_i.
$$
Averaging the squared norm over all signs shows that for some choice
$$
                \|s\|^2\le (C')^2
                         \sum_i d_i^{1/2+1/(p_i-1)}.                 \tag{2}
$$
For **every** choice, $s$ is not invariant under any $H_i$, since only the $i$th summand changes. In particular $s\ne0$.

Its zero divisor $Z$ is not stable under any $H_i$ either. Stability would make $s$ an eigenvector for that group, with character defined over $K$ since the section and the deck linearization are defined there. But the Cartier dual of $H_i$ is the opposite CM prime kernel and has no nonzero $K$-rational point at the primes under consideration. This would be the trivial character.

Every closed point of $X$ has degree divisible by $n$, by restriction and corestriction. Hence $Z$ consists of a single simple closed point $R$ of degree $n$. For $Q=\pi R$ the section intersection inequality (7) of the cited construction and Galois transitivity give $\widehat h(Q)\le\log\|s\|+O_E(1)$, proving the height estimate. Indeed the canonical self-intersection is zero by pullback, so the sum of the $n$ equal heights is bounded by $n$ times the archimedean average of the logarithmic norms. Moreover $\pi_*Z\sim n[O]$ by norm of the line bundle. This gives zero sum of the $n$ images on $E$.

## Excluding all torsion blocks at split primes

We show that no two conjugates of $R$ have torsion difference. This requires an extra argument at split primes since their translation modules are reducible. Partition the orbit by differences in $E_{\rm tors}$. If a block has size $b>1$, its setwise stabilizer cuts out a field $B/K$ of odd degree $n/b$. A member $R$ of the block has degree $b$ over $B$, and $X_B$ has exact period $b$ by restriction and corestriction and this point.

Use the orbit divisor $Z_B$ of the block and the $b$-covering $P\mapsto[bP-Z_B]$. At $R$ its value is torsion. Subtracting from $R$ a torsion $b$-division of that value gives a point in the zero fiber. Thus over $F=B(E_{\rm tors})$ the orbit of $R$ is a translate of the image $H\subset E[b]$ of the zero-fiber cocycle restricted to $G_F$; compare [R2754](../notes/2026-12-12-the-square-degree-of-torsion-difference-orbits-and-relative-lehmer-bounds-for-minimal-splitting-points.md). In particular $|H|\le b$.

For $p_i^j\parallel b$ the projection of this cocycle to the chosen prime slot of $E[p_i^j]$ has order $p_i^j$ already over $B$. Indeed the torsor class over $B$ is killed by $\beta$, which acts invertibly on the opposite slot, and its $p_i$-part has this exact order. This order is preserved over $F$. By the CM open image theorem over $K$ the adelic image contains the involution acting by $-1$ on this slot and by $1$ on all other slots for each sufficiently large $p_i$. The image is abelian. Passing to $B$ has odd index on that image, so the involution survives. It kills the restriction kernel by the central-element argument with $-2$ invertible.

The projection of $H$ therefore fills the cyclic chosen slot. The image $H$ is stable under the image over $B$, since it comes from a cocycle. Subtracting the action of the same involution shows that it contains the entire chosen slot **with all other coordinates zero**. Doing this at every factor of $b$ already accounts for $b$ elements. Hence the whole block is a coset of the unique order-$b$ subgroup of $G=E[\beta]$. That subgroup is defined over $K$, so every block is such a coset. The divisor $Z$ would then be stable under $H_i$ for every $p_i\mid b$, which was excluded.

Isogenies preserve nontorsion differences, so the images of all conjugates of $R$ are distinct even modulo torsion. This proves $K(Q)=K(R)$, the trace assertion and non-torsion. The projections $f_i(R)$ over this very field give the required Kummer equalities. The argument establishes a height restriction on a simultaneous family of minimal splitting fields. Their normal closures need not be abelian or totally split at a fixed place, so a uniform height gap for those restricted fields does not supply a contradiction here.
