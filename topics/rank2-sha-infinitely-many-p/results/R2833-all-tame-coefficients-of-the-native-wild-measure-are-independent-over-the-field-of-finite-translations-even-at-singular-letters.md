# R2833 — All tame coefficients of the native wild measure are independent over the field of finite translations even at singular letters

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-tame-coefficients-of-the-native-wild-measure-are-independent-over-the-field-of-finite-translations-even-at-singular-letters.md)。以下保留全部证明正文。

# All tame coefficients of the native wild measure are independent over the field of finite translations even at singular letters

Use a sufficiently large **split study prime itself** $p$, the canonical branch and the angular coordinate $\Gamma=1+p\mathbf Z_p$ of [R2821](../notes/2026-12-13-one-sign-across-all-study-primes-and-a-linear-identity-of-the-canonical-wild-cm-measure-with-the-ordinary-brandt-measure.md). Let $k=\overline{\mathbf F}_p$, $R=k[\Gamma]_{\rm fin}$ the ring of finite combinations of Dirac measures, and $L=\operatorname{Frac}R\subset\operatorname{Frac}(k[[\Gamma]])$. Take any finite set $\Sigma$ of other good split primes, with any nontrivial cyclic angular quotients of orders $n_q=p^{b_q}\mid q-1$. Put $\Delta=\prod_{q\in\Sigma}C_{n_q}$. No regularity of the letters is required.

Let $W_\Sigma$ be the ordinary regularization in R2821 at $p$ of the whole unaveraged downward table with these $\Delta$ markings. Let $Z_\Sigma$ be the **bare** horizontal measure at the same old CM test, retaining the same markings in the ideal expansion and omitting all the primes of $\Sigma$ and $p$. This is (1) of [R2817](../notes/2026-12-13-a-linear-identity-in-characteristic-zero-between-the-bare-horizontal-artin-theta-values-and-the-downward-brandt-table.md) with the canonical wild coordinate. Its definition retains both deletions at a missing letter. Write bars for reduction at the chosen place.

**Theorem.** For either $U=W_\Sigma$ or $U=Z_\Sigma$ the $|\Delta|$ series
$$
                         ([\delta]\bar U)_{\delta\in\Delta}
$$
are linearly independent over $L$, where $[\delta]$ here means coefficient extraction. In fact for any finite list of distinct $s_i\in\Gamma$, the matrix whose columns are the actual coefficient lists of $s_i\bar W_{\Sigma,\delta}$ on $\Gamma/(1+p^m\mathbf Z_p)$ has full column rank for **every sufficiently large** $m$, even after taking the difference by $1+p^{m-1}$ on those lists. The same holds for $\bar Z_\Sigma$. In particular every nonzero angular linear test, including any specified tame first moment, survives in the wild series. This remains true after any prescribed finite collection of its first Taylor coefficients is discarded in the sense of testing whether the remainder is zero, as explained below.

Here and below the finite direction of a group-ring action on a coefficient list may be inverted by changing all the shift conventions together. We work first without the common half-label translation. At the end it permutes the angular columns and shifts their wild lists together, which has no effect.

## Simultaneous rows before the wild orbit

Use the positive old function $F^+$, the split local coordinates and the six identifications of [R2825](../notes/2026-12-13-primitive-unit-values-above-arbitrary-split-angular-markings-even-when-the-exterior-prime-divides-the-marking-order.md). Work throughout over $k$. Put $F_1(x)=F^+(x n(1/p))-F^+(x)$ with the unipotent at $p$. It is nonzero by strong approximation, since invariance by this unipotent together with sphericity would imply norm dependence. The old norm-one unit still acts by a nontrivial scalar. No additive Fourier projection at $p$ is involved.

For $x$ on the positive part, form the $k[\Delta]$-valued function
$$
 H(x)=\sum_{a_q\in\mathbf F_q^\times,\ q\in\Sigma}
    [a]_\Delta\,F_1\left(x\prod_{q\in\Sigma}g_1(a_q)\right).
$$
Use $a_d$ for the split apartment translation of displacement vector $d$ of finite support away from $p$. All such displacements below involve only good split places. For any distinct $d_1,\ldots,d_r$ and fixed torus units $e_i$ at the marked primes, the rows
$$
                   (H(x a_{d_i} e_i))_{1\le i\le r}                       \tag{1}
