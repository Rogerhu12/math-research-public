# R938. The nonconvex cap pieces must change shape, even when their separate rigid poses are free

The [closed changing oval](R938-two-nonconvex-caps-and-two-true-material-markings-of-the-thick-changing-oval.md) starts with a convex closed surface and modifies two small planar cap disks. The following observation specifies a necessary freedom in its next exact-metric construction. Moving those two modified disks only as separate rigid pieces is insufficient. At least one disk must lose its original marked shape. For the two radial graph disks used in this construction, the same conclusion holds for their unmarked images along an embedded path, as shown below.

## Convex replacement proposition

Let \(C:M\to\mathbb R^3\) be a closed \(C^2\) convex embedded sphere. Let \(D_1,\ldots,D_m\) be disjoint closed material disks such that each \(C(D_j)\) is planar with nonempty planar interior. Let \(X\) be a \(C^2\) immersion equal to \(C\) outside their interiors. Require that \(X\) and \(C\) have the same complete two-jet on each boundary. Write \(g=X^*e\).

Suppose \(F_t\), \(0\le t\le1\), is continuous in the material \(C^2\) topology, \(F_0=X\), and \(F_t^*e=g\). For every \(j\), suppose there is a continuous family of ambient rigid motions \(R_j(t)\), with \(R_j(0)=\mathrm{id}\), such that
\[
 F_t(p)=R_j(t)X(p)\qquad(p\in D_j).
\]
The motions of different disks are independent in this assumption. Then there is one continuous ambient rigid motion \(Q(t)\) for which
\[
 F_t=Q(t)X
\]
on the entire sphere. In particular the optimally registered material displacement is zero. The proposition does not assume that the intermediate convex replacements defined below are embedded.

**Proof.** Replace each deformed disk by its undeformed planar version in precisely the same pose:
\[
 G_t(p)=
 \begin{cases}
 R_j(t)C(p),&p\in D_j,\\
 F_t(p),&p\notin\bigcup_j\operatorname{int}D_j .
 \end{cases}
\]
From the inside, the value and two derivatives of \(F_t\) on a seam are those of \(R_j(t)X\). The matching two-jets of \(X,C\) therefore make \(G_t\) a closed \(C^2\) immersion. Its metric is exactly \(C^*e\): outside the disks \(X=C\), and on a disk its new parametrization is a rigid image of \(C\). The immersion remains regular on the seam.

The Gaussian curvature of each replacement agrees with that of the convex immersion \(C\), including at this \(C^2\) regularity. Locally the metric is \(C^1\), and the connection one-form of its coordinate Gram–Schmidt frame depends continuously on the metric and its first derivatives. The distributional Gauss equation identifies the exterior derivative of this form, up to a common orientation sign, with the continuous extrinsic Gaussian curvature times the area form. This follows by smoothing each immersion locally in \(C^2\) and passing to the limit in the smooth Gauss equation. The equal metrics thus give the same curvature everywhere. The closed \(C^2\) nonnegative-curvature convexity theorem consequently makes \(G_t\) an embedded convex surface. This step is necessary: an inserted disk must not simply be assumed disjoint from the rest of an arbitrary deformed surface. Rigidity of closed convex surfaces now supplies \(G_t=Q(t)C\), with the original material correspondence. Four affinely independent fixed points of \(C(M)\) determine \(Q(t)\), so \(Q\) is continuous and \(Q(0)=\mathrm{id}\).

For \(p\in D_j\),
\[
 Q(t)C(p)=R_j(t)C(p).
\]
Thus \(Q(t)^{-1}R_j(t)\) fixes a planar open set pointwise. The only Euclidean isometries with this property are the identity and reflection in that plane. Both \(Q(t)\) and \(R_j(t)\) have positive determinant, by continuity from the identity. The reflection is excluded. Hence \(R_j(t)=Q(t)\) for every \(j\). Substitution into the original \(F_t\) proves the result. \(\square\)

If each \(X(D_j)\) contains four affinely independent material points, continuity of \(R_j\) need not be imposed separately. When each restriction \(F_t|_{D_j}\) is congruent to \(X|_{D_j}\) with the marked correspondence, those four point images determine its unique rigid motion continuously. The actual raised cap cores have this property: three boundary points lie in the original cap plane and an interior point is off that plane.

## Application and limits

For the changing oval, take the two material core disks of radius \(q\). The cap modification is the graph of
\[
 \eta(1-(x^2+y^2)/q^2)_+^4 .
\]
It and its first and second derivatives vanish at the rim. Replacing each whole modified disk by its planar disk exactly recovers the preliminary convex sphere. The proposition therefore applies even if both nonconvex cap pieces are allowed arbitrary, independently chosen, continuous rigid positions. At least one of the two disks must lose marked congruence in any nontrivial exact-isometric continuation.

For an embedded path the same conclusion here holds for unmarked disk images. On a radial graph disk the intrinsic metric in polar coordinates is \(E(r)\,dr^2+r^2d\phi^2\), with \(E(r)=1+h_r^2\). The intrinsic distance of a point to the boundary is \(\int_r^q\sqrt{E(s)}\,ds\): any path to the rim has at least this length from its radial component, and a radial segment attains it. Every disk isometry therefore preserves \(r\). On each positive-radius circle it sends \(\phi\) to \(\pm\phi+c(r)\); the sign is locally constant and the zero mixed metric coefficient forces \(c\) to be constant. All such self-isometries come from ambient rigid motions preserving the graph. If an embedded \(F_t(D_j)\) is congruent to the initial disk image as a set, composing that ambient congruence with the two embeddings gives an intrinsic self-isometry of the initial disk. Absorbing its ambient realization gives marked congruence, and the four affinely independent material points determine the resulting pose continuously. Thus both cap images cannot remain individually congruent throughout a nontrivial motion of this particular oval.

The reflection issue distinguishes a continuous bending from a pair of disconnected realizations. A stationary graph disk and its reflection in its boundary plane can have the same metric and seam data. The proposition does not rule out these discrete alternatives; it rules out a path that keeps every disk congruent to its original shape while moving between them.

This result supplies no numerical \(10^{-6}\) error lower bound. It also does not exclude a fixed-metric deformation that changes the shapes of the modified disks. The [local isometric collar construction](R938-two-true-isometric-collars-on-the-changing-closed-oval-sphere.md) can be coupled to such variables, but its deep-cap and global metric conditions remain to be solved.

## The two established inputs

For the convexity step at exactly the required \(C^2\) regularity, use Mohammad Ghomi and Changwei Xiong, [*Nonnegatively curved hypersurfaces with free boundary on a sphere*, Proposition 7.1](https://ghomi.math.gatech.edu/Papers/nonnegative.pdf), taking its exceptional set to be empty. It concludes convexity for a closed \(C^2\) immersion with nonnegative curvature.

For rigidity use the closed-convex-surface rigidity theorem of Cohn-Vossen and Pogorelov, including flat regions. Its formulation and historical extension are discussed in Mohammad Ghomi and Joel Spruck, [*Rigidity of nonnegatively curved surfaces relative to a curve*, introduction and Appendix A](https://ghomi.math.gatech.edu/Papers/rigidity.pdf). The original Pogorelov work is catalogued as [*The rigidity of convex surfaces*, Trudy Mat. Inst. Steklova 29 (1949), 3–99](https://www.mathnet.ru/eng/tm1069). No assertion about arbitrary nonconvex closed surfaces is imported from these theorems.
