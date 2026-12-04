# The projected boundary tests leave the positive polar cap open

**Numerical observation on two frozen physical boundary fields.** The lowest flux in both fields occurs on the whole rim. Its magnitude is below $3.71\times10^{-12}$. Both the physical conormal and an independent integration of the selected section reproduce a whole-rim residual at that scale. The seven reported interior quantiles for the lowest direction give positive flux on both grids. This run found no resolved obstruction to a positively curved polar cap from this boundary.

## What the boundary tests

On a hypothetical convex, isometric positive cap the projected angular velocity of the material rotation, together with the two projected coordinate functions, satisfies a scalar divergence equation with positive semidefinite conductivity. If $w$ is any real linear combination of these three functions and $q_w$ its outward conormal density, then $\int q_w=0$ and
$$
\int_{\{w>\tau\}} q_w\ge 0
$$
for every real threshold. The proof and the geometric hypotheses on the origin and projection direction are in the [projected boundary theorem](../results/R938-projecting-a-positive-polar-cap-gives-threshold-fluxes-for-its-registered-angular-velocity.md). A resolved negative flux on a proper section, with the entrance and error bounds established on the true data, would contradict that continuation.

The input was the same $0.008$ ruled boundary, stored at 32,768 and 65,536 native angles. The code examined seven proposed origins and eight projection tilts. For each eligible chart it screened three coordinate directions and 144 further directions on a 2,048-angle subgrid, together with directions proposed from exposed points. The finalist set also included the three coordinate tests in the original vertical chart. For each selected combination the full-resolution scalar and conormal traces were interpolated linearly between adjacent native angles. The integral of the conormal over a superlevel section is quadratic between consecutive boundary values. The reader tested the endpoints, one-sided values at any plateau, and each interior quadratic minimum, then reintegrated the selected section directly on the original segments.

| Native angles | Lowest flux in event sweep | Direct integral | Whole-rim flux | Smallest of seven interior quantile readings for that direction |
|---:|---:|---:|---:|---:|
| 32,768 | $-3.6782\times10^{-12}$ | $-3.6713\times10^{-12}$ | $-3.6710\times10^{-12}$ | $0.348682$ |
| 65,536 | $-3.7058\times10^{-12}$ | $-3.6713\times10^{-12}$ | $-3.6713\times10^{-12}$ | $0.348432$ |

Both minima chose the full boundary at threshold $-1.3024672313902$. The origin was $(0,-0.09,-0.02)$ and the projection axis was $(0.05,0.035,1)$ normalized. The three scalar coefficients were $(0.1354166667,-0.0457659645,0.9897311771)$. The maximum difference over finalists between the event sweep and direct reintegration was $9.03\times10^{-15}$ on the first grid and $9.21\times10^{-14}$ on the second. The smallest raw event value relative to the whole-rim flux for the selected direction was $-7.20\times10^{-15}$ and $-3.45\times10^{-14}$, respectively. The output does not certify a common positive margin over proper sections approaching the empty or full circle.

The two physical traces both had footprint winding one, minimum rim height $0.24283017$, maximum normal height $-0.01369901$, and minimum circumferential principal entry $0.22317527$. Their recorded maximum frame-connection discrepancy was $2.035\times10^{-5}$ and the position-versus-target angular derivative discrepancies were below $1.95\times10^{-8}$. The sign observations therefore apply to the selected finite traces and directions. No transfer of that sign to the continuous, exact shoulder or to other projection directions was established. The open construction task is a whole polar surface on one fixed metric with its original physical waist and quantitative tube.

## Reproduction and cost

- Actions run [47335074949](https://github.com/Rogerhu12/math-research-public/actions/runs/47335074949), job `145048246373`, attempt 1. Trigger `1d78feaf2625a9b5ea0ad3108142d1dc6c4b86c3`. The contained new boundary evaluation took 3.715168058 s and the outer execution including imports took 3.818748865 s.
- [Reader](../scripts/r938_read_all_superlevel_fluxes_of_projected_angular_velocity_on_the_same_complete_native_rim.py) blob `d20b62b368da7bf52b6e1eb79278c4807af476e9`. [Configuration](../computations/projected-rim-superlevel-flux-20261204.json) SHA-256 `49797ab1510815c7d8bb82e24ddeee8c34fc662f5a3302171c2a1e3cfeebb47a`.
- Original artifact `15836450208` contained the paid physical frames, 13,183,238 bytes, SHA-256 `317624525b5a05f0306af1c551d6cc1a3b5d4c58f737ab431ae9ed01e1f190c5`. The two members and their individual checksums are in the configuration. Zero shoulder evolutions, cap searches, former phase-flux tests or spatial solves were repeated.
- New artifact `15840694867` holds the summary, receipt and selected physical traces, 4,818,798 bytes, SHA-256 `73f0bd054479ebe1e1bf84161572a35764d6c559bd2072a72e267ef0c75bce77`. The 71,206-byte `summary.json` has SHA-256 `de21b44905cfd12dcc2e728ac8cef4030017dc446830469e8adb416b37c36b28`.
