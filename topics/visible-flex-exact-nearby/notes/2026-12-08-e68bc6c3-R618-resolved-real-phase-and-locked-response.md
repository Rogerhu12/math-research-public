# The original material control after resolving both real feet on angular arcs

At the [explicit rotation lock](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), write \(B\) for the R608 meridional derivative, \(g\) for the original compact metric control, \(\ell,d\) for the actual variation of the rotation number, and \(S=d-\ell B^{-1}g\). The sign uses the shooting convention of [R618](../results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md). With both true Poisson maps, all radial modes in \(H^1\) on angular orders \(0,\ldots,354\), \(16\eta,\kappa\) and the two gauges, we obtain
\[
 |S|>.0047141229,\qquad
 \|B^{-*}\ell\|<43\,424\,000,\qquad
 \left\|\begin{pmatrix}B&g\\\ell&d\end{pmatrix}^{-1}\right\|<1.228\,10^{10}.
\]
For the actual unaugmented Gauss source and its genuine gauges at the lock, with zero phase source, the response satisfies
\[
 |\delta\xi|<2.635\,10^{-8},\qquad
 \|x\|_{H^1\times\mathbb R^2}<5.233\,10^{-8},\qquad
 \|(x,\delta\xi)\|<5.859\,10^{-8}.
\]
Thus \(|\xi_*|+|\delta\xi|<1.964\,10^{-7}\), inside the original \(|\xi|\le2.171\,10^{-7}\) family. These are linear bounds at the lock. A nonlinear correction requires its own strong estimates and the remaining angular coupling.

## The density of the phase derivative

