# R1688 — Six pairs sharing a conductor in residual dimension four

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-six-pairs-sharing-one-conductor-for-all-lines-of-a-free-plane-in-residual-dimension-four.md)。以下保留全部证明正文。

# Six pairs sharing one conductor for all lines of a free plane in residual dimension four

Keep $d=4$, $n=2$ and the hypotheses of [the prescribed plane calculation](../notes/2026-12-10-every-line-of-an-arbitrary-free-selmer-plane-in-one-family-of-pure-deep-slopes.md) other than its restriction on $n$. Write $R=\mathbf Z/p^A$, $S_A=\operatorname{Sel}_{p^A}(E/\mathbf Q)$ and let $\Pi\subset S_A$ be any free rank-two summand. Assume $p$ sufficiently large, in particular $p>7$.

Seven conductors deep to $A$ suffice to realize every primitive line of $\Pi$ in the following sense. There are six first conductors $j_r$ sharing one last conductor $h$, and one uses only the six pairs $\{j_r,h\}$. For every primitive line $X$ of $\Pi$ some such pair and unit slope have a primitive lifting functional with kernel $X$. The true Heegner trace divided by $z^2$ has Kummer image generating $p^c X$ for the stable ordinary content $c$, with zero understood for $c\ge A$. If $c=0$, this point generates the full norm-zero lattice, the full trace kernel has usual primary $R^2$, and the restriction kernel on elliptic cohomology over $F$ is the image of $X$. In particular any two elementary directions of order $p^A$ in the original usual primary generating a free plane are then killed together over the compositum of these seven fields.

## Prescriptions at a common last place

Choose two rows of an embedding $S_A/\Pi\to R^2$. Give all six $j_r$ the first row and $h$ the second. Include the primitive negative point and fixed-place splitting prescriptions of the plane calculation throughout. Choose the first primes independently and index them by six distinct residues $r$ including $0$.

With the singular coordinates normalized by the original negative point, take the residual negative generators $u_{r0}$ at $\{j_r,j_0\}$ with coordinates $1,-1$ for $r\ne0$. In prescribing $h$ require $u_{r0}$ to have zero finite value there and keep the original negative point primitive. This is consistent by singular independence. Thus $u_{rh}=u_{0h}+u_{r0}$ with the same normalization.

In a fixed basis of $\Pi[p]$ we can arrange the two columns of the residual lifting functional on the pair $\{j_r,h\}$ to be
$$
                 b_r=(1,2r),\qquad b_h^{(r)}=\Gamma+(r,r^2),        \tag{1}
$$
where $\Gamma$ is one common unknown row. A simultaneous change of orientations by units has no effect if absorbed in the slope variables. This is the absolute and difference prescription of [the simultaneous first-prime calculation](../notes/2026-12-10-the-top-cyclic-digit-and-simultaneous-index-preservation-on-mixed-heegner-conductors.md), applied to the common strict plane. For precision, the absolute rows are set by the commutators of the independent old characters and the two vector translations. The differences of the last rows are set by commutators of the vector translations with the independent translations on $u_{r0}$. In the governing cochain equation $df=e(x\cup u_{r0})$ the global primitive exists by local triviality and Brauer reciprocity. On that commutator the change of the cochain value is the alternating difference of the two pairings of translations. The first type has zero change in the differences, and the second has zero change in the absolute rows.

The extra depth changes none of these commutator prescriptions. Work over the full division field through $p^A$. The old characters are independent there by disjoint ramification. The positive vectors and the negative $u_{r0}$ remain independent on restriction by the central scalar argument and distinct signs. The matrix-unit translation argument applies to their simultaneous values. Both types of commutator preserve all evaluations at level $A$ because they are taken over that division field, where the cohomology evaluations are homomorphisms. They preserve the auxiliary radical values as well. The initial first-coordinate Frobenius choice with $u_{r0}|_h=0$ is possible before the commutators by the same argument. The fixed deep primes need no nonzero point assumption in the prescription, which uses the residual two-step representations.

## Six choices suffice

For a nonzero residual vector $(x,y)$, failure of either column to detect it excludes at most three values of $r$ in total. The polynomials are $x+2ry$ and $\Gamma(x,y)+rx+r^2y$, both nonzero polynomials of the indicated bounds. Dependence of the columns excludes at most two more, since the determinant is
$$
                     \Gamma_2-2r\Gamma_1-r^2 .
$$
Thus at least one of the six pairs has independent columns and both detect the target residual vector. On that pair take the two columns over $R$ at full precision. A generator of the desired line is annihilated by a primitive combination with both coefficients units, by the two nonzero evaluations. The resulting functional is primitive by independence, and has the required kernel.

For each independent pair the remaining scalar proof in the prescribed plane calculation works with $n=2$. To see why one can keep the preassigned pair, choose a fresh further prime $i$ with a primitive finite row on $\Pi$, primitive negative point and nonzero negative switched test for that pair. This makes the three-place switched dimension one. The [reversible exchange theorem](../notes/2026-12-10-the-ordinary-and-fixed-ring-minima-on-every-terminal-tuple-with-one-switched-dimension.md) therefore gives the precise order $p^{A-\min(A,c)}$ of the actual triple. Choose the row at $i$ so its kernel differs residually from that of some unit slope. The second lift and interpolation now give the asserted common scalar valuation for this pair. The nonzero polynomial argument for all slopes only uses interpolation at three units. The test prime $i$ is absent from the splitting fields. Finally, a free plane of original usual classes lifts to such a $\Pi$ by the ordinary Kummer sequence, using that a free module of full exponent is injective and projective over $R$.
