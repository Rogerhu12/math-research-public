# A moving receiver of positive vertical height for the reflected disks

Use the native coordinates, phases, oriented disks and material equator of the [positive receiver](R940-a-moving-eccentric-plane-equator-and-both-positive-curvature-sides-fit-the-two-reflected-disks-with-their-correct-material-orientation.md). Set \(h=-.8214752,\ r=.410,\ a=.55\). There is a separate exact receiver with \(d_y=1.70,\ |z-h|\le .30\). If the previously used \(d_y=1.45\) is retained, the same assertion holds with \(|z-h|\le .04\). The upper and lower disks retain their already constructed nonradial collars. Their union with every point of this new receiver satisfies the ordinary and opposite normal-ball comparisons of radius \(r\), including all phases. The convex hull of all required interior balls has diameter below \(4.099\). The missing component is the annulus connecting the upper disk to the receiver. Reflection will then supply the corresponding lower component if all the global requirements are met.

## Exact true cylinder and the joining data

Use \(u\) increasing in the material sense on the original upper disk, \(U=R_z(-t)\) and \(v=-(u+t)\). For \(b=.03\sin^2t\) write \(\theta(v)=v+b\sin2v,\ n=(\cos\theta,\sin\theta,0),\ T=(-\sin\theta,\cos\theta,0)\). Let \(\gamma\) be the centered plane curve with \(\gamma'=aT\), as in the preceding paper. For an oriented material variable \(x\) increasing toward the bottom, define
\[
  Y(x,u)=U(d_y e_y+\gamma(v))+(h-x)e_z,\qquad |x|\le L .
\]
The exact common first form is \(dx^2+a^2du^2\), and the inward material normal is \(-Un\). At the top \(x=-L\), all material and spatial data are given by
\[
 Y=U(d_y e_y+\gamma(v))+(h+L)e_z,\quad
 Y_x=-e_z,\quad Y_u=-aUT,\quad
 Y_{xx}=Y_{xu}=0,\quad Y_{uu}=-a(1+2b\cos2v)Un.
\]
The eigenvalues for the inward normal are zero and \((1+2b\cos 2v)/a\). Distances between points on this cylinder, or between their ordinary and opposite signed centers, acquire the extra nonnegative squared vertical difference relative to the corresponding planar comparison. The support-radius proof for the full convex curve in the preceding paper therefore gives the complete cylinder's normal-ball assertions, including its two boundary circles. Here \(k_{\max}\le1.06/.55\).

## Integer comparison in the full three-dimensional domain

With \(C\) an actual upper cap position or signed center and \(q\) a positive reference circle radius, the minimum distance at arbitrary cylinder height and angle is exactly
\[
 \sqrt{(\|C_h-d_y e_y\|-q)^2+
             \max(0,|C_z-h|-L)^2}.
\]
Apply it to each of the seven bare, ordinary or opposite comparisons of the two entire components, and use reflection for the other disk. In each directed physical cell, include the stored three-dimensional coordinate and normal errors, the true angular variation, the .00020 hard-collar error, and the change \((a+|j|r).03\) from a circle to the actual curved planar offset with sign \(j\). A further .006 Euclidean error per receiver position or signed center is allowed in every cross comparison below. This additional allowance is separate from the proof of the receiver's own comparisons.

For interior-ball diameter, let \(C\) now be a true upper hard interior-ball center. The largest squared distance to the reference cylindrical interior centers is
\[
 (\|C_h-d_y e_y\|+a-r)^2+(|C_z-h|+L)^2 .
\]
Hard and receiver perturbations are included outside the square root. Two cylindrical interior centers are at distance at most \(2\sqrt{(a-r+.03(a+r))^2+L^2}+2(.006)\). The certified hard-hard estimate is inherited from the same two disks. Subtracting the two ball radii gives integer upper cutoffs on \(L\) from the diameter budget \(4.099\). The argument uses cross diameters directly, without containing the whole new eccentric cylinder in the old hard-centered ball.

| Center \(d_y\) | Radius \(a\) | Minimum of all height cutoffs | Height cutoff from hard/receiver diameter |
|---:|---:|---:|---:|
| 1.45 | .55 | .0467242 | 1.1169040 |
| 1.50 | .55 | .0921052 | 1.0787235 |
| 1.55 | .55 | .1407605 | 1.0387188 |
| 1.60 | .55 | .1930505 | .9967789 |
| 1.65 | .55 | .2494255 | .9527748 |
| 1.70 | .55 | .3104596 | .9065630 |

Use a strictly smaller \(L\), for instance .30 or .04 as above. For \(d_y=1.70\), the seven cutoffs in their saved order are .4825583, 5, .4798225, 5, .6404726, .6383326, .3104596. A 5 here is the deliberately imposed scan bound. These numbers allow genuinely different physical interfaces for the central annulus while keeping the orientation and angular material convention explicit. The eight hard marks and their endpoint displacement are inherited by any completion using these prescribed positions. The diameter bound in this note is for the compulsory hard and receiver balls.

The [integer and Arb source](../scripts/r940_certify_actual_vertical_width_at_the_moving_equator_with_all_hard_ball_and_diameter_constraints_throughout_the_whole_solid_height_interval.py) is pinned at 0ba9de34163cecf7fa1416f334a6ad02b3e97a2d, blob 3e187f46fc4f98ad8c10d118eb694a89060b933d. Run 47666932863, job 146136940775, read the eight previously certified disk arrays and produced artifact 15994233556, 1154 bytes, SHA-256 0ee16d45899c9292a653a87bf4262ce08c77b97265606906cacf1ca4b1d4ef8b. The full ranges in the table come from entire cells and signed-center errors.
