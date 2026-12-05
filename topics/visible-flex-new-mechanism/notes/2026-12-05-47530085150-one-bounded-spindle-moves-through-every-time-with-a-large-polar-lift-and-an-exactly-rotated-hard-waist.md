# One complete spindle through the whole time interval

[Run 47530085150, job 145705081801](https://github.com/Rogerhu12/math-research-public/actions/runs/47530085150/job/145705081801) selected one actual end pose after measuring both registered hard rims. It then evaluated a single explicitly defined motion at nine times. The initial realization is the actual diameter-bounded surface from [475273](2026-12-05-47527370240-moving-the-actual-diameter-bounded-reference-and-the-nonround-terminal-cap-on-five-registered-spindles.md). Its initial diameter is at most 3.570. The terminal polar translation is .16779960137328903, the intrinsic spindle anisotropy changes from .944 to .86 and the terminal material phase is $\pi/2$ at both hard pieces. The spatial yaw is zero.

Write $e(t)=t^3(10-15t+6t^2)$ for $0\le t\le1$. On the northern half of the selected realization the actual position is
$$
X_t(x,u)=\Phi_t\big(X_0(x,u+\tfrac\pi2e(t))\big).
$$
First $\Phi_t$ changes the entire marked spherical-metric cap to anisotropy $.944+(.86-.944)e(t)$ using the [triangular ambient map](../results/R939-a-relative-rotation-of-the-true-polar-cap-breaks-the-reflection-and-gives-a-computable-distortion-budget-for-changed-spatial-sections.md). Next it raises the upper cap by $.16779960137328903e(t)$ using a smooth increasing physical-height map with a flat upper cutoff. Reflect this definition across the waist for the southern half. The spatial map is the identity on a true open neighborhood of the waist, so the two physical maps agree there. The angular reparameterization extends over both material poles by the usual disk rotation. At both ends all nonconstant time derivatives through order two of the schedule vanish. The full-time dependence is specified without interpolating independent spatial snapshots.

The cap replacement has a vertical monotonicity lower bound .30936 on the whole configured shape range. The actual selected height increment is positive, so its own vertical derivative is at least one. Both maps fix an open neighborhood containing the original lower hard collar. The cap floor exceeds 1.33418 and the second physical cutoff is already constant there. On the upper polar disk, rotation of the intrinsic polar angle and change of the nonround spindle preserve the exact common spherical metric of radius 1.49. On the waist and negative shoulder, rotation of the arclength angle preserves their prescribed rotational metric. The ambient maps and circle reparameterizations preserve the regularity and embedding of the assembled initial realization. The free annular metric is measured below.

The opposite terminal poles have absolute height $1.771+.16779960137328903$. Half of their separation exceeds the initial enclosing radius 1.785 by **.153799601373289**. Under every Euclidean rigid motion, including a reflection, this bounds the Hausdorff displacement of the complete image below. The two initially short axial waist marks end at the two long axial vertices of the same physical waist. Its long and short radial supports satisfy $A>1.614$ and $B<.459$, giving marked maximum displacement at least $A-B>1.155>.3(3.570)$ after every rigid registration. [Waist integral and the four registered vertices](../results/R939-a-finite-trigonometric-waist-widens-through-a-complete-negative-shoulder-and-bending-polar-disks-with-a-strict-space-and-material-displacement.md)

## True rim paths and the selected height

For each of 264 pairs of lower and upper annular marks, the reference path in coordinates $x,u$ had $u(x)=u_0+dx+c\sin(\pi x)$. Three values of $c$ were tested. The shortest measured path for each pair was then evaluated by a denser Gauss rule on the same fourteen panels. The two quadratures differed by at most .003025 in physical length. On the measured path the necessary upper lift is $\sqrt{(1+10^{-6})L^2-|D_h|^2}-D_z$, where $D$ is the upper-minus-lower spatial displacement before the lift. The test concerns the supplied material correspondence at both hard rims. An interior material registration preserving these marks cannot change their chord.

Seven anisotropies, nine terminal rigid yaws and 48 possible intrinsic angular phases gave 3024 end poses. The selected band's finite upper-lift window was .17529960. The lift in the motion is .0075 below that figure. Among the nine evaluated times the maximum chord/reference-path ratio was .99587315. The most restrictive final path had measured length 1.69455526, or 1.69320530 on the earlier integration. These path quadratures are numerical. Tangent-plane losses and shorter unknown paths may reduce the true allowed height.

## Two independent marked layouts

| Time | Relative Gram error, first layout | Relative Gram error, second layout | Peak absolute curvature, second layout | Largest hard chord/reference path |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0.000000 | 0.000000 | 2.805993 | 0.935608 |
| 0.125 | 0.095889 | 0.097514 | 2.805983 | 0.938753 |
| 0.25 | 0.509949 | 0.509719 | 2.805979 | 0.951911 |
| 0.375 | 1.495266 | 1.499176 | 2.805379 | 0.957930 |
| 0.5 | 2.681066 | 2.739070 | 2.805632 | 0.970731 |
| 0.625 | 3.287910 | 3.281225 | 2.805821 | 0.985638 |
| 0.75 | 3.198559 | 3.204657 | 2.805501 | 0.982401 |
| 0.875 | 3.175088 | 3.191814 | 2.805931 | 0.993942 |
| 1 | 3.178425 | 3.197676 | 2.805551 | 0.995873 |

All 36 sampled ordered-ball depths at radius .36 across the two layouts and nine frames were negative. The largest observed curvature was 2.805994. These finite results leave the continuous curvature bound and global reach open. The measured full metric relative to the actual initial one fails the requested tolerance. Its largest measured error occurs at $t=.625$. The column for the hard chords cannot establish metric control inside the bridge.

The [physical and material definition](../scripts/r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift.py) has blob `b79e56a9714ccf6e1ea432ba00ee8e75291c9950`. The [driver](../scripts/r939_test_the_hard_rim_distance_budget_and_evaluate_every_time_of_a_single_registered_initial_spindle_with_a_visibly_moving_upper_cap.py) has blob `8c9e99912ff610ca71f227474c070938ce406417` and its [configuration](../computations/20261205-every-time-single-initial-spindle-and-two-hard-rim-tests-for-lifting-its-genuinely-changing-marked-cap.json) has blob `3b8b9cbd9f56a4601f19295966c200e952aefdb2`. Artifact 15936883452, 18258232 bytes, SHA-256 `245f4051c692dc49d6951cfdd404bdae1bd1453a918564142397c19821c87156`, contains the full motion definition, the two rim/path banks, two complete reference two-jets, and all eighteen marked moving two-jets. The function `Motion.eval(t,x,u,parameters)` takes the common material coordinates directly. The job completed in 175.699 seconds.
