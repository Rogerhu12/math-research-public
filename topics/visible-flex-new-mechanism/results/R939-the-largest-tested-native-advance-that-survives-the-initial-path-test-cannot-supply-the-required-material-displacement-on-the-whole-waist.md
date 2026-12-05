# A three-sixteenths advance on the entire certified waist falls short of the required displacement

**已证明并已计算。** On the [certified initial sphere](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md), keep the true native waist curve in its physical position and advance its original material coordinate by $2\pi p/48$. Let $d_p$ be the infimum, over all rigid motions including reflections and translations, of the maximum displacement of those waist marks. The [exact initial diameter](R939-the-exact-diameter-of-the-certified-initial-spindle-is-realized-by-an-antipodal-pair-on-the-retained-circular-receiver-meridian.md) gives a material threshold between .88883945594697 and .88883945594698.

| Advance $p/48$ | Rigorous lower bound on $d_p$ | Rigorous upper bound on $d_p$ |
|---:|---:|---:|
| 2/48 | .207934 | .230316 |
| 4/48 | .426022 | .443653 |
| 6/48 | .623700 | .637456 |
| 7/48 | .709983 | .722642 |
| 8/48 | .785090 | .797039 |
| 9/48 | .846723 | .858217 |
| 10/48 | .892670 | .903884 |
| 11/48 | .921073 | .932149 |
| 12/48 | .930687 | .941714 |

For $9/48$, an explicit axial rotation of .9833084508042729 radians attains the stated upper bound over every point of the curve. At $10/48$ the waist does supply the required amplitude, but the [two-point obstruction](R939-one-marked-pair-on-the-certified-initial-native-shoulder-excludes-its-material-quarter-turn-for-every-terminal-cap-pose-and-free-bridge.md) excludes this advance on the unchanged physical row-23 shoulder at one part per million. These statements concern the specified material advance and the indicated subset of points. Other points could still supply the global material displacement at $9/48$.

## Full orthogonal group and the points between nodes

Take dyadic weights $w_i\ge0$ of sum one. Center both lists of marked positions $x_i,y_i$ by their respective weighted means to obtain $\bar x_i,\bar y_i$. For every $Q\in O(3)$ and translation, the squared maximum discrepancy is at least
$$\sum_i w_i(|\bar x_i|^2+|\bar y_i|^2)-2\|C\|_*,\qquad C=\sum_iw_i\bar x_i\bar y_i^T.$$
This follows by minimizing first in the translation, then maximizing the covariance pairing over all orthogonal matrices. The positive weights were proposed by weighted rigid fits and then rounded to a common denominator $2^{36}$. To certify the upper bound on the nuclear norm, take a proposed three-column matrix $V$ and rigorously bound $\delta=\|V^TV-I\|_{\rm op}<1$ by the maximum absolute row sum. Since $C=(CV)V^{-1}$, the bound $\|C\|_*\le\sum_j |Cv_j|/\sqrt{1-\delta}$ holds. Every weighted centering and product is recomputed with directed endpoints. The same lower bound applies to the double with its reflected waist.

For the upper bound use a single specific axial rotation and no translation. Each of the 960 convex arcs of the waist and its later image has length bounded by the true chord divided by the cosine of half the angle between the two end tangents. Convexity and the positive short turn were previously checked on the full waist and are checked at these nodes. For any point in a sector, its two combined source-plus-target path lengths to the two endpoints sum to the total lengths of the two arcs. Choose the shorter and add the larger endpoint discrepancy. Taking the maximum over all sectors proves the upper column for the whole waist, including the straight central strip with this same marking.

## Constraints on the upper cap

With $p=9$, free the phase of the actual terminal round cap of intrinsic radius 1.10 and cut .83. In this test both cap axes are vertical, the cap centers remain on the axis, and their pole heights are $\pm H$. The cap-rim phase $2\pi k/48$ is measured from the initial material longitude convention. With both caps and both native rims constrained by the directed initial path matrix, just four sampled phase bins remain possible. The corresponding necessary upper bounds on $H$ are .874923, 1.124230, 1.086317 and .791104 for $k=8,9,10,11$ respectively. At $H=.74$, $k=11$ gives a certified simultaneous material displacement above .855642 on the combined waist, both rims and poles. This last value is a lower bound and makes no assertion about the optimal rigid motion of that larger set. The table only provides necessary path constraints for an unspecified intervening bridge.

Run 47542559902, job 145743879675, used 1.636 seconds of new scientific work. Archive 15942292069 has 4,760 bytes and SHA-256 `1fa61adaf476679dbe2b9348219065fc1a60b06df3f88a5fa1f77c1793a1d0a3`. Trigger 47542410714 stopped while resolving its configuration before scientific evaluation. [Interval verification and full rigid-pose source](../scripts/r939_bound_the_material_motion_of_the_complete_certified_waist_and_all_rigidly_registered_polar_caps_at_smaller_shoulder_advances.py)
