# R2581 — A total bound for the long cyclic factors and divisible parts at all exceptional ray directions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-total-bound-for-the-long-cyclic-factors-and-divisible-parts-at-all-exceptional-ray-directions.md)。以下保留全部证明正文。

# A total bound for the long cyclic factors and divisible parts at all exceptional ray directions

Use the fields and assumptions of [the general ray division theorem](../notes/2026-12-12-exact-full-primary-division-on-general-ray-extensions-using-one-short-sided-character.md), with $\rho$ of order $r^m>1$. Thus for $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$ we have $r$ directions $L_a/K$ of $\rho\chi^a$, $a\in\mathbf F_r$, with common lower field $D$ of $\rho^r$. Here $\chi$ is a one-sided character of order $r$ of short order $u\le r-2$, $h=r^{m-1}$ and $n=h(r-1)$. Put $O'=O[\zeta_{r^m}]$, $\pi=\zeta_{r^m}-1$, $k=O'/\pi$, and $y_a=\zeta_{r^m}^{ha}-1$. We give an integral bound **including all the roots** of the exceptional polynomial.

Take the connected norm kernel
$$
          V_a=\ker(\operatorname{Res}_{L_a/K} E
                          \longrightarrow\operatorname{Res}_{D/K} E).
$$
For one CM component of the dual of the usual $\operatorname{Sel}_{r^\infty}(V_a/K)$ let $b_{a,1},\ldots,b_{a,s}$ denote its $O'$-elementary lengths, putting $+\infty$ for each free generator. We use the line of the compact presentation, hence the dual discrete line. At split primes the other component has the same lengths. At inert primes $O$ is quadratic unramified. The number $s$ is the original rational residual Selmer dimension.

**Theorem.** There are common integers $0<E_*\le d\le hu$ such that at each $a$,
$$
     \#\{i:b_{a,i}>E_*\}\le\operatorname{mult}_a P,
       \qquad
     \sum_a\#\{i:b_{a,i}>E_*\}\le\lfloor d/h\rfloor\le u.        \tag{1}
$$
Here $P,d$ are the polynomial and order of the general ray theorem and $E_*$ is the largest elementary length over the generic valuation ring described below. Thus (1) includes every factor not killed by $r$, as well as every free factor. Also the multiset of $\min(b_{a,i},h)$ is independent of $a$ and is precisely the list of Jordan block sizes on the corresponding dual residual Selmer module over $D$ for a generator minus one.

Write $F$ for the compositum of the fields of $\rho,\chi$, and $H$ for the compositum of $D$ with the field of $\chi$. With
$$
   c(J)=\operatorname{rank}E(J)
           +\operatorname{corank}_{\mathbf Z_r}\Sha(E/J)[r^\infty],
$$
one has the exact formula and upper bound
$$
              c(F)-c(H)=2n\sum_{a,i}{\bf1}_{b_{a,i}=\infty}
                           \le 2n\lfloor d/h\rfloor.             \tag{2}
$$

## The usual local conditions

Geometrically the norm is a product of addition maps, so the kernel is connected and passage to $r$-power torsion gives a short exact sequence. There is no global $r$-torsion over $D$. The map on global $H^1$ of $r$-power torsion from the kernel is therefore injective, with image the kernel of corestriction under Shapiro. At each completion, the kernel of the analogous map on $H^1$ of the abelian varieties themselves is the local point norm cokernel. This cokernel vanishes. Indeed at a split place this is immediate. At an unramified place of good reduction, the residue norm is surjective by Lang's theorem and the maps on successive formal quotients are residue traces, so completeness gives the assertion also above $r$. At old bad places the same argument applies to the connected smooth special fiber and its formal kernel, and the component orders are prime to $r$ over the unramified fields (bounded by the geometric orders). At a ramified place the reduction has order prime to $r$ even after residue extension of $r$-power degree, by the invariant-vector argument, and multiplication by $r$ is invertible on the formal group. The norm cokernel is killed by $r$ in all cases. This proves
$$
       \operatorname{Sel}_{r^\infty}(V_a/K)
          =\ker(\operatorname{cor}:S_{L_a}\to S_D),
       \qquad S_J=\operatorname{Sel}_{r^\infty}(E/J).
