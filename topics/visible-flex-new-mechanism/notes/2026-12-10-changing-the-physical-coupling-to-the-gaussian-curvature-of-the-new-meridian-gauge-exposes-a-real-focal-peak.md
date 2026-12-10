# Curvature after changing the meridian gauge

Numerical evidence on the full nonmirror disk. Use the [script](../scripts/r940_solve_the_gauss_equation_in_the_moving_radial_chart_with_the_current_physical_curvature_and_signed_jacobi_law.py) and [parameters](../computations/20261210-physical-and-target-curvature-coupling-after-the-free-shear.json) for run 48656215367. The [previous physical field and material functions](./2026-12-10-free-meridian-rate-and-angular-shear-with-the-full-coaxial-physical-lid.md) initialize the same actual pole and position layers. The new term compares the true Gaussian curvature of this position with that of the *changed* target. In the notation of the code let $dr=S e^v dy$, with $S$ constant in $y$, and $J=S(y-M\beta)$. The shear can be removed by an angular translation depending on $y$ on the punctured disk. The intrinsic curvature is therefore
$$
 K_g=-J_{rr}/J=\frac{M''\beta+v'(1-M'\beta)}{S J e^{2v}}.
$$
Here $M$ is a row vector and $\beta$ a column. For the spatial calculation divide the unnormalized determinant equation for the old chart by the actual Gram determinant $AC-B^2$, add back the old curvature and subtract this target. Differentiate the denominator and both parts of the new curvature. The recorded curvature discrepancy is $R^2|K_X-K_g|$, with $R=.2948$. Maximum relative Gram error and dimensionless focal ratio are checked separately.

| stage | independent sites | Gram | focal | curvature discrepancy | speed factor |
|---|---:|---:|---:|---:|---|
| 0 | 778240 | 0.07905597 | 0.99398332 | 1.36877238 | 0.608032 to 2.619297 |
| 1 | 784384 | 0.09053666 | 1.08401177 | 0.69703268 | 0.459329 to 4.205936 |
| 2 | 790528 | 0.08391074 | 1.00149706 | 0.68033881 | 0.466566 to 4.190717 |

At the second correction the independent focal ratio 1.00149706 occurs near $(.75535088,2.25955370)$, while the training peak was .99727489. The first missed independent peak was larger at 1.08401177. The curvature mismatch is lower but the final spectral error exceeds that of the starting field, the meridian speed has a larger range and neither corrected disk meets the curvature limit. The actual meridian length changes from 2.04535577 to 2.03975327. These are different target metrics, without a fixed-metric convergence claim.

The compressed physical fields in artifact 16460203107 have SHA-256

- `curved-material-1.npz` f9c7bb0db0879dbf16d4690f33f8d8a71850a677332ae11336e8f7b0053a40b4
- `curved-material-2.npz` 051a8add827d48a266cd5768acbd57bda81d3de5f2973ed07ffb5ee791e6d895
