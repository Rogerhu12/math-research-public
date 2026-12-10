# The four midpoint equations and both rim jets on the even roll

Numerical evidence, [script](../scripts/r940_four_midpoint_conditions_and_the_whole_moving_jet_of_the_one_free_lid.cjs) and [parameters](../computations/20261210-two-rigid-openings-on-an-even-roll-with-a-single-repeated-disk.json) for run 48674838114. Imports [the circuit integrator](../scripts/r940_close_the_actual_flat_material_strip_around_the_scaled_moving_roll_by_changing_rulings.cjs) and [two-sided contact and bridge tests](../scripts/r940_physical_repair_of_the_four_normal_ball_gaps_on_a_closed_material_ribbon.cjs). Use the [even profile](../results/R940-an-even-roll-with-far-marks-four-midline-equations-and-only-one-free-disk.md) and the [fixed smooth boundaries](../results/R940-a-fixed-smooth-graph-for-both-full-boundaries-and-the-two-polar-jets-on-the-even-roll.md). The eight nonnegative seed phases use 9 pairs of independent controls. Project the interpolants by the four equations at the center of the middle flat gap. The numerical branch has positive midpoint normal projection on $H$, at least .999999999999997 on the final mesh.

| phases | largest midpoint residual norm | whole-circuit residual norm | peak return curvature | least reported return contact radius | least measured radius on the two complete boundary grids |
|---|---:|---:|---:|---:|---:|
| 15 | 8.78e−15 | 8.95e−14 | 1.04133 | .960369 | .971725 |
| 57 | 2.22e−13 | 1.58e−12 | 1.05749 | .946071 | .968656 |
| 169 | 7.34e−13 | 1.58e−12 | 1.05754 | .946056 | .968646 |
| 337 | 7.34e−13 | 1.89e−12 | 1.05780 | .945808 | .968448 |

Each rim test uses 516 samples counting both sides, with extra sites on the steep width transitions. The half-turn discrepancy over the tested positions, frame, $k$ and $kq$ is below $9.40\cdot10^{-12}$. The independently parameterized material positions and normals of the upper rim agree to reported zero. The initial bare double-rim diameter is 8.22782. The sampled inner centers require at least 8.74069 for a full initial diameter if oriented as in the construction and $R=.897$. There is no upper bound here. For comparisons against the older polygon the code keeps its cloud as auxiliary sites even where the smooth width cuts it away. The explicit rim test itself uses the smooth graph.

In the 652-site, 69-phase independent material test including the new boundaries, 1758179 applicable path comparisons give a maximum alternate chord to four-ball upper bound ratio .87433. This only detects one possible interphase obstruction and is not a verification of reach or global consistency. The return wall statistic 100 is a sentinel for no active pair, not a geometric distance. In particular neither that statistic nor interpolation implies uniform bounds between sites. The largest control projection correction on the final interpolated list is .18133 in Euclidean norm, so interpolation without re-solving would not serve as a family.

Two additional starts penalize negative turning to test eventual transverse curvature continuation. At half-width .06 the eight nonnegative phases have positive fitted arc means, with least .0022746 and peak absolute return curvature 1.076683. The initial diameter guard using the larger contact price radius fails. At half-width .20 a negative mean already occurs at phase offset .122857, and .43 reaches curvature 1.226734 with sampled radius .81681. These two runs use changed widths and give no claim of a positive-curvature full annulus, even at the smaller width where the separating gaps remain flat.

The missing object is one common-metric disk on the fixed graph, regular everywhere and satisfying the cross-copy checks. Neither the preceding spatial diagnostics nor these time meshes constitute a refinement of that unknown disk's metric.

Generated outputs, run artifact 16468272896 with SHA-256 546a7510c53135008597f313510a7475c3be342df620e5c47342387b3dc68361. Individual JSON files by SHA-256

- `half-1.json` 7e4890c6227eb2e4be763f1a4c0f0fc2762631e401f80402d9aaa2347de5a3ac
- `half-4.json` 0c8f94bc4a00f1a651a75f91258e7daca08d4c3ace0aa6dd0847fb8432f8c20f
- `half-12.json` b1e78c5e0ad197395a51848593d114392e2ae997f00ecdff01ee77257900b244
- `half-24.json` 4fe7204922d9d6eb5df916d79464aa07313517a6ea7f2efe44628948fbbcaff9
- `positive-0.06.json` eb642fe1def743a6303c452b0d9724faaf352dc1f0055263c69d7b91ee380335
- `positive-0.2.json` 8a6448a8fd1dd058045b1b43cd7b4fffc329716f063e25fb901c893402311910
