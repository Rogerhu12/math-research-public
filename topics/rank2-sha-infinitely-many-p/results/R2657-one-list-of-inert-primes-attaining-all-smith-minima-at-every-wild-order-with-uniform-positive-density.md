# R2657 — One list of inert primes attaining all Smith minima at every wild order with uniform positive density

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-list-of-inert-primes-attaining-all-smith-minima-at-every-wild-order-with-uniform-positive-density.md)。以下保留全部证明正文。

# One list of inert primes attaining all Smith minima at every wild order with uniform positive density

Let $A:y^2=x^3+225$, $p\equiv1\bmod360$ sufficiently large and $s=\dim\operatorname{Sel}_p(A/\mathbf Q)$. Take the original wild axis $\Lambda=\mathbf Z_p[[T]]$ and the integral alternating matrix $M$ of [the mixed moment law](../notes/2026-12-12-the-joint-katz-moment-law-in-mixed-characteristic-and-exact-recovery-of-all-integral-pfaffian-ideals.md). Consider the following DVRs and specializations:
* $j=0$ gives $\mathbf Z_p$ at $T=0$.
* $j\ge1$ gives $\mathbf Z_p[\zeta_{p^j}]$ at $T=\zeta_{p^j}-1$.
* $j=*$ gives $\mathbf F_p[[T]]$ by reduction.

Use uniformizer valuations, and write $c_1(j)\ge\cdots\ge c_s(j)>0$ for the Smith lengths of $M$ there, counting a zero diagonal as $\infty$. Put $e_0=1$, $e_j=\varphi(p^j)$ at positive integer $j$, and $e_*=\infty$. The lengths at $*$ are the $b_i$ of [the residual minimum theorem](../notes/2026-12-12-successive-exact-minima-of-divided-inert-katz-degrees-recover-the-original-residual-anticyclotomic-module.md).

Fix **any** $h\ge1$. At inert primes $q\equiv-1\bmod p^h$ take angular order $p^h$. For each even list $S$ use the actual mixed first moment $H_S$ of the imprimitive Katz array in formula (1) of the mixed moment law. At $j$ let $w_j(S)$ be its valuation capped at $h e_j$, including valuation $h e_j$ for zero in the quotient. At $*$ this is the exact residual power series order. The unramified coefficient extension does not change uniformizers.

**Theorem.** For $|S|=t\le s$ even one always has
$$
              w_j(S)\ \ge\ m_t(j):=
                 \min\left(h e_j,\ \sum_{i>t} c_i(j)\right).         \tag{1}
$$
For a list of $s$ primes, equality holds **on every even prefix, for all $j$ at once**, on a set of successive relative prime density at least
$$
       \left[1-3\left(p^{-1}+p^{-2}-p^{-3}\right)\right]^{s/2}
                           \ \ge\ \exp(-1/5)-o(1).                 \tag{2}
$$
The error is uniform in $h$. If the original first pure wild orbit is nonzero one can replace $3$ by $2$ in the bracket. Finite exclusions are harmless. These assertions hold for all primitive choices of the root at each order.

In particular arbitrarily high precision at order zero simultaneously reads the finite elementary lengths of the original usual primary and the number of unbounded entries (the original Selmer corank). The same lists read the first primitive lengths and the entire residual spectrum. In this statement the lengths are recovered by successive differences of the uncapped finite tail sums and by the first finite tail. No particular fixed precision is claimed to distinguish an infinite length from a sufficiently large finite one.

## Only three tests

For a fixed actual list, the integral transverse comparison in the mixed moment proof gives, over the unramified extension of $\Lambda/p^h$,
$$
                          H_S=u\,P_S^2                               \tag{3}
$$
where $u$ is a unit and $P_S$ is the Pfaffian of the specialized alternating transverse differential. Indeed the coefficient extraction only needs reduction modulo $p^h$ and each tame difference squared. In the quotient by the tame norms this is legitimate since their constant and linear coefficients vanish there. Tame augmentation of the transverse complex is likewise defined over $\Lambda/p^h$. No truncation in $T$ is needed for this identity.

