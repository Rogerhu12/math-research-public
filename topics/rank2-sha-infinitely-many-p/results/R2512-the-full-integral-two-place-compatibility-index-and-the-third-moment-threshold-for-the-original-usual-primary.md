# R2512 — The full integral two-place compatibility index and the third-moment threshold for the original usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-integral-two-place-compatibility-index-and-the-third-moment-threshold-for-the-original-usual-primary.md)。以下保留全部证明正文。

# The full integral two-place compatibility index and the third-moment threshold for the original usual primary

Let $E$ be either $G_{137}$ or $G_{219}$, $K=\mathbf Q(i)$, and sample the ordered, place-labelled split auxiliary prime pairs from the fixed family of [R2508](../notes/2026-12-12-a-genuine-two-place-point-compatibility-test-for-every-study-prime-with-an-unconditional-rational-prime-pair-tail.md). Thus both rational primes split in $K\mathbf Q(\sqrt{685},\sqrt{1095})$, and one $K$-place above each is chosen uniformly. Averaging over the four choices for each rational pair gives the same limiting distribution.

First use the actual point group $E(K)$. Form the quotient of its two separate finite reduction images by the image of one and the same point at both places:
$$
      \frac{\operatorname{red}_1 E(K)\ \times\ \operatorname{red}_2 E(K)}
           {\operatorname{red}_{1,2} E(K)} .
$$
All maps here have their full finite residue groups as targets. In particular the individual images may themselves be nonsaturated at a study prime. At any sufficiently large Gaussian prime $\mathfrak p\mid p$ the $\mathfrak p$-component of this quotient is cyclic over $O=\mathbf Z[i]_{\mathfrak p}^{\,\wedge}$. Write $Q=N\mathfrak p$, $b_{\mathfrak p}$ for its length, and $R=2$.

The same assertion and the formula below hold with $R=2+\delta_p$ for the following integral Selmer version, where $\delta_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. Restrict the original compact usual Selmer group to $K$, project to its $\mathfrak p$-component and take its $O$-span. Map it at the two places to the finite local compact Kummer groups of the reductions, and again take the two separate images modulo the joint image. This construction uses only the $O$-span of classes coming from the original rational curve. It does not substitute an unrestricted Selmer group over a larger field.

For either construction put
$$
          L_R(Q)=\frac{1}{Q-1}-\frac{1}{Q^{R+1}-1},\qquad
          H_R(Q)=L_R(Q)^2\frac{Q-1}{Q^R-1}.
$$
The exact length tail at every integral depth $j\ge1$ is
$$
                  \Pr(b_{\mathfrak p}\ge j)
                      = H_R(Q)\,Q^{-(R+1)(j-1)}.                     \tag{1}
$$
The lengths at all sufficiently large slots for one original curve have the product law in the actual limiting distribution of the prime pairs. At an ordinary $p$ there are two slots of size $p$, and at an inert one there is a single slot of size $p^2$. This statement about all depths includes components invisible in the two ambient residual groups when an entire true local image is divisible there by $p$.

## Evaluation in the full finite local groups

For the point version the $O$-span of two rational generators equals the Gaussian component of $E(K)$ at all sufficiently large primes, by [R2500](../notes/2026-12-12-one-place-gaussian-point-realization-and-the-necessary-reduction-index-and-height-of-any-common-obstruction.md). The compact usual module over $\mathbf Z_p$ is free of rank $2+\delta_p$ at these primes. Its rational point submodule has free quotient $T_p\Sha$. Its reduction embeds in the residual Selmer group: divisibility by $p$ in integral cohomology divides a compact class inside the local usual conditions as the quotient by these conditions is torsion-free at the Tate-module level. The same argument with $p^m$ gives an embedded free reduction of its integral basis for every $m$. These properties are also proved in the compact comparison of [R2480](../notes/2026-12-12-one-fixed-rank-one-point-tests-both-original-gaussian-curves-at-every-study-prime-in-a-finite-set-with-summable-error.md).

At one auxiliary place the linear CM Frobenius in the chosen slot is uniform in $O^\times$; the family is fixed and the large CM adelic factors independent. Write $e=v_{\mathfrak p}(\alpha-1)$. For $j\ge1$,
$$
         \Pr(e\ge j)=\frac{1}{(Q-1)Q^{j-1}}, \qquad
         \Pr(e=j)=Q^{-j}.
$$
The local unramified compact Kummer group in this slot is $O/(\alpha-1)$, including the zero group when $e=0$. Indeed the finite-field Kummer inverse limit identifies this finite primary group with the unramified degree-one cokernel of $\alpha-1$ on the Tate module. For an actual auxiliary prime the length is finite by the Weil bound on the Frobenius roots.

