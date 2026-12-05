# Changing the true initial spindle at its focal points

Run [47567739696](https://github.com/Rogerhu12/math-research-public/actions/runs/47567739696), job 145823241483, started from the [single southern movement on the enlarged-collar spindle](R939-wider-helicoidal-spindle-continuations-reduce-the-bending-on-five-layouts-and-a-polar-support-bound-separates-the-enlarged-collars.md). The new material fields act on the initial surface, so each candidate uses the metric induced by its actual new initial frame. The first accepted movement reduced the observed initial curvature from 1.6249659 to 1.5726232. The maximum relative metric discrepancy was .20025615404 across the five layouts, the maximum principal curvature was 2.63999199328, and the opposed-ball excess at **.71875** was +.03123192425. The unchanged locations still dominate these last three readings. The [.71875 hard-disk result](R939-the-two-enlarged-helicoidal-disks-clear-all-ordered-normal-balls-throughout-their-entire-motion-at-radius-point-seven-one-eight-seven-five.md) covers the complete enlarged donors, while the free bridge remains open.

## Initial displacement over the whole material domain

At an observed principal direction, take a fixed dyadic world vector \(n\) with \(|n|\le1\) and a material covector \(\ell\). Define \(x=s-s_*,\ y=u-u_*\) and
\[
 q=(x/h_s)^2+(2\sin(y/2)/h_u)^2,\qquad
 f=\tfrac12\Delta(1-q)_+^4(\ell_s x+\ell_u\sin y)^2.
\]
At the chosen label this changes the specified normal curvature through the Hessian, with position and tangent fixed. The radius in the material longitudinal direction is below the distance to the protected collar. Both signed ends of the closed surface therefore retain their hard pole positions and their open cap data. Each material function has periodic angular two-jets. Its time coefficient is a nonnegative compact polynomial bounded by one. The later-only fields have zero amplitude and zero material jets at the initial frame.

By Cauchy–Schwarz and \(|\sin y|\le|2\sin(y/2)|\), the uniform position bound per field is
\[
 |f n|\le \frac{128}{3125}|\Delta|[(\ell_s h_s)^2+(\ell_u h_u)^2].
\]
Here \(\max_{0\le q\le1}q(1-q)^4=256/3125\). The source summed these amounts as rational numbers for the actual accepted coefficients. The recorded total is strictly less than **.000197596566266**. This bound applies between all material samples. In particular
\[
 D_0<7.179842998<10(.71875),\quad
 \delta_{\rm mat}>2.3770008,\quad
 \delta_E>.060078501 .
\]
The first inequality adds twice the initial position bound to the preceding initial diameter. The two fixed material poles give the second, and the terminal pole chord of 7.30 together with the new initial diameter gives the third. Both displacement comparisons use the same terminal time.

## Actual updates

Two successive stages each formed three new spatial and temporal support profiles from the actual principal directions on the current surface, including the initial frame. Each stage measured 21 complete alternatives for metric and bending and then checked the shortlisted worlds against both opposed-ball centers. All trials rederived the reference tensor and the two relative metric eigenvalues from that trial's full initial two-jets. Eight full five-layout contact comparisons were made. The accepted proposal used radial width .56, angular chord width .66 and initial field amplitude .32. The second stage placed its fields on the altered principal directions. None of its four final candidates improved the stated comparison gate. Five complete sets of accepted jets and every controlled shape coefficient are archived for continuation.

The code is [the physical focal update](../scripts/r939_change_the_actual_initial_spindle_and_its_later_focal_witnesses_with_uniformly_bounded_periodic_material_quadratics.py). Trigger `9e01bb75e239d05a93a0f372f24c3e0b8f31b7c3`, source blob `65fdcf5bce081425a01f68456ff3a7efe4936917`, configuration SHA-256 `52599a2430088caf52a1cb2247443f517e8fbf9a6bf9d282dab7e359e5a4a354`. Artifact 15952961517, 127065215 bytes, SHA-256 `5ec08bf340758706e8bd2d5ee38f490df2cee16a103b48c04ac1494ad05aeb22`. Summary SHA-256 `5b76727619888401ff248370b0d35f44132641ce6286fed71aeebd41e1c9ef95`. Scientific execution took 89.590 seconds including import. The focal and metric readings are finite-grid measurements.
