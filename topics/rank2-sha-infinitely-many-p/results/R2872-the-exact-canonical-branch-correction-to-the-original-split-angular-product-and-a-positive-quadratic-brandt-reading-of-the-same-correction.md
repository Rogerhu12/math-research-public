# R2872 — The exact canonical-branch correction to the original split angular product and a positive quadratic Brandt reading of the same correction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-canonical-branch-correction-to-the-original-split-angular-product-and-a-positive-quadratic-brandt-reading-of-the-same-correction.md)。以下保留全部证明正文。

# The exact canonical-branch correction to the original split angular product and a positive quadratic Brandt reading of the same correction

Let $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$. Use the old cubic ring-class character $\Omega$, integral definite Brandt vector $f$ for $B$, and integer coordinate $\lambda_0$ of [the original one-table criterion](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md). The angular group at a split prime is $D_q=\mathbf F_q^\times/\mu_3$. We work outside fixed bad primes and use one consistent split orientation; reversing it inverts the angular products. On the projectively neat compact curve $X$ obtained by switching a fixed good inert $l$, the same $f$ is read on the marked positive $l$-vertices of its actual $K$-CM packet. A fixed old refinement may be traced with its fixed fiber multiplicity as in [the ramified CM divisor construction](../notes/2026-12-12-a-fixed-rational-function-with-ramified-cm-divisor-for-the-cubic-brandt-table-and-two-exact-imaginary-quadratic-norms.md); this only contributes a fixed nonzero power in the comparisons of angular products.

## A fixed nonconstant old packet usable in the original first moment

The old finite support may include one fixed auxiliary split prime $s$ with the following two properties: some actual Brandt value in the conductor-$cs$ packet is nonzero, and
$$
                        d_s=a_s(B)-\Omega(\mathfrak s)
                                      -\Omega(\mathfrak s)^{-1}\ne0.
$$
For existence, use any of the unconditional short-conductor instances with nonzero primitive component in [the unsquared two-source Heegner point theorem, final two sections](../notes/2026-12-12-the-unsquared-selmer-pfaffian-in-the-actual-two-source-heegner-point-lattice-at-short-split-conductors.md). The primitive period in the one-table criterion is then nonzero by its square comparison with that original Pfaffian. Both $A$ and $C$ are regular at the study prime of this instance, hence the factor $d_s$ is a unit modulo that prime by the split deletion formula there. Fix such $s$, distinct from $l$ and the auxiliary primes chosen below. If the original old packet already has a nonzero $f$ value one can instead omit $s$ and put $d_s=1$.

Write $h$ for the old ring class labels with this finite support included, $P_h$ for their CM points and $f_h=f(v_{P_h})$. Multiplying the old cubic value by a fixed cube root of unity before applying the integer coordinate allows us to choose fixed integer coefficients $g_h$ so that at least one $g_h f_h\ne0$, without losing the original first moment at any large prime. Indeed take either $g_h=\lambda_0(\Omega(h))$ or $g_h=2\lambda_0(\zeta_3\Omega(h))$ (using the other primitive cube root if desired). The reflection relation for the first coefficient $b$ is $-\bar b=\epsilon b$. On this line $2\lambda_0(\zeta_3 b)=-\lambda_0(b)$, as follows from $\zeta_3+\bar\zeta_3=-1$ and the trace or skew-trace coordinate used for the corresponding sign. This equality holds at least away from $2,3$, which suffices throughout. One of these coordinates is nonzero on the required old label.

For all sufficiently large $q$ split completely in a fixed field containing the original old CM points, markings and component fields, write $P_{h,a}$ for the downward points over $h$, with $a\in\mathbf F_q^\times$, and $f_{h,a}=f(v_{P_{h,a}})$. We use old level with scalar stabilizers $\{\pm1\}$ if a labeling before the final $\mu_3$ quotient is needed; an old conductor $c>1$ already has this unit group. The idelic representatives of $h$ can be supported at the old modulus since $K$ has class number one. Thus their projection to the fresh $D_q$ is trivial. The local split primitive line parameter is the ratio of the two local unit coordinates; its projection to $D_q$ is $a$ in one orientation. The weighted product of labels
$$
                         \prod_{h,a}a^{g_h f_{h,a}}                    \tag{1}
