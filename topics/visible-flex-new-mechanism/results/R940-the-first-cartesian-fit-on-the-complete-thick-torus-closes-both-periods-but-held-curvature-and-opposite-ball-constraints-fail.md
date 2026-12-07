# The first Cartesian fit on the complete torus closes both periods, with remaining metric and thickness errors

The [complete shear-and-offset family](R940-a-complete-thick-torus-has-simultaneous-visible-and-material-motion-after-a-shear-of-its-convex-meridian-cores.md) supplies genuine doubly periodic material positions and two-jets. This experiment keeps its actual initial metric fixed. It adds a periodic three-component displacement to the entire object at eight positive phases. The 135 real coefficients at each phase multiply angular Fourier modes in the world spine angle and in the meridian angle about horizontal radius 2.28. All first and second spatial derivatives are obtained by the chain rule on the actual surface. Quintic time interpolation supplies the independent 33-time evaluations.

The weighted log-eigenvalue loss includes a quartic penalty. Its directional derivative at a true nonzero phase agreed with the independent centered difference to 2.993e−11. Each trust subproblem includes the active signed focal inequalities and ordinary and opposing ball inequalities, plus actual terminal marks and projected width. Six updates per phase were accepted on the fitting grids. The archive retains the 48 updates and their finite linear residuals, the complete physical coefficients, measured held fields, and all 33 independent time records.

| Held measurement | Starting field | Recovered field |
| --- | ---: | ---: |
| Maximum relative Gram error | 10.022602 | 9.743658 |
| Maximum absolute logarithmic stretch of the Gram tensor | 2.399948 | 2.374316 |
| Mean weighted loss across 33 times | .5691941 | .4363028 |
| Terminal minimum/maximum relative eigenvalue | .1403718 / 11.022602 | .1848851 / 10.743658 |
| Terminal maximum absolute principal curvature | .956733 | 1.188387 |
| Terminal registered opposite-mark chord | 2.317562 | 2.200814 |
| Terminal width in the registered world direction | 11.177082 | 11.084454 |

The working ball radius was .992. The final held normalized ball residual is −.3461009, and the held focal value 1.188387 exceeds its allowed reciprocal radius. Thus the fitted object violates the sampled geometry requirements while retaining a large metric residual. The original family's continuous thickness proof applies to the original geometry. These results terminate the present fixed-basis fit.

Native run 47879307010, job 146839434064, artifact 16087925220, 2,347,242 bytes, SHA256 c8eac6e615a2c4cc40c4c84fc781b894dd22b070ef13f7727937c28628d1228f. Source 1fefb11e6182e7ceba223f4dde47c3bfc9831a06, blob e10a8014fa4b2896914c6a1899f3a304a807fc5d.

[Full spatial fit and held measurements](../scripts/r940_solve_both_periods_of_the_closed_rolling_torus_with_a_full_world_field_and_the_metric_curvature_ball_and_motion_constraints.py)
