# Four middle area corrections and two late angular deformations of the physical spindle

The fixed metric is the induced metric of the size-bounded initial sphere from run 47568014074. The reference diameter upper bound is 3.56055. Each operation below acts on the actual spatial surface. The reporting radius for principal curvatures and ordered balls is 0.356055. Surveys use both original and registered material coordinates at two resolutions. The continuous input and the area estimates retain these different meanings.

## Four intermediate surfaces

Run 47579735410, job 145861204240, measured the surface areas against the same initial metric and fitted two horizontal widths and one strictly positive vertical coordinate jointly. After each trial it sought new signed principal-curvature peaks in the actual candidate and assembled their two-jet response in the next linear solve. The final scalar rescaling used the true measured area of the candidate. All four material times accepted a finite physical change. Columns give the fraction of the primary area discrepancy selected, the two discrepancies from the finer Simpson rule in the native and registered charts, and the maximum absolute curvature on any of the four layouts.

| Time index | Fraction | Native area difference | Registered area difference | Sampled peak |
| --- | ---: | ---: | ---: | ---: |
| 2 | 1 | -0.00006003342 | 0.00003373198 | 2.85929616 |
| 3 | 0.65 | -0.0004138544 | -0.0003721406 | 2.81686003 |
| 5 | 0.16 | 0.0005379269 | 0.0005688507 | 2.90014421 |
| 6 | 0.025 | 0.001114374 | 0.001229344 | 2.85173764 |

At index 2 the primary combined estimate reached its target, while the separate quadratures identify remaining integration error. At index 5 the combined finite ordered-ball test still has positive penetration up to 0.000047678655. Each actual coefficient vector and the four retained six-jets and closed meshes are in artifact 15958066242 (499576024 bytes, SHA-256 `28f1cde720d7bfc264af8e5d5febd8b4b588dd7dd9943bddc1b279bf98db7398`). The phase took 350.699831122 seconds. The full source for the four middle times is the continuous evaluator `r939_evaluate_the_entire_size_bounded_spindle_at_one_material_point_after_interpolating_the_two_widths_and_positive_height_area_controls.py`, blob `dcbb63f1bcdaedcd369bdfdfb4b2b1b85fad4609`, with configuration `9b44d97b6c8532a2e085781d055687ef63e355fb`. Its three ordered groups contain the earlier isotropic and triaxial late changes followed by the four new intermediate triaxial changes. Run 47582855132 recovered 44 actual points in 10.956570237 seconds. The largest six-jet difference was below 5.71e-11 and the curvature difference below 2.29e-11. The coefficient bounds prove that each stage preserves positive horizontal scales and vertical speed for every time.

## Actual late changes with angular dependence

Run 47582855142, job 145871075183, used a compact height spline times angular harmonics and a radial cutoff to move the physical image along one fixed Cartesian axis. All the quadrature elements have affine oriented normal area vectors under this single-axis displacement. The two finite quadratic area envelopes include the signs of the composite Simpson weights. Upper and lower spectral tests, finite signed curvature tests and the ordered balls were evaluated on each accepted physical shape. The two accepted directions were vertical. Each full-space line map has a positive directional-speed bound computed from exact dyadic spline controls and stored next to the accepted coefficients.

| Index | Model fraction | Accepted step | Fine native area before and after | Fine registered area before and after | Four-layout maximum curvature |
| --- | ---: | ---: | ---: | ---: | ---: |
| 7 | 0.06 | 1 | 0.002310094 → 0.001953198 | 0.002156749 → 0.001798077 | 2.90662447 |
| 8 | 0.16 | 0.34 | 0.002257105 → 0.002037154 | 0.002245535 → 0.002025349 | 2.86819098 |

All twelve area differences decreased at each accepted step. The recorded Gaussian curvature moments are finite quadratures over the free part and serve as shape diagnostics. An induced metric within a specified small relative tolerance has a direct area comparison. A corresponding estimate for the squared Gaussian curvature integral would require additional derivative control. The ordered-ball tests use a finite set, and the observed spectral and curvature discrepancies still exceed the target. The numerical phase took 143.761783258 seconds. Artifact 15959755690 (167947484 bytes, SHA-256 `2d98eda3de5699a800cda55c973b185bd4a7ee53880606f7418c0f8af11fd877`) retains each full trial matrix, both accepted coefficient vectors, the eight source six-jets and the eight closed meshes.

## Six further finite changes of the late physical images

Run 47584112446 (job 145875040487) restored the final four layouts of each late physical image above, including the first accepted material registration. It then used a separate angular-height displacement along a physical Cartesian axis at each step, in the order x, y, z. The angular basis retained two additional real harmonic modes. The complete true differential, ordered normal-ball contacts and closed spectral loads were updated after every accepted step. The six deformations had line speeds with positive rational lower bounds on all of space.

| Anchor | Accepted fractions of the three solved directions | Final relative area error, fine native quadrature | Final relative area error, fine registered quadrature | Final relative area error, registered polyhedron | Largest sampled absolute principal curvature |
|---|---|---:|---:|---:|---:|
| 7 | .24, .24, .55 | .0011511250723 | .0009957801711 | .0015763242221 | 2.906624471 |
| 8 | .55, .55, .09 | .0009607021231 | .0009492758080 | .0012548621865 | 2.868190981 |

These area estimates concern the same complete physical sphere. The material samples and polyhedral integral differ, so their spread is retained. The largest final finite closed spectral comparison was 1.018131647 at anchor 7 and 1.022768265 at anchor 8. Those comparisons use the facewise edge-mean constant 49/48. The full metric error still greatly exceeds one part per million. Each of the six accepted trials passed both ordered ball tests on all six sampled source/target combinations. This supplies finite contact checks. The fixed initial and the late shapes still require a continuous reach certificate.

The run took 323.834278244 scientific seconds. Artifact 15959926954 contains 514,927,037 bytes, SHA-256 `8265a905fba61ddc96a7b00f64f910fa305672a007db07be34fd6a3c863d925e`. It contains the six physical coefficients, all accepted material six-jets and all closed meshes. The final native and registered fields are `physical-area-iteration-field-{7,8}-2-{0,1,2,3}.npz`.

The resulting [full-time physical movie](../scripts/r939_restore_the_complete_late_spindle_motion_from_eight_finite_angular_area_deformations_and_the_true_stopped_donor.py) replays the original two angular displacements and the six new ones. At the eight nonzero anchor times it keeps the complete earlier physical definition. The six new coefficients have nonzero anchor values only at indices 7 and 8. Interpolated coefficients vanish on the hard regions by the live cap clearance. At the two affected anchors an independent base evaluation compared the resulting six-jets with the retained fields at 26 points. The largest differences were 8.953e-12 in the Cartesian six-jet and 1.630e-12 in the principal curvatures. Run 47584818292 (job 145877272695) took 15.591455590 scientific seconds. Artifact 15960220258 contains 986 bytes, SHA-256 `fe9832d4fd319c90809a486a035162db1066b736025ff312cdb324537f2ddf30`. [Complete recovery definition](../computations/registered-complete-eight-stage-angular-area-correction-on-the-retained-nine-spindle-anchors-20261205.json)
