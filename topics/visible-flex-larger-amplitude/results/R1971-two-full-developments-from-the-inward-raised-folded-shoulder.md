# Two full physical developments from the inward parallel of the raised folded shoulder

**Status.** Both original optimization words are complete. The developed outer positions and first derivatives reproduce both hard mouths. The proposed free center has principal curvature below the admissible lower bound on both refined tests, and its outward parallel reverses orientation on parts of the grid. Neither word gives the required closed isometric embedding.

R1967 fixes the inward displacement $\tau=.986$ of the radius-two elevated folded disk and stationary belt, and the physical test radius $r=.985$. For the actual star center $C$ we develop $F=C+\tau N_C$. Differentiation gives $F_i=C_i+\tau (N_C)_i$, with $(N_C)_i$ calculated by differentiating the normalized actual cross product using the true center second derivatives. Thus the full three entries are taken from physical world positions. The principal curvature gate on the center is $\kappa_{\min}>-1/1.971$ and the immersed orientation factor of the parallel is $(1+\tau\kappa_1)(1+\tau\kappa_2)$. A reversed factor invalidates a normal-tube certificate from the formal transported normal.

The center uses its own longitude, with exact $C=P-\tau N$ position and two-jet on both hard collars. The folded receiver uses its material $(x,v)$ frame and the differentiated compact angular smoothing kernel; the four true turns retain their $.0002$ transition and the derivative of their curvature. The two words vary the log radius using clamped transverse splines and periodic even angular harmonics. The fit combines the negative principal-curvature excess with the two remaining independent entries after arc-length normalization on each actual physical latitude. The readback inverts that angular register on each refined latitude and differentiates the independently interpolated world positions. Angular refinement adds nodes at the actual narrow turns. The separate three numbers in the table refer to meridian, mixed and angular relative errors in that order.

| Word | Iterations | Last refined $\kappa_{\min}(C)$ | Reversed nodes | Last refined three-entry readback |
|---|---:|---:|---:|---|
| semiconvex | 55 + 55 | $-15.76351$ | 2654 | 114.34464, 21.05935, 17.16503 |
| metric | 65 + 65 | $-13.93992$ | 3050 | 95.90576, 29.21839, 19.44594 |

On both grids the maximum true hard-position mismatch is below $8\cdot10^{-15}$, and the maximum error in either material tangent on the two collars is below $4\cdot10^{-11}$. The final minimum center supports are $.90447$ and $.96487$. The sampled largest physical radius is $4.920000000000002$ in both words, with the cap reached to roundoff. The strict center curvature and orientation failures are independent of the discrepancy between differentiated-interpolant and direct metric reads.

The first execution, run 48779166217, stopped during the center receiver longitude inversion in jobs 149962743291 and 149962743742. The second, run 48779953750, passed the lifted longitude inversion but stopped before any optimization in jobs 149965476803 and 149965477274. The saturated initial log-radius left an exactly zero remaining margin at some nodes, so the coefficient chart produced a zero denominator. The final execution keeps the same capped initial candidate and multiplies the correction by the original margin, using its positive smooth hypotenuse with $10^{-9}$ in the coefficient denominator. It verifies the lifted angular residual, positive clock derivative, and finiteness of the center, normal, outer position, hard arrays and offset factors. The refined zero-control grids have 1550 and 2012 nodes with margin at most $10^{-15}$. No optimization step had run on either earlier attempt.

Run 48780589207 completed jobs 149967659892 and 149967660465. Reproduce the two words by the run's workflow file, `.github/workflows/larger-6b811939-folded-disk-inward-parallel.yml`, at its recorded head. It contains the complete producer in the `INNER_PARALLEL` heredoc, the exact restorers for all imported sources, version pins and both parameter sets.

| Word | Output | Bytes | SHA-256 |
|---|---|---:|---|
| semiconvex | offset-shoulder.json | 3292 | 13ddf251b88946aeb3ceee61f5c7513e3730e99c6eb3656c65dd246f768a0c64 |
| semiconvex | offset-shoulder.npz | 812 | b843a240d89b5b8b86bc41236fb57f0cb74047a0e25033bf057a18f065e74d74 |
| metric | offset-shoulder.json | 3288 | d12222f255b7f701979687509fcbc04312fee710b9912f936ed80f644bc7c754 |
| metric | offset-shoulder.npz | 1374 | 0db036572902f1cf00d08cf0234f807a24c70272a6589f1e48da33ae62cd0aef |
