# R2122 — All unramified copies of one division extension over the single field of a rational point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-all-unramified-copies-of-one-division-extension-over-the-single-field-of-a-rational-point.md)。以下保留全部证明正文。

# All unramified copies of one division extension over the single field of a rational point

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and choose
$$
 P=(-6,3),\qquad Q=(6,21).
$$
Write
$$
 B=K(E_{\rm tors}),\qquad M=\mathbf Q([n]^{-1}P:n\ge1),\qquad
 J=\operatorname{Gal}(M/\mathbf Q),\qquad U=\operatorname{Gal}(M/B).
$$
The notation for $M$ includes **all** solutions, hence all the torsion by differences, and $K$ by the CM action on torsion. Both fields are Galois over $\mathbf Q$. The group $U$ is abelian by Kummer theory. Its pro-$p$ component $U_p$ is a $J$-module by conjugation.

For a rational prime $p$ consider **all** fields $D$ with the following properties.

* $D/M$ is unramified at every finite place, and $D/\mathbf Q$ is Galois.
* $\operatorname{Gal}(D/M)$ with conjugation action is isomorphic to $U_p$ as a topological $J$-module.

There is no chosen isomorphism in this definition. It only uses one pair of fields, and no comparison of sizes or congruences between the different primes.

**Theorem.** For every sufficiently large $p$ the set of these fields is naturally the projective space of lines in
$$
              H^1(\mathbf Q,V_pE)/\mathbf Q_p\,\kappa(P),
                  \qquad \dim_{\mathbf Q_p}=1+r_p,\qquad
       r_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
                                                               \tag{1}
$$
The cohomology on the left uses all continuous cocycles. Two different such fields have finite intersection over $M$, and a vector space basis can be chosen with jointly linearly disjoint fields. A distinguished member is
$$
                       M([p^n]^{-1}Q:n\ge1).                    \tag{2}
$$
The compositum of the entire family at $p$ has relative Galois module $U_p^{1+r_p}$. Each member is abelian over $B$ and completely split at each finite place over $M$.

In particular the original primary is finite precisely when (2) is the **unique** field in this test. If it is infinite, one can find at least three members jointly linearly disjoint over $M$, including (2). For the original infinitude problem it suffices to prove this uniqueness for infinitely many different $p$.

The reason for using exactly one point in the base is the local detection of degree-two transgressions below. An equivariant homomorphism defined over a division field need not descend by a formal application of the central-element lemma.

## The first division module

Write $V=V_pE$. Over $K$ use one CM orientation $V_\psi=F(\psi)$, where $F=\mathbf Q_p$ at split $p$ and $F=K_p$ at inert $p$. Use the other orientation as well, after scalar extension in the inert case. We use good primes outside a fixed finite set. The CM image over $K$ on $T_pE$ contains the full $(\mathcal O_K\otimes\mathbf Z_p)^\times$ for these primes by CM reciprocity. In this example one can take the Artin symbols of principal generators congruent to $1$ modulo the fixed conductor and arbitrarily prescribed units modulo $p^m$. The CM action is abelian over $K$. Complex conjugation exchanges the two orientations. In particular $V$ is absolutely irreducible as a $\mathbf Q_p$-representation of $G_{\mathbf Q}$, its equivariant endomorphism ring is $\mathbf Q_p$, and $E[p]$ is absolutely irreducible as well. Indeed the two residual characters over $K$ are distinct, and the other coset interchanges their lines. Every Galois-stable full lattice in $V$ is homothetic to $T_pE$, by rescaling into that lattice and reducing modulo $p$.

Put $\Gamma=\operatorname{Gal}(B/K)$. The group $U$ embeds by the compatible division cocycles of $P$ in $\prod_\ell T_\ell E$ with the indicated action. The image is closed, hence the product of its primary components by the profinite integer action. The $p$-component spans $V$. Indeed $H^1(\Gamma,V)=0$ by a central element acting with invertible difference from $1$, and the nonzero global class of $P$ stays nonzero on $G_B$. Irreducibility over $\mathbf Q$ gives the assertion. Thus $U_p$ is a full lattice, isomorphic to $T_pE$ with its action. In this argument $\Gamma$ can be used directly, without identifying the full torsion field with a class field.

## Local detection in degree two

Let $J_K=\operatorname{Gal}(M/K)$. Fix a place $v$ of $K$ over $p$ where $V_\psi$ has a nonzero finite local point direction. At split primes choose the place with the nonzero Hodge–Tate weight for this orientation. In the inert case take the unique place. Use compatible decomposition subgroups $J_v,\Gamma_v$ and put $U_v=J_v\cap U$. We prove that
$$
          H^2(J_K,V_\psi)\ \longrightarrow\ H^2(J_v,V_\psi)
                    \quad\text{is injective}.                        \tag{3}
$$

First, restriction of the continuous additive characters
$$
     \operatorname{Hom}(\Gamma,F)\longrightarrow
                          \operatorname{Hom}(\Gamma_v,F)