$$
is precisely the original $M(q)$ to a fixed nonzero integral power in its prime-to-fixed-exceptions quotient. In fact forgetting the fixed auxiliary $s$ on the group ring multiplies the one-$q$ table by $a_s(B)-\Omega(\mathfrak s)[\rho_s]-\Omega(\mathfrak s)^{-1}[\rho_s]^{-1}$ with the two horizontal labels, as in the one-table criterion. The one-$q$ table has augmentation zero. In $I/I^2$ the multiplier is therefore its augmentation $d_s$. The coordinate choice and any fixed old tracing give only the additional fixed sign or power just described. These operations precede any choice of a study prime. Full splitting of $q$ in the old field makes its two horizontal translates at every $P_h$ equal to that same old point. Consequently
$$
                           \sum_a f_{h,a}=(a_q(B)-2) f_h.              \tag{2}
$$

## Ratios of ordinary CM evaluations

Choose a fixed rational function $G$ with a simple zero at every distinct $P_h$ on each relevant geometric component. Such functions exist over a fixed number field by Riemann–Roch or weak approximation at finitely many points (prescribe a nonzero first jet and allow poles away from them). At all sufficiently large good $q$ the simple zeros remain simple and are disjoint from every other zero or pole in these residue disks. Enlarge the fixed splitting field above as needed; the jet choices and functions may be made over the old point and component fields. Write
$$
                 W_G(q)=\prod_{h,a}
                 \left(\frac{G(P_{h,a})}{G(P_{h,1})}\right)^{g_h f_{h,a}}.
                                                                         \tag{3}
$$
Its factors are units at the chosen $q$-place. Their individual residues are $a$ with the same split orientation, hence $\overline{W_G(q)}$ projects to (1) in $D_q$.

