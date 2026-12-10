# All six total layer inequalities on two actual mouths do not buy the tip degree

Run 48612025035 [one-grid physical updates](../scripts/r940_use_the_differentiable_five_field_level_price_and_the_threefold_pole_projection_on_the_long_wave.py) with [settings](../computations/20261210-all-six-level-inequalities-and-the-moving-horizontal-pole-projection.json); run 48613019844 [two-grid updates](../scripts/r940_use_two_true_propagations_per_step_and_enforce_every_projected_edge_cone_on_both.py) with [settings](../computations/20261210-fixed-two-grid-three-cell-physical-shoulder-and-both-complete-polar-cones.json). The former starts at the short six-sheet shoulder; the latter starts at the longer shoulder and simultaneously recomputes half and full resolution at each step, with both endpoints of each edge paid against both adjacent rays. Both use the [smoothed layer inequalities](../results/R940-a-differentiable-level-support-price-uses-just-the-two-endpoints-of-each-physical-segment.md) on the actual recomputed exit, then check the sharp affine crossing sums at **both** one-sided limits of every polygonal slab, at the height floor inferred from area.

|4096 angles fixed after fitting|one grid|two grids|
|--|--:|--:|
|intercepts|1.44665193, .56165193|1.41798968, .53298968|
|clock|.72985341|.76451767|
|short mirror margin|−.00662378|−.03236901|
|two front cells focal|.97068580|.96854781|
|exit cell focal|.96543041|.96432145|
|rolling area margin|2.73030118|1.58567236|
|vertical degree; clearance|2; .15664557|2; .03799319|
|tip height floor|.86490427|.98719976|
|horizontal degree through 1.475|−1|−1|
|horizontal interval clearance|.26868593|.18974405|

At 4096 all six total minima in each run were zero, attained at a coalescing pair (omit vertex gaps below 1e−13). None of the tested one-sided totals was negative. Yet the short mirror fails even at 1.467, each clock is short of π/2−.758, and the entire area-admissible tip interval still carries the wrong projected index. A finite total test gives no level-by-level identification of arcs. Use the [ordered matchings](../results/R940-every-regular-nonzero-translation-level-requires-one-noncrossing-matching-paying-all-supports-on-each-pair.md) and the [meridional peak sign](../results/R940-the-upper-pole-projection-has-three-turns-when-the-single-quarter-peak-of-a-position-scalar-is-already-decreasing.md) to move the real outgoing curvature. No claim of continuous exclusion from a sampled polygon.

- Artifact 16436548661, charged-physical-4096.npz SHA256 c3ecec47013bd818d3b7362f5bf59541801c5cfc891c8580f17c8c095ea2482c.
- Artifact 16438672196, multiple-grid-4096.npz SHA256 22d901a514c65f1afca32ba843e561b05cb04510695ebb16569492703c8ec57b.
