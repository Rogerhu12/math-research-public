# R2853 — Every regular first conductor tests the whole primary with one additional involution prime and the exact joint law of the two coefficients

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-regular-first-conductor-tests-the-whole-primary-with-one-additional-involution-prime-and-the-exact-joint-law-of-the-two-coefficients.md)。以下保留全部证明正文。

# Every regular first conductor tests the whole primary with one additional involution prime and the exact joint law of the two coefficients

Keep $A:y^2=x^3+225$, $C:y^2=x^3+25$, and write $v$ for half the length of the usual $\Sha(A/\mathbf Q)[p^\infty]$, with $v=\infty$ if infinite. Take any sufficiently large study prime $p$ of either CM type and any depth $a\ge1$. Allow **any** distinct good split primes $q_i$ with $p^a\mid q_i-1$ and $p\nmid\#A(\mathbf F_{q_i})\#C(\mathbf F_{q_i})$. In particular no splitting in a governing field, no local splitting of $p$ in the angular field, and no scalar Frobenius condition are imposed on the first conductors.

Use the [original bounded cubic Brandt table](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md) in order-$p^a$ quotients with any origins, $X_i=\sigma_i-1$. Put
$$
                 d_i=[X_i]T_{\{q_i\}},\qquad
                 b_i(r)=[X_iY]T_{\{q_i,r\}},
                 \qquad Y=\sigma_r-1,\qquad \ell_i=\nu_a(d_i),
$$
where $\nu_a$ is valuation in one marked coefficient ring truncated at $a$. As second conductor take an [involution prime](../notes/2026-12-13-a-class-two-frobenius-condition-kills-every-first-obstruction-and-a-single-new-prime-prescribes-all-mixed-pairings-at-full-depth.md) $r$ at depth $a$, splitting over $K$ in every $q_i$ angle, with its own angle locally trivial at all $q_i$. The choices have positive density.

**Theorem.** The vector of truncated ideal valuations
$$
                 \big(\min(\ell_i,\nu_a b_i(r))\big)_i
$$
has the joint conditional natural density law
$$
                  \boxed{\quad\big(\min(\ell_i,v+\nu_a z_i)\big)_i,\quad
                   z_i\ \text{independent uniform in }\mathbf Z/p^a .\quad}       \tag{1}
$$
Each entry is independent of any change of the two origins, even one depending on the pair. In particular, for **every** single prescribed regular $q$ at the stated depth,
$$
        \min_{r}\nu_a\big( [X]T_{\{q\}},\ [XY]T_{\{q,r\}}\big)
                                        =\min(a,v),                       \tag{2}
$$
where the valuation is that of the generated ideal. Neither coefficient needs to be divided by a measured period or length. If the first vanishes, exactly one mixed entry suffices for a nonzero witness. In particular at $a=1$ and $D_p=0$ the probability of detection is one if the first reading is a unit and $1-1/p$ otherwise, where $D_p=\Sha(A/\mathbf Q)[p^\infty]$. This includes a first conductor chosen on a short family after inspecting its first reading.

## The exact precision to which the mixed coefficient is intrinsic

Use [the alternating matrix](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md) over the product, computed over the square-zero variables separately modulo $p^a$. For the $r$ variable the whole linear matrix can be cleared by congruence, by the lower-depth argument of [R2849](../notes/2026-12-13-all-elementary-lengths-from-squarefree-mixed-moments-with-every-single-axis-obstruction-zero.md). This is valid in a product containing an arbitrary old regular letter, since the coefficient on one axis is obtained by augmentation of the others and the extra local complexes are acyclic. In particular the first reading on $r$ alone vanishes. Translation of a pair therefore changes the mixed reading only by a multiple of $d_i$ by the unit deletion law. If the free block has size at least four, the mixed term is zero already by [R2845](../notes/2026-12-13-one-mixed-brandt-entry-on-two-axes-with-zero-first-terms-detects-the-whole-usual-primary-and-has-an-exact-density-law.md) and the single terms vanish as well. Assume henceforth that the free block has size two and $v$ is finite.

Fix one $q_i$ temporarily, writing $X,\ell$ without subscripts. In the augmentation basis the product of the finite alternating planes has valuation $v$. Let $d$ and $m$ now denote the free-pair entries of the $X$ and $XY$ matrix coefficients after the $Y$ matrix has been cleared. Then
$$
         \ell=\min(a,v+\nu_a d),\qquad
      \min(\ell,\nu_a b_i(r))=\min(\ell,v+\nu_a m).                        \tag{3}
