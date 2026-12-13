# R3022 — A saturated lattice of all full-level isogeny maps and detection of every affine weight on the actual CM frames

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-saturated-lattice-of-all-full-level-isogeny-maps-and-detection-of-every-affine-weight-on-the-actual-cm-frames.md)。以下保留全部证明正文。

# A saturated lattice of all full-level isogeny maps and detection of every affine weight on the actual CM frames

Fix the old neat quaternionic Shimura curve $X$, its rational elliptic map $f$ to $A:y^2=x^3+225$, and the CM source used for the [unstabilized original numerator](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md). Clear its fixed old denominators once. Use sufficiently large primes on the same strong split ray. Write $X_b$ in this note for the **curve** with a full $p^b$ frame on the rank-two local Morita factor, and $P_b[\ell]$ for the actual point indexed by a cyclic line $\ell\in\mathbb P^1(\mathbf Z/p^b)$. Its unit-slope values are $\sigma_t P_b[1]$ in the projective field $L_b/K$ of the original numerator, where $K=\mathbf Q(\sqrt{-3})$. Every line gives a degeneracy map $\delta_{\ell,b}:X_b\to X$ by quotient, retaining the transported old structure. Denote the induced geometric homomorphism to $A$ by $F_{\ell,b}=(f\delta_{\ell,b})_*$; differences of values of a curve map compute its homomorphism on the Jacobian. For a disconnected level use the product of the Jacobians of its geometric connected components.

The following two lattices have full rank and are saturated at $p$.

* Suppose $a_p^2\ne1\bmod p$. The $p^{b-1}(p+1)$ actual $F_{\ell,b}$ span a free direct summand of $\operatorname{Hom}_{\overline{\mathbf Q}}(JX_b,A)\otimes\mathbf Z_p$ with precisely these basis elements. The condition holds throughout a strong ray obtained by adding complete splitting on $A[2]$: there $a_p$ is even, so Hasse's inequality excludes $a_p=\pm1\bmod p$ for large $p$.
* Use any complete affine chart $\mathcal A_b$ complementary to one residue direction in $\mathbb P^1(\mathbf F_p)$, of size $p^b$. For $g\in G_b=\operatorname{SL}_2(\mathbf Z/p^b)$ set
$$
                      B_w(g)=\sum_{\ell\in\mathcal A_b}
                                             w_\ell P_b[g\ell].
$$
The columns $w\mapsto (B_w(g)-B_w(1))_{g\in G_b}$ for the $p^b$ individual affine lines span a free saturated $\mathbf Z_p$-lattice in the product of the actual completed point groups of $A(L_b)$. This assertion only needs ordinarity on the specified split ray. In particular for every integer weight vector with a coefficient prime to $p$, some frame gives a difference of exact order $p^b$ modulo $p^b$, also over $K^{\rm ab}$. The center and all old test data stay fixed as the frame changes.

These conclusions apply to the complete native first-weight map itself, whose coefficients on the affine chart are the least residues of $t^{-1}$ for units $t$ and zero on the other slopes. They also apply to every other primitive vector on that chart at the same level. We give below the exact surviving seventh coordinate when the change of frame approaches the original marking in the principal congruence subgroup.

## Actual point values and the first level

At the finite adelic place $p$ the full level identifies the possible cyclic quotients of a framed source with the primitive columns modulo units. In a basis with connected first vector their affine part is represented by $(t,1)$ for $t\in\mathbf Z/p^b$. For a fixed framed maximal-order CM object, all these images with their fixed old data are defined in the abelian CM reciprocity field with level $p^b$. To define the $P_b[\ell]$, first average by the **same sum** over the bounded kernel above $L_b$ used for the raw point, on every label. Equivalently one can use the torus quotient by local scalars and the principal congruence in the projective action, which acts on every line; scalar units have already been forgotten by the quotient maps. This gives the same old trace on the unit slopes, since their local projective stabilizer is exactly that congruence. On the other slopes this definition keeps any stabilizer multiplicity. The bounded old kernels map isomorphically under projection to lower levels: the relative $p$-kernel already maps isomorphically onto the relative projective kernel and the old correction on unit ratios is tame. Thus one may trace each row of the tree identities below using compatible representatives of this fixed old kernel. The inertia lift of a split diagonal ratio acts by $t\mapsto u t$ on all affine slopes and commutes with the old trace. A common unit change of the initial basis is absorbed by choosing slope one for the raw point. Changing the full frame by $g$ sends the line $\ell$ to $g\ell$. Thus the expressions $B_w(g)$ use actual points in the one projective field even when $g$ does not normalize its reciprocity torus. The full framed CM source before forgetting the scalar action can be taken over $K^{\rm ab}$ by CM reciprocity.

