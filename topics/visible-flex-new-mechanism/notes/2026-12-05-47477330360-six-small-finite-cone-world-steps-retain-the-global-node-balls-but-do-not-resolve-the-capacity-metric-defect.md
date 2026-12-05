# Six small finite-cone world steps retain the global node balls but do not resolve the capacity metric defect

**Numerical evidence.** Public run [47477330360](https://github.com/Rogerhu12/math-research-public/actions/runs/47477330360), attempt 1, job 145539796668 completed successfully. All six directions and 47 tested amplitudes are new. Six actual complete worlds were accepted, and 41 larger amplitudes failed actual four-layout curvature tests. There was no old initial Q1 solve, old scalar capacity fit, old sparse capacity adjoint, old successful quadratic reference test, or old mixed-moment adjoint repetition.

This run uses the complete final wider world of 47468983386. Its two saved capacity measurements and complete five-jet stresses were validated and restored; the stresses were projected onto 176 newly assembled physical columns. The construction has 64 new boundary-pressure columns, 64 separated actual principal-bending columns, and 48 new Gauss-density columns. Actual nodes and actual continuous quadrature fields are retained separately on both layouts.

## Reproducible input and output

The [input specification](2026-12-05-input-for-finite-curvature-chord-cones-and-retained-capacity-adjoints-on-the-wide-whole-world.md) is commit e3c64bbba88189ca8384067e79c26632605e8547, blob c8c8d19e84f10f8f92f1ad963183953f59b03cfc. Entry `r939_change_the_wide_whole_world_with_retained_capacity_adjoints_and_actual_finite_curvature_and_chord_cones.py` is commit d655c2dafac35d1f77ab7a6682348fe62e799b7e, blob 68c5f540dc98c7985d99f2dd92a5981704cf5bc2. Workflow blob 157f8df44befb07cdaa3538a0c0995fe65e3d3e1 and parameter commit 377ed78a19785d63f7eab2d00aac3bec18816b16 fix all source and input hashes. The actual parameter SHA-256 is `4cc2ed1a92ce0bcd21d63ee47ff5339a4df63b69749eb7de9d50fba059ff1e22`.

The single artifact is `15916010938`, `finite-capacity-complete-world-47477330360-1`, 759685091 bytes, SHA-256 `b6aa89117272ac51a5102d1a248e8304dba00da2bb90ede4b78547b387f62d14`. It contains the complete definitions, complete physical fields at the two stage ends and the final state, every paid trial's primal/dual coefficients, new capacity measurements, full stresses where computed, 48 stored finite-cone masters, direction coefficients and receipts. It is not committed to the repository. Summary: 2215299 bytes, SHA-256 `7192ad60cfe14bb3f19e537b1de509ec538f80d7d1e37601d6163143c17c1bda`.

The scientific elapsed counter is 989644953632 ns. The extension counter 989854287210 ns includes that scientific interval; the outer wall counter 990416976132 ns includes import and the extension. These counters are nested and must not be added.

## Actual finite changes

| New direction | Tested amplitudes | Accepted amplitude | Actual four-layout maximum curvature | Maximum numerical DN epsilon |
|---|---:|---:|---:|---:|
| 1 | 7 | 0.000024494028801927138 | 2.037740387140364 | 0.3209332133686442 |
| 2 | 8 | 0.00001295232136538021 | 2.0376697361119795 | 0.32093228629920534 |
| 3 | 7 | 0.00002871585280753544 | 2.0385179094122012 | 0.3209308361800213 |
| 4 | 8 | 0.00003915634684383365 | 2.0384327961035207 | 0.32092832505781693 |
| 5 | 8 | 0.00003454317369906003 | 2.0386064163136215 | 0.32092778646301806 |
| 6 | 9 | 0.000008605355394792786 | 2.0407803607007335 | 0.32092778102265146 |

The starting DN diagnostic was .32093557063649836. The final .32092778102265146 is only a small improvement. The final curvature is 2.0407803607007335, close to the design ceiling 1/.49. Final actual displacement from this run's initial world is .0005950920476872804. The four curvature maxima are 2.040718879217736, 2.040762088341901, 2.0407245362069757, 2.0407803607007335. Minimum quadrature Gram eigenvalue is .07842242061086586 and minimum orientation against the initial normal is .9993331902360982.

The final two capacity density squared residuals are 188.82780379251034 and 188.74341745822593, versus the retained initial 188.8836911904349 and 188.79928154085408. Their square roots are 13.741462942223814 and 13.738392098721958. Capacities are 1.5795677215191442 and 1.5746175347214775; conformal lengths are 3.9777878602993693 and 3.9902929877450988. These are finite Q1 and quadrature diagnostics, not a certificate of a common metric. No metric refinement to one ppm has been obtained.

Each accepted world received a new full node-pair read on both layouts. The final first layout has 25168 points, diameter lower 4.6389145271920045, and two ordered normal-ball maxima −1.742399989063981e−8 and −4.825594897939842e−9. Its diameter pair is (9140,10641), and the two ball pairs are (23920,24096) and (2024,1848). The second layout has 45040 points, diameter lower 4.638538146563126, and ball maxima −8.393288276403077e−9 and −5.606423407054656e−9; its diameter pair is (20165,14377), and ball pairs (41880,41640) and (41760,41520). Six new complete geometry evaluations were made; eight subsequent reads reused their saved results. All hard world six-jets changed by exactly zero in the implementation. A diameter lower bound is not a continuous diameter upper bound, and finite negative ball tests are not a whole-surface reach proof.

## What the finite cones did and did not control

All six final quadratic masters had rho zero and two whitening solver iterations. Original, unscaled quadratic residuals were checked:

| Direction | Final master rows | Maximum primal inequality violation | Relative stationarity error | Quadratic objective |
|---|---:|---:|---:|---:|
| 1 | 598 | 1.45328193923433e-13 | 8.180487131459379e-14 | -71.98795371192756 |
| 2 | 588 | 5.289102489314246e-13 | 7.298486358274144e-14 | -71.9848643068843 |
| 3 | 600 | 2.2625235018836065e-12 | 6.454106234439692e-14 | -71.98324460179754 |
| 4 | 604 | 3.936850845320805e-13 | 6.47785916879851e-14 | -71.97927397651137 |
| 5 | 582 | 3.7281289166912757e-13 | 6.425554833206018e-14 | -71.97372522627568 |
| 6 | 600 | 2.886579864025407e-13 | 6.376564581871318e-14 | -71.9688129603211 |

Each direction used all eight allowed exchange iterations, but none closed the full finite-cone separation at its unscaled proposed step. Their final curvature separation gaps were .02502051143964204, .01710127674860798, .017186418329885766, .18533986910067102, .010111531370344151 and .05246436728973802. The small *actually tested* amplitudes were therefore independently checked against the unshifted cones before actual geometry and fresh PDE evaluation. Acceptance never used a positive rho as permission to violate the physical curvature budget.

There is also a distinct spatial coverage limitation. For example, the last direction's amplitude .002202970981066953 passed the selected unshifted bending and chord cones with reported gap zero, yet the actual four-layout curvature was 5.306871468635519. The selected 16 bending sites per layout did not cover that actual bending peak. Halving eventually reached the recorded accepted amplitude .000008605355394792786. Thus valid KKT calculations and selected all-angle cones alone do not justify a large physical step. Future directions need broader spatial curvature control or a changed complete shape family; simply repeating these local small steps is not an adequate completion route.

The new objective directional check has relative error 1.0431991883029935e−6; normalized boundary and true-curvature derivative error is 8.568142974411816e−8. The independent capacity-squared derivative errors are 2.3720178958424053e−6 and 4.94684759202466e−6; square-root derivative errors are 6.237895514016323e−7 and 1.1376233721716034e−6. Both reads reuse the same new positive/negative shape probes rather than solving additional old or new Q1 problems.

## Exact retained recovery addresses

| Artifact file | Bytes | SHA-256 |
|---|---:|---|
| `one-capacity-complete-combined-basis.npz` | 10262 | `695946b7ba480fe5f97d9501a8c7e1189ecc26f27989b79ec1dabec4c85d9a10` |
| `normal-new-full-objective-gradient.npz` | 2538 | `f7c28fbeef92e9a156f01f2b2aac3b3d9510e3a28a377843dab253de9215f7d7` |
| `one-capacity-independent-new-physical-gradient-check.npz` | 6176 | `bb80faa5a1ee7598d4df0d40efe9a510068eb4285cabbffb4348b145d8d00b91` |
| `new-projection-of-retained-capacity-stress-0.npz` | 5882 | `47614d2529ced4c0824793a262dc69daf4aff55bc2069f8900314a86cdfc2a84` |
| `new-projection-of-retained-capacity-stress-1.npz` | 5883 | `6eb479d9d28f7163ff7896fe4a8f34c70a38bdec48e226b87051a947b0430370` |
| `normal-final-complete-definition.npz` | 57601 | `30c6022764150f18a6635631f6222d3e3023209700ee62aede3a4199593f96c4` |
| `normal-complete-selected-world.obj` | 1037314 | `bcee7c11fbe3057b5abe2f5a0d4b4b5a8a4ef57503607132e484d722b26555b9` |
| `normal-stage-1-nodes-0.npz` | 4078967 | `edb1ec98e9d07bb4584d2e064b6d94e6a55eb52e634616bf0524e8245febab48` |
| `normal-stage-1-nodes-1.npz` | 7475543 | `a3e03a9e856ac310f306296cb501dbf8c08a324e3cf4e859e7c51c1bdab32a65` |
| `normal-stage-1-form-0.npz` | 26583382 | `65b58f87b877489c03683ce7748672d3e88ca5929330352a03ad62b74d01c5de` |
| `normal-stage-1-form-1.npz` | 48619178 | `7cc6ab12ce7b5897405a9c2cbaac01e9b3055f5d3d41195b0a738af34a9be7cd` |
| `one-capacity-14-layout-0-measure.npz` | 5153077 | `41a39dd6a4e1f1f4135a153fbf666fb1f55d951919d347d215446e8a0837d7be` |
| `one-capacity-15-layout-1-measure.npz` | 9401316 | `658019c9b204799265f42022804134e18992119990f10c004a2ce1c2771fbbe9` |
| `one-capacity-12-layout-0-adjoint.npz` | 14187620 | `770d0cbf931099289577c44230c6401ce67d18c01430e0b14970f1a84242b777` |
| `one-capacity-13-layout-1-adjoint.npz` | 25912649 | `fa9c3c4f63b61472ad62d3ae1360655b4a6cb7752663ff4b5b66616ab6567d37` |

The final accepted world has capacity measurements serial 14 and 15. Its two sparse capacity adjoints have **not** yet been computed. Stored adjoints serial 12 and 13 belong to the preceding accepted world; they must not be silently substituted for final-world derivatives. They remain useful with their matching complete definition `normal-stage-1-iteration-1.npz` (SHA-256 `8303df494fa681abe9b97502aa4d6daa63a564894ad3bd09d063fcfed15531e8`). Any subsequent use of the final world must either form the two genuinely new adjoints once or use an independently justified physical objective.

`normal-current-nodes-*` and `normal-current-form-*` were rolling filenames in this completed run: only their final contents remain. Intermediate receipt hashes identify the actually evaluated earlier contents and do not imply that those earlier files still exist separately. Every accepted world's distinct complete coefficient definition and every paid trial's primal/dual coefficients remain. A prior field may be reconstructed from that exact definition without repeating a paid PDE solve; do not silently load the final rolling file as an earlier world. The next source version uses stage-and-iteration-specific complete snapshot names.

The artifact and parameter file preserve every new direction, rejected amplitude and complete definition. The work continues with genuinely changing polar and body geometries and with spatial bending constraints that cover the new actual peaks. None of this numerical return is the completed large isometric motion required by the topic README.
