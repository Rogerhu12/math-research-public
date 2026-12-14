# Reverse Jacobi clocks and focal projections with denser sampling

**Numerical evidence only.** This follows the [first normal-field trials](./2026-12-14-0130-normal-graph-and-material-clock-trials-on-the-full-spherical-domain.md) on the same unscaled movie and the same original target $g$. The [second script](https://github.com/Rogerhu12/math-research-public/blob/c3d692b99d6b261d745b092bbbd61e3aadac057f/topics/visible-flex-new-mechanism/scripts/r940_a_scalar_normal_displacement_and_a_material_clock_on_the_142_pieces.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c3d692b99d6b261d745b092bbbd61e3aadac057f/topics/visible-flex-new-mechanism/computations/20261214-normal-displacement-on-the-original-142-pieces.json) in [run 49192107907](https://github.com/Rogerhu12/math-research-public/actions/runs/49192107907) gave artifact 16709091924 SHA-256 b902dfd04393b7a1dd70d08c481c03f2f81b89c152deec9709a353eecfe050db. Summary normal.json SHA-256 d51002b49f6bf1547b55d7c9884cecd5843bb58396cbb2ce7f10c941521e3b46.

Use a [Jacobi clock](../results/R940-a-local-quadratic-metric-test-and-a-Jacobi-clock-on-the-original-142-piece-motion.md) in reverse, so $Y=F+H$ is compared to the pullback by $\exp_g(-v)$ of the original middle metric. The physical shape basis and field parities are those of the first trials. At each step evaluate the three components of the Gram residual against $(I-\nabla v)^\top g(I-\nabla v)$, the actual Cartesian displacements and the two signed generalized eigenvalues times $.2986651$. Project them separately onto a spectral interval, the radius $.000098$ ball and the signed upper threshold $.9978$. Make corrections by a damped iteration using the fixed first linearization, keeping a damped dual residual for subsequent steps. This is a heuristic iteration. In particular it uses the actual focal eigenvalues at each update and does not impose the [convex majorants](../results/R940-a-convex-correction-test-with-one-static-scalar-exact-focal-matrices-and-a-recentered-clock.md).

The table compares the training grid of three radial offsets and 192 angular intervals with the larger grid of six offsets and 384 intervals. Positions 0 and 41 are at the start of their piece and 43 and 69 at local fraction one half, using zero-based indices in the original 71-piece half. The discretizations have 48 or 96 angular spline intervals. All Gram peaks are ppm and displacement is in millionths of the original physical unit. The larger-grid peak includes the pointwise global-curvature Jacobi allowance. These data are samples, including the stated curvature allowances.

| angular | piece | goal | training peak | larger peak | largest displacement | training focus | larger focus |
|---|---|---|---|---|---|---|---|
| 48 | 0 | 84 | 91.427 | 127.623 | 96.337 | 1.006590 | 1.006590 |
| 48 | 41 | 73 | 72.997 | 81.830 | 14.842 | 0.995316 | 0.995316 |
| 48 | 41 | 64 | 64.213 | 85.389 | 69.129 | 0.997953 | 1.004120 |
| 48 | 43 | 56 | 57.934 | 91.063 | 103.375 | 0.999799 | 1.003517 |
| 48 | 69 | 56 | 35.721 | 35.778 | 0.000 | 0.984821 | 0.984821 |
| 96 | 0 | 84 | 90.681 | 127.079 | 97.169 | 1.004071 | 1.012549 |
| 96 | 41 | 73 | 72.997 | 84.294 | 13.271 | 0.997256 | 0.997513 |
| 96 | 41 | 64 | 64.001 | 87.013 | 48.509 | 0.997789 | 1.002639 |
| 96 | 43 | 56 | 56.023 | 82.251 | 95.878 | 0.997958 | 1.003070 |
| 96 | 69 | 56 | 35.721 | 35.778 | 0.000 | 0.984821 | 0.984821 |

At piece 41 the two 73 ppm trials improve the larger-grid peak from about 97 ppm and still have focal products below one on the larger grid. The next 64 ppm trials both violate the focal test there despite passing it on the training grid. On piece 0 the 64 ppm stage was stopped by the instability test on both discretizations. At piece 69 the old residual was already below every requested goal, so these projections left the field unchanged. The next tests increase the number of work and audit sites and use one shared time-independent conformal correction before the separate physical adjustments.
