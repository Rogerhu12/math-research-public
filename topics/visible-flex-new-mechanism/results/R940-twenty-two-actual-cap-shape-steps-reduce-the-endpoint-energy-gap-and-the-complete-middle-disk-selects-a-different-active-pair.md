# Boundary energy after twenty-two more changes of the actual cap interiors

The initial and terminal cap disks from the [previous physical calculation](R940-directed-full-disk-area-and-harmonic-energy-tests-separate-the-first-complete-cap-pair-and-drive-five-actual-physical-shape-changes.md) admit another 22 physical vertex moves within the original size and geometry tests. Each move preserves the incoming collar. The solver recomputes the sixteen boundary potentials and the independent stream witnesses, the physical triangle metrics on 6,309 positive-area material intersections, and the signed ball tests. The finite relative displacement gradient on each accepted triangle is bounded at the line-search proposal, and every accepted trial recomputes the actual quantities.

With the same marked boundary traces, the resulting endpoint energy-ratio obstruction to a common metric falls from 0.48296582 to more than 0.29703787. The endpoint maximum relative Gram error in the retained registration is 0.93822179, its 95th percentile is 0.83232584, and the unweighted mean over the material cells is 0.5330860. The initial sampled diameter reaches 9.99999963. The terminal sampled diameter is 15.40026. The finite unit-ball checks still detect penetration of approximately 0.07547 and 0.07108 on the two disks, respectively. The respective maximum hinge curvature estimates are approximately 1.9754 and 6.005. A trial based on these disks has to repair the physical geometry as well as the metric.

## An independently realized intermediate time

At parameter 0.51, the source constructs the entire capped side of the actual incoming annulus, including its physical ear, fillet, and filling. Its interior triangulation and positive material chart come from that physical disk. Its current sampled diameter is approximately 14.371 and its signed unit-ball test detects penetration of approximately 0.090407. The 6,973 positive-area initial–middle material intersections give maximum relative Gram error 0.95397823. The 6,703 terminal–middle intersections give 0.89394115.

The directed areas of the three actual PL disks, in the order initial, middle, terminal, are 95.55699714594, 85.82378995194, and 96.61718661451 to the displayed precision. The following table gives deliberately rounded-down lower bounds. Each row uses the first disk's exact dyadic stream field to obtain a lower bound on the continuous Dirichlet energy there, and the second disk's conforming dyadic potential to obtain its upper bound for the same boundary trace. The finite triangles are integrated with 144-bit interval arithmetic. A common relative metric error below the displayed value is impossible for this disk pair with this boundary registration, even after moving the interior material coordinates.

| Stream disk | Potential disk | Lower energy ratio | Common-error lower bound |
|---|---|---:|---:|
| Initial | Middle | 1.86276092 | 0.30137372 |
| Initial | Terminal | 1.84428430 | 0.29683541 |
| Middle | Initial | 1.86372375 | 0.30160861 |
| Middle | Terminal | 1.18966396 | 0.08661784 |
| Terminal | Initial | 1.84510349 | 0.29703787 |
| Terminal | Middle | 1.19139003 | 0.08733727 |

The middle–initial inequality is the strongest one. Any further decrease of the common error below 0.30160861 requires an actual change to at least one of those two intrinsic cap metrics, or a change of the boundary prescription. All six rows describe these specified polyhedral surfaces. The exact incoming smooth annulus retains its own all-parameter metric and tube proof. A continuous closed smooth completion still requires compatible cap shapes through the entire parameter interval.

The source is `scripts/r940_continue_the_two_accepted_actual_physical_cap_interiors_and_build_the_entire_intermediate_cap_with_all_six_signed_energy_comparisons.py` at blob `da01272424ec1574799aa53de46f90fd230b1421`. Its configuration is `computations/registered-long-physical-cap-continuation-and-the-actual-complete-middle-disk-on-its-own-positive-charts-20261207.json` at blob `649159235f05c7aa23f9ffb42cd27d1ea574a08a`. Push `6d5fafdac0aa6e56b7f09d67318b0ae0629e40ac` produced run 47720513613, job 146306860714. The scientific stage took 27.19449 seconds. Artifact 16016884430 contains 852983 bytes, SHA-256 `16c3fb66123ee5ee95984653f75ab18527f2c9ebc422b8cf17baaf2b1630cdb7`. It retains all three sets of physical vertices, faces, gradients, energy matrices, potentials, and streams, as well as both new material overlays and every tested endpoint amplitude.
