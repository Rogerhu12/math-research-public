# R4220 — The complete unit-logarithm remainders of distinct Cartan words are independent on one ball of the original Gaussian ordinary measure

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-complete-unit-logarithm-remainders-of-distinct-cartan-words-are-independent-on-one-ball-of-the-original-gaussian-ordinary-measure.md)。以下保留全部证明正文。

# The complete unit-logarithm remainders of distinct Cartan words are independent on one ball of the original Gaussian ordinary measure

Let $\Phi=\sum_{j=1}^{12} d_j\,\mathbf1_U(u_j)\ell_p(u_j)$ on the projective study line be the [physical, single-class integrand](../notes/2026-12-14-one-fixed-degree-twelve-rational-function-with-disjoint-gaussian-zeros-and-poles-gives-the-actual-minus-thirty-nine-ordinary-first-moment.md), and let $I=\int\Phi\,d\mu_+$. Write $H_j=q_j^{-1}\pi^m q_j$ for the genuine common old-level returns of the [axial formula](../notes/2026-12-14-all-twenty-four-gaussian-cartan-returns-on-the-actual-ordinary-measure-and-the-exact-cancellation-of-their-logarithmic-translation-terms.md). For every sufficiently large retained study prime remove the twenty-four distinct depth-one balls of their endpoints from the set of first directions, and fix a ball $B_0$ in any remaining direction. For any word $w$ in the $H_j^{\pm1}$ let $T_w$ denote pullback with the actual ordinary change of mass, so that
$$
 \int_{B} T_w\Phi\,d\mu_+ = \int_{wB}\Phi\,d\mu_+
$$
on every compact open $B$. The restrictions of $T_w\Phi$ to $B_0$, for all distinct reduced words including the identity, are linearly independent modulo locally constant functions over $\mathbf C_p$. In particular the two-axis commutator returns a complete analytic remainder independent of the identity and of all other reduced words. The statement applies to the twelve-term sum with its unit restrictions.

## Computing each pullback

Write $o$ for the base vertex of the tree and $a_j^+,a_j^-$ for the zero and pole of $u_j$. The axis through $o$ joining these two points is acted on by $H_j$ with translation length $m$: in the $u_j$ coordinate the multiplier has valuation $m$. The positive letter $H_j$ sends any ray whose initial direction is different from $a_j^-$ to one beginning in the direction $a_j^+$. The corresponding rule with the two signs interchanged holds for $H_j^{-1}$. For a reduced word $w=t_1\cdots t_n$ this concatenates the $n$ segments of length $m$ without cancellation along the path from $o$ to $wo$. In fact consecutive equal letters continue straight and distinct axes meet only at $o$ before transport. An outgoing edge in $B_0$ cannot cancel the last segment in the concatenation. Thus $wB_0$ lies in the ball of the attracting endpoint of $t_1$. Every sufficiently deep directed edge in $B_0$ increases in depth by exactly $mn$.

For completeness the global multiplier in $T_w$ is locally constant. At a ray $k$ take a vertex $v$ on it past the common segment of the rays from $o,w^{-1}o$ and put $b_w(k)=d(o,wv)-d(o,v)$. This integer is independent of a further refinement and is locally constant. Global left multiplication changes neither the sign of the ideal class of the corresponding vertex nor that of its parent since each $H_j$ preserves the original lattice away from $p$. The edge formula therefore gives $T_w\Phi(k)=\alpha^{-b_w(k)}\Phi(wk)$ and the asserted exact change of measure. On $B_0$ one has $b_w=mn$. Put $i=i(t_1)$ for the unsigned index of the first letter when $n>0$. Because the only zero or pole ball containing $wB_0$ is then one of the pair for $i$, the whole analytic differential on $B_0$ is exactly
$$
 \log_p(1+p)\,d(T_w\Phi)=
 \alpha^{-mn}\sum_{j\ne i} d_j\,d\log(u_j\circ w).                       \tag{1}
$$
For the identity include all twelve terms. This computation includes the unit part on every transported ball. For example in $[H_i,H_j]=H_iH_jH_i^{-1}H_j^{-1}$ with $i\ne j$ the omission is just $i$ and the multiplier in (1) is $\alpha^{-4m}$.

## Unique poles after every word

The differentials on the right of (1) extend as rational differentials to the entire projective line. For a nonempty reduced word their simple poles are precisely
$$
                    w^{-1}a_j^\pm,\qquad j\ne i(t_1).
$$
At the identity they are the original twenty-four points. Every pole in this list for one word is absent from the list for every other word. To see this, label the two endpoint directions for each generator by its positive and negative letters. The point $a_j^+$ is the limit of the path following arbitrarily many $H_j$ segments; $a_j^-$ uses $H_j^{-1}$. After $w^{-1}$, the ray to the translated point therefore has infinite reduced address consisting of the letters of $w^{-1}$ followed by the constant positive or negative $j$ tail. There is no cancellation at the junction since the last letter of $w^{-1}$ has index different from $j$. Two different infinite addresses give different endpoints: at the first discrepancy translate by the inverse of their common prefix, after which the rays have distinct first directions at $o$. An eventually constant address of the indicated type recovers the finite word by removing its entire constant final tail. This also separates every such point from the identity list.

Each residue in (1) is nonzero. A finite linear relation modulo locally constant functions on $B_0$ would give zero after differentiation. The rational differential so obtained vanishes on an open ball and hence identically. Taking a private simple pole of each participating word forces its coefficient to vanish. This proves the assertion.

All the pullbacks have the same integral $I$ over the full boundary. Thus integrated differences of words can vanish despite their independent analytic remainders. These identities exclude a finite linear combination of the distinct complete Cartan pullbacks collapsing to a locally constant return term, even on $B_0$. They do not determine $I$ and leave open a comparison using additional arithmetic input.
