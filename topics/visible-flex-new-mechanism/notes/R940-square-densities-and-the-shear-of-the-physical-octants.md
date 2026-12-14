# Square densities and the shear of the physical octants

These tests start from the [four scalar physical adjustment and its two-grid numerical conventions](./R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md#shear-from-cumulative-physical-latitude-and-conditional-angle). The [positive square density theorem](../results/R940-a-positive-density-on-the-unit-square-for-the-whole-area-and-the-three-exact-mirrors.md) gives the exact cumulative-coordinate construction. This note measures the effects of imposing its traces and varying the remaining interior. All metrics are compared to the calibrated symmetric middle. The time samples cover the first half, with the other half represented by horizontal exchange.

## All four physical traces on the common conditional-angle graph

[Program](../scripts/r940_mixed_marginal_density_with_real_arc_traces_on_all_edges_of_the_physical_octants.py) at 3fd50780ba3e2ecd0eba83cbe2d1db17426e3c45, [run 49273636960](https://github.com/Rogerhu12/math-research-public/actions/runs/49273636960), job 151598013894. The radial label $v$ increases from the waist to the pole. In the notation of the [strip equation](./R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md#a-common-conditional-angle-with-a-strip-area-correction), the mixed density before edge correction is
$$
        P_b(s(v),Y(\theta))=
        \frac{p_\theta(v,\theta)+h'(s(v))(B_t(\theta)-B_*(\theta))}
             {B_t(\theta)} ,
        \qquad h(s)=s^2(3-s)/2 .
$$
Here $Y$ is the target cumulative longitude. This has both marginals one by direct integration. Its angular-conditional and radial-conditional primitives reproduce equation (4) there. At each time compute the boundary traces of the theorem from cumulative physical arc speeds. Use second-order Taylor approximations to both meridian remappings and to the inverse waist remapping. Recover the two pole slopes from the last radial span by one-sided polynomial extrapolation. Take the differences from the traces of $P_b$, removing small quadrature integral defects by a multiple of $30q^2(1-q)^2$ in the appropriate cumulative variable $q$. Estimate the first derivatives of the resulting edge functions by differences.

Use the baseline version of formula (3) of the theorem with the extension functions
$$
 b_0(u)=(1-u)^j(1+ju)-\frac{60}{j+2}u^2(1-u)^2,\qquad b_1(u)=b_0(1-u).
$$
These have zero mean, the requested endpoint values and zero first derivatives at the ends. For a fixed order positivity is checked on samples only. Compute both primitives and derivatives of the resulting mixed density. Evaluate the two physical first derivatives at the separate shifted labels in the same mixed frame using the true second jets for Taylor estimates. Retain the full quadratic Gram of both resulting derivative pairs.

| Order $j$ | Angular divisions | Interior and edge peak, ppm | Edge peak, ppm | Determinant defect, ppm | Sampled density lower bound |
|---:|---:|---:|---:|---:|---:|
| 2 | 480 | 6438.68 | 5.488 | .259 | .3893 |
| 2 | 720 | 6542.43 | 5.366 | .261 | .3894 |
| 8 | 480 | 5521.87 | 5.488 | .196 | .3894 |
| 8 | 720 | 5619.47 | 5.366 | .196 | .3894 |

All four peaks occur at time 12 near $v=.0724$, $\theta=.317$. The numerical boundary defect measures the approximate inversions, derivative estimates and integrations in this implementation. Formula (2) of the theorem is exact for the true boundary data. The tests expose large propagated shear in the interior at both extension widths. They give no lower bound for another density.

The finer-grid diagnostic table digests for orders two and eight are 07ae77ddd64f257dc3f36c50b31cf0c0b7a8b9880508e49d777c789882bc5e71 and ac1e0ebce3e8ed001c30670dc4f5851d05017857567e1477977edc034f9c997e.

## Keeping the high angular remainder during the physical edge match

[Program](../scripts/r940_a_full_angular_primitive_with_all_physical_mirror_jets_in_the_common_area_square.py) at 580212e6b61d6c8e74ca16433d5176cadec65c96, [run 49273992234](https://github.com/Rogerhu12/math-research-public/actions/runs/49273992234), job 151599235569. Before the preceding edge interpolation use the strip solution with $\sigma=.65$ and 280 modes plus its full angular remainder. Recompute every boundary difference against that mixed density, including the new common-angle shifts and derivatives. Increasing the extension order now reduces the shear near the waist. The largest peak still occurs at time 12 near $v=.0724$ on both grids.

| Order | 480 angles, ppm | 720 angles, ppm | Largest fine-grid determinant defect, ppm |
|---:|---:|---:|---:|
| 2 | 6390.01 | 6436.84 | .229 |
| 8 | 5391.78 | 5435.13 | .098 |
| 24 | 2843.62 | 2874.64 | .040 |
| 54 | 1358.87 | 1372.76 | .040 |

At all orders the edge peak on the finer grid is 5.3012 ppm and the sampled density stays above .3894. Its largest full-disk value in the order 54 test has $\theta=.23998$. The order 54 fine-grid diagnostic digest is 78003c3c2b20c83c3c1ebc1a6487b52c005f83d3ea5e7e1d1e37495a95b95215. The large interior error concerns these particular extensions and the Taylor estimates only.

## Dyadic bands of the measured boundary primitives

[Program](../scripts/r940_multiscale_zero_integral_traces_at_every_real_physical_edge_in_the_calibrated_area_square.py) at a6e6e89a9a6a656f8685d59cce635a92d051e2eb, [run 49274265536](https://github.com/Rogerhu12/math-research-public/actions/runs/49274265536), job 151600190524. Replace the order polynomial by a compact edge extension. At the left endpoint it is the derivative of $hu(1-u^2)^4$ for $u=q/h\le 1$, continued by zero, and use reflection at the right. Begin with a corner interpolant of width .4 on both axes. The remaining traces have zero means and vanish with their first derivatives at the endpoints in the exact construction.

For each remaining trace take its primitive in its own cumulative variable. Use a clamped quintic B-spline quasi-interpolant on $n=8,16,\ldots,256$ intervals with the first and last three controls set to zero and interior controls estimated at the Greville points from the measured primitive. Use successive differences, including the first interpolant itself and the complete final remainder labelled $n=512$. Differentiate to obtain edge values. All differences retain zero integrals and vanish at the endpoints for exact data. Extend each with width $\min(.85,c/n)$ on the other axis. The extension uses the different widths on the separate bands while leaving both marginal integrals unchanged in exact arithmetic.

| $c$ | 480 angles, ppm | 720 angles, ppm | Fine-grid peak time | Fine-grid radial coordinate |
|---:|---:|---:|---:|---:|
| 1 | 1857.39 | 2667.09 | 7 | .970 |
| 2 | 928.38 | 3032.79 | 35 | .960 |
| 4 | 1433.03 | 1520.74 | 35 | .960 |
| 8 | 712.39 | 809.56 | 35 | .960 |

The two grids use respectively 5 and 6 radial labels per span, and whole and half time steps. The finer grid has edge defect below 5.302 ppm and determinant defect below .043 ppm at all widths sampled. Its diagnostic digest at $c=8$ is 1206e1b387c35e3a220af3218c53cfd89d601d57fcc592d9b32381714e6a3b74. The change in peak near the pole is physically significant for the choice of variables. A fixed width in the cumulative radial coordinate has much greater true radial extent near the pole, where the cost of changing angular shifts is also different. Sampling the narrower bands can miss the true peak. These values provide no certified upper bound.

## World strip and amplitude bounds before material registration

The symmetric area change preserves the three mirror lengths. In world coordinates it is $x\mapsto x+\lambda U(x)$ with $U_i=x_i B_jB_k$ for cyclic $i,j,k$. Set $d=.27$ and $b(y)=y^2/(y^2+d^2)$. The factor $B_3$ uses $b$ directly. The other two factors use the average of $b((|x_i|-a)_+)$ over $a\in[.0499,.0501]$. The [first interval program](../scripts/r940_the_area_derivative_of_a_world_field_which_preserves_every_arc_and_flattens_at_the_curvature_strip.py) at c4eb2b7802a1f4b5b9e005ea99ccc973206432cd, [run 49268922209](https://github.com/Rogerhu12/math-research-public/actions/runs/49268922209), job 151581810015, checks the entire three-scale physical position before the fourth scalar.

Use the existing Bernstein enclosures, multiply by the true scale and the full interval of physical axis factors, split every radial span in four, and hull all controls in one temporal link. The whole radius is below 1.573523, and $|x_2|<.03455$ on the two critical cells $j=4$, $k=19,20$ for links 30 and 31 in the first half. The applied field has only a second component there. Reflection and exchange give the corresponding statements on the whole motion. No derivative box had an inconclusive lower bound on tangent cross product length. In contrast, the integrated lower bound on the area derivative returned by this first program is below zero. Serializing a whole interval of large relative width to a decimal string before summing the panels can further widen the enclosure. Only the radius and strip bounds use this run. The archive 16744940823 and the file slope-control.json have SHA-256 digests 10842b129e8924355f5d79cc43a56b7940ec47990070d3ef358da064e2ba087d and 27e829f2a19b16e94b1f4218bc77b7351752c988e0f6080cf06a96f7879f0817.

## Interior spline potentials with zero trace jets

[Program](../scripts/r940_the_true_tracefree_strain_on_the_four_arc_square_and_zero_jet_spline_potentials.py) at d18debe617ba6124c973836474332b12f834449f, [run 49275391035](https://github.com/Rogerhu12/math-research-public/actions/runs/49275391035), job 151604085697. Add a scalar $h(v,\theta)$ to the mixed area potential of the dyadic construction above with $c=8$. Use clamped cubics on the original 102 radial spans and 120 equal angular spans, omitting three boundary controls on each side and one more on the polar side. Both first and second jets vanish on all four edges. The exact mixed construction differentiates $h$ into its two partial primitives, keeping the marginal integrals and boundary data fixed.

At the common middle the first-order relative material velocity is $(-h_\theta/f,h_v/f)$ for normalized physical area density $f$ in $(v,\theta)$. Apply the derivative of the two traceless Gram components in the orthonormal middle frame, using the actual spatial second jets. For each half-step from 0 to 71 separately, fit this linear model on every other radial label of the 5-per-span grid and alternating angular labels of the 480-division grid. Use a sparse normal solve and up to 16 alternating projection steps at a disk radius of 105 ppm. The linear training system has 122400 rows and 11466 unknowns. Its peak traceless norm moves from 662.39 to 544.42 ppm.

Recompute the shifted first derivatives and both full Gram eigenvalues by the Taylor test with these controls, including off-training labels. The peaks are 686.35 ppm on the full 480 grid and 722.50 on the independently regenerated 720 grid, against the earlier 712.39 and 809.56. The finer peak is at time 35 near $v=.965$, $\theta=1.56425$. The fine-grid edge peak is 5.302 ppm rounded up, with determinant defect below .040 ppm. The interior controls were held fixed in the retest. The two numerical edge reconstructions were generated separately. The linear training result is not a reliable estimate of the full-domain error.

| Item | SHA-256 |
|---|---|
| Archive 16746235840 | 46fe9ce54654dd627c3c125ff3af47b9442e683cb1ab7b828a3040bee58316fd |
| zero-jet.npz | 45735e9a9cb303948eb3aae499a327c0e0da82c63acf715fa527247dc3daaf29 |
| Fine-grid diagnostic | bb4f1c269b54496d9bf13da181414807eb5b50d7e096dbe9cdce0da5829304ed |

## Two material variables with arbitrary scalar normal values at eleven times

This separate route returns to the unscaled [forty-span motion](../results/R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), before its physical four-scalar adjustment. [Program](../scripts/r940_the_tangent_spline_search_with_all_normal_values_eliminated_at_the_true_286_form_center.py) at 375af66ec9d2b301c06141367c0fd6b822c8adb7, [run 49276385562](https://github.com/Rogerhu12/math-research-public/actions/runs/49276385562), job 151607520789. Freeze the 80 ppm log-determinant center over 286 node forms, using both horizontal orientations and 143 half-step times per orientation. At each of eleven time slices use its true first and second jets and the common-center frame. For a tangent vector field $V$ and scalar $w$ measure the **linearized** error
$$
            E(v,\theta)=G-g+\mathcal L_VG-2w B.
$$
Both tangential coordinate functions use clamped cubics on all original radial spans and 96 equal angular spans. The radial speed is odd at the waist and even at the meridians. The angular speed has opposite parity. The general terms vanish to third order at the polar end. Add the two diagonal affine changes in the polar chart with a quintic cutoff between $v=.72$ and $.93$.

Use a separate normal value at every sampled label. The orthogonal projection perpendicular to the vector of three independent components of $B$ eliminates those values from the sparse least-squares step in the alternating projection solver. The auxiliary projection uses the full spectral ball $|u_0|+\operatorname{hypot}(u_1,u_2)\le d$ in half-trace and traceless coordinates. To price each resulting tangent field exactly within this pointwise linear model, minimize
$$
                    |a+c w|+|x+b w|,\qquad x,b\in\mathbb R^2
$$
by the zero-trace candidate and the stationary point of the smooth branch if it exists, retaining zero as well. The reported dual values project the residual pressure against both the normal and tangent responses. Normalize by summed nuclear norms, penalizing residual tangent work using a hypothetical cap of 2000 micro-units on each tangent coefficient. The cap is used only in that diagnostic. There is no interval verification of these lower estimates.

| Time | Coarse original | Coarse after normal only | Coarse joint | Sample dual | Finer joint |
|---:|---:|---:|---:|---:|---:|
| 0 | 79.86 | 79.82 | 52.99 | 46.68 | 110.39 |
| 3.5 | 78.63 | 78.38 | 45.53 | 41.24 | 93.20 |
| 12 | 71.32 | 70.49 | 28.18 | 26.34 | 52.10 |
| 27 | 78.89 | 76.07 | 51.76 | 46.71 | 84.55 |
| 30.5 | 74.79 | 73.72 | 50.72 | 45.66 | 92.69 |
| 35 | 79.03 | 78.44 | 49.13 | 44.48 | 93.83 |
| 37.5 | 78.01 | 76.25 | 47.01 | 42.34 | 87.41 |
| 44 | 79.54 | 78.82 | 39.82 | 36.05 | 108.28 |
| 53 | 66.17 | 62.65 | 26.95 | 24.89 | 51.47 |
| 60 | 67.48 | 63.58 | 25.18 | 23.45 | 49.29 |
| 71 | 45.35 | 44.28 | 11.59 | 10.16 | 20.47 |

Values are in ppm. The coarse fits use three radial labels per span and 240 angular divisions, 221238 response components and 19297 tangent controls. The finer audit uses four radial labels per span and 480 angular divisions with unchanged tangent controls and freshly optimized independent normal values. The first pose reaches its finer peak near $(v,\theta)=(.27245,.85412)$. The optimal first-pose normal amplitudes for the fitted tangent field can exceed .00268. This is outside the sufficient endpoint allowance of the [actual normal graph test](../results/R940-normal-height-and-material-diffeomorphism-tests-on-the-actual-thick-forty-span-motion.md). The normal values do not define a regular graph, no focal constraint has been enforced, and the independent retest fails even to preserve the earlier joint peak. The pressure estimates also make a single small linear step to one ppm at the frozen center unlikely for these tangent spaces.

| Item | SHA-256 |
|---|---|
| Archive 16746196264 | ff947a5109ba9d11c1e0705ecd0620c75e8e8039759bc3ef3cb7cb0af73b050e |
| tangent-controls.npz | f705b3cf6616b08e51ff785d50121d706c5af781ceb3c44780a32759e169efd8 |
| Finer peak diagnostics | 5054de0842e2ae6bfe754571805ac979bf13f977c64354143ac991ad1a54444c |

## Angular extension widths adapted to squared polar distance

[Program](../scripts/r940_preserving_the_calibrated_mirror_traces_with_angular_widths_corrected_for_true_polar_distance.py) at a8849c4c5b06ebc186c4fad30f81e35cc004f8d7, [run 49275499005](https://github.com/Rogerhu12/math-research-public/actions/runs/49275499005), job 151604470555. For each cumulative radial primitive in the [dyadic construction](#dyadic-bands-of-the-measured-boundary-primitives), insert a partition of unity in $s$ before differentiation, with bands at $s\approx 2^{-m}$. Use the differences of the smooth cutoffs $1-u^3(10-15u+6u^2)$ at $u=\operatorname{clip}(2^{m+1}s-1,0,1)$. Terminate by the remaining whole primitive times its last cutoff when $2^{m+1}\ge n$. Send each band into the angular interval with width $\min(.85,c\,2^m/n)$, taking both differentiation terms of the partition into account. Use width $\min(.85,4/n)$ when extending from the angular traces in the radial direction. The boundary primitives and their exact marginal conditions are unchanged.

| $c$ | 480 angles, ppm | 720 angles, ppm | Finer time |
|---:|---:|---:|---:|
| .5 | 596.70 | 601.81 | 0 |
| 1 | 580.27 | 584.87 | 0 |
| 2 | 537.71 | 540.56 | 0 |
| 4 | 530.66 | 532.90 | 0 |
| 8 | 526.45 | 550.79 | 26.5 |

The finer peak at $c=4$ occurs at $(v,\theta)\simeq(.02367,.11781)$, now near the waist. Its edge defect is below 5.302 ppm and its determinant defect below .040 ppm. The diagnostic digest is 44f7e5f230a4a86f7203227abf9e3e256393384a3e01698929d6ce22a9eb581b. The result is a Taylor and quadrature test as in the earlier calculations.

## Continuous graph heights with inverse material maps

[Program](../scripts/r940_true_spline_normal_heights_and_two_component_inverse_material_maps_on_the_entire_forty_span_response.py) at e3a9547461617deea9c9ebbde0008a8dc8efcfd1, [run 49277920315](https://github.com/Rogerhu12/math-research-public/actions/runs/49277920315), job 151612868424. On the same physical input as the eleven-time test, replace all the pointwise normal freedoms by one $C^2$ spline height per tested time. Use the 49 old radial knots and 60 equal angular spans with the scalar even at all mirrors. The main fields vanish to third order at the pole. Add one constant polar height multiplied by a quintic cutoff. The material maps use 80 angular spans and the complete original radial mesh. The two extra polar factors act by diagonal exponentials, including the exact finite change of polar angle and polar radius.

Use an 80-step linearized fit with quadratic penalties on height, first derivatives and second partials. The three weight factors in the residual are .038, .004 and .00017. Then apply the [true graph formula](../results/R940-normal-height-and-material-diffeomorphism-tests-on-the-actual-thick-forty-span-motion.md) for the normal height and pull back an interpolated comparison tensor under the inverse material chart. Each grid builds a bicubic interpolant of the 80 ppm center, using the angular frame divided by the polar radius throughout. Test the leading part of the convex focal inequality with both signs and retain the smaller eigenvalue relative to the old Gram. This preliminary margin includes the $.534|dh|^2$ loss but **omits** the remaining $.304\alpha\Lambda|dh|$ loss. The interpolants are rebuilt on each grid and are not a single verified target.

| Time | Linear fit, ppm | Graph on training grid, ppm | Finer graph, ppm | Finer preliminary margin |
|---:|---:|---:|---:|---:|
| 0 | 77.48 | 77.68 | 93.12 | −.011961 |
| 12 | 60.19 | 60.19 | 68.28 | .005026 |
| 27 | 66.45 | 66.51 | 90.34 | −.003249 |
| 30.5 | 65.97 | 65.97 | 92.11 | −.003605 |
| 37.5 | 66.99 | 66.98 | 91.57 | −.003108 |
| 44 | 66.89 | 66.89 | 92.14 | .004021 |
| 71 | 30.06 | 30.06 | 32.51 | .015771 |

The training grid uses three radial labels per span with 480 angular divisions, and the finer grid uses five and 720. The 18949 fitted coefficients at each time are unchanged in the finer check. The maximum sampled absolute height and slope are below .00004737 and .001391. In contrast to the eleven-time relaxation these now lie inside the physical height and slope budgets. Four full updates fail the preliminary focal test. At time 0 even one eighth of the update increases the finer peak from 79.87 to 80.47 ppm. At time 12 the half update gives 67.88 against 75.99 before the update, and the full middle update gives 32.51 against 45.89. Neither improvement gives a full motion.

| Item | SHA-256 |
|---|---|
| Archive 16747136701 | acac018f1cb7231fb74803c2bc25e9cddcc29ece160818627cb9ab6b8f30f56e |
| height-controls.npz | 05388bc4eff8bed3edc711bc15a5caa2722bba6872f9d5ca30c1f71178c70e11 |
| Finer retests | 3c71929d7f88840f22620c936d14fff9ebebe6b63596043213761efc5b1ee19f |

## Correcting the whole polar extension by interior potentials

[Program](../scripts/r940_dyadic_polar_bands_refitted_with_all_interior_scalar_potentials_and_independent_mirror_calibration.py) at d79f2b1bae956b97bd8fb7d974626927d639e68e, [run 49277574866](https://github.com/Rogerhu12/math-research-public/actions/runs/49277574866), job 151611655032. Combine the [polar width correction](#angular-extension-widths-adapted-to-squared-polar-distance) at $c=4$ and the [zero boundary jet potentials](#interior-spline-potentials-with-zero-trace-jets). Use all radial and interior angle samples of the 480-division grid for the linear fit. Target 125 ppm in the alternating projections, with up to 28 iterations for each of the 143 first-half samples. This gives 488580 linear rows for 11466 coefficients. The peak traceless fit falls from 530.52 to 248.35 ppm.

With the mixed graph Taylor retest the full peak is 248.38 ppm on the training grid and 258.85 on the independent 720-division grid. Both peaks occur at time 23 around $\theta=.90321$ and $v=.97$. The finer peak is mainly off-diagonal with the mixed component at 258.39 ppm. The finer edge peak is below 5.302 ppm. The fine determinant defect stays below .040 ppm and sampled density above .38945. These measurements use the same spline coefficients with independently reconstructed edge and interior baseline fields. A residual concentration near the pole remains.

| Item | SHA-256 |
|---|---|
| Archive 16746842535 | b7978c78f60b6a87c741f6822847f5209af4a158c98ddcc4d580d82be7c99b63 |
| refit-polar.npz | f4d3b13790f4afdb834ad7ac413491d03fd203b14aad99a61e6a85f2d7607ded |
| Fine-grid diagnostic | 12db04974d32a635b85615f7533b38a2e67d5743587c6b62f46fb2ed065cb9d9 |

## A free symmetric metric at the eight normal pressure times

[Program](../scripts/r940_joint_free_comparison_and_true_spline_graphs_at_all_eight_normal_obstruction_times.py) at fdf01e64d62f860ab2debd8b719f0c22de7abf14, [run 49278321868](https://github.com/Rogerhu12/math-research-public/actions/runs/49278321868), job 151614256401. Reuse the regular height and material chart spaces, allowing one common tensor change on the training grid. Take times $0,1,23,36$ and impose the exchange symmetry of the common tensor, thereby including $142,141,119,106$ as well. This covers all four times of the [normal-orthogonal obstruction](../results/R940-four-normal-orthogonal-stresses-and-the-required-tangential-change-on-the-forty-span-motion.md). The solver separates four regularized least-squares problems from projections onto spectral balls about a shared center. In the latter step alternate the symmetric average and ball projection four times. The retest transports the interpolated correction to the physical chart and uses both the quadratic metric and inverse material derivative. Use the preliminary focal margins from the seven-time test above.

After 84 steps the best observed linear peak is 63.04 ppm, with the largest fitted height about .000228. Even on the training grid the nonlinear full update has peak 91.12. On the finer grid the four first-half peaks are 130.38, 134.32, 124.49 and 112.21 ppm. All four have negative preliminary margins even when the update is scaled to a quarter. The angular interpolation and the nonlinear changes both matter in the retest. The fitted tangent and regular height fields and the center correction are frozen between grids. The background 80 ppm log-determinant center is evaluated separately.

| Item | SHA-256 |
|---|---|
| Archive 16748367100 | 84b1ff74380bface07dc430d6b329574b81ee9edc6e04c61c8258b1b8c8070e0 |
| shared-graphs.npz | 4c54b9dfccc757a5719beef85567262785ec94607ca6f531a861d038853e1531 |
| Finer retests | ce39bd5332252f2faccf3a1e3db9d670c12ef49c74331ddfc38327fe3a462b77 |

## Quartic decay in the polar chart and the complete angular partition

[Program](../scripts/r940_true_quartic_polar_vanishing_and_every_angular_span_in_the_mixed_area_correction.py) at 71ecf3c56ac0ee99542b6c2aa0ccf1bd1a3a0fc3, [run 49279493182](https://github.com/Rogerhu12/math-research-public/actions/runs/49279493182), job 151618297758. In the [interior potential calculation on the polar bands](#correcting-the-whole-polar-extension-by-interior-potentials), increase the radial spline degree to four, insert midpoints on the final seven radial spans and use all 240 angular spans for the cubic angular factor. The last four radial controls are zero. Now the potential can have a true fourth-order term at the pole while still preserving the mirror jets. Keep the first three radial controls zero and both sets of three angular end controls zero. Use up to 42 alternating projection steps at a target of 90 ppm on 488580 rows for 25122 coefficients.

The 16 times tested are $0,3,12,19,21,22,23,24,25,27,31,35,44,45.5,53,71$. The peak traceless linear model decreases from 530.52 to 166.31 ppm. Full mixed-chart Taylor tests give 166.33 and 166.39 ppm on the 480 and 720 grids. Both peaks are at time zero, near $v=.057$, $\theta=1.56425$. At time 23 the finer peak is now 93.72 ppm, previously 258.85, and occurs around $v=.385$ instead of near the pole. At time 3 it is 120.41. All 14 remaining times including 23 have finer peak below 95.13. The finer determinant defect stays below .033 ppm and the edge peak below 5.291 ppm. These are selected samples only. This correction has not been tested on the entire time family.

| Item | SHA-256 |
|---|---|
| Archive 16747423672 | 0919681893f9975ec8840adb4e1e5c9d8978f8e6cb1bf7e9050f73c3569f283f |
| quartic-polar.npz | 02dd91fd44fc5846afa74467f3cf1edbc3c017550d6ab7f1c528bc535a475ca9 |
| Finer diagnostic | 114b52a1816a048d53f52c2ba26b180387fc199d1bcefe809be10b50c8441609 |

## True two-sided curvature and support after the straight transverse graph

[Program](../scripts/r940_the_straight_transverse_graph_with_true_support_both_curvatures_and_a_tangent_material_chart.py) at 469d4826fcf1071d7c9797f8849c484425e17c56, [run 49279204279](https://github.com/Rogerhu12/math-research-public/actions/runs/49279204279), job 151617294601. Use the [straight transverse chart](../results/R940-a-single-transverse-scalar-with-degree-ten-geometry-for-the-entire-nearby-thick-sphere.md) on the original forty-span input with $Z=X+uLX$. Use the same 18949-parameter spaces as the regular height test. Replace the independent normal velocity by the actual scalar and inverse map. In the linearized alternating solve impose also the first variations of both signed curvature margins along the original nearly active principal directions. Use directions with original margin below .0956, ask for 80 micro-units of margin and weight negative margins by .004 in the displacement solve. The solver is approximate and the nonlinear audit checks both true principal curvatures and the transversality quantity with $b=.298686$. All projections use the interpolated 80 ppm comparison of the regular height test.

The training grid uses four radial samples per original span and 720 angular divisions. The audit uses six and 960 with all coefficients frozen except for a common step multiplier within each time, selected among $0,.125,.25,.5,.75,1$. At each time take the best audit value with positive sampled margin.

| Time | Original finer peak, ppm | Linear training at full step | Finer full step | Selected fraction | Selected peak | Selected minimum $1-b\max \lvert\kappa_i\rvert$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 79.869 | 77.527 | 85.472 | .25 | 79.546 | .001217 |
| 27 | 78.926 | 66.177 | 78.563 | .50 | 72.028 | .001958 |
| 37.5 | 78.188 | 65.585 | 74.719 | .75 | 73.323 | .001005 |
| 71 | 45.843 | 33.018 | 34.448 | 1 | 34.448 | .015789 |

The actual sampled support $M\cdot L(Z-bM)$ is above .05831 throughout these four audits, and even the full steps move positions by less than .000086. The full steps at 0 and 37.5 have negative focal margins. The positive margins in the table concern just the chosen samples, with the step multiplier selected on that audit. The initial pose remains limiting and no whole-motion improvement over the certified 79 ppm input follows.

| Item | SHA-256 |
|---|---|
| Archive 16748467365 | 7c4edbaa101f28e9a6af4ccf926fd7283aaf0cc594bac4783150a8cb9573d2b0 |
| transverse-controls.npz | 6be33ad3625f92888373baad47507d9e3b0cfb633830a4bb5cb6bfd66c4984a5 |
| Finer retests | 5adbdc93382158b746b69d74d1a7b921e578420fb1e8e1e8f2c3c0e38ca0f9d3 |

## One shared area metric with sixteen quartic potentials

[Program](../scripts/r940_symmetric_area_metric_and_all_polar_responses_in_one_orthogonal_shear_projection.py) at a9030431c316378d5fd9cb3f6e424385e29fa137, [run 49280410656](https://github.com/Rogerhu12/math-research-public/actions/runs/49280410656), job 151621451385. Keep the sixteen times and the quartic radial space. Add one traceless comparison field in the orthonormal middle frame, constrained to transform equivariantly under the horizontal exchange. On each mirror set this field to zero. The fit includes the exchanged times through this symmetry.

Let $J$ map a zero-trace-jet potential to the two linearized shear components. With the same $J$ at every pose, orthogonal projection for a trial stack $r_i$ of desired changes $Jx_i-c$ reduces to the projection $P$ onto the range of $J$. If the spatial symmetry projection $S$ commutes with $P$, take
$$
                Jx_i=P r_i,\qquad c=-S\operatorname{mean}_i (I-P)r_i .
$$
The residual lies in the orthogonal complement of the individual ranges and its sum has zero symmetric projection. These conditions verify least squares. Here the mirrored angular knots and the velocity transformation preserve the range, and the waist rows of the velocity change are zero. The numerical version uses a small diagonal regularizer. The alternating sphere projections use the disk of admissible shear at each sample. The initial traceless peak 530.52 ppm reaches 94.09 after 80 iterations. The projected dual estimate is 78.13. It is a diagnostic for the linear sample space, with no interval check.

In the mixed chart the actual reference label is $(v,\theta+a)$. Interpolate the fitted common traceless field at that location, rotate its components into the mixed orthonormal frame and exponentiate the symmetric matrix. This gives positive determinant one relative to the middle. Reprice the Taylor model against that matrix without refitting the center or the sixteen coefficient vectors. The 480-division peak is 94.099 ppm rounded up. The 720-division peak is 95.572 ppm rounded up at time 27, near $(.05891,.00873)$. Time zero reaches 94.59, compared with 166.39 before moving the center. Eleven of the sixteen finer peaks are within .012 radians of a meridian. The edge defect is below 5.291 ppm and the determinant defect below .034 ppm. There is no all-time or interval bound from these samples.

| Item | SHA-256 |
|---|---|
| Archive 16746539339 | 88fb41d7af2ca90608daec7b3011b378d2465b4a910ba153b2aec98b61ef982f |
| symmetric-area.npz | 623851703247776de908980b561eb07d18ac5dba92bb98b2f54a52d15b86eb94 |
| Finer retest | e69ee7574a3adbfbeb57eb04cca574d26a0286a56a3e079905fa48933f3d37bc |

## Full-label rechecks in the transverse graph search

[Program](../scripts/r940_repeated_physical_graph_and_material_pressure_rows_on_an_unthinned_geometry_grid.py) at c8aabf861d535ff76605eccdfd1270e46c99e860, [run 49280036893](https://github.com/Rogerhu12/math-research-public/actions/runs/49280036893), job 151620173222. On the same unscaled four poses as the [straight transverse test](#true-two-sided-curvature-and-support-after-the-straight-transverse-graph), differentiate the interpolated target in the inverse material map term. At each of six outer steps add the 3900 labels with the highest current proposed spectral error to an initially thinned regular grid. Ask for a linearized focal margin of 270 micro-units and require the nonlinear training line search to pass both true principal curvatures, the actual support criterion and the position gate on all 960 angular divisions and five radial labels per span. Apply the accepted coefficients again with 1200 angular divisions and six labels per span.

| Time | Full training peak, ppm | Original finer peak, ppm | Finer full update, ppm | Minimum finer focal margin |
|---:|---:|---:|---:|---:|
| 0 | 78.836 | 80.000 | 79.426 | .001475 |
| 27 | 69.163 | 78.926 | 70.156 | .003842 |
| 37.5 | 69.356 | 78.226 | 77.849 | .004264 |
| 71 | 30.932 | 45.847 | 31.594 | .015793 |

The minimum sampled support stays above .05831, and the largest sampled actual position change is below .000008. The true focal retest now has positive sample margins throughout the four full updates. There is still a substantial difference between the training and independent spectral results, especially at 37.5. The reference is evaluated separately at each grid. All six training blocks reached small Newton increments in the 80 ppm center, but **three of six finer blocks stopped at the 40-iteration cap**, with maximum final step estimates .693, .920 and 1.474 ppm rounded up. This affects the numerical choice of comparison center. The table reports the actual returned matrices, without assuming exact centering or a shared interpolant across grids.

| Item | SHA-256 |
|---|---|
| Archive 16748790637 | cad8859dba5742f280a1e115032790fa0f1898f925237e8a0904206ab66d927a |
| real-pressure.npz | 3e7ad1baaed872821cc11a66eede608ef6a3885f105cc9dcee586196610375aa |
| Finer retests | a7efd362be47cf7c965fb31637e83cd9766b879c04cfee0637f4a64cd0d6d707 |

## Refining both meridians at once

[Program](../scripts/r940_refining_the_symmetric_shear_near_both_meridians_with_true_quartic_polar_decay.py) at 8c1a3338d2c3c04958953caac02143a466c36eb0, [run 49281507422](https://github.com/Rogerhu12/math-research-public/actions/runs/49281507422), job 151625237970. Repeat the preceding joint symmetric area and shear fit on the same sixteen poses. Insert the half knots of the first and last sixteen of the 240 angular spans of the scalar potential. Keep the quartic polar decay and fit the resulting 28514 coefficients per pose on 720 angular divisions and five radial labels per span. The sampled training maximum is 91.108 ppm and the edge defect stays below 5.272 ppm.

Reapply the same potential and center with 960 angular divisions and six radial labels per span. The maximum rises to 137.234 ppm at time 24 near $(v,\phi)=(.1418,1.56752)$. Its sampled shear alone exceeds 137.21 ppm. In particular the half-knot location in the last angular span can escape this training grid. The edge and determinant defects stay below 5.291 and .035 ppm respectively. All quantities are numerical values in the same coordinate Taylor model. This refinement does not improve the previous independent test.

| Item | SHA-256 |
|---|---|
| Archive 16749735318 | 3918fe3b9619803ce9f74612999247760b01a24222b0d54509998dd4c717881b |
| meridian-shear.npz | ea430892a9d33ef9dd64ab4e28957e751c547b629370c797bba82e58411e495e |
| Independent retest | 5c3fa69d017a5cb9a4f30996a75fa7beb48132f920e18fb174c54b3aa94896e8 |

## A common material response across 143 poses of the repaired motion

[Program](../scripts/r940_full_143_pose_material_projection_on_the_repaired_knot_45_trajectory_with_unrestricted_center.py) at 3f68f5073f0ca57f28794bf6f216d590c2ca198b, [run 49280994120](https://github.com/Rogerhu12/math-research-public/actions/runs/49280994120), job 151623491909. Start again from the [40-span physical motion with vertex 45 repaired](../results/R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md). Keep its physical images fixed. The following figures are exploratory, using the original Cartesian position jets.

Use mirror-compatible material coordinates $(v+u,\phi+w)$ with two tensor-product cubic splines on the original 102 radial spans and 80 angular spans. At the waist take odd $u$, even $w$, reversing those parities at the meridians. Both spline parts vanish to order three at the pole. Compose with a diagonally stretched polar plane, with two exponential factors switched on by a $C^2$ quintic between radial parameters .72 and .93. There are 16081 coefficients at each of the 143 times including half steps, interpolated by the quadratic Lagrange weights on each link. Subtract the terminal first-half coefficient vector in every row to keep the middle fixed. Reverse and exchange on the second half.

Linearize the pullback on one interpolated 80 ppm barrier center using the Lie derivative. Use the same linear operator in each time column and allow any symmetric correction to the reference at each label, with the second meridian related by exchange. **The Newton iteration at some labels reached its cap of 40, with the largest final step estimate 4.790 ppm.** All original matrices remained strictly feasible at the returned center on this training grid. Take 32000 high-price labels and a regular subgrid, 54052 labels in the union. At each of 72 pressure steps project onto the joint tangent and center variables using a normalized sparse least-squares factor with ridge $10^{-8}$, then cap the spectral cone in each row. Among these linearized iterations the best maximum is 74.897 ppm at iteration 68, counting from zero.

Retest the full coordinate displacement and Jacobian at several multiples using a first-order Taylor expansion of the derivative of each physical position in the coordinate displacement. Recompute the optimal free comparison price over both halves, independent of the training barrier center.

| Radial labels per span | Angular divisions | Time steps per link | Zero | 1/8 | 1/4 | 1/2 | Full |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 720 | 2 | 76.960 | 76.441 | 78.034 | 82.085 | 90.332 |
| 5 | 960 | 4 | 77.191 | 76.655 | | | |

Values are in ppm rounded up. The independent peak at the one-eighth step lies at $(.27602,.35834)$ to the shown precision. A sampled reduction survives on both grids. There is no control yet of the Taylor remainder, the gaps in space and time, or the global inverse of this coordinate correction.

| Item | SHA-256 |
|---|---|
| Archive 16748972146 | a6c62ce98365c8339481903e6f1469c6317e63875a285fdbeb9f9a1ff53e70ba |
| node-143-charts.npz | 0a832e2b7fc5b86a08cff7f340109640d4a5df33c8187f76c765e80b824bd916 |
| Half-time grid | a1cb4cc91a0e232bc496c1dd2416dab41293716881d25d3be2afaf84888da10f |
| Quarter-time grid | 0aaeef4f79dbf28c39caab6353a1d5ba3c7bb0eabd4bd08d43e8b8155a8e22fb |

## Testing true radial shifts on the unmodified physical images

[Program](../scripts/r940_compact_material_shifts_on_three_angular_arcs_with_the_exact_moving_radial_argument.py) at fe6b3739d13802be3d8f2d3d4fcf507e7bf20228, [run 49284143121](https://github.com/Rogerhu12/math-research-public/actions/runs/49284143121), job 151634283239. Return to the original 40-span sphere with the 123 compact terms, before any physical vertex patch. Test changing only the material radial argument on the side reflected in the second half. For each angular center $m=55,97,110$ use the sum of the five centered cubic cardinal splines with centers $m-2$ through $m+2$ in the comparison angle $x=480\phi/\pi$. Multiply by $v-v_*$ in the span of mesh indices 76 to 77. Continue by quintics with matched second jets, cutting off to zero over 73 to 76 and 77 to 79. The corresponding $v_*$ are .275425, .28435, .27245. Change one vertex in the first half, at time 3, 4 or 45 respectively, extending by affine interpolation. The first-half angle where it acts is $240-x$.

On the selected spans enclose both the original metric and its radial derivative from the spatial Bernstein controls, including the neighboring spans. For a radial shift $\rho(t)u(v,\phi)$ and its unscaled differential $P$ in the material frame the metric correction is
$$
   \rho\big(u H+P^TM+MP+\rho P^TMP\big),\quad
   M=G_t(v+\rho u,\phi),\quad
   H=\int_0^1 \partial_vG_t(v+s\rho u,\phi)\,ds .
$$
Use the hulls above for $M,H$. This accounts for the true change of argument throughout the time interval. Only the listed central spans were tested.

On the two pairs $(54,76),(55,76)$ the amplitude $-.65$ millionths passed the 77 ppm threshold. On $(96,76),(97,76)$ minus one millionth passed the same test. On $(110,76),(111,76)$ no amplitude among $-1,-1.75,-.65,-2.5,-.40,+1$ millionths passed even at 77.6 ppm. Failure is inconclusive. The lower contacts at times 3 and 9 on the other angular side are still untouched in this test.

| Item | SHA-256 |
|---|---|
| Archive 16751180080 | 7380d9d31d77dec7ed46d551fc55b75920281872184995c7f47ae302f5ca7c3b |
| material-shift.json | 223f20a4c68fc6e5bef4bfbf71f1ff9c4e11e5c26ec7ec96aca42f56691a7c4c |

## All 144 cells of the first radial trial

[Program](../scripts/r940_all_changed_material_cells_for_the_three_true_radial_relabelings_of_the_forty_span_family.py) at b715c72d252bc1b41b80f03a05b37efb22989a18, [run 49284909552](https://github.com/Rogerhu12/math-research-public/actions/runs/49284909552), job 151636936850. Use the same profiles as in the preceding one-sided experiment. Verify the entire support $m-4\le j<m+4$, $73\le k<79$ for each center. At $m=55,97$ use $-.65,-1$ millionths as before. At $m=110$ take $-.70$ millionths on the reflected side at first-half vertices 2, 44 and 45 and $+.70$ millionths on the direct side at vertices 3 and 9. Each time function is piecewise affine with every other vertex zero. In the interval formula allow the inner $\rho$ to have either sign and retain the exact signed time controls in the outer factor.

Of 144 cells, 134 pass at 76.5 ppm. Four more pass at 77 ppm, four at 77.25. The entire support of center 97 passes at 76.5. The wider paired cells at $j=52,56,57$ in span 76 require the 77.25 test on the center 55 support. The same two pairs $(110,76),(111,76)$ remain unresolved at 77.6 on the center 110 support. Thus the independent time gains chosen here do not yet certify the whole motion. A search allowing a second spatial profile and independent coefficients at every active time is in progress.

| Item | SHA-256 |
|---|---|
| Archive 16749713308 | 1c50e8c32bdc01961f77d07dee3f9271df82b6bc4192ed8a850ebefee7a07b0b |
| full-material-shift.json | 9183c0a86c953a3a2130c9ea9d17dbe6a8d2956f1ee61e9c30ee687cce1291f7 |

## Full repricing between material pressure rounds

[Program](../scripts/r940_reprice_every_material_label_and_keep_the_missed_high_pressure_rows_of_both_meridians.py) at 0df776551c16f59c566a3641f9c0ae6d433679c7, [run 49283049668](https://github.com/Rogerhu12/math-research-public/actions/runs/49283049668), job 151630536868. Resume the [143-pose coordinate search](#a-common-material-response-across-143-poses-of-the-repaired-motion), with the real knot 45 repair in the physical family. Use the middle operator and replace the 80 ppm Newton barrier iteration by a geometric search for a common symmetric tensor independently at each spatial label. For the active labels bisect from a 62 ppm floor to within .025 ppm and subtract the fitted center in the linearized model. The final independent price routine uses its own finer tolerance.

Start with 960 angular divisions and eight radial labels per span. The sample includes every original knot in angle. Include a fixed regular subset and add at least 13000 previously unselected high-price labels per round. After 46 spectral pressure iterations at each round, take the indicated fraction of the candidate. Reprice the entire grid and recenter. The largest absolute final coefficient is .450168 in millionths rounded up.

| Round | Rows of spatial labels | Fraction | New linearized peak in ppm |
|---:|---:|---:|---:|
| 1 | 37685 | .35 | 77.089 |
| 2 | 50686 | .28 | 75.821 |
| 3 | 63686 | .23 | 75.169 |
| 4 | 76687 | .18 | 74.736 |

Selecting a common multiplier among $0,.125,.25,.5,.75,1$ gives .75 in the nonlinear coordinate test using the physical two-jet Taylor model. On the training grid the new price is 74.626 ppm, compared with 77.005 at zero. On 1200 angular divisions and nine radial labels per span with four time steps per link, it is 75.881 ppm, compared with 77.200 at zero. The finer peak has moved to $(.2850111,.7291113)$. These figures include both orientations and a free common reference at each tested label. They give no continuous-time certificate or Taylor remainder control.

| Item | SHA-256 |
|---|---|
| Archive 16749988411 | 17137b14e556e09848d722e66c4dfa7cda1abd8ea31cd898f9606bc3b2dbfe4d |
| chart-repriced.npz | 5cf74b5c2472514a6e62e0a19b01b910c9269d22b70a2ac5ef1773e68166a363 |
| Training grid | 86e41fb165318b04132c0a42c5b4b122809ec69735018a8f03bccb5553bfce84 |
| Independent grid | 477b59888e35de33a2e9eb0a7f7a71ea02cb8d4cac0975385eb8946de2af23aa |

## Other radial shifts with independent material coefficients at the vertices

[Program](../scripts/r940_independent_radial_material_functions_on_the_three_secondary_pressure_clusters.py) at bfbd9f8dc330aeb38e49c5a22ccbc56100348011, [run 49285502271](https://github.com/Rogerhu12/math-research-public/actions/runs/49285502271), job 151638979044. Apply the [independent two-profile radial method](../results/R940-the-original-forty-span-images-below-77-25-ppm-by-moving-only-the-radial-material-coordinate.md) to the original physical inputs, with the three parameter rows and candidate time sets in the routine run. Include initial material time where indicated and use 14 interpolation steps per link in the numerical selection. Every proposed integer plan then gets a separate interval test in its support.

| Center | Cells | Passed at 76 | Additional at 76.5 | Additional at 77 | Additional at 77.25 | Additional at 77.64 | Unresolved |
|---:|---:|---:|---:|---:|---:|---:|---|
| 55 | 72 | 59 | 3 | 5 | 2 | 1 | $(50,78),(53,76)$ |
| 97 | 60 | 53 | 7 | 0 | 0 | 0 | none |
| 65 | 48 | 41 | 4 | 2 | 0 | 1 | none |

The larger support at 55 creates a new boundary problem. The center 97 support matches the 76.5 level of the earlier, smaller one-vertex correction. These three plans together do not improve the existing whole-motion guarantee.

Archive 16749768754 SHA-256 14d1f79ed15f9ac970f23f6ef2fe4bbdd44a827c24dd46bfcb21aec2b7063294.

| Center | Chosen integers SHA-256 | Support test SHA-256 |
|---:|---|---|
| 55 | f9074f76acf0ec6329669aa8a4b84b1696a996622107c2b24e0c452eb652b302 | 0a9e05b911bbe89285086e9939e9e7f7f9f9a47e54dfb57818de3a02d38de7b5 |
| 97 | e54590a59abc3bcb052f3ac8bed7abaf48ac62fe8c5c20c0ad6eb960422f1a85 | d098bbe88fe6f6e61b0eb6f80976ae41192db37b9e2329f8687036ace21c1b3d |
| 65 | d423023a068cc049891bdaf2c0628b888bd018e4beb2d17b86ce7d862c014c01 | a58f7b0f3a5c81f846c7c1ea6b75bbddb0858177c894ba2419335e2083195360 |

## Independent transverse heights and inverse coordinate maps with a single tensor

[Program](../scripts/r940_joint_transverse_and_material_positions_with_one_symmetric_metric_after_all_four_scalar_adjustments.py) at 088b324833c7a22ba39d87d8302ad79102e95fd7, [run 49286751279](https://github.com/Rogerhu12/math-research-public/actions/runs/49286751279), job 151643323372. Start from the [four physical adjustments](../results/R940-a-whole-sphere-with-exact-area-everywhere-and-the-entire-metric-on-three-closed-mirrors.md) at times $0,3,4,9,22,24,37.5,45,71$. Compute the adjustments with six radial labels per span and 960 angular divisions, setting the area target numerically to 23.06099610645241. The maximum absolute axis logarithm and fourth coefficient are below 33.123 and 8.820 millionths respectively. Retain these same parameters at all test resolutions. The edge and area conditions in the theorem are exact for its construction. This new run only uses quadrature, and the subsequent free physical update can alter both conditions.

At each time use the [transverse chart](../results/R940-a-single-transverse-scalar-with-degree-ten-geometry-for-the-entire-nearby-thick-sphere.md) and a two-component inverse material map with 5649 scalar variables in total, on 49 radial knots and 40 angular spans. The reference frame comes from the physical middle. In the linear solve give each label and time two matrix variables, one for the pulled residual and one for the trial center. One projection fits the residual by the actual linearized graph and material columns with focal rows, and takes the symmetric mean for the center. The other projection keeps the average of the two matrices and clips their difference to a spectral ball. The dual updates use relaxation 1.58. Include 98328 spatial labels and repeat 90 times. The last sampled linear spectral maximum is 76.133 ppm. The worst shortfall from the chosen linear focal **reserve** is 58.319 millionths.

Recompute the nonlinear graph, actual normals and both curvature signs using radius .29868. At each resolution apply the same interpolated center increment in the independently recomputed middle frame. Compare with the inverse coordinate map by evaluating the interpolated tensor at the moved coordinate. At level zero the comparison tensor already includes the center increment. The following values are sampled only.

| Angular divisions | Radial labels per span | Zero step ppm | Half step ppm | Full step ppm | Full minimum focal margin |
|---:|---:|---:|---:|---:|---:|
| 480 | 4 | 138.995 | 107.933 | 87.297 | .00001165 |
| 720 | 5 | 140.279 | 109.099 | 86.478 | .00001447 |

The finer peak is at time 37.5 near $(.0174,.07636)$. The maximum sampled change of physical position is below .00002574 and the minimum anisotropic support test exceeds .05831. The middle graph and material maps in this solve have no final exact exchange projection. Neither all-time coverage nor interval verification is supplied.

| Item | SHA-256 |
|---|---|
| Archive 16748964909 | b3c2d0853d703c5dcbb768f68e12247873a6536387510299ac410a7d6ccf14c8 |
| joint-graph.npz | 6d0dc935a75b03f95ca9db82b425b4e20136927cea3b7f90fdae4b43b1b52ff3 |
| Training retest | 89eb560bc7f69961528d7b85981ce06745ac533ed58e567a6375188654270df6 |
| Independent retest | 97be85f0fee39fdb52757b3c950a0ac70d7c831d284ead1583984c0ca6b27e00 |

## Preserving physical mirror curves and correcting area after the graph

[Program](../scripts/r940_keep_the_mirror_curves_and_area_while_solving_the_joint_interior_graph_and_material_maps.py) at f49f1cb8f81b0853e1e113ac8a643b1ca429f4e0, [run 49287607290](https://github.com/Rogerhu12/math-research-public/actions/runs/49287607290), job 151646338120. Keep the nine poses and numerical four-scalar inputs of the preceding trial. Restrict the graph to the interior by discarding the first even radial control, the extra polar ramp, and three angular controls at each end. The remaining angular support avoids the narrow curvature strip. There are 5331 unknowns per pose including the inverse maps.

Project onto the kernel of the first variation of total area, using the constrained least-squares solution obtained by one extra linear solve for the area row. Restore the numerically measured original area after each actual trial using the additional scalar in the [quadratic correction theorem](../results/R940-a-quadratic-area-correction-for-interior-changes-with-the-entire-thick-sphere-budget.md). Symmetrize the middle graph and the material map coefficients at the end. Use radius .29871 in both focal signs. The physical graph and the final area field keep all mirror positions. The inverse coordinate changes preserve the mirror arcs as sets.

| Angular divisions | Radial labels per span | Zero step ppm | Half step ppm | Full step ppm | Full minimum focal margin |
|---:|---:|---:|---:|---:|---:|
| 480 | 4 | 130.868 | 102.355 | 89.444 | .00018957 |
| 720 | 5 | 131.211 | 102.014 | 88.042 | .00018190 |

The finer peak is at time 22 near $(.094425,.017453)$. The maximum sampled change of physical position is below .00002269. In both full-step retests the absolute additional area coefficient stays below $3.128\cdot10^{-9}$. The area integrations are quadrature and the hypotheses of the quadratic correction theorem have not been checked over the continuum. This remains a simultaneous numerical retest of the nine poses.

| Item | SHA-256 |
|---|---|
| Archive 16750499827 | beda2455514d22e420ed82a43fd7eee5c58b1ef926abb2e9561a506aca615e36 |
| interior-graph.npz | abbe5e5268f55e12f0e1fb29f1758cca8d3f14056a24c5179b34faaf26a0aea1 |
| Training retest | 263bb3592899d94bc8754ef85866485260499957c71c833b9c99dbff9ca0db34 |
| Independent retest | 6ce966fd64b8c954c7cec7125c5125b9c36ed5d535df7e05c16fb8a71c6fc47d |

## A radial perturbation of the last contact on the original seven-patch images

[Program](../scripts/r940_true_material_changes_at_the_last_pressure_of_the_seven_physical_patches.py) at 734508f0365496fcdc6dd0a54d876072d3142671, [run 49288814496](https://github.com/Rogerhu12/math-research-public/actions/runs/49288814496), job 151650529425. This test keeps the physical patch at $c=111$ of cb36ac756573a9f9b5d662d51f3c7538d6f6c76b with two radial functions. It predates the separate three-radial-function physical replacement. The integer list chosen.json comes from archive 16749799250 with SHA-256 2aadbb3074fceec848bd310e6d85a4ef4439e6c6d32ae21df84bf89296eacf97 for the list itself.

On comparison side 1 at vertices 45 and 46, use a radial shift $10^{-10} n P(v)\sum_{i=109}^{113}B(x-i)$ with $P$ as in the [original radial argument proof](../results/R940-the-original-forty-span-images-below-77-25-ppm-by-moving-only-the-radial-material-coordinate.md), now centered at the exact decimal .28534166666666666666666666666667. The two signs of each magnitude 600, 900, 1600, 2250, 3500 and 5000 all failed to certify 76.5 ppm in pair $(111,76)$. With $n=-900$ all other 47 pairs in the closed support passed at 76.5. Failure of the enclosure does not establish a lower bound. Archive 16753790525 has SHA-256 2f0c52534c2804d24b92533c855de99ff8bcd9af915376a781e19e152c75dcf1. The hash for material-111.json is 1de0d02605200196a9a35e7277fc3c515891ff30cad1db1d7b355da95f7f153a.

## Refining both material variables on the nine calibrated physical images

[Program](../scripts/r940_joint_area_null_physical_and_material_corrections_at_every_angular_half_knot.py) at 77d8a968aebbfea7ab5a73ec492dd0b29356c7a4, [run 49288430377](https://github.com/Rogerhu12/math-research-public/actions/runs/49288430377), job 151649196165. Keep the physical graph space of the mirror- and area-preserving trial. Use all 102 radial cells and 80 angular intervals for both components of the inverse material map. The system has 17691 variables per pose, with 196248 training labels and a common free tensor on that grid. Use 210 iterations and retain the best combined spectral and focal merit. The program chooses iteration 199. Recompute the area restoration, the ordinary first variation of area, both physical curvature margins and the spectral error against the interpolated common center after the actual chart map.

| Angular divisions | Radial labels per span | Zero step ppm | Half step ppm | Full step ppm | Minimum full focal margin at .29871 |
|---:|---:|---:|---:|---:|---:|
| 480 | 4 | 139.238 | 97.947 | 70.5081 | .000091107 |
| 960 | 6 | 140.427 | 99.612 | 83.1158 | .000086361 |

The zero-step center here is the newly fitted comparison tensor. The independent peak moved to time 0 near $(v,\phi)=(.270467,.623410)$, followed by time 45 near $(.270467,.783762)$. Thus the training maximum is optimistic. On the finer grid the largest physical position change is below .00003626 and the largest uncorrected graph differential norm below .000870. The absolute first variation of area is below $2.095\cdot10^{-9}$ and the extra scalar restoring area is below $3.372\cdot10^{-9}$ in absolute value. All statements in this section are numerical on these grids. No continuous spectral or curvature bound follows yet.

| Output | SHA-256 |
|---|---|
| Archive 16753351161 | dc6ec156d1ffd0a6c0954f7257ab9f5fa435daddd841946278892e6f658d613a |
| fine-interior.npz | eb5f96a9866193142ac360768658d35b8945703dbc0843307760ca451f4a800f |
| Training retest | 0e0c9b02df5d87f1642071d8b3d8583ebc64d4a4c54b2afb6774dabbc25441c7 |
| Independent retest | 1695e9c3e7df585b1fca059cb4f6ba33f730aa9d797832c6e03aded48b84159b |

## A two-coordinate material change across both kinds of knots

[Program](../scripts/r940_a_pair_of_material_coordinates_crossing_both_original_mesh_directions_on_the_forty_span_sphere.py) at 972210912353de1d2f8f748bf6d756cd838ea345, [run 49289786280](https://github.com/Rogerhu12/math-research-public/actions/runs/49289786280), job 151653903515. Return to the original forty-span images on the same support as the [radial construction](../results/R940-the-original-forty-span-images-below-77-25-ppm-by-moving-only-the-radial-material-coordinate.md). Use its two basis functions for **each** component of the shift $(u,w)$ in $(v,\phi)$. Coordinates are on the representative side, so a positive $w$ on side 1 shifts the reflected original angle negatively. Check the two arguments by integrating the two first derivatives of the physical metric on the segment to the new point. Include the angular and radial neighbor boxes simultaneously. The angular derivative of each Cartesian column is taken before angular degree reduction. Its inner products with the old columns, including the transposed terms, enclose the full angular derivative of the metric.

In the fixed frame let $P$ be the derivative of the shift and $M$ the metric at the moved point. Write $C$ for the bilinear interpolant of the reference metric at the four spatial corners. Enclose $P^TM+MP$ by evaluating $P^TC+CP$ with explicit products of $P$ and the four bilinear weights. Bound $M-C$ by the hull of the pre-shift control differences plus the same integral allowance. Use intervals for $P^TMP$. The search ran 48 cuts with a magnitude tax of .010, at most .65 micro-units per coefficient, and 16 training times per link. Its center estimates had a persistent gap. Four side and time pairs survived rounding. On the 60 closed support pairs the interval implementation returned the following first successful thresholds.

| ppm | 75.75 | 76 | 76.5 | 77.25 | 77.64 |
|---|---:|---:|---:|---:|---:|
| Count | 50 | 4 | 4 | 0 | 2 |

The last two are $(110,76)$ and $(111,76)$. This search therefore did not improve the existing 77.25 ppm radial certificate. It provides a way to test shifted angular arguments in addition to the original radial variable.

| Output | SHA-256 |
|---|---|
| Archive 16752333462 | 75acee5f6d57ec36b4eb0018f44466fe3c9ece492040f440e6d229360943f3a8 |
| chosen.json | 3a69289a3dfee4419ace00b3bce69629029f8f986704420e9dab3cf459fdc47b |
| support.json | db2cef422165afef9ea4547412e85dacca491a10396b27bba6e28c20ec069882 |

## Quarter angular knots and a different radial retest

[Program](../scripts/r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart.py) at 88241e7a41ccc084be554899783a5bba2ef956ef, [run 49290277211](https://github.com/Rogerhu12/math-research-public/actions/runs/49290277211), job 151655620680. The same 17691 controls per pose now train at all 960 angular divisions and four labels per radial span. Keep the 320-step search, with its large sampled strain matrix stored in single precision only during fitting. The full graph and material calculations at the saved step are in double precision.

| Angular divisions | Radial labels per span | Zero step ppm | Half step ppm | Full step ppm | Full minimum focal margin at .29871 |
|---:|---:|---:|---:|---:|---:|
| 960 | 4 | 142.260 | 97.869 | 69.9863 | .00015417 |
| 1200 | 7 | 142.340 | 98.172 | 83.85495 | .00015495 |

At the finer resolution the absolute graph slope is below .000970, the physical position change below .00003460, the area first variation below $1.148\cdot10^{-9}$ and the restoring coefficient below $2.208\cdot10^{-9}$. Time 0 peaks at $(.2869,.899281)$ while time 45 peaks near $(.173429,.880955)$ at 83.8035 ppm. Doubling the angular training resolution alone has not closed the large gap between training and retesting. These values use the interpolation of the fitted common center. Recomputing a center in the new material coordinates is a separate test.

| Output | SHA-256 |
|---|---|
| Archive 16751993330 | 3ec73494f44fdd02105fc45f7e6a5f5f484b12d17b26ba1b106d722b932f1a31 |
| quarter-interior.npz | 16cf664b47df1e58d266de9fb1d26fc4e7bd5f01694d8a5889398518d7cb0811 |
| Training retest | 238dcf1c5ef14719f5bae9c928ef4e0414845442357dcf59392246b3c8102e12 |
| Independent retest | b7317117485bf13941be0dc21b6b011aad99598e297c1b056996ff10ae35fe35 |

## Independent graph in a smooth interpolant of each actual normal

[Program](../scripts/r940_a_smooth_normal_direction_for_the_full_interior_graph_and_both_material_coordinates.py) at 26bb28bd21bcd5442cc972b11a3a2184ccf806d1, [run 49290767743](https://github.com/Rogerhu12/math-research-public/actions/runs/49290767743), job 151657314391. On each calibrated surface sample its actual oriented unit normals at the 102 by 240 original cells' knots, with the limiting pole value, and interpolate each component by a bicubic spline $V$. The physical displacement is $sV$ with a scalar cubic spline $s$ on all 102 radial spans and 80 angular intervals. Cut out the first even radial control and the first and last four angular controls. All derivative rows use actual derivatives of $sV$ through order two. The linearized area projection and the nonlinear area adjustment are unchanged in form. The new direction goes into both operations and the two signed curvature tests. Use 23381 coefficients per pose counting both material coordinates.

| Angular divisions | Radial labels per span | Zero step ppm | Half step ppm | Full step ppm | Full minimum focal margin at .29871 |
|---:|---:|---:|---:|---:|---:|
| 480 | 4 | 144.020 | 100.592 | 68.6457 | .00012745 |
| 960 | 6 | 144.020 | 101.357 | 82.7676 | .00008251 |

On the finer grid the absolute dot product of the spline direction and the unit normal exceeds .99850, the graph differential norm is below .000818, the physical shift is below .00003217 and the absolute first variation of area is below $3.046\cdot10^{-9}$. The peak with the fitted center interpolation occurs at time 45 near $(.173167,.880300)$. The conditioning of the direction has improved but the spectral retest still differs from the training value by over 14 ppm. All values here are sample diagnostics.

| Output | SHA-256 |
|---|---|
| Archive 16754686176 | 53ed38d0867e5f64938c555a0158c691e0c73a5d8c69bfbb355e7552623a423a |
| normal-interior.npz | 36df1ba0e88844fcab7282997d36da8205e507c87bb7f3d786c77fe39d6571e9 |
| Training retest | d5d72f30159a903d00267fe1d01e55e693e93376cb7525ec92351ab4b3fd936f |
| Independent retest | 93b634b47c43a4d7bdb402735a72e37033fbb46272078b8890145dea9b7e5d14 |

## Choosing a center at moved material labels and freezing it

[Program](../scripts/r940_a_new_center_after_the_full_inverse_material_map_with_a_fixed_nine_pose_area_repair.py) at 5f263eaa560a44ada31ea19487a427a3587ec8b4, [run 49292509759](https://github.com/Rogerhu12/math-research-public/actions/runs/49292509759), job 151663324683. Recover quarter-interior.npz above. Take its physical graph, three axis scalings, initial area coefficient and full material map for each of the nine poses. Recompute the extra area coefficient on the 1200 by 7 grid and freeze those nine numbers for the 1440 by 8 retest.

At the original physical label form the new material label and its Jacobian $J$ by the prescribed inverse registration. Use the two physical columns times $J^{-1}$ to express the actual metric in the material frame. Compare to the middle reference, interpolated as three scalar fields on the 1200 by 7 grid. Only to fit the center, return the small difference in these normalized coordinates to regular label nodes by spline interpolation and three fixed-point corrections. Use both angular sides and both spectral signs to propose a free center on that grid. In the numerical retest evaluate the material map and the pushed physical columns directly for each actual pose. Evaluate the reference and center at the moved label. The physical columns never use the interpolation that generated the proposed center.

| Divisions | Labels per span | Center source | Direct sampled maximum ppm | SHA-256 of retest |
|---:|---:|---|---:|---|
| 1200 | 7 | First grid | 76.65363 | 8a593ee0a00b95dedcf4e2eef8252f145c561c7f85b941dfd98225fd08e6b12f |
| 1440 | 8 | Fresh center | 77.18300 | 554be94cbfb9c1a2b8f080bdb0292a1fde14eab4f8d0074ba268bb1ad9bc7aed |
| 1440 | 8 | Fixed first center | 1126.56531 | 212d0f568803a0e68a1c52ba1423661289b8c7fe4df26890a08f3aeb8de1b297 |

The two separately refitted maxima are near time 0, $(v,\phi)=(.2695,.390)$. The unchanged center fails near the pole at time 24, $v=.9975$. The reference interpolation itself ends before the pole. This test does not furnish a working common comparison metric at the new sample points. Archive 16754775617 has SHA-256 700e586181209184350713df340bc271d7c1ddc16c391768466280d4a2139486 and recentered.npz has SHA-256 e4dbd35ce95ce23b777aa511292487c934e38ea57c7becd9050ca5a02005f67e.

## Independent material controls at 285 time nodes on the knot 45 physical family

[Program](../scripts/r940_285_true_material_vertices_after_repricing_every_high_label_of_the_repaired_motion.py) at c33a988471b116a439af7ad00f38bfdef621d737, [run 49286982322](https://github.com/Rogerhu12/math-research-public/actions/runs/49286982322), job 151644143212. Resume the 143-time material fit at scale .75 on the single knot 45 repair. Use its linear interpolants as initial controls at the additional quarter-link times. Keep all physical images unchanged. There are now 285 sets of 16081 real chart coefficients. At each of five rounds, retain the sparse coarse grid and previously added labels, add at least 13000 high labels, fit with 40 inner iterations, then reprice all 960 by 8 labels and both angular sides. The weights are .32, .26, .20, .17, .15. Active counts grow from 37684 to 89685. The successive maxima of the linearized free-center diagnostic in ppm are 75.01270 at entry and then 75.51562, 74.68877, 74.21710, 73.81360 and 73.81303.

| Angular divisions | Labels per span | Times per link | Scale | Sampled maximum ppm |
|---:|---:|---:|---:|---:|
| 960 | 8 | 4 | .50 | 74.78554 |
| 960 | 8 | 4 | .75 | 73.95530 |
| 960 | 8 | 4 | 1 | 73.81476 |
| 1200 | 9 | 8 | 0 | 77.21967 |
| 1200 | 9 | 8 | 1 | 75.90315 |

The independently sampled peak moves to $(.14984444,.53407075)$. The retest uses the complete chart Jacobian and the local two-jet Taylor model for the physical columns at moved arguments. It fits a comparison tensor on each sample set. The independent value is above the previous 75.881 ppm at four time subdivisions, so the training improvement did not survive the new temporal and spatial resolution. There is no uniform error certificate from this fit.

| Output | SHA-256 |
|---|---|
| Archive 16754282006 | 1342627ed6285f635f7ee3687a8fec39f9dd73e5c36597e223b41344cda8c95f |
| independent-285.npz | 45d7314e6863b8a1759ba72c2a86f5b00c116aca7efc2fd168199d3ef803c564 |
| Four-step retest | 607d26dcdb38c042fe2f8c5ff2cda9c60859719ff2c68aa7dea7daf7c8f31ca2 |
| Eight-step retest | 1ef0faa2d79c24aaac1fab22e660fc9e937c2ec6713055b0c4aaf92caab85648 |

## Testing the normal curvature on whole radial cells

The goal is to find one coordinate with nonvanishing normal curvature on each small pressure region, for each time. Use the raw scaled tangent columns $\partial_v F/L,\partial_\phi F/C$ and second derivatives with the corresponding scale factors. Dot the cross product of the two columns into the directional second derivative. The interval calculation first encloses each Cartesian jet separately, then forms the determinant. It takes the hull of all three independent coefficients across each entire spatial cell and one entire time link before testing any oblique direction.

The initial [program](../scripts/r940_noncharacteristic_meridians_through_every_cell_of_the_forty_span_high_pressure_region.py) at f6f94916d6cb7d659ef988c509860bb19b1d5fc3, [run 49293954093](https://github.com/Rogerhu12/math-research-public/actions/runs/49293954093), job 151668311456, stopped because a second routine named radial hid the first one in the patch reader. At d18bcf510d1e52c419e4da04126407e7dceadf61 the same program path separates the routines, uses five angular by twelve radial subcells, and tests the twelve directions listed in the script. [Run 49294668740](https://github.com/Rogerhu12/math-research-public/actions/runs/49294668740), job 151670800453.

At radial cell 76 the old unmodified physical angular cells 109, 110, 111, 128, 129, 130 have respectively 39, 46, 45, 62, 62, 63 of the 71 first-half links unresolved by this hull test. The original two-function physical replacement at 111 gives 45 and 62 unresolved links on cells 111 and 128. Even the sampled meridian coefficient on the initial pose of cell 109 has both signs across the cell. This inconclusive result on full cells calls for isolating the actual contact set before choosing a direction.

| Output | SHA-256 |
|---|---|
| Archive 16754208256 | 4b851e0233fca7f09b32904d34192eb3fd5b98b6b6988198d7ff4095a85dbc85 |
| physical-direction.json | 8b4d8d5aecd9f4249f65eec18e39ce23511dbb8446d560373d8edece88207da1 |

## A common Hermite reference including the missing polar interval

[Program](../scripts/r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span.py) at 6cc8fa956beeb14052c36b87b2e2499229c13dfa, [run 49294448030](https://github.com/Rogerhu12/math-research-public/actions/runs/49294448030), job 151670021766. The reference grid in the test with a peak of 1126.57 ppm ended at $v=.9971428571428571$. Its next test reached $.9975$. Now use a single reference extending through $v=1$, in the frame with scales $L,C(1-v)$ where $L=2.285732426255858$ and $C=1.0477$. Compute both first derivatives of the three middle metric components directly from the real two-jet. Use the angular difference of the radial derivative for the mixed derivative. On the last span extrapolate from the seven radial samples to the pole with weights $(1,-7,21,-35,35,-21,7)$ and take an isotropic endpoint. The polar radial entry is .8692439284623348. Use both physical coordinates in a tensor product cubic Hermite interpolant with this extra endpoint.

Freeze the nine actual graph fields, complete inverse charts, extra area coefficients and this Hermite reference throughout. Compute the small comparison tensor in the normalized frame of this reference and interpolate it as before. The last row below keeps **that same fitted tensor from the first row**, as well as every other input. The reported errors are direct evaluations at the moved labels.

| Angular divisions | Radial labels per span | Center | Sampled peak ppm | Sampled peak on $v\ge .97$ |
|---:|---:|---|---:|---:|
| 1200 | 7 | First grid | 76.65216 | 63.99030 |
| 1440 | 8 | Refit on second grid | 77.18627 | 63.87732 |
| 1440 | 8 | Fixed first-grid center | 77.45444 | 64.41434 |

The last peak is at time 37.5, $v=.269475$, $\phi=.38942658935123475$. The interval at the pole no longer dominates. The independent sampled price for this single common tensor is now close to that for the refit. This does not provide the missing uniform bound in the interiors of the cells, a smooth polar metric certificate, or the other time samples.

| Output | SHA-256 |
|---|---|
| Archive 16755321483 | 5f0a8a9570444cabd96839cc7be097646cfa49a0e5ebd95318da39d3ad69ee5b |
| hermite-center.npz | 793af97adad1875fbb03fd5829981c45737b1ed36eb614ec668116d006c7f4a2 |
| First-grid retest | dae8a7c3b52717012846d835af214e7056b3a0c29ed224cb7d3abbf1b065e7f5 |
| Second-grid refit | ce2877aa6f487267ebaad313c8c31beb1d5f6f688078260f5289620a3059501a |
| Second-grid test with first center | 8e9457aeb89e58c803b844924ab810612b94b00e01180badefd2bb76684a875d |

## Localizing the pressure on the original forty-span images

[Program](../scripts/r940_isolate_all_actual_high_pressure_rectangles_and_check_transverse_curvature_on_the_forty_span_movie.py) at 74c07efa49dc86c7e11f651aa29d046261c9bd45, [run 49295154964](https://github.com/Rogerhu12/math-research-public/actions/runs/49295154964), job 151672452401. On the original unchanged physical controls and original parameterization test 77.6399 ppm on every time link. Bisect both spatial variables together up to four times whenever the full covering test fails. Take the enclosing rectangular hull of unresolved boxes within each pair and test the same twelve directions there. The integer endpoints below use units of one sixteenth of a cell and the original local orientation on the representative side.

| Pair, radial index 76 | Certified quadtree leaves | Remaining squares | Angle hull | Radial hull | Unresolved links on the two sides |
|---:|---:|---:|---:|---:|---:|
| 109 | 12 | 1 | 15 to 16 | 4 to 5 | 0 and 18 |
| 110 | 38 | 20 | 0 to 16 | 3 to 6 | 47 and 67 |
| 111 | 14 | 20 | 0 to 10 | 4 to 6 | 28 and 63 |

Some rectangles touch the interfaces. This test has not proved a constant noncharacteristic direction over the needed sets. Archive 16754258827 has SHA-256 ce8010a4bc1a6419d0f44a2a507edeebd7239b7b5e5dab50cf0da3508e3cf304 and pressure-direction.json has SHA-256 c85dfa02bc25d350aee1853568bd4d28ddec183012eb488635b732c620aeb73e.

## A fixed comparison across all 143 half-link clocks

[Source](../scripts/r940_all_half_links_of_the_calibrated_interior_graph_against_one_frozen_hermite_comparison.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/06c2df58d39841010d358d9503875bcddd0f4bf8/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 06c2df58d39841010d358d9503875bcddd0f4bf8, [run 49296369846](https://github.com/Rogerhu12/math-research-public/actions/runs/49296369846), job 151676746161. Use the previous nine-pose quarter-knot controls and frozen Hermite comparison at clock samples in increments of one half from zero to 71. Between the nine anchors interpolate the physical graph coefficients and the two inverse material components linearly. Apply them to the actual underlying motion at these clocks, recomputing the three-axis and area calibrations at intervening times. Test on 720 angular sites and five meridian evaluation points per span. This grid differs from both preceding grids.

| Clocks | Sampled maximum in ppm | Time of maximum | Minimum of $1-.29871\max_i|\kappa_i|$ | Count above 100 ppm |
|---|---:|---:|---:|---:|
| Nine retained | 82.71423 | 0 | .00015040 | 0 |
| Other 134 | 269.89241 | 54.5 | −.00395085 | 96 |

The peak among the omitted poses occurs at $v=.0531619,\phi=.3752457891787809$. Of those 134 poses, 133 exceed 77.5 ppm and 35 exceed 150 ppm. The sampled inverse material determinant stayed between .99973 and 1.00036 and the graph displacement below .000035. This interpolation nevertheless fails both the strain and the curvature tests. It is discarded.

| Output | SHA-256 |
|---|---|
| Archive 16757225569 | c89d1851d146edca474a2ca0d66f5bf23ecd7ef757d33d826fd17e2cb1c7844a |
| all-times.npz | 5a037bf487232f6568c56db2b4f056385299cbb68d6f64b441579e033275cd95 |
| Table | 9889255a73f61d51660913079ba4d49000da97fe94235c13bb3c2a7b357e46e3 |

## Raising the forty-five-variable physical step moves the unresolved pairs

[Source](../scripts/r940_increase_the_accepted_three_component_position_step_towards_seventy_six_on_its_whole_support.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/62380ce212d1a2c1f843a832b71aefe7cd24c241/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 62380ce212d1a2c1f843a832b71aefe7cd24c241, [run 49300073498](https://github.com/Rogerhu12/math-research-public/actions/runs/49300073498), job 151689742509. Apply the [same three-strain fit](../results/R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md) and the same integer rounding to eight larger steps. The central pair $(59,76)$ passes 76 ppm for every step. Each complete 54-pair sweep passed all geometry checks on 9332 leaves. The metric check at 76 ppm remained inconclusive in three or more pairs on every trial. In the first five trials these were precisely the pairs $(55,76),(56,76),(57,76)$. A center-only line search would have accepted all eight trials. Retain the earlier full-motion bound.

| Step | Unresolved pairs | Position records SHA-256 | Support SHA-256 |
|---:|---:|---|---|
| 0.0065 | 3 | 4f40ac2bff45987321b277762f893105f514edf4d3f22a9a8a8a43e60a5532eb | 3349bf5b28a3de4bc5cb218ffcb5cd6f304662a61de6df8b49799fa9b7c41945 |
| 0.008 | 3 | 131551d6f10662a64a1c0fb8c767e53f3b9369659d7452672ea37c080e1c8771 | 447186943e0fb0e919d8959e1df96dbd2fa7b602707a0cb55bd22095fbc7ad92 |
| 0.0055 | 3 | 00d24ecb2aaa9ee66462e75f984c86fba9712a3e4f419f26ae170e0373110935 | 6c52a2603721c9fce66731bf0789aaa0296fd8ee11e9d4b5bd846431be74f026 |
| 0.005 | 3 | 17145e23d9f5380267466e7fd29aa657ca68a1cdb8abd4dfeae4b65c76f3cdb3 | f16033eb30228e017d55c344c2d202904c78d7e72c395bbcf863ebab096c7d6b |
| 0.009 | 3 | 1ff35d5755e1d35f1046b15c3ed5196605658f61573919bfe738820fb1793173 | 57e162a8e97ebfd04a1d9448115c15bc07e46eb45d19dbbb156a2c5c44070765 |
| 0.011 | 6 | a09a742a15d17ac9597040c462f5029530e9453471eb6a0b12ca801f5237bd2d | ab82c308a3629d40d1d6c27e74b9346b6936cfe891405ad4570b6951df7944e2 |
| 0.013 | 8 | 032b11186f935ac66bc7826a4e973f778142a7db488e3c176f0eff60cd8b2363 | ae2593d906b137b9ed9c459aa314ab3cd49cb218c4e4f81426ef144d8735a434 |
| 0.017 | 12 | c9885e11db26c10744fd4e68fbfa1f22f3352a8dee1a9932646ac14073d18f28 | 540fe09345838cdd58401362e539d78ffe7c0d99a40050caca4eb155d5776f89 |

Archive 16757049329 SHA-256 24d973bf49c4ef389337a5696920465fb0acf78b43bd3fbb3d313c6589601732 contains the last trial. The source produces the listed digests before replacing the files at the next trial.

## Solving omitted clocks separately with the unchanged Hermite tensor

[Source](../scripts/r940_correct_the_actual_omitted_poses_against_the_same_frozen_hermite_tensor_and_both_curvatures.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/2a830dbebec5bc89c5bdff838e76e967052d24c8/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 2a830dbebec5bc89c5bdff838e76e967052d24c8, [run 49299955636](https://github.com/Rogerhu12/math-research-public/actions/runs/49299955636), job 151689330127. Keep the same frozen Hermite tensor from the nine poses and the physical calibration parameters from the preceding 143-clock test. Use the actual motion at first-half clocks 0, 30, 35, 54.5 and 60. The first was a training pose and the other four were missing from the nine. Each solve has 17691 coefficients, with the two inverse material components, physical graph along $(X_1,X_2,.0491648X_3)$, a zero area first variation, an area restoration in world coordinates after applying the graph, and both focal rows at radius $.29871$.

On 960 angular intervals and four radial sites per span use a first 340 projection steps followed by two groups of 180. Before each new group recompute the actual physical graph, area repair, moved label, inverse differential and resulting tensor against the frozen comparison. Subtract the affine contribution of the incumbent coefficients to change the constant term. Keep the same Jacobian. The spectral projection decreases its target using the best achieved linear merit and the schedule in the source. Select by the actual nonlinear score with penalties for curvature violations and for graph size and slope exceeding .000069 and .00149 respectively. On each independent grid recompute the scalar area repair by that grid's quadrature.

| First-half clock | Interpolated controls, 720 by 5 | Recovered controls, 720 by 5 | Recovered controls, 1200 by 7 | Finer focal margin | Finer physical displacement | Finer graph differential |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 82.71423 | 79.77390 | 78.08095 | 0.0001516 | 0.00001958 | 0.00041864 |
| 30 | 113.83874 | 84.72822 | 84.99073 | 0.0001608 | 0.00003682 | 0.00089073 |
| 35 | 154.20974 | 84.07985 | 85.14086 | 0.0005586 | 0.00003304 | 0.00073251 |
| 54.5 | 269.89241 | 68.41514 | 67.34576 | 0.0079840 | 0.00006023 | 0.00124132 |
| 60 | 201.12768 | 64.77783 | 66.49383 | 0.0103372 | 0.00005292 | 0.00147839 |

The first three numeric error columns are in ppm. The largest sampled error at the two late clocks on the independent finer grid is now below 67.35 ppm. The two intermediate clocks still exceed 84 ppm and the first exceeds 78 ppm. In particular these are improvements at retained fixed comparison and selected clocks only, with no uniform comparison claim for the 143 clocks. They leave a substantial discrepancy between the training and independent spatial grids.

| Output | SHA-256 |
|---|---|
| Archive 16759963874 | 2895ba83fca678d7b8b5ad9d209bf327b9c84bea6092807f38b46e848c5a9722 |
| retained.npz | c476ed439e6c2f825dfd492c428fc0fbb1c8cda6bd695baa8bf601f07aa6989a |
| retested.npz | 09040ccae730d8a5e0de77e4e00a2811656942b587e063b5bcac60ade729b7ad |
| Independent tables | 62e06e04e3f09846603c30a6daf20a9ad3fcfc99b0f82eadc06000dcda335be1 |

## Two further physical fits with fixed endpoint positions

[Source](../scripts/r940_iterate_the_three_component_physical_fit_at_the_other_two_active_clusters_to_test_seventy_six.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/e8d0a07cf8f9c77902cd54ec07203451fa09c1cf/.github/workflows/angular-projection-at-seventeen-spheres.yml) at e8d0a07cf8f9c77902cd54ec07203451fa09c1cf, [run 49300497431](https://github.com/Rogerhu12/math-research-public/actions/runs/49300497431), jobs 151691230692 and 151691231218. Both use the two-sided linear strain fit, without changing any endpoint positions. At every step re-evaluate the actual Cartesian derivatives before computing the next sampled comparison. The spatial fields are the [five fields of the physical step](../results/R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md) with angular centers 51.5 and 96.5. The spline index ranges are 48 through 53 and 94 through 99. In the first case use meridian center $v_{75}$, inner interval $[v_{74},v_{76}]$, outer endpoints $v_{72},v_{78}$. In the second case use the same fields as the previous fit at 97.

* For region 51 the two training pairs are $(52,74),(50,75)$ with nominal target 75.97 ppm. A step .004 on 14 side-vertex records at the selected 211 labels changed the sampled price from 76.07388 to 75.84387. In the whole 54-pair interval check 22 pairs did not pass 76 ppm, of which 17 were unresolved even at 76.4. The movement and both curvature signs passed on 8990 leaves. Discard this extension.
* For region 96 use $(95,76),(96,76),(97,76)$ with nominal target 75.94 ppm. A step .006 on 12 records at 61 labels changed the sampled price from 76.21274 to 75.99222. Recomputing the center and the active clocks and retrying all seven steps gave the **same** sampled price to the output precision. In the interval check 52 of the 54 pairs passed at 76 ppm and $(96,76),(97,76)$ passed at 76.1. The movement and curvature checks passed on 8570 leaves. Equality of the sampled prices alone gives no lower bound on the effect of other steps or free endpoint changes.

| Object | SHA-256 |
|---|---|
| Archive 16760370906 | f14314a8045b4d719392a911bfb817acfa032f56493b564f68dde081f84271fc |
| strain-vertices-51.json | 469768424e20f83f0c8a2032315143046b87b1ffcc49fe65eff3ae63d4d49881 |
| strain-support-51.json | f01a9746a3cb694671647fb02f0e1ee29837dede991a363b22501fda7d58cfa4 |
| Archive 16757469332 | 5140508679932e5ba19045da54b6096d7b3a75cc2f108bd8f06d86c93c3db64e |
| strain-vertices-96.json | 80070d0a68cde953f517d2dd15ccccbd2536c399597af141ea4f294707ce0973 |
| strain-support-96.json | 23c4ffaaa62288c820cfa3f580104c828984bac10e656152bb39a667aedcb306 |

## Two attempts at a 76 ppm bound using the angular collars around 59

Both runs use the [same field at 55 and unchanged base input](../results/R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md), and test whole paired panels, including both time halves. The following are diagnostic failures at the proposed target. The [one-panel quintic alternative](../results/R940-two-disjoint-position-fits-give-a-76-1-ppm-comparison-throughout-the-thick-sphere-motion.md#alternative-with-only-fifteen-position-records) achieved the complete 76 ppm test on its 18 affected pairs.

1. [Physical program](../scripts/r940_update_the_59_contact_over_its_whole_support_with_all_exposed_clock_weights.py) at [0f2660775071952c7070a126298d394fdf2c2433](https://github.com/Rogerhu12/math-research-public/blob/0f2660775071952c7070a126298d394fdf2c2433/.github/workflows/angular-projection-at-seventeen-spheres.yml), [run 49301013438](https://github.com/Rogerhu12/math-research-public/actions/runs/49301013438), job 151693006286. Using 20 time subdivisions and a 75.89 ppm selection threshold, six rounds of fitting on both sides reduced the sampled price to 75.87508 ppm. The 29 interior vertex records left 20 of the 54 paired cells in $55\le j<64$, $73\le k<79$ without a 76 ppm certificate. Nine did not even pass at 76.4, though both focal signs passed on 9331 leaves. In particular the sampled decrease did not extend to the angular collar on the high side. Discard this extension.
2. [Angular registration program](../scripts/r940_correct_either_temporal_end_of_the_single_angular_contact_and_price_the_full_support.py) at [9db96af1b28cfd04e5fe64b2fbb737138c84bb39](https://github.com/Rogerhu12/math-research-public/blob/9db96af1b28cfd04e5fe64b2fbb737138c84bb39/.github/workflows/angular-projection-at-seventeen-spheres.yml), [run 49301370258](https://github.com/Rogerhu12/math-research-public/actions/runs/49301370258), job 151694266726. Use the same [angular change](../results/R940-one-angular-coordinate-change-keeps-every-image-and-beats-the-76-36529-material-bound.md) with side-zero amplitudes $(p,q,q)\cdot 10^{-10}$ at $2,35,36$. Of the nine pairs of amplitudes specified in trials, $(-3700,2800)$ and $(-4000,4000)$ both passed at 75.85 ppm on $(59,76)$. Of the four pairs selected by the program, the best complete 48-pair bound for $55\le j<63$, $73\le k<79$ was 76.3 ppm. At $(-2600,2600)$ the pairs $(55,76),(56,76)$ passed at 76.2 and 76.3 respectively, and all others at 76. This does not improve the best complete angular result.

| Output | SHA-256 |
|---|---|
| Physical archive 16761710656 | 2164445b86b517245987a1f770e5c0d4cd1d4b8eeb8c9f347f7cfd22df4325b7 |
| strain-vertices.json | 4c94984c6a022b3a3afb1f4e270888350590ca661b5d9c6250124870e1ce583d |
| strain-support.json | a52e61a8f1a6b6c4739c1b381ba2bd913c9090005e34f989997b1a99a14d01d2 |
| Angular archive 16760516807 | b6d14285012e17b42949f212b4ff667da3666c946e6fff25c2377f804d6c5d28 |
| angle-59.json | 6a7dd584fe5f682e242bfe3d8df0fca836a0c1879ba88916e6d96331db9016b7 |