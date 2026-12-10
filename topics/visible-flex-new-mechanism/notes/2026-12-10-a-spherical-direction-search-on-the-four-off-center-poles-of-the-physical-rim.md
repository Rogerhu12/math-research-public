# Linear flux tests on the four displaced poles

Numerical evidence. Use the [script](../scripts/r940_use_the_whole_linear_flux_and_sorted_height_test_at_all_remaining_displaced_poles_of_the_true_ring.py) and [parameters](../computations/20261210-all-critical-height-cuts-on-the-original-nonmirror-boundary-poles.json) for run 48644139231. The [sorted critical levels](../results/R940-sorting-the-critical-support-vectors-and-a-single-linear-flux-cut-on-the-normal-sphere-at-any-displaced-pole.md) give necessary conditions for the whole candidate polar normal, across the successive critical distances to the same point. The two signs of the horizontal shift are kept separately. The earlier direction probe was unresolved on the positive side.

|candidate pole|crossings|tries|deepest subdivision|extra cuts|flux cuts|remaining|
|--|--:|--:|--:|--:|--:|--:|
|(-0.99, 0, 1.35)|16|82|3|49|30|0|
|(0.99, 0, 1.35)|16|82|3|49|30|0|
|(-0.99, 0, 1.465)|16|90|3|51|30|0|
|(0.99, 0, 1.465)|16|90|3|51|30|0|

No later rank cut was needed in these four searches. Neither the sampled input curves nor all pole positions are certified by this test. The four points are a finite screen and these exclusions should not be applied after changing the shoulder. Result SHA-256 1e9fcd620bb62a2bef9632401c304e8b5f7710504aaec79eac9f94f358b30ab3.
