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