$$
is injective. A character vanishing there gives an additive abelian character of $K$ split at $v$. It is unramified everywhere away from $p$ since the prime-to-residue-characteristic part of local unit groups in this situation has finite $p$-part. At an inert prime this finishes by finiteness of the class group. At a split prime take a generator $\pi$ of $v$ in the class-number-one field $K$. Global reciprocity on $\pi$ forces the character at the other place to vanish on this unit, since its contribution at $v$ is zero. The unit has infinite order there, and generates an open subgroup in the one-dimensional local unit group. So inertia there also has zero image. This proves the injection.

Second, the projection of $(U_v)_p$ to the $\psi$ direction spans this direction. The restriction of the local point cocycle to the absolute local group of $B$ is this projection. Its class over $K_v$ is nonzero because the logarithm of the nontorsion point is nonzero. At split $p$ the point representation has its finite line in the chosen orientation by the CM action on the formal logarithm. At inert $p$ the nonzero logarithm has both conjugate coordinates nonzero after scalar extension. Restriction to the local group over $B$ is injective on this cohomology since $\Gamma_v$ is abelian and $\psi$ on it is nontrivial.

Here are the degree-two details. For each extension with kernel $U$ or $U_v$ and quotient $\Gamma$ or $\Gamma_v$, continuous cohomology of the quotient on $V_\psi$ is zero in all degrees by the central-element lemma. The low-degree Hochschild–Serre edge map therefore embeds the kernel of restriction in degree two to the abelian normal subgroup into
$$
    H^1(\Gamma,\operatorname{Hom}(U,V_\psi))
      \quad\text{or}\quad H^1(\Gamma_v,\operatorname{Hom}(U_v,V_\psi))
$$
respectively. We use continuous cochains throughout. For precision on the continuity issue one may use the following direct construction. A continuous two-cocycle trivial on the normal subgroup in cohomology gives an extension split there. Conjugating the splitting gives a crossed homomorphism on the quotient into the homomorphisms of the normal subgroup. Its class is zero exactly when the splitting can be made normal, in which case the extension is inflated from the quotient. Only this injective edge map is needed. All splittings and maps in this construction are continuous: use the given continuous primitive on the normal subgroup, the product topology of the cocycle extension, and compactness of the normal subgroup. After dividing by a normal splitting the quotient extension admits a continuous section, as can be seen by taking a continuous set section of the map onto the original profinite quotient and the original cocycle section. A surjection of these countably based profinite groups has such a set section by recursively lifting finite clopen partitions.

Globally, $H^2(U,V_\psi)^\Gamma=0$. Indeed the group before invariants is the space of alternating maps from the second exterior power of the rationalized $U_p$ into $V_\psi$. This computation follows by averaging away the prime-to-$p$ part and using the two-generator Koszul resolution for the free abelian pro-$p$ group. Equivalently one can take finite coefficients, where the cohomology groups here are finite, then pass to the inverse limit and invert $p$. A rational scalar $t\ne1$ in the CM image acts on that space by $t^{-1}$. Thus every global degree-two class is detected by its edge map.

In the global Hom coefficient the chosen orientation contributes a trivial line with basis the projection of the Kummer cocycle of $P$ on $U$. The other line has nontrivial ratio character and contributes zero in degree one by the same central-element argument. Restriction of this trivial line gives a nonzero invariant vector in $\operatorname{Hom}(U_v,V_\psi)$ by the second observation above. It is a direct summand as a $\Gamma_v$-representation: after the indicated coefficient extension $U_v$ rationally is a subrepresentation of a direct sum of two characters. The first observation now gives injectivity on the edge images, proving (3). Taking the two orientations and restricting from $\mathbf Q$ to $K$ proves that a class of $H^2(J,V)$ vanishing at the places over $p$ is zero.

## Descent of every unramified copy

The field $M$ contains all roots of unity by the Weil pairings. Its residue fields at the finite places are algebraically closed. Thus an unramified extension there is locally split, in the sense that the absolute decomposition group over $M$ has trivial image. Write $\mathcal H_p$ for the space of continuous $J$-equivariant homomorphisms $G_M\to V$ with this property. Then restriction induces an isomorphism
$$
       H^1(\mathbf Q,V)/\mathbf Q_p\kappa(P)
                         \ \simeq\ \mathcal H_p.                       \tag{4}
$$

Indeed a homomorphism on the right has transgression in $H^2(J,V)$. Its restrictions to all local quotients are zero by the naturality of transgression and the splitting condition. By (3) the transgression vanishes. This gives a global lift. Alternatively, to see the obstruction directly, choose a continuous set section of $G_{\mathbf Q}\to J$ as above. Apply the homomorphism on $G_M$ to the multiplication defect of the section. The resulting two-cocycle is the obstruction to extending the homomorphism to a continuous crossed homomorphism. On a decomposition subgroup one can use a local section, so the class is zero there. The kernel of global restriction is $H^1(J,V)$. Over $K$, inflation–restriction and the central-element lemma identify this group before descent with $\operatorname{Hom}_\Gamma(U,V)$. The real descent of this space is the single rational Kummer line of $P$, since an endomorphism of $V$ commuting with the full action is a scalar.

