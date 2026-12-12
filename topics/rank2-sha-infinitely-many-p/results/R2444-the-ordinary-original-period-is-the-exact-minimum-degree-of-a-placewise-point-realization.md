# R2444 — The ordinary original period is the exact minimum degree of a placewise point realization

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-ordinary-original-period-is-the-exact-minimum-degree-of-a-placewise-point-realization.md)。以下保留全部证明正文。

# The ordinary original period is the exact minimum degree of a placewise point realization

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be any sufficiently large split study prime. Fix $m\ge1$ and a finite number field $L/K$, with arbitrary ramification and arbitrary normal-closure degree. For $i$ either ordinary CM prime above $p$, put $R=\mathbf Z/p^m$ and let $M_i$ be its coordinate of $E[p^m]$, free of rank one over $R$. Let $S$ be this coordinate of the usual finite Selmer group of $E/L$, let $W$ be the coordinate of the full $L$-point Kummer image, and set $A=S/W$. Thus $A$ is the corresponding coordinate of $\Sha(E/L)[p^m]$. Let $D_i=L(M_i)$, and over it let $J_i$ be the field cut out by all evaluations of $W$. Neither field requires the opposite division coordinate.

**Theorem.** On $G_{J_i}$ the joint evaluation of $S$ is exactly the whole finite dual $\operatorname{Hom}_R(A,M_i)$. In particular if a given class has usual order $p^b$ in $A$, its evaluation has exponent exactly $p^b$. At unramified good places of $L$ split completely in $J_i$ and of absolute residue degree one, its local coordinate has this exact order with relative density $1-1/p$ when $b>0$. Every $E(L)$-point has zero $i$-coordinate there. The hypotheses make no requirement on the restriction of the residual scalar image over $L$.

For $z\in S$, let $o_w(z)$ be the order of its local finite reduction coordinate in
$$
 \left(E(k_w)/p^m E(k_w)\right)_i
       \big/ \operatorname{red}_w\big((E(L)/p^mE(L))_i\big)
$$
at good places $w\nmid p$. The order of $z$ in $A$ is the maximum of $o_w(z)$ at absolute residue degree one places. It is still the maximum after deleting any prime-ideal density-zero set. Hence the existence of individual actual $L$-points realizing the coordinate at almost every such place is equivalent to the existence of one $L$-point realizing it globally. Realizing a coordinate means equality modulo the indicated prime power. The individual points may vary without height bound.

## Why the one-coordinate division field suffices

Write $H=\operatorname{Gal}(D_i/L)$. This is a subgroup of $R^\times$ acting tautologically on $M_i$. We have $H^1(H,M_i)=0$ for every such subgroup. If some $u\in H$ differs from $1$ by a unit, apply the central-scalar lemma. Otherwise the group is cyclic of principal units since $p$ is odd. If it is nontrivial let $h$ generate it and write $v_p(h-1)=k<m$. Then its order is $p^{m-k}$ and its norm operator $1+h+\cdots+h^{p^{m-k}-1}$ has valuation $m-k$, by the binomial formula or lifting the exponent on an integral lift of $h$. Thus the norm kernel and $(h-1)M_i$ are both $p^kM_i$. Cyclic cohomology gives the assertion; the trivial subgroup also has zero $H^1$. This proves restriction injectivity from $H^1(L,M_i)$ to $G_{D_i}$ even when $L$ contains residual or arbitrarily deep linear division layers.

Over $D_i$ the evaluations are additive, so their image is an $R$-submodule of $\operatorname{Hom}_R(S,M_i)$, using $R=\mathbf Z/p^m$. Its annihilator in $S$ is zero by restriction injectivity. Finite double duality gives the full dual: one can identify $M_i$ with $R$ and use the perfect additive character pairing of a finite module with its dual, checked on cyclic summands. Imposing zero evaluations on $W$ leaves exactly the dual of $A$. Chebotarev for the finite joint evaluation field over $L$ gives all conjugacy-stable conditions on these functionals with their uniform relative proportions. In particular a single class of order $p^b$ has uniform values in the ideal of that exponent. This follows also by extending a homomorphism on its cyclic submodule to $A$ using the self-injectivity of $R$.

