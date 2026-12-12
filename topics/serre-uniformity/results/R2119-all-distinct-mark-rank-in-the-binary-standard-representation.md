# Large rank in the binary standard representation from all-distinct theta marks

Use [the five-sign formulas](R2119-all-distinct-theta-marks-and-exact-head-cancellation-with-five-scalar-signs.md) and [the all-height rank theorem](R2119-an-invertible-four-angle-system-for-all-distinct-marks-at-arbitrary-height.md). Keep the notation there, especially $F=K\mathbf Q(E[2])$ and the four rows $(a,b)$. We work over $F$ and keep the six marks separate. This removes the entire cubic-action exception, irrespective of the reduction type.

## 1. A product with zero sum on every three-cycle

Fix a dot-product basis of the binary multiplicity space for each profile, using the same basis for all the scalar signs and both graphs of that profile. This is possible in the coordinates of (2) of the five-sign formulas since all the vertical lifts have even coefficients, and the changes from the original binary lattice and the odd graph maps on two-torsion are independent of the signs modulo two. For each label $m$ in (2) let $W_{\sigma,m}$ be the ratio of its individual evaluations for the plus and minus graphs. Fix a nonzero binary point $A\in E[2]$ and set
$$
 c=(1,2,-3),\qquad c_A(m)=c_i\quad\text{if }m_i=A,\qquad
 V_{\sigma,A}=\prod_m W_{\sigma,m}^{c_A(m)},\qquad
 V_{ab,A}=\prod_{i,j=\pm1} V_{(i,j,+,a,b),A}^{ij}.
$$
Here $i,j$ in the row product are signs, unrelated to the slot index used for $c$. By the individual normalization these values belong to $F^\times$ and have height $O_f(H)$, once nonvanishing is known. For any $g\in G_{\mathbf Q}$ they transform as
$$
 g V_{\sigma,A}=V_{\sigma,gA}^{\varepsilon(g)},\qquad
 \prod_{A\ne0} V_{\sigma,A}=1 ,
$$
where $\varepsilon$ is the Cartan character. The same identities hold for each row product. The first uses the exchange of the two graphs outside $K$ and the simultaneous binary permutation of the labels. The second uses $\sum_i c_i=0$.

**Theorem (proved).** Given any $M\ge p^\nu$ profiles with fixed $\nu>0$, the valuation rank of the $V_{\sigma,A}$ over all binary points and these profiles is at least $M p^{-o(1)}$ on primes over $q>7$, $q\nmid fp$ of potentially good reduction. The same lower bound holds using one selected row product per retained profile and the same $A$ for all. No prime in this support has a binary decomposition group containing a three-cycle, even if $q$ is ramified. One can match this many distinct profiles to distinct rational primes in the support with an actual vanishing all-distinct theta-null.

## 2. The leading term with weights

In any Tate chart let $A_0$ be the toric binary point. For each of the three upper bits $e_0+w$ in (2), the two marks with that upper bit have $A_0$ in the same slot and interchange the other two labels. The three upper bits correspond to the three different slots of $A_0$. Indeed in dot-product coordinates the upper translation records the non-toric bits of the three labels, up to the fixed change between multiplicity coordinates and their dual. Its weight is two and the missing coordinate is the toric one. Thus for $A=A_0$ our weights are constant within each of the three pairs, and each such constant is a nonzero integer of absolute value at most three.

The exact head cancellation in the four rows holds even for individual marks. In fact the vertical series on the shortest slot in the $e_1$ pair is independent of the first sign up to an overall sign, and the one in the $e_2$ pair is independent of the second sign in the same sense. The series on the shortest slot in the last pair only uses the first two signs. The signs disappear on taking sixteenth powers. Moreover the two individual signs of a graph have the same leading valuation at every true pole for every mark, by the unique centered lift there. Thus the individual ratios are units at every true pole.

For $A=A_0$ the difference of squares argument in §2 of the five-sign formulas still applies to each pair before raising its product to the indicated weight. Consequently (6) acquires just the nonzero multiplier $c_A(m)$ for either mark of the last pair. At every true pole with toric label $A$ we get
$$
                v_q(V_{++,A}-1)=b_s(-v_q(j(E)))/p .                 \tag{1}
$$
At infinity for $H_\infty\ge H/2$ the main matrix expression on the right of (8) of the all-height rank theorem is likewise multiplied by the same integer, and the neglected terms still have the uniform exponential gap. Indeed all the other pairs have larger gaps and the linear term of $(1+x)^c$ is $cx$ also for negative $c$. The compact determinant and large-$L$ arguments there give, for $A$ the toric label at the chosen real embedding, a row with
$$
                     \log|V_{ab,A}-1|=-b_s L+O_f(\log p)            \tag{2}
$$
outside $O(1)$ profiles. At such an embedding all individual evaluations are nonzero. If the finite poles dominate, nonvanishing follows at any true pole.

## 3. Separation over the field of labels

In the archimedean case use (2). Otherwise fix a place of $F$ over each true pole once for the given source. The corresponding toric labels are independent of the profiles. Choose $A$ covering at least one third of the total finite pole height. Then the sum of $(-v_q(j(E)))\log q$ over the primes where we use (1) exceeds or equals $H/6$. No formula for the depth at the other labels is needed.

As in §5 of the all-height rank theorem, keep one residue class of the distinct $b_s$ modulo $\lceil(\log p)^2\rceil$. For every nontrivial quotient of two different subset products of the retained rows, the first active term dominates in (2), or gives exactly the depth at every selected pole in (1). Thus the quotient $V$ satisfies $h(V)\gg_f H/\sqrt p$ by applying height to $1/(V-1)$. A fixed place for each prime suffices since $[F:\mathbf Q]\le12$. Use the full logarithmic vectors with the usual local degree weights at all places, whose sum of absolute values is twice the height. The subset products for $m$ retained rows lie in a ball of radius $O_f(mH)$ in their real span, with pairwise separation $\gg_f H/\sqrt p$. Packing gives dimension $\gg m/\log p$. Removing all infinite coordinates and the places above $2,3,5,7,fp$ costs bounded dimension. The true pole coordinates are zero, so the asserted valuation rank follows, also for the individual scalar choices by linearity.

At a fixed place with a three-cycle in the binary decomposition image, squaring a lift if necessary gives a binary three-cycle with trivial Cartan character. All three valuations in the transformation law are equal and sum to zero. Thus none of these places occurs. Taking a maximal nonzero minor for the row products and a nonzero term of its determinant gives distinct places and profiles. Retaining one place per rational prime costs at most a factor twelve. A nonzero valuation requires the individual vanishing stated in the theorem, by the good frame interpretation of the evaluations.
