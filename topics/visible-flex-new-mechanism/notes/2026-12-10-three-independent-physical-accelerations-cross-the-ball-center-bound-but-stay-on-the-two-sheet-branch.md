# Positive rolling margin at a new actual mouth, still on the wrong sheet

Run 48602639339, [three independent cells](../scripts/r940_release_all_leading_bernstein_accelerations_and_insert_exact_waist_knots_before_the_terminal_height_solve.py) at [these settings](../computations/20261210-release-all-three-actual-curvature-bands-and-the-new-turn-controls.json). Insert ten angular knots into the actual [preceding waist](2026-12-10-true-rolling-center-debit-versus-a-fixed-coefficient-on-the-two-band-solve.md) and elevate the leading acceleration to degree seven. Preserve the incoming value in the next cell and the final zero across all trials. Release both initial lengths, fourteen initial acceleration controls in addition to the last cell and all available turn controls. The optimization prices .37 times the two horizontal moments with H=1.47; the independent figure below uses [the physical coefficient](../results/R940-the-horizontal-moment-debit-is-sharpened-by-the-center-of-the-interior-tangent-ball.md) at H=1.475.

|size|first two focal|last focal|physical c|physical margin|
|---:|---:|---:|---:|---:|
|512|0.96237372|0.95510429|0.27784097|0.52328336|
|896|0.96218286|0.95519147|0.27799235|0.52696537|
|2048|0.96218468|0.95518478|0.27799235|0.53333070|
|4096|0.96218476|0.95518401|0.27799235|0.53444192|

Controls fixed after 896. At 4096, intercepts 1.43087299 and .54587299 at the waist, terminal J=1.07818649 and slope .14883410, radius at sampled nodes below 1.449146. The six affine checks at 1932 one-sided level ends have no deficit (intervals narrower than 1e−13 skipped). However the vertical polygon winds only twice, with nearest vertex .459068 from the pole value. A negative quarter test has clearance .000010232. Even setting that aside, the [two-sheet length restriction](../results/R940-the-pole-uses-two-sheets-so-each-mirror-that-needs-an-interior-unit-crossing-costs-another-pair.md) permits at most .13563 on the long mirror at this entry, against .356938 required. This comparison is a finite prediction; the remedy pursued is a change in the actual projected covering count. Artifact 16433725602, free-head-4096.npz SHA256 a56f29cdb52e5e6d59b2846c9309cc72ea9cc622791fb95908c9c2be77b4c5a6.
