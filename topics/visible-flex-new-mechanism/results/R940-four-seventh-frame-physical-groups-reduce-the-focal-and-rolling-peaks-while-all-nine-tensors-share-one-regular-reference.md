# A seventh-time spatial correction constrained by nine actual material tensors

Start from the [unit positive-time motion](R940-the-complete-positive-time-spindle-step-reduces-the-nine-frame-error-for-one-regular-reference-on-both-material-meshes.md). At each active material point all nine measured tensors are whitened in the same frame. Eight remain fixed in this spatial step. The seventh has increment \(D A_7[c]\), obtained by differentiating its true ambient deformation in its original material coordinates. A candidate ratio \(T>1\) is fixed within each finite model. Three independent entries of \(Y\) at each point and a common slack \(s\) enforce the two cones
\[
 Y+sI-(A_j+D A_j[c])\succeq0,\qquad
 T(A_j+D A_j[c])+sI-Y\succeq0.
\]
Each is a Lorentz cone in dimension three. The model also includes both actual principal curvatures, all retained active focal neighborhoods and four first-order area constraints. A compact displacement is specified by a common sum of scalar functions times fixed spatial directions. The candidate is tested by actually composing its spatial two-jet with every retained surface two-jet, rebuilding the nine-input intrinsic reference, and checking both ordered rolling clouds.

Run 47660917487, job 146118001030, fit 192 spatial directions from 26 material-metric neighborhoods and 28 physical curvature neighborhoods. The model had 572 different material sites, 2,102 variables and 37,393 rows. Its primal and dual residuals were \(1.50\,10^{-13}\) and \(1.08\,10^{-11}\). At unit amplitude 97 nonzero controls reduced the six-layout curvature peak from 3.145923813 to 2.991923786. The two complete material-grid errors, measured against a single regular spatial reference for each motion, dropped from .457880179/.456368574 to .453270303/.453239229. The first ordered rolling inverse radius dropped from 3.013410503 to 2.887145668. The second was 2.846560690. The physical and material quadrature layouts are both included in these clouds.

Run 47661407190, job 146119539303, resumed from these actual arrays and enforced the accumulated four-rule area change. Three fresh physical groups were accepted at amplitudes .43, 1 and 1. Their respective global spatial differential bounds were .006850, .007191 and .000469. The first group's bound was .057298. The four groups occur in this order. They affect a time neighborhood of anchor 7, vanish exactly at its neighboring anchors, and leave the actual initial embedding unchanged. Their compact supports are clipped using the moving true cap and open waist collars.

| Seventh-time quantity | Final value |
|---|---:|
| Maximum \(|\kappa|\), physical shell | 2.814095320 |
| Maximum \(|\kappa|\), union of all six measured layouts | 2.814232381 |
| Maximum error against the regular nine-time reference, 817 and 1,416 points | .453239308 / .453239169 |
| First ordered inverse-radius peak and signed penetration | 2.774978402 / \(-7.64\,10^{-9}\) |
| Other ordered inverse-radius peak and signed penetration | 2.834879262 / \(2.78863\,10^{-6}\) |
| Registered relative areas, two quadratures | \(-.0003491324\) / \(+.0009482658\) |
| Other material sampling of the same physical areas | \(-.0003942577\) / \(+.0009533119\) |

The two area rules even give different signs. These values cannot establish an exact area match. At the prescribed sufficient radius .356055 the second rolling test still has positive penetration. The final two differently balanced models produced less than .00014 further curvature decrease and less than \(3\,10^{-8}\) further change in the global measured metric objective; neither was added to the recorded four-group motion.

[Four-group motion definition](../computations/registered-complete-spindle-with-four-sequential-seventh-frame-physical-updates-and-a-fixed-nine-time-intrinsic-metric-20261206.json), blob b5655ea45ec285626bf8b16bef91431c1040ddef. [Continuous-time two-jet evaluator](../scripts/r940_restore_the_nine_time_spindle_with_all_compact_seventh_frame_fields_fitted_to_the_common_tensors_and_signed_curvatures.py), blob a10291592f455ce7aed40d0917eb3d650e4ac253. The first actual return is artifact 15992780991, 4,581,739 bytes, SHA-256 00667fea506c1fb2d0046726f06e419b9fb7ca1039199c1db064dcc416b5b73e. The three subsequent groups, all final layouts and the final common metrics are in artifact 15993255181, 6,553,109 bytes, SHA-256 954aa83508d92d13ce5419bd4a3d17780012c9ee349be3c38deee9204abcf1d0. [Conic model](../scripts/r940_fit_a_real_penultimate_spindle_map_by_local_positive_tensor_cones_for_all_nine_frames_and_signed_focal_constraints.py) and [cumulative physical correction](../scripts/r940_continue_the_common_reference_and_focal_shape_constraints_on_the_actual_seventh_spindle_with_control_of_all_accumulated_area_changes.py).
