# R2845 — One mixed Brandt entry on two axes with zero first terms detects the whole usual primary and has an exact density law

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-mixed-brandt-entry-on-two-axes-with-zero-first-terms-detects-the-whole-usual-primary-and-has-an-exact-density-law.md)。以下保留全部证明正文。

# One mixed Brandt entry on two axes with zero first terms detects the whole usual primary and has an exact density law

Let $A:y^2=x^3+225$ and put $D_p=\Sha(A/\mathbf Q)[p^\infty]$. At any sufficiently large $p$ of either type and any depth $a\ge1$ use the positive-density involution condition of [R2841](../notes/2026-12-13-a-class-two-frobenius-condition-kills-every-first-obstruction-and-a-single-new-prime-prescribes-all-mixed-pairings-at-full-depth.md), with allowed primes $2,3,5,p$. This is a Frobenius condition in an extension of $K(A[p^a])$ defined by class, exponent and ramification bounds alone. In particular there is no choice of Selmer classes in the condition.

For two distinct primes $q,r$ satisfying it, use any order-$p^a$ angular markings, and the **original** integral table of [R2684](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md). Write $X=\sigma_q-1$, $Y=\sigma_r-1$ and
$$
           b(q,r)=[XY]T_{\{q,r\}}\pmod {p^a}.
$$
This is the mixed sum with just two discrete logarithms in [R2916](../notes/2026-12-12-a-seven-by-seven-determinant-of-actual-two-prime-cubic-brandt-moments-tests-finiteness-of-the-whole-original-primary-at-arbitrary-tame-depth.md). Use one marked CM coefficient ring $O$, with the truncated valuation $\nu_a(0)=a$. Set
$$
        v=\tfrac12\log_p |D_p|\quad\text{if finite},\qquad
        v=\infty\quad\text{otherwise}.
$$

**Theorem.** The individual first terms are zero modulo $p^a$, so no translation of either origin can change $b(q,r)$. For **each** fixed involution prime $q$,
$$
                     \min_{r}\nu_a b(q,r)=\min(a,v).                    \tag{1}
$$
In the minimum one may additionally require $r$ to split over $K$ in the $q$ angle and the $r$ angle to split at $q$. In particular a single nonzero mixed entry for two such primes at any depth proves finiteness of the entire usual primary. At depth one a nonzero entry proves $D_p=0$. Conversely a finite primary always gives nonzero entries at every depth $a>v$ with both first terms zero.

More precisely, fix any distinct involution primes $q_1,\ldots,q_h$. Among involution primes $r$ with these extra splitting conditions for every $q_i$, the $h$ truncated valuations have the joint natural density law of
$$
                       \min(a,v+\nu_a z_i),\qquad
              z_i\ \text{independent uniform in }\mathbf Z/p^a.         \tag{2}
$$
For finite $v<a$ the minimum at a fixed row is thus attained with conditional probability $1-1/p$. There are arbitrarily large square matrices of actual untranslated mixed entries with determinant valuation exactly $hv$ whenever $a>hv$, using $h$ rows and $h$ columns. In the infinite case the matrix is zero at every depth. For this last zero assertion it suffices that **only the row prime** satisfies the involution condition, with any regular column prime of the indicated angular depth.

## Removing the first columns without dividing the finite part

Write $c=2+\operatorname{corank} D_p$ and let $w$ be half the finite reduced length, including when $D_p$ is infinite. In the [integral alternating presentation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md) choose bases at augmentation so the matrix has the form
$$
                 N_0=\operatorname{diag}(p^{e_1}J_0,\ldots,
                                  p^{e_f}J_0,0_c),\qquad \sum e_i=w
$$
with $J_0$ the standard alternating plane. The last $c$ columns are a basis of the compact kernel; after reduction to $O/p^a$ they span the marked version of $L_a$ in R2841. The identification with rational classes is by restriction and projection to the chosen CM line, using the exchange of the lines by conjugation. It applies to both splitting types after unramified extension. The rational angular deformation in R2841 scales the two variables by the same CM unit up to the chosen generator units. These changes preserve all valuations.

Compute over $(O/p^a)[X,Y]/(X^2,Y^2)$, an actual quotient since $p^a$ annihilates the linear relations. Every compact kernel column $z$ lifts on the $q$ axis by R2841. Hence there is a correction $z_X$ with
$$
                        N_X z+N_0 z_X=0\bmod p^a .
$$
Make one simultaneous congruence change using these corrections as the last columns of the linear part of the basis change. Its constant matrix is the identity, and the transpose change adds zero on the constant kernel. Thus all $X$ entries meeting the last $c$ indices are now zero. Do the same for $Y$ when $r$ satisfies the involution condition. This does not use the inverse of any finite block.