Write $V_1=\mathbf F_p[\mathbb P^1(\mathbf F_p)]$ and $V_1^0$ for its augmentation subspace. It is irreducible under $\operatorname{SL}_2(\mathbf F_p)$. Indeed a nonzero submodule contains a vector fixed by the upper triangular translations, a cyclic $p$-group. In $V_1^0$ its fixed subspace is the line spanned by the sum of all affine labels: the $p$ equal affine coefficients force the coefficient at infinity to be zero. The translates of this vector, obtained by omitting each possible label, span $V_1^0$ by their pairwise differences. The complement of $V_1^0$ in $V_1$ is the constant line, since $p+1$ is a unit.

Send $w\in V_1$ to the function $g\mapsto\sum_\ell w_\ell P_1[g\ell]\bmod p$ modulo constant functions. Its kernel is stable by change of frame. On $V_1^0$ this map is injective: take $w(t)=t^{-7}$ on units and zero on zero and infinity. Its sum is zero for $p-1>7$. At the identity frame its value is the primitive [seventh moment on the raw point](../notes/2026-12-13-maximal-order-of-every-singly-punctured-original-stickelberger-point-and-the-full-seventh-moment-on-all-wild-layers.md). The diagonal matrix with entries $v,v^{-1}$ replaces each unit slope by $v^2t$, hence multiplies this value by $v^{14}$ modulo $p$. Choose $v$ with $v^{14}\ne1$. This gives a nonconstant function and proves injectivity by irreducibility.

In particular, on $X_1$ and after pullback to every $X_b$, the homomorphisms associated to $V_1^0$ remain independent modulo $p$. To check this passage carefully, use the preceding differences of framed CM evaluations, lifting frames through each subsequent full level. Their sources lie in $K^{\rm ab}$ and the indicated point difference remains indivisible there by the abelian saturation of the raw point quotients. If a Jacobian homomorphism defined over the abelian field of the level were divisible geometrically by $p$, its unique divided homomorphism would be defined over that same field, by torsion-freeness of geometric Hom. Evaluation on the differences of the two lifted CM points would then be divisible in $A(K^{\rm ab})$, also after taking the bounded old sum. The two frame changes used in such differences have determinant one and remain on the same geometric component; additive constants in the individual morphisms cancel. Apply the argument first to the seventh vector and then to the whole stable kernel on $V_1^0$.

## The full geometric lattice

