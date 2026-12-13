# R2869 — At short first conductors all but one of arbitrarily many fixed unit pairs admit independent second-prime values

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-at-short-first-conductors-all-but-one-of-arbitrarily-many-fixed-unit-pairs-admit-independent-second-prime-values.md)。以下保留全部证明正文。

# At short first conductors all but one of arbitrarily many fixed unit pairs admit independent second-prime values

Fix $2/3<\theta<0.6759$ and the [retained short family](../notes/2026-12-13-the-exact-tame-slopes-of-the-single-old-artin-cm-label-after-one-sided-gaussian-transfer-and-a-pole-at-only-one-conductor-place.md) with $q\asymp_\theta X$ and $p=P^+(q-1)>X^\theta$. In particular $p\Vert q-1$. Keep $A,B,C$, the complete one- and two-prime correlations, and the notation
$$
  S^d_j=T^d_j+n\sqrt{-3}\,(T^d_{j+t(\beta)}-T^d_{j-t(\beta)}),\qquad
  Y_i(d)=\gamma(S^d_{t(\alpha_i)}+S^d_{-t(\alpha_i)})
$$
of [the arbitrary pair-value theorem](../notes/2026-12-13-arbitrary-independent-physical-pair-values-at-every-large-study-prime-while-both-axes-vanish-and-the-complete-mixed-sum-retains-its-law.md), allowing a fixed integer $n$ in place of the binary choice. This is still a unit operator by augmentation one. The fixed real-sign scalar $\gamma$ includes old denominator clearing.

**Theorem.** Fix $H\ge2$. There is one choice of $n,\beta,\alpha_1,\ldots,\alpha_H$ with generators at distinct rational split primes, independent of $q,p,X$. Outside $o_\theta(X/\log X)$ exceptions in the short family all of the following hold.

1. The $H$ pairs have nonzero and distinct order-$p$ positions up to sign at $q$. Every $Y_i(q)$ is a $p$-unit.
2. All but at most one of the $H$ indices can be kept, with the set chosen before prescribing any second-prime data. For every choice of residues $z_i\in\mathbf F_p$ at the kept indices and every choice of order-$p$ positions at $r$ for **all** slopes, a positive-density family of regular involution primes $r$ with mutual splitting realizes those positions and $Y_i(qr)=z_i\bmod p$ at the kept indices.
3. If the original one-prime first sum vanishes modulo $p$, the complete two-prime logarithm product sum, even within this last family, is nonzero with relative natural density $1-1/p$ when $\Sha(A/\mathbf Q)[p]=0$ and with density zero otherwise. If the first sum is already nonzero, it proves $\Sha(A/\mathbf Q)[p]=0$ on its own.

There are $\gg_\theta X/\log X$ such $q$ and $\gg_\theta X^\theta/\log X$ distinct study primes. No equidistribution of newform traces modulo the moving large prime is assumed.

## A common list in every occupied old progression

Use a fixed $\beta$ and the same negligible-exception division estimate as in the arbitrary pair-value proof. At the retained samples where $t(\beta)$ generates the prime quotient, the even component at a nonzero primitive frequency of $S$ can vanish for at most one integer $n$: the sum and the translated odd difference cannot both vanish since the original component is nonzero in characteristic zero. As in that proof, for an additional split prime slope of norm $l$ the varying level is only $\Gamma_0(l)$ and we may choose a fixed modulus $N_0$ controlling all relations by twists among the $l$-new terms. This bound is independent of $n$, since the level depends only on the fixed $\beta$ and old tests. Include the old splitting modulus. In each reduced class modulo $N_0$ containing infinitely many of the indicated samples, at most one integer $n$ makes the even reading constant at all but finitely many of those samples. Choose $n$ outside this finite union. Only finitely many samples in the remaining classes need be removed, in addition to the negligible initial exceptions.

We recall the linear-algebra choice of the prime slopes, strengthening it to simultaneous classes. In each occupied class take more distinct nonconstant samples than the dimension of the common old weight-two space, avoiding all old supports. On the samples in that class the coordinate vectors with one nonzero change of even reading and no change elsewhere span the entire list space. One of them lies outside the evaluations of the old space. Choose that vector, comparing with the identity slope. The desired labels can be met in every class at once, since the samples are disjoint. Split Chinese remaindering and degree-one primes in ray classes give $H$ different generators $\alpha_i$ meeting this same prescription, away from all the samples and previous levels.

Write $l_i=N\alpha_i$. In the [common Hecke formula](../notes/2026-12-13-the-fixed-weight-two-system-at-every-squarefree-conductor-and-the-exact-new-prime-residue-of-an-entire-old-angular-moment.md)
$$
             Y_i(q)=\sum_\nu k_{i\nu}a_q(f_{i\nu}),\qquad
             Y_i(qr)=\sum_\nu k_{i\nu}
                      (a_q(f_{i\nu})-h_q)(a_r(f_{i\nu})-h_r)             \tag{1}
