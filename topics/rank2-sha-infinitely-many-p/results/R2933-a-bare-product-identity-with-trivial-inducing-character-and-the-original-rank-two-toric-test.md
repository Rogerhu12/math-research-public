# R2933 — A bare product identity with trivial inducing character and the original rank-two toric test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-bare-product-identity-with-trivial-inducing-character-and-the-original-rank-two-toric-test.md)。以下保留全部证明正文。

# A bare product identity with trivial inducing character and the original rank-two toric test

Keep the original $K=\mathbf Q(\sqrt{-3})$, $A,B,C$ with coefficients $225,2025,25$ and $\psi_B\Omega=\psi_A$, $\psi_B\Omega^{-1}=\psi_C$. Use the split horizontal subgroups and orientation of [the linear identity for bare theta series](../notes/2026-12-13-a-linear-identity-in-characteristic-zero-between-the-bare-horizontal-artin-theta-values-and-the-downward-brandt-table.md). Take a finite nonempty set $S$ of good split primes satisfying $\Omega(\mathfrak q)=1$ at each $q\in S$. Let $p$ be sufficiently large of either type, $n_q=p^{a_q}\mid q-1$, $a_q\ge1$, $\Delta=\prod_{q\in S}C_{n_q}$. Require regularity for $A,B,C$. No mutual splitting is needed.

For $D=A,B,C$ use respectively $\xi_D=1,\Omega,1$ and the following group-ring Fourier expansion:
$$
       \mathcal G_D=\sum_{\mathfrak a}
               \xi_D(\mathfrak a)[\mathfrak a]_{\Delta}Q^{N\mathfrak a},
             \qquad (\mathfrak a,\prod_{q\in S}q)=1.                      \tag{1}
$$
Here the labels are anticyclotomic ratios. For $\xi_D=1$ **include** ideals at $3$; for $\Omega$ omit its conductor. Use the same bare form for $A$ and $C$. Let $Z_D$ be its value for a fixed old toric test of $\mu_D=\psi_D/\sqrt{\mathrm N}$, on the canonical horizontal cyclic subgroups at level $\prod q^2$. For $B$ take the test in the linked linear identity. For $A$ and $C$ take fixed old tests with nonzero local factors as below. Such $Z_D$ are integral at $p$ and have coefficients in a fixed number field. Write $\iota$ for label inversion, fixing the coefficient field.

There is one nonzero algebraic $c$, independent of the primes and depths, such that in characteristic zero
$$
                   (Z_A Z_C)^2=c^2 (Z_B Z_B^\iota)^2.                    \tag{2}
$$
In fact there is a **single sign** per study prime, valid simultaneously on every support and depth there:
$$
                     Z_A Z_C=\pm c Z_B Z_B^\iota .                       \tag{3}
$$
At the study prime $Z_C$ is a unit. Thus the actual $\mu_A$ period of the bare family with **no old cubic inducing character** generates the product of the original downward ideal with its inverse-label ideal. The moving letters of the product identity need no additive face corrections.

## Three fixed old tests

The primitive old form at $\xi=1$ is the weight-one Eisenstein series $e=\theta(1)$ with character $\chi_K$ and positive coefficients counting ideals, normalized at index one. For a nontrivial angular specialization $\eta$, $\theta(\eta)$ is cuspidal because $\eta$ is odd-order and distinct from its conjugate. At a missing letter delete both Euler roots, including on the trivial specialization where the factor $(1-V_q)^2$ also kills the constant term. This proves modularity of (1) by Fourier inversion. Its coefficients as sections are integral at good study places by the expansion principle on the smooth prime-to-$p$ curve, using the integral expansions themselves. The new level is cyclic, with no nontrivial diamonds, hence the horizontal markings need only the fixed old field. This also covers the choice of old translated tests.

For the two Eisenstein rows use the old local toric functionals of [the unfolded weight-one Eisenstein period](../notes/2026-12-13-one-eisenstein-cm-denominator-identifies-the-genuine-wild-table-with-the-actual-heegner-point-quotient-up-to-its-original-augmentation.md), replacing $\mu_C$ by $\mu_A$ for the first row. At every old nonsplit place the moving angular characters are locally trivial, so these are the same local representations and linear functionals as at the empty support. The local integral is nonzero on suitable fixed vectors by the unit-supported Schwartz choice in that unfolding, also for $\mu_A$. Local multiplicity one identifies the functional up to a scalar. The empty linear Eisenstein periods are fixed nonzero local multiples of $L(\psi_D,1)$, so the $A$ value is zero and the $C$ value nonzero. This argument chooses the $A$ test by its local factors, without requiring a nonzero empty value. The $B$ period at empty support is also zero.

## The square and the missing letters

For a full-support $\eta$, apply the normalized split period formula as in the bare linear identity to all three cuspidal representations. In each case the two local inducing characters at a new place are inverse and both ramified with conductor exponent one. The diagonal of the normalized Whittaker newvector is the characteristic function of the units, with toric Mellin value one. The local central factors are one. The adjoint and Kirillov factors cancel by the Rankin and Waldspurger calculation in [the one-sided normalization](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md). All infinite and old factors are fixed. Thus, writing $L_D(\eta)=L_K(\psi_D\eta,1)$, the three absolute squares are respectively fixed nonzero multiples of
$$
 L_A(\eta)L_A(\eta^{-1}),\qquad L_A(\eta)L_C(\eta^{-1}),\qquad
 L_C(\eta)L_C(\eta^{-1}).
