# The actual 142 links on one repaired physical middle

Numerical evidence. Use the [fixed induced metric and explicit clock width](../results/R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md#an-explicit-clock-width-for-both-full-motions) on the original forty-interval trajectory. Its unaltered endpoint guarantees are proved there. The comparison $H_1$ is the physical middle after the symmetric compact repair with width $1/128$ in the 142-link clock. It is held fixed in the following trial, including on the second half obtained by exchanging the two horizontal axes. The 74.75 ppm input has additional physical changes and is treated separately.

## Restricting to selected sites gives an unacceptable step

The [source](https://github.com/Rogerhu12/math-research-public/blob/8977736fc8d957f92f0546a3e73cdf077a5879c6/topics/visible-flex-new-mechanism/scripts/r940_all_seventy_two_cartesian_clocks_on_the_fixed_physical_metric_with_the_short_reversal_removed.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/8977736fc8d957f92f0546a3e73cdf077a5879c6/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 8977736fc8d957f92f0546a3e73cdf077a5879c6 produced [run 49390259669, job 152012237310](https://github.com/Rogerhu12/math-research-public/actions/runs/49390259669/job/152012237310). At each integer clock from 0 to 70 use an independent tensor product cubic spline for an additive physical displacement with the three reflection parities. Add the linear action of a diagonal matrix on the current base position. Interpolate both fields linearly in clock to the independently evaluated true links. Fix both fields to zero at 71. On selected contacts use two-sided generalized eigenvector cuts, the derivative of the actual normal for focal cuts, and line searches against the true changed positions. The two spatial levels have $(128,68)$ and $(255,113)$ radial and angular intervals on the transformed rectangle.

| Level count | Radial per span | Angles | Time per link | Evaluations | Peak ppm | $10^6(1-.29869\max|\kappa|)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 240 | 1 | 7079616 | 118.678546 | 1486.121 |
| 1 | 5 | 360 | 2 | 26327730 | 181.841336 | 1354.557 |
| 2 | 4 | 240 | 1 | 7079616 | 175.452346 | 1486.416 |
| 2 | 5 | 360 | 2 | 26327730 | 175.245115 | 1350.080 |
| 2 | 6 | 480 | 3 | 62995608 | 175.570716 | 1511.756 |
| 2 | 7 | 600 | 4 | 122297490 | 175.585100 | 1471.995 |

The first 13446 selected rows started at 118.678546 ppm and the iteration 25 maximum there was 86.708280 ppm. The first independent test instead gives 181.841337 ppm. After selecting 44589 new rows and adding the second field, the finest retest still sees 175.585100 ppm at clock zero near $v=.1755714,\ \phi=.1021018$. Reject both increments. The curvature tests are sampled only. This failure motivates retesting every affected sample of a complete grid at each step, with the unreduced maximum outside each physical support retained in the objective.

| Output | SHA-256 |
|---|---|
| Archive 16808543953 | f7682e0d434937b673b1e0da2f24d6a0f10be5dce47f4b762e469ba9f4c2441c |
| retained.npz | d9236a7ce41c449d7d6f2046500bc96f44e93b8f589b5c9df510e6696b33105e |
| summary.json | 13acbe231fdef36d5fb941782502c79160b42146dba85ad824ae1be5cf070eb5 |

## Full retesting on each changed support

Numerical evidence. The [program](https://github.com/Rogerhu12/math-research-public/blob/cee8686e2fffbf7deb2844d67478b1df3cdf5ee8/topics/visible-flex-new-mechanism/scripts/r940_full_backtracking_over_every_material_site_of_the_repaired_middle_sphere_at_all_guard_clocks.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/cee8686e2fffbf7deb2844d67478b1df3cdf5ee8/.github/workflows/angular-projection-at-seventeen-spheres.yml) at cee8686e2fffbf7deb2844d67478b1df3cdf5ee8 produced [run 49393435837, job 152023534594](https://github.com/Rogerhu12/math-research-public/actions/runs/49393435837/job/152023534594). Keep $H_1$ and the entire base clock unchanged. Use one $(148,78)$ field at each of the first 71 clocks, with no world scaling. Store all 33407346 rows of the first two grids. A proposed step affects only cells whose cubic support meets its nonzero coefficients at one of the incident clocks. Mark these cells by a five-by-five dilation. Retest all their rows for each of eight candidate factors from .004 to 1 and carry the largest unaffected error into each comparison. Recompute both principal curvatures on the changed rows, use the maximum displacement from the underlying input, and retain new contacts from the three largest factors for the next solve.

The initial maximum over both grids was 118.827718 ppm. Twenty steps were accepted. After 5, 10, 15 and 20 steps the maxima were 102.565066, 97.294545, 94.873181 and 93.751894 ppm or less. The following are complete **sampled** retests from the saved coefficients, using radius .29869 for the curvature margin.

| Radial per span | Angles | Time per link | Evaluations | Peak ppm | $10^6(1-.29869\max|\kappa|)$ |
|---:|---:|---:|---:|---:|---:|
| 4 | 240 | 1 | 7079616 | 93.751893 | 1485.996 |
| 5 | 360 | 2 | 26327730 | 93.744054 | 1349.649 |
| 6 | 480 | 3 | 62995608 | 99.985415 | 1512.814 |
| 7 | 600 | 4 | 122297490 | 104.051810 | 1472.815 |

The finest retest peaks at clock zero near $v=.30657143,\ \phi=.76183622$. Its largest sampled displacement from the input is below $.000001208$, the largest sampled initial radius is below $1.493222$, and the axial difference is $.896484760639$. The two independent tests remain over 99 ppm. These figures do not bound the continuum or attain the one ppm goal.

| Output | SHA-256 |
|---|---|
| Archive 16808344788 | bca7eb52b4cd4d239b57dc867c2a535f71e69d3ae2267fef32bab2b9000603ef |
| retained.npz | e8d5ac29fcedc298782e9f1b3e44249ecac2cebe2d53e3e691556086335d7954 |
| summary.json | c597fe0f251bdc4d00eca3db5c47ba96d3418366fe2edff3b7f23ebb763b0bf9 |

## Directional waist test on this reference

The waist is unchanged by the repair of $X$. Test the ordered arcs starting at the positive first axis in the [waist program](https://github.com/Rogerhu12/math-research-public/blob/f312b5db25bbd0bfb09c5a66b2cb847dfb8a7a5a/topics/visible-flex-new-mechanism/scripts/r940_the_change_of_the_waist_support_at_one_fixed_repaired_middle_with_a_true_tube.py) at f312b5db25bbd0bfb09c5a66b2cb847dfb8a7a5a, [run 49394431317, job 152027066128](https://github.com/Rogerhu12/math-research-public/actions/runs/49394431317/job/152027066128). Use 96 angular subcells in each panel, three radii from .29 to .299 and 65 directions. The upper bound on the initial turn was only to be decreased for cells certified to have negative turn at the comparison and with the required sign of $K$. No such cell was detected in the tested sector, even in the exact-motion variant using either sign of nonzero $K$. No lower bound on the displacements was obtained. This outcome cannot be transferred to a different comparison position.

Archive 16810386648 SHA-256 503013330fc5ac892920074f00d447de35222b2c55b7fe91a7d7063a786bd9b8. The wear.json SHA-256 is a83dba4315f796ac9f3fa7a1925b6e23b44dc77748df9a8615cd2f75bdbcaf22.

## Keeping the true repaired comparison and adding two dense clock intervals

Restore the first twenty steps at $148\times78$ resolution and leave the comparison and clock rule fixed. Retain both training grids, add the $7,600,4$ grid on clocks $[0,2]$, and add the $6,480,3$ grid on $[33,42]$. The combined training set has 45,511,788 evaluations. It initially attains 104.05181002 ppm. After eleven accepted steps it attains 92.45353677 ppm. Four successive inner solves returned zero updates, so the run stopped there. The program measured up to 12,651 MiB.

Full half-clock **sampled** retests follow. As before, the other half is related by exchange and time reversal. Positive focal margins in the table refer only to sampled positions.

| Radial per span | Angles | Time per link | Evaluations | Peak ppm | $10^6(1-.29869\max|\kappa|)$ |
|---:|---:|---:|---:|---:|---:|
| 4 | 240 | 1 | 7079616 | 92.449046 | 1489.755 |
| 5 | 360 | 2 | 26327730 | 92.453537 | 1353.398 |
| 6 | 480 | 3 | 62995608 | 93.602798 | 1512.052 |
| 7 | 600 | 4 | 122297490 | 94.369158 | 1472.050 |
| 9 | 720 | 2 | 94648554 | 97.515328 | 553.092 |

The $7,600,4$ retest now peaks at 37.5 near $(v,\phi)=(.060103857,.120427718)$. The previously unused $9,720,2$ retest moves the peak back to clock zero at $(.307111111,.770126532)$, with 97.515329 ppm. Across the five retests the sampled maximum displacement from the input stays below $.000001421$, the sampled initial radius below $1.493222$, and the axial half-chord difference above $.896484760$. These tests leave open both the worst-case price over all arguments and the required further decrease at the same comparison.

Use the [program](https://github.com/Rogerhu12/math-research-public/blob/55e627e54f55a3f197ed50f6dbf286e6409ac900/topics/visible-flex-new-mechanism/scripts/r940_adaptive_angular_and_meridian_retests_on_the_original_middle_with_the_actual_repair.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/55e627e54f55a3f197ed50f6dbf286e6409ac900/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 55e627e54f55a3f197ed50f6dbf286e6409ac900, [run 49395809804, job 152031956093](https://github.com/Rogerhu12/math-research-public/actions/runs/49395809804/job/152031956093). The input file is the twenty-step retained.npz above.

| Output | SHA-256 |
|---|---|
| Archive 16810154421 | 696cee13d9950c059f40fd3a6d0b74945f9abf99509e6ca5862d46e6c9b9d648 |
| retained.npz | 6f77fd3156d9b97a898c4ff1121f2c75d7da45a33b415a7b6417d497d3f07cbc |
| summary.json | e5a572ad3489818290bdd5da157bd798c54cc78b1276324d3fda6a481718da90 |

## A second physical scale and the other spectral sign

Restore the 31-step first scale without changing the physical comparison. Add independent $238\times125$ corrections to the position knots. At each active station include a derivative row for the other signed extreme eigenvalue if its value is above the target minus .6 ppm. When the full eigenvalue gap is smaller than the leading excess plus 1 ppm, include four additional material directions, separated by $\pi/4$. Each row differentiates the actual squared directional length with the sign chosen at that iteration. The earlier invocation at 7685e391466225ba0199d2f8777ab7b87c3da452 had an array name collision and returned no accepted output. The corrected [program](https://github.com/Rogerhu12/math-research-public/blob/96f0b3a14a646c1637472db3ba7e3c6cdf3aeb19/topics/visible-flex-new-mechanism/scripts/r940_a_second_physical_scale_and_both_spectral_signs_for_the_repaired_middle_trajectory.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/96f0b3a14a646c1637472db3ba7e3c6cdf3aeb19/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 96f0b3a14a646c1637472db3ba7e3c6cdf3aeb19 ran in [job 152046562140 of run 49399904558](https://github.com/Rogerhu12/math-research-public/actions/runs/49399904558/job/152046562140).

Train with $5,360,2$ on the whole first half, $7,600,4$ on $[36,38]$, and $9,720,2$ on $[0,1]$. On this collection the error went from 97.515329 to 91.818510 ppm after eleven accepted steps. Four successive zero updates stopped the iteration again. The following **sampled** first-half retests all include the complete clock range at the stated sampling steps.

| Radial per span | Angles | Time per link | Evaluations | Peak ppm | $10^6(1-.29869\max|\kappa|)$ |
|---:|---:|---:|---:|---:|---:|
| 5 | 360 | 2 | 26327730 | 91.800368 | 1357.982 |
| 6 | 480 | 3 | 62995608 | 93.410929 | 1512.119 |
| 7 | 600 | 4 | 122297490 | 93.623006 | 1472.126 |
| 9 | 720 | 2 | 94648554 | 93.537980 | 553.092 |
| 8 | 840 | 2 | 98134608 | 93.789684 | 237.466 |

The newly introduced $8,840,2$ test peaks at time 2 near $(v,\phi)=(.179275,.276759353)$. The displacement measured on the five grids is below $.000001458$ and the initial axis difference is $.89648476031$. This tiny motion correction is still far below the [.0002642 necessary movement for an exact mirror realization](../results/R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md#the-two-old-initial-waists-must-move-by-more-than-0002642-at-this-comparison). The calculation does not enforce a prescribed sign on the moving waist. None of these retests constitutes a whole-domain certificate.

| Output | SHA-256 |
|---|---|
| Archive 16814860246 | 774c7819f6ae6d5854bd6cd33b298b010cd178b2fa5d5a7b31ac428d856e211d |
| retained.npz | 6829f57b4f2c62488ab4d3df5ff1205ad5229e5cb1d138119b84ad75e7b9bf88 |
| summary.json | 5c839d811a015b8c41e66718a3bd5a49858f8437340a47789e06280b74a2cab3 |

## Realizing the convex waist by a horizontal field on the old cap

**Numerical diagnostic.** The [whole negative band](../results/R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md) can follow the old trajectory near the waist. Extending just the horizontal displacement by a fixed radial cutoff produced substantial strain and exceeded the allowed principal curvature in this test.

[Source](https://github.com/Rogerhu12/math-research-public/blob/b8dbd346d9fd62d28e10c4ff2cd46e0e35321186/topics/visible-flex-new-mechanism/scripts/r940_smooth_positive_turns_at_the_real_waist_with_a_full_cartesian_extension_at_the_actual_material_points.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/b8dbd346d9fd62d28e10c4ff2cd46e0e35321186/.github/workflows/angular-projection-at-seventeen-spheres.yml) at b8dbd346d9fd62d28e10c4ff2cd46e0e35321186, [run 49405549737, job 152066626041](https://github.com/Rogerhu12/math-research-public/actions/runs/49405549737/job/152066626041). Archive 16816160180 has SHA-256 92ebff5e7dd8dd062ea225ff3a3dcef4caf56a3d28afd8fed763d927f3538aec. The extent.json SHA-256 is ec11b5c20f14c086567641e5b23535665016b85391283be1ba69731fbf3d44fd.

Use the original forty-span input and the physical $H_1$ comparison. Starting from the free-axis panel rates of archive 16813149469, convolve the even extension by the uniform interval with half-width $.0015,.006,.024$ or $.054$ in waist arclength. At time zero mix with the initial explicit turn of the [new closed caps](../results/R940-explicit-closed-caps-and-both-flat-poles-in-a-large-three-mirror-motion.md) to recover the original difference of axis half-chords. Evaluate the position by eight-point Gauss quadrature on each third-panel, using cubic Hermite speed integration from the actual comparison for the arclengths. The horizontal difference $D(\phi)$ is extended by
$$
             Y=X+(1-10r^3+15r^4-6r^5)D,\qquad r=\min(1,v/w)
$$
with $w=.03125,.075,.15,.26$. Evaluate all first and second partials including the mixed term. Check 720 angular intervals and four radial subdivisions on the part of the old input containing the change. The remaining surface is unaltered. Ten clocks and sixteen spatial choices gave 160 tests. This is a finite collection of individual replacements. It does not use the limiting smoothing and adjustment of the whole-clock proof.

At the first pose the smallest observed peak was 5843.00398 ppm at half-width $.0015$, $w=.03125$, with the curvature product $.29866\max|\kappa_i|$ about 1.18329. Even the smallest curvature product of the sixteen was 1.021868. In the first case the largest mixed entry in the normalized metric difference was about 5142 ppm. Its new waist had sampled rate range $.007209$ to $3.333113$ and sampled minimum of $k-.29866|K_*|$ about $.001363$. Its largest positional change was only $.000934$ in the test, illustrating why a position allowance alone cannot validate the lift.

The minimum of the largest sampled curvature products was above one also at clocks 1, 9, 22, 35 and 43. The smallest observed strain at clock 51 was 86.43 ppm, with tested curvature product below .998. This concerns the sampled old-cap extension alone and does not impose the signed rate condition in obtaining this minimum. The key `feasible` in the output filters by the signed rates at the waist only. The test leaves open a coupled change of the cap and waist.

## Joint physical changes with the turning bound at every angular station

**Numerical test and a failed independent retest.** The [first pose solver](https://github.com/Rogerhu12/math-research-public/blob/9861919eac83b5bfe2c0386fde9ed8dc55011606/topics/visible-flex-new-mechanism/scripts/r940_a_positive_turning_waist_and_the_old_cap_in_a_single_true_three_component_solve.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/9861919eac83b5bfe2c0386fde9ed8dc55011606/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 9861919eac83b5bfe2c0386fde9ed8dc55011606, [run 49406732815, job 152070793924](https://github.com/Rogerhu12/math-research-public/actions/runs/49406732815/job/152070793924), start from the forty-span first pose and use the exact same physical $H_1$ as before. Open the three components of a $C^2$ position increment on $v<.43$, with cubic splines on 40 nonuniform meridional and 88 angular intervals. Preserve the three mirror parities and the initial difference of axis half-chords, allowing the same shift of both. The waist remains horizontal.

Besides all three components of the normalized metric difference, include the inequalities $k\ge .2992|K_*|+.000035$ at all the waist sites, and both principal curvature tests everywhere in the changed region with $R=.29866$. The normal derivative in the curvature linearization is accounted for by subtracting the tangential projection of the original acceleration in the corresponding direction. Use the frozen two principal directions for each step, and measure the actual changed principal curvatures in backtracking. During the solve the inequalities may be violated. The metric and curvature tests are evaluated on the entire changed spatial domain of this pose at the specified grids.

The original 42175-station training grid at 240 angular intervals with two radial subdivisions started with minimum signed waist slack $-.3118770094$ and maximum error 118.304253 ppm. After the accepted steps these were $-.0043299153$ and 96.023227 ppm. The training maximum curvature product was .999549. On a new 720 by 6 grid the actual minimum waist slack was still $-.01680065$, with a small negative waist rate and maximum curvature product **1.00111448**. The actual metric peak was 239.94902 ppm at $(v,\phi)=(.37208667,.17016960)$. The two axes both moved by approximately $.0000921774$, keeping their half-chord difference $.896484760639$. Maximum position change was $.0006923681$. Thus a physical update larger than the necessary waist displacement does not suffice here. The reserve and interior sampling require further changes. In the output only the first meridian block of the independent retest has a true waist. The third and eighth entries of later block diagnostics are inapplicable to the signed waist test and do not enter the metric, curvature or position checks.

Archive 16813734455 has SHA-256 acf8f275245846b928d208b4cb692b5470d2bb24176eba3eeeaf6bdc647fcce9. The waist-lift.npz SHA-256 is 4265887abb68188d0f58fadd2a5bee076f71e26608e159ca16bc87551068f48f.

## More collocation sites and a larger signed reserve

**Numerical test.** Starting from that last archive, the [denser first pose solve](https://github.com/Rogerhu12/math-research-public/blob/fb58c2a021e80214db45b74bf22d6018c72b19a5/topics/visible-flex-new-mechanism/scripts/r940_revisit_the_entire_changed_waist_and_both_signed_curvatures_at_the_old_and_half_angular_intervals.py) at fb58c2a021e80214db45b74bf22d6018c72b19a5, [workflow](https://github.com/Rogerhu12/math-research-public/blob/fb58c2a021e80214db45b74bf22d6018c72b19a5/.github/workflows/angular-projection-at-seventeen-spheres.yml), [run 49413253595, job 152093963965](https://github.com/Rogerhu12/math-research-public/actions/runs/49413253595/job/152093963965), increases the grid to $480$ angular intervals with four radial subdivisions and a total of 168350 material points. Keep $H_1$, the same 10950 coefficient slots and $R=.29866$. Increase the requested signed reserve above $.2992|K_*|$ to $.0035$ and the curvature product target to the stricter $.99895$.

The input field from the preceding grid now gives peak 241.16385 ppm and curvature product 1.00082148. After 24 accepted steps the training peak is 95.64706 ppm and the curvature product .99895457. The minimum signed excess above $.2992|K_*|$ on this grid is $.0035-.000111992>.003388$. Both half-chords increase by $.000117304886$ with difference $.896484760639$ retained.

On a fresh grid of 960 angular intervals and seven radial subdivisions the peak is **101.47481 ppm** at $(v,\phi)=(.2699,.62340979)$. The waist curvature is positive throughout the sampled waist with minimum $.00342206$, but its minimum excess above $.2992|K_*|$ is still negative, $-.01074694$ at angle $1.55279762$. The largest curvature product is **1.01667454** at $(.00911429,.57595865)$. The independent grid maximum position change is $.00087239$. In particular this field cannot inherit the tube of any earlier motion. The next spatial grid should include the knots of the position increment as well as the knots of the original object.

Archive 16818899385 has SHA-256 ae962526543a0e142303307a68b5e68e178de77123f4e47a4b5f04e7ffe540ea. The waist-lift.npz SHA-256 is ca2ccdc47e5795882551dc7803c5b812c150a2bb54a249c3c4f431761e9c9972.

## Including every correction knot removes the sampled signed deficit

**Numerical test, curvature still fails.** The [two-grid solver](https://github.com/Rogerhu12/math-research-public/blob/6d1947ec113bffba417068686b0f796e2add0d2b/topics/visible-flex-new-mechanism/scripts/r940_both_the_original_meridians_and_the_new_turning_knots_in_one_physical_pose.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/6d1947ec113bffba417068686b0f796e2add0d2b/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 6d1947ec113bffba417068686b0f796e2add0d2b, [run 49416127607 job 152104022820](https://github.com/Rogerhu12/math-research-public/actions/runs/49416127607/job/152104022820), use both 480 and 176 angular intervals and the union of the original fourfold radial subdivisions with the actual 40 intervals of the correction subdivided twice. The previous invocation e49b05b41c968b07a0665b0bf9ea3ddfb5f6031d stopped on a collision of local names before computing any update.

On this union of 282282 rows, the preceding saved input actually attains curvature product $1.03610$ at $(.00645755,.53549875)$. To measure the signed margin always subtract $.2992|K_*|$ from the actual waist rate. Before updating, the minimum margin on this grid is $-.01360186$. Set the target margin to $.0025$, the curvature product target to $.999$, the weights for the respective residuals to $.075,.24$, and retain $R=.29866$ and the exact same $H_1$. Ten accepted steps give 95.57556 ppm, curvature product $.99900002$ and signed margin $.00249976$ on this training grid. The two axis intercepts both increase by $.000133146825$ and their difference is $.896484760639$.

| New grid | Peak ppm | Curvature product | Minimum waist rate | Minimum signed margin |
|---|---:|---:|---:|---:|
| 1440 angles, 11 subdivisions of each old span | 105.20280 | .99925799 | .01250120 | .00244576 |
| 704 angles, 2 old and 5 new subdivisions | 104.84286 | **1.00029123** | .01592112 | .00249634 |

The retests cover the region of the correction. Its measured maximum displacement is $.00088649$. The curvature excess is at $v=.004122976699875147$, $\phi=.584586132983328$, precisely on the second meridional knot of the increment and inside one angular interval. The positive margins only apply at the indicated stations. The implied meridional curvature magnitude from the desired product fits the curvature limit there, but the actual Gaussian curvature product has not been fitted by this experiment.

Archive 16822415649 has SHA-256 3fa61ab26fcd6e178d0bf26e1e6a7fdd4004c3a03f04baafc5dffe5948ff019a. The waist-lift.npz SHA-256 is ca62a1bc78613637391f410e2fb1e051243b446d3e39d53ac745c293f6d4a197.

## Changing both physical principal curvatures to fit the waist of the repaired middle

**Numerical, with separate geometry and metric tests.** At the same $H_1$ use the [two-layer source](https://github.com/Rogerhu12/math-research-public/blob/2b7caee7ad5e2286a122941d1c1acf184669a9c2/topics/visible-flex-new-mechanism/scripts/r940_the_signed_waist_and_the_product_of_the_two_real_curvatures_against_the_fixed_middle.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/2b7caee7ad5e2286a122941d1c1acf184669a9c2/.github/workflows/angular-projection-at-seventeen-spheres.yml), [run 49421075660 job 152121337365](https://github.com/Rogerhu12/math-research-public/actions/runs/49421075660/job/152121337365). Start with archive 16822415649 above. On the new 322112-row grid even the initial curvature product $R\max|\kappa_i|$ reaches $1.00088302$ at $(.00412298,.58413988)$. On 542 of the 2018 waist rows the old transverse curvature has the wrong sign. Its Gaussian curvature ranges from $-4.041$ to $+10.188$ against a wholly negative waist. Thus a positive parallel rate with the necessary lower bound alone had left a large second-derivative discrepancy.

The added field has 16 radial and 264 angular intervals and vanishes with its first two derivatives beyond $v=.036$. At the waist write $a,b$ for the signed meridian and parallel curvatures with normal along $Y_v\times Y_\phi$, so $b>0$ is the desired turn. The mixed metric and mixed normal curvature vanish there by reflection. Besides the previous spectral and two-sided principal-curvature rows, include both signs of
$$
   .00085\,(ab-K_*)/\max(.035,\sqrt{|K_*|})
$$
with the full differential $a\,db+b\,da$ of the product. Each derivative includes the normal variation and change of the directional first form. Use angular counts 960 and 1056 and include the new and old correction knots. The endpoint half-chord difference is constrained at every step. Nine steps accepted by the combined merit rule give 91.84770 ppm and $R\max|\kappa_i|=.99887971$ in this training region. Intermediate iterates can violate the curvature bound.

| New sample | Metric peak in ppm | $R\max\lvert\kappa_i\rvert$ | Minimum $b-.2992\lvert K_*\rvert$ | Maximum $\lvert ab-K_*\rvert$ |
|---|---:|---:|---:|---:|
| 1440 angular, 11 radial subdivisions through the old support | 105.20280 | .99925799 | .00138998 | .00758865 |
| 1320 angular, 5 radial subdivisions plus 6 subdivisions of the new field within $.036$ | 93.71815 | .99891742 | .00138919 | .00817885 |

On both tests the actual waist curvature product is negative, between $-.62003$ and $-.0003787$. The parallel curvature is in $(.00248,3.343)$ and the meridian curvature in $(-3.291,0)$. The displacement from the original first pose is at most $.00081012$ at these stations. Both intercepts rise by $.000123821971$ and their difference remains $.896484760639$. The unchanged outer station $(.28597273,.73194746)$ still costs 105.20280 ppm. The proof of the earlier whole-motion radius does not extend automatically to this changed first pose. No whole-sheet or time-continuous conclusion follows from these grids.

Archive 16824952945 has SHA-256 fec16061ac847a3fcf96ec17611905a3614a64929e497ffd75f9268606f3b9ee. The new layer in waist-lift.npz has SHA-256 ffe28f65210759ea2f46dfe2d12bb4ca7705408b8b5946d4f93ba14ab5d4514d. Both this layer and the preceding archive are required.

## Normalizing the actual moved waist by its arclength

**Numerical, with an exact formula for the intended registration.** Use the last two physical layers together, at clock zero only. The [chart program](https://github.com/Rogerhu12/math-research-public/blob/36453ba66a6a0f61f4def1fe113c181a5ef2bca0/topics/visible-flex-new-mechanism/scripts/r940_a_true_arclength_waist_on_both_physical_caps_with_a_radial_material_interpolation.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/36453ba66a6a0f61f4def1fe113c181a5ef2bca0/.github/workflows/angular-projection-at-seventeen-spheres.yml) are from [run 49422593953 job 152126595445](https://github.com/Rogerhu12/math-research-public/actions/runs/49422593953/job/152126595445). Write $U$ for this first position, $Z$ for the repaired physical middle and $s_U,s_Z$ for their increasing waist arclengths, measured from the same axis. Put
$$
 \lambda=\frac{s_Z(\pi/2)}{s_U(\pi/2)},\quad
 \tau=s_Z^{-1}\circ(\lambda s_U),\qquad
 T(v,\phi)=(v,\phi+\chi(v)(\tau(\phi)-\phi)).
$$
Here $\chi$ is a cubic spline with $\chi(0)=1$, $\chi'(0)=0$ and zero two-jet from $.938$ onward. It is selected by the linearized angular registration solve below, with coefficients between $-.25$ and $1.25$. For $\sup|\tau'-1|<.8$ this is a diffeomorphism. The exact arclength map is $C^2$ and extends by the two endpoint reflections since the speeds are $C^1$ and even there. Thus $\lambda U\circ T^{-1}$ has exactly the prescribed parallel speed on the waist. The transverse speed has not yet been normalized.

Compare $\lambda^2 G_U$ with $T^*H_1$. For $\chi$ and $\chi'$ the first variations follow by differentiating the actual map in those two variables. Sample the two signed spectral inequalities at the current extremal direction of each radial row, adding the corresponding linear inequality and minimizing its common ceiling. The first solve has 147186 stations and stops after five passes with the linear value between 202.72067 and 202.72069 ppm. Reprice in the original nonlinear formulas using the exact Cartesian spline and trigonometric bases of $Z$ at the shifted arguments, including the two physical patches. The derivative chain rule includes both $1+\chi(\tau'-1)$ and the term $\chi'(\tau-\phi)$ in the transverse column. All six reference entries at the unshifted labels agree with the separated evaluation in the test. The arclength integrals are numerical by cumulative Simpson quadrature, using a cubic Hermite representation of their inverse with 2640 and then 10560 intervals. The saved cubic data represents an approximation to the indicated exact map. Its sampled first derivatives do not certify global regularity or quadrature error.

The 10560 test gives quadrant lengths $1.53438210543233$ and $1.53439811230963$, $\lambda=1.000010432132412$, maximum angular change $.000013098928$, maximum derivative change $.0000559806$, and maximum difference from the first map at corresponding angle labels below $5\cdot10^{-11}$. The rescaled half-chord difference is $.896494112887$ and the minimum signed margin against $.2992|K_*(\tau)|$ is $.001378017$. The maximum relative transverse *speed* correction still needed is about $55.895$ ppm.

| Angular intervals, radial subdivisions | Original ppm | Scale only ppm | Scale and chart ppm | Twice largest rescaled radius | Rescaled focal product at $.29866$ |
|---|---:|---:|---:|---:|---:|
| 480, 3 | 100.491 | 116.607 | 202.738 | 2.98646083 | .99903731 |
| 704, 2 plus first-layer knots | 101.653 | 122.519 | 206.867 | 2.98645246 | .99915493 |
| 960, 5 plus first-layer knots | 105.026 | 125.892 | 210.850 | 2.98644555 | .99916057 |

The waist angular entries of the metric agree to within $1.2\cdot10^{-9}$ ppm at these test stations. The worst cost on the last retest occurs at $(.0008,.43360524)$, inside the innermost region. Matching the speed after the physical solve can nearly double the sampled cost. A common spatial scaling multiplies actual reach and diameter by the same factor. If also used on the exchanged last pose it multiplies the half-chord difference by that factor too. The two ratios printed by the program divide respectively the initial gap and the nominal pre-scaling test radius by twice the sampled pre-scaling position radius. Neither is a global bound. This experiment only concerns the new initial pose.

Archive 16822904841 SHA-256 91912c0468d291b7bc1fd9a07b2ace0ad467839ca3e62b10df476b6ba3c647c9. The waist-chart.npz SHA-256 is ca36e81d72eb9386486ea76ead6fefc332bf432b967817147a7c8a20e68ba245.
