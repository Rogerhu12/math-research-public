# R2236. The complete three-length calibrated thick sphere stays within 35.751 ppb of its original metric

The exact diagonal calibration of [R2204](R2204-three-exact-marked-mirror-lengths-on-one-complete-thick-sphere-throughout-the-fixed-motion.md) changes its three logarithmic scale factors by less than $1.417508\,10^{-8}$ throughout the physical motion. Consequently its whole-surface relative Gram error is below $3.575100\,10^{-8}$, and its total area divided by the initial area differs from one by the same upper bound. This applies at every clock and across the full material sphere. The affine reach transfer gives reach greater than $.33079998$, with the same original points fixed at time zero.

## Actual physical edge weights

For each of the three octant edges, let $T$ be its unit tangent and integrate its two squared coordinate components with respect to physical arclength. Before normalization the two outputs are $\int (P_i')^2/|P'|\,dv$ along that edge. The program encloses them over the whole initial/time/space data, using the native positive rational Bernstein nets and both spatial charts. For each time slab it partitions the time parameter into eight pieces, halves each native radial cell along each meridian, and splits each of the twelve original tangent-half-angle cells into eight for the waist. Every derivative enclosure includes the fixed physical correction from R2151. Corrected coordinate components use the inherited $8\,10^{-8}$ allowance for the old floating-point controls before adding the directed correction bounds. For angular cells, the integration weight is the difference of the exact $2\arctan u$ endpoints. Radial and angular weights use 192-bit Arb.

Suppose the two positive integrals are enclosed by $[a,A]$, $[b,B]$. At any point on the calibration path R2204 already gives $\|\log D\|_\infty<m=2.15\,10^{-7}$. The normalized $i$-weight in the Jacobian then lies between $e^{-4m}a/(a+B)$ and $1-e^{-4m}b/(b+A)$. This incorporates both the numerator and denominator changes of arclength. For the three edges, the dimensionless Jacobian has rows $(p,1-p,0)$, $(q,0,1-q)$, $(0,r,1-r)$. The maximum inverse row norm on each rectangular weight box occurs at a corner. Indeed, for a fixed row take the maximum of its signed row-sum tests. Each signed test is, up to a fixed sign, a quotient of two multiaffine polynomials with strictly positive denominator on the box. Holding the other two variables fixed makes it a linear-fractional function, whose maximum occurs at an endpoint. The eight corner inverses are enclosed by Arb.

| Time interval | Upper inverse infinity norm | Maximum absolute log-scale | Upper relative Gram error |
|---|---:|---:|---:|
| $[0,1/4]$ | 3.402156 | $1.258943\,10^{-8}$ | $3.257970\,10^{-8}$ |
| $[1/4,3/4]$ | 3.666883 | $1.356903\,10^{-8}$ | $3.453890\,10^{-8}$ |
| $[3/4,1]$ | 3.830662 | $1.417508\,10^{-8}$ | $3.575100\,10^{-8}$ |

For the R2204 straight path in log-length space its initial mismatch in each length is bounded by $-\tfrac12\log(1-d)$, $d=7.400849\,10^{-9}$ from [R2259](R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md). Integrating the appropriate inverse bound $K$ along that path gives $\eta=-K\log(1-d)/2$ for the log-scale. The two Gram eigenvalues relative to the fixed initial metric are between $(1-d)e^{-2\eta}$ and $(1+d)e^{2\eta}$. Their geometric mean is the area density ratio, so the total area obeys the same bound. The reach is at least $.3308 e^{-3\eta}$ by the affine two-point inequality. All three original edge lengths remain exact on this same sphere.

The [immutable program](https://github.com/Rogerhu12/math-research-public/blob/42d604a6a41a10f9c64d76719583f967e8ec328d/.github/workflows/larger-6b811939-osc-frozen-metric.yml) includes the complete edge calculation in $\mathtt{edge\_weights.py}$, run separately with indices 0, 1, 2 on the immutable R2245/R2257 physical controls. Parameters and complete per-time-box directional weights are in the three reports of [public run 48937651977](https://github.com/Rogerhu12/math-research-public/actions/runs/48937651977).

| Slab, job, artifact | JSON SHA-256 | ZIP SHA-256 |
|---|---|---|
| 0, 150514752054, [16602838160](https://github.com/Rogerhu12/math-research-public/actions/runs/48937651977/artifacts/16602838160) | 7a7a49a22188bbc2a9f5652a367f321a31f7e21f588228025f30d8ddca7b59a3 | 38ab085e04168823e2d4a445edf999102a3a2760196bf9ebdaa0d04d6070f8fe |
| 1, 150514751736, [16602179342](https://github.com/Rogerhu12/math-research-public/actions/runs/48937651977/artifacts/16602179342) | 98b64b8832399736348be4412325759d4c6eb8c6832d8a138a20392ee9eb4471 | 064bde77a03694157bff1f6d0b2aee2ac2d0c848b1fbc1597bbbbdcf61d78533 |
| 2, 150514752049, [16603038425](https://github.com/Rogerhu12/math-research-public/actions/runs/48937651977/artifacts/16603038425) | 06709374c133bbf1a2c153bd11e9a503471718fb166b36db23cdaf9f09733251 | 68f6b43018c5a8712c6aa43d5495a33d5f380fe57ebcfdd8e6159515cb44abab |
