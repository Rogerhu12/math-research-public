# R1691 — Split tame traces read the original inert scalar

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-split-tame-heegner-trace-reads-the-original-inert-scalar-at-every-precision.md)。以下保留全部证明正文。

# The split tame Heegner trace reads the original inert scalar at every precision

Take the fixed $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $K=\mathbf Q(\sqrt{-3})$ and the same Heegner parametrization and compatible markings as in [the original primary-length calculation](../notes/2026-12-10-all-original-primary-lengths-from-the-actual-heegner-derivatives-in-arbitrary-residual-dimension.md). Write $m=p^a$, $R=\mathbf Z/m$, $S_a=\operatorname{Sel}_m(E/\mathbf Q)$ and let $M\subset S_a$ be the rational point plane with a fixed integral basis. The negative generator is $T_-$. Denote by $\gamma_p$ the scalar for inert auxiliary primes from [the original alternating formula](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md) applied to this parametrization. Write $\mathcal J$ for the alternating identification of $M^\vee$ with $M$ in the chosen basis.

Let $q$ be a split auxiliary prime of [the ordinary obstruction calculation](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md). Thus $q$ splits in both fields, acts as $-1$ on $E[m]$, and its degree-$m$ cyclic field $D/F$ splits at $p$ and the fixed bad places. Write $\sigma$ for its generator, $z=\sigma-1$ and $l_q:S_a\to R$ for the second-lift functional against $T_-$. Let $R_q$ be the complete conductor-$q$ trace on $D$. Its norm is zero in the completed group, by the conductor-one normalization. Let $\kappa_q=\partial_z R_q$ for the full norm kernel.

Then, as actual subgroups in ordinary Selmer,
$$
          \boxed{\qquad R\kappa_q
                  = \gamma_p\,R\,\mathcal J(l_q|_M)\ \subseteq M .\qquad}       \tag{1}
$$
In particular every such point derivative is rational modulo $m$. With a primitive restriction of $l_q$ to $M$ the exact order is $p^{a-\min(a,v_p\gamma_p)}$. The primes realizing such a restriction exist at every depth. A single nonzero derivative in this split family proves finiteness of the entire original usual primary at $p$. Formula (1) specifies the line including its integral content and does not require identifying the orientation units at different conductors.

## The mixed trace and the cohomology lift

Fix an auxiliary prime $\ell$ inert in both quadratic fields and deep to $a$, with primitive negative point reduction. Its degree-$m$ field is denoted by $D_\ell/F$, with generator $\tau$. The fields are disjoint by ramification, and $\ell$ splits over $F$ in $D$ by principality of its rational ideal. Let $U$ be the complete two-conductor trace to $DD_\ell$. The norm identities are
$$
      N_\tau U=0,\qquad
      N_\sigma U=(a_q-\Phi-\Phi^{-1})R_\ell,                        \tag{2}
$$
where $\Phi$ denotes the Artin action of one prime of $F$ over $q$ on $D_\ell$. Indeed at $q$ the two horizontal neighbors are the translates by the two conjugate ideals and the other $q-1$ neighbors are the conductor orbit. At $\ell$ there are only conductor neighbors and $a_\ell=0$. This is the usual Hecke count away from the marking level, before taking the full compatible traces. The horizontal ideals are inverse in the ring class group. The identity continues to hold with compatible translates, which act trivially on the descended derivatives. At the split direction $a_q-2\equiv -4\bmod m$ is a unit by the Frobenius assumption.

Set $D_g=\sum_{j=0}^{m-1}j g^j$. The Kummer of $D_\tau U$ modulo $m$ over the product field descends uniquely to $C\in H^1(D,E[m])$ since $(\tau-1)D_\tau U=mU$ and the product field has no residual torsion. This class is finite away from $\ell$. At unramified good places away from $p$ this follows by inertia, at $p$ one may require $D_\ell$ to split, and fixed bad places have zero local cohomology for large $p$ since $D$ splits there. We use just inert primes with this extra splitting below. By (2) and injectivity after restriction,
$$
                   N_\sigma C=(a_q-2)\operatorname{res}_D\kappa_\ell .
$$
Indeed $D_\tau R_\ell$ has invariant ordinary Kummer over $D_\ell$ and gives the original one-prime class $\kappa_\ell$. Consequently
$$
                    z(-D_\sigma C)=N_\sigma C,\qquad
                    z^2(-D_\sigma C)=0.                              \tag{3}
$$
Here $U$ need not lie in the norm kernel for $\sigma$. The computation uses $m=0$ on cohomology with these coefficients.

By the induced-module argument of [the two-rotation intersection](../notes/2026-12-10-the-original-usual-primary-at-every-precision-as-an-intersection-of-two-rotated-field-selmer-groups.md), (3) defines a global second-level lift for $(a_q-2)\kappa_\ell$ in the trace kernel at $q$. The lift satisfies the finite condition except possibly at $\ell$. The same cyclic Kummer calculation identifies $\kappa_q$ over $D$ with the ordinary Kummer of $D_\sigma R_q$. It is positive by inversion of the first derivative and the negative sign of the centered orbit, and is ordinary by the acyclic split calculation.

