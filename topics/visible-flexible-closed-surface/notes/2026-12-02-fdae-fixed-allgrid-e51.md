# A full-space spectral-envelope adjoint on all ten 53d grids

**Finite numerical evidence.** With the [ten-grid 2dd18ce4 parent](2026-12-02-fdae-fixed-relaxed-stress-and-exchange.md), the immutable R435 reference `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d`, 512 radial spans and angular degree 121, one actual update on all 62,586 native coefficients lowered the joint maximum from 38.03621120 to **37.99893015 ppm**. The equatorial witness for the new field gives absolute material displacement greater than .1960087559039. Its maximum sampled absolute principal curvature was 2.616961971 or less. Its ten grid peaks were 37.61057, 37.83355, 37.62128, 37.60503, 37.83355, 37.60757, 37.94873, 37.84412, 37.92043 and 37.99893 ppm. The independent union does not certify the spacetime supremum, tube, or an exact isometry. This step did not restore either elliptic latitude from R471.

For every sampled point $i$ let $R_i=H_i^TH_i-I$ with $H_i$ the two whitened physical derivative columns. Evaluate
$$
\Phi_\tau=\tau\log\sum_{i,k=1,2}\left(\exp(\lambda_k(R_i)/\tau)+\exp(-\lambda_k(R_i)/\tau)\right)
$$
on all ten retained grids. Its derivative weights the two spectral projectors by the differences of the corresponding positive and negative exponentials divided by their common sum. At a repeated eigenvalue the two weights coincide, so the projector sum is scalar. Differentiating the actual position Gram gives the full Cartesian adjoint. Streaming subtracts a running maximum for stability. With $\tau=.48$ ppm, a directional check on the literal incoming field gave .01502981315397 by the adjoint and .01502967091241 by central difference at step $3\,10^{-9}$. Relative discrepancy was $9.464\,10^{-6}$.

Apply the radial/angular Sobolev inverse and compare true energy and **all ten** nonlinear grid peaks. Every accepted candidate also receives the independent curvature, support, offset, diameter, and material checks. The first accepted fraction was .025 of the nominal .84-ppm directional step. The second L-BFGS direction had no accepted scale through .008. No second field is claimed. A preliminary finite-difference probe at a larger step was outside the asymptotic range of this sub-ppm-temperature objective; the two smaller steps above and the recorded gradual decrease of discrepancy establish the implemented check.

The field SHA-256 is `e51cd040787109bd1f5a552282f434bec32485dd6ddd83627bc14972dc514d59`, NPZ `9f340bda5f3769e7883abf7c24e9f67bcc4fad77bef51823a05462fb57d0f097`, producer `ddecd657c025b88ad8cb7b6ba6a354dcc0092ff4248f5e3fa0df7b320af61e51`, and original stdout `2299e98502060aa03347c812a72fe3de9b91aafcfafa0392e7010d7e2f178f0d`. With the topic scripts directory in `S`, the R435 metric archive in `G`, and the 2dd18ce4 positional archive in `P`, run

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -u "$S/fdae-fixed-allgrid-softmax.py" \
  --scripts "$S" --parent "$P" --allow-parent 2dd18ce4b0c0eff1fec0b06884f438e7349357d1362ae757f844650ede90bf43 \
  --reference "$G" --out allgrid02 --temp-ppm .48 --step-ppm .84 --steps 6 --ell .035
```

As a separate cross-grid audit the [1c6f6f97 field](2026-12-02-2f975-root-two-joint-peak-steps.md) had the published 37.74696614-ppm six-grid peak, but the full ten-grid maximum was 38.59195798 ppm. These comparisons retain the snapshots’ own controls. R471’s repaired a925 input is being treated separately.

The subsequent work has moved to the actually repaired 3712/ebff branch, with the new fields receiving their own circle certificates. The e51 observation above is retained as an actual completed experiment, not treated as a route around the R471 branch obstruction.
