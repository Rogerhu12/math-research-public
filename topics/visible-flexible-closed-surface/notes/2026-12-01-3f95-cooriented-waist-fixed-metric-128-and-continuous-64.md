# Four levels on the cooriented outer waist with the original R395 metric

For all four levels the actual six-chart mother is the cooriented position at `13b7ec9afd9c9a4f9fe29638c5433c372071a94a`. The tensor adds three world Cartesian coordinates on the moving wall. Its radial coordinate is the arclength of the original waist meridian, with a triple quintic knot at the equator. The initial angular shift and the ambient rotation both act on the same spatial tensor for every phase. The clamped correction and its first two meridional derivatives vanish at the fixed collars. The target is the original angular mean of R395 on the moving charts and the original induced metric on the stationary pieces.

## Four actual fields

Public run `46501046419`, job `142138832199`, at tree `2dc17e22e0a515761e172c033415e4b12e525dd3` used Python 3.12.16. Its first two fields, including the complete NPZ bytes, agree with run `46491247813`, job `142104122501`. Each later level starts from the preceding actual coefficients. The exact frozen commands and package versions are in the former tree's `.github/workflows/3f95-visible-flex-toroidal-marked-smoke.yml`.

| Radial spans and maximum angular frequency | Accepted steps | Largest fitting-grid error | Fourth-grid error | Equatorial material displacement lower bound |
|---|---:|---:|---:|---:|
| 16, 13 | 4 | .004391594 | — | .18831791086 |
| 32, 21 | 5 | .002740527 | — | .18689606605 |
| 64, 31 | 18 | .002241024 | .002251587 | .18689608626 |
| 128, 41 | 10 | .002231615 | .002240784 | .18689612270 |

The displacement column uses directed evaluation of actual material points over the complete orthogonal group. The strain columns give finite observations. In particular the fourth grids have different resolutions at levels 64 and 128. The 128-span fitting curvature peaks are 2.70129329, 2.69617878 and 2.69684713. Its fourth-grid peak is 2.69845115.

| Spans | Coefficient SHA-256 | NPZ SHA-256 |
|---:|---|---|
| 16 | `8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a` | `ad723dcf526ca963ad34e5c0d4090e916e42d93f0922e2bdd4dc40d4446d13e0` |
| 32 | `64b01409d5b9cbce51a26a1953c88f8013fcf5c47338f64bd3b9f294d3bcbcff` | `f8afa1d26fb252f47384849069b777d2ca4002daf0f8af1d786e20e1304be4af` |
| 64 | `c88fc814f2ab86efffa3ee2b6dd1dc25f4ecae5639cccdf9344630bdfe9e81d8` | `2dcd3e784f80671af8fd3f2b7087cf378f30ce9b0731514a73967569350426a2` |
| 128 | `8375c69fdc63053520a29de12e1d1275f76399b788f2cfff2b5b61bdc11e344f` | `7c483e19f50f8524c59818d1263acd9e70340a8cf5425c8c920a1d74559f5cd7` |

For the 64-span CI field the first two rigorous levels processed 2,048,000 and 389,120 closed boxes. The complete relative Gram upper bound is .034632294. The complete squared norm is below 3.398922815, the normal support exceeds .37162869, and the offset comparison is below .06804459. These give a material ratio exceeding .05068. At the second level 144 radial half-circle rows still require a curvature proof. This computation establishes no complete reach bound for this CI field. The run assessed the 128-span field on the recorded finite grids.

## Independent 64-span position with a strict whole-field improvement

On a different host the 32-span parent had coefficient SHA `ca0493ea27a8d43caa1ae00d7a062b2b833b38aab42989fb95226a365a74c9df`. The first two accepted steps of the 64-span command above produced `00e5b86fc47108b24e7d39a2f42523fa3624878a84387306b6f4fddc75c4575d`, NPZ `ec2ad3fd0123154b0e9486e0a893b8747f4e3a8904074419089fb73879259fa3`. This is a distinct descendant of the same cooriented mother with the same metric.

For this field, `3f95_short_waist_cooriented_correlated.py FIELD --rad 512 --angles 256 --arc 8192` enclosed 529,408 evaluations. It takes a radial mean-value enclosure of the three signed residuals, including all cross terms of the cooriented correction and the actual Cartesian spline. At fixed radius an extremal signed unit Rayleigh quotient is a scalar angular trigonometric polynomial of degree at most 62. The second derivative Bernstein estimate divides the angular grid maximum by $1-(62\pi/256)^2/2$. Independent directed center Rayleigh evaluations give the lower bound. Rotation gives the same full-angle supremum at every phase. There is no strain on the stationary charts. The actual continuum result is

$$
.00238397870449 < \mathcal E(00e5;g_{395}) < .00380702508054 < .01725203818 < \mathcal E(13b7;g_{395}).
$$

The last lower bound uses the uncorrected equatorial angular tangent at zero material angle, which is unchanged from R395. All directed quadratures, coefficient enclosures and knot subdivisions use the original meridian. On this field the material displacement exceeds .18691263393 and the squared norm is below 3.399324547. Separate curvature comparisons are required for the normal tube. No field here achieves the one-part-per-million metric tolerance.
