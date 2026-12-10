# The whole height interval, including nearly collinear edges

Run 48611148950, [direct cover](../scripts/r940_use_a_uniform_speed_cover_to_follow_the_pole_image_of_each_actual_edge_over_all_candidate_heights.py) on [these four mouths](../computations/20261210-axial-pole-index-cover-without-any-determinant-division.json). For a polygon with vertices $A_i+T B_i$, set $M=\max|B_i|$. Every affine point on every segment moves at speed at most $M$ in the height parameter. If the actual point-segment minimum at the midpoint is $d$ and the interval width is $w$, every height therefore has distance at least $d-Mw/2$. Use the winding at the midpoint where this is strictly positive; otherwise subdivide. This addresses the [small determinant triples](2026-12-10-all-four-polar-translation-polygons-have-negative-midpoint-index-but-some-nearly-stationary-edges-need-a-distance-cover.md) directly.

|physical input|height floor|upper speed|accepted intervals|minimum cover margin|windings|
|---|---:|---:|---:|---:|---:|
|triple-turn-4096.npz|0.67396787|0.64644139|2|0.07962511|−1|
|free-head-4096.npz|1.09185878|0.77690281|1|0.23152173|−1|
|rolling-margin-4096.npz|1.21039958|0.75545951|1|0.28258524|−1|
|achieved-physical-4096.npz|1.45637261|0.72520675|1|0.35799411|−1|

Height ceiling 1.475. No unresolved interval on these four 4096-node polygons. These are floating point margins, not outward enclosures for the developed true mouth. In particular six sheets in the vertical projection are not enough. A different physical entrance or a change of sign structure is needed: the [positive pole degree](../results/R940-the-tangent-plane-translation-loop-at-any-pole-of-a-positive-radial-disk-has-local-degree-at-least-three-without-a-spatial-mirror.md) must be at least three. The preceding speed argument is exact irrespective of possible collinearity, including zero-length edges.
