# Simultaneous local detection and saturation on actual mixed isogeny squares

Let $p$ be sufficiently large, $s\not\equiv0,\pm1\bmod p$ a prime and $r$ a prime with
$$
                                r\ge p^5(s+1)^2.
$$
For any $E/\mathbf Q_p$ with potentially good supersingular reduction consider the $r$- and $s$-lines $C,D$. Set
$$
 U_{CD}=\frac{u_s(E/C,D_C)}{u_s(E,D)}
       =\frac{u_r(E/D,C_D)}{u_r(E,C)},\qquad
              u_i=i^{12}\Delta(iz)/\Delta(z).
$$
The subscripts on lines denote transport by the corresponding isogeny. The equality follows by cancellation of differential discriminants.

**Local theorem.** Some four-term ratio
$$
                      \frac{U_{CD}U_{C'D'}}{U_{C'D}U_{CD'}}      \tag{1}
$$
is nonzero modulo local $p$-th powers in the compositum of the projective division fields. No full-image or non-Wieferich assumption is needed here.

**Global theorem.** Let $(E,p)$ be an actual exceptional pair. Suppose in addition that $r,s$ have full mod-prime images and satisfy the hypotheses of [the intersection theorem](R2119-exact-intersection-of-two-actual-degeneracy-images.md). In the field $F=\mathbf Q(\mathbf P E[r],\mathbf P E[s])$ the actual mixed differences give simultaneous $p$-saturated copies of
$$
                 W=\operatorname{Aug}_{\mathbf Z_p}\mathbf P E[r]
                        \otimes\operatorname{Aug}_{\mathbf Z_p}\mathbf P E[s]
$$
in the localized free Mordell–Weil lattices of **both** lower Jacobians, via the two transpose degeneracy differences. The same holds on their fundamental optimal quotients. Their reductions give a common $rs$-dimensional space of full residual Kummer classes, unramified outside $p$, whose scalar evaluations inject into the product of local multiplicative groups modulo $p$-th powers at $p$. When $J$ is integral, these scalar evaluations use global units.

## 1. Keeping just one small-prime line

Fix one source $s$-line $D$. Use the supersingular graph of [the large-degree local theorem](R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc.md), Sections 1–2, with the projective homomorphism marking modulo $p$. Append to each vertex a single $s$-line on the target. Transport this line along every prime-to-$ps$ isogeny. Here the modulus for the Page–Wesolowski theorem cited there is $ps$. By the Chinese remainder theorem the action at the starting curve is the product of the local unit action modulo $p$ and $\mathrm{GL}_2(\mathbf F_s)$ on the line, since the maximal order at $s$ is a full matrix order. The stabilizer is the product of the scalar units and a line stabilizer. Its norm group at $s$ is the whole unit group, so there are still just two degree parts. The action is transitive on the markings and satisfies the congruence condition by transport. All geometric stabilizers remain $\{\pm1\}$.

The new vertex count is $V\ll p^4(s+1)$. From the start with its fixed line $D$, the number of $r$-edges into each compatible vertex has main term $2(r+1)/V$ and the squared counting norm of the error is at most $4r$. Thus at most an $O(V/r)$ fraction of the compatible part is missed. Our choice of $r$ makes this $O(1/(p(s+1)))$.

At each target with its projective marking, at least one of its $s+1$ lines has nonzero logarithmic derivative of $u_s$ on the stack deformation disc, since two have distinct derivatives by [the logarithmic moments theorem](R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs.md). Keep this subset of proportion at least $1/(s+1)$.

