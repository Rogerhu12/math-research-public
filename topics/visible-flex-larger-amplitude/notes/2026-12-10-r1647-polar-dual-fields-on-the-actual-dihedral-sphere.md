# R1647. Whole-sphere reciprocal-radius fields on the actual dihedral material body

The native source [polar_dual.py](../scripts/r1647/polar_dual.py) is 5195 bytes, Git `77f1d72d0b1459da1722c591e3e898893d4a2f82`. Use the [R1635 material module](../scripts/r1635/d4.py) unchanged as `d4.py`. The original disk input `prior/positive_world.npz` has SHA-256 `5a76b949ac271943ce51af4c3ef58e1b59befc83539216830a58f272361bcb94`; [the polar-cap note](2026-12-10-r1630-full-physical-cap-cones-and-radial-traces.md) gives its producer and native artifact. Run with Python 3.12, NumPy 2.2.6, SciPy 1.15.3, one BLAS/OpenMP thread and `SCIENCE_INPUT=prior`. Push `c16598dc817d4654fb441394d50f6fefb403bc98` triggered native **48642042520**. Both original words completed every prescribed degree.

Each trial field has unit radial-velocity difference at the two marked waist axes. The candidate minimizes the sampled full strong residual in the selected finite space, using the eigenvalue cutoff stated in the source. Independent surface quadrature evaluates that residual and its pointwise maximum, the size of the spherical tensor $A_z$ and the weak-versus-strong matrix identity. Each degree also gives four least-absolute signed weak eigenpairs, all available in the original output. The closest weak eigenvalue is shown below. The sampled strong error is a diagnostic of the returned fields and cannot exclude other smooth null fields.

### First resolution

Set `DUAL_WORD=primary`. Job **149493927560** uses 9 Gauss nodes in each of 13 radial cells with 100 angular points per sector, and independently 13 nodes with 133 angular points. SHA-256 `1a7ad026f322e45016598abdb7c52567c05e4a2d2e1674cad1f1df79ca183252` for JSON and `77410f1536d324a683d187681a56882ad6aa03ae1aa7ee89957d0ac1005beaa2` for NPZ.

| Degree | Scalars | Strong $L^2$ | Strong sup | $A_z$ sup | First weak eigenvalue | Refined matrix discrepancy |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 6 | 6.04627 | 6.43091 | 2.83385 | -0.717186 | 6.88e-13 |
| 8 | 15 | 3.66675 | 3.06366 | 4.62213 | -0.772508 | 6.45e-12 |
| 12 | 28 | 2.97110 | 2.93906 | 7.87560 | -0.892513 | 2.60e-11 |
| 20 | 66 | 1.85617 | 3.55475 | 20.4345 | -1.06871 | 1.44e-9 |
| 28 | 120 | 1.37789 | 3.56386 | 38.5514 | -1.14001 | 0.00000365 |

### Increased resolution

Set `DUAL_WORD=higher`. Job **149493926882** uses $12/155$ and $16/185$ radial/angular quadratures on the same cells and sectors. SHA-256 `939d634297802ab911942fd3e6508500421c944edc65421f717993b89e3f8a09` for JSON and `8b8638a92a45835dbb8e0f3581c1bc926e62ccf15f83bbc7e3b15d2c685bb419` for NPZ.

| Degree | Scalars | Strong $L^2$ | Strong sup | $A_z$ sup | First weak eigenvalue | Refined matrix discrepancy |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 6 | 6.04627 | 6.43681 | 2.83392 | -0.717186 | 8.42e-13 |
| 8 | 15 | 3.66675 | 3.06417 | 4.62252 | -0.772508 | 7.57e-12 |
| 12 | 28 | 2.97110 | 2.94015 | 7.87710 | -0.892513 | 6.55e-11 |
| 20 | 66 | 1.85617 | 3.55769 | 20.4453 | -1.06871 | 9.25e-10 |
| 28 | 120 | 1.37789 | 3.56883 | 38.5890 | -1.14001 | 3.19e-9 |
| 36 | 190 | 1.10017 | 2.92742 | 56.4744 | -1.21499 | 2.59e-7 |
| 44 | 276 | 0.892391 | 1.76636 | 69.8238 | -1.24930 | 0.0000695 |

At degree 44 the coarse weak matrix differs from the independent matrix by $1.906$ in the largest entry, while the refined strong identity discrepancy is $6.96\cdot10^{-5}$ and the normalized candidate's complete residual has supremum $1.767$. Both the missing spatially uniform control and the growth of $A_z$ matter for any proposed integrated branch. The separate analytic calibration body in [the proof](../results/R1647-the-global-polar-dual-bending-operator-and-a-thick-sphere-with-compatible-modes.md) has a different fixed metric.