By [the primitive norm kernels](../notes/2026-12-12-the-exact-usual-primary-growth-from-the-second-wild-layer-and-elementary-primitive-norm-kernels.md), $c_i(j)=b_i$ at all $j\ge2$, and also at $j=1$ in the nonvanishing case. Indeed the quotient is killed by $p$ and has precisely these rotation blocks. At each such order $e_j>\lambda_p=\tfrac12\sum b_i$, with $\lambda_p$ the unary degree. If the star test achieves its minimum on a prefix, any integral lift of $P_S$ has residual order $\frac12\sum_{i>t}b_i< e_j$. Therefore its evaluation at any primitive difference has exactly that valuation, since terms divisible by $p$ have strictly higher valuation. Squaring and capping prove all these equalities, including the case in which the **doubled** length reaches or exceeds $e_j$.

For the lower bound at each integer order separately take $b\ge h e_j$ in the mixed moment law over $\Lambda/(p^h,T^b)$. For an individual occurrence one can choose graph pivots outside that list, as in the law. In a bordered Pfaffian with $t$ new vertices there are at least $(s-t)/2$ old pairs; in alternating Smith form this proves (1) by expansion, even for infinite entries. The star bound also follows by taking arbitrary $b$, or from the residual minimum theorem. To test simultaneous equality it now suffices to work in one finite ring with $b>\max(2\lambda_p,h(p-1))$. It tests $0,1,*$ exactly for the desired minima, and the star success implies all the remaining successes by (3). This reduction to a finite event also proves existence of its successive density.

## Extending a successful prefix

For each of the at most three DVRs put the specialized old matrix in alternating Smith form by congruence. In this auxiliary linear algebra replace infinite block exponents by a common finite integer strictly larger than every finite exponent and the relevant finite cap. There are no infinite exponents at $*$. This replacement leaves every tested congruence unchanged. We may ask for success at the **uncapped** minimum of the modified matrix, a sufficient condition. Its leading test only uses the cross columns modulo the maximal ideal, as follows.

Write the old blocks as $\varpi^{a}J$ with $J$ the standard alternating plane and $a$ decreasing, absorbing units. In the bordered matrix of the mixed law let $W$ denote the $t$ residue cross columns, in the corresponding basis of the old dual space. At the minimum Pfaffian valuation exactly $t$ old coordinates must be matched to the new ones because all old exponents are strictly positive. The unmatched coordinates consist of entire old planes. Thus the matched planes include all planes with exponent strictly greater than the cutoff, and the required number from the planes tied at the cutoff. In particular the new alternating block does not enter. The leading coefficient is the sum of the corresponding maximal minors of $W$ with the common Pfaffian sign, using the ordered planes. Equivalently:
* projection onto the strictly higher planes is onto;
* in the tied space the projection of the kernel of this first projection on the column domain is symplectically nondegenerate of the full remaining dimension.

Indeed after column elimination on the strictly higher coordinates, the sum on the remaining columns is the Pfaffian of their pullback of the tied symplectic form, by Pfaffian expansion. This proof uses no division by a factorial. For zero columns use the empty successful test. If a prefix is successful, two more columns can always extend it successfully in this one DVR. While the cutoff stays in the same block of equal exponents take a symplectic pair in the orthogonal complement of the already used subspace there. When a block is filled, projection onto all filled planes is an isomorphism and one takes a pair in the next block.

Consequently, with any fixed successful prefix, the next leading coefficient is a **nonzero alternating bilinear form** of the two new residue columns. Its rank is at least two. Two independent uniform vectors have vanishing value with probability at most
$$
                  p^{-2}+(1-p^{-2})p^{-1}.
$$
Each change of old coordinates is invertible over the same residue field $\mathbf F_p$; here the bases are chosen before the unramified extension. The mixed law supplies the very same uniform columns for all the tests. A union bound conditional on every successful prefix in the modified tests, then multiplication over $s/2$ pairs, gives (2). Finally the [ordinary rational-block bound](../notes/2026-12-12-a-uniform-half-length-bound-for-every-rational-character-block-in-the-ordinary-cm-division-class-group.md), in its [Selmer form](../notes/2026-12-12-a-density-one-half-bound-with-a-square-root-gap-or-an-integral-sparse-excess-for-the-original-selmer-dimension.md), gives $s\le1+(1/2+o(1))\varphi(p-1)$. Since $360\mid p-1$, $\varphi(p-1)\le(4/15)(p-1)$. This proves the stated absolute bound.

This provides simultaneous optimal auxiliary choices at uniform density. To establish finiteness at infinitely many different study primes one still needs a nonzero order-zero two-place moment at some precision for each of those primes.
