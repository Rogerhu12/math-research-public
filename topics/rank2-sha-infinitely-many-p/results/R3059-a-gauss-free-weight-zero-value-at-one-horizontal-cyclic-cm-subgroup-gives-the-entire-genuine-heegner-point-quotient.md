# R3059 — A Gauss-free weight-zero value at one horizontal cyclic CM subgroup gives the entire genuine Heegner-point quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-gauss-free-weight-zero-value-at-one-horizontal-cyclic-cm-subgroup-gives-the-entire-genuine-heegner-point-quotient.md)。以下保留全部证明正文。

# A Gauss-free weight-zero value at one horizontal cyclic CM subgroup gives the entire genuine Heegner-point quotient

Use the original old Artin and Eisenstein tests on $B:y^2=x^3+2025$ and $C:y^2=x^3+25$, and their undepleted complete first-edge tables $\mathcal B,\mathcal C$ for $A:y^2=x^3+225$. For $N=p^b\mid q-1$ take a good regular split $q$, with either splitting type at the sufficiently large study prime $p$. The [one-horizontal-point formula](../notes/2026-12-13-one-completely-horizontal-marked-cm-curve-and-one-rational-dirichlet-twist-realize-the-whole-undepleted-artin-table.md) can be applied simultaneously on the same marked old CM base. Use the fixed real CM identification of the two companion bases and pull back the two old toric tests as fixed weight-one forms $F_B,F_C$ on one sufficiently large old level $m$. The fixed differential scalars are included in these forms. The original real reference lines are compatible under this identification. Both tests have central character $\chi_K$ at the good primes.

Write $G=H_0(\mathscr D(F_B)_{[q]})$ and $E=H_0(\mathscr D(F_C)_{[q]})$, using the **same** rational Dirichlet twist, same horizontal quotient and same cyclic $q^2$-marking as in the one-point formula. Use $H_0$ with the same differential normalization and $1/q$ in both rows. Then $E$ is a study-adic group-ring unit outside the fixed old exceptions, $G$ has augmentation zero, and
$$
                 G/E=[z_C/z_B]\mathcal B/\mathcal C                  \tag{1}
$$
in the full cyclic group algebra, with the integral interpretation at $p$. The factors $z_B,z_C$ are the physical origin choices. In particular (1) is, up to the single fixed scalar, orbit sign and group translate of [the full integral old comparison](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md), the genuine quotient $\Theta$ in $U=\Theta U'$ of the two common-target Heegner point maps. The equality holds before specializing to any character. The ratio is a weight-zero value with neither a Gauss factor nor a missing-trivial-character addition. Its intrinsic linear coefficient thus detects the original usual primary to the full depth.

At any individual character this ratio is the value of the quotient of two actual weight-one rational Dirichlet twists at the same marked CM curve. At any nontrivial character both new local nebentypus factors are the same square of that character. Hence the weight-zero quotient forgets the choice of generator of the horizontal cyclic $q^2$-subgroup at the new place. At the trivial character both forms are $q$-depleted old forms, and the same assertion holds there. The subgroup itself is a CM ideal kernel, defined over the fixed field over which the old marked CM curves and their endomorphisms are defined. Its underlying horizontal quotient ranges through the finite set of CM curves of the fixed old order with the fixed level, even while the subgroup and $q$ vary.

## The full missing-character term for the Eisenstein source

The Artin identity is $\mathcal B=z_B\Gamma G$ with $\Gamma=\sum_{h\ne0}\zeta_q^h[h]^{-1}$. The calculation for the Eisenstein source differs in one place. Put
$$
        S=\sum_{h\bmod q}H_h((F_C)_{[q]}),\qquad
        \mathcal N=\sum_{\delta\in C_N}[\delta].
$$
Here $h=0$ is the first horizontal edge and infinity, excluded from $S$, is the other horizontal edge. Applying the same finite Fourier identity on all descending lines gives
$$
             \mathcal C=z_C\left(\Gamma E+
                                \frac{q-1}{qN}\,S\mathcal N\right).
                                                                         \tag{2}
$$
Indeed the terms with $q\mid n$ have Fourier multiplier $(q-1)\mathcal N/N$, and their value at the horizontal point is exactly $S/q$. All factors in (2) are integral at the study prime after the fixed old clearing because $N\mid q-1$. In particular no assumption about the valuation of a conductor Gauss sum is required.

There is an explicit scalar for the actual denominator at augmentation. Let $c_{\rm old}$ be the fixed nonzero empty Eisenstein toric value, and let $x=\psi_C(\mathfrak q_0)$ for the horizontal ideal defining the finite endpoint $h=0$. The separate horizontal terms there and at infinity are $xc_{\rm old}/q$ and $\bar x c_{\rm old}/q$, with $x\bar x=q$. The sphere sum at the original source is $2c_{\rm old}$, since the split Eisenstein Hecke eigenvalue is two. Consequently
$$
     S=(2-\bar x/q)c_{\rm old},\qquad
     \operatorname{aug} E=H_0((F_C)_{[q]})-S/q
                    =\frac{c_{\rm old}}q\,\frac{(x-1)^2}{x}.           \tag{3}
$$
The first equality for the augmentation uses the precise $q$-deletion at the trivial character. Regularity gives $x\ne1\bmod\mathfrak p$, since otherwise, using $q=1\bmod p$, the group order $(1-x)(1-\bar x)=\#C(\mathbf F_q)$ would be divisible by $p$. Both $q,x$ are study units. Thus (3) is a unit after the fixed exclusions and $E$ is invertible in the whole local group ring. Equivalently its augmentation is $-\operatorname{aug}\mathcal C\bmod p$. Its nonzero determinant of multiplication also gives invertibility in the characteristic-zero semisimple algebra. The Eisenstein form with nonzero constant terms presents no Fourier issue: the constant term belongs among the $q$-multiple indices in (2).

## Exact cancellation and the geometric ratio

For every group-ring element $Y$, one has $\mathcal N Y=(\operatorname{aug}Y)\mathcal N$. The Artin calculation gives $\operatorname{aug}G=0$ exactly. Hence $G/E$ also has zero augmentation and the extra term in (2) annihilates it. Multiplying (2) by $G/E$ and using the Artin identity proves (1). This cancels the missing-character contribution integrally, including when $p$ divides the angular order. The common field can be enlarged to include the old CM identification, markings and $\zeta_q$ during the calculation. Equality (1) also gives the descent of the result with its original arithmetic normalization.

At each character of positive conductor, the ordinary rational Dirichlet twists have level exponent two at $q$ and their central characters acquire the same square twist. This is equally seen from twisting an unramified two-dimensional local representation by a ramified character of conductor $q$. The quotient therefore has trivial new diamond character. If the character is trivial the deleted forms are invariant under the same diamonds. Since $E$ is a study-adic unit, its specialization at every character is nonzero; the weight-zero quotient is regular at the indicated CM point. In (1) the two factors share the old differential period and the factor $1/q$, so neither survives in the ratio. Equations (1) and (3) identify the actual primitive and augmented readings with one geometrically marked value. The remaining requirement for the infinitude question is nonvanishing of its own linear coefficient for infinitely many different study primes.
