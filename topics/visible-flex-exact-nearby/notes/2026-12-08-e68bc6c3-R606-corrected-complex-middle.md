# Correction of the complex first-gradient inputs

The previous fixed-middle consumers r603_middle_metric_speed.py and r603_middle_joint_velocity.py used \(1.514,.515\) for \(|v_\tau/w|,|v_\theta/w|\) while claiming complex physical width \(|\Im X|\le.0027\). The cited values were real-angle bounds. Consequently their numerical complex first and second derivative arrays, and numerical budgets obtained from those arrays, require the correction below. Their real-angle uses, exact differentiation identities, the separately proved complex root/shoulder estimates and the original R592 coefficient arrays are not changed.

In particular the previous complex middle part of \(A_i,A_{ij}\), the associated density norm \(132.117959\), and the claimed \(9.053449\,10^{-7}\) trial-plus-low displacement must not be used as proved complex prices pending the corrected consumption. The geometric domain and conditional KAM statements remain conditional on their actual displacement/residual hypotheses.

## An independently paid complex enclosure

Put \(P=v_\tau/w,\ A=v_\theta/w\). The [actual frame comparison](2026-12-08-e68bc6c3-R590-interior-graph-impulse.md) and its R596 common-anchor inclusion give real bounds
\[
 |P|<1.515,\quad |A|<.515,\quad |C|<7.526,\quad
 w<1.726,\quad |u|<.401 .
\]
The [complete material jet prices](2026-12-08-e68bc6c3-R590-complete-material-jet-prices.mjs) give \(|\gamma|<4.292012\,10^{-12}, |\gamma'|<8.572\,10^{-10}\). At the actual metric the original Möbius part of \(M\) differs from its old value by less than \(5.1\,10^{-10}\), using
\( \widehat M_b=e^{-2\gamma}(M_b-\gamma' a_b/w_b^2)\).
Its real norm is below 1.141000001; the remaining physical degree-46 part is below .000025001. The high Cauchy lift vanishes on the whole negative band.

The original Möbius degree is at most 98 for the required linear derivatives; the remaining part uses its own physical degree 46. The existing inverse-Möbius bound and Bernstein inequality therefore give \(|M|<2.569\) at \(|\Im X|\le.0027\). This does not pretend that the physical P46 correction is a finite Möbius polynomial. The already proved positive half-plane for \(-C\) on \(X=.07158\) gives
\[
 |C|\le7.526\,\frac{.07158+.0027}{.07158-.0027}<8.116018 .
\]

For the two gradients use the exact vertical identities
\[
 P_\theta=wM+uA,\qquad A_\theta=w(C+1)-uP .
\]
Start with the separately safe coarse complex bounds \(3.42,1.17\), then integrate on vertical physical-\(\theta\) distance at most .0009. This gives
\[
 |A|<.515+.0009[1.726(8.116018+1)+.401(3.42)]
 <.530396,
\]
\[
 |P|<1.515+.0009[1.726(2.569)+.401(.530396)]
 <1.519183 .
\]
The corrected consumer uses the strictly larger **1.520 and .531**. The already stored physical complex quantities \(Q,1/Q,W,C,H,c\) retain their independent R592 validity.

[Correction consumer](r508_physical_material_integral/r606_corrected_complex_middle.py) checks the complete original algorithm's SHA256, replaces only these two physical input bounds, and consumes the same 2949 curvature-indexed rows. It writes a new artifact with its new inputs and provenance. This is a new price for the corrected hypothesis, not a new observation of the original scalar field.

## Independent domain of the narrow trial

The [actual narrow-trial first-jet calculation](2026-12-08-e68bc6c3-R606-complex-narrow-feet.md) already used 3.42 and 1.17. Its full partial physical displacement satisfies \(d_\theta<3.174918\,10^{-11}\) whenever the trajectory stays in the declared reference strip \(R=.00067\). This closes that domain independently of any old middle displacement integral.

Indeed the wider base chart \(R_b=.0024\) has \(|G_{N,\theta}|<6.894548(5.224934)\). Before a first exit, the exact partial first-jet identity bounds the displacement by \(d_\theta\). A straight comparison segment stays in the wider base chart by the same first-exit argument applied to that segment. Hence throughout the trajectory
\[
 |\Im Z|<.00059+6.894548(5.224934)(3.174918\,10^{-11})
 <.000590001144<.00067 .
\]
This contradiction prevents exit. No old \(D=5\,10^{-7}\) hypothesis is needed for that calculation or for its exact endpoint-label cancellation. Its small residual still excludes the unknown low increment, moving metric and final control.
