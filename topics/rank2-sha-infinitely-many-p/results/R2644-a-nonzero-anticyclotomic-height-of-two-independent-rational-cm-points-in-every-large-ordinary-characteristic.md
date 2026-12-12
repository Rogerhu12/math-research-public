# R2644 — A nonzero anticyclotomic height of two independent rational CM points in every large ordinary characteristic

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-nonzero-anticyclotomic-height-of-two-independent-rational-cm-points-in-every-large-ordinary-characteristic.md)。以下保留全部证明正文。

# A nonzero anticyclotomic height of two independent rational CM points in every large ordinary characteristic

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $J=\sqrt{-3}\in\operatorname{End}_K(E)$, so $J^\dagger=-J$ under the principal polarization. For independent rational points $P,Q$ and every sufficiently large good split rational prime $p$, the ordinary unit-root anticyclotomic height over $K$ satisfies
$$
             H_{\rm ac}(P,JQ)\ne0.
\tag{1}
$$
Normalize the anticyclotomic idele class character to have restriction $\log_p$ on the principal units at a chosen $\mathfrak p\mid p$, and $-\log_p$ at its conjugate. With this normalization the value in (1) lies outside the algebraic linear span of ordinary abelian logarithms, multiplicative logarithms of algebraic local units, and algebraic constants. Interchanging $P,Q$ negates (1). The restriction of $(P,Q)\mapsto H_{\rm ac}(P,JQ)$ to the two-dimensional rational point plane therefore has nonzero determinant over $\mathbf Q_p$.

The proof uses the algebraic Ribet logarithm of [R2640](../notes/2026-12-12-a-nonzero-ribet-logarithm-and-the-de-rham-determinant-of-two-independent-rational-points.md) to account for the change from algebraic connections to the actual ordinary unit-root splitting. We keep both conjugate $p$-places and the two dual frames.

## Conventions for the local and global heights

Write $\mathcal P^\times$ for the rigidified Poincaré torsor. At a place above $p$ use the ordinary unit-root splitting of the Hodge filtration and its dual on the two factors. If $b$ is an elliptic point and $s(b)$ its lift to $E^\natural$ under the associated local Lie-group splitting, the local logarithmic height on a frame $t$ above $(a,b)$ is
$$
            \lambda(a,b;t)=\eta_{s(b)}(\log_{G_b}t).
\tag{2}
$$
Here $\eta$ is the invariant differential attached to a connection, restricting to $d\log$; compare Rivera Arredondo, Theorem 4.4(i)–(iii), applied to the abelian variety, and Corollary 4.7. At a split place the coefficient field of the local logarithm is $\mathbf Q_p$. The actual idele class character may also take a value on a uniformizer. For integral frames and algebraic local units at the selected large primes, its restriction to the compact groups in (2) is uniquely determined by the stated normalization. Changing a compact frame by a unit $a$ adds $\log_p a$ at $\mathfrak p$.

The ordinary splitting is functorial for CM endomorphisms. On $\operatorname{Lie}E^\natural$, use coordinates $(z,h)$ with $z=\omega(\log_E)$ and $h$ coefficient along the vertical vector $\omega$ relative to the unit-root splitting of the projection to $\operatorname{Lie}E$. In these coordinates
$$
   J(z,h)=(jz,-jh),\qquad j=\iota_{\mathfrak p}(J).
\tag{3}
$$
Indeed the horizontal map to $\operatorname{Lie}E$ is equivariant and the action on that one-dimensional quotient is $j$. The vertical action is by the dual morphism on invariant differentials, which is $-j$ by Rosati. The two eigenspaces are distinct, so functoriality identifies the complement with the unique $j$-line. In particular $j$ is algebraic. Our R2640 convention is that adding the vertical parameter $a\omega$ adds $a\omega$ to the differential on the extension.

The global height is the sum of its local biextension splittings on any $K$-rational nonzero frame at the chosen algebraic pair. It is independent of this frame by the product formula. It is symmetric and functorial under dual homomorphisms with these mutually dual ordinary splittings. Thus $H_{\rm ac}(P,JQ)=-H_{\rm ac}(Q,JP)$, and it vanishes for $P=Q$. Over the rational point plane, $H_{\rm ac}(P,Q)=0$ by complex conjugation alone. The factor $J$ in (1) is essential.

## The dual frame and the two local primes

