# First axial sweep of the translation at a putative pole

Run 48610326238, [height scan](../scripts/r940_test_all_axial_pole_heights_between_the_signed_area_floor_and_the_real_enclosing_radius.py) and [four real inputs](../computations/20261210-axial-height-intervals-of-the-polar-origin-between-contact-radii.json). Use the [necessary degree at the north point](../results/R940-the-tangent-plane-translation-loop-at-any-pole-of-a-positive-radial-disk-has-local-degree-at-least-three-without-a-spatial-mirror.md). In the two-mirror geometry the candidate origin is $(0,0,T)$ with $T$ above the floor $h+A_h/S_h$ and at most 1.475. Project onto the two horizontal axes with a positive quarter-coordinate rotation. Each polygon vertex is affine in $T$. An edge can hit zero only if the quadratic determinant of its ends vanishes and the dot product is nonpositive.

|4096 input|height floor|midpoint index|midpoint distance|very small determinant triples|
|--|--:|--:|--:|--:|
|triple-turn-4096.npz|0.67396787|-1|0.23724760|1044|
|free-head-4096.npz|1.09185878|-1|0.38035348|188|
|rolling-margin-4096.npz|1.21039958|-1|0.38253269|208|
|achieved-physical-4096.npz|1.45637261|-1|0.36474846|0|

No splitting event was detected by the retained quadratics, and every 1024 and 2048 subsample also gives midpoint index −1, short of three. The algorithm skips coefficient triples below 2e−15, so this is **not** a whole-interval exclusion. Use the maximum vertex velocity and the actual minimum polygonal distance to cover the full height intervals without dividing by a determinant. Even that requires separate allowance for true curve uncertainty.
