# R618. The complete original-control meridional phase system at the explicit rotation lock

At the [explicit R607 solution of the phase equation](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), let \(B\) be the compact type-fixed [R608 meridional Jacobian](R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md). Adjoin the **original** control \(\delta\xi\), whose log-metric and held-field directions are \(d_1,d_1A_3\), and the derivative of the true conjugated mean rotation in cycles. The resulting operator and its scalar Schur complement satisfy
\[
 {\cal M}=\begin{pmatrix}B&g\\ \ell&d\end{pmatrix},\qquad
 -.009818896< S=d-\ell B^{-1}g<-.00266650449,\qquad
 \|{\cal M}^{-1}\|<5.034\,10^{10}.
\]
The norms use all material orders \(0,\ldots,354\) with arbitrary radial \(H^1\), Euclidean coordinates \((16\delta\eta,\delta\kappa,\delta\xi)\), the dual field norm, both gauge rows and the phase coordinate. Both polar maps, their mean components and the north homothety enter \(B\). Both turning circles enter the phase row. Exterior angular feedback and the nonlinear Gauss equation remain open.

## Direct phase and material columns

Fix the northern physical foot label along each characteristic. Reflection combines the two legs with the \(3/\pi\) physical-angle-to-cycles factor of the [true phase density](../notes/2026-12-08-e68bc6c3-R613-true-phase-density-on-the-physical-cylinder.md). The pulse occupies 17 elements away from the roots and polar cuts; its direct endpoint terms vanish. The [direct calculation](../notes/r508_physical_material_integral/material_terminal_true_direct_control.py) uses both the held-field and metric derivatives in the characteristic speed. Its singular curvature coefficient is \(K_1=\mathrm{Jac}\,\sqrt W/(2w\sqrt{-K}\,C)\), where \(\mathrm{Jac}\) is the Jacobian in the fixed physical foot coordinate. On every common time box \([l,r]\) it encloses \(\int K_1d_1''\) by intersecting direct integration with
\[
 k_0[d_1'(r)-d_1'(l)]+\int_l^r(K_1-k_0)d_1'' .
\]
Take \(k_0\) at the same angle; apply the true squared label weight after time integration. The chart, metric and coefficient clocks, directed Fourier radius, angular interpolation and 2,271 time boxes give
\[
 -.006682817986<d<-.005802581035904 .
\]
[Direct phase run](https://github.com/Rogerhu12/math-research-public/actions/runs/48101883093), job 147603101671, artifact 16184753645.

For the PDE column \(g\), the [material comparison](../notes/2026-12-08-e68bc6c3-R608-original-control-material-difference.md) cancels the radial Hessian by substituting \(X=(M^2+KW+F)/C\) on the support, keeping the remaining true weak Gauss functional. Its three ordinary density errors are \(<1.54279,1.16370,2.47259\) times \(10^{-11}\), with a further weak error \(<1.47\,10^{-14}\). Cubic-bank and profile errors enter separately. Both cut and gauge rows vanish.

## Two-sided physical trials

Let \(p_0,q_0\) be the original degree-six normal pulse and transpose phase trials, \(p_S,p_N\) the two normal mean-load trials, and \(q_\eta\) the transpose trial for \(e_{16\eta}\). The three new trials use the existing nodal factors and all internal coefficients. The [eight-column reconstruction](https://github.com/Rogerhu12/math-research-public/actions/runs/48090913784) stores the common 4,120 nodes, both halves of all five bubble coordinates per element, both scalar coordinates, the uncondensed action and the two independent gauge residuals. Add incident endpoint covectors before taking a dual norm, including the shared meeting node. For the radial complementary tests, use the true signed time primitive of the value row in combination with the radial flux; subtract its degree-five projection. The [sixteen disjoint pieces](https://github.com/Rogerhu12/math-research-public/actions/runs/48102029138) cover every element from 0 to 4118. The resulting reference complementary derivative-dual errors on \(p_S,p_N,q_\eta\) are \(<2.921540\,10^{-6},1.652115\,10^{-5},3.798960\,10^{-7}\). The signed metric and frozen columns are included in that computation. Their remaining coefficient uncertainties and the genuine state changes must still be added.

The model cap is proportional to \(|D_\theta|\) and vanishes on a constant. The [true reference constant columns](../notes/2026-12-07-e68bc6c3-R570-verified-polar-meridian.md) have centers \(-.000035918233789,-.000004099098897\), with full residuals \(<8.147\,10^{-8},1.235\,10^{-9}\). Use these signed centers and the signed north homothety constant \(+.00000904277924989749\,g_N/16\) to subtract the two mean loads from \(g-Bp_0\). Denote their signed coefficients by \(c_S,c_N\). Keep the whole R608 cap allowance on each nonconstant input, and on the constant input include the above residuals plus the genuine cap change \(<6.9\,10^{-8},8.95\,10^{-8}\). The additional two radial Hessian trace charges are \(1.60\,10^{-6},.74\,10^{-6}\) times the full traces.

For the north scale residual use the differentiated expression \(2g_N(Dp+S V_\theta-TV)/16\) on the cut. The R497 signed scale residual is \(<1.71714\,10^{-8}/16\). From R608 and the Cauchy jets one has \(\|\Delta T\|<8.95\,10^{-8},\ \|V_b\|_{H^{1/2}}<2.215,\ \|\Delta V\|_{H^{1/2}}<2.01\,10^{-11}\). The angular derivative of the height difference costs \(<6.56\,10^{-10}\) by the largest material frequency 1062; the high polar lift has zero cut height. The cut gives \(|\Delta D|<1.37\,10^{-6},|\Delta S|<2.12\,10^{-6}, |p_b|<.01, |(V_b)_\theta|<.001, |D|<.34, |S|<.133\). The slope difference is \(<3.4\,10^{-11}\), by the actual endpoint derivatives of the two signed base trials, the quintic corrections, the preserved one-sided narrow trial derivative and the polar correction. With \(|g_N|<1.236\) the combined scaled north uncertainty is \(<3.5\,10^{-8}\). The separate metric normalization \(1.6\,10^{-7}|16\delta\eta|\) is retained. Consequently \(|c_S|<3.358096\,10^{-11}\), \(|c_N|<1.002192\,10^{-11}\). Set \(p=p_0+c_Sp_S+c_Np_N\).

For the [complete measured phase row](https://github.com/Rogerhu12/math-research-public/actions/runs/48097481559) use the true endpoint root cancellation in the scalar derivative, the moving-root slivers and scaled homothety in its metric derivative, and the [R609 analytic labels](R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md). [Metric derivative run](https://github.com/Rogerhu12/math-research-public/actions/runs/48095973305). Relative to the signed designed row the retained field price is \(<892.316538\) at \(\rho=4.79154174\,10^{-10}\), and the complementary derivative price is \(<.020336729\). On \(p_0\) the complete change including its actual metric coordinate is \(<2.799\,10^{-7}\), while the signed designed action is \(<1.162\,10^{-7}\) in magnitude. The true scaled metric phase differs from its designed value by an amount in \([-.028985486,.028988195]\).

Choose the exact correction
\[
  q=q_0+\lambda q_\eta,\qquad
  \lambda=\frac{(\ell-B^*q_0)(e_{16\eta})}{(B^*q_\eta)(e_{16\eta})}.
\]
The two-sided estimates give \(|1-(B^*q_\eta)(e_{16\eta})|<.005100379\). Hence \(|\lambda|<.029194207\); the entire eta residual vanishes. The kappa residual remains in the bound.

## Common weighted comparison and four scalar ports

Set \(r=\ell-B^*q,\ s=g-Bp\). The exact identity is
\[
 \ell B^{-1}g=\ell(p)+s(q)+r B^{-1}s .
\]
Split \(r,s\) into their material-field and two scalar parts. To estimate the field pairing use the [R608 source inequality](../notes/2026-12-08-e68bc6c3-R608-actual-source-resolvent.md) for the dilation \(T=\left(\begin{smallmatrix}0&B^*\\B&0\end{smallmatrix}\right)\), with \(\sigma_\rho=2.442279\,10^{-10}-.49\rho-2\,10^{-15}>0\). Both scalar comparison sides dominate the same three field weights \(W_d/34+\rho I\) used here. For a joint source \((ar_f,bs_f)\) the two rotated fields receive \((ar_f\pm bs_f)/\sqrt2\). The parallelogram identity in the common dual form bounds the sum of their squared costs by \(a^2\Gamma_r+b^2\Gamma_s\). It applies also on the complementary derivative norm, whose squared multiplier is \(306/.0998\). This preserves the original \(17/16\) parameter allocation. The gap gives \((T-\sigma_\rho I)^{-1}-T^{-1}\ge0\). Changing the relative source sign and optimizing \(a/b\) now gives \(|r_f B^{-1}s_f|\le\sqrt{\Gamma_r\Gamma_s}\).

For the four scalar ports use the ordinary R608 inverse \(K_0=4094536292\) on the remaining terms:
\[
 K_0\{\|r_c\|(\|s_f\|+\|s_c\|)+\|s_c\|\|r_f\|\}.
\]
The derivative-orthogonal \(P_6\) projection \(I\) preserves the nodes; \(\|(1-I)u\|_{H^1}\le1.533\|u_\tau\|\) and \(\|Iu\|_{H^1}\le2.533\|u\|_{H^1}\). Thus a field with ordinary retained error \(E_N\) and derivative-dual complementary error \(E_Z\) has full dual at most \(2.533E_N+E_Z\). The trial \(q\) itself has zero complementary coordinate.

| Bound on actual quantities | Upper estimate |
|---|---:|
| \(\sqrt{\Gamma_r},\sqrt{\Gamma_s}\) | \(900.455035,\ 3.479143\,10^{-6}\) |
| \(\|r_c\|,\|s_c\|\) | \(1.012397\,10^{-7},\ 3.074358\,10^{-18}\) |
| \(|r_f B^{-1}s_f|\) | \(.003132812\) |
| Remaining scalar port terms | \(1.652996\,10^{-6}\) |
| \(|\ell(p)|,\ |s(q)|\) | \(1.602664\,10^{-6},\ 8.901\,10^{-9}\) |
| Complete \(|\ell B^{-1}g|\), before table rounding | \(.0031360765453\) |

[Evaluator for both actual coefficient tubes](../notes/r508_physical_material_integral/material_terminal_original_phase_gate.py). [Run 48105352037](https://github.com/Rogerhu12/math-research-public/actions/runs/48105352037), job 147615478791, artifact 16188426739, zip SHA-256 <code>7b71e48c5658dea7dfe9e8175b96369654b97988680d8e0d798492745b2a7c87</code>.

Finally take \(\rho'=2.49\,10^{-10}\). Both zero-centered diagonal roots grow by at most \(\sqrt{\rho/\rho'}<1.387197\), and \(\sigma_{\rho'}>1.22215\,10^{-10}\). Apply the pure field source resolvent estimate on each side and add \(K_0\) times the corresponding scalar residual. After adding the trial norms one obtains \(\|B^{-1}g\|<.436576\) and \(\|B^{-*}\ell\|<112990000\). The block inverse is \(\operatorname{diag}(B^{-1},0)+(-B^{-1}g,1)^\top S^{-1}(-\ell B^{-1},1)\); this gives the displayed complete norm bound.
