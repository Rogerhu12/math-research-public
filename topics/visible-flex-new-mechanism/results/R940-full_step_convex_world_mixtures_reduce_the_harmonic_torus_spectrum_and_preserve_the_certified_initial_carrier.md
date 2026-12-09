# Full-step convex world mixtures on the harmonic torus

The [complete initial torus](R940-the_complete_initial_world_of_the_jointly_scaled_harmonic_torus_is_embedded_and_meets_the_required_reach.md) remains exactly fixed. At each selected time the trial chooses one convex combination of twenty whole spatial displacement fields and the unperturbed section. The fields include cyclic shifts of the periodic control net, signed symmetric Cartesian affine changes, and an integral high-frequency correction. The weights are shared by all material locations at that time. The physical scale is the [preceding squared-scale interpolation](R940-continuous_world_scales_reduce_the_geometric_excess_of_the_six_section_harmonic_torus_under_exact_full_tensor_constraints.md) followed by multiplication by $1+(3/128)\min(64t,1)$. This factor is one initially and acts on the true physical world. A single complete normalized SPD tensor over the material torus can also change under the constraints.

For a convex combination of physical tangents $T=\sum_i w_iT_i$, and any anchor $\bar T$, the entire squared tangent map obeys
$$
 \bar T T^T+T\bar T^T-\bar T\bar T^T\preceq TT^T
 \preceq \sum_i w_iT_iT_i^T .
$$
The lower remainder is $(T-\bar T)(T-\bar T)^T$. The upper remainder is the weighted covariance of the candidate tangents. Both enclosing matrices are affine in the physical weights. For a fixed $\varepsilon$, requiring the lower matrix above $(1-\varepsilon)M$ and the upper one below $(1+\varepsilon)M$ gives sufficient convex constraints on both the physical section and its common comparison tensor. These finite-step inequalities apply before rounding the control net. The actual rounded worlds and their complete spectral values were evaluated independently. Curvature and distant-ball gradients supplied separate physical constraints and each resulting finite trial was repriced.

| Step / 256 | Proper / $D_0$ above | Improper / $D_0$ above | Absolute image gap above | Independent lower / upper eigenvalues | Focal | Ordered ball |
|---|---:|---:|---:|---:|---:|---:|
| 0 | .32882687 | .36678954 | .10671088 | .51448396 / 1.57192523 | .98982614 | .98927934 |
| 16 | .32809070 | .36753726 | .10598691 | .51448396 / 1.56630340 | .98982614 | .98927934 |
| 64 | .32589203 | .36979275 | .10390244 | .51448396 / 1.55010217 | .98982614 | .98927934 |
| 128 | .32298393 | .37282767 | .10132796 | .51448396 / 1.52935701 | .98982614 | .98927934 |
| 256 | .31725187 | .37898470 | .09695768 | .51448396 / 1.52664579 | .98982614 | .98927934 |

All five have $D_0\le11224846/4194304$. Their initial positions agree exactly with the certified embedded thick initial surface. Compared with the zero mixture the full mixture lowers the independently measured spectral peak while retaining strict endpoint motion in both orthogonal components, a positive absolute image discrepancy and finite contact ratios below one. The full material tensor is uniformly positive by the nonnegative spline basis and the component control bounds. Continuous curvature, injectivity and the double-normal distance away from the initial time require separate directed coverage. The observed common metric error remains far above one part per million.

[World simplex, both matrix enclosures and directed endpoint checks](../scripts/r940_move_a_single_convex_combination_of_actual_world_tori_at_each_time_and_bound_the_entire_material_gram_on_both_sides_before_the_finite_step.py), blob 0dafa70f0a254f34e1c247be21726850dcc7fa4e. Run 48326208282, job 148381895896, artifact 16297495332, 884,397 bytes, SHA-256 2098aa87949c794d883dd8aff0223b634a80ad6c255c6b1ce60439a2f6175221.

## Seven complete time intervals

On time intervals 0, 23, 74, 105, 271, 327 and 331 a dyadic lower bound on the physical scale sets one sufficient raw radius per interval. The convex time blend covers both endpoint control nets. The two signed focal matrices use the same elevated Bernstein weights for the lower tangent matrix and the projected covariant second derivatives. All 6,699 material patches per interval passed. The short-path and separated-chord bounds covered every material pair. In total 169,373 focal boxes, 4,744,630 hierarchy visits and 5,030,296 fine pair visits left zero open boxes of either kind. These seven windows include both end intervals, internal contact peaks and the largest second-control-difference change.

The first startup, run 48327810570, stopped before completing any interval because a norm upper bound passed a zero lower endpoint to a strictly positive square-root routine. [The corrected interval source](../scripts/r940_certify_actual_dynamic_slabs_of_the_full_step_harmonic_torus_using_correlated_covariant_bernstein_focal_matrices_and_global_double_normal_bounds.py) handles the squared upper endpoint directly, blob 144b1257608ca59eadeaf87d3903ebafef226051. Run 48328717732, job 148390899265, artifact 16295459121 (1167 bytes), SHA-256 eb79db43cfdf496681f6dd1a71e98232378368a97ef91a914c084c688c2524af.

## Closure of the remaining time domain

The [continuation on the complement](../scripts/r940_cover_every_remaining_time_interval_of_the_accepted_global_harmonic_torus_after_the_seven_directed_focal_and_double_normal_slabs.py) verified the prior proof hash and its zero remainders, then processed exactly the other 325 closed intervals. It recorded 2,970,073 more focal boxes, 97,681,683 material block pairs and 16,629,974 fine pair visits. The final focal and pair files both have zero entries. Together the two disjoint computations cover all 332 intervals, including both physical endpoints and every intermediate spatial section. The previously verified diameter and terminal motion bounds apply to this identical world.

Thus the full-step family is a continuous family of closed embedded $C^2$ material tori with $\mathrm{reach}(F_t)\ge11224846/41943040\ge D_0/10$ for every $t$. The same terminal time has material motion greater than $0.31725187D_0$ over both orthogonal components and absolute image discrepancy greater than $0.09695768$. Its [complete endpoint areas](R940-complete-endpoint-areas-quantify-the-global-metric-error-of-the-full-step-harmonic-world-and-determine-a-new-equal-area-torus.md) obstruct a one-ppm common metric for every material registration. The equal-area family in that report is a different physical body.

Run 48329693463, job 148394416435, artifact 16297423610 (10,078 bytes), SHA-256 7e6423e08b7f91d4bf8784da68cdde4eb897365ad439129dca59d8277b092114, configuration commit d312525763688669f90e58528def960a5d999c88.