For clarity on this local computation, the ordinary canonical lift in the residue disk of the downward isogenies is the horizontal étale quotient of the preceding old point, which is $P_h$ under the old splitting condition. In Serre–Tate coordinates all the downward points have parameter $\zeta_q^{u_h a}$ with $u_h$ a unit independent of $a$ after choosing a common frame for this $h$. The parameter is normalized to be one at $P_h$. In local Morita coordinates the canonical ordinary group is $\mu_{q^\infty}\oplus\mathbf Q_q/\mathbf Z_q$. The mixed subgroup is the graph of $1/q\mapsto\zeta_q^{a}$; quotienting by it changes the extension parameter by this root of unity (up to the common frame and sign). The diagonal split unit action multiplies its exponent by the ratio of the two units. Equivalently this is the usual unipotent $u/q$ computation in [Castella–Hsieh, §3.2, Lemma 3.2](https://web.math.ucsb.edu/~castella/HeegnerCycles.pdf); the ordinary quaternionic deformation has the same one-dimensional Morita factor. Since $G$ is a simple parameter times a unit in this disk,
$$
         \overline{G(P_{h,a})/G(P_{h,1})}
          =\overline{(\zeta_q^{u_h a}-1)/(\zeta_q^{u_h}-1)}=a.
$$
Changing the primitive root or the frame within one disk cancels. If labels are originally written by inverse Artin the common inverse convention is applied to (1) and (3).

## A fixed genuine non-genus unit and the full correction

Fix the second imaginary field $D$ ramified at $l$ and an auxiliary large $w$ inert in $D$ and $K$, away from all old data, as in [the non-genus construction](../notes/2026-12-12-a-fixed-non-genus-cm-reading-fails-the-first-local-norm-test-on-a-positive-density-frobenius-class-and-its-reflections-generate-almost-linear-tame-obstruction.md). Its fixed rational function $F$ has all zeros and poles on $D$-CM points and, on the original CM pairs in each component, its ratios are last coboundaries for an order-$w$ inertia element $\delta$. Their marked valuations are the differences of $hf$ for a fixed $h>0$; in the following use $h_0$ for this integer to distinguish it from the old packet label. For each label with $f_h\ne0$, select a fixed $K$-CM point $Q_h$ on the same component with $f'_h=f(v_{Q_h})$ of opposite sign or zero. This is possible since on each connected graph the sum of $f$ on positive vertices is zero, and each positive vertex has a $K$-CM lift with maximal local order at $l,w$, by the two-place alignment in the cited construction. For $f_h=0$ any fixed point on the component avoiding the divisor will do; it may be the original $P_h$. Choose the prime $w$ and the lifts so the reference fields are unramified at $w$. Put
$$
     X_h(R)=F(R)/F(Q_h),\qquad
     \Xi=\prod_h X_h(P_h)^{g_h^2 f_h},\qquad
     Y(q)=\prod_{h,a} X_h(P_{h,a})^{g_h^2 f_{h,a}}.                    \tag{4}
$$
All the fixed data are contained in one finite Galois field $M$, enlarged to contain also the fixed old norm component characters and the isomorphisms between the three CM curves. The original and reference point fields and these isomorphisms are unramified at the chosen large $w$. The field may be taken with the conditions of the non-genus construction at $l$. For $q$ split completely in $M$ and sufficiently large all the evaluations in (4) are local units at $q$ because the $D$-CM horizontal support avoids the old $K$-CM disks. For this assertion it already suffices that the finitely many fixed $P_h$ are disjoint from the fixed zeros and poles of $F$ outside finitely many places.

The exact formulas at the two places are
$$
 \begin{aligned}
       \overline{Y(q)}&=\overline{\Xi}^{\,a_q(B)-2},\\
       N_{\langle\delta\rangle}\Xi&=1,\qquad
       v_l(\Xi)=h_0\sum_h g_h^2 f_h(f_h-f'_h)>0,\\
       v_l(Y(q))&=h_0\sum_h g_h^2\left(
              \sum_a f_{h,a}^2-(a_q(B)-2)f'_h f_h\right)
                     =c_0(q+1)+O(\sqrt q), \qquad c_0>0.              \tag{5}
 \end{aligned}
$$
For the first line all the $P_{h,a}$ reduce to $P_h$ and (2) gives their total exponent. The second line uses the exact last norm of each fixed ratio and the choice of $Q_h$, with at least one $g_h f_h\ne0$. In the last line the marked evaluation formula on the $K$-points gives the displayed sum. To verify the asymptotic, $T_q(f^2)(v_{P_h})=\sum_a f_{h,a}^2+2f_h^2$. On the fixed definite module the one-dimensional systems are reduced-norm characters; since $q$ splits their fixed fields, $T_q$ acts on them by $q+1$. The orthogonal projection of $f^2$ onto their span is its mass-weighted average on the corresponding norm fiber. Every positive-dimensional cuspidal constituent has weight-two eigenvalue of size at most $2\sqrt q$ by Jacquet–Langlands and the weight-two Ramanujan bound. The old module is finite-dimensional with fixed norm, hence the errors on each state are $O(\sqrt q)$. A norm-fiber average is strictly positive whenever $f_h\ne0$. This proves $c_0=h_0\sum_h g_h^2\operatorname{avg}_{h}(f^2)>0$ and (5).

In the regular quotient of $D_q$ the exponent $a_q(B)-2$ acts invertibly. Indeed a prime divisor of $q-1$ and $a_q(B)-2$ also divides $q+1-a_q(B)=\#B(\mathbf F_q)$. At full splitting in the old field the three curves are isomorphic over $\mathbf F_q$, so this divisor disappears in the regular projection. The rotations of the single explicitly occurring $\Xi$ in (5) have the full conclusion of [the fixed-reading Kummer theorem](../notes/2026-12-12-full-kummer-rank-of-fixed-non-genus-cm-readings-over-the-entire-field-unramified-at-one-prime-with-independent-calibration-in-the-original-split-angle.md). Its proof uses only $N_\delta\Xi=1$, nontorsion, and $\delta$ arising from inertia at $w$. In particular for every finite list of sufficiently large study powers, the correction $\overline{Y(q)}$ itself attains full order at all of them simultaneously for a positive-density set of regular $q$. On each chosen full primary, raising to $a_q(B)-2$ does not diminish the order.

Finally change the *numerator* function in (3), separately for each old label $h$, to $G_h^*=G X_h^{g_h}$. Its marked old zero is still simple since $X_h(P_h)\ne0$. If the original denominator $G(P_{h,1})$ is retained, the new product is exactly $W_G(q)Y(q)$ as an algebraic number. Its residue gives the original angular product times the explicit fixed-value correction in (5). If the denominator is changed to the same new function on that branch, its additional factor is
$$
       \prod_h X_h(P_{h,1})^{\,g_h^2 (a_q(B)-2) f_h},
$$
by (2). This has exactly the same residue $\overline{\Xi}^{a_q(B)-2}$ and cancels the complete correction at $q$. Thus the original centered product has a fixed-function representation on the actual split ordinary disks, and the uncanceled numerator correction has both the positive marked energy in (5) and independently arbitrarily deep true regular Artin orders. Neither property transfers through the denominator cancellation to a nonzero component of $M(q)$ by itself. The conic and marked tangent formula at inert prime-power shells is treated separately in [the earlier optimal-embedding result](../notes/2026-12-10-optimal-embeddings-of-prime-power-conductor-and-the-marked-tangent-values-of-the-original-angular-product.md).