Keep the 4096 angular centers and all original signed polynomial coefficients in the R618 adjoint construction. Subdivide each angular sampling interval into four equal arcs and each common interior time interval into two. On each rectangle enclose the physical coefficients of \(h_\tau,h_\theta,h\) against the same three parent centers. The real squared label correction on both true feet belongs to \([.98628,1.01392]\) by the [two actual return derivatives](2026-12-08-e68bc6c3-R618-real-return-density.md). The factor multiplying the physical variational formulas is \(3(H_0'(g)g_X)^2/\pi\) times this correction. The arc calculation uses the true interval for \(g\) and for \(g_X\), the original Fourier coefficient enclosures and metric time intervals for the entire rectangle. It keeps the two root pieces of length bounded by \(1.31\,10^{-11}\) each. The original moving-root and metric covectors remain in the endpoint and scaled-parameter accounts of R618.

For component \(k\) and parent P6 element \(i\), let \(E_{ik}\) be the sum of the time lengths times the normalized angular means of the **squared** rectangle radii, measured from the old signed center. Either this enclosure or the previous one is valid for the same covector. Take their smaller upper bound separately for each component and cell, then sum \(E_{ik}/W_{ik}\) with the [installed common weights](2026-12-08-e68bc6c3-R618-common-weights-and-polar-source.md) at \(\mu=4.79154174\,10^{-10}\). The same measure and uncondensed radial functions occur in both estimates. The previous density ledger on every component and cell is independently recovered within its stored rounding allowance. The original radial and Fourier projection errors remain in the adjoint estimate.

| First element | End (exclusive) | Common time intervals | Upper sum | Artifact |
|---:|---:|---:|---:|---:|
| 1216 | 1702 | 2260 | 71387.284927 | 16198549766 |
| 1702 | 2188 | 2581 | 14963.997229 | 16201760735 |
| 2188 | 2674 | 3049 | 2308.868109 | 16200142723 |
| 2674 | 3160 | 3591 | 21922.255569 | 16202060115 |

With an additional factor \(1.0000001\) after taking the square root the density error is below \(332.539364\). The common weight member SHA-256 is 3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231 in all four independent jobs. [Angular and time calculation](r508_physical_material_integral/material_terminal_real_label_density.py) · [Four original jobs and archived cell components](https://github.com/Rogerhu12/math-research-public/actions/runs/48133135976).

Substitute \(332.539364\) for \(720.780902\) in the adjoint diagonal of the common-weight comparison. Retain the signed weak coefficient discrepancy \(5.2720231\), the regular and ordinary residuals of both transposed trials and both zero-trace bubble residuals including the direct term .020336729. Keep the calibrated scaled-parameter multiplier bounded by .029194208 and its full independent residual. The resulting diagonal root is below \(345.951078\). The resulting upper bound on the feedback, in absolute value, is
\[
 (3.479143\,10^{-6}\cdot345.951078+
     1.652996\,10^{-6}+1.602664\,10^{-6}+8.901\,10^{-9})(1.0000002).
\]
The signed direct control has magnitude \(>.00592100105\). This gives the stated bound for \(S\). For the adjoint ordinary inverse norm, use the residual diagonal with factor \(\sqrt{\mu/\rho}\) at \(\rho=2.43\,10^{-10}\), divide by \(\sqrt{2.442279\,10^{-10}-.49\rho-2\,10^{-15}}\), then add \(4094536292(1.012397\,10^{-7})+6.754583+.029194207(532.702421)\). This is below \(43\,424\,000\). The two positive rows of the resulting norm comparison for arbitrary physical and phase data have entries \(4094536292+.436576\,t,\ .436576/|S|\) and \(t,\ 1/|S|\), respectively, where \(t=43424000/|S|\). Their Frobenius norm is below the displayed joint inverse bound. A unit phase datum alone costs less than \(231.464\).

## Response to the measured Gauss source

First keep every unsigned charge of the preceding physical source comparison, including the auxiliary removal and the original three-band force norms. Substitution of the new adjoint diagonal alone gives \(|\delta\xi|<2.79152\,10^{-8}\) and total response \(<6.21296\,10^{-8}\).

For the sharper result let \(e_\kappa\) be the unit auxiliary coordinate and \(b_\kappa=B e_\kappa\). In the reanchored physical normalization the complete affine auxiliary has only its fixed value row, with zero caps, zero gauge rows and \(\ell(e_\kappa)=0\). These identities include its constant angular term. For a trial field with signed auxiliary coordinate \(\kappa_*\), removal of that auxiliary changes the augmented source by \(-\kappa_* b_\kappa\). Therefore use \(a'=x_5+P L-\kappa_*e_\kappa\) as trial for the source with the auxiliary removed. The retained residual agrees exactly with that for the augmented source before removal. The trial norm increases by at most \(7.223\,10^{-20}\). For the alternative complementary estimate that starts with the measured unaugmented weak residual, add \(1.533(4.329382)(7.223\,10^{-20})\) to its previous \(1.899809\,10^{-15}\). This pointwise-in-control argument preserves the separately measured actual versus reference action on the original unshifted \(s_N\), where the complete unit column difference costs \(2\,10^{-5}\). [True auxiliary column](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) · [Reference application](2026-12-08-e68bc6c3-R607-frozen-column-source-comparison.md).

For the genuine original volume forcing use the two localized measurements on shared physical angles. From the old total squared charge deduct only certified **lower** bounds on the old deterministic shares on the two time windows, then add the new upper bounds. The complete force costs \(1.947425\,10^{-13}\) at \(\mu\) and \(2.494620\,10^{-13}\) at \(\rho\). [Two signed local replacements](2026-12-08-e68bc6c3-R607-shared-angular-force-windows.md) · [Two-window receipts](https://github.com/Rogerhu12/math-research-public/actions/runs/48131352639).

The remaining ordinary volume charges sum to \(<2.206065\,10^{-18}\) by summing the positive terms of the preceding true-weight comparison with the auxiliary treated as above. All other regular terms retain their \(7.129289\,10^{-15}\sqrt{\mu/\rho}\) price. The separate original cap terms remain \(3.287105\,10^{-14}\) and \(4.233691\,10^{-14}\) at \(\mu,\rho\), respectively. The retained error bounds are then \(3.355244\,10^{-13}\) and \(4.433293\,10^{-13}\). After adding the complementary square \(306Z^2/.0998\) the two diagonal roots are below \(3.516373\,10^{-13}\) and \(4.556458\,10^{-13}\).

Consequently \(\|B^{-1}f\|<4.08206\,10^{-8}\) including the two genuine gauge residuals \(<2.241\,10^{-20}\), their ordinary inverse, the projected polar lift, five trial norms and auxiliary coordinate. In the [source-specific phase comparison](2026-12-08-e68bc6c3-R618-five-trial-original-control-response.md) keep the signed five-control price \(4.420258\,10^{-21}\), the conservative \(600\|PL\|\), the old ordinary price \(1.105\,10^{-17}\), and the independent parameter/port estimates in full. The numerator is \(<1.24210\,10^{-10}\). Divide by \(|S|\) and use the certified original pulse response \(\|B^{-1}g\|<.436576\) to obtain the stated field-plus-parameter and original-control bounds.