At good places, finite Kummer identifies the local coordinate with its unramified evaluation in $M_i/(\mathrm{Frob}_w-1)M_i$, already $M_i$ on the chosen splitting phase. The arithmetic or geometric Frobenius convention changes no order. The global order bounds every $o_w(z)$ from above by functoriality, and the positive-density evaluation proves the matching lower bound at a single degree-one place. These conclusions work on **arbitrary Selmer classes over $L$**. For comparison, [Jossen](https://ems.press/journals/cmh/articles/11958) treats reduction membership for an already global point in a Mordell–Weil subgroup, and [Stoll, Section 3](https://arxiv.org/abs/math/0606465) treats finite descent and reductions of completed Selmer classes.

There is also a minimum finite set of tests for the whole $A$. Its size is $d=\dim_{\mathbf F_p}A[p]$, counting one selected ordinary coordinate per place. Each place gives at most one linear functional on the socle, since the local coordinate quotient by point reductions is cyclic. Conversely choose the $d$ coordinate maps in a cyclic decomposition of $A$, and realize them at $d$ distinct degree-one places split in $J_i$, up to multiplication by units, by Chebotarev. They give an injective joint map. The exact relative success probability for $k\ge d$ independently sampled places on this splitting phase is $\prod_{j=0}^{d-1}(1-p^{j-k})$. Indeed the induced rows on $A[p]$ are independent and uniform in its $\mathbf F_p$-dual with values in $M_i[p]$, and joint injectivity is equivalent to separating the socle. For $d=0$ the empty set suffices.

## Minimum degree for original rational classes

Take an original $y\in\operatorname{Sel}_{p^m}(E/\mathbf Q)$ with usual class $x$ of order $p^a$. Over $K$ both ordinary components of $x$ have order $p^a$ by conjugation and the odd-primary restriction-corestriction identity. Over $L/K$ the two components can have different orders. The one-coordinate theorem computes **each actual restricted order** separately. In particular, the following are equivalent for any fixed $L/K$:

1. The restriction of $x$ to $L$ vanishes.
2. At all good places $w\nmid p$ the original full reduction is represented modulo $p^m$ by an $L$-point which can be chosen independently at each $w$.
3. The same assertion holds on a prime-ideal density-one set of absolute residue degree one places of $L$.

Indeed the first assertion gives one global point by the Kummer sequence; the third forces each restricted component to vanish by the theorem, and the second implies the third. This also works with separate realizing points for the two coordinates.

The minimum of $[L:K]$ in this equivalence is **exactly $p^a$**. The lower bound follows by transfer on the usual class, even if only one coordinate is required everywhere. For the upper bound the original torsor is everywhere locally soluble over $K$, and Cassels's period-index equality for genus-one classes in the usual $\Sha$ states that its index is its period $p^a$. A $K$-divisor of that degree is linearly equivalent to an effective one by Riemann–Roch for positive degree on a genus-one curve. Every closed point has degree divisible by the period, so this effective divisor consists of a single closed point of degree $p^a$. Its residue field gives the required actual splitting field. For $a=0$ the torsor already has a $K$-point. See [Clark and Sharif, Period, index and potential Sha, Section 3.7](https://public.csusm.edu/ssharif/Research/ClarkSharif2009.pdf) for the classical Cassels theorem used here.

The statement uses density for prime ideals of $L$, so the degree of a nonnormal point field appears without replacing it by its normal closure. Relative to [R2440](../notes/2026-12-12-one-ordinary-coordinate-detects-the-full-original-period-after-prime-to-p-base-change-and-the-degree-loss-at-arbitrary-places.md), using only $L(M_i)$ in the linear base yields exact restricted periods in place of transfer bounds. The criterion identifies the degree needed for a given class; it does not bound how many original classes occur as $p$ varies.
