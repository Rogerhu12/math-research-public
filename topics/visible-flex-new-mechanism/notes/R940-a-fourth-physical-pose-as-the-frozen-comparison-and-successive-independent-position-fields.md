# A fourth physical pose as the frozen comparison

## One coupled update and two further levels against the same physical metric

**Numerical evidence.** The [polar failure of the previously frozen Hermite tensor](../results/R940-the-polar-jet-of-one-frozen-tensor-rules-out-even-uniform-refinement-with-reach.md) makes it necessary to change that particular target for any convergent branch with uniform thickness. Here the comparison is exactly the induced metric of a physical surface. It is kept fixed after a single coupled stage. The experiment is static at four time labels.

[Program](https://github.com/Rogerhu12/math-research-public/blob/9941cec6fcd7037c7dbe06eb1e10f977a08240d5/topics/visible-flex-new-mechanism/scripts/r940_fit_three_clocks_against_the_actual_middle_position_and_freeze_its_exact_metric_for_two_refinements.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/9941cec6fcd7037c7dbe06eb1e10f977a08240d5/.github/workflows/angular-projection-at-seventeen-spheres.yml), [run 49376701952](https://github.com/Rogerhu12/math-research-public/actions/runs/49376701952), job 151963929800 at 9941cec6fcd7037c7dbe06eb1e10f977a08240d5. Archive 16802539085 SHA-256 11d3c3a008551e0ce082ef5aeea211408f9fc61d685320aaf8c0819fa5de82a3. The retained.npz SHA-256 is 4eab65b6a04e6480dba0492c0d99ab4f77ec4dd591123932fa8247f6e1e82468. The summary.json SHA-256 is 92d12593c01bdf818ec0229e7bb4a1260e32b1eabf815af652f015657b34259b.

Use the physical forty-span positions at clocks $0,30,35,71$ with the original compact and two successive corrections. The input array has SHA-256 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566 in little-endian double precision. Define a change at each level as a tensor cubic Cartesian displacement plus a diagonal linear transformation of the incoming position. The spline variables are the original angle and
$$
   .58 v+.42\,\operatorname{asinh}(v/.012)/\operatorname{asinh}(1/.012).
$$
This radial map has zero second derivative at zero. Mirror parity across the waist and both vertical planes is imposed on all three coordinates. The spline part vanishes through order two at the pole. The linear part can change the pole derivative. Clock 71 also has the exchange of $x$ and $y$ under angular reversal. This is imposed by identifying the coefficient indices in the evaluator and in its derivative.

Use radial and angular counts $180,80$ at the coupled stage, followed by $420,200$ and $800,360$ with clock 71 held fixed. The two later stages update only the earlier three positions. Each position and both its derivatives are recomputed after applying a candidate. For an active material direction $u$ normalized in the fourth metric, with relative error $b$ of sign $s$, the derivative of the absolute error is
$$
 s\big(\delta G_i[u,u]-(1+b)\delta G_{71}[u,u]\big).
$$
The shape-operator rows differentiate both the Rayleigh quotient denominator and the unit normal. Test the two curvature signs using $R=.29871$. The solver retains seven recent systems of active rows and minimizes a quadratic penalty on positive violations using nonnegative dual variables. Step lengths are shortened on the actual sampled positions. At each stage the last line of the selected-point optimization was respectively $96.946$, $99.719$, $99.526$ ppm. Changing the sample set matters.

The following are fresh evaluations. Each grid uses $n$ radial offsets on every one of the 102 true radial intervals and the indicated number of angular subintervals. Positive curvature margin is $10^6(1-R\max|\kappa|)$.

| Completed levels | $n$ | Angular | Original ppm | Updated ppm | Margin |
|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 720 | 118.9731 | 138.2722 | 1397.0 |
| 1 | 5 | 480 | 118.8277 | 137.8929 | 1300.1 |
| 2 | 9 | 960 | 119.0415 | 111.0096 | 1191.1 |
| 2 | 6 | 480 | 118.8734 | 110.0595 | 1445.7 |
| 3 | 7 | 720 | 118.9731 | 104.0843 | 1395.5 |
| 3 | 12 | 960 | 119.0813 | 103.8232 | 1419.1 |
| 3 | 13 | 1200 | 119.0851 | 104.1390 | 1218.6 |
| 3 | 16 | 1440 | 119.0742 | 104.1948 | 1383.4 |

The last grid has 2351712 stations per clock. Its three peaks were $104.194807$, $87.424585$, $93.874349$ ppm. The first was at $v=.017875$, $p=.2203478180642841$. The sampled initial radius was $1.493218592$ rounded upward and the initial axis half-width difference was $.89648186899$. The largest sampled displacement from the forty-span positions was below $.00000394$.

The first stage reduced the selected-point objective but worsened independent errors. Both subsequent levels against the same physical middle improved independent errors despite a much smaller gain at the last selected points. The different sampling grids and the three earlier clocks alone provide neither a convergence rate nor any uniform bound between clocks. These changes are separate from the all-time family with the larger certified tube.

## Measurements on the frozen physical comparison

**Numerical diagnostic.** Use the [physical middle after the first update](./R940-a-fourth-physical-pose-as-the-frozen-comparison-and-successive-independent-position-fields.md) of the four-position experiment. Keep the three other positions at the end of level three. The reference is clock 71. Use $R=.298645$ in the signed curvature inequalities of the [two-chord test](../results/R940-an-exact-two-chord-test-on-mirror-curves-at-one-fixed-induced-metric.md). This experiment assumes an exact path through the specified reference preserving the material mirrors in fixed world planes. It asks how much the current three positions would have to change in such a path.

[Source](../scripts/r940_signed_turning_slack_on_three_mirror_arcs_of_the_frozen_physical_middle.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/1aebf6e24322816cb3ba0d25d24e745aac09b9c6/.github/workflows/angular-projection-at-seventeen-spheres.yml), [run 49384492349 / job 151991747979](https://github.com/Rogerhu12/math-research-public/actions/runs/49384492349/job/151991747979). Archive 16806945040 SHA-256 af482c10a7f7504087472269b3d83666351964bd91cfcce95cfb3fe8912af8d4. Summary SHA-256 2d85c91a511e153c44ef4c20f58776a405ee8e00f8a6068eb185241fcf077aef.

Integrate the measured speed on each mirror and form the two antiderivatives of the curvature bounds on the reference arclength. Use the observed chord turns from positions interpolated in this arclength. Compare two equal adjacent subarc lengths, enlarging the mean-turn bounds by the analytic chord correction in the linked result. The grids use 3840 and 7680 angular subintervals at the waist and 96 and 192 offsets per radial span on the vertical mirrors. The pole itself is omitted on the latter grids. The radial integral in this diagnostic ends at the last included station. The largest sampled mixed second form in the normalized coordinate basis is below $1.2\cdot10^{-14}$.

The table gives the highest indicated necessary displacement along each tested mirror, multiplied by $10^6$. The common middle gives zero in every test.

| Plane | Coarse, clock 0 | Coarse, 30 | Coarse, 35 | Fine, 0 | Fine, 30 | Fine, 35 |
|---|---:|---:|---:|---:|---:|---:|
| xy | 36.2695 | 29.4912 | 39.0302 | 36.2697 | 29.4916 | 39.0307 |
| xz | 4.9023 | 33.8173 | 41.9726 | 4.9021 | 33.8182 | 41.9728 |
| yz | 58.2958 | 285.3353 | 271.3257 | 59.1177 | 288.5351 | 274.5212 |

The real waist sample at 71 has signed curvature between $0.01367$ and $3.28400$ and negative Gaussian curvature throughout the grid. The largest discrepancy on the vertical mirror $yz$ at clock 30 uses $v$ near $.01712,.07326,.10979$. Its observed turn is $-.355612$ radians, whereas the lower bound on the difference of mean angles is about $-.344140$ before the chord correction. The common arc has a short reversal of signed curvature between approximately $.0722$ and $.0742$ on this mirror. The two discrete estimates are sensitive to locating these zeros. The quadrature, sign locations and interpolation in this section have no interval bounds. This motivates testing a closed subinterval of the reversal directly.

## Two mixed spatial scales on the original coupled stage

**Numerical evidence.** Keep exactly the original physical middle after stage one in this note. Use the three previously retained levels as input for [the next two position solves](https://github.com/Rogerhu12/math-research-public/blob/f9a646f119ff80bd89af8457bcba145eac95d3b4/topics/visible-flex-new-mechanism/scripts/r940_coarse_and_fine_corrections_together_against_the_same_physical_middle_at_71.py) at f9a646f119ff80bd89af8457bcba145eac95d3b4. [Workflow](https://github.com/Rogerhu12/math-research-public/blob/f9a646f119ff80bd89af8457bcba145eac95d3b4/.github/workflows/angular-projection-at-seventeen-spheres.yml), [run 49380380659, job 151977130446](https://github.com/Rogerhu12/math-research-public/actions/runs/49380380659/job/151977130446), archive 16808022092 SHA-256 641961259fdc5ec46b2716437a08bbcc05264c93b966b1e3d4ae2fade0b0d09f. The retained.npz SHA-256 is 377b5c4416fa22c88cc85b98b5b04260652d4fec09e8590c5c4f1d8757c57b9f. The summary.json SHA-256 is 663a58b60f9c254790b18f689cf7a2f2d369628d852a501cd915659c1b69dc1c.

Each new correction is the sum of three tensor cubic fields and their diagonal positions, all formed from the same incoming pose. The fourth stage uses grids $(83,42),(388,138),(980,420)$ with contacts from $(12,960),(9,720)$ in the sampling convention above. The fifth uses $(163,77),(680,288),(1400,580)$ and contacts from $(16,1440),(7,960)$. Use $R=.29881$ when reporting the signed curvature margins below. The first new step worsens the independent $16\times1440$ result from $104.194807$ to $109.744912$ ppm. The next step gives the following actual retests after all five stages.

| Radial | Angular | 0 ppm | 30 ppm | 35 ppm | Margin |
|---:|---:|---:|---:|---:|---:|
| 12 | 960 | 102.179031 | 87.431675 | 92.201893 | 1085.20 |
| 16 | 1440 | 102.678861 | 87.424585 | 93.874349 | 1048.63 |
| 13 | 1200 | 102.791605 | 87.430654 | 91.853485 | 884.69 |
| 19 | 1680 | 102.903547 | 87.426941 | 93.650661 | 867.63 |
| 24 | 1920 | 103.092091 | 87.431675 | 93.756237 | 876.07 |

The last grid peaks on clock zero at $v=.32264058333333334$, $\phi=.701131485449597$. The initial sampled radius is below $1.493220742$, the axis half-width difference is $.896481617811$ and the largest observed displacement across all four poses is below $.00000394$.

The [signed mirror obstruction](../results/R940-an-exact-two-chord-test-on-mirror-curves-at-one-fixed-induced-metric.md#a-positive-meridian-arc-of-the-physical-comparison-at-clock-71) applies to this frozen metric, with the three-level observations as specified there. A refinement holding the corresponding three-label changes below the proved cutoffs cannot converge under those hypotheses. The small values of sampled position change in this experiment are not certificates at the three exact labels. The experiment is left as a static comparison. The [physical change of the short turn](../results/R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md) instead starts at the original forty-interval middle before these five stages and defines a different fixed metric.
