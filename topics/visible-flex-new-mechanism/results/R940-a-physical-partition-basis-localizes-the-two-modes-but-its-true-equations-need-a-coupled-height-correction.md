# R940 — A new physical partition basis accepts 89 mode-localization steps, but its final true ODE still needs a coupled height correction

## Status and the exact new input

This is a numerical continuation result, not a flat-tail kernel or a nonlinear isometry. It concerns a genuinely changed outer profile and the finite physical Morse-prefix targets from [the preceding result](R940-physical-morse-prefix-joins-give-new-polar-cut-lines-and-the-first-localization-retains-no-matched-improvement.md).

The source is scripts/r940_project_true_two_mode_equalities_while_changing_a_smooth_partition_of_the_outer_profile.py, blob c0b49b0d4b74c2476cf7e94f1102a96bbd0f8f79. The configuration is computations/20261209-equality-projected-physical-outer-profile-and-finite-morse-lines.json, blob f94afb7a30adfbaab06c3f652bba1b66c8ddc39d. They retain the frozen regular-polar baseline and replace the previously unsuccessful separated outer bells by twelve values of a smooth partition of unity. There are also nine actual platform controls. All 21 controls alter the real normal-slope profile.

On each outer knot interval, a continuous piecewise linear interpolant is rounded with the C-infinity primitive of S(t). Its normalized transition has derivative at most 10/9 and all derivatives vanish at the knots. Shared-knot values are explicitly assigned once. This permits a broad almost linear change of the falling profile without the earlier bell-by-bell derivative oscillations.

The two targets are

\[
p_2/f_2=4.0012617001434357,\qquad
p_3/f_3=9.007573582022148.
\]

They come from the actual finite physical Morse-prefix computation. Neither the printed digits nor agreement between finite terminal depths proves an infinite-tail boundary condition.

## Actual accepted steps and independent output

The working equations use the self-adjoint state V=f/r^m and Z=w r^(2m-1)V_y, where y=log r and m=j². Each working transfer panel is the exact exponential for its frozen coefficient. Analytic derivatives are propagated through the panels. Before accepting a physical descent, the source projects both numerical boundary equations and checks the physical inequalities.

The calculation accepted 89 actual updates, including its physical seed and the three 1024/2048/4096-panel stages. It did not replay or relabel the preceding failed 21-bell run.

| Quantity | Actual new-target start | Actual final independent evaluation |
|---|---:|---:|
| Cut height / incoming height, j=2 | 22.2842556224 | 22.8437406760 |
| Cut height / incoming height, j=3 | 31.4992423269 | 26.6736578989 |
| Integrated lid height | 2.50899797739 | 2.54999999439 |
| Maximum sampled normal slope | — | .999949988108 |
| Maximum sampled meridian curvature | — | 2.70547853983 |
| Maximum sampled parallel curvature | — | 2.28683881847 |
| Minimum sampled platform normal slope | — | .963042929828 |

The j=3 outer amplitude is lower, while j=2 is slightly higher. Neither amplitude is small enough, by itself, to address the physical derivative price of the very short flat tail.

The final 4096-panel working equations have residuals of order 1e-13. The independent variable-coefficient DOP853 equations do not:

\[
(2.9666732334\,10^{-7},\,-1.7761572785\,10^{-5})
\]

with maximum step divided by 512, and

\[
(2.9669539566\,10^{-7},\,-1.7764189777\,10^{-5})
\]

with maximum step divided by 1024. This agreement exposes a real discretization residual of the working transfer. It is not a passed exact matching test.

The final correction attempted in that source used only the two modal normals. Its line search also enforced the nearly active height cap 2.55. The returned state therefore retains a substantial second residual. The two-row true-ODE Jacobian has singular values approximately 1570.14695 and .76135254; its rank alone does not remove the active geometric constraint.

The diameter number 3.46132714308 printed by the source is conditional on the continuous geometric hypotheses of [the sharper closure class](R940-the-regular-polar-lid-has-a-whole-normal-pipe-and-a-sharper-closure-frees-its-outer-curvature-budget.md). This calculation only checks sampled physical inequalities. It does not transfer the earlier whole-lid certificate to these 89 changed controls.

## Unique continuation of the returned world

The returned 21 coefficients are frozen in computations/20261209-coupled-true-lines-and-height-on-the-actual-89th-polar-profile.json. The new script r940_couple_the_true_mode_lines_and_height_on_the_actual_89th_polar_profile.py starts directly at them.

It evaluates the true variational ODE and the complete height derivative together. Each proposed correction solves three simultaneous linearized equations: both true boundary residuals and height 2.549. The physical normal-slope and curvature constraints remain in the step. This reserves actual height room instead of relying on a two-equation Newton step at an active upper bound. The final calculation independently reevaluates the ODE with smaller steps and prices the complete radial mode fields, including the cut values after whole-field normalization.

This new native calculation is a continuation, not evidence of success before it returns. Infinite-tail matching, directed continuous geometry of the new lid, all-angular inversion, a finite nonlinear family, the common frozen metric and the requested macroscopic displacement remain open.

## Reproducibility receipt

Actual trigger: 1d8968f9f1b468eeb38a8c124f6658b688f500c4.

- Native run 48324272499, job 148374975604, successful execution.
- Artifact 16297385545, 477058 bytes, archive SHA-256 09497452170dc22671fb9213f82a5351bfa368cab6bd3f7d50495847f90f090d.
- Configuration SHA-256 719f411853eda93f56f5d72c6d3d8ad77d179104454ec7d502e5e359714eb98a.
- Summary SHA-256 7357f3e186ae3c41541b15f2076da4f26c3242cdfe540d5a58944595c69e57c0.
- Actual profile NPZ: 454559 bytes, SHA-256 82c146f885d46271e44776151884e5fd7ca373600fec97cc8609e5ac62cefc13.
- Actual execution time 315.346766981 seconds.

The native receipt checks each source/config blob against the triggering git tree. Re-creatable numerical outputs remain in the native artifact, not in the repository.
