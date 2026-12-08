# All remaining material equations at the locked 47-meridian solution

Let \(A\) be the solution of R590. The physical rotation is exactly \(\alpha_{1693}\), and all its 47 material meridian equations vanish, including the two original raw polar graphs. Here the angular index \(j\) stands for physical frequency \(3j\), the column \(\kappa\) includes the frozen baseline, and the norm is the dual of material \(H^1(d\tau\,d\theta/(2\pi))\).

## Parameters at the common zero

Reapply the estimates of R590 at its own zero. For an upper bound \(X\) on \(|\xi_*|\), each signed trial norm, its nodal and zero-node defects, the mean/amplitude column and its lift are affine upper bounds in \(X\) by the two signed responses. Keep the Jacobian, shell-column and quadratic-remainder bounds on the entire original parameter rectangle. The checked formula for the difference \(V\) between the actual zero and the explicit trial gives \(E\le H+V\), where \(H\) is the trial norm. R588 then gives the improved \(X'=(2.535\,10^{-10}+31.509222160E)/.00517906290\). Apply these inclusions eight times beginning with \(X=2.307967047\,10^{-7}\). Component projection of the trial and the same \(V\), including the original \(\kappa_b\), gives
\[
 |\xi_*|<2.207084287\,10^{-7},\qquad E_*<2.823182465\,10^{-11},
 \qquad|\delta\eta|<1.387515918\,10^{-12},\qquad
 |\kappa|<8.698456797\,10^{-12}.
\]

## Both complete cap outputs

Use the cut \(L^2\) upper rows of R590, already including the full recovery factor. In the R562 nonlinear chart take \(m=46,\ n=138,\ N=141\). The R570 signed baseline unnormalized slope gaps are \(1.145\,10^{-16},6.979\,10^{-19}\). The new trace changes in \(\mathcal A_{1.01}\) are \(<1.097152\,10^{-7},2.285239\,10^{-7}\). The relative changes of the nonlinear primitive multiplier are \(<.001211,.000144\). The first 47 coefficients of the *actual* primitive vanish. Projecting the factorized slope equation into those coefficients, bounding the remaining divided derivative by \(1/141\), then absorbing the low part, gives the full nonlinear estimates below. \(H\) denotes the physical difference in slopes and \(\mathcal D H\) its raw primitive, including the original cut measure and the actual northern radial scaling.

| Full Wiener bound | South | North |
|---|---:|---:|
| \(\|H\|_{1.01}/w^2\) | \(7.138424\,10^{-11}\) | \(9.401416\,10^{-11}\) |
| \(\|H_\theta\|_{\exp(.005)}/w^2\) | \(1.010\,10^{-8}\) | \(1.326\,10^{-8}\) |
| \(\|\mathcal D H\|_{1.01}\) | \(5.409824\,10^{-15}\) | \(1.278277\,10^{-15}\) |

At weight 1.04 multiply each trace change by \((1.04/1.01)^{46}\). After addition of the original wide shapes \(.002218,.001579\), both shapes stay below .00223. The R562 complete wide primitive bound .025 applies.

## Real weak source and differentiated tails

Write \(\omega_J=(1+9J^2)^{1/2}\). The R567 integration by parts in the actual material equation gives the three coefficients \(4+64/\omega_J,\ [13.261(1.454)(1.27)+600\sqrt{11.971}/\omega_J]/16,\ 12.1\sqrt{11.971}/\omega_J\). Apply their Euclidean norm to \(E_*\), and restore the baseline auxiliary separately. The R506 all-angle reference forcing above 46, including the full radial covering, costs \(8.441\,10^{-13}\). The compact control at fixed field and its held shape cost \(X(.00494)(1.725)^2\sqrt{.0142}/\omega_J\). At the two cuts the boundary terms produced by the integration by parts contribute \(1.000008\sum w_i^2(.604\,p_i+.012\,a_i)/\sqrt{\omega_J}\) in terms of the actual first two cut rows; add both complete raw primitives. At \(J=47\) the field and two columns together cost \(1.437633\,10^{-10}\), the additional original auxiliary costs \(1.296\,10^{-14}\), the compact control costs \(2.742\,10^{-12}\), and the complete boundary price is \(1.155\,10^{-13}\). Direct addition before rounding yields
\[
 \|P_{j\ge47}\mathcal N(A)\|_{(H^1)^*}<1.474776\,10^{-10}.
\]

For stronger tail norms continue the actual degree-46 difference over each of the nine R567 strips with factor \(\exp(46|\Im(3\theta)|)\). Price the explicit shell and its angular derivatives only where its support meets a middle interval. On all 96 middle and \(2\times240\) outer intervals expand \(F=XC-M^2-KW\) and the exact changed first fundamental coefficients as in R567. The original R497 numerator uses all its directed Möbius coefficient bounds. The widest physical strip has width \(>.07158571\) and \(\Re W>.37667\). The fixed auxiliary contributes its own width .07158, its actual multiplier bound above, and the R567 bound 66. For each index take the minimum over the material contour estimates, add the frozen term, then add the smaller of the sharp and wide cap prices. The trace factor is \(1.000008/\sqrt{2\omega_J}\). A loss of \(s\) means multiplication of *each* angular coefficient by \((1+9j^2)^{s/2}\) before taking the physical weak norm. The weights times the exponential majorants decrease over these tails.

| \(J\) | Complete weak tail | One angular loss | Two angular losses |
|---:|---:|---:|---:|
| 256 | \(5.334\,10^{-12}\) | \(4.096\,10^{-9}\) | \(3.146\,10^{-6}\) |
| 512 | \(7.734\,10^{-19}\) | \(1.188\,10^{-15}\) | \(1.825\,10^{-12}\) |
| 1120 | \(2.553\,10^{-23}\) | \(8.576\,10^{-20}\) | \(2.882\,10^{-16}\) |
| 2049 | \(2.830\,10^{-39}\) | \(1.740\,10^{-35}\) | \(1.070\,10^{-31}\) |

The complete higher equations still require a correction. To replay the numerical bounds, pass the JSON containing the recovered rows from the R590 program to the checker below. Its required inputs are the original signed cap bounds, coefficient tables and the stored R497 balanced strip comparisons. No new scalar production is involved.

[Same physical solution](../results/R590-forty-seven-complete-material-meridians-at-the-physical-rotation-lock.md) · [Directed checker](2026-12-07-e68bc6c3-R590-remaining-material-equations.mjs) · [Material norm, endpoint terms and wide strips](2026-12-07-e68bc6c3-R567-whole-remaining-source.md)


## Eight jets on the complete original material cylinder

All entries below are strict upper bounds at the same R590 \(P46,\alpha_{1693}\) root. They use the original R497 metric \(g_b\) and its clock, with the frozen scalar state starting 27cddcefea and clock 86e3bde8. The entries are \(v,\ v_\tau/w_b,\ v_\theta/w_b,\ (\nabla_{g_b}^2 v)_{ss,s\theta,\theta\theta},\ v_\tau/w_b^2,\ v_\theta/w_b^2\) for each indicated increment. The solved \(z\) has physical angular degree 138. Its separately displayed held profile has degree nine. Therefore each row can be continued into a material angular strip with its own Bernstein factor.

| Increment | Value | Radial slope | Angular slope | \(ss\) | \(s\theta\) | \(\theta\theta\) | Radial slope over \(w_b^2\) | Angular slope over \(w_b^2\) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \(z\) | 3.672288e-10 | 1.171271e-6 | 9.838563e-7 | 2.356962e-5 | 2.216930e-5 | 2.062575e-5 | 6.295211e-6 | 5.287921e-6 |
| \(\xi d_1A_3\) | 5.981957e-12 | 1.107690e-9 | 1.287583e-12 | 2.053933e-7 | 2.387500e-10 | 2.836627e-10 | 7.010694e-10 | 8.149258e-13 |

The [Q160 reduction](2026-12-08-e68bc6c3-R590-complete-material-jet-prices.mjs) consumes the closed 96+240+240 row output of the [R590 continuation](2026-12-07-e68bc6c3-R590-physical-rotation-on-forty-seven-meridians.mjs), with energy ceiling \(3.2\,10^{-11}\), strong factor 1.18 and full forcing on group 56. It takes the inverse radius on each original middle group and the outward lower exponential from each old polar cut before maximizing the last two entries. Everywhere \(w_b>.00973327\). The separate pulse uses \(|\xi|<2.207085\,10^{-7}\), \(\|d_1\|_\infty\le(7/2048)^2,\ \|d_1'\|_\infty\le7/2048,\ \|d_1''\|_\infty\le1,\ w_b>1.58,\ |u_b|<.4\) on its support. For \(\gamma=\xi d_1+g\,\delta\eta\) use \(|\delta\eta|<1.387516\,10^{-12}\) and the original metric column. On the entire cylinder one obtains
\[
 |\gamma|<4.292012\,10^{-12},\qquad
 |\gamma'|/w_b<4.968777\,10^{-10},\qquad
 |\gamma''|/w_b^2<9.187825\,10^{-8}.
\]
