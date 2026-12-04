# The first whole spatial annulus on the single-turn metric

Run [47318215471](https://github.com/Rogerhu12/math-research-public/actions/runs/47318215471), job 144990624565, interpolated the actual ruled shoulder and the upright noncircular polar cap on the selected meridian of length 0.96. The two held-out layouts gave relative spectral metric errors 0.623576 and 0.623487, with principal-curvature maxima 6.40837 and 6.40203. The first sampled diameter lower bound was 2.28573, so the physical trial violates the necessary curvature–diameter inequality. This result applies to the particular spatial map retained below. The reference and its hard rims remain available for other constructions.

## Five registered Gauss fields

All five used the [same two spatial ports and radial reference](2026-12-04-47315999238-the-actual-ruled-shoulder-selects-a-short-flat-collar-and-a-single-turn-reference.md). Nested smooth longitude envelopes supplied the spherical height. Its angular mean gave the intrinsic scalar at the same station. The angular density and its first radial derivative were matched with localized corrections. A compensating interior moment preserved the terminal height graph, and the integrated connection restored the parallel frame at the receiving circle.

| Degree | Angular reach of the smoothing | Largest sampled normal derivative in intrinsic units | RMS of the commutation defect | Preferred pole height |
| ---: | ---: | ---: | ---: | ---: |
| 12 | 0.65 | 31.67457 | 1.87290 | 1.2946482 |
| 16 | 0.85 | 43.80341 | 1.49213 | 1.2944940 |
| 20 | 1.15 | 63.48175 | 1.32047 | 1.2943572 |
| 24 | 1.25 | 117.94881 | 1.55905 | 1.2942641 |
| 16 | 0.85 | 207.44270 | 2.33036 | 1.2942371 |

The first field minimized the predeclared score. Its normal-derivative maximum occurred at arclength 0.0515058 and material angle 2.04201. The lowest angular-density Bernstein coefficient over the measured radial sections was 0.3584568, and the sampled whole-ring tangent mean had norm below 1.14e−11. The world pole in the spatial trial was fixed at height 1.14. On the independently shifted left rim the selected field differed from the original six-jet normal by 0.004852 in position on the unit sphere, 0.322385 in radial derivative and 0.201893 in angular derivative. The corresponding right discrepancies were below 7.32e−10. These measurements are for the numerical field on the finite donor.

## One Cartesian map on the whole annulus

The canonical material boundary position interpolated the measured value, first angular derivative and second angular derivative. The radial tangent used a periodic quintic interpolant with a common second angular derivative on the two sides of every knot. The radial acceleration used a periodic cubic interpolant. These three functions supply one coherent boundary two-jet. The spatial seed used frequency-dependent radial supports with a full angular remainder, preserving every canonical endpoint jet. A quintic radial B-spline correction with zero boundary two-jets fitted both tangent columns of the selected Gauss field.

Each support width used 19 independent real or complex Hermitian systems, 57 Cartesian right-hand sides, 144 radial quadrature sites and 288 material angles. Ten new spatial amplitudes were measured. The reported pairs below are the relative spectral metric error and the largest absolute principal curvature on the working grid.

| Support parameter | 0 | 0.12 | 0.38 | 0.68 | 1 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2.5 | 0.69645 / 7.8806 | 0.67360 / 7.2246 | 0.62337 / 6.8262 | 0.60169 / 11.2009 | 0.73435 / 18.5801 |
| 4.5 | 0.69786 / 8.3901 | 0.67498 / 7.5441 | 0.62338 / 6.4080 | 0.60304 / 10.9988 | 0.73433 / 18.5765 |

The selected width was 4.5 and the selected correction amplitude was 0.38. On the first held-out grid the metric peak was at $(s,u)=(0.5506344,2.3743692)$ and the curvature peak at $(0.7525220,4.7136936)$. The second grid found the curvature peak at $(0.7457880,4.7100545)$. The minimum normalized area on the two grids was 0.6687233 and 0.6686993. The largest inward and outward radius-0.25 ball penetrations were 0.0248038 and 0.0000332 on the first grid, 0.0247973 and 0.0000324 on the second. These ordered-pair clouds contain the upper annulus, its lower reflection and the two poles.

On the 1,536 original angles, all six boundary jets agreed with the source arrays to within 1.32e−10. On the independent left rim the six discrepancies, in order $X,X_s,X_u,X_{ss},X_{su},X_{uu}$, were 7.51961e-9, 2.22027e-5, 4.72801e-6, 1.70264e-1, 3.02884e-2, 9.92409e-3. On the independent right rim all six errors were below 1.43e−10. The rapid variation of the original ruled rim therefore remains consequential in its second spatial derivatives. Matching the sampled canonical boundary data gives a different claim from matching the underlying continuous ruling.

## Reproduction

- Trigger `8ee062c35d700a3454d0bfd21b922a435cf6728e`. The envelope, Cartesian map and reader blobs were `920a2336f71c738fe4884bedf868e3f7637ff2c5`, `b26aa31fbddbbbdd8999906536efb6151021da77`, `2a4d3d49a6fd37960cfc8e9edc214dd2c4349568`. The configuration and workflow blobs were `668c9841e29960d20cadb0b61bcf30074c2023aa`, `aefc6b65e4da3b8298eb8f420e504d89152e22b3`.
- Archive `15831453747`, 2,046,000 bytes, SHA-256 `1bef5ed0d0bee2a081239b1bcf1cf49b5c8934461905037dfe4711646c1f99f4`. The full longitude field `whole-single-turn-gauss-envelope.npz` is 2,020,106 bytes, SHA-256 `05dacdbae25ca6afb87247c8961da023ff4ea9747bbe958e4d12409987269c00`.
- The spatial definition `whole-single-turn-registered-cartesian-annulus.npz` is 11,392 bytes, SHA-256 `47f13dfdabc174862bb3b6a3150ac84514d818e400d583d3f16b136538935478`. It is evaluated together with the selected reference `898100962c3508379ba76c659df400de3a5cc001826311ae97aeef087d9f4a03`, the original ports `a48c95ea6222b63bade6fe17029f032c77ecb7d61457b57c79a436a08845be64` and their recorded pose.
- Summary 47,107 bytes, SHA-256 `894a5a35ea97cdd7a2bed4a28d651a6f94894052e9385ec3d059aba496f91547`. Outer wall time 43,638,853,285 ns including 43,151,895,458 ns of science. This first annulus used zero earlier shoulder evolutions, radial fitting programs, Gauss fields or spatial optimizations.
