# Area and degree separate all twelve actual mouths from the direct positive target, numerically

Use the [first rotation-price collection](2026-12-10-mirror-length-room-and-the-discrete-phase-flux-on-the-twelve-new-terminal-sections.md) and [these tests](../scripts/r940_test_both_unit_rotation_slices_and_redevelop_the_newly_created_signed_saddle_after_the_018_port.py) with [parameters](../computations/20261210-twelve-rotation-slices-and-four-new-radial-continuations.json). For each finite rim evaluate the [quarter-degree test](../results/R940-the-vertical-rotation-and-translation-loop-on-a-true-mouth-can-have-no-negative-winding-and-must-cover-the-pole-twice.md) and [boundary area inequalities](../results/R940-the-fifteen-coupled-boundary-areas-share-one-positive-weight-without-a-second-form-derivative-at-the-parabolic-edge.md) by the four actual input fields; $h$ is minimum rim height. The gap is $(1.47-h)S_h-A_h$. The last column is a point's Euclidean distance from the polygon of the **vertical** quarter projection at winding $-1$, including its closing segment.

|slope|taper|$S_h$|$A_h$|gap|negative clearance|
|--:|--:|--:|--:|--:|--:|
|2.600|0.0180|1.318354|4.909965|-3.324836|0.100115|
|2.600|0.0630|-1.021997|4.806784|-5.999630|0.207320|
|2.600|0.1100|-1.033793|4.701263|-5.870716|0.207308|
|2.260|0.0180|1.446305|4.950333|-3.218000|0.092560|
|2.260|0.0630|-0.734546|4.856659|-5.709362|0.190937|
|2.260|0.1100|-2.259352|4.784034|-7.321560|0.197240|
|2.260|0.1640|-1.125970|4.655163|-5.871764|0.179339|
|1.890|0.0180|1.387741|5.001513|-3.345386|0.083198|
|1.890|0.0630|-0.069914|4.914630|-4.995340|0.171059|
|1.890|0.1100|-2.204991|4.850457|-7.308475|0.180331|
|1.890|0.1640|-3.082937|4.790001|-8.088290|0.161257|
|1.890|0.2200|-1.429113|4.643317|-6.106561|0.158898|

At 2.26/.018, the whole vertical winding about $(1,0)$ is two, but the point (1.00574349,.40030504) has quarter winding −1. The boundary rotation slice with all sampled tilt prices leaves horizontal budgets .308254 and .064809 above need. The joint translation-price LP also leaves .287373 and .124530 (on the short mirror its **entry** alternative is decisive). The nonnegative moment $S_h$ would have to exceed 4.13 at this $A_h$ and height ceiling. Thus earlier discrete mirror and phase tests passed even though the new tests fail. These are finite polygon and quadrature results, not rigorous exclusions of the underlying developed mouths. Test other radial sign patterns and change the actual boundary curve. Output: mirrors.json in artifact 16429011236.
