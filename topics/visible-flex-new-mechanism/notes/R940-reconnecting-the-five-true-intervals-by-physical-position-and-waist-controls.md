# Reconnecting the five true interval centers by physical position and waist controls

The five original [sixteen-layer spheres](../results/R940-six-true-moving-intervals-at-all-five-spheres-share-one-ppm-and-the-entire-tube.md) share one comparison at one ppm on the entire surface. Their [common collar](../results/R940-a-tenth-diameter-normal-tube-on-a-common-collar-joining-all-six-actual-intervals-at-one-ppm.md) joins the motions at that same metric and with the required normal tube. The following calculations investigate the two missing cap interiors. They do not establish global one ppm.

## Transferring the earlier positions

Use the thirteen-layer geometry in the [seventeen-position trajectory](../results/R940-six-cardinal-corrections-give-the-whole-tenth-diameter-tube-and-preserve-the-central-metric-on-the-physical-quartics.md) before the temporal and local corrections. The independent labels are $0,2,4,6,9,11,14,16,18$. The program sorts by this label. Run 49267280512 used the array insertion order by mistake, so its transfer results are discarded. In the independent half the sixteen-layer centers have labels $0,9,18$. The following maximum component differences of the positions on the chosen material grid illustrate the mismatch.

| Label | Thirteen-layer intercept gap | Sixteen-layer gap | Maximum component change |
|---|---:|---:|---:|
| 0 | .8964881 | .8964517 | .053562 |
| 9 | .5146837 | .5336862 | .045616 |
| 18 | 0 | 0 | .044993 |