$$
Since restriction on $S_D$ is injective, the kernel equals the kernel of the last subgroup norm. Dualizing identifies the component with the primitive cokernel $M_{L_a}/N M_{L_a}$ of the preceding theorem. In particular this identification requires no determinant nonvanishing.

Choose a minimal joint square matrix $B(X,Y)$ as there, cancelling unit pivots. The residue dimension of either line at augmentation is $s$ by the two rational signs and CM, so its size is $s$. Use polynomial lifts of its entries. The primitive presentation is $B(\pi,y_a)$, with the other line having the same Smith lengths by transpose and inversion. Modulo $\pi^h$ this presentation is $B(X,0)$ over $k[X]/X^h$ by $X\mapsto\pi$, precisely the lower presentation modulo $r$. This gives the Jordan assertion.

## A multiplicity estimate over the whole disk

Put $\mathcal D(Z)=B(\pi,\pi^h Z)$, and let $d_j$ be the minimum coefficient valuation of all $j$-minors, with $d_0=0$. Then $d_s=d$ and $\pi^{-d}\det\mathcal D$ reduces to $P$. Indeed changing representatives of the ray relations costs at least $hr$ in the second variable and the first relation vanishes. Over the valuation ring at the prime $(\pi)$ of $O'[Z]$, Smith reduction gives largest length $E_*=d-d_{s-1}$. All entries reduce to zero there.

Fix $a$, put $z_a=y_a/\pi^h$, which reduces to $a$, and work over $A=O'[[T]]$ with $B_a=\mathcal D(z_a+T)$. The coefficient valuation of the determinant is $d$, and Weierstrass preparation gives $\det B_a=\pi^d W U$ with $U$ a unit of $A$ and $W$ distinguished of degree $l=\operatorname{mult}_aP$ (possibly zero). Over $A[1/\pi]$ the cokernel has dimension $l$ over $J=\operatorname{Frac}O'$. Indeed it is annihilated by $W$, the quotient by $W$ is $J[T]/W$ by Weierstrass division, and at each irreducible divisor of $W$ the localized ring is a DVR, since $A$ is regular of dimension two. The module and the quotient by $W$ have the same lengths there by the determinant formula. Adding lengths with their residue degrees proves the dimension claim.

The constant vectors $x\in (O')^s$ mapping to zero in this localized cokernel form a saturated summand of rank at least $s-l$. For each such $x$, $B_a^{-1}x$ lies in $A[1/\pi]^s$. Multiplication by $\pi^{E_*}$ makes this vector integral in $A^s$. In fact its numerator in the adjugate formula has coefficient valuation at least $d_{s-1}$, its denominator has valuation $d$, and the coefficient valuation is multiplicative on $A[1/\pi]$ by reduction to the domain $k[[T]]$. Evaluating at $T=0$ shows that $\pi^{E_*}$ times this summand lies in the image of $B(\pi,y_a)$. Hence $\pi^{E_*}$ times its cokernel needs at most $l$ generators. This is the first inequality of (1), and summing root multiplicities gives the second.

Finally, after inverting $r$, the characters of $\operatorname{Gal}(F/K)$ outside the characters of $H$ consist of the disjoint primitive packets of the $L_a$. Indeed the exponent of $\rho$ is a unit, and dividing both exponents by it gives the unique $a$. Restriction and corestriction identify the rational invariant spaces with the lower Selmer spaces by the norm identities. Each primitive packet has dimension $2n$ times its free multiplicity by the two CM components or the quadratic coefficient ring. This proves (2). The estimate leaves open whether the original $c(K)$ is four for infinitely many $r$.
