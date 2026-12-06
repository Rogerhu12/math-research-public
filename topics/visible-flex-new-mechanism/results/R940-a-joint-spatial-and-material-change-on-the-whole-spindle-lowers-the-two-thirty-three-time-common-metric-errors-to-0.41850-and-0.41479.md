# A joint physical and material step on the complete spindle at thirty-three times

The two retained layouts contain 817 and 1416 material points. Their worst common-metric errors fall from 0.455983397 and 0.434874807 to **0.418497868 and 0.414781511**. These are finite-site results. Evaluation at new intermediate times already gives errors of 0.435601296 and 0.437768722 against the selected material metric. The surface still misses both the common-metric and thickness requirements.

## Actual field and geometry

Run 47670727608, job 146148967148, assembled one model with 120864 rows, 1745796 nonzeros and 4986 variables. The 1776 material columns include translation discs. The 292 physical columns act at four time nodes. The two reported residuals are 2.66e-11 and 1.56e-11. The target was 0.400983397 with fitted slack 0.0210016502. The 60.488953028-second model and its frozen input fields are in artifact 15996686682, 20565109 bytes, SHA-256 `bc2c489d856bfa40d77e2da5eceb30c6e18f54b00388b0e8fd82c9610d441d59`.

Run 47673125828, job 146156663287, evaluated the nonlinear composition at 24658 new material source points. The complete material amplitude and all four complete physical amplitudes passed. Each physical comparison used the union of the original and relabelled point clouds on each side of the same spatial transformation. This preserves the orientation and the identities of the two rolling-ball tests. The reported areas use the two original integration rules.

| Frame index | Time | Largest measured absolute principal curvature | First signed inverse-radius test | Second signed inverse-radius test | Relative areas, two rules |
|---|---:|---:|---:|---:|---:|
| 7 | .314506644191 | 2.929769002 | 2.745777697 | 2.812730862 | −.000513733, +.000064516 |
| 11 | .412147602994 | 3.176117341 | 2.741948624 | 2.811243591 | +.000425457, −.000351342 |
| 27 | .775352397006 | 3.048801468 | 2.706428098 | 2.741940183 | −.000214600, +.001144489 |
| 29 | .865211438204 | 2.876367426 | 2.702707937 | 2.740635704 | −.000409036, +.000800567 |

At indices 7 and 11 the second ball test still penetrates by 5.7992741e-6 and 2.4751059e-6. The norm bound on the added material displacement derivative is 0.0958087461. The four spatial derivative bounds are 0.025090224, 0.020648068, 0.044999965 and 0.044999980. The retained movie interpolates the material coefficients and the four hard-cap-guarded spatial groups on their specified temporal supports.

## Finite lower bounds and independent positions

The directed rational certificates on the saved binary tensors give lower bounds of 0.418497485 and 0.414780142. Finite chords provide a separate test that uses four spatial positions in two configurations. Under the necessary rolling radius 0.354, the results are 0.418669188 and 0.414468106 on the binary position tables. Those chord bounds stay above 0.417205693 and 0.413077397 if every one of the four true positions in its test lies within 1e-5 of its stored coordinates. Certification of those point coordinates remains open. The two chord tests use finite separations, so their numbers need not agree with the tensor values at a sampled point.

The nonlinear calculation took 569.878015049 seconds, with 571.052344981 seconds including import. Artifact 15998252310 contains 24951591 bytes, SHA-256 `ac796f22be646fd5fa42b42c567c06c172b52135523dd91c7cc59b8d8a4a193b`. It includes both sources of the finite lower bounds, the accepted material family, all four accepted spatial groups and the new material two-jets. The joint solver is `caec8856ba7708245cea1bff063db08c5a4c0d3c` and the nonlinear evaluation is `2a039eb09307caf3c5db5fddffaac704f9c2d55d`. The complete recovery definition is `computations/registered-complete-spindle-with-the-joint-thirty-three-time-spatial-shape-and-translating-material-discs-20261206.json`, blob `e50b5263ccc753ec218455f118922e6b9fd5c5aa`. Its full-time evaluator is `scripts/r940_restore_the_complete_joint_thirty_three_time_spindle_and_check_its_true_physical_and_material_composition.py`, blob `982c2535447552b4840d52e35fc993b343e02880`.

## Remaining part of the independent initial-curvature certificate

Run 47668408081, job 146141586513, continued the directed test on the carried initial surface at radius 0.3558. From incoming coordinate area 2008098734656962325/154742504910672534362390528, it certified 33800539771955775/4835703278458516698824704 and retained 926481461954377525/154742504910672534362390528. That is **53.86275356 percent of the incoming undecided area**. It tested 5824 children from 1456 selected parents, certified 4368 children and retained 3646 mixed-resolution cells in the queue. The 42166 inverse queries tested 108396 pairs. No cell in this pass was excluded at radius 0.3558. That radius belongs to this local test. The prior strict diameter lower bound yields a necessary radius of 0.3542.

The directed computation took 1651.099719263 seconds. Artifact 15995948932 contains 45244 bytes, SHA-256 `1d3df1a6f8109e7616e95e8569c22960b449b2425f0fc904185d49cd44b04d40`, and retains the residual queue. Its source is `10c4deeac9b2887480a4ba0cc55504655879add8` and its configuration is `48ef8047c67a44bc78572c11fbe8dd777a0277f8`.

## Independent full-time recovery

Run 47674918750, job 146162379037, recovered the complete continuous movie from the accepted coefficients. At each of the four physical times it compared 18 complete material two-jets on each of the two layouts, for 144 sites. The maximum relative discrepancy was 1.4381e-10. All four anchor-time hard clearances retained unit weight. This recovery took 41.120310455 seconds, 42.298743997 seconds including import. Artifact 15998701991 contains 1043 bytes with SHA-256 `5dfb9588d04c05d4e5b9b7eab18eca6e7724555271cc5f198cb4fb0e4ee0eb28`.