The period is a unit times the Pfaffian by R2684. Its constant and individual linear terms vanish since the constant kernel has size at least two and its linear block has been cleared. If $c\ge4$, an $XY$ term of the Pfaffian could cover the last $c$ indices only by two linear entries on four of them, one from each axis. Clearing even the $X$ axis alone prevents this. The constant and both first terms already vanish for $c\ge4$ regardless of the second axis. This proves the infinite-case assertion (the divisible corank is even). For $c=2$ the only possible contribution is the $XY$ entry on the free pair times the constant finite Pfaffian. Thus
$$
                  b(q,r)=\text{unit}\cdot p^w (N_{XY})_{s-1,s}
                                                 \pmod {p^a},            \tag{3}
$$
where $s=2f+2$. The same first-term vanishing holds on the one-letter faces by the identical argument. In particular the vanishing is independent of the unit multiplying the Pfaffian on different supports.

## Identifying the remaining entry at full precision

In the corrected bases the constant representatives of the last two columns already lift on both axes. Their images in degree two, divided formally by the monomial $XY$, are $N_{XY}z$ modulo the image of $N_0$. This is the mixed obstruction: one may compute it by taking the $Y$ connecting map of the lift over $X$ and using its zero constant term as in R2841. Changing a chosen single-axis lift changes the pairing only by a first obstruction, zero on all of $S_a$.

Projection to the last two coordinates reads precisely the image of this obstruction on the dual of the compact kernel, up to an invertible change of target bases. To verify the integral qualification, before reduction the degree-two cohomology of $N_0$ has torsion the finite-block cokernels and free quotient the last two coordinates. By compact duality its free quotient is the dual of the compact degree-one kernel. This is an isomorphism of free lattices: the dual two-term complex computes the cokernel of the transpose and restriction to the primitive kernel is onto, with kernel the torsion. The degree-two group after reduction is the reduction of that cokernel, and evaluation on the reduced compact kernel is exactly the reduction of this map. This argument uses the constant integral duality before reducing; it does not assume that all of $S_a$ is free. In particular the ideal of entries of the free-to-free mixed matrix equals the ideal of the values of the R2841 pairing on $L_a$. Both alternating matrices have size two. It follows that
$$
               \nu_a b(q,r)=\min\big(a,w+\nu_a B_{q,r}(P_1,P_2)\big)       \tag{4}
$$
for any basis of the compact kernel, for instance the two rational points forming a basis at large $p$ when $D_p$ is finite. In this case $w=v$. Arbitrary mixed prescription now gives (1).

## Counting the actual columns

Use the common finite governing extension in the proof of R2841 for the fixed rows, their lifted classes and paired primitives. To impose all the extra splitting choose the corresponding angular fields and radical fields as there. These latter conditions on the new prime are precisely splitting of its Frobenius on the indicated generators' $p^a$-radicals over the cyclotomic base, with the ratio of conjugate generators sufficient for the angular condition. Only the ratio needs to be prescribed. The combined conditions are nonempty by the involution lift in that proof.

On the permitted Frobenius elements in this finite normal group the raw mixed primitive readings on the free pair are jointly uniform. Here are the details to avoid interpreting mere existence in a Chebotarev construction as uniformity. At each such element $g$ the coefficient actions on all lifted modules are $-1$. Normalize every lifted cocycle to vanish on $g$ by the unique coboundary adjustment, including the primitives for every adjustment in the finite quotient. Choose the new inertia generator convention consistently in (2) of R2841. For any vector of desired additive changes, left multiply $g$ by the product of triple commutators of (3) there using the prescribed evaluations of the two ordinary points. These products fix the coefficient fields, have zero evaluations on the lifted cocycles, fix the entire class-two field and the radical and angle fields, and act trivially on the cyclotomic target. The normalizing adjustments are therefore unchanged. On the commutators the primitive changes by the displayed alternating expression even for the adjusted representatives, since their ordinary evaluations on the torsion kernel do not change and the inner commutator also fixes all coefficient actions. This translates the vector of readings by the specified vector, independently of $g$. Multiplication is a permutation of the permitted finite set. Thus all fibers have the same size.

Changes of the marking at $r$ multiply all the entries by a unit, and conjugation or changes of the prime above $r$ preserve their valuations. Equivalently (4) identifies the valuations with those of the intrinsic sums. Hence the count of valuations descends by Chebotarev to rational primes, giving (2). Finally pick successive distinct column primes whose prescribed vector of mixed pairings modulo $p$ is supported and nonzero at just the matching row. After extracting $p^v$ each diagonal term is a unit and all off-diagonal terms vanish modulo $p$. This proves the determinant assertion with no adjustment of the origins.

The theorem replaces a translated seven-row test by one entry on a specified Frobenius set and uses no nonzero first-order witnesses. Obtaining such an entry for infinitely many distinct study primes still requires an independent lower bound on the actual mixed sums.
