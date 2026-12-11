# Complete angular-constraint position variations on the continuous physical maps

The four input archives are precisely the R1784 world-position controls. They determine the underlying changed R1768 mothers, the R1772 median-direction clocks, the R1784 direction increments and the interpolated center-velocity corrections. Each word again fixes one physical reference metric once. The existence statements on the original R1736 mothers are separate.

At the actual current unit director, the normal plane fields have angular Fourier cutoffs $4,6,6,8$. Each finite infinitesimal position field is formed using the angular mean projection and zero-mean primitive in the paper. Both remaining true metric rows are differentiated from this position field. The original steps use regularized radial cubic fits at each interior control time; one tensor spline in material space and time represents the resulting correction. Its actual objective over all the knots and every intervening temporal midpoint decides whether to accept the coupled update. Retraction normalizes the angular derivative and uses the weighted geometric median to restore closure. The spatial guard uses the actual size of position change and both tangent changes in their material units; its scale stayed one in every prescribed solve. The final independent checks use derivatives of the single corrected physical position.

| Word | Accepted / attempted updates | Max discrete angular tangent error per tested basis field | Midpoint max $xx$ | Midpoint max mixed | Midpoint max sampled curvature | Worst of three Gram errors at 19 times |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2/5 | 0.002896 | 0.0036767 | 0.0026496 | 2.3004 | 0.0096922 |
| 1 | 1/5 | 0.005020 | 0.0040897 | 0.0028342 | 2.3014 | 0.0097767 |
| 2 | 3/6 | 0.001045 | 0.0037609 | 0.0026264 | 2.3010 | 0.011987 |
| 3 | 2/6 | 0.0009938 | 0.0038721 | 0.0026671 | 2.2952 | 0.0098586 |

All 76 independent checks returned. Each midpoint angular Gram error was below $4.6\,10^{-14}$ after retraction. Before retraction, the finite basis tangent-error diagnostic was substantially larger, as shown. All measured angular mean-square turning denominators exceeded one. The complete analytic angular constraint is exact before truncation; the discrete product and angular primitive need not commute at finite Fourier resolution. The retained true meridional and mixed errors are several thousand ppm. The endpoint and sampled midtime curvature bounds are diagnostics rather than a proof of reach on these fitted movies.

Run 48715600478 used trigger `126e41e566ab8ef9f7bbad3ca1a507338754edb2` and `.github/workflows/larger-6b811939-osc-frozen-metric.yml` with four pinned input archive digests, Python 3.12, NumPy 2.2.6 and SciPy 1.15.3. The literal source delta at `scripts/r1788/complete-angular-nullspace.json` restores `full_angular_nullspace.py`. The archived `angular-nullspace.json` and `angular-nullspace.npz` retain every update fraction, phase and the complete frozen position correction.

| Word | Original job | Output archive | ZIP bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| 0 | 149749222358 | 16488685806 | 563355 | `b6e9131cff925bb249d05300bff7617f7a0d352b374baeae5c2b31ff310901ee` |
| 1 | 149749222168 | 16488635855 | 543738 | `64e9566556382c6a31fc2f4fff26a194c675d2c8bfa0f29021bed9909062f399` |
| 2 | 149749222258 | 16488660998 | 1576104 | `50a5fe6095b4fc9deed93228dfadb7087afb7ef262ca03bedc9f1616e301ffc9` |
| 3 | 149749221977 | 16488556437 | 1546428 | `faadb3d13736fd2d8768a61b5b2914b7b6d0422dc7f59d57dc76d18bfddb1399` |