As in Section 2 of [the last-edge theorem](R2119-local-detection-between-two-last-edges-in-every-deep-auxiliary-layer.md), use an element $h$ of reduced norm one modulo $p$ acting by precomposition on the projective homomorphism marking. It leaves the appended target line unchanged. When the original parameter has valuation below one take a norm-one residue whose square is not one. Otherwise take $1+\Pi$ modulo $p$ for a quaternion uniformizer $\Pi$. These choices are independent of the target. The omitted proportion and its translate sum to less than $1/(s+1)$. We therefore have realized vertices $(Y,[f],D_0)$ and $(Y,[fh],D_0)$ with unit logarithmic derivative for $D_0$. The comparison of marked lifts in that theorem uses only the two reductions modulo $p$ and equality of their degrees. Applied to the two actual $r$-isogenies, it gives parameters $t_1,t_2$ on the same disc with $0<v_p(t_1-t_2)\le1$. The appended prime-to-$p$ line lifts uniquely. Consequently
$$
                    0<v_p(U_{CD}/U_{C'D}-1)\le1.
$$
This ratio cannot be a $p$-th power even after unramified extension of the good-model field of ramification index at most six, by the binomial theorem.

Finally $\prod_D u_s(E,D)$ is constant independent of $E$: it is a modular unit on $X(1)$, which has only one cusp. Hence $\prod_D U_{CD}=1$ for each $C$. If (1) were always trivial, the nontrivial row ratio just found would be constant modulo powers as $D$ varies and killed by $s+1$, a contradiction. This proves the local theorem. The same norm identity holds in the other direction.

## 2. Two actual saturated images

The subgroup of the joint projective image acting trivially at $s$ contains $\mathrm{PSL}_2(\mathbf F_r)$ on the first factor. Indeed its first projection is normal, cannot be trivial by the order inequality $r>s$, and every nontrivial normal subgroup of $\mathrm{PGL}_2(\mathbf F_r)$ contains the simple subgroup $\mathrm{PSL}_2(\mathbf F_r)$ since its centralizer is trivial. This argument includes $s=2$ without a disjointness hypothesis.

More explicitly the joint image has order prime to $p$. The first augmentation is absolutely irreducible on $\mathrm{PSL}_2(\mathbf F_r)$ by double transitivity, and the second is absolutely irreducible on the full second projection by the same argument. Restricting first to the indicated normal subgroup and then acting on the multiplicity space proves absolute irreducibility of $W/pW$ even for an intersection of fields.

Map a tensor of line differences to the alternating sum of the four actual points on the mixed curve, carrying the actual $p$-marking. Its evaluation against the common cusp is (1). Localize at all places above $p$ simultaneously. Equivariance, irreducibility and the local theorem imply injectivity modulo $p$ for this scalar test. By [the full Kummer comparison](R2119-common-full-kummer-lifts-of-every-mixed-degeneracy-difference.md) the two projected Kummer images are identified up to the specified multiplier and are unramified outside $p$. Both are therefore injective modulo $p$ on the tensor. The scalar test uses global units for integral $J$: using the $u_s$ expression its support is confined to $s$, and using $u_r$ it is confined to $r$ by potential good reduction.

The localized torsion cannot contribute a copy of $W/pW$. In either lower Jacobian the localized $p$-primary torsion is filtered by subquotients of the residual module, hence has only one-dimensional constituents on restriction to the absolute Galois group. The same holds for its $F$-rational subgroup and its reduction. Thus the free projections stay injective modulo $p$, giving saturation over $\mathbf Z_p$. The optimal projection on either level has connected kernel with zero localized Tate module by the unique-system and type calculation in [the preselected quotient theorem](R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md), Sections 5–6. Hence it preserves the full residual Kummer injection and the same free-lattice assertion.

For maximal exceptional pairs one can, for example, first choose $s$ in $[p^8,2p^8]$ and then $r$ in $[p^5(s+1)^2,2p^5(s+1)^2]$, omitting $0,\pm1$ residues and the at most $p-1$ roots of $X^{p-1}=1$ modulo $p^2$ as in [the maximal-prime reduction](R2119-one-preselected-quotient-for-all-maximal-exceptional-pairs-without-integrality.md). Both choices work for all the pairs simultaneously. The new tensor has zero trace to the separate fields when the projective fields are disjoint. Its existence does not give a uniform rank bound.
