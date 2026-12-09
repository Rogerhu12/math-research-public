# The physical coefficient change on the two continuous turning corrections

At the R607 lock use the two zero-end turning corrections on original material elements 1216 and 3159. Write \(z_w=w_Fz_F+w_Rz_R\), \(w_+=(33/64,1)\), \(w_-=(1,-5/8)\). The complete true-minus-reference coefficient action on \(z_w\), divided by the indicated material dual weight and by \(|w|\), has the following squared upper bounds.

| Test norm | \(w_+\) | \(w_-\) |
|---|---:|---:|
| Retained scalar weight, \(\rho=4.79154174\,10^{-10}\) | \(2.679210\,10^{-15}\) | \(8.694553\,10^{-15}\) |
| Retained scalar weight, \(\rho=2.43\,10^{-10}\) | \(2.953886\,10^{-15}\) | \(9.595336\,10^{-15}\) |
| Continuous radial complement, derivative norm | \(1.957863\,10^{-24}\) | \(4.875465\,10^{-24}\) |
| Continuous radial complement, full \(H^1\) norm | \(1.948629\,10^{-24}\) | \(4.853244\,10^{-24}\) |

These prices include the Fourier bank's operator error and the actual value potential. The criteria for combining this improvement with the signed inverse are given below. The original estimate on the complete positive / negative trial matrix is also tightened. With the same \(X\) and \(Y\) as in the [first corrected trial proof](2026-12-09-e68bc6c3-R623-two-signed-directions-after-the-continuous-turn-corrections.md), the normalized diagonal on the two rays satisfies
\[
 .00017313078168<K'[w_+]/|w_+|^2<.00022767843719,\qquad
 -.00213329954080<K'[w_-]/|w_-|^2<-.00080414406796 .
\]

