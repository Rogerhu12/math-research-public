# Two complete joint fits of an eightfold material cell

These trials used the actual even $m=38$ numerical meridian of [R1680](../results/R1680-two-shared-meridian-controls-for-independent-phases.md) at $\lambda=.015427137810255242$. Its independent north/south modal match is a numerical input. The spectral reference existence proof in [R1690](../results/R1690-a-single-thick-sphere-with-a-global-complementary-strain-inverse.md) permits a different high integer and choice of controlling potential.

For each word the Cartesian unknowns varied on the entire closed meridian, with regular polar factors and horizontal reflection continuation through the waist. The five training times were $0,1/4,1/2,3/4,1$. The low axial orientation was $t\pi/8$ and the relative high phase $(\pi/2)\sin(\pi t)$ at fixed physical amplitude $.332$ with high fraction $.36/38^2$. The actual initial radial difference at the orthogonal waist directions was held at $.664$. The high radial coefficient at the waist was held fixed at the three interpolation nodes. A common material tensor was eliminated by orthogonal projection onto the time-constant tensors invariant under material rotation by $\pi/4$ and the meridian reflection, with the mixed row odd under the reflection. Thus all three Gram rows and the initial surface shape participated. The even azimuthal rotations in the two earlier quadratic corrections had not imposed this joint common-tensor objective.

| Word | Meridional spline order parameter, first radial grid, angular grid | Newton steps and inner limit | Fine eleven-phase largest true strain | Initial $\pi/4$ strain defect | Largest sampled absolute curvature |
|---|---|---|---:|---:|---:|
| compact | 7, 23, 160 | 13, 35 | .051157795 | .047169921 | 5.081189 |
| broad | 10, 34, 192 | 18, 48 | .062868454 | .039497851 | 11.256016 |

Both native jobs reached the last specified outer iteration. The compact word reduced training Euclidean residual norm from $10.43185$ to $1.65720$ and the broad word from $13.93277$ to $1.89873$. Each fine audit used the same positional coefficients and denser spatial and temporal grids. The sampled twice-maximum initial radii were $3.20853233$ and $3.21219160$. The corresponding ratios $.20694820$ and $.20671245$ use that *sampled* scale. The maximum curvature calculation uses the angular Fourier derivative and a radial finite difference of the meridional tangent. Neither word gives the required full metric or a continuous reach certificate.

## Reproduction

The literal producer is [joint_cell.py](../scripts/r1690/joint_cell.py), Git blob b733eba0908414bf7a6db77d819f8827dd8ffe30, 9933 bytes. It imports the unchanged [coupled_physical.py](../scripts/r1680/coupled_physical.py) under the module name two_modes, blob f512d32a202f6f4c9c7cc9402fe22cbe48bebf21. The native workflow was introduced by commit 9031f0306205fc8714853afa5cfabb5629886674. It pinned Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and one BLAS thread, and checked both literal Git identities. The separate jobs use CELL_WORD=compact and CELL_WORD=broad.

| Job of run 48675473379 | SHA-256 of common_cell.json | SHA-256 of common_cell.npz |
|---|---|---|
| 149612228134, compact | 4d05574700dacd25fc6b1a43226014e885c19dac47a2886851f2b6ad536dc444 | cda63e7ab7cb3a9954c632eb6c97a9bdbb73264bfc81dde9d9c121537d2733e2 |
| 149612228622, broad | dcbf74b98a155b2ff82b8619e831560c12474f6cd0848ca48b4fd2c66e28c6f5 | 740f0c730af7d45999419961aa12f3b912ad6b50fac6fe9f269d82997858124b |

[Original native run](https://github.com/Rogerhu12/math-research-public/actions/runs/48675473379).