[Corrected source](https://github.com/Rogerhu12/math-research-public/blob/21b69990c51e5c8997313f2427fad32a0507c5b1/topics/visible-flex-new-mechanism/scripts/r940_the_same_material_quarter_nodes_at_the_sixteen_level_endpoints_from_the_thirteen_level_history.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/21b69990c51e5c8997313f2427fad32a0507c5b1/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49267567980](https://github.com/Rogerhu12/math-research-public/actions/runs/49267567980). The common physical evaluator is pinned at 7d10aa45a61f4cafab77267db5e03f5d0b8532a3, with the actual five-position parameters at 2aa86456a8550fcd16de4db25cee884a2bc29048. The workflow pins all four input files and checks their digests. Output archive 16741133041 SHA-256 c1c6bd21d61b165aabc6e340fa597a9336939934db301a11ae7e021a3ff742a8, transfer.json SHA-256 416258a07b3c16a683d9fb83995014b2cb74580dc9052f49fd2db94e59b25747.

Here a diagnostic target is the arithmetic mean of the five exact center first forms. This choice alone already misses one ppm on the original endpoint maps, with peaks 1.43424, 1.44538 and 1.24757 ppm. Those peaks do not apply to the comparison established by strict joint feasibility. We test three initializations of a physical quartic with five cardinal times per gap. All have the true sixteen-layer endpoint fields. The middle three nodes are as follows.

- Mode 0 takes the corresponding old positions plus the linear interpolation of both endpoint discrepancies.
- Mode 1 takes mode 0 and retunes the full waist curve. It uses the equal-speed quartic at the arithmetic mean of the two actual angular speeds, restoring the small endpoint speed differences linearly. A composite Hermite integration gives the centered primitive on the sampled angular grid. The position change is extended with $1-10v^3+15v^4-6v^5$.
- Mode 2 uses the straight endpoint interpolation with that same retuning. This also keeps the vertical transverse velocity interpolated between the actual endpoint values.

At 256 angular divisions, the specified radial knots and 33 check times per gap we obtain the following samples. Focus denotes $.298654$ times the larger principal curvature magnitude.

| Gap | Mode | Whole peak ppm | Waist peak ppm | RMS ppm | Focus |
|---|---:|---:|---:|---:|---:|
| 0 to 9 | 0 | 54051.36 | 34075.135 | 7680.36 | 1.862980 |
| 0 to 9 | 1 | 141277.10 | 44.958 | 18535.13 | 2.993487 |
| 0 to 9 | 2 | 104778.19 | 1.444 | 18457.92 | 0.996054 |
| 9 to 18 | 0 | 58020.64 | 49548.329 | 7236.77 | 2.091356 |
| 9 to 18 | 1 | 139533.32 | 40.830 | 24816.78 | 2.087340 |
| 9 to 18 | 2 | 159798.11 | 1.444 | 27796.09 | 0.995328 |

Transferring the old positions directly gives a lower strain peak but violates the tube in this test. Starting from the straight endpoint chord with the retuned waist lowers the focal cost. It leaves substantial strains on the disks.

## Interior pressure starting from mode 2

[Source](https://github.com/Rogerhu12/math-research-public/blob/c2d9cf898bc35f952a16224e02ee8092e8f12fca/topics/visible-flex-new-mechanism/scripts/r940_prescribed_sixteen_level_angular_changes_and_the_full_interior_pressure_on_two_gaps.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/c2d9cf898bc35f952a16224e02ee8092e8f12fca/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49267756491](https://github.com/Rogerhu12/math-research-public/actions/runs/49267756491). The input reconstructions and diagnostic target are unchanged. Three independent physical spline controls per gap, with 28 angular spans and eleven additional radial knots, are constrained to have zero value and zero first transverse derivative on the entire waist. The polar corrections retain the prescribed parity. The nonlinear fit alternates regularized linearizations at seven internal times with a separate grid check at 17 times. Each gap uses 16 iterations. The focus penalty is activated at sites above .992.

Archive 16741278420 SHA-256 de18b5defb6488f7e36e20a5e7843624e8c772e2ef2870b420c94811665080b1, transfer.npz SHA-256 d30369c21c1a1bdbd7b287e44a4b5eeef6f3282784713f9d1aa19e4779e5f432. On the independent grid of 232 angular divisions, the union of the true sixteen-layer radial knots with the fit knots and 33 times per gap, the sampled values were

| Gap | Initial ppm | Final ppm | RMS ppm | Waist ppm | Focus |
|---|---:|---:|---:|---:|---:|
| 0 to 9 | 104784.69 | 12533.95 | 1916.33 | 1.4478 | 1.098142 |
| 9 to 18 | 159749.36 | 8479.60 | 2484.82 | 1.4478 | 1.485371 |

The sampled interior errors decreased but both focal costs cross one. The finer inspection gave a higher peak on the second gap than the step-selection grid, which had reported 1.13554. There is no full-domain assertion from this fit. In particular this diagnostic mean, the straight speed corrections at the waist and the sampled integration should be distinguished from the strict common comparison and exact waist construction.

## Two fixed-center midpoint fits

Freeze all five actual maps and fit one independent midpoint for each gap. This uses the same arithmetic-mean diagnostic. The initial positions use the endpoint chord plus the waist correction, with the two endpoint speed discrepancies multiplied by the **squares** of their respective linear weights. The reference speed is still the mean of just the two endpoint speeds. Each update adds three layers sequentially with 24, 40 and 64 angular spans. Trial steps use a sampled Gram linearization and an active-set penalty on principal curvatures. In the trace job the entire equatorial position and transverse derivative of every change are zero. In the intercept job only the two intercepts are fixed.

[Source](https://github.com/Rogerhu12/math-research-public/blob/d54831630282aa63934f34cb99a49e673a8fbc66/topics/visible-flex-new-mechanism/scripts/r940_real_midpoint_fits_at_the_two_prescribed_waist_changes_with_the_original_five_centers_held_fixed.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/d54831630282aa63934f34cb99a49e673a8fbc66/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49269572544](https://github.com/Rogerhu12/math-research-public/actions/runs/49269572544). The two jobs use the same four geometry inputs as above. The common last check uses all the true sixteen-layer radial knots and 317 angular divisions. It gives

| Boundary held | Gap | Peak ppm | RMS ppm | Waist ppm | Focus |
|---|---|---:|---:|---:|---:|
| trace | 0 to 9 | 11312.38 | 1300.17 | 1.017 | 1.23289 |
| trace | 9 to 18 | 8615.67 | 2213.95 | 1.087 | 1.18085 |
| intercepts | 0 to 9 | 7167.89 | 894.46 | 2012.209 | 1.26809 |
| intercepts | 9 to 18 | 2476.06 | 416.78 | 883.256 | 1.28102 |

- [rolling_disk (trace)](https://github.com/Rogerhu12/math-research-public/actions/runs/49269572544/job/151584047124), archive 16742481444 SHA-256 62d8746f2bb0af27d824f2b2c0f7488e8b1d2ab3fedce5d0231f242087be48ee, transfer.npz SHA-256 80cb50bfa0da4bb12922c047c2e1c40e3a5b62f29cecd887b448ba9106441f77.
- [rolling_disk (intercepts)](https://github.com/Rogerhu12/math-research-public/actions/runs/49269572544/job/151584046338), archive 16742662390 SHA-256 4bc1574f7c4a6f4c5ca63765a3235223d93a0caab27433ce0fcaa35ad18e59ae, transfer.npz SHA-256 6977e38357c41bbd7f1132ce5d5525c70b3f2584c4c280845556e18176d2cb2f.

These fits fail at a single intermediate position in each gap. With the intercepts alone constrained, the first gap's worst sampled curvature occurs at $v=.0087$, longitude $.019821$, and the second's at $v=.0117$, longitude $.044597$. Neither result provides a lower bound against other fits.

## The full unmodified quintic extension of the direct quartic boundary

Use the [new direct quartic](../results/R940-a-direct-quartic-in-each-gap-retains-the-true-equatorial-tube-and-one-comparison-for-all-six-intervals.md) for both gaps. This uses each of the same six real velocity fields in the angular speed comparison, including both middle choices. [Source](https://github.com/Rogerhu12/math-research-public/blob/0817aaa3ac9ee40c9407c04ffc49cfbbe5901cdc/topics/visible-flex-new-mechanism/scripts/r940_lift_the_true_quartic_trace_and_both_second_derivatives_to_the_physical_cap_interiors.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/0817aaa3ac9ee40c9407c04ffc49cfbbe5901cdc/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49270412137](https://github.com/Rogerhu12/math-research-public/actions/runs/49270412137). Archive 16742732281 SHA-256 982f20ea96c97f96815dd199b93dc54257aedab1a1aec2b9e50d01a8c42ff35f, transfer.npz SHA-256 b68035ff13f82c97c87f3742ef33663aab1555800570045ad5e2c49b82bf09e5. In addition to the prior files the workflow restores and verifies velocity.npy of the [full intervals](../results/R940-six-true-moving-intervals-at-all-five-spheres-share-one-ppm-and-the-entire-tube.md).

For the waist, at each site calculate the exact quadratic vertex and endpoint possibilities in all six speed squares. Use the midpoint of the allowable speed bounds with the active-branch derivative. This particular computation uses the unsmoothed envelope to locate errors. It does not substitute for smoothing at branch changes. The smallest sampled speed-window width was $5.8753\cdot10^{-8}$. The centered position primitive uses six-point Gaussian integration on the union of the position and velocity knots, the sample angles and 512 equal intervals per quadrant. Both angular derivatives of $Z_i$ are recovered from the physical analytic part and every angular correction, with a consistency check against the evaluator through the available second derivatives.

Away from the waist the diagnostic target now includes all eighteen Bernstein tensors of the six real motions. Start with their arithmetic mean and repeatedly whiten by the current target, choose the worst of the eighteen spectra at the point and move 97 percent of its excess over $.999999$ ppm into the comparison. The unwhitening is by the same matrix at this step. At the end of 45 iterations the worst of all controls was still $1.000002663$ ppm, with the original centers at $.999998873$ ppm on the tested grid after the angular override. Thus this sampled choice is not the strict smooth target in the existence proof.

Use the straight chord of the two complete maps with the prescribed position correction. For its horizontal second-derivative correction use the exact $Z$ of the direct construction, subtract the chord's transverse second derivative and multiply by
$$
            \frac{v^2}2(1-v/h)_+^3 .
$$
At $h=0$ omit the correction as a control case. Each positive $h$ keeps the actual quartic two-jet at the waist. On the 208-division angular grid, the 344 actual radial knots excluding the pole itself and 25 times, the focal samples and whole-domain errors were

| $h$ | Focus 0 to 9 | Focus 9 to 18 | Peak ppm 0 to 9 | Peak ppm 9 to 18 |
|---:|---:|---:|---:|---:|
| 0 | 0.995961 | 0.995563 | 104781.77 | 159749.75 |
| 0.005 | 1.046666 | 0.995563 | 104781.77 | 159749.75 |
| 0.02 | 1.449155 | 1.205362 | 104781.77 | 159749.75 |
| 0.05 | 1.928461 | 1.500217 | 104781.77 | 159749.75 |
| 0.1 | 7.564270 | 2.920323 | 104781.77 | 159749.75 |
| 0.2 | 22.120148 | 8.147498 | 154092.06 | 159477.52 |
| 1 | 477.297404 | 253.402284 | 65453734.39 | 17045311.61 |

The waist readings were below $.999928$ ppm throughout. The polynomial extension with $h=1$ supplies a local collar by the earlier proof but is unusable on a full cap. Even $h=.005$ gives an excessive focal value on the first gap, while the peak interior errors remain near those of the uncorrected chord. The angular two-jet of $Z_i$ matters in transferring a transverse correction across a cap.

## Fitting the whole caps with the second derivative prescribed

- First trace [source](https://github.com/Rogerhu12/math-research-public/blob/d74e19de525169b62bff0d845c01f7d2542ef058/topics/visible-flex-new-mechanism/scripts/r940_first_full_quartic_gap_solve_with_the_second_derivatives_the_fixed_ends_and_six_original_intervals.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/d74e19de525169b62bff0d845c01f7d2542ef058/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49270551148](https://github.com/Rogerhu12/math-research-public/actions/runs/49270551148). Archive 16742856417 SHA-256 77728048dfe67c04e66cd36326b43632cff76f91ad82f408ee8072a6caf7362f, transfer.npz SHA-256 73fa86d080e9ff62bc3804f8d552f5bf8a3c7d631c0a91e1446ebb230003dc3b.
- Spread trace [source](https://github.com/Rogerhu12/math-research-public/blob/168037675390ed4dbb7e1989b85df8c2003cbf37/topics/visible-flex-new-mechanism/scripts/r940_the_actual_quartic_gaps_with_a_spread_second_trace_and_smoothed_comparison_speed.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/168037675390ed4dbb7e1989b85df8c2003cbf37/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49271093196](https://github.com/Rogerhu12/math-research-public/actions/runs/49271093196). Archive 16742622146 SHA-256 ce7fbfe7abcd15ec5829baf85542d32cda157ddd76373e170c333400417ff81b, transfer.npz SHA-256 83c352e6e3f5dc0e5235a7c453be64cdaf3462c663b2e79056e393d5463dd1a2.

Both restore the original positions and velocities as above. They now use twenty iterations of the eighteen-control comparison and the waist override. At the last audit the pre-override control peak was $1.00116801$ ppm and the original centers after the override reached $1.00019228$ ppm (both rounded up). The comparison is a numerical approximation. In each gap we add Cartesian spline fields at the three interior time nodes. The fields exclude every variable participating in the first three radial rows. This retains the waist value and its two transverse derivatives, as well as both complete endpoint surfaces. We solve ten reweighted linearizations on seven interior times and monitor focal penalties at fifteen interior times.

The first fit uses the preceding $h=.02$ trace. The second smooths the comparison speed numerically using the box of half-width $10^{-7}$ with four Gaussian nodes for its value and a moving-endpoint difference for its derivative. It replaces the multiplier of the transverse second derivative correction by
$$
  G(v)=\begin{cases}
  v^2/2-v^3/(6h), & 0\le v\le h,\\
  h^2(1-10q^3+15q^4-6q^5)/3+h(H-h)(q-6q^3+8q^4-3q^5)/2,
    &h\le v\le H,\quad q=(v-h)/(H-h),\\
 0,& v>H,
 \end{cases}
 \quad h=10^{-6},\ H=.005 .
$$
This piecewise multiplier matches two derivatives at both joins, has $G''(0)=1$ and lets $G''$ decrease from one to zero before the long return. The second fit also increases the focal weight, adds near-waist radial sites and uses 4456 instead of 4383 variables per free time node. The two runs do not isolate the effect of one parameter on the fitted solution.

On 33 times and 211 angular subdivisions, using 343 and 351 sampled radial levels respectively, the peak errors and focal samples were

| Fit | Gap | Initial ppm | Initial focus | Final ppm | Final focus | Min height test | Min cylinder test |
|---|---|---:|---:|---:|---:|---:|---:|
| First | 0 to 9 | 104747.22 | 1.44512 | 10140.72 | 1.39774 | −.019720 | −.095576 |
| First | 9 to 18 | 159741.31 | 1.20636 | 7818.11 | 1.27142 | −.004595 | −.022337 |
| Spread | 0 to 9 | 104747.22 | .99612 | 12156.16 | 1.23554 | .035702 | .091646 |
| Spread | 9 to 18 | 159741.31 | .99612 | 29186.09 | 1.49068 | .042122 | .171007 |

The height and cylinder columns are the final normalized vertical derivative and the extremal offset projection of the earlier full-surface test. A negative value loses that sufficient test. The spread extension removes the large sampled focal defect of the *initial extension*, while the optimized caps still violate both the metric and focal bounds. The equatorial samples are below $.999934$ ppm throughout both final audits. There is no interval certificate for these cap fits and no exclusion of other cap extensions.

## Interpolating the entire two-frame first

[Source](https://github.com/Rogerhu12/math-research-public/blob/2cb0c2bafd10b0e9ed292369da61ede81e58a5bc/topics/visible-flex-new-mechanism/scripts/r940_polynomial_frames_on_the_full_sphere_and_their_physical_circulation_in_both_gaps.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/2cb0c2bafd10b0e9ed292369da61ede81e58a5bc/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49272070125](https://github.com/Rogerhu12/math-research-public/actions/runs/49272070125). Archive 16744115461 SHA-256 a5df39b1e000ad2ef3f7b013cd25b6b784a083c855a7c1e1bab54f35b4c23b33, transfer.npz SHA-256 d9a2029fd11bd13d7d3f715715cdee6bff9a071cdbf7547d2b6050335d81fba3. Same endpoint, tangent, comparison and spread-trace inputs as the second fit above.

At each sample whiten each endpoint pair by the comparison and normalize it by the right polar factor. Complete the resulting two-frames by their oriented normal. Rotate the first frame by half the short rotation taking it to the second. Keep the component along its axis and multiply the perpendicular part by $B_r(\eta t)/\sqrt{1+r^{16}}$, using the direct quartic phase at the full rotation angle. Restore both endpoint defects of the whitened two-frames from their polar parts with weights $(1\mp t)^2/4$. This is an exact position differential at both endpoints, up to evaluation error. The [closed-surface rigidity result](../results/R940-a-short-rotation-of-every-oriented-tangent-frame-integrates-on-a-closed-surface-only-for-a-rigid-motion.md) concerns exact isometric endpoints. The numerical comparison here has nonzero defects, and only samples are tested.

For the 351 by 212 holdout the largest sampled frame angles were $.676493$ and $.788063$ radians. At the 31 interior times $t=j/16$ the formal metric peaks were $.939382$ and $.938780$ ppm. To test integrability undo the whitening and numerically integrate around all coordinate rectangles from the corner $v=\theta=0$, by cumulative trapezoids.

| Gap | Grid | First endpoint | Midpoint | Final endpoint |
|---|---|---:|---:|---:|
| 0 to 9 | 128 by 65 | .002118 | .018927 | .001846 |
| 0 to 9 | 351 by 212 | .000642 | .017863 | .000638 |
| 9 to 18 | 128 by 65 | .001846 | .030001 | .001816 |
| 9 to 18 | 351 by 212 | .000638 | .028940 | .000624 |

Entries are the maximum Euclidean norm of the computed vector circulation, with ordinary quadrature errors. The exact endpoint circulation vanishes. At each of the three interior time nodes project the two derivatives jointly onto the Cartesian spline gradients in the preceding fit space by regularized least squares. This preserves the prescribed waist two-jet. On the intermediate check grid this first gives 37508 and 40288 ppm with focal samples $1.138$ and $1.129$. After nine additional coupled steps the full holdout gives 10399 and 8995 ppm with focal samples $1.281$ and $1.393$. The printed VERIFY initial fields are the unprojected spread extensions, while INITIAL records the projected fields before these nine steps. Small pointwise errors of the formal frame have not survived integration on the actual caps.
