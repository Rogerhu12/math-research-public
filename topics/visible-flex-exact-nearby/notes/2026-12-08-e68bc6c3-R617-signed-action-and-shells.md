# Signed radial action and the complete matching estimate at lower angular cuts

At the explicit R607 lock, the infinite matching compression of the [effective matching theorem](2026-12-08-e68bc6c3-R617-effective-matching.md) satisfies the following estimates. The cut \(H=2^{48}\), the two halfweights, the full positive wings, and the R609 labels are the ones in that theorem. Keep \(O=\{|j|\ge L:d_j>T\}\) and \(E=\{|j|\ge H:d_j\le T\}\), with \(d_j=|j|\operatorname{dist}(|j|\alpha+b/|j|,\mathbb Z+\tfrac12)\). Retain the independent slow and fast complementary root traces before eliminating both polar graphs. Counts include zero and are uniform over the full R612 interval for \(b\).

| \(L\) | Inner cut \(k\) | \(T\) | Inverse norm below | Finite magnitudes at most |
|---:|---:|---:|---:|---:|
| 170000 | 11200 | 668 | 8.760918 | 198378 |
| 172000 | 11200 | 605 | 8.551242 | 197708 |
| 175000 | 12200 | 548 | 8.771215 | 198292 |
| 175000 | 12200 | 600 | 4.799189 | 200506 |

The two orientations include all intermediate angular orders. The remaining finite optical Schur matrix, its coupling to the R618 material/phase block and the strong nonlinear image remain independent obligations.

## The real radial factor