Choose $K$-rational $t$ above $(P,JQ)$; the fiber is a $\mathbf G_m$-torsor over $K$. Transport $t$ by the Poincaré isomorphism for $J$ on the second factor, obtaining a frame above $(-JP,Q)$. Interchange the factors and apply the inverse in the second slot to get a frame $t'$ above $(Q,JP)$. These are fixed algebraic operations independent of $p$. Ordinary logarithmic splittings respect these operations (endomorphism equivariance, duality and biextension additivity). At the same chosen place $\mathfrak p$, with the positive logarithmic coefficient, this gives
$$
     \lambda(Q,JP;t')=-\lambda(P,JQ;t).
\tag{4}
$$

Write $c$ for complex conjugation. Since $cP=P$, $cQ=Q$ and $cJ=-J$, the relative-frame product $a=t\cdot ct$ in the second-slot biextension law is a well-defined element of $K^\times$ after rigidifying the fiber above $(P,0)$. Hence
$$
  \lambda(P,-JQ;ct)=\log_p a-\lambda(P,JQ;t).
$$
The contribution at $\bar{\mathfrak p}$, transported by $c$ to $\mathfrak p$, has coefficient $-\log_p$ on units. Adding it to the contribution at $\mathfrak p$ thus gives $2\lambda(P,JQ;t)-\log_p a$. This uses the actual dual frame even if $a$ cannot be removed by rescaling $t$ over $K$.

At $v\nmid p$ the character is unramified, and its local height contribution is a rational multiple of $\rho_v(\varpi_v)$, by the unramified Néron biextension splitting (one may pass to the identity component after a component-group multiple). For fixed points and frame the terms vanish outside a fixed finite set of primes; use their integral models away from the bad primes and the divisors of the frame. As $h_K=1$, choose an algebraic generator $\gamma_v$ of the prime ideal $v$. The global idele product formula applied to $\gamma_v$, a unit at both $p$-places, identifies $\rho_v(\varpi_v)$ with a difference of logarithms of $\gamma_v$ and $\bar\gamma_v$, up to the convention for the sign of reciprocity. In particular there is an element $M_p$ in the rational span of logarithms of fixed algebraic local units satisfying
$$
 H_{\rm ac}(P,JQ)
   =\lambda(P,JQ;t)-\lambda(Q,JP;t')+M_p .
\tag{5}
$$
The difference on the right is exactly $2\lambda(P,JQ;t)$ by (4). The existence of the normalized additive anticyclotomic character used here follows also directly by prescribing opposite logarithms on the two local unit groups and using principal ideal generators away from $p$; the roots of unity have logarithm zero. The global anticyclotomic $\mathbf Z_p$-character is unique up to nonzero scaling.

## Removing the unit-root corrections with an algebraic Ribet logarithm

Choose any fixed algebraic lifts $\widetilde P,\widetilde Q$; they can be chosen rational. Let $(z_P,h_P),(z_Q,h_Q)$ denote their Lie logarithms in the coordinates of (3). At all sufficiently large places these lift and fiber data are integral. Since the vertical part of the Lie logarithm of $J\widetilde Q$ is $-j h_Q$, its connection differs from the unit-root lift of $JQ$ by the vertical parameter $-j h_Q$. Formula (2) and the convention on vertical forms give
$$
 \begin{aligned}
 \lambda(P,JQ;t)&=L_1+jh_Q z_P,
     &L_1&=\eta_{J\widetilde Q}(\log_{G_{JQ}}t),\\
 \lambda(Q,JP;t')&=L_2+jh_P z_Q,
     &L_2&=\eta_{J\widetilde P}(\log_{G_{JP}}t').
 \end{aligned}
$$
The differentials defining $L_1,L_2$ are algebraic. R2640 identifies $W=h_P z_Q-z_P h_Q$ with an algebraic invariant logarithm on a normalized $\mathbf G_m$-extension of $E^2$. Its formula is unchanged on using the unit-root coordinates, because changing the horizontal splitting adds a common multiple of $z$ to $h$. Substitution gives the signed identity
$$
                   H_{\rm ac}(P,JQ)=L_1-L_2-jW+M_p .
\tag{6}
$$
In particular a different fixed algebraic lift alters the individual terms on the right but keeps their total: the vertical correction in the two displayed local formulas cancels the corresponding change in $jW$.

## The three torus characters and nonvanishing

Use the common base $E^2$ ordered as $(P,Q)$. Pull $G_{JQ}$ back from the first coordinate, $G_{JP}$ from the second, and take the extension for $W$ of R2640 in the same base order. Their fiber product is an extension by $\mathbf G_m^3$ with character classes
$$
       (JQ,0),\qquad(0,JP),\qquad(-Q,P)\qquad\text{in }(E^2)^\vee .
\tag{7}
$$
The three fixed algebraic frames $t,t'$ and the normalized Ribet point give one algebraic point on this group above $(P,Q)$. Although the values $t,t'$ are related by the duality at this point, the characters of the extensions on the full abelian base are (7).

No nonzero integral combination of (7) is torsion: from the first coordinate of such a relation, $(m_1J-m_3)Q$ would be torsion, forcing $m_1=m_3=0$ since $J$ is nonreal and $Q$ is nontorsion. Then $m_2JP$ forces $m_2=0$. Also $(P,Q)$ generates a Zariski-dense subgroup of $E^2$ by geometric endomorphism independence, proved for the rational CM pair in R2628. As in R2640 the connected Zariski closure above that base contains the full three-dimensional torus: a missing character would yield a nontrivial combination of (7) split after an isogeny. The same remains true after adjoining any split multiplicative and additive coordinates and any fixed ordinary abelian-logarithm inputs. Indeed the enlarged abelian closure still surjects onto $E^2$, hence pullback on the dual has finite kernel, and the added split coordinates carry no nonsplit extension classes.

If (6) were zero, the logarithm of the combined algebraic point would lie in an algebraic hyperplane. Its restriction to the three torus directions has coefficients $(1,-1,-j)$ in the compatible orientations and is nonzero. The $p$-adic analytic subgroup theorem forces the Lie algebra of the connected closure into that hyperplane, a contradiction. The same argument absorbs an additional algebraic linear form in constants, ordinary abelian logarithms and multiplicative logarithms, proving the stronger assertion. In particular (1) holds for every sufficiently large split $p$ without a density or a simultaneous-choice condition. The proof only needs a CM elliptic curve over $\mathbf Q$ with its full CM defined over $K$, $J$ imaginary, independence over the geometric endomorphism ring, and the indicated ordinary splitting; the class-number-one ideal calculation suffices for the stated curve.

## The remaining Katz specialization

On the two-point rational plane the matrix of $(P,Q)\mapsto H_{\rm ac}(P,JQ)$ in the indicated ordered basis is alternating, with determinant $H_{\rm ac}(P,JQ)^2$. It also identifies the individual CM-slot height. Put $e_+=(1+J/j)/2$, $e_-=(1-J/j)/2$ on $E(K)\otimes\mathbf Q_p$. Rosati compatibility makes both same-idempotent pairings zero. Complex conjugation exchanges the two cross terms, fixes the rational input points and negates the anticyclotomic target. Hence $H_{\rm ac}(e_-P,e_+Q)=-H_{\rm ac}(e_+P,e_-Q)$ and
$
 H_{\rm ac}(P,JQ)=-2j\,H_{\rm ac}(e_+P,e_-Q).
$
Thus the single anticyclotomic CM height pairing between the opposite Tate summands is already nonzero on the corresponding two rational point directions. This computation concerns a bilinear height on actual points. It gives no bound on the number of additional usual Selmer directions. In particular a nondegenerate rank-two block is compatible with an ambient Selmer space of dimension four or larger. In the sign-$+1$ case the anticyclotomic Katz branch is not identically zero, but a nonzero leading coefficient in precisely degree two at the original character needs control of the **whole** Selmer space, or an independent leading-term identity that already excludes the additional directions. The sign-$-1$ first cyclotomic derivative nonvanishing of Agboola–Howard and Rubin has a different root-sign hypothesis. Thus (1) supplies an arithmetic two-point height nonvanishing; finiteness of the usual $\Sha[p^\infty]$ for infinitely many $p$ remains open here.

## Relation to the earlier result for this curve

The [earlier E225 mixed-height and Hamilton calculation](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) already proves the nonzero mixed height for this same curve, using a cube-function realization, and obtains the equivalence with the Hamilton first derivative. The additional conclusions here are the explicit normalized Ribet logarithm for the correction from an algebraic connection to the unit-root splitting, the use of a common pair of dual frames, and the strengthened linear independence modulo the algebraic span of ordinary abelian and multiplicative logarithms.

## Sources

* C. Rivera Arredondo, *Height pairings of 1-motives*, Theorem 4.4 and Corollary 4.7, for the logarithmic splitting on a fixed Poincaré fiber and equality for dual splittings. [Paper](https://ems.press/content/serial-article-files/44113).
* B. Mazur, W. Stein and J. Tate, *Computation of $p$-adic heights and log convergence*, Documenta Math., Extra Volume Coates (2006), for local contributions and the universal height. [Paper](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/a/189/files/2023/01/Computation-of-p-Adic-Heights-and-Log-Convergence.pdf).
* A. Agboola and B. Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Ann. Inst. Fourier 56 (2006), especially the introduction and Appendix A by K. Rubin for the height directions and the sign-$-1$ derivative. [Paper](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf).
* The formal Ribet pairing, logarithmic nonvanishing and primary transcendence references are given in [R2640](../notes/2026-12-12-a-nonzero-ribet-logarithm-and-the-de-rham-determinant-of-two-independent-rational-points.md).