The pullback $F_0$ of the fixed old $f_*$ to any deeper full level is primitive on at least one component for all sufficiently large $p$. Here and below the old level is fixed and chosen neat before imposing full $p$ level. On an old geometric component where $f$ is nonconstant, $f_*$ itself is primitive at all but finitely many primes. The geometric deck group of a connected full-level component over that old component is $\operatorname{SL}_2(\mathbf Z/p^b)$ or its central quotient according to the framing convention. This follows from norm-one strong approximation for the indefinite quaternion algebra, prescribing the fixed old arithmetic subgroup and the local congruence at $p$. See [Voight, Quaternion Algebras, Chapter 28, Main Theorem 28.5.3](https://jvoight.github.io/quat-book.pdf#page=493). This deck group has no abelian $p$-quotient: elementary upper and lower unipotents generate over the local principal ring by elimination. Conjugation by $\operatorname{diag}(d,d^{-1})$ for $d^2-1$ a unit writes each such elementary unipotent as a commutator.

In fact, if the pullback of the geometric homomorphism $f_*$ were $p$ times another one, integration on the curve at a geometric basepoint would give a morphism $h$ with $[p]h=f$ pulled back, up to translation. For each deck transformation $g$ the function $h\circ g-h$ would be constant in $A[p]$. These constants define a homomorphism of the deck group to $A[p]$, hence vanish. The morphism $h$ would descend to the old curve, contradicting primitivity there.

Use the adjacency Hecke identity on the $p$-adic lattice tree, namely the sum of all $p+1$ neighbor homomorphisms at a vertex is $a_p$ times its homomorphism. This is the spherical Hecke relation with the fixed old eigenmap. Central scalar factors from a return step preserve the chosen old marking on the strong ray and zero-degree divisor classes eliminate translations. In particular
$$
                        \sum_\ell F_{\ell,1}=a_p F_0 .
$$
In every pullback the right side is nonzero modulo $p$. It is fixed by the frame group and the injected irreducible $V_1^0$ has no frame invariants. This proves independence of all first-level columns, also after pullback.

For $\ell_0\in\mathbb P^1(\mathbf F_p)$ sum all $F_{\ell,b}$ whose first direction is $\ell_0$. For $b\ge2$ the sum modulo $p$ is
$$
          a_p^{\,b-2}(a_p F_{\ell_0,1}-F_0).                            \tag{1}
$$
At the first step subtract one parent from the Hecke sum. Thereafter the sum over the children counts each earlier parent $p$ times, giving (1) by induction. This identity is on the full level at which all labels are defined, with the lower maps pulled back. The same counting on frame-indexed CM points gives (1) for their values, up to a constant in the frame function if a normalization of $f$ is required.

The principal congruence kernel $H=\ker(G_b\to G_1)$ is a $p$-group. It acts transitively on the lifts of each first direction, as is seen on the standard affine direction by translations by $p\mathbf Z/p^b$ and then by conjugation. A nonzero kernel of the map $\mathbf F_p[\mathbb P^1(\mathbf Z/p^b)]\to\operatorname{Hom}(JX_b,A)/p$ therefore has a nonzero $H$-invariant, which is a linear combination of the fiber sums (1). On the first-level augmentation these sums give $a_p^{b-1}$ times the independently detected first-level homomorphisms. On the constant vector they give $a_p^{b-2}(a_p^2-(p+1))F_0$, nonzero under the stated hypothesis. Their two images have zero intersection by the invariance argument above. Hence there is no kernel. Integral independence and saturation follow by extending the independent reduced columns to a basis over $\mathbf Z_p$.

## The affine chart at the fixed CM center

For the chart $(t,1)$ the additive translations form a cyclic group of order $p^b$ acting regularly on its basis. The kernel of the reduction of the frame-difference evaluation, restricted to this chart, is stable under that group. A nonzero such kernel contains the sum of all $p^b$ affine lines. In (1) sum over all finite first directions; the parent term disappears modulo $p$. The resulting frame function modulo constants is $a_p^{b-1}$ times the evaluation of the sum of all **first-level** affine lines. This is a nonzero vector of $V_1^0$ and was detected at the actual CM center. Thus the restricted map is injective. Conjugating changes the omitted direction, which proves the assertion for every chart. All integral and order assertions now follow as in the preceding lattice argument, using the abelian saturation already proved for $A(L_b)/p^b$.

There is also an exact depth calculation for translations near the original frame. Fix a nonzero $c\in p\mathbf Z$ with $s=v_p(c)$, and write $W_b(c)$ for the complete first-weight sum after replacing each slope $t$ by $t+c$. Put $Y_{k,b}=\sum_{a\in U_N}a^k\sigma_{a^{-1}}P_b[1]$. On the unit slopes the new coefficient is $(t-c)^{-1}$ modulo $p^b$ and the nonunit slopes still have zero weight. Thus in the actual point quotient,
$$
             W_b(c)=\sum_{j\ge0} c^jY_{j+1,b}\pmod {p^b},                \tag{2}
$$
a finite sum modulo $p^b$. Reindexing shows that $Y_{k,b}$ is entirely in the tame $\theta^k$-part in this quotient. In the seventh part the first surviving power in (2) is $c^6Y_{7,b}$ and the next possible exponent is $6+(p-1)$. Since $Y_{7,b}$ has exact order $p^b$, this gives
$$
        \operatorname{ord}\big(e_{\theta^7}W_b(c)\bmod p^b\big)
                              =p^{(b-6s)_+}.
$$
In the marked $\theta$-part the first term is $Y_{1,b}$ and all other exponents are at least $p-1$. Therefore
$$
       e_\theta W_b(c)\equiv Y_{1,b}\pmod {p^{\min(b,(p-1)s)}} .
$$
In particular $6s<b\le(p-1)s$ allows a nonzero seventh part while preserving the entire original marked coordinate at the precision of the layer. The complete first-weight map is geometrically primitive, and nearby CM frames have the stated primitive or growing-order readings. At the original CM marking itself the seventh part vanishes identically. The finiteness criterion there continues to depend on the first part.