$$
In particular the products in (2) before squaring have absolute values in fixed proportion, as an equality with multiplication even in the zero cases.

To check the phases, at each row the ideal-pair Fourier expansion is real after character specialization. Complex conjugation and the rational torus normalizer give
$$
                \overline{Z_D(\eta)}
                    =u_D\prod_{q\in S}\frac{\bar b_{D,q}}{b_{D,q}}
                                                        Z_D(\eta).
$$
Here $b_{D,q}$ is the oriented arithmetic root of $D$ in the bare comparison. Indeed reflection at infinity restores the holomorphic coefficient expansion, and torus inversion restores the old character. At old places this changes the local vector by a fixed operation, giving the scalar by one-dimensional distinction; at each new place the normalizer is the prime-square Fricke operator times the split diagonal factor. The Fricke sign is positive because the two inducing characters are inverse with odd-order unit restriction. The diagonal contributes exactly the displayed ratio, as in formula (5) of the bare identity. This argument is unchanged for $\xi=1$ on the nontrivial angular characters. All $b_{D,q}$ coincide at our scalar cubic primes. Thus the varying phase factors cancel between the two products and give (2) on the full support. Nonzero calibration, justified below, makes $c$ algebraic and nonzero.

When a letter is missing in a nontrivial character, its two-root deletion is
$$
                     (1-b_q z/q)(1-b_q z^{-1}/q)
$$
with $z$ the value of the remaining character on the marked ideal. Here we used $\xi_D(\mathfrak q)=1$ on every row. This expression is unchanged on inverting the remaining labels. Hence the deletions on the two products coincide exactly, also for several missing letters. At total augmentation the $A,B$ rows vanish; the $C$ row is the fixed nonzero algebraic old value times the product of $(1-b_q/q)^2$, a study unit by regularity. This proves the full square identity and the asserted unit property.

## Removing the characterwise signs

Choose a fresh scalar split prime of order quotient $p^j$ with nonsingular residual alternating obstruction on the ordinary Selmer space of dimension $2k$ (here ordinary means the usual local conditions). Such primes exist at arbitrarily large depths by [the simultaneous leading-term calculation](../notes/2026-12-12-a-single-scalar-for-all-initial-cubic-brandt-moments-and-their-genuine-cm-poincare-pfaffians-at-arbitrary-tame-depth.md), taking trivial cubic action and elliptic action $-1$. On the single letter the normalized bare $B$ value equals a fixed scalar times the translated native table divided by the conjugate arithmetic root. In its angular variable $Y$ its reduction thus has order $k$ for $p^j>2k$. The product with label inversion has order $2k$ and is nonzero. Some nontrivial character therefore has nonzero product in characteristic zero, giving the calibration used above. Exclude the fixed primes of its nonzero algebraic proportionality constant.

For an arbitrary fixed support now adjoin such fresh letters of increasing depth. Lift $Z_A Z_C$ and $cZ_B Z_B^\iota$ to polynomials in $Y$ over the fixed integral old group ring at $p$. Pass to coefficientwise limits along a subsequence. The cyclic relation $(1+Y)^{p^j}-1$ tends to zero in the maximal-ideal topology, so the limiting squares agree in the power series ring. The reduction of the second limit has order $2k$: projecting the old support to augmentation deletes by units, including the factors at the fresh character's values on the old prime ideals. In each DVR component of the normalization of the fixed group ring the two limiting series agree up to sign. All components reduce to the same series over a common residue field since every group label has $p$-power order. Its nonzero reduction forces all signs to agree. Injectivity into the normalization gives equality up to one sign over the original ring. At $Y=0$ the two old products have been multiplied by the same unit, a limit of the squares of the deletion factors. Cancelling gives (3). Comparing supports by taking unions and projecting depths gives one common sign whenever the values are nonzero.

Finally the corrected normalized bare $B$ array and $Z_B$ generate the same ideal. In the subset correction of the bare linear identity each missing-letter norm annihilates the augmentation ideal of that coordinate. Multiplication of the full $Z_B$ by the product of such norms is therefore the corresponding smaller $Z_B$ multiplied by these norms and the missing-letter deletions, which are units by regularity. Replacing the smaller arrays this way in the correction gives a unit times $Z_B$: all nonempty correction terms contain a norm of augmentation divisible by $p$, and the empty correction multiplier is the product of conjugate arithmetic roots. This proves the ideal statement from the linear identity and the $Z_C$ unit.

In particular after sending any two generators to $1+x,1+y$ with $x^2=y^2=p^a=0$ at equal depth, the mixed coefficient of $Z_A$ is
$$
       \frac{\mp 2c}{\operatorname{aug}Z_C}
                         [x]Z_B\, [y]Z_B.
$$
Both multipliers outside the two readings are units. The formula is valid even when either reading vanishes. Finding nonzero products for infinitely many distinct study primes remains necessary for this test.
