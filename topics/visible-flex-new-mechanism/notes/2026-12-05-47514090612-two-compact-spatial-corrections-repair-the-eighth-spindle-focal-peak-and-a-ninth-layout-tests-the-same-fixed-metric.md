# Two compact spatial corrections repair the eighth spindle focal peak, and a ninth layout tests the same fixed metric

**Run 47514090612, job 145655629916, completed.** Two accepted physical corrections lowered the largest absolute principal curvature on the eight registered layouts from 1.410745478 to 1.379412149. The previous eighth-layout witness, at \(t=1,s=-6.15810205441836,u=.9548605081843224\), now reads 1.376000000. The ninth independent complete layout gives relative metric error 0.110243457 and absolute curvature 1.366547451. The same fixed induced middle metric has measured worst error 0.110459843 across all nine. The nine complete sampled opposite-ball tests are nonpositive at radius 0.716. All-time, whole-surface reach and the 1 ppm metric goal remain open.

The correction field uses the actual principal direction \(v\), its material covector \(Iv\), and the physical unit normal at each selected point. In local material differences \(x\), its scalar factor is \((Iv\cdot x)^2/2\) times compact polynomial cutoffs in time, meridian and longitude. At the centre the position and tangents are unchanged and the normal acceleration in the chosen direction varies. The code takes the full spatial two-jet throughout the support, including the cutoff. Two groups of two centres passed the actual curvature, fixed metric and opposed-ball tests. The curvature after the first was 1.407965840. The second passed all eight design layouts.

| Layout | Times | Largest relative metric error | Largest absolute curvature | Opposed-ball excess at 0.716 |
|---|---:|---:|---:|---:|
| 1 | 17 | 0.109718546 | 1.362354020 | -9.61879e-8 |
| 2 | 17 | 0.109859735 | 1.349015580 | -3.80940e-9 |
| 3 | 25 | 0.110073576 | 1.363357696 | -4.18206e-8 |
| 4 | 33 | 0.110228701 | 1.379412148 | -7.39195e-9 |
| 5 | 17 | 0.110130528 | 1.350262181 | -5.54881e-6 |
| 6 | 18 | 0.110459842 | 1.373922236 | -1.59382e-6 |
| 7 | 18 | 0.109917298 | 1.366275641 | -2.37330e-6 |
| 8 | 22 | 0.110191426 | 1.376000000 | -1.65790e-6 |
| 9 (independent) | 23 | 0.110243457 | 1.366547451 | -1.88974e-6 |

A separate finite-motion attempt allowed each whole polar cap to move by a proper rigid rotation and translation. Six physical transition functions on each adjacent sleeve supplied additional degrees of freedom. The prescribed clocks fix the two cap poses at the initial and middle times. Five linear programs succeeded, with up to 4,830 rows. None of the six finite amplitudes reduced the eight-layout maximum by the required tolerance. No rigid cap-motion step was adopted. The accepted geometry is the starting movie with the compact focal corrections above.

The compact supports avoid the two hard poles and the initial time. The directed displacement estimate uses \(v^2(1-v^2)^4\le (1/5)(4/5)^4\) on \([-1,1]\) in the two spatial factors. It gives a terminal movement below 0.000029892. The complete family therefore has \(D_0<7.151795023\), \(D_1>8.194318121\), \(\delta_{\rm mat}>2.288903162\) from its marked poles, and \(\delta_E>.521261549\) from the endpoint diameters. These estimates do not depend on a continuous rolling-ball proof. The reported curvature controls concern their specified finite layouts. The neighbouring earlier witnesses from run 47514564477 lie at different material labels.

The scientific source blobs are `f32e13300c0de2db3354574025de129f5d518cfa` and `5cb740f1e0cc13ca17de0655a5018461ef04291f`. The trigger is `cf174999171c28e5b2778276c317badc99e2ed40`, the configuration SHA-256 is `db0ff7fb4ea58e3edbb7452618d6879a97306b31c9f3d91d3f245fc0e7914088` and the scientific step took 287.145 seconds including imports. The 18,190-byte summary has SHA-256 `30addf6fa34cf9571be4eb8399e5c684699d3e2a462062e500c4e08443f8ded3`. The 438,705,068-byte archive 15930148675 has SHA-256 `337800b991cc26804b7fa063e208b5d8112768fc62a8a14fb4a50ad07c88fef0`. It retains the actual nine worlds, targets and labels, accepted focal coefficients and attempted finite cap-motion model.

[Physical cap and sleeve source](../scripts/r939_rigidly_transport_both_complete_material_spindle_caps_and_deform_the_adjoining_surface_against_one_frozen_middle_metric.py) · [Compact focal correction source](../scripts/r939_correct_newly_detected_spindle_focal_peaks_by_compact_normal_quadratic_fields_on_the_actual_source_surface.py) · [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47514090612) · [Preceding eight-layout result](../notes/2026-12-05-47512115727-two-finite-physical-and-material-updates-reduce-the-fixed-spindle-metric-error-and-an-eighth-layout-exposes-a-curvature-peak.md)
