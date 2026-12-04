# Direct analytic convex supports control the spatial curvature but leave both hard joins and the material metric unresolved

[Run 47329575513, job 145029445714](https://github.com/Rogerhu12/math-research-public/actions/runs/47329575513/job/145029445714) evaluated two entire smooth spatial annuli directly from analytic finite-center supports. The measured curvature agrees with the positive support-radius formula, the own reflected sample clouds pass both normal-ball signs, and the positions have controlled radius. The boundary positions do not equal the original donors. The current Gauss-based material coordinates also give very large metric errors. These are complete convex spatial seeds, not completed hard-joined isometric carriers.

## A bounded analytic world with its own derivatives

The new source used all 16,384 saved native lower-rim centers, 3,537 actual core centers and the polar center, at radius $\rho=.26$, for $M=19922$ centers. Their maximum radius is .94. It used the already stored complete hard Gauss-longitude maps and the monotone Gauss-height strip from run 47328660494, without evaluating any of that run's four positive-moment positions.

For unit normal $n$ and temperature $\tau$, put
$$
 w_i=\frac{\exp(n\cdot C_i/\tau)}{\sum_j\exp(n\cdot C_j/\tau)},\qquad
 c=\sum_iw_iC_i,\qquad
 H_w=-\sum_iw_i\log w_i .
$$
The one position is
$$
 X(n)=c+(\rho+\tau H_w)n.
$$
Its support-radius tensor on $n^\perp$ is exactly
$$
 \mathcal R=(\rho+\tau H_w)I+
 \tau^{-1}\operatorname{Cov}_{w}(C_i|_{n^\perp})\succeq \rho I.
$$
Thus the complete support body is smooth and strictly convex and its principal curvatures are at most $1/\rho=3.846153846153846$. The support position satisfies
$$
 |X|\le .94+.26+\tau\log19922.
$$
These are identities and inequalities of the finite-center analytic definition, independent of the sampled spatial derivative report. All first and second material derivatives were obtained by differentiating these weights, their centered moments and the same Gauss map. No Cartesian Hermite interpolation, independent three-coordinate correction or hard-collar clamp was applied.

The direct world therefore avoids the unbounded-radius failure of run 47325936930. It does not inherit that run's exact open hard collars.

## Spatial and material results

The layouts were $47\times137$ and $73\times199$ independent interior sites. One provisional metric was used, on physical length 1.05, with the six endpoint radius data in run 47325936930.

| Quantity | $\tau=.002$ | $\tau=.0002$ |
|---|---:|---:|
| Analytic enclosing origin radius | 1.219799160 | 1.201979916 |
| Measured maximum origin radius | 1.16205218 | 1.14854600 |
| Maximum curvature, coarse / fine | 3.75122425 / 3.75122435 | 3.84004366 / 3.84004375 |
| Minimum sampled support radius | .266579630 | .260413699 |
| Relative Gram error, coarse / fine | 29576.19 / 50352.70 | 546472.02 / 3379184.40 |
| Minimum sampled normalized metric eigenvalue | .00555686 | .00530436 |
| Actual normal versus support normal | $9.26\,10^{-15}$ | $7.51\,10^{-14}$ |

The support tensor and actual Cartesian derivatives independently give the same curvature maxima. The sharper support has regions with small curvature and large radius tensor. Traversing them at a nearly linear Gauss-height speed gives a large spatial derivative in the current material coordinate. The reported metric errors belong to the specified complete parameterized position and its provisional reference; spatial convexity does not remove them.

The two own reflected normal-ball defects at test radius .25 were
$$
 (-.00010384759,-.00000533931),\qquad
 (-.00009504340,-.00000213923).
$$
Each cloud has 2,562 sites, all on the same annulus and its reflection. The minimum sampled height of both signed offsets was .16108120 and .16863048. These finite reflection tests do not supply an all-label reflection bound. Each unreflected subannulus inherits the complete convex body's radius-.26 normal-tube inequality.

## The uncorrected original hard circles remain different positions

The original lower and upper donors were read at 97 new material labels.

| Boundary discrepancy | $\tau=.002$ | $\tau=.0002$ |
|---|---:|---:|
| Lower position | .10438298 | .02651859 |
| Upper position | .01583359 | .00180385 |
| Lower angular tangent | .64526723 | .42656612 |
| Upper angular tangent | .08877767 | .02957854 |
| Lower radial tangent | 1.25270639 | 1.10804920 |
| Upper radial tangent | 1.06760888 | .82072260 |

The lower normal discrepancy was $5.047\,10^{-7}$, due to the saved angular Gauss interpolation; the upper one was below $8.2\,10^{-16}$. Small normal errors do not imply position or first-form compatibility.

Adding genuine core samples, the original lower circle and poles to the same world and reflecting the resulting cloud gave positive defects
$$
 (.00702441,.00713188),\qquad
 (.00051279,.00061614).
$$
Those 4,318-point clouds combine spatially mismatched donors. They demonstrate that one cannot simply attach those unchanged donors and retain the good own-annulus result.

The next spatial step can use continuous support maxima of the two true contracted curves and a compactly supported smooth maximum, so that a strict supporting gap makes the hard circles exact on their active branches. Active-branch regularity, physical radial labels and the original transverse second derivatives must then be supplied. Height-based coordinates on the same convex world can remove the current Gauss-coordinate concentration. The separate complete-disk scalar search is now free to choose its entire receiving cap instead of imposing the arbitrary second Cauchy circle.

## Registered definitions

The source is scripts/r938_evaluate_the_complete_analytic_convex_support_world_without_any_cartesian_interpolation.py, Git blob **ad1cba8d9e78df098c06f3f2ac011fb0678488d5**, SHA-256 **76d8eb897de74e5555a88549759a9c10c86b41193f5b7306c63e1ef331be5972**. Config blob **231435fa47faac8ae03aa595f30eeac66793cd34** has SHA-256 **aa9f8fb634a8c5654c9b1bae6289f3f3dc788c38600c53ee0d88008274b2bc62**. Workflow blob is **0d85a6f999ad5db18002b230303acd7d470127fa**, main trigger **a04c958fbfc00064219b4764f32774e656134682**.

Output artifact **15839106855** has **1,795,232 bytes**, SHA-256 **2477ca5623f6a46aa6754e6c82f1992de56697018f679b97099b11947b66bdf5**. It contains:

| File | Bytes | SHA-256 |
|---|---:|---|
| direct-analytic-convex-support-world-0.npz | 896332 | 8e299fb901f135a939d2264ff4b1f33bf927f51940a69b815dab44cbacb517b4 |
| direct-analytic-convex-support-world-1.npz | 896331 | 3efb0a85b14339c99c23928cbd5461f72f79b37cc800853dc8fe0c1df780a2e1 |
| summary.json | 5756 | 58b5588449fe236496b8a15dd63ad9b8a03f9f0a8bffffd2d3b1045d568fc3bb |

Each definition contains the complete centers, temperature, radius and both angular coefficient arrays. Original input archives 15833067791, 15834020473 and 15838865841 were restored by exact hashes. No old shoulder developments, Cartesian interpolants, positive-moment world evaluations or clock fits were repeated. Scientific time was 59,387,844,819 ns. Outer time including imports was 60,086,862,549 ns.
