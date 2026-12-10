# A material circuit of length 20.5 between rigid openings

Numerical evidence, [script](../scripts/r940_physical_repair_of_the_four_normal_ball_gaps_on_a_closed_material_ribbon.cjs) and [parameters](../computations/20261210-two-rigid-flaps-and-the-whole-flat-rolling-circuit.json) for run 48674816586, importing the [moving-ruling integrator](../scripts/r940_close_the_actual_flat_material_strip_around_the_scaled_moving_roll_by_changing_rulings.cjs). The flaps are the [two bare planes](../results/R940-a-mixed-difference-of-body-moments-detects-image-motion-on-two-flat-openings-without-assumptions-on-the-lids.md) before choosing any graph. The period, directrix, vertices, sweep endpoints $-4.11,3.89$ and initial return shape differ from the [scaled long circuit](./2026-12-10-the-physical-return-is-moved-to-avoid-forced-four-ball-shortcuts.md). Use the six closing conditions with the actual smoothed curvature. Mean centerline coefficients are tapered on both ends of each arc. The terminal pose is solved afresh after interpolation. The construction is reflection-based on the bare return only.

With 57, 113 and 225 phases no additional wall-repair iterations were requested by the incoming guards. At 225 phases the largest position and frame closure residual is $3.14\cdot10^{-14}$, peak return curvature 1.060134, and smallest reported opposite-center radius .944152. The open initial diameter sample is 8.11086 and the corresponding inner-center requirement at radius .89 is 8.68459. The preliminary contact sample and diameter include the still uncovered edges, but there is no candidate closed initial diameter from these data.

A separate 452-label check across 76 phases gives 840175 applicable four-ball comparisons with maximum alternate chord divided by the upper path bound .874315. There is no measured conflict there. No inference for missing cap labels is available from this test. The two rigid patches leave the independent image witness available on any future completion with strict margins. One need not keep this particular return when attaching the two disks.

Generated outputs, run artifact 16468487000 with SHA-256 3c080f61555c0cd2d236a05cbaf62a37b17e82abb80861209ef0b3a5a13fe187. Individual JSON files by SHA-256

- `before.json` 98689990a1864cf4df210fda4a8f9c1eae4d45f946c7f4c1096ccc3877b18ef5
- `wall-0.json` 5219fb42acf738e1a2ab39e038e2b98e22d45f102f5117bbd157bd05acfac541
- `wall-1.json` 5f742ccc09d4dc18cd4afecdfcef516c829e55db28839d9572f89b4b8bf9bbf4
- `wall-2.json` 50cecb0fd57ad8184b7df6580160200218a644d561b475f8eaaa0e5b8527909e