For the converse and the dimension, every class of $H^1(\mathbf Q,V)$ is locally zero away from $p$. At finite places this follows from the local Euler formula and the vanishing of invariants of $V$ and its Tate dual, since the local prime-to-residue-characteristic primary torsion on an elliptic curve is finite. The archimedean localization is zero as well. For the reciprocity argument a continuous cocycle takes values in a rescaled compact lattice, and at each good prime away from $p$ its inertia restriction vanishes even before rationalization: a tame inertia homomorphism would be a Frobenius invariant of $V(-1)$, impossible by the Weil bounds. Thus one fixed finite set suffices for global reciprocity. The symmetric local duality form on $H^1(\mathbf Q_p,V)$ from the alternating Weil pairing is nondegenerate in dimension two. The image of global localization is isotropic by reciprocity. It contains the nonzero local Kummer line of $P$, so equals that finite line. This proves that all global classes are usual rational Selmer classes, of dimension $2+r_p$, by the original rank calculation and Kummer sequence. It also proves they vanish locally on $G_M$: at $p$ subtract a scalar multiple of the class of $P$, whose cocycle already vanishes on $G_M$. This proves (4).

## The actual fields and their intersections

Every nonzero element $f$ of $\mathcal H_p$ cuts out a field over $M$ with translation group a compact, stable, nonzero subgroup of $V$. Such a subgroup is a full lattice by irreducibility, and is isomorphic to $U_p$ by the lattice assertion above. The field is Galois over $\mathbf Q$ by equivariance. Conversely any field in the test gives an element of $\mathcal H_p$ after identifying its group with $U_p$ and embedding that lattice into $V$. The same kernel for two maps yields a continuous equivariant isomorphism between the two images, hence a nonzero scalar after rationalization. This proves the stated projective parametrization. Independence of $P,Q$ ensures that the specific member (2) is present.

If $f_1,\ldots,f_b$ are linearly independent, the joint image in $V^b$ spans $V^b$. Otherwise a nonzero equivariant projection to $V$ would vanish on the span by semisimplicity of a sum of copies of a simple module, giving a scalar dependence. Thus the joint field has relative group an open stable lattice in $V^b$. Here a full stable lattice in $V^b$ is isomorphic to $(T_pE)^b$. To see this directly, the image of the integral group algebra on $T_pE$ is the full matrix algebra: modulo $p$ the two diagonal characters and the interchange give the full algebra after scalar extension, hence already over $\mathbf F_p$, and lifting follows by Nakayama. Stability under the matrix units now gives the lattice as two identical copies of a lattice in the multiplicity space.

For two different fields the size of the **finite** intersection requires an integral calculation. In fact rescale each of $f_1,f_2$ so its image is $T_pE$. The joint image can be a proper sublattice of the product, for example for two maps which coincide modulo $p$. Thus rational independence alone gives only a finite intersection. More precisely, if $\mathcal L$ is the joint image in $(T_pE)^2$, the common finite quotient is isomorphic to $(T_pE)^2/\mathcal L$ by the two-factor subgroup correspondence. It is a pair of cyclic groups of the same $p$-power order by the matrix-unit argument and surjectivity onto each factor. This distinction matters for the exact disjointness assertion below.

One can always choose a basis of the rational parameter space including the line of (2) whose fields **are** jointly linearly disjoint over $M$. Indeed take the integral lattice of maps with image in $T_pE$. In a rational basis the simultaneous Galois image is a full lattice as just proved. It is $T_pE$ tensored with a lattice in the multiplicity space by the same matrix units. Its dual multiplicity lattice is exactly the integral lattice of maps. Any basis of this dual lattice realizes the whole product. A primitive representative of the line of (2) extends to such a basis. This also proves that the compositum for a basis contains every field in the family, since maps outside the basis are rational linear combinations and vanish on the common kernel. The Galois group over $B$ is abelian for each such field: the defining map on $G_M$ extends by (4) to a cocycle which is an ordinary homomorphism over $B$, and the first translation extension $M/B$ is itself abelian. The joint kernel over $B$ gives precisely the field in question.

Finally $r_p$ is even by the signed parity comparison for this curve, giving the asserted threshold of three. Across different primes the maximal relative composita are jointly disjoint over $M$ by their pro-$p$ degrees. We therefore get one algebraic extension of the fixed $M$ with group
$$
                 \prod_{p\notin S} U_p^{\,1+r_p}
$$
for a fixed finite exceptional set $S$, without any thinning of the primes. The field (2) accounts for one direct factor at each prime. After imposing all its copies for the different primes, the residual relative group is exactly $\prod_{p\notin S} U_p^{\,r_p}$. This is a different single-field test from [the angular Weil–Châtelet comparison](../notes/2026-12-11-all-equivariant-maps-from-the-geometric-brauer-group-to-a-single-weil-chatelet-group.md): the target here is actual unramified extensions above one point's division field. Proving that infinitely many of the residual primary factors vanish remains necessary for this approach.
