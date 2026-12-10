# A reversed long end, the angular sign test, and direct physical positions on one disk

The [height inequality](../results/R940-a-horizontal-sign-on-the-rim-alone-forces-a-diameter-violating-polar-height-on-the-424-positive-disk.md) requires a negative $\omega_y$ somewhere on the $y>0$ half of the old 4.24 mouth if a positive radial filling with the old marker budget exists. The 3072-angle trace had the opposite one-sided pattern. We change the actual Cauchy development: keep $R=4.24$, $d=.7$, the shoulder depth .31 and the complete transverse strip, but add
$$
 \delta\rho(\theta)=d_0 S\cos^4\theta
$$
to the [nonconstant 4.24 waist](2026-12-10-a-new-radius-424-seat-through-the-complete-ramp-and-opposite-signed-full-rim-donors.md), solving anew for the transition parameter and both intercepts. The sign of the long-tip gradient reverses near the mirror. The circular plateau itself is untouched. On 512 angles the four values $d_0=.006,.023,.044,.075$ give minimum first-quadrant $\omega_y$ approximately $-.00213,-.00985,-.01937,-.03286$. We used .044 for the spatial solve. The new held material quarter still has to pay for all true physical contacts and the actual global tube on the changed input.

Run the [physical development](../scripts/r940_reverse_the_long_tip_curvature_gradient_and_test_the_rotation_cone_on_both_actual_rims.cjs) with the [settings](../computations/20261210-direct-424-position-with-one-pole-and-concave-orbit.json), then run the [spatial solver](../scripts/r940_solve_the_424_disk_in_cartesian_positions_with_common_closed_pole_and_positive_density.py) with the generated reversed/actual.json and an output directory. To reconstruct the other input use the original 4096-angle source and settings linked in the waist note; use port-data/return-4096.json as the file named in the spatial settings. For the changed 4096 ring the intercepts are 1.37389820 and .48939820, perimeter 6.35384067 and minimum $\omega_y=-.01938317$ at index 102. The two finite donor differences are $+.43974392,-.12001032$. The minimum sampled direct and integrated contact ratios are .16203215 and .16203575. Neither the sign reversal nor these finite ratios extend the old continuous geometric proof to this changed input.

## Position variables

With radial $0<y\le1$ from pole to mouth use common reference $L^2dy^2+J(y)^2d\phi^2$. Set $J''=-Lp$, where $p$ is a positive mixture of Beta densities in $y^2$ times $2y$, with total mass $1+q$; $q$ is the inward derivative of the orbit radius at the rim. Use
$$
 L=\frac{J_b}{\int_0^1s p(s)\,ds-q},\qquad
 J=L[y-\int_0^y(y-s)p(s)\,ds].
$$
Thus $J$ is concave, positive in the open disk, has the correct regular pole and satisfies both mouth conditions. Exponentiating logits can underflow a few weights to zero; this does not introduce a negative density. The pole starts with $(Ly\cos\phi,Ly\sin\phi,H-y^2(C_x\cos^2\phi+C_y\sin^2\phi)/2)$. Each Fourier mode of the jet discrepancy at the mouth, value and first two $y$ derivatives $(a,b,c)$, lifts as
$$
 y^p[a+(pa-b)(1-y)+(p(p+1)a-2pb+c)(1-y)^2/2],\quad p=\max(3,|\nu|).
$$

The rim jet targets are $X_b,-LV_b,-L^2 n_b N_b$. Tensor quintic radial and cubic angular splines vanish through second order at both radial ends and obey the two spatial mirror parities. The nonlinear residual uses all three normalized first-form entries. It penalizes negative eigenvalues of $G\pm .2944\,B$ using the **actual** Gram and second form, as well as negative shape, excessive radius and loss of weighted flow. Trial steps use the spatial normal of the actual differentiated positions. Each finer solve adds a new layer to the preceding position field, still varying the global controls. These are exploratory fits, not frozen-metric refinements.

## Independent results

For the changed mouth the spectral peaks on held grids were .1374644, .1357826, .1434461; for the original mouth .1493202, .1336118, .1307792. Both had 35, 32 and 22 accepted steps. All six scalar directional derivative comparisons had absolute differences under $4\,10^{-8}$. The finest checks use 24832 samples each, including the two mirror axes. Changed versus original respectively:

| Quantity | Reversed | Original |
| --- | ---: | ---: |
| Tangent mismatch on input | .00004966 | .00006032 |
| Meridional length | 1.982885 | 1.963727 |
| RMS spectral error | .0339705 | .0325362 |
| Peak location $(y,\phi)$ | (.839077,.308997) | (.963486,0) |
| Largest position norm | 1.526712 | 1.529795 |
| Largest actual focal ratio | 1.285916 | 1.371960 |
| Smallest actual principal curvature | −3.76457 | −3.90390 |

In both cases the common pole is built in and the sampled area ratio stays above .964. The serious violations now involve the interior metric and physical shape themselves. Neither the size nor the focal gates have been met. The free profile is concentrating in very few weights and the realized shape asks for regions of both curvature signs; the constraint of a positive target right after this particular parabolic mouth is a real restriction of the trial.