## The single local defect

At $\ell$ use the split coordinates for $D/F$. With $g_\ell=(\ell+1)/m$, conductor specialization gives
$$
                \operatorname{red}_\ell U
                =g_\ell\operatorname{Fr}_\ell\operatorname{red}_\ell R_q
$$
on the old translates, up to an invertible common marking. There is no restriction that $p\parallel\ell+1$. The $p$-primary reduction group has exponent the $p$-part of $\ell+1$, so $\operatorname{red}_\ell D_\tau U$ has zero $p$-part by the factor $\binom m2 g_\ell$. The correcting cocycle for descent of its $m$-Kummer has value $U$ at $\tau$. A local division can be taken upstairs and inertia fixes its reduction. Hence the singular value of $C$ is $-\operatorname{red}_\ell U$ on the $p$-part. The singular value after applying $-D_\sigma$ is therefore, up to orientation,
$$
          g_\ell\operatorname{Fr}_\ell\operatorname{red}_\ell
                                          (D_\sigma R_q).             \tag{4}
$$
The marked specialization commutes with old translates. One may equivalently use the inverse generator in the comparison under reflection, since $D_{\sigma^{-1}}=-D_\sigma$ modulo the norm and $m$.

The value lies in the bottom diagonal of the lift since its projection is unramified by (3). In that coordinate its order is exactly the order of $L_\ell(\kappa_q)$ for the positive finite localization row $L_\ell$. Indeed the finite Kummer Frobenius on an $m$-division of $D_\sigma R_q$ gives $-g_\ell$ times its reduction by squared Frobenius $[-\ell]$. The extra rational Frobenius in (4) is invertible. The inertia value is on the positive elliptic vector line, which pairs perfectly with the negative finite line under the local cup invariant. The primitive $T_-$ therefore detects its entire order. Subtracting a finite local lift does not change the inertia value at this split good place.

The obstruction for the lift (3) against $T_-$ consequently gives an equality of ideals
$$
          R L_\ell(\kappa_q)
              = R(a_q-2) l_q(\kappa_\ell)
              = R\gamma_p\, l_q(\mathcal J(L_\ell|_M)).                \tag{5}
$$
For the last equality the original inert formula has a unit negative factor at $\ell$. At the split place the Shapiro identification uses the diagonal $E[m]$ on both the projection and the bottom kernel, so the local term is evaluated in one elliptic coordinate, without multiplication by the number of translates.

## Separating the vectors

All rows $L_\ell$ on $S_a$ occur up to a unit, retaining the primitive negative evaluation and the splitting of $D_\ell$ at the fixed places. This follows from the joint translation prescription in the alternating formula and the weight-two radical separation in the split obstruction proof, now using the inert Frobenius choice. One may omit the given $q$. The last expression of (5) is the ideal of $L_\ell(\gamma_p\mathcal J(l_q|_M))$ since the two-by-two matrix is alternating. In particular these two vectors are annihilated by the same elements of the full finite dual. Taking the double annihilator proves (1). This step does not assume that $S_a$ is free.

## All split conductors with acyclic reduction

More generally (1) holds for every good conductor $q$ split in $F$, with $m\mid q-1$ and $p\nmid q+1-a_q$, outside the fixed exceptional levels. There is no requirement on splitting in $K$ or of $D$ at the fixed places here. Keep $l_q$ defined by the actual second-lift obstruction with finite local corrections. The special choices of Frobenius and splitting in the prescription theorem were used to control its value.

Indeed $\det(1-\operatorname{Fr}_q)$ is now a unit, and remains one up to a unit after raising Frobenius to a $p$-power since in characteristic $p$ the difference from the identity is the corresponding power of that difference. Also $a_q-2$ is still a unit. At fixed bad places the diagonal coefficient is acyclic for all sufficiently large $p$, and the same holds for the induced modules by their filtration. Above $p$ the field is unramified. The second kernel is the finite flat subgroup of the induced good $m$-torsion given after unramified splitting by the affine sequences. The quotient is finite flat as these coordinates split off by the first value and difference. The Kummer condition equals flat cohomology for the good abelian schemes, by the Kummer sequence and vanishing of degree-one cohomology of the good scheme over the integer ring. The flat condition pulls back exactly. In fact a finite flat torsor for the quotient which is trivial generically is trivial by properness, and every generic point of the quotient extends, so the two long exact sequences give the pullback assertion. Thus (3) still supplies a finite local lift at $p$. This proves the generality claimed. In particular every prime split in $F$ and inert in $K$ with $m\mid q-1$ satisfies the new reduction condition, since $a_q=0$ there.
