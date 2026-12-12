# R2192. Cartesian position corrections across the true waist, shoulder seam and polar disk of the fixed fine sphere

Four full-amplitude R2151 phases were fitted to their single physical initial metric using three-component position fields across the complete waist-to-pole coordinate. The finest independent readings at $t=1/2$ and $t=1$ were $.541955$ and $.710881$ ppb. The difficult early phases reached their minima on the fourth spatial level, then rose on the fifth. This gives the measured extent of same-input refinement in this space.

| Radial functions and half-frequency index | $t=.015225383132953851$ | $t=5/256$ | $t=1/2$ | $t=1$ |
|---|---:|---:|---:|---:|
| 27, 13 | 2.456613 | 2.358758 | 1.124245 | 1.174641 |
| 51, 21 | 2.012136 | 1.925574 | .808791 | 1.171509 |
| 87, 31 | 1.598247 | 1.534589 | .724449 | .871750 |
| 135, 43 | 1.556478 | 1.476706 | .616317 | .738161 |
| 201, 55 | 1.564378 | 1.504798 | .541955 | .710881 |

Entries are the largest absolute eigenvalue of the actual relative Gram discrepancy, in ppb, at the independent material probes. The zero-update waist/pole-aligned baselines on the finest probes were $2.613884$, $2.467595$, $.941417$ and $1.097056$ ppb.

**Fixed input and fields.** Start with the original archived polynomial positions and the three Hermite-repaired spaces of R2151. The material target is computed from the original initial immersion throughout. At the waist integrate the tangent after multiplying it by the exact initial-to-current speed ratio. Set the transverse derivative to the initial one and extend these two position changes with a smooth cutoff of width .24. In the polar neighborhood align the horizontal first derivatives with a diagonal correction supported in the last .35 meridian units. The discrete implementation uses the 512-node Fourier integral on the waist. Its measured waist Gram discrepancy was below $3.85\,10^{-15}$ on every level.

A single increasing material coordinate traverses the shoulder and then advances over the cap from rim to pole, matching the actual first and second radial collar derivatives at the seam. Use cubic B-splines in this coordinate, with knot density increased independently at each end of the two physical pieces. The horizontal world components use the odd angular cosines and sines respectively, and the vertical component uses even cosines. The correction and its first two derivatives vanish at the waist and pole. It is allowed to move the physical shoulder–cap junction. The two mirrors recover the complete closed surface. The largest system has $201(3\cdot55+1)=33366$ Cartesian position coefficients. These variables specify one integrable spatial field on each tested surface.

**Evaluation.** The solver whitens the first variation by the initial Gram, assembles a radial block-banded normal system and uses the reweighting powers $0,1,3,7,13,23,38$. The printed values use the actual quadratic Gram tensor after adding the full position field. Each audit combines one fixed 219-function reference grid with newly shifted interior nodes of that level, totaling 1,149 through 1,661 meridian radii and 264 quarter-longitudes. It includes the waist, the native rim and material points to within .00012 of the pole in the joined coordinate. The exact polar first jet is fixed by construction. On the interior native-coordinate control set, the six position jets reproduced the archived evaluator to below $3.11\,10^{-13}$.

At the finest level the two early-phase peaks were on the physical shoulder, while the two later peaks were on the cap. The largest sampled absolute principal curvature among the twenty full updates was below 3.010140. These finite spatial tests leave the reach between probes, the intervening times and convergence to $.01$ ppb open.

**Reproduction.** The [immutable program](https://github.com/Rogerhu12/math-research-public/blob/00ca93eb45447cd8d752b094f30c85125a7f7f04/.github/workflows/larger-6b811939-osc-frozen-metric.yml) restores the physical input `new-fit-input` from run 48899753979. The [input generator which repairs the three spaces](https://github.com/Rogerhu12/math-research-public/blob/c830ebc8d8abfa8cea193b281fe6d50ba01f40f4/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) fixes their six shoulder/waist boundary constraints. Run sections 0–3 with Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and python-flint 0.8.0. The source, JSON and coefficient arrays are included in each [public run 48922983973](https://github.com/Rogerhu12/math-research-public/actions/runs/48922983973) archive.

| Time column | Artifact ID | ZIP SHA-256 |
|---:|---:|---|
| 1 | 16595530336 | 7f76e45ac776f43abe8ce89724fbad27618de1ac6e19dcc3ed4097552df71342 |
| 2 | 16595205010 | 7b490e9cc1554ad8e85547c42dac17f9d71aef69123cfab255a6538e6a11b893 |
| 3 | 16595120791 | 2770b298c2cb7412fef3e558ee1f28fc19715c2035ccad56ea84be467a422cba |
| 4 | 16593444614 | 707bbaad3f80bf6fb264eb41d27072b3497052038d063424ac0f377221b0919a |
