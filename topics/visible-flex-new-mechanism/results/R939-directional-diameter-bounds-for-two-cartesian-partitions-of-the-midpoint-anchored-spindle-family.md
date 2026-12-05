# Directional diameter bounds for the two Cartesian partitions of the midpoint-anchored spindle family

Run [47502187220](https://github.com/Rogerhu12/math-research-public/actions/runs/47502187220) certifies the complete first and last images of the two accepted steps of [47501397883](../notes/2026-12-05-47501397883-two-cartesian-partitions-improve-both-independent-spindle-fields-at-the-unchanged-physical-midpoint.md). Both steps preserve the same physical middle frame and both original hard pole marks. The complete initial diameter is less than 7.142620, the complete final diameter is greater than 8.284983, and the same two frames satisfy
\[
\delta_E>0.571182,\qquad \delta_{\rm mat}>2.288903>0.3D_0+0.146117.
\]
These are bounds for the continuous surfaces. No reach hypothesis enters the diameter estimate.

For a signed direction \(d\), suppose the old image has support at most \(H\). Its deformation is \(x+\sum_i w_i(x)[b_i+A_i(x-c_i)]\), with nonnegative weights of sum at most one. The support of an active term is contained in \(|x-c_i|\le R_i\). The displaced point is a convex combination of the unchanged point and the individual affine images. Consequently its support is bounded by
\[
\max\left(H,\ \max_i\min\{H+d\cdot b_i+R_i|A_i^Td|,\ d\cdot(c_i+b_i)+R_i|d+A_i^Td|\}\right).
\]
This applies separately to each signed direction. The first term retains the global old support, the second the full spatial support of the active term. Both bounds use the same displacement and the same original point. The two rounds are composed in the order in which the physical movie was changed.

The calculation recovers 6,338 signed directional supports from the original enclosed continuous patches, with the old atlas edge error and the full earlier changes included. The two Cartesian partitions could move initial points by as much as 0.01963425 and 0.02268029, respectively. Propagating directional supports and using the same angular covering gives \(D_0<7.142619065\). At the final frame the corresponding displacement ceilings are 0.01902676 and 0.01807118. Subtracting twice these ceilings from the prior lower diameter gives \(D_1>8.2849839831\). Any rigid motion preserves diameter, and Hausdorff distance \(d\) changes diameter by at most \(2d\). The hard-pole separation witness is preserved by both partitions. The previously proved radius-.716 two-sided balls within and between the two hard caps also transfer, since the entire deformation support misses the caps. Global all-time thickness and the fixed-metric tolerance remain open.

Official job 145618461090, trigger 74d22dfd07027c74c843e6ec6837941d8b7a0dd4, source scripts/r939_enclose_the_initial_diameter_through_local_cartesian_partitions_without_charging_every_direction_the_global_displacement.py at blob f99a46a7b4065436172cee58fe2c3c40541530c5, config SHA-256 bb32418ae97daa04fe07f0cc77b825dde9819f632e7efa6c3b16109ccf64c40a. Numerical wall time including import was 7.539542816 seconds. Artifact 15924873874 contains the signed support table and summary, 60,542 bytes, SHA-256 fc2b7261a47ed0b2e694baf1397737733c0a66108e852978c66d7f43aef599dc. Summary SHA-256 7e6c013fad45a8bb0c9089609dd7ac08e38ede3a33885eb23ca84c98a65271c1.
