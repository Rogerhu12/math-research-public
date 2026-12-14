# Actual position and material updates on the complete sphere

**Numerical evidence.** The source of the harmonic experiment is the [eleven-patch quartic motion](../results/R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes). Its rigorous complete-space and complete-time price is below 74.75 ppm. The control table is the one at commit `a5cbc22747d7f91977734ce76aff3e0ea4a4dea2`. Two mirror half-caps and the material waist marks are preserved.

## Harmonic angle and integrated conjugate

Put $s=-\log(1-v)$. In the material coordinates $(s,\theta)$ put $A=\sqrt{\det H}\,H^{-1}$ for the actual first form $H$. On the truncated quarter cylinder solve $\operatorname{div}(A\nabla\Theta)=0$, with angle zero and $\pi/2$ on the meridian sides and natural boundary condition on the two transverse ends. Integrate $G_s=A_{21}\Theta_s+A_{22}\Theta_\theta$ from the waist. The exact smooth conjugate also satisfies $G_\theta=-A_{11}\Theta_s-A_{12}\Theta_\theta$. Newton linearization of the difference of the maps $(G,\Theta)$ from the actual middle gives the two components of a material displacement. The implementation cuts it off toward the pole and interpolates its components with tensor cubic splines, preserving the waist marks. The source evaluates the physical tangent vectors at the shifted material arguments by Hermite interpolation from the six actual jets.

The [recovery script](../scripts/r940_harmonic_angles_and_their_conjugate_radial_coordinates_on_the_complete_certified_motion.py) at `aec8c4051073af193c545b8a4beed23087d12c29`, run 49362452553, tests 143 half-knots and both angle-exchanged copies. The columns give numerical upper and lower estimates of the optimal common-tensor price on each sampled set in ppm.

| Grid of angular intervals and samples per radial span | Original labels | 3% of computed displacement | Entire computed displacement |
|---|---|---|---|
| $96\times2$ | 74.4887–74.4908 | 81.0687–81.0696 | 389.2343–389.2355 |
| $144\times3$ | 74.5664–74.5694 | 82.5285–82.5304 | 505.9247–505.9264 |

On the finer grid the original signed trace half-range was 73.2583 ppm. At fraction .03 it reached 78.4209 ppm even while the largest traceless deviation from the middle fell from 107.6841 to 104.5292 ppm. The real amplitudes were small: maximum radial displacement $2.188\,10^{-5}$, angular displacement $2.929\,10^{-5}$, and the upper estimate of the material displacement Jacobian row norm was .002973. The largest difference between the interpolated tangents and their first Taylor approximants was $4.23\,10^{-7}$ on this grid. This comparison gives a sensitivity diagnostic; it does not enclose interpolation error. The worsening at higher resolution motivates obtaining the radial coordinate from a second elliptic problem. No bound for the optimal common metric over all material diffeomorphisms follows.

## Physical coordinate multipliers

For the earlier forty-span motion, three independent real coordinate multipliers were fitted at 285 quarter-link clocks against all material directions and a free tensor. Their increments were then interpolated affinely on each quarter, at the level of actual Cartesian positions. Run 49360285594, script [at the quarter clocks](../scripts/r940_fit_three_coordinate_amplitudes_at_every_quarter_of_the_actual_complete_motion.py) at `8aae37ef0831ef16f52bbd4d24eb396896a2c2fb`, compares the unchanged and changed positions on the same $170\times4$ spatial grid. At quarter clocks the price fell from 76.9301–76.9323 to 76.7234–76.7236 ppm. The full degree-six time comparison instead rose from 77.6057–77.6066 to 77.7125–77.7129 ppm. The peak focal ratio on 853 sampled times was .9996443 at radius .29866, and the largest sampled physical displacement was $2.847\,10^{-7}$. Thus the missed times matter even at this small step. The original forty-span data and current eleven-patch quartic data are separate physical motions.

On the eleven-patch input run 49361135311 stopped at an unresolved four-variable contact LP during line search. The [interior-time position fit](../scripts/r940_fit_three_coordinate_amplitudes_using_interior_times_and_every_quarter_of_the_actual_complete_motion.py) at `756bf6321e3dcc8be4dad7e18248bc3b68c6153e` retains the actual 285 physical correction knots, includes intermediate eighth clocks in the fit, and can retry a degenerate four-variable LP with an interior-point solver. The final metric test on this input uses time degree eight.

## Independently solved conjugate coordinate

For a discrete test that avoids differentiating the radial integral, solve also $\operatorname{div}(A\nabla w)=0$ with $w=0,1$ on the waist and outer cut, and natural boundary conditions on the two meridian sides. Green's identity gives the outward flux on the outer cut as $C=\int \nabla w\cdot A\nabla w$. The normalized harmonic radius $G=(\pi/2)w/C$ therefore has the required total conjugate angular increment. The two normalized harmonic components use separate stiffness matrices with their own boundary rows. This tests the same true eleven-patch input and the same finite truncation and polar cutoff as above.

Run 49369659631 at `f076d4f12fa938f95fa9a6df314eaf333bf19266` used the [two boundary solves](../scripts/r940_two_independent_harmonic_coordinates_on_the_complete_certified_motion.py). The full displacement gave 265.7715–265.7720 and 265.5274–265.5275 ppm on the respective $96\times2$ and $144\times3$ spatial grids. At 3% the values were 79.3020–79.3021 and 79.3668–79.3669 ppm. At full displacement the finer grid's trace half-range reached 259.276 ppm and its peak traceless deviation was 81.797 ppm. At 35% the same diagnostics were 137.323 and 70.924 ppm. Both coordinates varied smoothly enough to give an estimated .002526 bound on the displacement Jacobian row norm on the finer grid. These finite-time and finite-space tests suggest an actual out-of-plane correction for the residual isotropic strain.

