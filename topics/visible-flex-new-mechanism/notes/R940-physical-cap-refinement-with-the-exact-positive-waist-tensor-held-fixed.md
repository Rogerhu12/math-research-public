# Physical cap refinement with the exact positive waist tensor held fixed

## First fit excluding all waist first derivatives

Use the [actual positive waist and common transverse speed](../results/R940-a-common-positive-turn-and-the-actual-transverse-speed-in-the-eleven-change-position-fields.md) at $d=.14$ for the full input at every clock, with comparison given by the actual position at 71 after this change. On each grid recalculate this same geometric reference by the same quadrature and differentiation formulas. The angle input, comparison prescription, locations of the marked labels and waist coordinates do not change between grids.

[Source](https://github.com/Rogerhu12/math-research-public/blob/f0d2111bba15ac33d3d2795126117d598a70b09e/topics/visible-flex-new-mechanism/scripts/r940_a_static_solve_on_the_complete_caps_preserving_the_positive_arc_and_its_true_transverse_derivative.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/f0d2111bba15ac33d3d2795126117d598a70b09e/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49397574649](https://github.com/Rogerhu12/math-research-public/actions/runs/49397574649), job 152038270702. Archive 16811476890 SHA-256 e99e3ec462e678bf2e62db4fbd88469de53fea98e7073b8cd27b137eab669b0b. The waist-fixed-cap-updates.npz SHA-256 is 291a360c316e00d8e72038b1911d2f70f557cd7133a1ad484f81501e7f87db74, control digest 873025d03fd6bc157fa13cc218df80c209ca6f4ae9344aa0d7f6ffb7016b3021.

The additive position field consists of the earlier tensor-product Cartesian cubic space with all 102 original radial spans, 120 angular spans and the polar coefficients. Of 36343 columns, freeze 601 which contribute to the value or either first derivative on the waist. All others vanish there through first order. For these spline traces this follows already by evaluation at the 480 angular intervals, since every cubic has at least four distinct evaluation sites per span. For every measured pose the actual maximum change in the three jets at the waist on the finer independent grid was numerically zero. The joint tensor relative discrepancy there remained below $8\cdot10^{-10}$ ppm.

Keep the affine lower and quadratic upper metric tests, and apply the [whole-direction covariant curvature separation](../results/R940-frozen-tangent-projections-of-all-chords-and-independent-static-solves-for-the-whole-induced-metric-motion.md) from the pre-step surface. At each of six selected clocks fit a separate physical increment for 16 iterations with a target of 80 ppm. The reported errors measure the actual nonlinear Gram tensor after the increment. The focal ratio in the last column uses the original position reader, which is separate from the covariant constraint.

| time | before, 1200 by 8 | fit, 960 by 6 | fit, 1200 by 8 | focal ratio on finer grid |
|---:|---:|---:|---:|---:|
| 0 | 210.48240 | 111.56146 | 111.85318 | 0.9991331 |
| 29 | 269.70080 | 118.34633 | 118.32154 | 0.9967960 |
| 35 | 293.52953 | 120.82268 | 120.85629 | 0.9970550 |
| 39 | 279.65606 | 122.17502 | 122.03279 | 0.9978089 |
| 55 | 241.75338 | 80.00946 | 82.23055 | 0.9971668 |
| 57 | 110.65968 | 80.00041 | 80.18315 | 0.9893862 |

All errors are in ppm. The first sampled radius on the finer grid was 1.49321993 and the marked gain .89645533611. The maximum estimated position deviation from the earlier tube guide over the tested six clocks was below .00013101. These six fits alone have no continuous-time assertion. All peak values are mesh diagnostics. The whole-sphere one ppm target remains open.
## Updating the six caps and the common physical center together

[Source](https://github.com/Rogerhu12/math-research-public/blob/1726e79ade5c7cb0098faeaf5c85e4bfebc45ccf/topics/visible-flex-new-mechanism/scripts/r940_a_separate_position_projection_on_six_caps_and_one_adjustable_symmetric_realized_middle.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/1726e79ade5c7cb0098faeaf5c85e4bfebc45ccf/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49399637313](https://github.com/Rogerhu12/math-research-public/actions/runs/49399637313), job 152045608203. Archive 16811169757 SHA-256 ca2a2c628f984f88bc04caacf3bb6b3ed1714b8d55a717bbdbf4bc83509c6c84. The joint-caps.npz SHA-256 is affad36f8a336b5dc9854a09eabcfbcc4b2bdac3d31c5fc6660d920765f0b2ae, control digest 9cacde20704050af847f6e90645f915dc656fb296ded10c3454888fe18ce1c2e.

The six physical fields above at clocks $0,29,35,39,55,57$ were taken with their **first** correction as input. For the seventh field use the former fixed realization at $71$. Use 120 angular spans and all 102 radial spans, with 36,343 input coefficients and 601 fixed so that the perturbation and its entire first jet vanish on the waist. Impose horizontal interchange symmetry on the seventh update. All seven positions are now variables. Once they have been changed the comparison is the actual first form of the new seventh field.

For one direction whitened in the initial central Gram write $u,v$ for its images on a pose and on the central pose, and $x,y$ for the differential increments there. Select pressures from the two convex upper bounds
$$
    |u+x|^2-|v|^2-2v\cdot y,\qquad
    |v+y|^2-|u|^2-2u\cdot x .
$$
They exceed the two signed differences by $|y|^2$ and $|x|^2$. Generate new rows at large eigenvalues of these two tests. Split each accumulated affine row into a pose part and a central part. For the proximal step on the maximum of the pairwise sums the two copies are reduced equally by half of each excess over one common threshold. This follows by minimizing the squared change with a prescribed sum, then minimizing over the threshold. All seven regularized least-squares projections are separate sparse solves. Retain the physical focal and position rows and finally recheck with the actual changed comparison, recomputed from the **same coefficients** at each resolution.

After 21 rounds on 720 angular intervals and six radial subdivisions per span the sampled maximum was 71.6961 ppm. On the independent grids the recomputed peaks were as follows.

|Angular intervals|Radial subdivisions|Input peak ppm|Output peak ppm|Output focus|
|---:|---:|---:|---:|---:|
|960|8|122.033|77.197|.999173|
|1200|10|122.560|78.965|.999118|

At the latter resolution the largest error was at clock 35 near $(v,\phi)=(.26888,.59821)$. The largest sampled displacement from the old reference was .0002010, the first radius was 1.49322146 and the axis gain was .896455336. These are numerical samples of seven physical positions. The comparison has moved since the fixed-center solve. This step carries no conclusion about convergence at one fixed metric or about the missing clock intervals.
## Freezing the seventh position after the joint solve

[Source](https://github.com/Rogerhu12/math-research-public/blob/dc665af4fe07331d07dc51fbe9731f57dab6b5e0/topics/visible-flex-new-mechanism/scripts/r940_freeze_the_symmetric_joint_solution_and_refine_all_six_positive_turn_position_fields.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/dc665af4fe07331d07dc51fbe9731f57dab6b5e0/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49402578639](https://github.com/Rogerhu12/math-research-public/actions/runs/49402578639), job 152056097523. Archive 16813244156 SHA-256 6f650127b282459b2f764e754ea000c3df4a789ac364b5e313b9323db8567eaa. The waist-fixed-cap-updates.npz SHA-256 is 2731a390b5838307f8d7e3e977607671cdfb3c3e3e6b84d73c93d07f1e1b652c, control digest bc86653deab997371fb964732c142178ce33122f57e0714c737c347d63782f48.

Use the complete central position $Z_{71}$ with the seventh row of joint-caps.npz added. Its first form is now the fixed metric for all six other solves and both spatial grids. This means a pointwise definition from the very same spatial basis coefficients, including the polar additions. The normalized arclength in the underlying waist formula is evaluated by quadrature on each mesh. No target tensor is reoptimized in passing from one mesh to the next.

Start from rows one through six of the joint calculation. Keep the 601 constrained coefficients of the added level zero and change only the other coefficients of the 120-span space. Minimize the upper quadratic and lower affine Gram tests against the frozen tensor, with the physical constraints as in the previous step. There are up to 19 pressure rounds, with 65 ppm as the working goal on $960\times 8$.

| First-half clock | Fit ppm | Independent $1440\times10$ before | Independent $1440\times10$ after | Focus after |
|---:|---:|---:|---:|---:|
|0|69.147|75.971|73.373|.998853|
|29|65.065|77.195|70.445|.998907|
|35|65.080|78.954|70.009|.998689|
|39|65.055|75.869|68.522|.998529|
|55|65.000|72.035|66.095|.997735|
|57|65.000|71.080|65.720|.989392|

The first four peaks on the independent grid all lie on the row $v=.28554$, with angular coordinates about $.729766,.571595,.569414,.560687$, respectively. The remaining two peak at $v=.0328,.18757$. The first radius is 1.49322172 and the axial gap .896455336. The largest observed displacement from the earlier reference has risen to .000237137. The maximum sampled waist error is below $8\cdot10^{-10}$ ppm. The full target indeed stayed fixed in this step. The spectral prices are still estimates on finite grids and at selected clocks.
## Second level with the original positive turn center

[Source](https://github.com/Rogerhu12/math-research-public/blob/eee62c1044d8c52c2eaa80182a62d917ef50d270/topics/visible-flex-new-mechanism/scripts/r940_a_second_level_of_displacements_with_the_same_exact_positive_waist_and_fixed_realized_tensor.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/eee62c1044d8c52c2eaa80182a62d917ef50d270/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49398680093](https://github.com/Rogerhu12/math-research-public/actions/runs/49398680093), job 152042149022. Archive 16815438358 SHA-256 749eba3fec25488e52ed749662f2f9f0ff93cb9d5f1ba37e9a2602189ebd9845. The waist-fixed-cap-updates.npz SHA-256 is 10946ae66fb2077025496d403245da647c58c2b4e4a46689bb7ee6d12f9df878, control digest 18c4a4322b09c702f56ce4ab3d400850655dcfbb5bf65853b283adf2b3b9554e.

This comparison is the **original** $Z_{71}$ with cutoff width .14, without the jointly optimized correction above. Keep the first six 120-span position fields as input. Add a cubic tensor product space with 240 angular spans, all existing radial knots and midpoints of the first 28 meridian intervals. This gives 92,771 coefficients with 1,201 frozen by the complete waist first jet. Use 33 pressure rounds on $1200\times 8$, the full-circle focal constraint, and the same fixed target in the finer evaluation. Only the physical positions change in each solve.

| First-half clock | Fitting peak ppm | Independent $1440\times9$ input | Independent $1440\times9$ after | Focus after |
|---:|---:|---:|---:|---:|
|0|82.913|111.844|87.689|.999745|
|29|79.674|118.545|79.739|.997985|
|35|72.728|121.065|73.711|.998231|
|39|74.031|122.217|74.752|.998096|
|55|68.000|81.114|68.493|.996249|
|57|68.000|80.150|68.151|.989383|

The initial, 35 and 39 poses each have a largest sampled error on the radial row $v=.2850111111$. This is inside the same meridian span $[.2665,.2903]$ as the repeated row in the calculation with the other central position. The other three peaks lie at $v\le.035$. The new level has made genuine progress at one unchanged input for these static poses, but it gives no full-time comparison. The independent initial-position error exceeds the fitting result by more than 4.7 ppm.
## First continuous motion with the seventh position frozen

[Source](https://github.com/Rogerhu12/math-research-public/blob/b4feb8d2ec3ff2e765aa15947df74873a75766c1/topics/visible-flex-new-mechanism/scripts/r940_the_complete_positive_waist_motion_at_a_fixed_adjusted_middle_and_seventy_one_cap_intervals.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/b4feb8d2ec3ff2e765aa15947df74873a75766c1/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49403532371](https://github.com/Rogerhu12/math-research-public/actions/runs/49403532371), job 152059511482. Archive 16815603495 SHA-256 54be017d84057a4095029e6be51dbbb7a7cf0a43f553639b8ccddc95232cafbc. The synchronized-whole.npz SHA-256 is 4646cd64fa35fa45a46069a24533c4a1681de0ce0239e796036a381ec4a640d1, control digest b9c4c3312ecafac20ea9339dc122fb8b898f37026e78985478f149099e4d803f.

Keep the true seventh position as above. The six fields with 120 angular spans immediately after the **joint** solve are used for initialization, adding its rows to the corresponding first-level fields. Keep the positive turn controls and the .14 physical waist lift throughout the clock. The extra physical position field in the 36,343-coefficient space is now linear in time between the 72 integer clocks of the first half, with the last row fixed to the actual central one. Extend by horizontal exchange and reversal. Every added position vanishes through the first jet at the entire waist.

At an intermediate integer clock start with the better of zero and linear interpolation between the nearest available initializers in the same space. On $480\times4$ at integer clocks 58 poses received correction solves. The maximum sampled error there fell from 283.730 to 139.698 ppm, with peak focus .999173. Direct reconstruction between these clocks shows a violation.

| Angular | Radial | Divisions per link | Maximum ppm | Clock | Maximum focus | Clock |
|---:|---:|---:|---:|---:|---:|---:|
|720|5|4|141.573|30|1.019252|55.25|
|960|7|8|141.375|30|1.017862|55.25|

On the latter mesh the strain maximum is near $(v,\phi)=(.036857,\pi/4)$. The maximum change from the old reference in the sampled interval is .0002010. The waist comparison stays below $9\cdot10^{-10}$ ppm on these grids. Even though the larger spectral errors occur near integer clocks, the excessive intermediate curvature at 55.25 disqualifies this trial. Both values are sampled. The original certified eleven-region input is unchanged.

## A finer six-pose solve at the same frozen seventh position

[Source](https://github.com/Rogerhu12/math-research-public/blob/6ca548890c0a6d6e4db1a909c594a490f827c49a/topics/visible-flex-new-mechanism/scripts/r940_resolve_the_shared_meridian_peak_in_the_same_six_realized_spheres_at_the_frozen_middle.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/6ca548890c0a6d6e4db1a909c594a490f827c49a/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49405031847](https://github.com/Rogerhu12/math-research-public/actions/runs/49405031847), job 152064797714. Archive 16817102489 SHA-256 e3e270fd7d9afeb29058e52116d4a7b653e11829cfb39d6778edbb4239a4e450. The waist-fixed-cap-updates.npz SHA-256 is 83446a8daa9b38617b6718e6b69c4a882935d60b773068a26586cabb7f952eac, control digest cf971027807b80e8a63d7ee1e847bf64a559b3e18e20c852a935c09217b3217b.

**Numerical observations.** Keep the true metric of the seventh position from the joint solve unchanged. Start at the previous six 120-span corrections. Add a second field with 240 angular spans and 137 radial spans. In the original radial intervals 59 through 83 inclusive, bisect each interval except 74 through 78, which are divided into quarters. Of 97,818 coefficients, 1,201 are held zero for the waist position and differential. Fit at $1200\times10$ for up to 22 rounds with goal 58 ppm. The comparison for every mesh is computed from the same spatial coefficients as before, subject to the previously described arclength quadrature.

| Clock | Fit ppm | $1440\times11$ before | $1440\times11$ after | Focus after | Peak $v$ |
|---:|---:|---:|---:|---:|---:|
|0|70.997|72.610|70.904|.999487|.239818|
|29|66.369|70.879|66.419|.998666|.016845|
|35|65.904|69.885|66.045|.998866|.296636|
|39|59.948|68.501|61.121|.998518|.232182|
|55|58.000|66.101|59.720|.997308|.032091|
|57|58.000|65.733|59.134|.990252|.296636|

The four peaks at $v=.28554$ seen on the preceding grid are no longer the leading locations on this grid. At the first clock the radius is 1.49322233 and the axial gap .896455336. Over the six poses the largest sampled shift from the previous reference is .000325829 and the maximum waist price below $8\cdot10^{-10}$ ppm. The repeated comparison on $1440\times11$ shows the improvement without attributing changes of the sampling mesh to the optimizer. The finest fixed-target samples still exceed one ppm. This experiment alone does not supply estimates between the six clocks.

## Independent corrections at every quarter clock

[Source](https://github.com/Rogerhu12/math-research-public/blob/b1f8eb114e678fa1f8ee16a7de9c357717ab390d/topics/visible-flex-new-mechanism/scripts/r940_the_whole_positive_turn_motion_at_the_unchanged_center_with_independent_quarter_cap_corrections.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/b1f8eb114e678fa1f8ee16a7de9c357717ab390d/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49405658405](https://github.com/Rogerhu12/math-research-public/actions/runs/49405658405), job 152067011173. Archive 16817319920 SHA-256 3f36a4c86a0a2ac8f241cd99d459776a51d03025acb01c299f9062a004ff9cab. The synchronized-whole.npz SHA-256 is 0a825c713ec9f398a2d7245bee5086e41a8c31319ba14030522b09b6f96ed047, control digest 5c8a67cbc0d00a7bb9d648d08296a1a735c270f6af9d97397d0f93e4be8633f2.

**Numerical observations.** Keep the same seventh position and the same waist extension. Initialize 285 rows of 36,343 coefficients by linear interpolation of the 72 saved rows. Allow all except the central row to vary, leaving the 601 waist coefficients unchanged in each. On $720\times6$, trigger a solve above 96 ppm in the combined objective or .99892 in scaled focus. A total of 119 rows were changed. On this mesh the maximum Gram error dropped from 140.934 to 96.045 ppm and the maximum focal ratio from 1.019193 to .998668.

For the interval computation, interpolate the new corrections linearly between quarter clocks. Evaluate the original quartic and the positive turning input at the true intervening times.

| Angular | Radial | Divisions per link | Peak ppm | Clock | Largest scaled focus | Clock |
|---:|---:|---:|---:|---:|---:|---:|
|960|7|8|113.974|55.125|1.001008|55.25|
|1200|8|12|111.289|55.1667|1.001211|32.25|

On the first mesh the old 55.25 focus of 1.017862 has decreased substantially, but both new meshes still detect excessive focus. The largest sampled error at the integer clocks on the finer mesh is 100.166 ppm at clock 25. Both meshes give axial gap .896455336, maximum shift below .000201 and maximum waist discrepancy below $9\cdot10^{-10}$ ppm. The highest inter-quarter error on the first grid is at $v=.023857$, $\phi=.626682$. The narrow near-waist peaks are particularly sensitive to the angular mesh. This trial does not give a whole-clock curvature or metric bound.

## The transverse curvature required by the frozen comparison

[Source](https://github.com/Rogerhu12/math-research-public/blob/72d311a95c2c72ca1c7e201e71cf4fdb870057ff/topics/visible-flex-new-mechanism/scripts/r940_a_turning_floor_from_the_actual_gauss_curvature_of_the_frozen_seventh_sphere.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/72d311a95c2c72ca1c7e201e71cf4fdb870057ff/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49415546270](https://github.com/Rogerhu12/math-research-public/actions/runs/49415546270), job 152102003469. Archive 16821165369 SHA-256 ff30688725ccda495a0ece40926a66cf7425d881e3ce9d4806c9e4c9089c7c1e. The turning-budget.npz SHA-256 is 0da80797ac64167dee245ebb05c266012462858a93565ed43a11c592fbc8aa9c, control digest 5b37f5fd7dfa13c7a9e1bda6c4c0526d5ddb37abcbcfcc4dd33973173a5c8d8b.

**Numerical compatibility test.** For an exact immersion with this fixed comparison and a held mirror waist, the positive longitudinal curvature $k_t$ and the transverse curvature $q_t$ must satisfy $k_tq_t=K_H$. Thus the reach radius $R=.29866$ requires $k_t\ge R|K_H|$. This test applies to exact realizations with the specified waist. A small finite Gram error does not itself imply close Gaussian curvatures.

Evaluate $K_H$ using the actual seventh pose with the fixed joint addition, at $1920,4800,9600$ angular divisions. With the outward normal the waist curvature at the seventh pose is negative. Here $k_t$ denotes its turning magnitude. On the finest of these grids the Gaussian range is $[-.62065207,-.00035421]$, each horizontal axial value is about $-.09928951$ and the integral of $R|K_H|$ in arclength is about .10702682. The central turning magnitude exceeds its required floor by at least .00266158 on that mesh.

On **each** of the three meshes 275 of the original 285 discrete turning profiles violate this test at some station. At time 34.75 and station $s=.72882728957$ the floor exceeds the actual turn .005 by about .16940548. The largest deficit at time zero is .06850113. These are samples on the current fixed metric. This detects an issue with freezing the earlier profiles during continued refinement, independently of the extra between-clock estimates needed for a whole-motion bound.

To seek a replacement, impose on each consecutive coefficient difference divided by $h=L/960$ a lower bound given by the maximum of .005 and the sampled $R|K_H|$ plus a margin over the support of the corresponding quadratic spline. Subtract the cumulative lower bounds times $h$, project to nondecreasing data by isotonic regression, clip to the allowed endpoint range and add the cumulative bounds back. The final central profile stays unchanged. Retain the result for margin .0002 on the 9600 mesh.

The sampled lower excess becomes .0002 and the largest difference quotient remains 3.33959518. The maximum position change is .0006735881 at the initial short endpoint. The new two initial coordinates are 1.335201607 and .439425497, with difference .895776111. This falls short of $.3(2.986446)$. The unconstrained estimate for the largest attainable difference at this floor, using maximum turn from the start and the imposed minimum backwards from the end, is about 1.02428. It suggests solving for the two endpoint positions under the differential bounds. These data provide no global rejection of other turn profiles, and the new sample floor needs an interval check.
