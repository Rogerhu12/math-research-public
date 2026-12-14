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
