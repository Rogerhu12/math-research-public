# R2341. Active material tangent cuts in two physical spline sections

**Numerical evidence.** At two early R2333 sections, exchange 120 signed material tangent constraints over ten rounds on both the incoming position space and a larger residual-adapted one. All four position updates lower the relative Gram peak on the same unused spatial grid. At $t=.0199404296875$ the enriched space reaches $.992463$ ppb; at $t=.0234375$ it reaches $.929449$ ppb. These are two time slices of the unchanged R2151 initial-metric problem.

| Time | Position intervals (shoulder, disk, angle) | Unknowns | Incoming held ppb | Updated held ppb |
|---|---|---:|---:|---:|
| .0199404296875 | $(68,46,33)$ | 11,671 | 1.146289 | 1.085869 |
| .0199404296875 | $(102,69,49)$ | 25,707 | 1.146251 | .992462 |
| .0234375 | $(92,62,45)$ | 21,311 | 1.006689 | .981708 |
| .0234375 | $(138,93,67)$ | 47,205 | 1.006689 | .929449 |

The first section uses R2333's coarse fitted coefficients, the second its middle set. Re-evaluate their real physical positions before fitting. To enlarge the space, start from the stored knots, take marginal maxima of the actual spectral defect on $(237,159,173,.437)$, and repeatedly bisect the interval with largest width times the fourth-power residual density including its $.02$ floor. The fitting and held grids use respectively three shifted samples per resulting interval (offset $.219$) and $(319,213,233,.937)$.

Let $f$ be the current reference-whitened two-row tangent array and $Bz$ the spline derivative perturbation. For a selected fitting label, signed eigenvalue and unit eigenvector $d$, the linear row is $z\mapsto 2\sigma(d^Tf)\cdot d^T(Bz)$. Factor the full linearized normal matrix with relative diagonal regularization $10^{-10}$ and remove the fixed waist functional from each inverse image of a row. For the accumulated rows $A$ form their small Gram matrix $K$ with this inverse on the constrained space. For four strengths solve the dual simplex model $\min_{p\ge0,\,\sum p=1}\gamma p^TKp/2-p^Tr$ and use the corresponding negative linear combination of the inverse row images. Each round admits twelve additional separated, highly active directions of the current spectral matrix. Re-evaluate the nonlinear Gram matrices for four step lengths. Retain only fitting improvements whose sampled physical curvatures stay below $3.015$. All four final held absolute principal curvature readings were below $2.998$.

The enriched fits improve the held readings more at these two sections even though the enriched fitting objective at the second time is larger than the original-space fitting objective on its different materials. The table records floating evaluations; the per-round dual solves give proposed position directions, without a certified bound for the continuous spatial optimum.

[R2333 inputs](R2333-three-new-physical-spline-fits-at-ten-times-on-the-fixed-sphere.md) · [Source and all parameters](https://github.com/Rogerhu12/math-research-public/blob/6dde022cfccd99c91be2e4b06a8706ec29597671/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) · [Run 48907213843](https://github.com/Rogerhu12/math-research-public/actions/runs/48907213843). The four ordered reports have combined SHA-256 `9e3ced286ff5ccb107589ad5ae04d1d9a8ba5e47524bcb15b81b6f72537434e8`.
