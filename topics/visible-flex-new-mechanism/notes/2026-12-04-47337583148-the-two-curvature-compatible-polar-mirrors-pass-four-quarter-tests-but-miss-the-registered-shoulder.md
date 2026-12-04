# The longer clock permits four quarter-frame tests on actual mirror curves, but the curves miss the shoulder

Run 47337583148 integrated two unit-speed planar meridians from one regular pole at height 1.1575, using the new length 1.48 and the fixed metric selected by the full-rim endpoint test. The best pair missed its six terminal data. The largest error, .02897665, is the short mirror's excess downward displacement. The four quarter-latitude tests on that pair were negative at both independent resolutions. Two ordered normal-ball tests were positive. Consequently the sampled quarter-frame margins cannot be used to attach the curves or to complete the disk.

## Coupled rates and physical endpoints

On each meridian the signed meridional curvature is n=KC, and the circumferential curvature is 1/C. The reciprocal positive profiles have piecewise cubic interpolation on 31 radial spans. At the pole the two C values have product 1/K(0). At the edge they equal the reciprocals of the two actual donor circumferential curvatures, approximately .29501955 and 3.03846334. A rational Bernstein comparison on every span bounds both curvatures by the chosen positive ceiling. The squared-distance traces on these actual curves and their implied angular accelerations are in the two independent field archives.

Heading, horizontal position and vertical descent were integrated on each meridian. The target triples at the inner edge of the literal flat collar were (1.58449577,1.11081897,.90856358) and (1.93532174,.38655477,.91401582). The solver used three different initial polar rate pairs for each of B=4.315 and B=4. It then used one coupled constrained optimization per ceiling, retaining all six terminal requirements and adding four families of registered quarter tests. Each of the eight state files has its own hash. At B=4.315 the terminal-only fits all remained above .02897. At B=4 they all remained above .03455. Both constrained runs ended with a positive directional derivative in the line search. Their zero slack variables do not indicate terminal closure.

The selected B=4.315 profile has polar principal curvatures 4.29302744 and .176200095. The six actual end errors on the finer independent integration are −.00319756, −.01742403, −.01212093, +.01977951, +.02143407 and +.02897665 in the order heading, radius and downward displacement on each successive mirror. The whole-span shape certificate has a positive but extremely small absolute margin of 1.50e-16 in its mixed coefficient tests.

| Finite maximum or extremum | 19-point integration on four subdivisions | 29-point integration on seven subdivisions |
| --- | ---: | ---: |
| Relative quarter-chord excess | −.086193 | −.086190 |
| Two coupled normal and tangent columns | −.215863 | −.215817 |
| Registered quarter spin excess | −.002903 | −.000948 |
| Complete frame and normalized displacement excess | −.041647 | −.041658 |
| Minimum axis support relative to the squared-distance origin | .516810 | .516808 |
| Largest axis distance to the world origin | 1.216257 | 1.216257 |
| Positive and negative signed ball defects at the necessary radius .2315 | .0132972, .0132794 | .0132971, .0132788 |

The frame includes the actual angular tangent, the meridian tangent pointing toward the pole and the physical normal. The fourth Euclidean column subtracts the correlation of the rotating frame with the displacement. The signed spin lift is tied to the same regular pole. These tests constrain a common quarter circle joining the **actual** two curves. They do not give such a circle. In particular the negative entries for the complete frame are compatible with positive ball violations against the registered hard cloud. No general exclusion of this new material metric follows from the finite rate family explored here.

## Reproducibility

The retained metric seed is `73019aaa1dd9595a69b71731a7353e3f19f48b01011f04eb1dda407698ab30c5`. Run 47337583148, job 145056794604, used trigger `c455fdb632e01724a204a5527714ca1756806780`, meridian and frame kernel `cf43d4fa87650ba20776211bed0e5e223d9b4d20`, entry `73eb781e04c5e73d49fe92560113801a3895d71a`, configuration `880d8f3d1e4323e865f167c212ea1821f647e245` and workflow `e1acf712c760cb196ee025788366cebb174b53a8`. It repeated no previous scalar fit, development, or radius linear program. The outer 3753315726 ns includes 3245317461 ns on the contained timer.

| Saved object | Bytes | SHA-256 |
| --- | ---: | --- |
| Selected meridian definition and its corresponding polar scalar Hessian | 11236 | `8b6549f1b70761eedf2cde875f0125f41b45e0849d5e4d1fa604b85eedd414d5` |
| First physical and scalar axis fields | 21264 | `64791eff0526c5bd213bdaa113c02cdb0520bc1de9b9fb30bad77674edfe6b18` |
| Second physical and scalar axis fields | 35353 | `6782359ab41c595506afa3689a6b1210cac254a0185ee3818519e2eee39395ca` |
| Full summary | 14349 | `cb6b3ae08b8402aa97bf5d19b1be438a6997b16dd2db95eb63f45350dd7bf663` |
| Artifact 15842630146 | 144612 | `a223cb45d3402f57d076c5188c0c1befa948829fa3855c07718c70e74eb0d26c` |

[Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47337583148)
