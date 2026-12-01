# Eighth complete decrease on the fixed R395 metric by varying the material coordinates

The physical surface at each phase is the six-increment 93c5 surface in R458. Replacing its material map f0006a78 by `235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e` gives
\[
 \epsilon(2352)\le 0.08328 < 0.08332485118323027 < \epsilon(93c5,f000).
\]
Both norms use the entire closed marked R395 metric. For the preceding material map the true-point witness uses phase zero, chart 5, native parameter 0.26669061707523245, angle \(2\pi\,11985/16384\), and the material Rayleigh vector \((1,0.3515625)\).

## Complete material map

The initial material array has SHA-256 `f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1`. Cardinal cubic refinement and Fourier zero extension place it successively on 26 and 52 meridian spans with modes through 12 and 24. Four fits accepted 4, 4, 4 and 3 updates. The new array has 2,401 real coefficients. The two integer row-sum numerators of the global displacement derivative are 772095489767637512898466 and 318322223904837401778624 with common denominator 3626777458843887524118528. Both ratios are below one. The global inverse, periodicity and clamped identity two-jets follow as in R454. The six physical groups have the R458 cumulative identities ending in 93c5. In particular the inner-equator reflection parity of the fifth and sixth groups is used in every fitting tangent.

The three separate grids of 75 × 139, 99 × 167 and 151 × 207 gave spectral peaks of 0.082406234, 0.082561248 and 0.082454198 rounded up. The same grids with the old map gave 0.083481205, 0.083472630 and 0.083434873 rounded up.

## Gradient of the marked reference

Write the displacement as \((\Delta q,\Delta u)\), and use unit meridian and parallel directions for the diagonal metric \(dq^2+f(q)^2du^2\). Before the final change of parallel length, the entries of the displacement derivative are \(\partial_q\Delta q, (\partial_u\Delta q)/f, f\partial_q\Delta u, \partial_u\Delta u\). The identity for the derivative of a cardinal cubic expresses it as the difference of two adjacent cardinal quadratics. The nonnegative quadratic translates sum to one. Thus sums of absolute Fourier coefficients of adjacent control differences bound each meridian derivative, including the two differences from the zero rows beyond the support. For the angular derivatives multiply each absolute coefficient by its frequency before summing.

Directed upper bounds for the four entries are 0.011647462, 0.006004171, 0.008686643 and 0.001958044. The bound on \(|\Delta q|\) is 0.001652921. Left multiplication by \(\mathrm{diag}(1,f(q+\Delta q)/f(q))\) completes the normalized differential. The product of the lower singular bound from the Frobenius norm of the four entries and the lower bound on this positive diagonal factor exceeds 0.98037773511. The corresponding stationary-mark Gram allowance is at most 0.000245649681. The original source mark and its possible pullback are tested on every radial enclosure. Sixteen terminal leaves require the allowance.

## Directed closed-domain cover

| Level | Tested meridian intervals | Paid | Unpaid before bisection |
|---:|---:|---:|---:|
| 0 | 176 | 12 | 164 |
| 1 | 328 | 31 | 297 |
| 2 | 594 | 221 | 373 |
| 3 | 746 | 56 | 690 |
| 4 | 1,380 | 926 | 454 |
| 5 | 908 | 904 | 4 |
| 6 | 8 | 8 | 0 |

The 2,158 final leaves have exact total mass \(13273736040497248972947137341947904/2^{112}\). On the complementary meridian each leaf pays both signed Rayleigh bounds for all angles and phases as in R458. The retained 9ac3 annulus has its own upper 5.987501084685967e-7. The normalized terminal receipt SHA-256 is `259b2b52b3d8af7f00e9571350d3be83b8ca600cb396150516c43db293b7739a`. An independent point evaluation for the new map gives \(\epsilon(2352)>0.08254469523163\), at phase zero, chart 5, parameter 0.5170851370851371, angle \(2\pi\,12080/16384\), vector \((1,0.080078125)\).

## Complete images and material displacement

For every phase the new global diffeomorphism reparametrizes the same 93c5 spatial image. Thus the complete signed normal tube of radius 0.3833 and initial diameter below 3.831524375079434 from R458 apply. The complete-image endpoint mark-chord change exceeds 0.1389955450044. For the material displacement, both opposite equatorial material points used by R443 retain their coordinates, since the new map is the identity on the retained annulus. Their actual endpoint chord change proves the O(3) material lower bound above 0.19300000000663 and the ratio above 0.05037159. The three 93c5 embedded STL frames in R458 represent these identical spatial surfaces at the same phases.

```sh
node scripts/3f95_short_waist_d2_six_increment_material_refit.cjs fit INPUT INPUT/2352-material.json
node scripts/3f95_short_waist_d2_six_increment_material_refit.cjs gram INPUT 2352-closed-certificate.json
node scripts/3f95_short_waist_d2_six_increment_material_refit.cjs point INPUT 2352-point.json
```
