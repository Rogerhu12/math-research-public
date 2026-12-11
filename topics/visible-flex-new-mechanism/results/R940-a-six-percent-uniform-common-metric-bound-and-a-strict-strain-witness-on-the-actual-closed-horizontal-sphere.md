# A uniform relative metric enclosure on the entire closed sphere

For the same [fixed geometrically complete family](./R940-a-closed-moving-sphere-with-the-required-reach-and-both-displacements-at-all-times-before-metric-matching.md) and its common polar comparison metric, the exact maximum relative Gram error $\varepsilon$ satisfies
$$
 .042285<\varepsilon<.06 .
$$
The upper bound includes both poles and the entire time interval. The lower bound is a strict witness inside the first cap at $t=0$. Thus changing only the sampling grid of these fixed functions cannot meet the required $10^{-6}$ bound. A new physical or material solution is needed.

The [script](../scripts/r940_bound_the_reciprocal_gram_on_the_actual_closed_horizontal_family_including_both_poles.py) and [parameters](../computations/20261211-relative-strain-enclosure-on-the-fixed-closed-horizontal-family.json) for run 48712842517 reuse the rational polynomial conversion of the [tube verifier](../scripts/r940_prove_the_full_normal_tube_and_material_invertibility_of_a_closed_moving_oval_by_bernstein_boxes.py) and the identical 39fa3db64e6923a699c7c89189abdddec3c77e899de8decce456f501a196bc0f input. The uncommitted `six.txt` output has SHA-256 77f1715e981dad44eb18af571a41a7e3d66a4602aef72127d9d3d3433ff0da22. A preceding computation exhausted its chosen 120-million-node work limit before covering the middle spans. The returned run subdivides whichever parameter has the largest scaled variation of the actual Bernstein coefficients. All final leaves pass, with 22,105,845 leaves and maximum depth 29. The initial radius bound in this cover improves to 1.479495072, so $D_0<2.958990144$ for the same object.

## Both stretches and the pole

Use the exact physical inverse-frame matrix from the [support criterion](./R940-horizontal-support-and-one-extra-shape-bound-suffice-for-the-full-closed-normal-tube.md):
$$
 E=\begin{pmatrix}
 B\theta_a/\rho&B(\theta_u-h_{ua}\theta_a/\rho)/W_*\\
 Lv_a/\rho&L(v_u-h_{ua}v_a/\rho)/W_*
 \end{pmatrix},
 \qquad W_*=\sqrt{z_u^2+h_u^2}.
$$
Writing its entries in the code as $r,j;p,q$, put $G=p^2+r^2$, $F=pq+rj$, $H=q^2+j^2$. With $\ell_0=1/1.06$ and $u_0=1/.94$, every accepted box verifies the two leading minors and the two positive determinants of
$$
 E^TE-\ell_0 I,\qquad u_0 I-E^TE .
$$
This brackets both eigenvalues of $E^TE$. The actual relative Gram eigenvalues are their reciprocals, giving the claimed strict 6% error.

All denominators already have the positive bounds from the tube verification. To evaluate the target profile at the inverse label set $Y=1-v$. On every intersected profile span, restrict the normalized coordinate to its actual subinterval. Evaluate the midpoint by de Casteljau. The one-dimensional Bernstein derivative bound is five times the largest absolute adjacent control difference. The derivative times the half width bounds the deviation from the midpoint. Add $10^{-7}$ to the value and derivative allowances. This covers the control conversion and midpoint evaluation errors under the bounds of the original verifier. If the span is the last one its controls represent $B(v)/(1-v)$ already. On the others divide by the positive interval $1-v$. Take the hull over intersected spans.

On the last physical span the shape controls already represent $\rho/y$, $(1-v)/y$, and $v_a/y$, with $y=1-u$. The entries $B\theta_a/\rho$ and $Lv_a/\rho$ use these quotients. The other two use $B=(B/(1-v))(1-v)$ and the already finite transverse denominator $W_*$. Hence no deleted polar neighborhoods or divisions by intervals touching zero are used. Roundoff allowances and all remaining scalar interval operations are exactly those documented for the tube proof.

## A strict failure on a small box

Take $u_*=.191128$ and $x_*=\cos(2\cdot.3472286617125561)$, where $x=\cos(2a)$. Within the radial span $[.14,.217]$ bisect each of $u,x$ twenty times, selecting the closed cells containing the stated numerical points. Set $t=0$. The returned interval for the largest relative error is
$$
 [\, .042285372734265796,\quad .04231006374794367\,].
$$
The decimal in $x_*$ only selects a specific small cell. It is not an endpoint constant in the proof. The independent matrix-eigenvalue enclosure in that cell proves the strict lower bound after rounding down.

The full geometric and displacement conclusions are unchanged. In particular this is one connected closed $C^2$ family with the required reach and both displacements, a fixed comparison metric with a certified finite error, and reproducible five-clock meshes. The common-metric accuracy and fixed-data convergence requirements remain open.
