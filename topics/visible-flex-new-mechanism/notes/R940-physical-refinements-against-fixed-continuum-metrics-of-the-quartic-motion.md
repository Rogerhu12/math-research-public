# Physical refinements against fixed continuum metrics of the quartic motion

## The 72 integer poses against the first numerical center

**Numerical diagnostic.** [Source](https://github.com/Rogerhu12/math-research-public/blob/1ae0ba99fca7b3315e072769b8c7e9d09d614e2a/topics/visible-flex-new-mechanism/scripts/r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/1ae0ba99fca7b3315e072769b8c7e9d09d614e2a/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49370332022](https://github.com/Rogerhu12/math-research-public/actions/runs/49370332022), job 151941092715. Archive 16799771576 SHA-256 91bfb9ac19d5d963c5e48b0265cb155cbd5356aea7faef96972b25028d571bc2. The fixed-shell.npz SHA-256 is 51594b480151b03c7ff4e526a40672823adcdcdcea4b783cbb5178dcee176dc9, control digest ceb398bcb022d043d7afc7d46220fa330ae67fc38c693766b225d3cdf5c7b7dc.

The reference is the [eleven-change quartic position field](../results/R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes). The intended comparison uses both reflected families of 285 real quarter poses at 75 ppm. It is evaluated on the original reference and never on the changed positions. Each independent integer pose has 7,222 Cartesian coefficients, including the three polar columns, and the last one satisfies the exchange symmetry. Add the corrections by piecewise linear interpolation to the actual quartic positions. At 480 angular divisions and four samples per radial span the pressure iteration keeps a change at 64 of 72 poses, leaving the other eight unchanged. The initial pose is one of the latter.

| Evaluation | Independent positions | New peak, ppm | Reference peak, ppm | New sampled focus |
|---|---:|---:|---:|---:|
| 480 by 4 per radial span | 72 | 74.99999403 | 74.99999403 | .99980093 |
| Same spatial grid | 285 | 83.36003317 | 74.99999403 | .99980093 |
| 720 by 5 per span | 72 | 79.27584504 | 74.99921827 | 1.00083857 |
| Same finer spatial grid | 569 | 85.30147154 | 79.50791921 | 1.00083857 |

The final maximum occurs at clock 358 of the eighth-link grid and coordinates $(.28554,.7264933011)$. The data show two independent defects. The physical updates deteriorate the intermediate clocks and the finer grid reveals excess curvature. Also the original 40-step Newton loop reached the iteration cap, with last proposed step up to .36398 ppm already in the training solve. The recorded minimum slack .000005965 ppm is inconsistent with the [proved margin of the exact center](../results/R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#a-fixed-comparison-at-570-physical-times). Consequently all values in this table use the approximate trial tensor. They do not certify relative errors against that exact center. The [intrinsic curvature jump](../results/R940-the-intrinsic-curvature-of-the-fixed-quarter-clock-comparison-jumps-at-three-material-seams.md) independently rules out an exact $C^2$ immersion of that particular target. This leaves the reference motion and other choices of fixed tensor available.
## Independent controls at the 285 quarter samples

**Failed numerical check.** [Program](https://github.com/Rogerhu12/math-research-public/blob/dc3d6a13fc429100b778cdf3b8fb7feca3b6c15d/topics/visible-flex-new-mechanism/scripts/r940_independent_quarter_link_cartesian_corrections_at_one_same_intrinsic_center.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/dc3d6a13fc429100b778cdf3b8fb7feca3b6c15d/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49371122475](https://github.com/Rogerhu12/math-research-public/actions/runs/49371122475). The same approximate 40-step center on the same working grid gave 74.9994631 ppm, focus .99980093 and position offset .0002123322 with independent changes at every quarter clock. The interim array digest was 89d7c0ff7de432d73a3c1d5309349ffbc41d8c537a2c9487be25fcdd4468b51b. During a fresh evaluation of the center after the first 51 radial spans the floating point Newton matrix failed its positive determinant test. The job therefore produced neither a complete audit nor an uploaded position file. The ill-conditioned slacks require a safeguard. The independent curvature obstruction above remains in force even with an exact center.

## A guarded evaluation of the reference center

**Numerical diagnostic.** [Source](https://github.com/Rogerhu12/math-research-public/blob/646479c1c7313ba3cbde72e721003e3e70ea1326/topics/visible-flex-new-mechanism/scripts/r940_control_all_slacks_of_the_fixed_quarter_clock_center_before_recomputing_the_integer_shapes.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/646479c1c7313ba3cbde72e721003e3e70ea1326/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49372734224](https://github.com/Rogerhu12/math-research-public/actions/runs/49372734224), job 151949646179. Archive 16800228422 SHA-256 39cdf38bbc57269932523e59aa5b97245dea3f0425718b352497304ad00d36eb. The fixed-shell.npz SHA-256 is 7fedf3c13d86a9f03e5ac55064c6f4789f8d5604eaefc4a923d43229e739617e, control digest e70f54f6f36a72472fbbe305199db4bff654114c5ff31a7f52f94b4c9115ee67.

The repeated 72-pose calculation bounds each step by at most 80 percent of the distance to the first vanishing eigenvalue of any current matrix slack along the proposed direction. Backtracking and a gradient estimate of the Newton decrement are then applied. For the scalar and two deviatoric variables in ppm, the squared Frobenius norm of a symmetric variation equals twice the squared parameter norm. With scaled slacks below $200I$ the gradient one-norm times $100/((1-e)\sqrt{570})$ bounds the decrement. This is used as a floating point stopping indicator. The independent interval result for the three special labels is [here](../results/R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#enclosures-on-the-same-physical-motion-at-three-labels).

Every block now had final indicator below $10^{-7}$, after as many as 70 iterations. The lowest reported margin was .01443448 ppm. The corrected integer positions reached 74.9855656 ppm on the work grid but 83.0370635 ppm at the quarter clocks there. On the finer grid the largest reference error rose to 79.5079192 ppm, and the changed positions again gave 85.3014748 ppm with focus 1.00083856. Numerical solution of the central equation was not the only problem. The [jump obstruction](../results/R940-the-intrinsic-curvature-of-the-fixed-quarter-clock-comparison-jumps-at-three-material-seams.md) ends the exact-immersion route with this fixed metric.
## Constant weights on the quarter poses

**Numerical diagnostic.** [Source](https://github.com/Rogerhu12/math-research-public/blob/8ce5fb3b5e022b194ec04c750e091ffd4cd47de6/topics/visible-flex-new-mechanism/scripts/r940_minimize_the_true_spectral_peak_of_a_constant_convex_combination_of_quarter_time_metrics.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/8ce5fb3b5e022b194ec04c750e091ffd4cd47de6/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49373951131](https://github.com/Rogerhu12/math-research-public/actions/runs/49373951131), job 151954025170. Archive 16801596561 SHA-256 6dd9d75b9f33fdeead252a86c13bf2a8361f346b0bd743171cc0cd58053a725c. The weights.json SHA-256 is f1140a75d209550c05bf287c22cda1619fa01361575a75015777fb5382c717d4.

Each of 285 weights is shared equally by one true pose and its partner. This includes two occurrences of the symmetric middle. Write $H_i$ for the mean of that pair and $H=\sum w_i H_i$ for nonnegative weights summing to one. In a fixed tangent frame let $T$ be a pose Gram and $v$ a test vector. The condition at sign $\sigma$ and cost $q$ ppm is
$$
 \sigma T[v,v]\le(\sigma+q\cdot10^{-6})H[v,v].
$$
At fixed $q$ this is affine in the weight vector. On the 480 by 4 grid the program computes each worst true generalized eigendirection relative to the current $H$ over all 570 poses, adds cuts from several labels, and refits the same weights for all labels. It rounds the resulting weights to integers in units of $10^{-10}$ with an exact unit sum. Twelve weights remain positive.

| Comparison | Peak on the quarter grid, ppm | Median over labels of their maxima, ppm |
|---|---:|---:|
| Uniform quarter weights | 114.93954 | 83.35011 |
| Initial and terminal only | 147.69052 | 111.93425 |
| Symmetric middle only | 119.98296 | 82.58470 |
| Twelve weights | 93.36743 | 77.60147 |

With these same twelve weights the grid of 720 by 5 and eight time steps per link gave 94.990244 ppm at independent clock 236 and coordinates $(0,.0763581548)$. At 960 by 6 and twelve steps the peak was 94.579001 ppm at clock 524 and coordinates $(.236,.5121450524)$. These two grids are not nested. In both audits the target at new material labels is evaluated from the same original quarter poses and the same coefficients, irrespective of the test time mesh. The scatter of the peaks is a sampling observation. No interval upper bound, strict optimality or fixed-input convergence follows. The new tensor has continuous curvature by the [affine construction](../results/R940-the-intrinsic-curvature-of-the-fixed-quarter-clock-comparison-jumps-at-three-material-seams.md#a-local-rule-for-changing-the-target).
## A coefficient field on the real middle pose

[Source](https://github.com/Rogerhu12/math-research-public/blob/da03f982c61acb8a30b7c55f9c6dcf335075fb3c/topics/visible-flex-new-mechanism/scripts/r940_a_symmetric_tensor_spline_on_the_actual_middle_with_intrinsic_curvature_and_full_clock_audits.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/da03f982c61acb8a30b7c55f9c6dcf335075fb3c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49376425417](https://github.com/Rogerhu12/math-research-public/actions/runs/49376425417), job 151962935789. Archive 16803125416 SHA-256 155472fdddc4f7487ac0c45edee240efc5730c7eedf2a2b7adda7126cb14b352. The material-spline.npz SHA-256 is f508bb0f6667f012e10efa302329d2f9dcd2a2a3ca60f38aafb19f8bac51e3a3, control digest 64c4c9ba6dd58fc55c66f54c5e64c39e65ba34d2f0844ae086340ae20cfa9a66.

Use the eleven changes throughout. On 480 angular intervals and four samples per radial span evaluate the guarded center of 570 quarter-clock forms. Lift it to one symmetric field along $Y$, the real middle surface. If $W$ whitens that center, put $Q=dY\,W$, $B=Q^TQ$, $Z=QB^{-1}$ and $S=Z(I-B)Z^T$. Then $Q^T(I+S)Q=I$. Only the tabulated lifting step uses the pointwise center.

Average the reflected entries and quantize the symmetric ambient coefficients at $10^{-12}$. Impose the three reflection parities. For each tested bandwidth $\sigma$ apply a reflected Gaussian filter in the two **index** variables followed by the tensor product of cubic splines in the actual material coordinates. Even entries have zero normal derivative and odd ones have zero value and second normal derivative at a mirror. Beyond $v=.86$ use a quintic cutoff ending at $.975$, with the stored scalar horizontal block and zero last entry as the limiting correction. The resulting comparison is
$$
              H_\sigma=dY^T(I+S_\sigma)dY.
$$
We reuse **one** array and one spline for each row across every check. Compute intrinsic curvature from the [coefficient field formula](../results/R940-a-single-ambient-coefficient-field-for-a-fixed-metric-without-the-seam-jump.md) in the same pointwise frozen tangent frame. With zero correction the script compares it to the actual middle shape operator. These diagnostics do not prove uniform positivity or a curvature bound.

| $\sigma$ | $480,4,4$ | $720,5,8$ | $960,6,12$ | sampled minimum $K$ over these checks | sampled maximum $K$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 74.98557 | 88.63319 | 97.30656 | -15.92491 | 8.18842 |
| 0.75 | 89.63543 | 89.24082 | 90.02309 | -7.25168 | 7.36929 |
| 1.5 | 97.57244 | 99.91013 | 96.12343 | -5.93730 | 7.44591 |
| 3 | 103.62556 | 104.27724 | 103.71166 | -5.63708 | 7.39205 |
| 6 | 113.21351 | 114.58690 | 113.57272 | -4.75123 | 7.29004 |

The first three data columns give the largest sampled relative spectral errors in ppm. The grid triples are angular intervals, subdivisions per radial span and subdivisions per time link. Mirror symmetry supplies the reflected half. Unsmoothing leaves a poor curvature sample at $v=.00075$ and an error near $97.31$ ppm on the last grid. The $.75$ field has three sampled peaks below the [constant-weight lower bound](../results/R940-fifteen-physical-directions-separate-the-full-continuous-convex-hull-of-pose-metrics.md). The meshes differ and are not nested. No all-label improvement or convergence of a physical solver follows from this comparison.
## Checking the intrinsic curvature of the constant averages

[Source](https://github.com/Rogerhu12/math-research-public/blob/07ef7cd04cd724ff7a79b23517b72648117ad168/topics/visible-flex-new-mechanism/scripts/r940_intrinsic_curvature_and_connection_terms_of_three_affine_comparisons_on_the_actual_quartic_motion.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/07ef7cd04cd724ff7a79b23517b72648117ad168/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49377005410](https://github.com/Rogerhu12/math-research-public/actions/runs/49377005410), job 151965018921. Archive 16802780814 SHA-256 2e3b5d6fa0c2f4b4cc02a673d899027f047e27abbd20d5f48b740dcd1e370fce. The intrinsic-weights.json SHA-256 is 7f52473cc7c4117df9a2f34a088db3e487548f3216c0a30be02008f12ef4038f.

Use the same eleven-change motion, the same fixed twelve weights as above, the uniform average of 570 physical quarter-clock forms, and the symmetric middle pose as a control. The [constant-average identity](../results/R940-a-single-ambient-coefficient-field-for-a-fixed-metric-without-the-seam-jump.md) uses the mean of the covariant Christoffel symbols and only then the inverse of the mean metric. A single fixed frame is used at each point for all poses. Compute the connection correction $K_H-\sum_i w_i K_i\det G_i/\det H$ separately from the gap $K_H-\sum_i w_i K_i$.

| reference | angle, radial | min $K_H$ | max $K_H$ | max absolute correction | max absolute gap |
|:---|---:|---:|---:|---:|---:|
| equal | 480, 4 | -4.08970733 | 7.29526439 | 1.7027e-5 | 4.7298e-5 |
| twelve | 480, 4 | -4.08340675 | 7.29249892 | 1.9561e-5 | 7.2351e-5 |
| middle | 480, 4 | -4.07366350 | 7.29200045 | 5.3679e-12 | 5.3679e-12 |
| equal | 960, 6 | -4.09118802 | 7.29403559 | 1.7027e-5 | 4.7298e-5 |
| twelve | 960, 6 | -4.08483925 | 7.29191789 | 1.9586e-5 | 7.2823e-5 |
| middle | 960, 6 | -4.07429867 | 7.29107035 | 1.9328e-11 | 1.9328e-11 |

These are sample extrema. On the denser grid the largest gap for twelve weights is at the waist, near angle $.03109$. The middle column test has near-zero correction and gap as expected from exact symmetry. These curvature checks alone say nothing about whether a $C^2$ isometric immersion exists.
## Physical corrections to the twelve-weight comparison

[Source](https://github.com/Rogerhu12/math-research-public/blob/755592db99a4c74257e91023836b78c60dc28e46/topics/visible-flex-new-mechanism/scripts/r940_reprice_the_cartesian_position_responses_under_one_fixed_twelve_weight_metric.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/755592db99a4c74257e91023836b78c60dc28e46/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49375557420](https://github.com/Rogerhu12/math-research-public/actions/runs/49375557420), job 151959783982. Archive 16802388984 SHA-256 adf4756ff188faf05d074a2ffced16e5e192ae51cca2dd6dd2082b68b82f06ce. The fixed-motion.npz SHA-256 is f3a747ba6d3f5b7ed21c98b343e9b1134c35519b17894cf7ddc184b53027d0c2, control digest 45b7b36a3be9729c55f0d33891ed9b30459f47f18c96c48920d076e9d925f940.

Keep the twelve weights and the underlying eleven-change reference fixed. In particular, never recompute the target from the new positions. Take the Cartesian spline correction space with 40 angular intervals, the listed additional radial knots, and three regular polar height coefficients, 7222 parameters in total. At the middle impose exact reflected interchange. For each integer pose collect new support directions for the spectral errors and the signed principal curvatures, including cuts at trial positions whose full step fails. Shift the linearization intercept to the same coefficient origin. The projection iteration penalizes the positive largest spectral excess, using the curvature, position and initial chord rows separately. Recompute the true nonlinear prices on the trial segment. The working goal is $68$ ppm. Apply the saved correction as a continuous **piecewise affine** increment to the original quartic movie.

| angular intervals, radial subdivisions, time subdivisions | original peak | corrected integer peak | corrected peak including added times | integer focus | focus including added times |
|:---|---:|---:|---:|---:|---:|
| 480, 4, 4 | 93.367426 | 76.171911 | 93.687572 | 0.99740605 | 1.00141977 |
| 720, 5, 8 | 94.990244 | 84.102016 | 96.943890 | 1.00091964 | 1.00437261 |
| 960, 6, 12 | 94.579001 | 87.259294 | 97.217405 | 1.00176664 | 1.00426860 |

Peaks are sampled relative errors in ppm. Focus uses both signs and the native normalization of the same input. The first pose limits the integer fit on the working labels. At the last two grids the largest full-motion errors occur at $43+5/8$ and $43+2/3$, respectively, both near $v=.0805,\ \theta=.381$. The denser check gives an initial radius sample of $1.4932181$ and axial difference $.89648360$. Both temporal and spatial holdouts fail. We retain the original tensor and these corrections as a starting point for finer spatial and temporal fitting. There is no whole-motion improvement here.
## Physical corrections under the stored coefficient field

[Source](https://github.com/Rogerhu12/math-research-public/blob/4500f77b4e3993e1e57fa2be47326f0dcc617cf4/topics/visible-flex-new-mechanism/scripts/r940_fixed_coefficients_along_the_true_middle_and_the_cartesian_steps_of_all_independent_shapes.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/4500f77b4e3993e1e57fa2be47326f0dcc617cf4/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49378611404](https://github.com/Rogerhu12/math-research-public/actions/runs/49378611404), job 151970765252. Archive 16803113136 SHA-256 1ea4d4d727a2dff7ed8d3910a118ea0654de20ef650cdfee108510557f1545fc. The fixed-motion.npz SHA-256 is 7ac31e5f7a87e6aebe3bab1e83ae23736b9d19122026d89b60c6c22074b6e1c8, control digest 38e0f1395b0e68b644c3b83be3b52025ccd4b7929e9fccf4e75833ea98917d46.

Reload the integer array from the first lifted comparison above. Keep $\sigma=.75$ in both variables, including the new material points. No integration over clocks or new fitting of the coefficient field enters this reconstruction. Repeat the 72-position correction of the preceding test in the same 7222-dimensional space. Use exactly the same rule for adding a continuous increment to the quartic history.

| angular, radial, time | original peak | corrected integer peak | corrected full-grid peak | corrected full-grid focus | peak clock |
|:---|---:|---:|---:|---:|---:|
| 480, 4, 4 | 89.635429 | 75.497626 | 86.773839 | 0.99781325 | 178/4 |
| 720, 5, 8 | 89.240816 | 85.459192 | 87.801671 | 1.00086652 | 356/8 |
| 960, 6, 12 | 90.023089 | 87.978882 | 88.008248 | 1.00170773 | 2/12 |

Each of the three sampled full-grid peaks decreases with this physical step. The holdout peaks exceed the working integer maximum by more than $12$ ppm. The last grid is limited by clock $1/6$ near $(v,\theta)=(.306167,.737947)$. Both added grids fail the signed focus test. They do not establish an admissible continuation.
## Coupling the full transition link under the twelve weights

[Source](https://github.com/Rogerhu12/math-research-public/blob/e70cee895be3d7f799961e700b58d53d9ab9c4ed/topics/visible-flex-new-mechanism/scripts/r940_couple_the_whole_worst_time_link_of_the_fixed_twelve_weight_movie_by_shared_cartesian_controls.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/e70cee895be3d7f799961e700b58d53d9ab9c4ed/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49380548862](https://github.com/Rogerhu12/math-research-public/actions/runs/49380548862), job 151977707572. Archive 16802928796 SHA-256 b18688f51c3833c7c27a38799140c9d0314ea771677ce861acc7ef85143fd482. The coupled-link.npz SHA-256 is 9db7d4376176b543a4f7840aa682e757021b3eda77a95e7453841e6519f9bb35, control digest 1aa50829ca690af666e418329440b5087ef652eb0bc6ca353061521441dd2908.

The twelve-weight fit above has its largest holdout at the first of the 28 previously cubic links. Retain all 72 position corrections. Add five Cartesian spline corrections at $43+j/4$, $0\le j\le4$, with piecewise linear interpolation between those controls. Continue the outer two corrections affinely to zero at $42,45$. On the working grid solve one problem using all nine eighth clocks on $[43,44]$.

For a support row with spatial operator $B$, write its varying part as $B\sum_j a_j x_j$ at the actual clock. Since the $a_j$ are nonnegative and sum to one, the squared norm is bounded by $\sum_j a_j\|B x_j\|^2$. Summing these bounds gives a block diagonal majorant for the primal step. The dual update still uses the true interpolated residual and one common spectral maximum. Curvature and shift have separate rows. Retest the actual nonlinear history, including both adjacent links. The first attempt [49379921946](https://github.com/Rogerhu12/math-research-public/actions/runs/49379921946) completed the fit but failed its audit assertion because a temporal filter persisted during the reconstruction of the comparison. The cited successful run restores all 570 original clocks for each comparison and reproduces the same fitted control digest.

| angular, radial, time | before on $[43,44]$ | after | focus after | after on $[42,45]$ | focus on $[42,45]$ |
|:---|---:|---:|---:|---:|---:|
| 480, 4, 8 | 95.017161 | 69.740121 | 0.99547288 | 87.308034 | 0.99738882 |
| 720, 5, 16 | 96.943890 | 76.496075 | 0.99595845 | 89.249628 | 0.99815365 |
| 960, 6, 24 | 97.217405 | 80.238673 | 0.99616828 | 90.349026 | 0.99825684 |

Both holdout grids show a lower peak and a passing focus sample on all three links. On the densest grid the new maximum of the central link occurs at $43.5$. The remaining links have not received a corresponding correction. These values are samples only.
## Fitting one independently realizable comparison

[Source](https://github.com/Rogerhu12/math-research-public/blob/2b65ab568af6e1fa189d03044cc85dbd62b38fdc/topics/visible-flex-new-mechanism/scripts/r940_one_realisable_symmetric_target_surface_under_the_570_physical_clock_constraints.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/2b65ab568af6e1fa189d03044cc85dbd62b38fdc/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49380506675](https://github.com/Rogerhu12/math-research-public/actions/runs/49380506675), job 151977562715. Archive 16805190853 SHA-256 b9763598efb4ccfcac010cfd2645307a6b3a051b795b00fa90bc0cf040a66467. The target-surface.npz SHA-256 is ead5c62fe0d8f9b052c647f18f7849b5b701035d3f17cae8f0d5b81dcb6b98e6, control digest b6c9a8a0668f06c97b0c0ddd53d9c81f383aef1b45c20c374608850a6d3cb933.

Keep all physical links unaltered. Allow the comparison alone to be the induced tensor $H=dY^T dY$ of a real position map $Y$. Start with the true middle $Y_0$ and add one symmetric 40-interval Cartesian field with the extra radial knots and pole correction. This tests a comparison whose realization is available explicitly whenever the rank and embedding tests pass. Only the sampled tests below have been made.

At each material sample use a common tangent basis for all 570 forms. Write a symmetric matrix with coordinates $(a,p,q)$ for the matrix with diagonal $a\pm p$ and off-diagonal $q$. If $H=(h,b,c)$ and $G_i-H=(u,v,w)$, the instantaneous price is
$$
 \frac{|z|+\sqrt{z^2-\Delta(u^2-v^2-w^2)}}{\Delta},
 \quad z=uh-vb-wc,\quad \Delta=h^2-b^2-c^2 .
$$
This follows from the quadratic for the generalized eigenvalues. Take a maximizing time, signed eigenvalue $\lambda$ and maximizing direction $a_0$. For the chosen branch the derivative with respect to a position increment $P$ is
$$
 -2\,\mathrm{sgn}(\lambda)(1+\lambda)\,
 \frac{(dY a_0)\cdot (dP a_0)}{|dY a_0|^2}.
$$
Retain cuts from successive trials and re-evaluate the largest true error and the trial surface's curvature. The working price decreases from $119.982959$ to $84.452806$ ppm. Freeze that single surface **before** adding samples.

| angular, radial, time | full-grid peak | integer peak | original middle | comparison focus | $\|d(Y-Y_0)H^{-1/2}\|_F$ |
|:---|---:|---:|---:|---:|---:|
| 480, 4, 4 | 84.452806 | 84.452806 | 48.878464 | 0.98710149 | 0.00258360 |
| 720, 5, 8 | 89.689198 | 89.689198 | 49.056422 | 0.98711646 | 0.00256625 |
| 960, 6, 12 | 90.658904 | 90.141846 | 49.153059 | 0.98713222 | 0.00258506 |

The last grid has its largest error at clock $16/12$, near $(.27443,.72977)$. The sampled comparison curvature lies between $-4.114$ and $7.304$, and the sampled position change is below $.000073$. At every tested label the last column squared is less than $6.69$ ppm. Consequently the [affine joining test](../results/R940-exact-time-blocks-and-finite-spectral-witnesses-for-physical-quartic-updates.md) would keep a $50$ ppm middle budget along the complete affine segment at those labels, subject to the numerical errors. The geometry of the segment still needs a separate check. This is a fixed static comparison for subsequent position refinements. There is no all-label price or exact whole-motion assertion.
## A finer physical space under the stored spline

[Source](https://github.com/Rogerhu12/math-research-public/blob/fc47f1bbd6793ff1132cc3a90ff7cc7bd9047298/topics/visible-flex-new-mechanism/scripts/r940_resolution_holdouts_at_five_real_clocks_of_the_same_lifted_tensor_field.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/fc47f1bbd6793ff1132cc3a90ff7cc7bd9047298/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49381202188](https://github.com/Rogerhu12/math-research-public/actions/runs/49381202188), job 151980036197. Archive 16804428449 SHA-256 39122a038c7e271c6331247f0296fd76edcc85d82d729f0d190bbb324b5e6dac. The refined-times.npz SHA-256 is 2d575aa9cd0528b13bda8c593b66cb23780ab402eaab3b8e51fe4090aec88d98, control digest 8ce1831147cfe24650e742b70c7ceedb058a7d8dc95398936aa1705e2f31ae31.

Retain the full $\sigma=.75$ coefficient field and all previous linear increments. Add an independent Cartesian increment at each selected actual time. Use 80 angular intervals and all 102 radial intervals, with 24263 position parameters per pose. Fit on $720,6$ samples with a $60$ ppm working goal and a stronger focal penalty. Check unchanged corrected poses on the two finer grids. Each comparison in a pair uses the identical clock, material samples, and tensor.

| clock | working before | working after | $960,8$ before | after | $1200,10$ before | after | final focus |
|:---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 87.97888 | 75.10430 | 90.06784 | 82.11673 | 89.87508 | 84.34893 | 0.99657256 |
| $1/6$ | 88.02054 | 74.38921 | 90.28153 | 81.19617 | 90.07861 | 83.68407 | 0.99658160 |
| 1 | 84.48371 | 71.11227 | 86.27415 | 77.53778 | 86.19069 | 79.82645 | 0.99654676 |
| 39 | 78.42513 | 64.81999 | 78.63331 | 73.17417 | 78.57641 | 70.62437 | 0.99685340 |
| $44.5$ | 87.62765 | 60.00645 | 86.77623 | 64.87288 | 87.80809 | 65.52897 | 0.99643373 |

All ten holdout comparisons improve. The $1200,10$ contracted errors still exceed the working peaks, most strongly at the early clocks. The maximum holdout focus over both grids and these five poses is below $.996854$ numerically. These are independent physical increments at five times. They have not yet been connected to the neighboring poses, and no interval or convergence certificate follows.
## Refining five clocks at the unchanged twelve-weight metric

[Source](https://github.com/Rogerhu12/math-research-public/blob/516c29f0d0227b4dd7376689953726e06e1d94dd/topics/visible-flex-new-mechanism/scripts/r940_refine_the_fixed_metric_fit_at_true_inner_clocks_and_integer_position_witnesses.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/516c29f0d0227b4dd7376689953726e06e1d94dd/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49380410573](https://github.com/Rogerhu12/math-research-public/actions/runs/49380410573), job 151977230785. Archive 16803718402 SHA-256 667c7de32233cb982e9219e65f433eb3120f60abae05f6bf0c7a1c29e38882bd. The refined-times.npz SHA-256 is 1d53d0899857aa3a74f3a44a994527e0e5b369922a3cdd7c2e99714e6254ace0, control digest 8eb0bca6e2161b5c4306cb29924fabc228ecb4d94e0b07e050014c6376d46d60.

Using the unchanged 72 linear increments as a starting point, add 80 angular intervals by all 102 radial intervals as a second physical correction and use a $720,6$ working grid. Two of the times are in the interior of the transition link, another two are limiting integer poses. The real middle is checked with the identical low target of $60$ ppm and receives zero additional increment. The earlier [49379246650](https://github.com/Rogerhu12/math-research-public/actions/runs/49379246650) computed the same working fields but its check correctly stopped when the selected-pose filter omitted some of the quarter clocks in the tensor. The cited run removes the filter immediately after obtaining each selected position.

| clock | working before | working after | $960,8$ before | after | $1200,10$ before | after | final focus |
|:---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 87.23421 | 74.68403 | 89.61950 | 79.33405 | 89.50046 | 79.31785 | 0.99648958 |
| 39 | 79.60523 | 69.35553 | 81.42424 | 76.96214 | 81.33990 | 74.79210 | 0.99653827 |
| 43.5 | 96.81791 | 63.66241 | 97.00279 | 70.49904 | 96.76258 | 69.05392 | 0.99638998 |
| $43+2/3$ | 96.99661 | 62.19030 | 97.22904 | 68.01897 | 97.03907 | 67.68007 | 0.99643040 |
| 71 | 36.33293 | 36.33293 | 36.39817 | 36.39817 | 36.76291 | 36.76291 | 0.98449348 |

The eight nontrivial comparisons improve on their respective added grids. The two interior solutions are independent of the separate coupled-link computation. Their apparent improvement does not price a connection. These are samples on five fixed clocks.
## A denser coefficient array is a different input

[Source](https://github.com/Rogerhu12/math-research-public/blob/ea9a588e1e6dd2ae1f84e1c68c4c8e95bc9c005a/topics/visible-flex-new-mechanism/scripts/r940_thicken_the_anchor_grid_on_the_eighth_clock_middle_reference_without_changing_the_poses.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/ea9a588e1e6dd2ae1f84e1c68c4c8e95bc9c005a/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49379474638](https://github.com/Rogerhu12/math-research-public/actions/runs/49379474638), job 151973884942. Archive 16803424998 SHA-256 c708343b627f9afc61f22a6cdd05331704cff0086e81eefddfc594ba6057edb9. The material-spline.npz SHA-256 is 07324b7f33ef6bf34317f15a498927e04d04003d491627c9186663908d786904, control digest fa0ac0467d1a19858ef3f282eaf879fb9116dccf75e9e04ae62873962189e64c.

Resample the reference history at 569 times and their reflections, on $960,8$ material anchors. Rebuild a separate coefficient file and hold that file fixed on every grid in a row. The original [49378278379](https://github.com/Rogerhu12/math-research-public/actions/runs/49378278379) stopped after forming the six blocks because the exchange ordering was local to each block. The cited run also defines the order at the final check. Here the two filter parameters are angular and radial, still in index units.

| two bandwidths | $480,4,4$ | $720,5,8$ | $960,8,8$ | $1200,7,12$ | minimum $K$ | maximum $K$ |
|:---|---:|---:|---:|---:|---:|---:|
| 0, 0 | 74.99270 | 80.18341 | 74.99274 | 78.71674 | -26.31750 | 18.55252 |
| 0.45, 0.45 | 78.00153 | 83.58351 | 78.00153 | 80.40349 | -21.56703 | 15.22158 |
| 0.55, 0.7 | 84.16986 | 90.78030 | 84.16986 | 84.20286 | -13.89117 | 23.15845 |
| 0.75, 0.55 | 80.87631 | 86.93862 | 80.87631 | 82.15289 | -16.45004 | 17.17633 |
| 0.75, 0.75 | 85.11613 | 91.85457 | 85.11613 | 84.85333 | -14.30261 | 23.56901 |
| 1, 0.75 | 85.17769 | 91.91105 | 85.17769 | 84.90845 | -14.15494 | 23.30975 |
| 0.75, 1 | 88.75168 | 95.84320 | 88.75168 | 87.51620 | -14.97707 | 20.62133 |
| 1, 1 | 88.80143 | 95.88796 | 88.80143 | 87.56162 | -14.82560 | 20.37439 |
| 1.25, 0.75 | 85.25614 | 91.98310 | 85.25614 | 84.97846 | -13.98753 | 23.04515 |

These are sampled intrinsic curvatures and peak prices in ppm. Every bandwidth here has samples with $|K|>1/.298645^2$. This is a warning for a limit of approximations at that absolute tube scale. The numerical extrema alone are insufficient for a rigorous obstruction. The earlier coefficient field at $480,4$ remains independent of this test. Changing the reference coefficients at the same time as refining a physical solver would not test the required fixed input.
## Two physical corrections to the induced metric at six fixed clocks

[Source](https://github.com/Rogerhu12/math-research-public/blob/797811b861dce9f8c8b07bbfdcd020f4e28185de/topics/visible-flex-new-mechanism/scripts/r940_refine_physical_poses_at_the_same_induced_metric_of_one_real_target_surface.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/797811b861dce9f8c8b07bbfdcd020f4e28185de/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49381763710](https://github.com/Rogerhu12/math-research-public/actions/runs/49381763710), job 151982025248. Archive 16805309557 SHA-256 326182204a6db2c42ed1791f309f9535d67c71ec54b9306e4cdb48a086dc025f. The level-0.npz SHA-256 is 61e2c962eb4d55fdf5d2d97edf2bf0535153836f32f392b72b609db295d27804, control digest 48a58abe53f302f2b6989142e8c4fb8f75144c638910342c09cb13b8e2639695. The level-1.npz SHA-256 is 313ceae2ac4d4f2b0c1b1c0c6981607ec018edaaa39dfd214813bdb7fc6495b2, control digest 0607712eb735d3238da437e9a48bd31ea70529d37e1109309e16f4f083fc3131.

Freeze $H$ at the [realized comparison](../results/R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md). Starting from the eleven changes, keep the original clocks and labels. Add a first position field in the same 7222-dimensional space as the target, fitted on $480,4$ with a requested threshold of 58 ppm. Without altering $H$ or discarding that update, fit a second field with 80 angular intervals and all radial knots, 24263 parameters, on $720,6$. Both corrections use independent coefficients at the six listed times. All entries below are sampled spectral errors in ppm for the actual nonlinear positions. Each triple consists of the original, first and second physical fields at the given resolution.

| clock | $960,8$ original | first | second | $1200,10$ original | first | second | last sampled focus on $1200,10$ |
|:---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 91.04340 | 95.90895 | 83.97793 | 91.27571 | 94.77951 | 83.30184 | 0.99670319 |
| 1/6 | 91.00474 | 95.27854 | 82.84769 | 91.08659 | 94.16950 | 82.56444 | 0.99662609 |
| 1 | 89.19021 | 90.05522 | 80.48273 | 88.85221 | 88.94968 | 79.47199 | 0.99685292 |
| 39 | 86.03862 | 76.58788 | 72.66315 | 87.49605 | 77.20426 | 71.52876 | 0.99669846 |
| 43+2/3 | 83.69449 | 76.13196 | 66.15303 | 83.69449 | 76.32898 | 65.42940 | 0.99651621 |
| 44+1/2 | 84.98919 | 73.30375 | 62.18816 | 85.01135 | 72.27982 | 63.04993 | 0.99648493 |

The first correction misses larger errors between its working nodes at all three early times. Its largest working value is 80.25344 ppm. The second field lowers all twelve independently remeasured peaks compared with both previous fields. Its largest working value is 78.21744 ppm. At time zero the second working grid gives maximum radius 1.4932213164 and axis half-chord difference 0.8964645787. Only the first radial strip contributes to the displayed radius in the independent audit, so no complete audit radius is inferred from that column. No all-time interpolation, interval error, tube bound or limiting floor is claimed for these corrections.
## Adaptive clocks on the twelve-weight transition

[Source](https://github.com/Rogerhu12/math-research-public/blob/42e02a72db9a3a89641fb95f47a6ce0f76ab9611/topics/visible-flex-new-mechanism/scripts/r940_adaptive_whole_clock_contacts_on_the_same_quartic_transition_with_more_spatial_controls.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/42e02a72db9a3a89641fb95f47a6ce0f76ab9611/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49382417608](https://github.com/Rogerhu12/math-research-public/actions/runs/49382417608), job 151984370400. Archive 16806247161 SHA-256 03b389cc867fc6c13a779625b104d36b85bb04883b9d608b7cca45453e089532. The coupled-link.npz SHA-256 is 547ecb5ae81e4eebffd3e7ee264d3901ec9c1e3a43127e3896ab07f38f55420e, control digest 85c1ece5a92d05fbdc7b6e14970a864342cabcd48327f7badb397ceacd88940d.

Retain both prior fields of [the transition experiment](#coupling-the-full-transition-link-under-the-twelve-weights), including the 72-knot correction and the five additional affine knots on $[43,44]$. This is the **twelve-weight** comparison. The induced comparison from the previous section is a separate input. Add five more independent 24263-coefficient spatial fields at the same five times. Use the earlier linear interpolation and endpoint taper on the two adjacent links. Use 80 angular intervals and all radial knots.

For each fixed material sample, first remove the known piecewise affine term from the five equispaced derivative values to recover samples of the quartic part. Let $V$ be the degree-four Bernstein evaluation matrix at quarters and $V_l$ the evaluation at the five restricted nodes of subinterval $l$. The map from those original values to restricted controls is $V^{-1} V_l V^{-1}$. Restore the piecewise affine terms by degree elevation. Use both ordered factors to form the nine control matrices of each relative Gram error. During binary subdivision, the largest endpoint error is a lower estimate of the maximum spectral norm. The maximum coefficient norm is an upper estimate by convexity. Stop at a difference of $5\,10^{-11}$ in strain. These are floating estimates without roundoff enclosure.

A constraint can now use the actual maximizing clock of its individual label and subinterval. The linearized rows carry the corresponding two temporal weights. The block normal preconditioner uses their convex upper estimate. Test trial fractions by repeating the entire separation and checking sampled curvature at eighths. The final linear surrogate value around 62 ppm does not extend to the actual updated fields.

| spatial mesh | time intervals for the grid check | prior grid ppm | new grid ppm | new adaptive ppm | new quarters ppm | entire three-link grid ppm |
|:---|---:|---:|---:|---:|---:|---:|
| 720,6 | 8 | 80.243942 | 71.271390 | 71.271390 | 71.271390 | 89.492508 |
| 960,8 | 16 | 82.317411 | 74.742312 | 74.742312 | 74.742312 | 89.705024 |
| 1200,9 | 24 | 82.476868 | 75.361782 | 75.361782 | 74.616387 | 89.183031 |

On the last grid the maximum on the central link occurs at 43.375. Sampling only the quarters would miss about 0.7454 ppm. The three-link value on that grid **increased** from 88.783536 to 89.183031 ppm. All listed three-link grids have focus below .99833 and position change from the original base below .000129. The result concerns refinement of the one link. The adjacent links need to be in the objective for a trajectory claim.
## Third grid at five clocks of the stored spline comparison

[Source](https://github.com/Rogerhu12/math-research-public/blob/4da8074899d5f69e2590bc11740ca00d5b3f8cae/topics/visible-flex-new-mechanism/scripts/r940_active_spatial_columns_at_the_third_resolution_of_five_real_positions_with_one_induced_tensor.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/4da8074899d5f69e2590bc11740ca00d5b3f8cae/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49382691358](https://github.com/Rogerhu12/math-research-public/actions/runs/49382691358), job 151985309295. Archive 16806327201 SHA-256 3da3e895b95db7e6d834db5275e7dba2fe4af121dfd47106d0cde8bb8d5d7247. The refined-times.npz SHA-256 is d9b257b250f08c8d9370f0ba5c02196179a761d0056c7631ed189c9c19e53aa8, control digest 599a650c6d8603dcdc284ca4f109a56933aa193a570e90a7f1e99322446e685b.

This calculation continues [the earlier spatial refinement](#a-finer-physical-space-under-the-stored-spline) with the same $\sigma=.75$ spline coefficients on the old middle. In particular the target here differs from the realized metric of the six-clock experiment. Keep the 72-knot increments with their affine time interpolation and each of the five second-level fields. At each of those five clocks add a third field with 160 angular intervals, all radial knots and the midpoint of every radial interval whose midpoint lies strictly between .042 and .42. The working grid uses $960,8$. Of the 76802 possible coefficients, keep the active columns of the successive constraints and every currently nonzero coefficient. The five final subproblems retained between 61634 and 68961 columns.

| clock | working before | working after | $1200,10$ before | after | $1440,12$ before | after | final focus |
|:---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 82.11673 | 74.59033 | 84.34893 | 77.55109 | 85.09586 | 79.20860 | 0.99644669 |
| $1/6$ | 81.19617 | 73.85531 | 83.68407 | 76.82588 | 84.42478 | 78.46739 | 0.99669358 |
| 1 | 77.53778 | 70.64937 | 79.82645 | 73.50076 | 80.45142 | 75.09200 | 0.99649947 |
| 39 | 73.17417 | 62.95468 | 70.62437 | 64.32837 | 73.17295 | 65.15174 | 0.99819561 |
| $44.5$ | 64.87288 | 57.17308 | 65.52897 | 58.88372 | 65.47921 | 59.64092 | 0.99677039 |

All ten independently evaluated errors in ppm decrease with this third field. The largest working estimate 74.59033 is smaller than the two remeasured values for the initial pose, 77.55109 and 79.20860. The last differences show the importance of spatial checks beyond the working grid. The largest reported working focus is .998190, radius 1.49322424 and half-chord difference .89646472 at time zero. Focus, displacement and metric entries are floating estimates. These fields specify five positions with separate coefficients and supply neither an interpolation estimate nor a limiting accuracy for the motion.
## Third physical refinement at the same induced comparison

[Source](https://github.com/Rogerhu12/math-research-public/blob/c876da2ac32bf5e9b945df8a210acbf6764701cd/topics/visible-flex-new-mechanism/scripts/r940_a_third_cartesian_refinement_on_six_identical_clock_slices_of_the_induced_target.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/c876da2ac32bf5e9b945df8a210acbf6764701cd/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49386510963](https://github.com/Rogerhu12/math-research-public/actions/runs/49386510963), job 151998911486. Archive 16808496740 SHA-256 d4dc7d207588727f4e6af4e57b1cac2102ac9376c597b051082b38a7342a91de. The refined-times.npz SHA-256 is fbf9abe94da345042b9b10c78424d43e0b85c42726964dc841cb16594adc88ab, control digest a240f37f52e9c4a4dae503e8514cd6fb7f3239881b465ebd7d20d69269108e20.

Freeze all data of the [two previous corrections](#two-physical-corrections-to-the-induced-metric-at-six-fixed-clocks), including the realized comparison and the six material times. Add a separate 76802-parameter correction per time in the 160-interval space above. Use $960,8$ for the working grid and request 51 ppm. The following entries compare the second and third levels in ppm, including remeasurement of both earlier increments on each additional grid.

| clock | working before | working after | $1200,10$ before | after | $1440,12$ before | after | final focus |
|:---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 83.97793 | 77.62456 | 83.30184 | 80.33252 | 83.98987 | 80.26960 | 0.99650685 |
| $1/6$ | 82.84769 | 76.87668 | 82.56444 | 79.12030 | 82.87290 | 79.57204 | 0.99638057 |
| 1 | 80.48273 | 73.69350 | 79.47199 | 75.50790 | 80.48273 | 76.58714 | 0.99641496 |
| 39 | 72.66315 | 64.42014 | 71.52876 | 65.85679 | 72.66315 | 65.69824 | 0.99792250 |
| $43+2/3$ | 66.15303 | 57.17314 | 65.42940 | 58.67826 | 66.16490 | 59.60505 | 0.99737551 |
| $44.5$ | 62.18816 | 55.72058 | 63.04993 | 56.41753 | 63.45082 | 56.30181 | 0.99670614 |

Both remeasurement columns improve at each time. On $1200,10$ the initial errors across the original and three corrected positions are 91.27571, 94.77951, 83.30184 and 80.33252 ppm. The corresponding sequence at 44.5 is 85.01135, 72.27982, 63.04993 and 56.41753 ppm. On the third working grid the initial radius is 1.49322537, the initial axis half-chord difference is .89646251 and the largest focus among these poses is .99792251. These are samples, with no all-time, geometry or convergence claim.
## Seventy-two positions reaching the prescribed comparison

Use the unchanged [realized metric](../results/R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md). Solve independently for a Cartesian addition to each of the first 71 integer positions in the 7222-dimensional space with 40 angular intervals and the same radial knots as the comparison correction. At time 71 use the prescribed comparison correction itself. The comparisons at the terminal samples agree to $1.1\cdot10^{-9}$ ppm. Add the piecewise linear interpolation of these fields to the original quartics. This reaches the comparison without adding a separate bridge. Each static search collects new direction cuts on its actual trial position and checks the quadratic metric at several fractions of the proposed step. It also remeasures signed principal curvature and the initial landmarks when accepting a fraction.

| physical sample set | input error in ppm | trial error in ppm | trial focal ratio |
|:---|---:|---:|---:|
| 720 angular, 6 radial, integer | 90.11061 | 80.44460 | .997096 |
| same spatial grid, quarter clocks | 90.59966 | 88.96790 | 1.007621 |
| 960 angular, 8 radial, integer | 91.04340 | 85.80044 | .997016 |
| same spatial grid, eighth clocks | 91.10950 | 90.11571 | 1.009822 |

The focal maxima and metric maxima are recorded separately. At both time refinements the largest trial spectral error occurs at clock $44.5$. On the fine samples its material coordinates are $(.269475,.7592182246175333)$. The fine initial radius and axial difference are 1.493223405 and .8964676935. These are numerical measurements. Interpolating these independent corrections loses the focal budget between integers and recovers little of the knotwise decrease there. This trial is unsuitable for a whole-motion claim.

[Source](https://github.com/Rogerhu12/math-research-public/blob/51e626d815aab389999e87fd98eb1d55283e1e8f/topics/visible-flex-new-mechanism/scripts/r940_one_fixed_induced_target_and_an_actual_half_motion_that_reaches_it.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/51e626d815aab389999e87fd98eb1d55283e1e8f/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49385075526](https://github.com/Rogerhu12/math-research-public/actions/runs/49385075526), job 151993810237. Archive 16807763912 SHA-256 01ad2ecbef8f38e4afc0caf0d3415647ca620cc171240b8876dc049488d8c5da. The fixed-motion.npz SHA-256 is 99c6d65f237794ee3c1a8ada3bb234c980223336102838df82d9ff741e5c14ff, control digest 29fa23557c46b243257d4d2d7e98b44627f54284c24d775fe00890041e428015.
## Joint correction and separation on all 71 continuous links

With the same realized $H$, use 17 temporal controls of dimension 7222, placing the last at zero. Retain the original link to the comparison via the short separate bridge. Between temporal controls add a linearly varying spatial position field to each original quartic. At each sampled label evaluate the original whitened tangent matrices at the five equally spaced clock fractions and invert the degree-four interpolation matrix. Add the linear increment in Bernstein form. The actual $2\times2$ Gram polynomial has degree eight. Adaptive bisection keeps the sampled spectral maximum and the largest operator norm of the remaining Bernstein coefficients. The stopping gap is $5\cdot10^{-11}$ in strain. This uses ordinary floating arithmetic including control recovery, so the gap measures search depth and gives no rounding enclosure.

Use active spectral directions at these interior clock maxima as rows in one coupled solve, together with geometry rows at the knots. Retain previous rows between solves. On the 720 by 5 work grid the initial whole-link estimate was 89.689198 ppm. The first solve predicted 80.054456 ppm on its collected spectral rows, while actual reevaluation of the proposed whole step gave 102.399965. The lowest reevaluated price over 14 full trials was 95.074304, above the old price. Thus all were rejected. The saved correction is zero.

On the unchanged trajectory the 960 by 8 and 1200 by 10 searches gave 91.169029 and 91.346947 ppm. The latter maximum was found near clock .0546875 at $(v,\phi)=(.3073,.71733032257)$. The largest twelfth-clock sample there or elsewhere on the grid was 91.329331 ppm. This motivates repricing interior times on each backtracking step as well. These are sampled material values consistent with the [93 ppm certificate](../results/R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md#direct-comparison-on-the-entire-motion).

[Source](https://github.com/Rogerhu12/math-research-public/blob/82d306bfdd2c20d4a276ea417c2b952ed1ff0108/topics/visible-flex-new-mechanism/scripts/r940_simultaneous_continuous_clock_separation_over_the_quartic_sphere_for_one_induced_metric.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/82d306bfdd2c20d4a276ea417c2b952ed1ff0108/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49386358146](https://github.com/Rogerhu12/math-research-public/actions/runs/49386358146), job 151998367562. Archive 16809507703 SHA-256 4fafb248e1d5232c03a988f05278283cf6cdcdcc35594b945cfd3e02d4bfac16. The multi-knot.npz SHA-256 is 34fd24efdca28b8b4dd7aa4505da8f4874e1caf069aadac4ef1e6d75459c67ae, control digest 019ce740bd05451d50b0b51b6beaec0c3ecabe1669180457a1739c63e86db917.
## Fourth independent spatial corrections with the full tangent circle

At the same six clocks and same realized $H$, retain the three preceding corrections. Add 240 angular spans and all radial knots with additional midpoints in $(.042,.42)$, giving 115122 Cartesian variables per position. Use the preceding position as $X$ in the [two convex spectral rows and the local covariance test](../results/R940-frozen-tangent-projections-of-all-chords-and-independent-static-solves-for-the-whole-induced-metric-motion.md). The curvature row uses $R=.29866$. The separate physical principal-curvature measurement continues to use $.298773$. After whitening the affine lower first form, the squared vector curvature is $|p+q\cos(2\theta)+r\sin(2\theta)|^2$. The program diagonalizes the quadratic in the two trigonometric coordinates and solves its scalar multiplier equation, treating the vanishing top projection separately. It checks 72 trial jets against 8192 rays. At each measured maximizer above the cutoff it adds an affine support row for the norm inequality. This is a numerical local curvature separation, without the two-point constraints on the rest of the surface.

| clock | previous true error, 1680 by 14 | new true error, 1200 by 10 | new true error, 1680 by 14 | new convex estimate, 1680 by 14 |
|:---|---:|---:|---:|---:|
| 0 | 80.54655 | 76.48289 | 77.22350 | 77.27030 |
| 1/6 | 79.87626 | 74.92935 | 75.69859 | 76.16945 |
| 1 | 77.02768 | 71.84105 | 72.03594 | 72.03594 |
| 39 | 65.98054 | 61.07640 | 61.02469 | 61.43139 |
| 131/3 | 60.01675 | 54.92062 | 55.56360 | 55.63656 |
| 44.5 | 56.61619 | 52.65949 | 52.71575 | 52.73983 |

All metric columns are ppm at the indicated spatial samples. The first column uses the same finer grid as the last two. The source labels in AUDIT are sixths of a link, while POSITION and TEST report quarter units. The fine initial radius and axial difference were 1.49322767 and .89646039. The largest sampled focal ratio across these six positions was .998953. The first clock also gave 76.76300 ppm on the intermediate 1440 by 12 grid.

The final accumulated first-clock rows supplied a numerical dual diagnostic. Nonnegative row weights with the spectral weights normalized to sum to one give an affine expression $a+w^Tx$ below the collected spectral maximum for coefficients satisfying the chosen affine guards. On $x^TRx\le T^2$ this gives $a-T\sqrt{w^TR^{-1}w}$, with $R$ here the quadratic regularizer. For the norm of the saved update the first-clock numbers were $10^6a=74.93690$, $T=.0010991551$ and the resulting estimate 73.90787 ppm. This is not a lower certificate for the original nonlinear problem. The saved update itself had maximum positive collected guard residual $3.36\cdot10^{-6}$ in row units. Guard quantities and the solve are floating point.

The six improvements are independent static trials. Their displacements are still much smaller than the [necessary movement at the anchored initial time](../results/R940-the-order-of-two-overlapping-mirror-chords-with-a-common-curvature-profile.md#certified-horizontal-loss-from-the-axis-of-the-realized-middle), so extrapolating these errors to zero while retaining all positions near the guide is unjustified.

[Source](https://github.com/Rogerhu12/math-research-public/blob/ae9e51a174481541905743649b58f13eb46f589b/topics/visible-flex-new-mechanism/scripts/r940_the_frozen_covariant_curvature_cone_in_a_fourth_physical_refinement_of_the_same_six_times.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/ae9e51a174481541905743649b58f13eb46f589b/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49389861777](https://github.com/Rogerhu12/math-research-public/actions/runs/49389861777), job 152010809543. Archive 16811015448 SHA-256 8f6ea956914579a55eebcaf5983f11f7df8ad1501a9f3e1452efec96b0bbaf1e. The refined-times.npz SHA-256 is 7a2c4eb88bc988d9f25c5bf005e0a1e9ac32d605ea554146a42fab56938ed1a9, control digest 0a0b82381f4be618a614ed5a2a1bb24c56bfdc129acb320e70e15e06b165f5f5.

## Coupled time controls with full clock backtracking

[Source](https://github.com/Rogerhu12/math-research-public/blob/d0b1cf70821c62bd4ef9d34af8a4d4f0fe5e564e/topics/visible-flex-new-mechanism/scripts/r940_full_link_backtracking_on_the_coupled_physical_position_updates_with_a_realized_target.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/d0b1cf70821c62bd4ef9d34af8a4d4f0fe5e564e/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49393345230](https://github.com/Rogerhu12/math-research-public/actions/runs/49393345230), job 152023207145. Archive 16811827460 SHA-256 618a2fe33c98dfffa655bd1caa09ac223df4205c7b3e0e094afa8adf710310d9. The multi-knot.npz SHA-256 is 378793e0fca7eec88718eb2b972f406b6988115cbc4c9c78fe81cb93cb1b0f63, control digest e3fc691c24424a6f4fb58789b5f44f23b18f71922571174cfe321be1f41ad289.

Keep the previous realized comparison at the middle of the eleven-change movie. The same 17 control rows in physical position are used, with the last held at zero, dimensions $17\times7222$. In addition to retaining active contacts from every full proposal, try fractions $1,1/4,1/16,1/64$ of the step until the actual peak on the working spatial grid decreases. At every fraction the entire first half of time is tested. The second half has equal maxima by exchange symmetry. All 18 iterations accepted a strict sampled decrease, four each at $1/4$ and $1/16$, ten at $1/64$. No whole proposal was accepted.

| spatial steps per quadrant and radial span | before, ppm | after, ppm | time reaching new peak | new peak on the indicated discrete times, ppm | sampled focal ratio |
|---|---:|---:|---:|---:|---:|
| 720,5 | 89.68920 | 82.99022 | 0 | 82.99022 at quarter steps | 1.000462 |
| 960,8 | 91.16903 | 87.66963 | .154296875 | 87.65291 at eighth steps | 1.000464 |

The full-clock columns use the degree-eight Bernstein test in double precision with $5\cdot10^{-11}$ stopping tolerance on normalized error. The integer-clock maximum on the second mesh alone was 87.16401 ppm rounded up. Its full-time maximum was at $(v,\phi)=(.306875,.7183120703)$ approximately. The sampled initial radius, half-chord gain and maximum displacement from the older guide were $1.49322074$, $.89648504$, and $.000131526$. The time-control changes improved this metric objective on both spatial grids but exceeded the focal budget. No new tube or upper certificate follows. The [anchored waist obstruction](../results/R940-the-order-of-two-overlapping-mirror-chords-with-a-common-curvature-profile.md#certified-horizontal-loss-from-the-axis-of-the-realized-middle) also applies to any proposed vanishing-error continuation with the stated anchor and small-displacement restriction.

## Independent position changes at internal quarter clocks

[Source](https://github.com/Rogerhu12/math-research-public/blob/c101d7c69076de279471c4e0882e7cddfa7cb224/topics/visible-flex-new-mechanism/scripts/r940_refine_the_coupled_real_motion_at_internal_quarter_clocks_while_keeping_the_exact_target.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/c101d7c69076de279471c4e0882e7cddfa7cb224/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49391520919](https://github.com/Rogerhu12/math-research-public/actions/runs/49391520919), job 152016742535. Archive 16811182648 SHA-256 16b087a5d91610b345679a5041d368dcd630496b67dfbfd9d9e8dd39c516f524. The fixed-motion.npz SHA-256 is dc6e1968cb89f5ea0f9d05c8fd76ad2b88e602720c427782d51e1a797d4de4e1, control digest a8a81578f119b009998b2474f19311d4dff483ee5133801ec742c1a84af9bc86.

Use the same induced comparison as above including the added field at time 71. Start from the 72 independent integer-clock updates with digest 29fa23557c46b243257d4d2d7e98b44627f54284c24d775fe00890041e428015, linearly interpolated over each physical quartic. At the original working grid of 960 angular intervals and eight radial substeps the inherited positions on the quarter clock had peak $90.11571$ ppm and focal ratio $1.007621$. Refit 61 actual positions selected by the score and focal tests. At the central clock set the correction exactly equal to the archived reference field. Use piecewise affine interpolation of the resulting 285 rows of 7222 coefficients over the existing quartic surface positions. The same reference field is used throughout. The sampled error at the central position after this assignment is below $1.2\cdot10^{-9}$ ppm.

| test mesh | temporal steps per link | initial guide metric error in ppm | changed error in ppm | sampled focal ratio | maximum displacement from tube guide |
|---|---:|---:|---:|---:|---:|
| 960 by 8 | 8 | 91.10951 | 80.11330 | .999059 | .000146776 |
| 1200 by 10 | 12 | 91.32934 | 85.22647 | .998676 | .000146779 |

Both observed peaks on the new input are at time zero. The finer one is near $(v,\phi)=(.28554,.7291112950)$. The sampled maximum initial radius is below $1.49322616$, and the two marked axial half-chords differ by $.8964610198$ rounded down. This is a measured improvement on the **unchanged** comparison, including the earlier over-budget sampled focal event. It carries no interval conclusion. The two spatial grids locate the maximum at quite different material points. Moreover the measured displacement is far below the [forced excursion](../results/R940-the-order-of-two-overlapping-mirror-chords-with-a-common-curvature-profile.md#certified-horizontal-loss-from-the-axis-of-the-realized-middle) in the class keeping these mirrors, this anchor and the stated reach as the metric error tends to zero. A continuation confined to tiny changes of this input cannot complete the fixed-comparison task. The [positive-turn calculation](./R940-physical-cap-refinement-with-the-exact-positive-waist-tensor-held-fixed.md) changes the actual metric and starts a separate refinement.
