# Two true diameter supports allow nine joint steps on the complete registered torus

The initial shape, both later displacement coefficient sets, and the common material tensor were varied together. The input was the closed equiareal torus with both material marks registered by its Hamiltonian map. It is the input for which reach, initial diameter, endpoint image change and material change were proved in [the whole-area construction](R940-a-complete-visible-thick-torus-preserves-one-material-area-form-and-both-opposite-marks-throughout-its-motion.md). The new coefficients change its physical shape.

The first calculation, 47882493796, reported `PrimalInfeasible`. Its projected terminal width used only the stations selected for training. Those widths were 9.124649 and 8.92257 on the two layouts, while two actual surface supports give 10.17962249. The selected width imposed a false failure already at zero step. This calculation provides no infeasibility conclusion. Its job 146850676280 retained artifact 16087297692, 1348119 bytes, SHA-256 `880bdfabd78031eac1efa70aac612a7405e7c110e705b86bb1753b45ba635d4c`.

The corrected calculation carries both true support points through every physical field and its Jacobian. It uses full matrix Loewner cones for all eigen-directions, two signed curvature and ball constraints, an initial diameter bound 9.92, working radius .992, an initial minus terminal marked chord requirement .6 times the diameter bound, and a terminal image width exceeding the bound by .035. No terminal diameter ceiling was imposed. The common tensor used 13 smooth coefficient modes and a positive matrix exponential. The derivative including both shape and common tensor agreed with finite differences to 8.96e-11.

| Observed quantity | Initial | Nine accepted steps |
| --- | ---: | ---: |
| Training maximum absolute relative log eigenvalue | 1.4643794 | 1.14121148 |
| Independent 33-time and material layout, same maximum | 1.50824090 | 1.59516467 |
| Independent root mean square log error | .50710319 | .52807662 |

The last training geometry slack was 5.084e-6. Eight subproblems reported Solved and one AlmostSolved. Their recomputed full residuals were at most 5.12e-8. Held-out measurements gave maximum absolute principal curvature 1.51736184, normalized ball slack −.10257510, and focal slack −.50522295. The measured initial diameter was 9.9199152, terminal support width 10.82061937, and initial and terminal marked chords 8.07125145 and 2.09289222. The trained family fails the independent geometry and metric tests. These sampled values do not establish a full-time tube, the prescribed metric, or an obstruction for unrestricted torus families.

The corrected source is [the two-support implementation](../scripts/r940_enforce_the_terminal_diameter_with_two_true_support_points_independent_of_training_station_selection_in_the_whole_free_torus.py). Its commit was `42ed119636fafc54120a6ac490b8ea66d4765766`, blob `b16c3badd3bf40c7e2b4915ee9005e0635bdd6b3`. Trigger `f00ec06bbece70b4be54629a18b3a60bf7f6a31b` ran as 47884072756, job 146856285022, 310.45 scientific seconds. Artifact 16088842398, 1433089 bytes, SHA-256 `609355188f4a59005d8230153739212deef5c587c8fc46df92ff054ccd40da24`, retains the inferred tensor and the actual physical coefficients.
