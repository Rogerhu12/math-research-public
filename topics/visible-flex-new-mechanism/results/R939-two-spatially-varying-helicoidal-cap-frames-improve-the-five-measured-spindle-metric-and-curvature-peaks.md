# Two spatially varying helicoidal cap frames improve the five measured spindle metric and curvature peaks

The experiment retained the same induced initial metric on the material sphere from run 475538 and both prescribed moving spherical-metric caps. It started from the southern quarter-step of [the preceding rim-frame experiment](2026-12-05-47559536892-the-full-rim-frame-recovers-the-helicoidal-spindle-caps-but-none-of-thirty-sleeve-trials-improves-all-five-layouts.md). Its five-layout maxima were 0.199934644163 for the relative metric error, 1.742860271 for the absolute principal curvature and +0.023325561 for the opposed ball-center defect at radius 0.716. The earlier accepted world had corresponding values 0.199862270, 1.81099469, +0.023325561.

## Spatial changes and finite metric test

Each end has two extensions of the same analytic cap motion, with different radial saturation profiles. The actual donor and initial surface in a sleeve are (H_t,H_0,F_0). We used `Y=H_t+L(F_0-H_0)`, where the rotation field maps the full tangent pair of the initial donor to its time-dependent counterpart before pulling both back by the same material map. This supplies four spatial fields with the full derivative identity `dY=L dF_0+(dL)(F_0-H_0)`. The program measured that identity on all five layouts before constructing the model. In the interior these extensions can have large metric errors. The finite update uses the differences from the restored actual surface, with smooth transition factors and 33 additional Cartesian coefficients. All corrections vanish on the preserved hard caps and at the initial time.

For the 37 physical variables the model tested 4,934 complete two-dimensional metric tensors, linearized bends and opposed ball pairs. Its upper matrix bound was the finite Schur constraint, and the lower bound used the affine minorant of the true tangent Gram matrix at the restored world. The saved matrix has 91,010 rows. Clarabel returned `Solved` after 46 iterations in 5.606 seconds. Its predicted metric, curvature and ball values were 0.19980962, 1.59561642 and +0.02412865. The physical acceptance criterion compared complete layouts at eight amplitudes, weighting their three maxima by 1, 0.13 and 1.2. This criterion differs from the monotone test in the rim-frame run.

| Layout | Relative metric error | Maximum absolute curvature | Opposed-center defect |
| --- | ---: | ---: | ---: |
| 0 | 0.198819414 | 1.625621480 | +0.023228863 |
| 1 | 0.198912313 | 1.645716283 | +0.022289118 |
| 2 | 0.199131057 | 1.621055337 | +0.023137953 |
| 3 | 0.198939616 | 1.615875859 | +0.023273181 |
| 4 | 0.199162452 | 1.653100015 | +0.023065101 |

The selected amplitude 0.42 improved all three maxima over both earlier worlds. The smallest metric error among the eight measured amplitudes was 0.198990142 at 0.055, where the curvature was 1.72632486. The maximum-curvature value 1.653100015 on the selected world exceeds 1/0.716 and the positive opposed-center defect also violates the target normal tube. The measured material error is still far above one part per million. The measurements use five observed layouts. Continuous bounds on the free part, its joins and the material error remain open. The complete hard caps retain their own independently proved metric and normal-ball results.

## Reproduction

[Run 47561066773](https://github.com/Rogerhu12/math-research-public/actions/runs/47561066773), job 145802215430, completed in 94.368 seconds inside the executable receipt. Commit `b9167d5a776c381bf5104b051380c814141573a0` triggered the experiment. The [source](../scripts/r939_transport_the_actual_initial_displacement_by_a_full_helicoidal_donor_frame_and_solve_finite_spindle_metric_bands.py) has Git blob `ae85b2610f0108c975d34207579f19aea06f68e0`, and the [configuration](../computations/two-moving-helical-strip-frames-and-a-finite-spindle-metric-fit-from-the-southern-quarter-step-20261205.json) has SHA-256 `7c9b801d5f25e53b3840be6436c897b83d65ea9a9cd883c116f2957e32d5a92e`. Artifact 15949799260 contains the five selected six-jet fields, the ten donor-frame directions, the model, its primal and dual return, the complete finite comparison and the receipt. Its 189,636,383 bytes have SHA-256 `36c974082eb33f50c00f998d6ba7f65d1e3238ac295cff92cc602f3b100ab491`. The 26,409-byte JSON summary has SHA-256 `88361bf8e07a4e35f9a1e00ac24ef408d225bf615a17511947a9586ab773e912`.