$$
average the entire expansion over the Galois group of a fixed normal coefficient field, including all conjugate forms. This leaves both rational readings unchanged, since $h_s$ is rational. The $l_i$-new part is stable under coefficient conjugacy. Thus
$$
             U_i(q)=\sum_{\nu\ {\rm new}} k_{i\nu}a_q(f_{i\nu}),\qquad
             b_i=\sum_{\nu\ {\rm new}} k_{i\nu}
$$
are rational, with bounded denominators. The new contribution remains active on **each** occupied class after this averaging: otherwise the sampled difference from the identity would be old there. In each class there is consequently a non-CM twist group with nonzero grouped coefficient. As the $l_i$ differ, no such group in one new part occurs in any other expansion.

## Eliminate the common moving denominator before using the archimedean bound

In each occupied progression, use the [characteristic-zero trace argument](../notes/2026-12-13-genuine-newforms-on-a-fixed-physical-cm-slope-and-unit-readings-at-short-conductors-for-many-distinct-order-primes.md) on the following finite list of rational sequences:
$$
            Y_i(q),\qquad U_i(q),\qquad
            b_j U_i(q)-b_i U_j(q)\quad (i<j,\ b_i b_j\ne0).
$$
Each has an active non-CM twist group on that progression, since the last combination has the active fresh group of the $i$th level with nonzero multiplier and no competing term from the $j$th level. The zero loci have density zero by independent variation of the connected special linear factor. After multiplying by a fixed integer all are integers of size $O(\sqrt q)$ by the weight-two bound. Off these zero sets they are therefore units modulo $p$ for all sufficiently large $X$. This argument takes place on the fixed progressions before restricting to the short family.

At most one of the quantities
$$
                          V_i(q)=U_i(q)-h_q b_i                            \tag{2}
$$
can vanish modulo $p$. If $b_i=0$ this follows from the unit property of $U_i(q)$. Two vanishings with nonzero $b_i,b_j$ would kill the last sequence above, since the common term cancels. Directly clearing the denominator $q$ in each separate $V_i$ would lose the useful archimedean bound. Here we only reduce $h_q$ at $p\ne q$.

Also discard the $q$ at which a selected slope has zero $p$ position or two positions agree up to sign. For each of the finitely many ratios $u$ testing these conditions, with fixed numerator and denominator $s,\bar s$, the element $u$ is nontorsion by distinct prime supports. Failure implies $q\mid N(s^e-\bar s^e)$ with $e=(q-1)/p\ll X^{1-\theta}$. Their total logarithmic size is $O(X^{2-2\theta})=o(X/\log X)$. This proves part 1. Regularity for $A,B,C$ costs at most $O(\sqrt X)$ exceptions, since $p>2\sqrt q+2$ and an exceptional curve must have trace two, a fixed-trace CM norm condition.

## Independent second-prime motion and the complete sum

Keep all indices with $V_i(q)\ne0\bmod p$. For $r\equiv1\bmod N_0$, the coefficient of a new trace in (1), grouping twists in one embedding, is the sum of $k_{i\nu}(a_q(f_{i\nu})-h_q)$ in that twist group. Summing these coefficients over all the new groups gives exactly (2). Consequently one of them is a unit for each kept index, at the chosen place. All levels, coefficient fields and possible choices of groups come from fixed finite lists. Thus the exceptional study primes in the perfect-group and residue-trace argument of the arbitrary pair-value theorem are uniformly bounded.

Now use that argument at $r$ alone. The common solvable restrictions are the old splitting, the involution on the class-two field, the mutual angular splitting and the specified positions of the fixed ratios. They do not require that $q$ itself be an involution prime. In each selected special linear factor the trace can vary over its entire residue field, and its contribution to $Y_i(qr)$ is a sum of the residue embeddings with at least one unit coefficient. This maps onto $\mathbf F_p$ by independence of embeddings and rationality of the values. The selected factors act independently across the kept indices. This proves part 2.

Finally use [the arbitrary-first-prime law](../notes/2026-12-13-every-regular-first-conductor-tests-the-whole-primary-with-one-additional-involution-prime-and-the-exact-joint-law-of-the-two-coefficients.md) at depth one. Its translating triple commutator still fixes every coefficient system and marked ratio used here, taking its first entry in inertia over $q$. The full correlation projects to the same joint ideal of the first and mixed coefficients as in the arbitrary pair-value theorem. If the first coefficient is zero, the law on the mixed coefficient gives exactly part 3, since a nontrivial finite usual primary has positive integral half length. The counts follow from the retained family size and the $O_\theta(X^{1-\theta})$ possible $q$ for each $p$.

Even with nonzero first-prime pair values of bounded archimedean size, the freedom of their second-prime extensions leaves the whole-sum cancellation question open. No second-prime residue prescription here fixes every entry above a first-prime label.