There is a separate symmetric trial choice for the complete R618 bordered operator. In both orientations choose the same scalar normal field \(U=X^{\rm field}\) with identically zero low parameters, gauge multipliers and control/phase coordinates, then add the same \(z\). This particular trial gives
\[
 .00017326609518<K'_{U}[w_+]/|w_+|^2<.00022754312369,\qquad
 -.00212738647873<K'_{U}[w_-]/|w_-|^2<-.00081005713004 .
\]
Both trial choices keep the original high fields and both genuine polar Dirichlet solutions. For the latter complete Schur identity use \(r_U=F-J(U+z,0)\) and \(s_U=C-(U+z,0)^*J\) in \(S=K'_U-s_UJ^{-1}r_U\). In particular its material scalar input and test residuals coincide by symmetry of the scalar form. The normal residual carries the high-minus-low cut-mean, amplitude and phase observations. The transposed residual carries the scaled metric, frozen curvature and compact-control actions on the high-minus-low field. Both gauges of \(z\) are exactly zero because it vanishes at both outer cuts and the amplitude latitude. These identities impose no vanishing condition on the original residual borders. Neither of the displayed trial tests by itself gives the sign of the complete Schur form.

## Same-point geometry, including the value potential

The two full original time elements are [4.671310536100069,4.671747381466759] and [6.230376695139549,6.231251130093033] in round-to-nearest display. Both are in the constant-cutoff region \(\chi=1\) and outside the compact-control pulse. Their literal endpoint data and the true turning intervals are those of [the original corrected trial](2026-12-09-e68bc6c3-R623-two-unshifted-meridian-responses-and-continuous-turn-corrections.md). Use the R608 complete six-jet ratios and all 582 allowance rows. Within each element split at all allowance endpoints, take the minimum over the rows that cover the whole subinterval, and multiply by the corresponding elementwise maximum ratio. Take the maximum on the whole element separately for every slot. These are the old-metric orthonormal derivatives of the actual \(t-s+L\) increment. The previous [R614 physical producer](2026-12-08-e68bc6c3-R607-whole-positive-input.py) identifies the ratio and allowance arrays by their full SHA-256. Here the intervals include both sides of each actual root.

The value, two first derivatives and angular Hessian entries on the south are bounded by \(1.530\,10^{-12},1.371\,10^{-12},9.956\,10^{-13},2.019\,10^{-10}\). On the north they are bounded by \(2.068\,10^{-12},2.344\,10^{-12},1.154\,10^{-12},1.016\,10^{-10}\). The actual north radial Hessian increment can reach the much larger bound \(8.951\,10^{-5}\) on the containing material element. Use the exact coefficient \(G=J(M^2+KW)/C\) to avoid introducing it into the angular error.

For \(W_0=.612,\ c_0=.242,\ J_0=W_0^{-3/2}\), use the common bounds \(|X|<8.217,|M|<1.476,|C|<12.252,w<1.726\), \(|p|/w<1.54,|a|/w<.72\) of the complete real field. Both original closure pieces have \(w>.898\). The physical initial and R539 real boxes give \(|K_b|<10.1,W_b<7.1\) there. The bare scalar defect of the original R497 field satisfies \(|F_b|<1.886\,10^{-9}\). With \(|\delta\eta|<8.449\,10^{-13}\) the log-conformal change has \(e^{2|\gamma|}-1<2.00001(1.2351)|\delta\eta|,\ |\gamma'|<24.2|\delta\eta|,\ |\gamma''|/w_b^2<2502|\delta\eta|\). Substitute the six measured jets in the full R559 frame formula. In particular the angular Hessian change includes the \(\gamma' w_b^{-1}(|p|/w_b+|\delta p|/w_b)\) term, and the mixed Hessian includes its angular counterpart. This gives \(dW<(1.475,1.905)\,10^{-11}\) and \(dC<(2.646,1.643)\,10^{-10}\), in south / north order.

Use \(dJ\le 1.5dW/W_0^{5/2}\). For the principal channels take \(J_0 dC+|C_b|dJ,\ J_0dM+|M_b|dJ\), and
\[
 |X_b|dJ+\frac{J_0}{c_0}\big[(2|M_b|+dM)dM+
     dK(W_b+dW)+|K_b|dW+|X_b|dC+|F_b|\big].
\]
This follows by subtracting \(X_b C\) in the angular numerator and using the original signed identity \(X_bC_b-M_b^2-K_bW_b=F_b\). The fourth channel splits into the difference of \(2w^2KJ\) and \(3w^2JF/W\). Since \(w^2K=-u'\), the first cost uses \(2J_0|\gamma''|+2w_b^2|K_b|dJ\). The second acts once on the entire compactly supported field \(z_w\). By the [global physical multiplier bound](2026-12-09-e68bc6c3-R623-native-cubic-defects-and-the-continuous-turning-pressures.md) its full unweighted dual norm is at most \(13281(1.220\,10^{-15})\|z_w\|_{H^1}\). This global argument applies because the zero-end corrections extend continuously by zero.

Add the exact four original multiplication allowances from the one southern and five northern covered native rows. Multiply each principal pair by the measured radial/angular component norms in the existing correction files, before taking squares. The two elements have disjoint interiors. For the derivative-only complement the angular weight is \(1062(.061151)h\); the full-\(H^1\) version may take its minimum with one. Both use \(.061151h\) for the value. The weak value multiplier converts a whole radial-derivative norm using the largest material element over the entire meridian. The computation retains all slot norms separately. For \(K'\), the two old signed four-by-four local arrays are reused; the coefficient-change terms alone are replaced by the new bounds. The second choice \(K'_U\) uses \(B_b(z_i,U_j)+B_b(z_j,U_i)\), its own original scalar trial diagonals and its zero trial parameter coordinates. The smooth weak source, both moving roots and the two true pressures enter as in the first corrected proof.

## Action of the encoded signed difference

In the [four-source ordered inverse](2026-12-09-e68bc6c3-R623-ordered-material-inverse-on-the-two-turning-pressures.md) the four passive columns are the two original turning pressures, followed by those same two pressures with their retained corrections. For \(w=(a,b)\), the column \(d_w=(-a,-b,a,b)\) measures the rounded retained representation of the negative reference action on \(z_w\). In the original exact eight-dimensional upper form use \(-U[(0,d_w)]\) and \(U[(d_w,0)]\) before dividing by \(|w|^2\). The resulting signed self-reactions satisfy
\[
 3.04032597\,10^{-12}<\langle d_+,B^{-1}d_+\rangle/|w_+|^2<
 3.04679455\,10^{-12},
\quad
 9.05690751\,10^{-12}<\langle d_-,B^{-1}d_-\rangle/|w_-|^2<
 9.06835136\,10^{-12}.
\]
The complete physical operator includes both its parameters, constraints and natural caps. Sixteen signed bilinear intervals on the two original coordinates and both differences were obtained by polarization, in both row orientations. These are estimates for the literal encoded columns. The older componentwise arithmetic charge for replacing them by the exact weak rows still gives squared normalized costs .001355 and .002612.

The retained local coefficient estimates in the first table hold for their indicated directional weights. To adjoin a new uncertain source in that full weight to the same signed eigenvalue comparison one must also charge the additional exceptional matrix. The computation first rebuilds the original fourteen-coordinate symmetric lower matrix from both terminal receipts, eliminates the four physical ports and both witnesses, and checks exact rational equality with every original entry of \(U\). It then subtracts \((2.1\,10^{-6}/35)I\) on the two witness coordinates while retaining the original row-sum bound on their off-diagonal uncertainty. This particular uniform lower matrix fails the positive two-witness test. Consequently the encoded interval alone and the original any-source field weights cannot be combined by simply reusing that matrix. A signed-corner bound or a smaller directional debit provides a separate test. The two representative turning terms already canceled in the material residual \(b-B_bX\); the only new encoded scalar input here is \(d_w\).

[Consumer](r508_physical_material_integral/r623_physical_correction_and_passive_differences.py) da12e572f23204d553d903f79a8b271e6a2f6867 and [workflow](https://github.com/Rogerhu12/math-research-public/blob/94ca7e4b41820a35117d0122191ca65dc42c86fa/.github/workflows/exact-nearby-e68-r623-measured-turning-corrections.yml) 94ca7e4b41820a35117d0122191ca65dc42c86fa completed as run 48266868416, job 148174418153. Archive 16265259848 has ZIP SHA-256 2ca124fa7ad78a9257b5a737f3287a6d224b1eddaa04bd0a60a779ecb68a3a7f and JSON SHA-256 de68f2bb5cae2a258fa6fca04ef6079291d1a44a93463050470eb8d1692078ed. The actual pull reached c133538746bc933f61c3fca5a8afe7ef57184866 at 09:04:00.958350743 UTC on 2026-12-09. It read the unchanged root and topic rules b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.
