# R2421 — An integral alternating presentation of the actual angular Selmer complex over every regular group ring

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md)。以下保留全部证明正文。

# An integral alternating presentation of the actual angular Selmer complex over every regular group ring

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $r$ be sufficiently large. Write $O=\mathcal O_{K,\mathfrak r}$ completed at a place over $r$, $T$ for the corresponding rank-one CM Tate module, and $G$ for any abelian $r$-group quotient of a squarefree regular ring class extension. At a regular good split prime $v$ one has $6r\mid v-1$ and $r\nmid\#E(\mathbf F_v)$. Put $R=O[G]$ and let $C_G$ be the compact usual Selmer complex of $T$ with the regular twist over $K$ in the [marked determinant calculation](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md). Use cohomological degrees one and two and one consistent Artin orientation. Let $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$, $c$ the corank of the discrete usual Selmer group over $\mathbf Q$, and $t$ the length of its finite quotient.

**Theorem.** There is a minimal representative
$$
               C_G\simeq [R^s\xrightarrow{N}R^s],
                   \qquad N^t=-N.                                \tag{1}
$$
Here superscript $t$ denotes ordinary transpose, with **no** group involution. In particular its determinant is $\operatorname{Pf}(N)^2$. The augmentation can be put by integral congruence into two-by-two nonzero alternating blocks and a zero block of size $c$. The product of the nonzero upper entries has valuation $t/2$. Over a coefficient extension splitting the local unramified marking, the actual angular CM element with omitted conductor factors has the form
$$
                         Z=u\operatorname{Pf}(N)^2,\quad u\text{ a unit}. \tag{2}
$$
Moreover $N$ can be obtained by projection of such a presentation with an additional regular cyclic factor of arbitrarily high prescribed order. The additional prime can be chosen so that its linear term on the residual complex is invertible.

## A transpose equivalence

We give details about duality and its reduction since equality of characteristic-zero characters would not supply (1). In the ring $R$ twist $T$ by the tautological character of the angular quotient. Write $\mathcal T$ for the resulting free rank-one module. The CM Weil pairing identifies $\mathcal T^{\vee_R}(1)$ with the pullback of $\mathcal T$ by complex conjugation on $G_K$, **linearly over $R$**. Indeed on the scalar line the conjugate CM character is the cyclotomic character divided by the original one, and on the group factor conjugation inverts the angular character. For split coefficients the dual CM component is the opposite line, transported back by conjugation. For inert coefficients one can verify the assertion after unramified scalar extension splitting the two embeddings; the pairing is given over $O$ by the CM-valued trace-dual Weil pairing. Concretely its scalar character identity is $\psi(g)\psi(c_0 g c_0^{-1})=\chi_{\rm cyc}(g)$ for complex conjugation $c_0$. The product pairing of generators is a perfect $O$-valued pairing up to a fixed unit. Conjugation transports the finite conditions at exchanged places.

Consequently compact Poitou–Tate duality gives an equivalence
$$
                  C_G\ \simeq\ {\rm RHom}_R(C_G,R)[-3] .           \tag{3}
$$
Here are the integral details of its application. Use the global compact-support triangle for the allowed set of places, the local Tate pairings and their compatibility with global localization, as in Nekovář, *Selmer complexes*, §§5.4, 6.3 (in particular Proposition 6.3.3), or finite Poitou–Tate followed by the compact limit. The trace functional on $R$ taking the coefficient of the identity, followed by the unramified trace on $O$, gives a perfect scalar pairing by multiplication. Thus the $R$-linear evaluation pairing and its dualizing functor are the scalar duality ones by adjunction, without a division by $|G|$. At the added primes and the fixed bad places the residual local complexes vanish, hence the integral ones vanish. At $r$ there are no residual local invariants for the module or its dual. The local complexes are concentrated in degree one with free local modules, and the finite and singular lattices are free direct summands (allowing a zero summand at a split component). This follows from the formal logarithm and trace-dual normal basis calculation of [the unramified local row](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md). They are exact annihilators on opposite sides by the local Kummer pairing. This remains true over the entire group ring: twisting one input by each group element recovers every coefficient from the identity coefficient. In the global duality triangle replacing the local complexes by the finite subcomplexes therefore exchanges them with the duals of the complementary quotients. Equivalently dualize the fiber of the global map to the singular local quotients and apply the compact-support triangle. This gives (3) with the usual global duality identification on the residual second group. All maps use coefficient evaluation, cup products and local invariants, hence commute with reduction to the residue field. In particular the trace-functional description is used to prove perfectness, not to project a norm element to the residue field.

