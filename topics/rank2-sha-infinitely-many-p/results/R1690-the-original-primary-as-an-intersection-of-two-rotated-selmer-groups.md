# R1690 — The original primary as an intersection of two rotated Selmer groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-original-usual-primary-at-every-precision-as-an-intersection-of-two-rotated-field-selmer-groups.md)。以下保留全部证明正文。

# The original usual primary at every precision as an intersection of two rotated field Selmer groups

For $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$ and all sufficiently large retained $p$, let $m=p^a$, $a\ge1$ and $T=\Sha(E/\mathbf Q)[p^\infty]$. There exist pairs of cyclic ring class fields $D_1,D_2$ of degree $m$ over $F$, ramified at disjoint split conductors and dihedral over $\mathbf Q$, with the following property. Write $L=D_1D_2$, $G=\langle\sigma_1\rangle\times\langle\sigma_2\rangle$ for its group over $F$, $\sigma_j$ acting trivially on the other field, $z_j=\sigma_j-1$, and $Y=\operatorname{Sel}_m(E/L)$. There is an isomorphism
$$
       \boxed{\qquad
       (z_1\ker(z_2:Y\to Y))\ \cap\ (z_2\ker(z_1:Y\to Y))
                          \ \simeq\ T[m].\qquad}                    \tag{1}
$$
The intersection is taken inside one finite ordinary field Selmer group. It automatically has positive sign, is fixed by rotations, and the map in (1) is descent to the original Selmer group followed by the usual quotient. Both fields can avoid any fixed finite set of new conductors.

## From ordinary restrictions to the rotation criterion

Choose the split-prime data of [the finite second-lift calculation](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md). All fields split over the places of bad reduction and the study prime. At the new conductors Frobenius acts by $-1$ on $E[m]$ and there is no local cohomology over the base in degree one. The same holds over all fields in this $p$-extension. In fact the residue degree is odd and the coefficients are unramified, so Frobenius still acts by $-1$. Elsewhere one has unramified good reduction, and any restriction to an unramified extension is injective on the test for being unramified by the unchanged inertia group. Consequently restriction identifies the ordinary Selmer group of every intermediate field with the corresponding subgroup of invariants in $Y$. Globally this uses inflation–restriction and the absence of $E[p]$ over $L$, which also follows from the scalar $-1$ and the odd extension degree.

For a cyclic factor $D/F$ with generator $\sigma$, write $z=\sigma-1$, $H=\ker(\operatorname{Res}_{D/F}E\to E)$ and $W=\operatorname{Sel}_m(E/F)$. We claim that in the ordinary group over $D$
$$
 \operatorname{res} W\cap z\operatorname{Sel}_m(E/D)
          =\operatorname{res}\big(z\operatorname{Sel}_{z^2}(H/F)\big).
                                                                        \tag{2}
$$
To check this use the induced module $U=(\operatorname{Res}_{D/F}E)[m]$. Its $z$-kernel is the diagonal $E[m]$. Its $z^2$-kernel is exactly $H[z^2]$ since an affine sequence of $m$-torsion points has zero sum for odd $m$. Every subquotient of the induced module has residual composition factors $E[p]$ by the filtration of the regular representation in characteristic $p$ and absolute irreducibility. Hence the cohomology maps for inclusion of $z^2U$ in $U$ and of $H[z^2]$ in $U$ are injective. It follows that the subgroup killed by $z^2$ in global cohomology is exactly the image from $H[z^2]$.

At split places the affine-sequence inclusion is split on coefficient modules by the first coordinate and first difference, so the local Kummer conditions pull back exactly. More explicitly, a division of a local point in $H$ by $z^2$ has differences in the affine kernel. For a split product this is the usual point condition on two copies of $E[m]$, by Smith normal form of $z^2$ on the sum-zero integral lattice. Indeed the kernel has precisely two copies of $E[m]$ and determinant $m^2$, and the operation is an integral matrix on a product of elliptic curves. Conversely the two elliptic finite coordinates give finite images in the full product. At the ramified places both coefficient groups have zero degree-one cohomology, by the acyclic filtration. At other places the unramified condition pulls back through inclusion since inertia acts trivially. Thus Shapiro identifies the subgroup killed by $z^2$ in the field Selmer group with the second isogeny Selmer group. Any preimage under $z$ of a fixed class is killed by $z^2$, proving (2).

## The intersection

Choose the two functionals $l_j:S_a\to\mathbf Z/m$ in the finite second-lift calculation so that their restrictions to the rational point plane are a basis of its dual. This is possible by injectivity of $\mathbf Z/m$ over itself, or by splitting off the rational plane. In particular each is primitive. The two fields are disjoint over $F$ by their distinct totally ramified places. An element of the left side of (1) is killed by both $z_1$ and $z_2$, so it descends to $W$. Apply (2) in each field. The second-lift calculation eliminates the negative direction for each primitive functional. The resulting intersection is the restriction of
$$
                       \ker(l_1,l_2)\subset S_a.
$$
Subtracting a unique rational point class sets both functional values to zero, and thus the ordinary Kummer quotient maps this subgroup isomorphically to $T[m]$. This proves (1) with no freeness assumption on $T[m]$.

At each fixed $p$ the construction can also use the same pair through every precision up to a prescribed $a$, taking the corresponding subfields. A first correction at level $a$ reduces to the lower problem. More directly in the cup calculation, pair the inclusion of a lower positive class with $T_-$ at level $a$. The resulting value is the inclusion of the lower obstruction since the character reduces and the Weil pairings are compatible when the first coefficient is included and the second projected. In particular the matrix on the rational point subgroup stays invertible at every lower level.

It follows that the original usual group is finite exactly when at some depth multiplication by $p^{a-1}$ kills the whole intersection in (1). In the infinite case this last multiple has dimension at least the positive divisible corank at every depth. For sufficiently large $a$ its dimension equals that corank, by finiteness of the reduced quotient. This criterion only involves two rotation maps on a finite Selmer group, but does not establish the required bound on the intersection for infinitely many primes.
