# The five signed controls in the material and phase equations

At the R607 lock, write \(f=P_{0:354}G(e)\), including the two genuine gauge covectors. The paired data for the original R618 inverse are \((f,0)\). The five Bernstein coefficients of the material trial in this note refer to \(|\xi|\le 1.715474\,10^{-7}\). Both original poles, their means, the scaled material parameter \(16\eta\), the frozen parameter \(\kappa\) and the original metric pulse are retained.

## Reconstructed fields and the true phase

The five material and parameter trials \(x\) are the exact sums of the old five unshifted solutions and the five solutions to the signed weak-minus-strong quadratic increment. Their product norms are below \(1.444\,10^{-19}\); they carry all five radial bubbles on each of the 4119 cells. The new body bracket at the two original cuts is part of the incremental solve. The retained common-weight error, complementary derivative-dual error and common diagonal root on the added trial are below \(1.771\,10^{-21}\), \(1.326447\,10^{-18}\), \(7.344892\,10^{-17}\), respectively. The old five give retained common-weight error below \(2.758\,10^{-20}\), ordinary retained error below \(1.509\,10^{-24}\), and complementary derivative-dual error below \(9.30\,10^{-25}\). [Increment calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48111509277) · [Uncondensed response and both true half-phase actions](https://github.com/Rogerhu12/math-research-public/actions/runs/48122045654).

Apply the R618 true field density on each half, add its error on the actual element derivatives, and add the true scaled metric phase times the *combined* parameter, preserving its sign. The five resulting enclosing intervals have lower endpoints at least \((-4.492,-.275,-.715,-.280,-4.497)10^{-21}\) and upper endpoints at most \((1.794,-.0679,1.157,-.0620,1.800)10^{-21}\). Restrict their full binary64 endpoints by two positive de Casteljau subdivisions from the actual five-control span to \(|\xi|\le1.699864\,10^{-7}\); the absolute value is below \(4.420258\,10^{-21}\). The optional selected-magnitude line of the original receipt used the earlier wider span; the complete five recorded intervals give the restriction above. [Corrected evaluator](r508_physical_material_integral/material_terminal_five_actual_phase.py).

## The residual tested against an arbitrary radial function

The strong reconstruction of these five unshifted trials preserves both cut heights. The estimate below uses the continuous piecewise-polynomial trials in material \(H^1\). Put \(L_P=P_{0:354}L\) for the zero-height polar lift, \(a=x+L_P\), and \(e'=f-Ba\). The condensed source trial is evaluated in the common weights of R618 with \(\mu=4.79154174\,10^{-10}\). For the complete five first-jet covectors the nominal assembly radius is evaluated against the actual positive tridiagonal endpoint inverse and all five diagonal bubble weights. Absolute errors at shared nodes add and the free endpoint brackets enter once. The inverse of the grounded tridiagonal matrix is entrywise nonnegative, so replacing independent signed radii by positive loads at both ends majorizes any resulting dual norm. Add the square root of the sum of the three physical model squares divided by their own weights. The ordinary polar cost of the known quadratic is \(<1.469\,10^{-24}\); the all-time cubic, including its two free annular cut terms, is \(<1.344\,10^{-26}\). In the common norm the complete retained result for these items is below \(5.124993\,10^{-16}\); in the ordinary norm it is below \(1.396105\,10^{-20}\). [Five retained load prices](https://github.com/Rogerhu12/math-research-public/actions/runs/48123630484) · [Continuous quadratic and both cuts](r508_physical_material_integral/r607_join_weak_quadratic.py).

The signed control corrections and refinements already belong to the five nominal covectors. Their positive time-model errors cost \(2.164361\,10^{-13}\) for the three measured forcing bands and \(3.694098\,10^{-8}|\xi|\) for the compact control. The ordinary components for the five original quintic columns, parameter measurements, original polar arrays, assembly and control quadrature cost \(<4.434001\,10^{-18}\), summing their componentwise nonnegative prices over the original Bernstein envelope. This includes \(3.231\,10^{-25}\) for the signed low-force update. The three physical cut coefficients used here are \(<2.879489,2.898344,2.917199\) in units of \(10^{-18}\). The additional linear conversion on the known trial is \(<1.699061\,10^{-20}+1.1821\,10^{-10}(1.943\,10^{-11})+10^{-27}\); the uniform trial norm follows from the three physical coefficient norms and their quintic corrections. The signed north scale is already present. [Original load components](2026-12-08-e68bc6c3-R596-three-bernstein-loads-on-the-physical-meridians.md) · [Reference conversion](2026-12-08-e68bc6c3-R596-raw-signed-meridian-radii.md).

On the primary unshifted correction \(s_N\) use the actual frozen-column comparison. The low and high signed KWB tapes use the same frozen profile as the raw derivative. The retained squared error in one installed metric is below \(1.463023\,10^{-7}\), with each weight below \(2.135\,10^{-6}\). The two complementary squared costs are below \(2.353897\,10^{-11}\) each. Thus the full raw comparison per unit parameter costs less than \(2.533\sqrt{(2.135\,10^{-6})(1.463023\,10^{-7})}+2\sqrt{2.353897\,10^{-11}}<2\,10^{-5}\). The \(20|\kappa_N|\) term of the previous ordinary bound is replaced in its original positive sum. The [frozen-column comparison](2026-12-08-e68bc6c3-R607-frozen-column-source-comparison.md) gives \(1.983\,10^{-19}\), with \(|\kappa_N|<8.483\,10^{-19}\). Add the reference application error \(8.007\,10^{-22}\) and the separately bounded cut differential \(1.822\,10^{-21}\). The [new mixed Cartan body](2026-12-08-e68bc6c3-R618-mixed-cartan-and-refined-force-response.md) costs \(3.372955\,10^{-16}\) in the common norm. Add \(4.583150\,10^{-19}\) for the narrow sleeves, \(2\,10^{-23}\) for the mixed polar Taylor terms, \(4.329382(7.223\,10^{-20})\) for the auxiliary removal, and \(5.169\,10^{-22}\) for the exact polar-lift remainder in ordinary norm. These are distinct from the two physical cut brackets in the new quadratic covector. The sum \(D\) of all the ordinary terms to be divided by the square root of the reserve is \(<5.425790\,10^{-18}\).

The complete retained error at reserve \(\rho\le\mu\) costs
\[
 N_\rho=2.235655\,10^{-13}\sqrt{\mu/\rho}+D/\sqrt\rho .
\]
The complementary derivative-dual costs
\[
 Z=1.533(1.220\,10^{-15}+.47\cdot3.917\,10^{-17})+
 9.30\,10^{-25}+1.326447\,10^{-18}.
\]
The initial term uses the measured complete weak residual and the original zero-height lift. Let \(H_\rho=(N_\rho^2+306Z^2/.0998)^{1/2}\). The source ports of \(e'\) have norm \(<2.241\,10^{-20}\): the two exact base gauges give the bound in the original augmented response, and the five trial ports together with their residuals are below \(10^{-28}\). With \(\rho=2.43\,10^{-10}\),
\[
 \|B^{-1}f\|\le H_\rho/\sqrt{2.442279\,10^{-10}-.49\rho-2\,10^{-15}}
 +4094536292(2.241\,10^{-20})+\|a\|<6.00086\,10^{-8}.
\]
At \(\rho=\mu\) the same field error has paired diagonal root \(H_\mu<4.83033\,10^{-13}\).

## Original control

Use the R618 calibrated adjoint \(q=q_0+\lambda q_\eta\); its field test is retained. The residual action on this trial is at most \(\|q\|(E_N+2.241\,10^{-20})\). The ordinary retained bound \(E_N<1.105\,10^{-17}\) follows from the same sum with measured forcing \(<5.305\,10^{-18}\), compact model \(<2.795\,10^{-19}\) and mixed body \(<2.293\,10^{-20}\). The R618 two-sided estimate gives
\[
 |\ell B^{-1}f| \le 4.420258\,10^{-21}+600\|L_P\|
 + (6.754583+.029194207\cdot532.702421)(E_N+2.241\,10^{-20})
 +900.455035 H_\mu +1.012397\,10^{-7}(\|B^{-1}f\|+\|a\|)
 +112991000(2.241\,10^{-20}).
\]
The signed original Schur pivot has magnitude \(>.0026665044906\), and \(\|B^{-1}g\|<.436576\) for the true original pulse. Consequently \(|\delta\xi|<1.641\,10^{-7}\), the material-plus-two-parameter norm is \(<1.317\,10^{-7}\), and their Euclidean product with the control is **below \(2.104\,10^{-7}\)**. The estimates concern the original augmented linear response in material \(H^1\) on all 355 angular orders and the three scalar coordinates. [Original phase system](../results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md).