$$
span $k[\Delta]^r$ over $k$ even with the norm of $x$ fixed to **any one** positive norm class at the common sufficiently small level. One can equivalently use differences of rows in this statement.

Here are details of the assertion. Under augmentation of $\Delta$, summing the nonhorizontal neighbors is the operator
$$
               \prod_{q\in\Sigma}(a_q(B)-X_q-X_q^{-1})
$$
on $F_1$, where $X_q$ translates by one step on the apartment. This follows from the good Hecke eigenvalue and removal of the two horizontal edges. Units $e_i$ disappear. The functions $x\mapsto F_1(xa_d)$ for distinct $d$ are independent on the positive component. Indeed, in a putative relation use one split place $l$ at a time. Group terms into functions $h_j$ spherical there, with displacement $j$. Varying the last vertex of the furthest occupied segment while fixing its predecessors forces the top $h_j$ to be constant on each forward neighbor list. The segment stabilizer permits all forward choices by the upper or lower unipotent subgroup. Alternatively if the highest exponent is $j$, left multiplication of the local argument by $n(l^{j-1}t)$ fixes every lower term and produces right multiplication by $n(t/l)$ on $h_j$. Thus $h_j$ factors through norm by the strong approximation argument of R2825. Its old eigenproperty forces zero. Induct on the number of places, starting with $F_1\ne0$. The positive component suffices since all these operators preserve it and the functions vanish on its complement. This is the split segment argument also used in [the inert moment theorem](../notes/2026-12-11-simultaneous-transcendence-under-finite-translations-of-all-even-inert-logarithm-sets.md).

The Laurent product above is nonzero over $k$, so its distinct translates are independent as well. This proves spanning after augmentation on the positive component. To restrict this last assertion to a fixed norm fiber, right multiplication by local torus units at all places adjusts positive norms arbitrarily, as in R2825. At $p$ use instead the stabilizer of $F_1$, which has full unit determinant: it contains the intersection of the stabilizers of two neighboring vertices, the original one and its translate by $n(1/p)$ **if they are adjacent**, or the whole segment stabilizer in general. Such a split segment stabilizer has all unit determinants by conjugating the segment into an apartment. At the old places the adjustments multiply every entry by the same nonzero scalar. Elsewhere they commute with the displacements and fix the spherical vector. This works also at any finer common level since these adjustments concern the values of the augmented rows.

Finally the span on the fixed fiber is a $k[\Delta]$-submodule. Right multiplication of $x$ by norm-one split torus units at the marked places commutes with $a_{d_i}e_i$ and rotates the labels simultaneously. Their square ratios surject onto $\Delta$ since $p$ is odd. The augmentation ideal is nilpotent. Surjectivity after augmentation proves (1) by Nakayama. The old norm-one unit multiplies each row by a common scalar different from one, giving the assertion for differences.

## Rational coincidences and simultaneous prescription

Say two elements of $\Gamma$ are equivalent when their ratio up to a tame unit is the ratio of a global $K^\times$ element at $p$. Within an equivalence class, remove the rational ratios by global left translation and reindexing of the tame sum at $p$. Outside $p$ this inserts apartment translations, fixed rotations $e_i$ at the marked primes, and nonzero old character factors. Indeed the away components of the global element are torus units modulo scalars at inert places, while at three the extra uniformizer is absorbed by the $J_3$ projection of R2825. The remaining displacements are the differences of the two split valuations. They are distinct within a class: equality would give a global conjugate ratio with no nonzero valuations anywhere, hence in $\mu_6$ and with trivial principal-unit part. These manipulations are with the left torus argument before $g_m$, so they apply to the last-fiber difference as well.

