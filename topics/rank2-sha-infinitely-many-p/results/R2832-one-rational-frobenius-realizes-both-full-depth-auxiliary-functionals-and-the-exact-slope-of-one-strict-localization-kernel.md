# R2832 — One rational Frobenius realizes both full-depth auxiliary functionals and the exact slope of one strict localization kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-rational-frobenius-realizes-both-full-depth-auxiliary-functionals-and-the-exact-slope-of-one-strict-localization-kernel.md)。以下保留全部证明正文。

# One rational Frobenius realizes both full-depth auxiliary functionals and the exact slope of one strict localization kernel

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $D_p=\Sha(A/\mathbf Q)[p^\infty]$. Put
$$
 c=2+\operatorname{corank}_{\mathbf Z_p}D_p,\quad
 d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)
$$
and let $m_e$ count the occurrences of the finite positive elementary exponent $e$ in $D_p/(D_p)_{\rm div}$. Fix any sufficiently large $p$, a depth $a\ge1$, and a split conductor $s$ chosen by the [refined flag construction](../notes/2026-12-12-two-actual-heegner-point-quotients-and-the-exact-asymptotic-index-of-their-equivariant-images-in-the-finite-auxiliary-group.md). Let $L/K$ be its degree-$p^a$ cyclic angular coordinate, $k$ the reflection field and
$$
            H=\ker(N:\operatorname{Res}_{k/\mathbf Q}A\to A),\quad
            B_a=\Sha(H/\mathbf Q)[p^\infty],\qquad C_a=B_a^\vee .
$$
Here $B_a$ is finite of type $(\mathbf Z/p^a)^d$, $H(\mathbf Q)=0$, and the finite Kummer group $\operatorname{Sel}_{p^a}(H/\mathbf Q)$ identifies canonically with $B_a$.

Let $M=K(A[p^a])L$. At an auxiliary rational prime $r$ split completely in $M$ and away from the bad and defining primes, choose a place and mark one of the $p^a$ embeddings of $k$. Every finite Selmer class above is unramified there. Project its value on arithmetic Frobenius to the marked copy of $A[p^a]$ in the geometric product of restriction-of-scalars coordinates. With a fixed basis of $A[p^a]$, this gives an ordered pair of genuine functionals in $C_a$ (use $u\bmod p^a\mapsto u/p^a\bmod\mathbf Z$ for the dual character).

**Full realization.** As the marked splitting Frobenius varies, these ordered pairs run over **all of $C_a^2$**, uniformly, at the full stated precision. Under the same splitting condition the index in $C_a$ of the real rotation span of this pair is exactly
$$
 \#K(r),\qquad K(r)=\ker\bigl(\operatorname{Sel}_{p^a}(H/\mathbf Q)
                 \longrightarrow H^1(\mathbf Q_r,H[p^a])\bigr).          \tag{1}
$$
Thus the strict condition tests the true *finite Kummer lift* of each auxiliary class. In ordinary Weil–Châtelet cohomology every locally soluble class already has zero localization.

There is a constant $B_p$ depending only on the original elementary lengths and $d$ such that
$$
 a\,\operatorname{corank}D_p
 \ \le\ \min_{r\ {\rm split\ in}\ M}\log_p\#K(r)
 \ \le\ a\,\operatorname{corank}D_p+B_p .                               \tag{2}
$$
The upper bound occurs with conditional density at least
$$
  \delta_p=\big((1-p^{-1})(1-p^{-2})\big)^{1+(d-c)/2}.                 \tag{3}
$$
The bound is uniform in the depth and in all the refined flag conductors. Along a density-one set of study primes it is at least $\exp(-1/4-o(1))$; for every sufficiently large ordinary study prime it is at least $\exp(-1/8-o(1))$. For any prescribed finite collection of study primes and depths one may take the **same** conductor $s$ and the **same** probe $r$. The ordered two-coordinate distributions at the different $p$ are independent conditional on complete splitting in their joint field. Consequently bounded strict-kernel size at unbounded depths for a fixed $p$ is equivalent to finiteness of the entire original usual primary, without discarding its finite reduced part.

## The old residual socle in the true Kummer lift

Write $S=\operatorname{Res}_{k/\mathbf Q}A$, $H'=S/A$ for the diagonal quotient, and $q:H\to H'$ for the natural isogeny. The chosen first tangent is nonsingular on the entire residual Selmer group. Every primitive intermediate factor has rank zero and finite full usual group, and $A(L)=A(K)$, $A(k)=A(\mathbf Q)$ as actual point groups, by [the tame stability argument](../notes/2026-12-12-a-point-stable-mixed-cm-tower-with-a-prescribed-coordinate-at-every-sufficiently-large-degree-prime.md). Also $H^1(\mathbf Q,A)\to H^1(k,A)$ is injective: over $K$ the restriction kernel is a homomorphism from the angular group to the constant points with torsion of exponent dividing six, hence zero; descend by the coprime quadratic and odd degrees. It follows that $H(\mathbf Q)=A(\mathbf Q)[p^a]=0$ and $H'(\mathbf Q)=0$. The kernel of $q$ is the geometric diagonal $A[p^a]$. Therefore the composite
$$
       H^1(\mathbf Q,A[p])\longrightarrow H^1(\mathbf Q,A[p^a])
                             \longrightarrow H^1(\mathbf Q,H)
