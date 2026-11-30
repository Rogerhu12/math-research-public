# Physical normal corrections and planar recovery on the rotated R416 sphere

The incoming physical field is the [rotated R416 family](2026-11-30-3f95-r262-same-metric-spatial-ring-rotation-successor.md), with its 81 registered integer rotation parameters. The target is the original R407 metric obtained from its 48 native material phases. The target connection and Gaussian curvature here are evaluated from those physical two-jets by the [elliptic height evaluator](../scripts/3f95_short_frozen_elliptic_height_rows.cjs). Finite Gauss quadrature and ordinary floating-point arithmetic are used for this experiment.

For an upward isometry write $Z$ for height, $n_z=\sqrt{1-|dZ|_g^2}$, and $K_g$ for target Gaussian curvature. On the positive-curvature regions a prescribed sign $\sigma$ gives the necessary matrix inequality
$$
 \sigma\nabla_g^2 Z \succeq (n_z K_g/9.033)g
$$
when the absolute principal curvatures do not exceed 9.033. At each monitored material point the algorithm selects the sign of the incoming transverse covariant height derivative at the initial physical phase and holds it across phases. The reported deficit is the positive part of the amount by which the smaller signed eigenvalue misses this lower bound. It measures an exact-isometry requirement on the chosen sign branch. A positive finite deficit alone gives no numerical lower bound on relative $C^0$ metric error.

The position changes on $|x|\in(.111,.420)$ and $y\in(-.0388,.0388)$. For an interval with center $c$ and half-width $h$, use $(1-((s-c)/h)^2)_+^3$. Each product of an $x$ and $y$ factor vanishes with its first two derivatives on its support boundary. Four spatial resolutions give 822 products. Each product first moves the physical position along a constant vector equal to a nearby incoming normal divided by its vertical component. The additional two Cartesian coefficient vectors then move only the physical horizontal coordinates. This second solve preserves the height and its covariant Hessian identically. Reflecting the displacement vector and its derivatives supplies the negative-$x$ wing. The two-jets of the correction vanish on the full grip and outside both wings.

At $t=k\pi/4$, $k=0,\ldots,4$, the solver accepted three normal steps and five planar steps at every phase. In between it blends the resulting **complete vector coefficients** with $10s^3-15s^4+6s^5$. The actual incoming position is still evaluated at the requested phase. The resulting physical field has vector-table SHA-256 `addcd19ab1fc7284c85121083fc90f838df4d7506597c15e1c1141cfb057ebfb`, computed from UTF-8 `JSON.stringify` of the five arrays in phase and basis order. Centered derivative checks on both wings through second order differed by at most $4.81\times10^{-9}$. The separate check on the material grip and all outer rim edges gave zero in every correction entry.

Two $16\times144$ spatial grids supplied the fit and its acceptance checks. The following third grid uses 17 different longitudinal positions, 176 different transverse coordinates and nine physical phases. It monitored both Gram eigenvalues and both principal curvatures. The two Hessian columns give maximum deficits over the observed $K_g>.001$ positions.

| Phase in units of $\pi/8$ | Parent Gram, ppm | New Gram, ppm | Parent Hessian deficit | New Hessian deficit | New curvature |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9.799777 | 8.484485 | 0.2140198 | 0.1889324 | 8.939804 |
| 1 | 9.617127 | 8.956621 | 0.2162985 | 0.1959516 | 8.935968 |
| 2 | 8.754304 | 7.830776 | 0.2162336 | 0.2007989 | 8.936882 |
| 3 | 7.527758 | 6.952880 | 0.2135010 | 0.2021129 | 8.932626 |
| 4 | 6.332031 | 5.696074 | 0.1567552 | 0.1387579 | 6.863373 |
| 5 | 3.502343 | 4.817735 | 0.1383144 | 0.1243628 | 8.931880 |
| 6 | 1.912121 | 2.398400 | 0.1433878 | 0.1281389 | 8.933506 |
| 7 | 4.642594 | 4.241712 | 0.1892278 | 0.1491154 | 8.935168 |
| 8 | 6.079935 | 6.217453 | 0.2053245 | 0.1467713 | 8.935862 |

The independent all-nine-phase Gram maximum fell from 9.799777439 to 8.956621004 ppm. Three individual phase maxima rose. The worst Hessian deficit fell from .216298485 to .202112881, and its root mean square decreased at every observed phase. The largest observed curvature was 8.939805. The altered positions still need a new continuous metric and geometry enclosure. Their application to the whole family does not require a time derivative for defining the material metric.

Reproduce with `node scripts/3f95_short_r416_elliptic_patch_plane.cjs` at `e12d6e66ffb303c1bedfc0f8463d53df1a4e4ab9`. The [normal correction source](../scripts/3f95_short_r416_elliptic_normal_patches.cjs) and [planar solver and complete two-jet evaluator](../scripts/3f95_short_r416_elliptic_patch_plane.cjs) return the same physical vector tables and audit all nine phases independently.