The [continuous-clock physical problem](../scripts/r940_fit_whole_cap_positions_against_the_true_continuous_quartic_contact_clocks.py) evaluates each selected spatial foot's entire temporal polynomial. Its Cartesian tangent controls have degree four and the two-by-two Gram controls have degree eight. At a signed extremal time within a quarter it differentiates both neighboring real position knots with their actual affine interpolation weights. A held spatial grid compares the resulting position fields with the original movie over the whole clock.


## Normal correction of the residual trace and shear

Given a material map from the capacity computation, let $D$ denote the residual to the componentwise midrange of the normalized forms over all tested times and both exchange directions, and $B$ the true second form in the reference tangent coordinates. With the sign $B_{ij}=N\cdot F_{ij}$ the leading normal Gram change is $-2uB$. We used the regularized height $u=(D:B)/(2(|B|^2+.2^2))$, truncated its magnitude to $80\,10^{-6}$, and made actual smooth Cartesian fields with equatorial and meridian reflection jets and zero polar-cap support. This estimates a physical field; spectral and curvature scores below are recomputed from the changed positions, before any assertion concerning the size of those scores.

[Run 49371141178](https://github.com/Rogerhu12/math-research-public/actions/runs/49371141178) at b8afe62afc154172b2ded28ea957dabdcfc0151a projected the three components of $uN$ together. On the $144\times3$ grid, without the material map, the .15 physical step moved points by up to $.00000880$, increased the half-knot price to 156.065 ppm, and had focal ratio 1.00321 at radius .29866. Instead fitting the [scalar and smooth Cartesian normal separately](../scripts/r940_fit_scalar_heights_on_a_separate_smooth_normal_field_to_the_harmonic_material_stress_on_the_complete_motion.py) gave the following values in run 49371919230 at 8299ac2b9f02f96940ff246ea70a8e725e994961.

| Finer-grid normal fraction, original material coordinates | Price in ppm | Sampled focal ratio at .29866 |
|---|---:|---:|
| 0 | 74.5664–74.5694 | .997493 |
| .02 | 74.6020–74.6037 | .997548 |
| .08 | 78.0151–78.0169 | .998100 |
| .25 | 88.8784–88.8802 | 1.005095 |

The separated construction reduces the unwanted tangential derivative introduced by smoothing three components together. The regularized Frobenius projection still did not lower the peak relative spectral price on either of the two tested grids. Its componentwise target is distinct from the true minimax target at that foot. The two spatial grids fit their own fields, so these figures are independent trials on one source and not convergence of one fixed solution.

## Changing the initial clock

Changing only the time map can retain the entire physical path. From an interior initial pose one may first return to the original initial pose and then traverse the full interval. This keeps the metric and reach tests, but the denominator and displacement witnesses must be evaluated from the chosen initial pose. The [whole-clock search](../scripts/r940_choose_the_initial_clock_by_the_actual_radius_and_global_material_half_chords.py) at 5b2ed3297be4c988971c3c9a6bfdd052bbc12227, run 49372262022, evaluated $D(t)=2\max|F_t|$ on spatial grids ($160\times3$ and $300\times5$) and compared each pose with all sampled clocks, including the axis-exchanged half. For opposite material pairs it tested changes of absolute half-chord lengths at all spatial sample points. Both grids identified the original time zero as the best initial clock for the axial ratio, the full sampled radius-change ratio, and the smallest diameter still meeting the .3 axial threshold. On the $300\times5$ grid the initial diameter sample was 2.98641283, at first-link time .625 it was 2.98661414, and the corresponding axial ratios were .30018834 and .30000050. At .75 the ratio was .29996318. These are sampled directional witnesses, not upper bounds on all possible material displacements. Files true-initial-clock-300 and -160 have archive digests 23f8ea25231d750c7e154fa0dff7b4c02a56f5901fd5967b3297f2363e2af1da and a8fb33b21fee9bd5d14c613c12dd78760037db8550fdcf0391eef371a6a485f4.


## Changing the initial diameter by a common axial height

In run 49372705489 at 7f6bf3ac8d9beab6294099efb9cb9b6834a98843, the [common cap height](../scripts/r940_shorten_the_initial_diameter_by_one_axial_height_on_every_complete_physical_cap.py) replaced the upper cap by $Y_t(v,\theta)=F_t(v,\theta)-h(v)e_z$, with the reflected lower cap. The function is zero at the waist, with zero first and second derivatives there, and constant on a polar neighborhood. On its plateau the physical surface receives a translation. Everywhere the induced form is
$$
 G(Y_t)=G(F_t)-dh\otimes dz_t-dz_t\otimes dh+dh\otimes dh .
$$
Only the two mixed products with the true height differential vary with the input position. Four nonnegative derivative profiles were tested, three weighted by the measured range of $dz_t$. All four lowered the actual sampled initial diameter. The uniform-polar-translation height $.0001$ gave diameter 2.98630331 compared with 2.98643138 originally, but the spectral price rose from 74.5270–74.5284 to 376.4810–376.4811 ppm. The best of the three weighted profiles at this translation gave 341.6092–341.6093 ppm and diameter 2.98629868. At height $.00035$ all four profiles also failed the sampled focal criterion using their own reduced initial diameter. The grid has 160 angular intervals, three samples per original radial span, and 214 physical clocks per half before exchange. None of these tests gives a rigidity result for time-dependent normal positions or non-axisymmetric height fields.