For a fixed class of $s_i$, its rows therefore have precisely the form (1), up to the fixed scalar factors, summed over $\mu_{p-1}/\mu_6$ at $p$. For separate classes and separate representatives of this tame quotient the left labels are distinct modulo the rational subgroup of [Burungale–He–Tian–Ye, Theorem 4.1](https://arxiv.org/pdf/2508.19706). Choose a common level fixing all the functions being evaluated. The theorem applies to the escaping ray $g_m$ of R2825. In the product of available positive norm fibers vary one tame representative for one class, keeping every other coordinate fixed. The differences span exactly the full summand for that class by (1). Thus the possible concatenated rows span the full space on all indices $(i,\delta)$.

There is a point about rotations here. The theorem varies an adelic unit and could rotate the columns differently in successive applications. Choose in advance a basis of possible rows at one available tuple of norm fibers. To realize them **in one application**, take as many copies of the full list as there are basis rows, multiplying the labels of each copy by a common principal unit $v_j$ so that different copies are inequivalent. This is possible since the rational subgroup is countable. These copies have identical norm requirements: the level at $p$ can use the common segment stabilizer above, of full unit determinant. The theorem realizes the entire prescribed matrix simultaneously for all sufficiently large $m$. The one varying adelic unit away from $p$ induces just one common invertible rotation on the angular labels and an old scalar. At $p$ its tame part permutes the summands, and its principal part gives the common shift of the row positions $v_j$. Thus the actual lists, sampled at these positions with the common shift, have an invertible minor. This use of copies avoids assuming that the torus units away from $p$ can be held fixed in the theorem.

Taking the last-fiber difference kills the copied lower term in the ordinary regularization. The remaining factor $u_p^{-m}$ is a unit. We have proved the matrix assertion for $W_\Sigma$, hence the independence upon clearing any finite denominators.

## Bare horizontal coefficients

For a set $S$ of letters write $D_S=(\prod_{q\in S}\bar b_q^\circ) Z_S$ using the arithmetic roots of R2817, before reduction. By [R2829](../notes/2026-12-13-one-scalar-for-all-split-conductors-including-mixed-orders-wild-powers-and-singular-deletions.md) and the missing-letter formula (2) of R2817,
$$
 c_* W_\Sigma=\sum_{S\subseteq\Sigma}D_S
              \prod_{q\in\Sigma\setminus S}
              \frac{(q-1)b_q^\circ}{q n_q} N_q .                         \tag{2}
$$
Indeed one may compare at all nontrivial wild characters and every tame character, then use boundedness to get equality of measures. This uses the unit-root normalization at $p$ and $N_q=\sum_{\delta\in C_{n_q}}\delta$. Every displayed coefficient is integral at $p$.

After reduction take the span over $L$ of the individual coefficients of $\bar D_\Sigma$. This already contains the coefficients of every $\bar D_S$. To see this, project off one letter $q$. By the bare horizontal formula the result is $D_{\Sigma-\{q\}}$ times
$$
                   \bar b_q^\circ(1-z_q/\bar b_q^\circ)
                                    (1-z_q^{-1}/\bar b_q^\circ),
$$
where $z_q$ is the cubic Frobenius times its angular labels at the remaining letters and in $\Gamma$. In the reduced group algebra over $L$ this is invertible. Its augmentation in the remaining finite letters is a nonzero Laurent polynomial at an infinite-order wild Frobenius, since a generator of a split prime divided by its conjugate cannot be a root of unity. The finite augmentation ideal is nilpotent. Successive projections prove the containment without requiring the multiplier at the **trivial wild character** to be a unit. By (2) this span contains $|\Delta|$ independent elements. Thus the bare coefficients are independent.

For completeness, full independence of the series implies the eventual full column rank also after taking last differences. Otherwise along an infinite sequence of levels there is a nonzero relation among the fixed finite list of translates after differencing. The matrix entries are in a fixed finite residue field. Choose a fixed nonzero relation over that field recurring infinitely often. Its undifferenced measure is then constant on the last fibers at those levels, hence projects to zero one level lower in characteristic $p$. This forces the zero measure, a contradiction. No nonzero translated linear combination can be a polynomial in $T=[1+p]-1$ either: finitely many point masses have last differences supported at boundedly many positions. In the simultaneous prescription above one may take arbitrarily many disjoint copies of the basis. For bare coefficients one may instead clear the finite denominators in the invertible change of basis over $L$ furnished by (2). This proves the Taylor remainder assertion.

In particular an identity expressing a nonzero tame moment of the bare reading in terms of its unmarked reading by a finite quotient of translations is impossible: the projected reading belongs to the line of the sum of the columns. This distinguishes the varying series even at singular letters. Independence does not assert that their values at a specified point of weight space are independent or nonzero.