The complexes are perfect, with no terms needed outside degrees one and two, by the same residual global invariant vanishing and cofinal coefficient calculation as for the square compact determinant. The residual degree-one group is the original rational $S=\operatorname{Sel}_r(E/\mathbf Q)$ extended to the residue field: over $K$ restriction and $J=[\sqrt{-3}]$ give the positive and negative parts, and projection to the chosen CM line identifies the positive copy with that component after extending scalars. More explicitly after splitting the two line characters the two components are exchanged by $c_0$, so the positive space projects isomorphically to either. This identification and the one in degree two descend to the chosen residue field by the scalar CM action. Thus a minimal free representative has two terms of rank $s$. In such a representative $[R^s\xrightarrow{M}R^s]$, (3) has invertible components, since a quasi-isomorphism of bounded minimal free complexes is an isomorphism modulo the maximal ideal and $R$ is local. Write the components with the dual differential sign absorbed as
$$
                         F_2 M=M^t F_1 .                           \tag{4}
$$

## The tangent of the duality map

First suppose there is a separately marked cyclic coordinate with invertible residual first obstruction $D$ on $S$. Reduce all other coordinates by augmentation, reduce $r$ to zero and write the chosen generator as $1+\epsilon$ with $\epsilon^2=0$. The resulting matrix is $\epsilon M_1$. Under the residual duality of (3) the bilinear matrix
$$
                              \bar F_2 M_1
$$
is alternating and invertible. We explain the identification. The connecting class is the defect of a lift of a residual Selmer cocycle through the two-step module. Its pairing with the conjugate residual dual class is exactly the sum of local pairings of the differences between the global bottom lift and allowed local bottom lifts. This follows by the mapping-cone definition of the connecting morphism: the global lift has zero differential, and the local differences represent its image in the singular quotients. The cone duality pairs those quotients by local Tate duality. This is the cochain formula in [the first obstruction calculation](../notes/2026-12-12-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md).

For the comparison of the two-step scalar conventions extend the residue field to split $J$, with eigenvalues $j,-j$. Write $x_+,x_-$ for the two projections over $K$ of a rational class $x$. In the rational two-step formula $dy=-u\cup Jx$, the two bottom defects are $j$ times the defect for $u\cup x_+$ and $-j$ times that for $u\cup x_-$, with the same overall sign. The chosen finite lifts can be taken by projecting Kummer classes from the permutation module: local norms are onto and the finite conditions commute with this quotient by the local calculation above. Conjugation exchanges the two projections and negates $u$. Thus the two sums pairing the *unscaled* defects with the opposite projections of the test class are negatives of one another. The Weil pairing has zero same-line terms. The sum over $K$ with $J$ inserted therefore equals $2j$ times the single-component pairing, up to the unit choice of generator of the pairing. Restriction of the rational sum to $K$ multiplies it by two. This proves that the form in (4) to first order is a nonzero scalar multiple of $D$, including for inert $r$ by scalar extension. Its alternation was proved in [the simultaneous local calculation](../notes/2026-12-12-the-genuine-initial-toric-polynomial-is-the-selmer-obstruction-determinant-on-all-deep-split-supports.md). No integral symmetry sign for a chosen chain representative is presumed.

## Alternating the matrix without changing the complex

Form
$$
                N=F_2 M-M^t F_2^t=(F_2-F_1^t)M.
$$
The last equality is the transpose of (4). The tangent just computed gives
$$
                (\bar F_2-\bar F_1^t)M_1=2\bar F_2 M_1 .
$$
The right side is invertible, hence $F_2-F_1^t$ is an invertible row change over $R$. This proves (1) when the extra coordinate is present.

For general $G$ append a fresh regular prime with a cyclic angular coordinate of the requested depth, splitting the study places and with invertible first obstruction. Such primes exist by [the joint prescription](../notes/2026-12-12-all-tame-depths-on-one-optimal-prime-and-a-canonical-free-summand-measuring-the-original-selmer-corank.md) and the governing cochain construction, with the old primes excluded. The extension is disjoint by its ramification. Apply the argument upstairs and augment that one coordinate. Derived projection gives the original compact complex: local unramified lattices base-change by the trace calculation, the added place is acyclic on both sides, and the global regular coefficient complex projects by derived coefficient change. Minimality persists as all entries remain in the maximal ideal. This proves (1) in general. Over $O$ the ordinary alternating elementary-divisor algorithm gives the stated blocks. The zero count $c$ and total torsion length $t$ are those of the augmented compact determinant by usual duality, so each paired block contributes twice the valuation of its upper entry.

Finally the marked integral cofactor formula gives $Z$ as the determinant times an integral multiplier. This multiplier is a unit by adjoining a disjoint successful coordinate as in the unramified local row calculation; omitted Euler factors at the other regular primes have unit augmentation. Equivalently specialize on that one successful order-$r$ direction, where the true two inverse marked values have joint valuation $2s$ by the toric square identity and the determinant already has valuation $s$ on each direction. The latter follows by the invertible residual linear block, with all constant entries divisible by $r$. Projection removes the added Euler factors by units. This argument is unchanged for a finite regular support, since at this specialization all but the single successful conductor are removed by unit Euler factors. The invertible row changes affect only the unit. It proves (2).
