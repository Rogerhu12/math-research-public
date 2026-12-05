# Nine physical deformations at fixed waist perimeter still exclude the original quarter advance

**已证明并已计算。** Start with the [certified common-jet initial sphere](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md). Let $C=X-r_0N$ on its retained waist and native shoulder, with $r_0$ equal to the source binary64 value .30. Apply $A=\operatorname{diag}(a,b,1)$ to the physical center surface. Take the corresponding outer points
$$Y=A(X-r_0N)+r_0 A^{-T}N/|A^{-T}N|.$$
The normal in this definition is the oriented center normal transported by the linear map. The point formula remains meaningful at each tested node even if an outer parallel subsequently loses immersion elsewhere.

On the planar central waist choose $b$ so that $A C$ has the original perimeter. The positive transverse factor exists uniquely for every $0<a\le1$. Indeed $\int\sqrt{a^2x'^2+b^2y'^2}$ increases strictly with $b>0$, its limit at zero is smaller than the original perimeter, and its limit at infinity is infinite. Its $b$ derivative is positive, so $b(a)$ is smooth and $b(1)=1$. The outer planar parallel adds precisely $2\pi r_0$ to each length by integrating the full turning of the strictly convex center curve. Thus a true arclength registration on the straight central belt preserves its metric. The negative-curvature shoulder has its own complete metric response.

For the nine nonidentity values below retain the original row-23 marking at the terminal advance $2\pi(12/48)$. The initial geometry and its metric remain fixed. For each true initial material pair let $U$ be its [verified integer path upper bound](R939-one-marked-pair-on-the-certified-initial-native-shoulder-excludes-its-material-quarter-turn-for-every-terminal-cap-pose-and-free-bridge.md), and let $d$ be its distance between the two physically changed terminal points. The last column is a directed lower bound for $\max d/U$ over all distinct pairs on this rim. Thus every listed shape fails the one-part-per-million common-metric test regardless of the upper cap or free bridge.

| Physical axial factor $a$ | Certified interval for $b$, rounded out | Lower bound on largest $d/U$ |
|---:|---:|---:|
| .992 | [1.24225, 1.24237] | 1.06816 |
| .984 | [1.45025, 1.45038] | 1.10624 |
| .976 | [1.63561, 1.63573] | 1.13623 |
| .960 | [1.96068, 1.96080] | 1.19849 |
| .940 | [2.31019, 2.31030] | 1.25740 |
| .910 | [2.75931, 2.75942] | 1.32213 |
| .870 | [3.26824, 3.26835] | 1.38355 |
| .820 | [3.81037, 3.81047] | 1.43913 |
| .760 | [4.36734, 4.36743] | 1.48963 |

Each bracket uses 960 actual initial center nodes. On each short strictly convex sector the true chord length $d_j$ bounds its arc below. Projection onto the angular bisector of its two endpoint tangents bounds the arc above by $d_j/\cos(\Delta\theta_j/2)$. The verifier checks the determinant and dot product of adjacent tangents, and sums the binary interval endpoints as exact rational numbers. On the true original waist the resulting center perimeter is in $[4.39822717,4.39823481]$. Both sides of every $b$ bracket are found by separate directed bisections, and the entire resulting bracket enters the enclosure of each new marked position.

The former 15/33 pair alone ceases to exclude $a=.82$ ($d/U<.980467$) and $a=.76$ ($d/U<.935486$). Other material pairs then exclude these same physical curves. The calculation also retains 24 radial rows by 192 true angular sites of positions, transported normal, both tangents and induced metric at each of the ten chosen factor pairs, including the original case. For $a=.992$ the resolved principal range is $[-5.296330,3.214620]$ at the midpoint transverse parameter. Those midpoint curvature and metric evaluations are numerical. The nine interval path exclusions above do not use them. The run supplies constraints only for these nine terminal shapes and this specified lower-rim marking.

Workflow 47541647995, job 145741012636, used 4.190 seconds of scientific execution. Archive 15941173907 has 3,137,284 bytes and SHA-256 `31048dc5ce7dd481567d1c4c8da710db7734d5920498fd9aaa1229c122ded518`. The four-field array has 3,175,866 bytes and SHA-256 `9f78df78ddb3d9c2404bda4f8aeaab34bbadb2d9e69af8186dbab2bba1ef7ed5`. [Verified source](../scripts/r939_change_the_actual_initial_waist_and_native_shoulder_by_a_perimeter_preserving_center_stretch_and_test_the_old_marked_paths_on_the_new_rims.py)
