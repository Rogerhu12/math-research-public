# Resolving both sides of each meridian turn restores five signed polar radii

The two already closed spatial mirror pairs were held fixed. The new radial mesh adds separate control points on both sides of each root of either cubic turn rate. This prevents the sign uncertainty at a zero from extending across an entire neighboring curvature interval. Five new piecewise-polynomial radii were returned. All five preserve the two end moments at working precision and have no positive Gaussian curvature measured on a latitude with opposite signed meridian curvatures. All five still violate at least one signed quarter-frame condition.

| Output | Spatial pair | Forced $K\le0$ band in $x$ | Radial subintervals | Exactly zero linear segments | Held $r\max|\kappa|-1$ | Four held quarter excesses |
|---:|---:|---|---:|---:|---:|---|
| 0 | 1 | Free | 243 | 26 | 3.1762e-7 | -0.08214, 0.34783, 0.21700, 0.42349 |
| 1 | 1 | 0.48–0.635 | 249 | 50 | 1.5204e+0 | -0.06814, 0.86791, 0.54631, 0.90872 |
| 2 | 1 | 0.47–0.68 | 249 | 57 | 9.6220e+0 | -0.08213, 1.94909, 1.03976, 1.97353 |
| 3 | 2 | Free | 303 | 31 | 2.6721e-8 | -0.08246, 0.65291, 0.55893, 0.83197 |
| 4 | 2 | 0.33–0.625 | 309 | 62 | 7.5675e+0 | -0.00294, 4.32406, 2.06556, 4.39533 |

The unconstrained-band result on pair 1 gave absolute terminal radius and derivative residuals of $2.23\,10^{-16}$ and $1.39\,10^{-17}$. Its hard latitude curvatures close within $8.89\,10^{-16}$. Its already fixed meridians have maximum endpoint position residual $1.35\,10^{-10}$, and its two mirror Gauss-product errors were below $2.67\,10^{-15}$. The smallest sampled ratio $P/\rho$ was $0.5416113897$. The Bernstein shape program required zero optimum additive relaxation, while the reconstructed physical function has a small positive numerical shape excess, $3.18\,10^{-7}$. These quantities do not certify the target curvature bound.

The signed frame and rotation failures on that field occur at $x=0.61789835$ and $x=0.14317886$. Replacing every signed elliptic budget by the unrestricted $B=1/r$ budget on the same radii and slopes gives all four excesses negative on the held read. The negative-band proposals did remove elliptic intervals in their intended central region, at the cost of much larger axial transverse curvatures. These results motivate changing the spatial core or the spatial meridians together with the metric. They do not exclude all polar radii on either fixed pair. The meridian shapes, old hard developments and previously measured ball contacts did not need a new solve.

Every new signed-radius definition, original turn coefficients, sampled physical arrays and algebraic moment residual was retained. The independent read includes 423 shifted radial samples, the polynomial subdivisions, and the intersections of the piecewise-linear clock with zero, together with near-edge samples. Sign screening and polynomial coefficients used double precision. A numerical support or curvature margin from these files has the corresponding finite scope.

| Restored function | Bytes | SHA-256 |
|---|---:|---|
| joint-polar-span-held-00.npz | 180658 | `1279b9c06a12d85a67b169476fd7862919622ccb884c60b43c1ff91d3263da65` |
| joint-polar-span-held-01.npz | 167064 | `f6c3a9c20c168688f5b39f51c3f61fb13873e4be0bee941c0b99756d3e1ef703` |
| joint-polar-span-held-02.npz | 164150 | `cb951835daf4e1d26dbfad8f0cfc7ece18693766d8006affcc8e0c7178a002b3` |
| joint-polar-span-held-03.npz | 208032 | `af171490e479418ad28b941140e29664d31d4a34410a76f3ac6fbda6ba91f404` |
| joint-polar-span-held-04.npz | 193492 | `9bf3d34d3b60adf61e5932afb6c67e6d318e0b09e205508f3637a85113139d17` |

Run [47379293877](https://github.com/Rogerhu12/math-research-public/actions/runs/47379293877), job `145202731775`, completed at trigger `89170d5b3733dfcedaa53dfdcc8876f160e5fef1`. The signed-radius operator, entry, configuration and workflow blobs were `768419b7ca2fe9d7a479a8917394009ca4e7b97f`, `a8247f53450aef3164121b899102d3821ddfa27b`, `974436bab6177a693699c90504e55c2960993803` and `6ba855e9e8e0d1abf6a1bc5c6c1246494b9f0d5a`. The contained and outer durations were 13292318453 and 13784464552 ns. Artifact `15863297860` contains 946982 bytes, SHA-256 `f8eef6acf8c88345b0e2754cdd2fe92ff4c9bee8e9f6e69b1e8aa6cb658aade5`. The 30797-byte summary has SHA-256 `9f38cf238d007c652d6d07115dd387f1bdc360d67142d7ab2a1b26e66426ffc6`.
