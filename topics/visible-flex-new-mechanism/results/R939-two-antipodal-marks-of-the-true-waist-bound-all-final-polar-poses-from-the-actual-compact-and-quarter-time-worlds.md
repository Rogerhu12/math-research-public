# Two antipodal waist marks bound every final polar pose of four wide-sphere candidates

**已证明。** With the true wide waist completing its material quarter turn, the location of the final material pole is constrained even if the entire terminal polar cap, its world rotation, its material phases and its position can all be chosen again. For the axial Schur and three opposite-translation candidates, the new $10^{-6}$ bounds put the pole inside the origin radii $1.496344,1.481243,1.478477,1.488950$, respectively. These statements apply when the compact and quarter-time surfaces meet the explicit finite spatial-neighborhood conditions in the certificates. All stored source points satisfy the $10^{-6}$ center tolerances used in the first row. They use the same two hard material labels and allow arbitrary two-dimensional common metrics. [Five physical Schur fields](R939-joint-motion-of-the-physical-schur-lapse-and-two-material-labels-improves-the-whole-tensor-but-leaves-a-large-distance-gap-between-the-two-rims.md) · [Three opposite-translation families](R939-three-five-frame-families-with-opposite-lateral-pole-motion-have-the-required-image-gap-but-their-marked-rim-paths-and-curvatures-do-not-match.md)

Let $O=(0,0,.01)$ and denote the final positions of opposite material marks on that waist seam by $O\pm A_i$. If $P$ is one final material pole, and $U_i,U_{i+\pi}$ are upper bounds for paths from the corresponding earlier marks to that same earlier pole, then
$$
 |P-O|^2+|A_i|^2
 =\tfrac12(|P-O-A_i|^2+|P-O+A_i|^2)
 \le \frac{1+\epsilon}{1-\epsilon}\frac{U_i^2+U_{i+\pi}^2}{2}.
$$
The two upper bounds may be taken from different times, since each time is compared to the same material metric. The Euclidean final pole location is the only terminal cap datum in the inequality. The pole remains the same material label throughout. For nonantipodal waist marks any nonnegative weights $w_i$ of sum one give the bound
$$
 |P|\le .01+|\mu|+
 \sqrt{\frac{1+\epsilon}{1-\epsilon}\sum_i w_i U_i^2-\sum_iw_i|A_i|^2+|\mu|^2},
 \qquad \mu=\sum_iw_i A_i .
$$
The numerical search considers dyadic/rational weights, and verifies the coordinate residual in $\mu$ against the true smooth waist. The winning error witnesses at $10^{-6}$ center tolerance use the antipodal pair $18,50$ of 64 original material longitudes. Both earlier paths in that pair use $\tau=1/4$.

## Directed spatial upper bounds

Reach is at least $.274$ whenever the required thickness holds, by the original waist diameter. Starting at an exact waist label, follow the top edge of the waist by a known arclength if advantageous. Continue between selected spatial centers on the free annulus and enter the true spherical cap at any proposed latitude $\theta\le.71$. The last meridian on the cap has exact length $1.02\theta$ to the pole. Earlier cap coordinates use the full displaced spindle map, the compensating tilt, and the actual rigid placements recorded for their respective frames. Each earlier chord has its two endpoint uncertainties added before applying $2r\arcsin(d/(2r))$ for $d<2r$. Only the proposed path is integrated, in 160-bit interval arithmetic. The smooth-waist position error is bounded by the earlier two-arc comparison. An interior spatial center needs a surface point within the stated radius, independently of any interior material labels. [True waist, cap and reach bounds](R939-three-compact-spatial-points-and-the-two-true-hard-circles-exclude-the-expanded-axial-pole-motion-even-after-arbitrary-material-registration.md)

| Earlier family | Target final pole radius | $\epsilon$ lower at $10^{-6}$ center tolerance | Pole-radius upper at $\epsilon=10^{-6}$ and center tolerance $.01$ | Largest tested positive neighborhood for this target |
|---|---:|---:|---:|---:|
| Axial Schur | 1.87 | $>.13500246$ | $<1.649274$ | $.03$, giving $\epsilon>.00713359$ |
| Opposite small | 1.68 | $>.07352025$ | $<1.626398$ | $.01$, giving $\epsilon>.01970449$ |
| Opposite middle | 1.76 | $>.10281933$ | $<1.624831$ | $.02$, giving $\epsilon>.01265029$ |
| Opposite large | 1.82 | $>.12095026$ | $<1.632740$ | $.02$, giving $\epsilon>.03172835$ |

The restrictions concern final pole placement for these earlier worlds and neighborhoods. A source with different hard caps or with earlier spatial joins outside those neighborhoods is a different test. In particular, producing genuine image displacement by changing width while keeping the two pole positions fixed does not require any of these excluded final radii.

[Run 47493218481, job 145590422818](https://github.com/Rogerhu12/math-research-public/actions/runs/47493218481/job/145590422818) completed the directed calculation in 8.911 seconds, using eight stored fields from two independent earlier runs and no repeated surface fit. The summary SHA-256 is `ab87630742ca4dbebcf662ee7fc6c92863b738ed1f09e54011cdd32c9c557f03`. Artifact 15921341751 has 14018 bytes and SHA-256 `f68cf4b9473d48b8918ce360bf26ce14e2a8c000a60aa9bb83c4ea1b754c6418`. Its four JSON certificates contain the signed source times, all material and cap labels, every integer path center and every outward bound. [Computation](../scripts/r939_bound_every_terminal_polar_pose_from_compact_paths_to_one_true_pole_and_the_opposite_marks_of_the_large_waist.py)