$$
Indeed the $X$ reading on the product equals the old one times a unit, and in the mixed Pfaffian there is no contribution involving separate $X$ and $Y$ entries. The unit multiplier of the Pfaffian can change the mixed term by a multiple of the linear one. This proves (3), including $\ell=a$.

If $\ell\le v$ there is nothing to prescribe. For $\ell>v$ put
$$
                        s=a-\ell+v,\qquad v\le s<a.
$$
Make the coefficient substitution $X\mapsto p^s X$ **before** taking the mixed connecting map. Now the entire $X$ matrix can be cleared modulo $p^a$. On the free pair this is because $p^s d=0$. On every entry incident with a finite plane the exponent of that plane is at most $v\le s$, so the congruence equations of R2849 can be solved. Use a change with only $X$ in its nonconstant part. As the $Y$ matrix was zero, the resulting free mixed entry is exactly $p^s m$. In particular the two compact basis classes have finite lifts on the scaled $X$ axis. In the paired description of the mixed obstruction on these classes its value has the same ideal as $p^s m$, by integral compact duality on the free quotient as in R2845. This scaled quantity retains exactly $a-s=\ell-v$ digits of $m$, all those used by (3). Scaling both input classes instead could lose some of these digits.

## The moving prime still gives all the required digits

We verify the Frobenius prescription with the scaled old variable, including the local condition at $p$. Work over $R=\mathbf Z/p^a$ in the rational convention of R2841. On the $i$th old module the action is
$$
       \left(1+X p^{s_i}\lambda_{q_i}(g)J\right)\rho(g),
                     \qquad s_i=a-\ell_i+v,\quad J=[\sqrt{-3}],
$$
using only the rows with $\ell_i>v$. The first-order comparison on a CM line is a unit change of parameter. By the preceding argument the first connection vanishes, also in the rational description by restriction to $K$ and the two conjugate CM projections. Thus the two rational points giving the compact basis admit finite lifts on each of these actual modules.

The $q_i$ angular character can be unramified but nontrivial at the study place. The pairing $e(J\,\cdot,\cdot)$ on the deformed module still annihilates the two finite local conditions there. To see this over $K$ start with the integral regular angular representation. Its conjugate CM components have exactly annihilating finite conditions by the local unramified calculation in the alternating presentation. The local full and finite degree-one modules are free and the finite ones are direct summands, with no residual invariants in degrees zero or dual zero. Thus after the map to the scaled dual numbers the ordinary tensor images are the finite conditions and still annihilate. The endomorphism $J$ preserves these conditions on restriction to $K$. At the old $q_i$ the local complexes vanish by regularity, and the remaining places are as in R2841. The new $r$ character is locally trivial at the study and old places by the involution and splitting conditions. Hence for finite lifts $\widetilde x_i,\widetilde y_i$ of the two ordinary classes $x,y$ the paired primitive used in (2) of R2841 exists with ramification allowed at $q_i$. Its linear coefficient at the new Frobenius gives the mixed obstruction. The proof uses no scalar condition on the old prime.

Use the common finite extension containing all the lifted cocycles, their paired primitives and the stated splitting tests as in R2845. Let $\gamma_i$ over the torsion field have value one in the $i$th old angle and zero in the others, possible by distinct ramification. For $u,w$ fixing torsion and old angles the inner commutator has evaluations
$$
            \widetilde x_j([\gamma_i,u])
                   ={\bf 1}_{i=j} Xp^{s_i}J x(u)
$$
and likewise for $y$. Thus $[[\gamma_i,u],w]$ shifts the mixed reading only on the chosen row and by any element of $p^{s_i}R$ there. Indeed the two ordinary point evaluations over the common kernel are independently surjective, and $e(J^2\,\cdot,\cdot)$ is perfect. The triple commutator preserves the class-two condition and both splitting restrictions. It leaves every lifted evaluation unchanged at the new Frobenius. The normalization by coboundaries and the finite permutation argument of R2845 therefore give uniform translations by $\prod_i p^{s_i}R$.

Every mixed reading in these coordinates is already in $p^{s_i}R$ by the scaled matrix calculation. Thus there is just one possible coset, so the joint readings are uniform in this product, in the common inertia convention. Taking valuations removes the orientation units. Dividing the precision by the scaling in (3) gives exactly (1). Chebotarev applies to the resulting conjugacy-invariant valuation tests and gives (2).

The first conductor can in particular vary with the study prime without any lower bound on its size other than the elementary angular divisibility and regularity conditions. The missing global input is still a proof that the indicated pair of original sums is nonzero at some depth for infinitely many different study primes.