$$
is injective, by the absence of rational $p$-power torsion and of $H'(\mathbf Q)$. The first arrow uses inclusion, not multiplication down the torsion tower.

Each ordinary $p$-Selmer class maps into $B_a[p]$. For a local $p$-Kummer point $P$ its diagonal cocycle in $H$ is the norm boundary of $p^{a-1}P$: a division $pR=P$ gives the diagonal norm lift with norm $p^{a-1}P$. Its boundary is zero because the norm is surjective locally. Indeed the extension is split over $K$ at the designated old places, is unramified at the remaining good places away from $s$, and at $s$ the good reduction has no $p$-torsion by Frobenius $-1$. The degree-one factors in the reflection algebra at a split-over-$K$ old place, or quadratic descent on the $p$-primary quotient, give the same assertion over $\mathbf Q$. Thus the injection identifies
$$
                      \operatorname{Sel}_p(A/\mathbf Q)\simeq B_a[p],      \tag{4}
$$
by equality of their dimensions $d$, using [the full integral norm-kernel calculation](../notes/2026-12-12-integral-slope-summands-for-the-true-rotation-on-full-tame-selmer-groups-and-finite-norm-kernel-groups.md). Moreover the unique finite Kummer lift in $H[p^a]$ of the right side of (4) is represented by the diagonal image of the actual original $A[p]$ cocycle. The uniqueness follows from $H(\mathbf Q)/p^a=0$.

## Surjectivity at every digit with a single Frobenius

Over $M$ the module $H[p^a]$ is constant. In angular coordinates it consists of the tuples in $A[p^a]^{p^a}$ of sum zero. For $x\in B_a$ let $\widetilde x$ be its unique Kummer lift. Restricting a cocycle for this lift to $G_M$ gives a homomorphism independent of the representative. Fix the marked first coordinate $\operatorname{pr}_0$. Then
$$
 \Psi:G_M\longrightarrow\operatorname{Hom}(B_a,A[p^a]),
                 \qquad g\longmapsto \big(x\mapsto
                          \operatorname{pr}_0\widetilde x(g)\big)          \tag{5}
$$
is a homomorphism to a group isomorphic to $C_a^2$. On its residual socle $B_a[p]$, (4) identifies (5) with simultaneous evaluation of the original residual Selmer classes on $g$ in the two coordinates of $A[p]$.

These residual evaluations over $M$ have image the entire $\operatorname{Hom}_{\mathbf F_p}(\operatorname{Sel}_p(A/\mathbf Q),A[p])$. Over $L_0=K(A[p])$ this is the joint Kummer evaluation in [the single-prime governing construction](../notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md), also at ordinary primes by [the ordinary coefficient argument](../notes/2026-12-10-the-ordinary-coefficient-primes-and-the-simultaneous-horizontal-readings.md). Explicitly the residual rational representation is absolutely irreducible, its splitting group has order prime to $p$, and a proper joint evaluation submodule in the multiple of this representation would give a linear relation among the restricted original basis classes. Passing to $M$ preserves the full image. In fact $M/K$ is abelian, including its $p$-power CM division field. A lift of the residual scalar $-1$ therefore centralizes $\operatorname{Gal}(M/L_0)$, while it acts by minus one on the evaluation extension over $L_0$. Their intersection quotient is zero.

Because $B_a$ is homocyclic of exponent $p^a$, restriction of $\operatorname{Hom}(B_a,A[p^a])$ to $B_a[p]$ is surjective onto the full residual Hom and has kernel precisely $p\operatorname{Hom}(B_a,A[p^a])$. The image of (5) is a subgroup surjecting onto this reduction. Thus it is the whole group by Nakayama, giving the simultaneous two-coordinate lifting with no precision loss. Take a finite Galois field over $\mathbf Q$ splitting all these Kummer cocycles and the angular markings. Conditional on splitting in $M$, Chebotarev gives uniform distribution on the group above $M$ for degree-one primes with marked places; pushing through the surjective homomorphism gives the stated uniform pairs. Assertions involving just the strict kernel and the index below do not depend on the choice of a marked place.

For distinct study primes in a given finite list, take a common refined flag conductor by the simultaneous Bockstein construction. In proving this last assertion one prescribes the refined alternating forms on the rational grades as in the cited refined flag proof, which are allowable individual inputs to that simultaneous construction. Replace $M$ by the compositum of all the $M_p$. It is still abelian over $K$, so the scalar argument preserves every residual evaluation and Nakayama again gives the full images. Over this common field the finite extensions recording all the Kummer coordinates for each separate characteristic have $p$-power groups, since all coefficient modules are constant and the restricted cocycles are homomorphisms. These extensions are jointly disjoint by their relatively prime degrees. This gives independent uniform pairs and simultaneous positive density for any finite set of conditions on them.

