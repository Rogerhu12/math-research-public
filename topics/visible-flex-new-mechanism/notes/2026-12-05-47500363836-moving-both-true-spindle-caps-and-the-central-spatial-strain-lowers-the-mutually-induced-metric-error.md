# Moving both spindle caps and the central spatial strain

A finite deformation of the sphere from [47498533681](../notes/2026-12-05-47498533681-one-regularized-joint-spatial-and-material-step-improves-both-held-spindle-layouts-against-the-same-induced-metric.md) lowered the two held relative metric peaks from 0.141479 and 0.141370 to 0.135668 and 0.135923. Every displayed comparison now uses the induced metric of the **new** physical midpoint. The regularized direction at amplitude 0.07 was selected among twelve finite trials. All 40 variables participate in one system with 4376 linearized metric and curvature rows. The midpoint metric differential enters its own comparison through the generalized eigenvalue derivative.

| Layout | Relative Gram peak | Measured absolute curvature | Opposed-center residual at radius 0.716 |
| --- | ---: | ---: | ---: |
| First working | 0.130341 | 1.336320 | −9.825e−8 |
| Second working | 0.130784 | 1.275969 | −3.743e−9 |
| Held, 25 times | 0.135668 | 1.333561 | −4.117e−8 |
| Held, 33 times | 0.135923 | 1.339555 | −8.869e−9 |

Each cap has three quadratic Bernstein controls for each of its three pole-centered rotation coordinates and its true spindle shape parameter. A compact field along a unit direction applies an actual Cartesian displacement proportional to the projection of the displacement from its center. Sixteen such fields act on the free bridge. They carry both true first derivatives and all three second derivatives. The finite evaluation uses rotations and the full changed cap formula; every hard disk still induces the same spherical metric. The pole positions stay fixed by design.

On the 33-time parent layout the worst initial compression occurred near meridional coordinate 0.503 and azimuth 6.134. The largest terminal extension was near 4.845 and 5.603. After the step the worst compression moved to the negative side, near −0.502 and 5.515. These sites are in the free region. Three larger cap collars with cuts 0.69, 0.79, and 0.90 reached sampled curvatures 1.3693, 1.4999, and 1.5585 on the initial design layout. The selected geometry keeps the 0.62 hard cut and moves both hard cap shapes and poses. The complete two-sided tube and the requested common-metric tolerance remain open.

Run `47500363836`, job `145612780105`, trigger `bfa1889125c40b78a7de6ed69ed2fc7f614b11f8`. Entry `scripts/r939_move_both_exact_spindle_cap_shapes_and_poses_together_with_spatial_stretch_fields_on_the_retained_sphere.py`, blob `056183c807c241cfab3c70ef6e5b85cb3248c2d0`, configuration digest `76e5fa8ef4472907dbd7a59125f9080b09ac145eb9eb05948754162480f4b532`. The source fully registered fields are from archive `15924280231`, digest `b4e04393b3d0be92ed0dda1b64522518ac0a77995fb6732b2fee49fa78488552`. New archive `15923618777`, 221367669 bytes, digest `58c24333f885c026db8aca97f4c0cb44e178aa97f1ca104a8eae66b44b770467`, contains the accepted geometric controls, actual spatial anchors and four complete two-jet arrays. Its 23120-byte summary has SHA-256 `9c781175ef7b933489a0aebcb9ef9cf364266b3d34a9dceefa3cecc0d958e8b8`. Entry time was 83.050344873 seconds.
