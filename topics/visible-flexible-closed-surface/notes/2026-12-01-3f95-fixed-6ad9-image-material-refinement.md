# A larger material chart on the fixed 6ad9 image family

The fixed physical input is [the complete fourth Cartesian increment](2026-12-01-3f95-6ad9-third-closed-meridian-strict-decrease.md). The sum of the native surface and all four physical increments supplies the tangents at every source point. The target remains the original R395 metric.

The 13-span, order-6 map is embedded in 26 spans and order 12 by applying the cardinal cubic dyadic mask (1,4,6,4,1)/8 to each occupied angular coefficient. Both boundary two-jets stay fixed. The length used to define the first material coordinate stays at its recorded 2.282881076306275. On a separate 49 by 23 grid, both component values and all first and second derivatives of the initial embedded map agree with the preceding chart within 7.11e−15.

Five accepted updates on 49 by 80 and five on 69 by 96 determine the new 575 coefficients. The first cumulative SHA-256 is `b6545c554be5259786480f3417231e243d1791ef23b1f1c61f355c41dd0fe3f4`. The final SHA-256 is `fb0e383d3a9014c17f34ec7072ee79696f09b4210ed667309a63089188ebcd09`. The two row sums of the displacement Jacobian are bounded by 350804126402361520279776 and 188808704375339057464108 divided by 3626777458843887524118528. Both are below one. Consequently the map is a global diffeomorphism fixed through order two at both ends. The images and the two cut material points used for the chord witness persist.

| Independent grid and offset | Prior map peak | New map peak | Observed minimum new determinant |
|---|---:|---:|---:|
| 98 by 154, .127 | .08739430740 | .08692327533 | .98921335 |
| 127 by 191, .743 | .08739025923 | .08705065051 | .98921832 |

Run `node scripts/3f95_short_waist_d2_physical_material_refinement.cjs INPUT NEW-MAP.json` to reproduce the physical Jacobian and chart. The continuous metric certificate presently applies to the f000 material coordinates. The table gives independent nonlinear observations for the new material field.