Conditional on $e$, the evaluations of the $R$ chosen rational classes in the slot form an independent uniform row in $(O/\mathfrak p^e)^R$. To verify this at any prescribed finite precision, mark the full rational torsion and the reductions of the integral basis. The central scalar $-1$ in its independent study-prime factor makes restriction injective. The rational residual representation is absolutely irreducible, and the endomorphism algebra it generates on the finite-level rank-two rational torsion is the full matrix algebra by reduction and Nakayama. The matrix units and finite duality over $\mathbf Z/p^m$ then give the full evaluation dual onto the marked classes, as in [R2476](../notes/2026-12-12-the-exact-independent-distribution-of-original-period-realization-by-whole-quadratic-point-groups.md). In an arbitrary linear Frobenius coset these full translations still vary the evaluations uniformly after projection to the unramified cokernel. This proves the row statement and its independence across different slots: ordinary projections are the two distinct coordinates on the rational torsion, while the inert slot uses its whole additive rank two. Working at precision higher than $e$ also fixes the valuation condition involved. The two auxiliary draws are independent.

## Removing the actual nonsaturation of each row

For one place let $l$ be the length of the actual cyclic subgroup generated by the row in $O/\mathfrak p^e$. For $e\ge j\ge1$ its length is at least $j$ unless every entry lies in $\mathfrak p^{e-j+1}$. Hence
$$
       \Pr(l\ge j)=\sum_{e\ge j}Q^{-e}
                         (1-Q^{-R(e-j+1)})
                    =Q^{-(j-1)}L_R(Q).
$$
After dividing out the common content of the row, its entries give a primitive surjection $O^R\to O/\mathfrak p^l$. Conditional on $l\ge j$ its reduction up to units is uniform in $\mathbf P^{R-1}(O/\mathfrak p^j)$. Indeed the primitive row is invariant in law under $\operatorname{GL}_R(O)$, which acts transitively there. This group consists of changes of coordinates in the random row model and need not preserve the original rational basis as an arithmetic operation.

Let the two normalized rows have lengths $l_1,l_2$. By a change of basis take the first primitive row to the first coordinate. In its kernel modulo $\mathfrak p^{l_1}$, the second row has image generated modulo $\mathfrak p^{l_2}$ by its last $R-1$ entries together with $\mathfrak p^{l_1}$ times its first entry. Thus the joint cokernel inside the two individual images is cyclic. Its length is at least $j$ precisely when both $l_i\ge j$ and the normalized rows define the same projective point modulo $\mathfrak p^j$. The number of such projective points is
$$
                      \frac{Q^R-1}{Q-1}Q^{(R-1)(j-1)} .
$$
Independence of the two rows proves (1). This normalization accounts for actual local point images that first become nonzero beyond the residual level.

For any finite set of slots and depths, limiting frequencies follow by working at finite precision, then letting the auxiliary bound on $e$ increase: the omitted tail at a fixed slot is bounded by the displayed geometric Frobenius tail. For the infinite set of study primes, $b_{\mathfrak p}>0$ can only occur if $p$ divides both finite residue orders. The unconditional prime-pair tail in R2508 proves tightness in the set of study primes, for both splitting types. Together these facts give the stated actual limiting distribution on finite-support length profiles. On each actual pair only finitely many lengths are nonzero. Prime numbers equal to an auxiliary residue characteristic may be omitted.

## A third-moment dichotomy for every tail

For the compact Selmer construction define the actual integer
$$
                 I_Y=\prod_{\mathfrak p\mid p,\ p>Y} Q^{b_{\mathfrak p}},
$$
and consider its limiting probability distribution on the auxiliary prime pairs. For any fixed $Y$ beyond the exceptions its third moment has the following dichotomy:

- If $\Sha(E/\mathbf Q)[p^\infty]$ is finite for at least one $p>Y$, the third moment is infinite.
- If all the usual primaries above $Y$ have positive corank, this moment is finite and is $1+O(1/Y)$ as $Y$ increases through such tails.

Indeed for a real $s>0$ and one slot, summation of the tails in (1) yields
$$
   \mathbf E Q^{s b_{\mathfrak p}}
       =1+\frac{(Q^s-1)H_R(Q)}{1-Q^{s-R-1}}\qquad (s<R+1).
$$
It diverges for $s\ge R+1$. Thus for $s=3$ finiteness of the original primary, equivalently $R=2$, makes even one local factor diverge. Otherwise the parity statement on these originals gives $R\ge4$. In this range $H_R(Q)\ll Q^{-(R+1)}$ with an absolute constant uniform in $R$, whence the factor is $1+O(Q^{-2})$. The product of these expectations converges and is $1+O(\sum_{p>Y}p^{-2})$ when all tail coranks are positive. Independence and monotone convergence for the limiting probability measure justify both alternatives.

Consequently the original assertion for this fixed curve is equivalent to divergence of this same third moment for every cutoff $Y$. This is a statement about the limiting distribution determined by actual prime-pair frequencies of bounded events. Its moment is the supremum of bounded truncated moments; the proof does not assert convergence of untruncated averages over finite boxes of primes. In particular a lower estimate driven by a vanishing proportion of large-index pairs cannot by itself certify a finite primary. The calculation gives the exact threshold for the integral two-place test and leaves the required horizontal divergence open.