Use the [16 signed tapes](2026-12-08-e68bc6c3-R617-reflected-ad-receipt.json), the true physical clock, and the point where each real action starts in R612. With inward time \(t\), write \(q=-w^2K,\ z=\sqrt q,\ A(t)=\int_0^t z,\ T_q(t)=\int_0^t A q''\). The equality \(Aq'-(2/3)q^{3/2}=T_q\) follows by differentiation and the simple root. Thus the potentially large positive derivative square cancels against the model pole before taking absolute values. With \(x_q=3T_q/(2q^{3/2})\) and \(\epsilon_e=\pm1\) for the two time orientations, the coefficient after removing the separately estimated raw third jet satisfies
\[
 P-\frac5{36A^2}=\frac5{36A^2}(2x_q+x_q^2)-\frac{q''}{4q^2}-\frac{\epsilon_e Hq'}{4q^2}+\frac{B}{q}.
\]
Intersect this enclosure with the independently evaluated signed column \(P-5/(36A^2)\) on each cell. All factors use the same time interval.

Along the two characteristics use \(k_\pm=\exp(-\int_e^\tau H\,d\tau)\). Integrating the opposite bare foot along the first gives \(Z=\int_0^t z k_{\mathrm{opp}}\) and bare normalized curvature endpoints \(F_\pm\) separated by \(6Z/\bar Q_e\). This follows from the two velocities differing by \(2z/Q\) and the curvature transport Jacobian \(Q k_{\rm opp}/\bar Q_e\). The midpoint is unrestricted. For \(f=H_e\circ\Phi_e^{-1}\), the near angular pole divided by \(5/(36 A^2)\) in the common material normalization has factor
\[
 k_+ k_- (A/Z)^2
 \frac{f'(F_+)f'(F_-)}{\bigl(\fint_{F_-}^{F_+} f'\bigr)^2}.
\]
Indeed \(r_\pm=k_\pm f'(F_\pm)/\bar Q_e\) and the physical half-displacement is \(\lvert f(F_+)-f(F_-)\rvert/6\). The two signed exponents and the integrated \(Z\) use the full cell intervals with the uniform cumulative cap .259.

Put \(u=3Z/\bar Q_e\), \(m\le f'\le M,\ |f''|\le B_1,\ |f'''|\le C_1\) from the true R616 curvature derivative bounds by inverse differentiation. If \(e\) is the average of the two endpoint derivatives and \(d\) their half-difference in modulus, \(d/e\le d_0/(m+d_0)\), \(d_0=\min(B_1u,(M-m)/2)\). The middle average \(a\) differs from \(e\) by at most \(\min(B_1u/2,C_1u^2/3)\), by the Lipschitz and trapezoidal integration inequalities. To bound \(e/a\), symmetrize \(f'\) about the midpoint. The result is at least \(\max(m,e-B_1s)\) at distance \(s\) from an endpoint. Integration and maximization over \(e\ge m\) give \(e/a\le(1+\sqrt{1+2B_1u/m})/2\). Intersect with the preceding derivative and global slope bounds. This encloses \((e^2-d^2)/a^2\) without assuming any sign of \(f''\).

The [decimal interval consumer](r508_physical_material_integral/r607_signed_action_mass.py) uses 60 digits with outward neighbors, verifies the sixteen tape hashes and clock, and integrates each actual closed cell. The regular part of the cosecant is bounded using its finite remainder before the first half-period and its distance from the opposite root afterwards, as in the effective matching proof. The independent root power estimates cover the initial .0008 on each side. The southern exterior unweighted and \(z^{-1/2}\)-weighted prices are \(710.428867,\ 1349.645396\), with separate positive and negative unweighted parts below \(538.208614,\ 609.018818\). The northern signed enclosure is wider. Use its earlier proven positive exterior bounds \(1336.516952,\ 6682.584760\). Add the four [root terms and actual third derivative](2026-12-08-e68bc6c3-R617-real-potential-mass.md), including the narrow-sleeve acceleration. The full masses satisfy
\[
 \int\|\ell U\|_\infty<2149.367929,\qquad
 \int\|\ell U\|_\infty z^{-1/2}<8826.157925,\qquad
 \int_S\|\ell U\|_\infty z^{-1/2}<1902.
\]
The southern estimate permits the entire third-derivative price there. The global estimate charges it once. Run 48112647901, job 147641595616, artifact 16190704822, ZIP SHA256 17cb3cc086bb2133f5e44b9ea82eef8403d110cc095f33d5b0601d6e5c81d598.

## Exact ordered propagator on angular shells

Let \(X=1.21582^2(2150)\), \(Y=1.21582(8827)\) and \(Y_s=1.21582(1902),\ Y_n=Y-Y_s\). For a shell edge \(n\) the low leakage bound of the effective matching theorem gains a factor \(\sqrt{\min(1,.0015n)}\). Its low geometric sum over \(0\le |m|<n\) has a factor \(1-e^{-2d_{\max} n}\) in the squared norm, \(d_{\max}<.000749447\). Both signs are covered by the original multiplicity factor. Write the resulting upper bound as \(e_n\). Take integer boundaries \(1,4,16,64,256,1024,2048\), then increments of 1024 and the final \(k\). For adjacent edges \(a<b\), the free propagator on that shell has norm at most \(1/(3a)\). The exact middle Green operator, when normalized by \(\sqrt{z_s z_t}\), costs \(\min(96.086,g_a/a)\), where \(g_a=\min(19.349,6.922+54000/a)\). Charge the zero mode separately. Thus
\[
 x=e_1+\sum e_b/(3a),\qquad y=96.086e_1+\sum e_b\min(96.086,g_a/a).
\]
On the remaining modes \(m\ge k\), refine the two-insertion integral according to the halves of the two times. The [physical primitive proof](2026-12-07-e68bc6c3-R580-two-material-primitives.md) factors its graph estimate into one strong and one primitive gain. The [actual R607 half comparison](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md) multiplies each southern or northern strong/primitive bound by the same respective factors \(R_1,R_0\). With the current common angular coefficients of the effective matching theorem, the material gains before these factors are at most \(6.646966,2.180194\) for the two strong halves and \(6.088851,1.923981\) for the primitive halves. Using their directed products in either ordering gives the valid positive majorant with relative prices \(1,.329,.104\) in the southern square, cross rectangle, northern square. Consequently put \(Y_2=Y_s^2+.658Y_sY_n+.104Y_n^2\). At fixed total this polynomial increases with its southern share. Its positive coefficients also give the stated bound when the true total is smaller. The time ordering contributes one half after symmetrization of this majorant. Both projection directions use the same estimate.

Replace the original three edge bounds by
\[
 \bigl(X^2/(6k)+Xx,\quad X/(3k)+x,\quad Yy+g_kY_2/(2k)\bigr)
\]
at the lower cut. At \(H\) one can retain the original three larger bounds. The two-orientation resolvent identity, fractional correction, full northern adjoint and double-cap products then apply directly. The ordinary-square first absolute price uses the new \(X\). At \(L=170000\) the ordered remainder is \(<1757.849\), the normalized ordinary perturbation is \(<.951303\) and the exceptional Schur margin is \(>.120417\). The [directed checker](2026-12-08-e68bc6c3-R617-signed-action-shells.mjs) also counts the sparse border by exact congruences. The original emitter accepts the new \(L,T\) as arguments and identifies every retained finite row for further signed computation.