## Rotation and strict localization

At the chosen good $r$ splitting in $M$, the finite Kummer image is unramified. Its value on Frobenius in $H[p^a]$ detects the local class because the full torsion is trivial as a local Galois module. Write $y_1,y_2$ for the two projected coordinate functionals in $C_a$. Their real rotation span has as annihilator the classes whose Frobenius value is zero at every angular coordinate. Indeed using
$$
          z=J(\sigma-1)/(\sigma+1),\qquad
          \sigma=(J+z)/(J-z),\qquad J=\sqrt{-3},
$$
the $p$-integral real rotation ring extended by the CM scalar algebra is the full angular group algebra. In particular each angular coordinate projection is a combination of the marked projection composed with powers of $z$, allowing CM scalars on the resulting $A[p^a]$; the latter simply act on its two rational coordinates by two-by-two matrices. Conversely the evaluations of powers of $z$ are combinations of the angular coordinate values. On the dual replace the acting endomorphism by precomposition, which gives the same generated real rotation ring. All coordinates vanish exactly when the tuple is zero. With the perfect evaluation pairing on $C_a\times B_a$ this proves (1).

## A uniform positive proportion with the optimal growth slope

Use the integral real decomposition of the rotation: $C_a=W/p^aW$, with zero block of rank $c$ and summands $W_e$ of rank $m_e$ on which $z=p^e V_e$, $V_e$ invertible. The real formal lift may be chosen as in the slope calculation. On each finite $e$, the reduced characteristic polynomial of $V_e$ has at most multiplicity two at each geometric root. For clarity this conclusion descends even without choosing a real alternating formal lift: the lowest-weight determinant after $z=p^e T$ uses the exact-length constant linking form and its prescribed residual paired tangent. After unramified scalar extension the calculation is the square of the separable half-polynomial from the refined flag proof, up to scaling the variable by a nonzero unit and a power of $T$ from larger slopes. These operations preserve the asserted multiplicity on the nonzero roots. Terms above the linear tangent in the matrix cannot affect this initial form for positive $e$. This is the same calculation over the rational residue field after faithfully flat extension.

For two uniformly chosen vectors of $C_a$, their reductions on the zero block are independent with probability $(1-p^{-c})(1-p^{1-c})$. On $W_e/pW_e$ decompose the $\mathbf F_p[V_e]$-module by the distinct irreducible residual factors $\pi$. Over $\mathbf F_p[T]/\pi$ its top has dimension at most two, since the geometric characteristic multiplicity is at most two. Two random vectors generate that component with probability at least
$$
        (1-p^{-\deg\pi})(1-p^{-2\deg\pi}) .
$$
The probabilities for distinct components and slopes multiply. The refined residual polynomial is a square of a separable polynomial, so the number of its distinct factors on this slope is at most $m_e/2$. This gives (3) using $c\ge2$. Even a nonsemisimple residual matrix would give the stated lower bound, by applying Nakayama to its top over each primary factor.

For such a pair, on each finite summand its projections generate $W_e$ over $\mathbf Z_p[V_e]$ after any lifts, by integral Nakayama. The zero projections span a saturated plane. A fixed power of $p$ pays for combining the summands under the smaller integral ring $\mathbf Z_p[z]$, uniformly in the conductors and depths. Indeed $V_e^i=p^{-ei}z^i$ for $i<m_e$, and these powers suffice by Cayley–Hamilton. To isolate each component multiply by $z$ and the characteristic factors of the other nonzero slopes; the valuation on every embedding of the selected slope is $e+\sum_{f\ne e}m_f\min(e,f)$, whereas their product alone at zero has valuation $\sum_f f m_f$. Equivalently, by the adjugate, a multiplication matrix with determinant of that bounded valuation has an image containing a fixed power of $p$ times the projected lattice. All these bounds depend only on the listed elementary lengths and ranks. Consequently the rotation span of the pair has index of length at most $a(c-2)+B_p$, and at least $a(c-2)$ because its zero projection has only two generators. Equations (1) and (5) prove (2) with the claimed positive conditional proportion at every depth. In terms of the two genuine Heegner point quotients, the two resulting maps after CM scalar extension send the exchanged point generators to the two coordinates of this same local Frobenius.

Finally $\log((1-p^{-1})(1-p^{-2}))=-1/p+O(p^{-2})$. The [density-one original residual bound](../notes/2026-12-12-a-density-one-half-bound-with-a-square-root-gap-or-an-integral-sparse-excess-for-the-original-selmer-dimension.md) gives $d\le(1/2+o(1))p$ on a density-one set, and the [ordinary bound](../notes/2026-12-12-a-uniform-half-length-bound-for-every-rational-character-block-in-the-ordinary-cm-division-class-group.md) gives $d\le(1/4+o(1))p$ for all sufficiently large ordinary primes. Substitution in (3) proves the two asymptotic proportions. They are relative to the specified complete-splitting field, whose degree can grow with $p,a$. A bound on the absolute size of this *one-place* strict kernel, independent of $a$ for infinitely many different $p$, would force the original divisible corank to vanish there.
