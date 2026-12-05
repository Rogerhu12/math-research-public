# Two finite physical and material updates reduce the fixed spindle metric error, and an eighth layout exposes a curvature peak

**Run 47512115727, job 145649569161, completed.** On the seven registered full layouts, the largest measured relative Gram eigenvalue error for the same physical middle-surface metric fell from 0.1117077224 to 0.1104598421. An eighth independent layout gives 0.1101914258. It also finds a principal curvature of 1.4107454781, which exceeds the curvature allowed by the trial radius 0.716. All eight finite opposite rolling-ball scans passed. The seven working layouts cannot certify the eighth layout's curvature, or the continuous tube.

The run restored all seven complete source worlds, material maps and sampled target tensors from run 47510770156. On each new direction it separated both signed two-by-two matrix residuals in all material directions at every working point, retaining the positive quadratic terms of the Cartesian and coordinate changes. The first-order variation of the target evaluated at a moving coordinate is a model. Acceptance evaluated the actual induced metric at each reached material coordinate. The reference throughout is the original physical middle of 47509175263. Curvatures and both endpoints of each opposed-ball pair use the actual updated spatial field.

| Layout | Time samples | Largest relative error | Largest absolute curvature | Opposed-ball excess at 0.716 |
|---|---:|---:|---:|---:|
| 1 | 17 | 0.109718546 | 1.360079407 | -9.61879e-8 |
| 2 | 17 | 0.109859735 | 1.349015580 | -3.80940e-9 |
| 3 | 25 | 0.110073576 | 1.363357696 | -4.18206e-8 |
| 4 | 33 | 0.110228701 | 1.368489427 | -7.39195e-9 |
| 5 | 17 | 0.110130528 | 1.350262181 | -5.54881e-6 |
| 6 | 18 | 0.110459842 | 1.361380869 | -1.59382e-6 |
| 7 | 18 | 0.109917298 | 1.366275641 | -2.37330e-6 |
| 8 (independent) | 22 | 0.110191426 | 1.410745478 | -1.65790e-6 |

Each of the three new directions used six successful finite matrix models. The largest model contained 16,101 inequalities. Six amplitudes of the first direction failed. Amplitudes 0.08 and 0.16 of the second and third passed, after 17 true or model-screened amplitude tests in total. The two accepted seven-layout maxima were 0.1112777324 and 0.1104598421. The final all-time uniform bound on the derivative norm of the forward material-coordinate displacement was 0.030367. All global material changes vanish on the two genuine cap disks. The last field independently reconstructs the earlier controls and the two new physical steps on 93 by 69 material samples with 22 times, including the two ends and middle.

The initial body and both marked poles are fixed by these physical increments. The new contribution moves any terminal point by at most 0.000498831, by the outward-rounded maximum of the Euclidean norms of its spline controls and partition of unity. Thus the *complete* family satisfies
\[
D_0<7.151795023,\qquad D_1>8.194377905,\qquad
\delta_{\rm mat}>2.288903162,\qquad \delta_E>.521291441.
\]
These endpoint statements require no reach assumption. The eighth layout's focal violation calls for a change of physical geometry. The fixed 1 ppm metric and the full normal tube remain open.

Source blob `e839a3938cbf2cab09dca5f612cfb02e3137cba4`, trigger `528fa2f8d47e8fc8a1fccf233aae86d12a79e118`, configuration SHA-256 `70ee4ecd57642147ee4408e195faa2145ed9b32f33d8d419b231a2cd32e06c71`. The science step took 1,092.700 seconds including imports. Its 19,402-byte summary SHA-256 is `f19389ef8aaae55b51e532790942d83e16071b1d7666530c6d4d00b70c3eb7a2`. Archive 15929553075 contains 506,820,970 bytes and has SHA-256 `4dd514f27dd4018f54ad892f46da8e339bcc2a022c8dbc5f18e8feaae955ca64`. It includes all eight complete two-jet worlds and their pole data, actual material coordinates and first derivatives, the fixed metric at every sampled coordinate, the design derivatives, all three proposed fields and the final controls.

[Scientific kernel](../scripts/r939_separate_both_signed_finite_strain_matrices_on_seven_complete_spindle_layouts_before_retesting_the_original_middle_surface.py) · [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47512115727) · [Preceding seven-layout result](../notes/2026-12-05-47510770156-two-forward-material-labels-and-a-physical-field-improve-seven-layouts-against-one-unchanged-induced-spindle-metric.md)
