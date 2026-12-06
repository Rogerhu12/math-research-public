# Pointwise common metrics for nine measured spindle surfaces and their time-resolved loads

Let the material manifold be compact and let the positive definite forms (I_t(x)) be jointly continuous in the material point and time. At fixed material coordinates, the best uniform relative error of a freely chosen smooth positive reference is the supremum of the pointwise optimal errors. To see the upper estimate, choose an error strictly above this supremum. At each point a reference form works with room to spare, uniformly in time by compactness. Extend this form as a constant matrix in a local coordinate chart. On a small neighborhood it still satisfies both strict bounds for every time. A smooth partition of unity combines finitely many such sections, since positive definiteness and both form inequalities are convex in the reference. The pointwise lower estimate follows by restriction. This statement concerns an infimum. The final smooth reference, once selected, must be held fixed for the prescribed approximation.

For positive matrices (A_i) at one fixed point, introduce (t=(1+\epsilon)/(1-\epsilon)). Writing the common comparison as

\[
 A_i\preceq Y\preceq t A_i\quad\text{for each }i
\]

makes it a four-variable convex problem for two-dimensional surfaces. The resulting reference is \(g=(1+t)Y/(2t)\), since \(Y/t\preceq A_i\preceq Y\) gives \(2g/(1+t)\preceq A_i\preceq 2tg/(1+t)\). Every (2\times2) positive-semidefinite inequality is one three-dimensional Lorentz constraint. A dual witness consists of positive-semidefinite (P_i,Q_i) with equal sums. The objective satisfies

\[
 t\ \ge\ \frac{\sum_i P_i:A_i}{\sum_i Q_i:A_i}.
\]

If a numerical dual has a small balance defect (R=\sum(P_i-Q_i)) after projecting its multipliers to the positive cone, adding (\mu I) to (P_0) and (R+\mu I) to (Q_0) restores balance for (\mu\ge\|R\|). A primal can likewise be repaired by shifting (Y) upward by the largest negative lower eigenvalue and recomputing the largest upper ratio. At a differentiable optimum the normalized matrices (P_i-tQ_i) give its response to a change of each material tensor. With several optima these loads describe the selected supporting comparison.

The [physical and material correction of the final two frames](R940-a-penultimate-material-registration-and-a-terminal-spatial-change-reduce-the-measured-obstruction-for-any-common-spindle-metric.md) has a complete all-time recovery. Run 47657720531, job 146107900580, checked all six jets at 26 original material points at each changed time, with maximum discrepancies (6.07\times10^{-13}) and (7.30\times10^{-13}). The new material derivative bound is .041319370 and the new spatial derivative bound is .014716753. The changed initial reference is preserved. Eleven intermediate times were checked in the full 70.422519-second run. The [complete source](../scripts/r940_restore_the_whole_spindle_movie_with_independent_material_and_spatial_corrections_at_the_two_controlling_positive_times.py) is blob `61d7c51e5f015961bd8cd09a20a0f05b516e0747`, with [physical and material parameters](../computations/registered-complete-physical-and-material-spindle-with-the-changed-initial-and-two-corrected-positive-times-20261206.json) at `ad8a19d601c194791db2d7ce5979fc18b2eb932a`. The verification artifact 15991097482 has 803 bytes, SHA-256 `7fdeb6823a17285e06bb9c582586656686412294dfb23c34936d79ec8a8ca87c`.

Run 47657965862, job 146108699589, solved all 2,233 of the eighteen-cone problems on the two retained full-domain quadratures, with zero new surface evaluations. Each problem used all nine tensors of this specific new movie. The greatest numerical primal–dual separation over the first and second quadratures was (3.18\times10^{-10}) and (4.65\times10^{-10}), respectively.

| Layout | Points | Maximum pointwise lower estimate | Maximum pointwise upper estimate | Controlling times | Material point |
|---|---:|---:|---:|---|---|
| First | 817 | .485232692640 | .485232692663 | 2 and 7 | (.8604830887, 6.1994462955) |
| Second | 1,416 | .483084514733 | .483084514853 | 2 and 7 | (.8700620958, 6.2565047420) |

The integers in the table are indices of the original nine time anchors. The second layout also has a pairwise lower estimate .48089499 from times 4 and 7. At another point the selected solution used three appreciable time loads, at indices 2, 7 and 1. The original artifact stores its pointwise matrices under `feasible_center` with a scalar normalization error. At each point multiply that stored matrix by \(1/(1-\epsilon^2)\) using the stored `upper_epsilon` to obtain the reference in the displayed relative-to-g convention. The primal and dual ratio, error values, time loads and material coordinates do not use this scaling. The pointwise comparison only covers the supplied points and times. The measurements do not give an upper bound on the complete motion or an interval-certified lower bound for its analytic tensors. All material correspondences belong to this one motion.

The [pointwise solver](../scripts/r940_enclose_the_best_common_positive_tensor_and_recover_the_time_resolved_metric_loads_at_every_paired_nine_frame_spindle_point.py) is blob `f66eb8c7decf000087f325f38c1b19f37297d962`. Artifact 15991471122 has 1,234,428 bytes, SHA-256 `b74c5e6b2ef615def39305a7cd45812e57f65b04063173d6357cc53b6a07202c`, and stores the original nine matrices, primal references, dual loads and both objective estimates at each measured point.
