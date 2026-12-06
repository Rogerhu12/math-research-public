# A static lid forces a free point of every initial filling and two short intrinsic chords

Consider a closed embedded \(C^2\) surface \(M=\partial\Omega\) with reach strictly greater than \(d\). A compact hard piece of \(M\) consists of the lower rounded lid, its full bottom disk, and its upper plane annulus ending at the circle \((a\cos u,a\sin u,0)\). The outward normal there is \(+e_z\). The lid capped by the flat hole disk bounds a convex body. This condition holds for the convex support footprint and nondecreasing meridian turning angle of the lids used below. Assume there is an upper material point whose genuine inward \(d\)-offset lies above height \(d\). The true bottom center's inward offset lies inside the convex capped lid's outward \(d\)-parallel.

If \(2d\le a<3d\), the initial surface necessarily meets **every** horizontal ray at height \(d\) in the radial interval
\[
                      3d-a\ \le \rho \le a-d .                         \tag{1}
\]
If two diametrically opposite rays are available, at least one meets it in
\[
         \sqrt{d^2-(a-2d)^2}\ \le \rho\le a-d .                        \tag{2}
\]
When \(a<2d\), there is no completion with this tube and separation of the two offset points. Neither the joining annulus nor any material label on it needs to be known.

## Crossing the offset lid

The true inward parallel of the closed surface is connected. In it, join the transported lower and upper points by a path. The outward parallel of the filled convex lid is the union of the outward \(d\)-parallel of the actual lower hard surface and the horizontal radius-\(a\) disk at height \(d\). This follows either from the supporting normal at each point of the filled lid or from the exterior nearest-point projection onto that convex body. The joins are planar on both sides. The path starts inside and ends outside that filled parallel body. Every point of the inward parallel is at least \(2d\) away from every point of the actual outward hard parallel, since the corresponding open inside and outside \(d\)-balls are disjoint. The path must cross the filling disk.

Call a crossing center \(Z=(c,d)\), with \(c\) horizontal. Its distance from the actual circle of exterior ball centers on the boundary of the filling disk is \(a-|c|\), so
\[
                         |c|\le a-2d .
\]
The ball \(B(Z,d)\) lies in the initial solid. In the plane \(z=d\) its circular section contains the centered open disk of radius \(d-|c|\). At the same height every point with \(a-d<\rho<a+d\) is in an exterior tangent ball of the material rim. Continuity on each ray proves (1). For (2) choose the sign of a prescribed unit horizontal direction \(v\) so that \(c\cdot v\ge0\). The outer intersection of this ray with the interior-ball section is at
\[
  c\cdot v+\sqrt{d^2-|c|^2+(c\cdot v)^2}
          \ \ge\ \sqrt{d^2-(a-2d)^2}.
\]
This sign selection needs two genuinely available marked comparisons.

## The material consequence

Suppose the two opposite lower rim labels \(Q=(\pm a v,0)\) are stationary and correspond to weak upper marks \(P=(\pm y v,z)\) on the initial surface. In the proposed final placement the same marks lie at \(P'=(\pm x v,z')\). For either sign the final chord is \(b_1=\sqrt{(x-a)^2+z'^2}\). Choose the initial sign and a true point \(Y\) by (2), and put
\[
 m_-=\sqrt{d^2-(a-2d)^2},\quad m_+=a-d,\qquad
 B_1^2=\max\{(y-m_-)^2,(y-m_+)^2\}+(z-d)^2,\quad
 B_2^2=(a-m_-)^2+d^2.
\]
If both \(B_i<2d\), the chord-to-intrinsic-distance inequality for a surface of reach at least \(d\), applied separately to \(P,Y\) and \(Y,Q\), gives
\[
 d_{M_0}(P,Q)\ \le\ 
 U=2d\left[\arcsin\frac{B_1}{2d}+\arcsin\frac{B_2}{2d}\right].
                                                               \tag{3}
\]
Only the hard labels \(P,Q\) enter the final comparison. If both induced metrics are within relative spectral error \(\epsilon<1\) of one material metric, \(b_1\le\sqrt{(1+\epsilon)/(1-\epsilon)}\,U\). In particular \(b_1>U\) forces
\[
                  \epsilon\ \ge\ \frac{b_1^2-U^2}{b_1^2+U^2}.
\]
This is a bound for an arbitrary choice of the common metric. It uses the reach of the initial closed surface and allows a completely free upper-to-lower connection.

For the upper disks that exchange their two axial elevations, the two initial weak labels and the two final high marks are on the same respective horizontal rays. The actual 90-degree material and world rotations in combination give precisely this correspondence. The argument covers both reflected material labels even when the stationary support footprint is asymmetric. The radius and location of the free point at later times are immaterial.

## Directed check of the hard data

The verifier recovers the two existing directed axial position intervals and the enclosed strong-axis normal from the saved disk sectors. Rescaling positions by the actual new physical scale and shifting the upper height preserve that normal. For the static lower bottom radius \(\ell\), take the initial strong mark \(V=(x,0,z')\) and an opposite true bottom point \(W=(-\ell,0,-2g_L-e_L)\). Put \(D=V-W,\ n=N_V-N_W\). With \(r_*=D_0/10\), the two genuine inward balls give \(|D-r_*n|\le8r_*\), whence
\[
 r_*\ge \frac{|D|^2}{D\cdot n+\sqrt{(D\cdot n)^2+(64-|n|^2)|D|^2}}.
\]
The test radius in (1)–(3) is rounded strictly below this lower bound. Every reported chord and error bound thus applies to the specified required reach. The same formulas for the two Enneper inputs use their exact axial coordinates and normal. [Directed hard-input verifier](../scripts/r940_certify_a_forced_initial_surface_point_between_the_interior_throat_ball_and_every_exterior_true_lid_rim_ball_then_bound_both_intrinsic_chords.py)

### Twenty-four frozen physical inputs

Run 47661229320, job 146118998252, completed all rows. The inputs are the saved intervals from run 47656599635, the saved strong-ray normal in sector zero of 47657411198, and the changed height and scale parameters from 47660569460. The verifier runs zero new radial integrations and constructs zero proxy filling surfaces. Its complete output is artifact 15992751126, 3,559 bytes, SHA256 `7cdab471e1a04a86c7fb6d3e09e1e458391df1068e8b2a112599937d9aed93fe`. \(d\) is the exact decimal used for an inward tube guaranteed by the hard initial data.

| Frozen hardware | \(d\) | Upper bound \(U\) | Lower bound \(b_1\) | Lower bound on \(\epsilon\) |
|---|---:|---:|---:|---:|
| Short cut, original | 0.987 | 3.61048 | 5.66968 | 0.42294 |
| Short cut, opening 2.04, eccentricity 0.035 | 0.987 | 3.62662 | 5.64405 | 0.41553 |
| Short cut, opening 2.1, eccentricity 0.035 | 0.988 | 3.65842 | 5.59705 | 0.40129 |
| Short cut, opening 2.2, eccentricity 0.035 | 0.989 | 3.73359 | 5.51870 | 0.37201 |
| Short cut, opening 2.3, eccentricity 0.035 | 0.991 | 3.83698 | 5.44043 | 0.33563 |
| Short cut, opening 2.4, eccentricity 0.035 | 0.993 | 4.00290 | 5.35910 | 0.28376 |
| Short cut, opening 2.04, eccentricity 0.2 | 0.983 | 3.78149 | 5.64682 | 0.38077 |
| Short cut, opening 2.1, eccentricity 0.2 | 0.984 | 3.79788 | 5.60261 | 0.37030 |
| Short cut, opening 2.2, eccentricity 0.2 | 0.986 | 3.85077 | 5.52700 | 0.34641 |
| Short cut, opening 2.3, eccentricity 0.2 | 0.987 | 3.95347 | 5.44876 | 0.31021 |
| Short cut, opening 2.4, eccentricity 0.2 | 0.989 | 4.11781 | 5.36756 | 0.25900 |
| Full cut, original | 0.989 | 3.53055 | 5.67561 | 0.44199 |
| Full cut, opening 2.04, eccentricity 0.035 | 0.989 | 3.54818 | 5.64922 | 0.43420 |
| Full cut, opening 2.1, eccentricity 0.035 | 0.990 | 3.58197 | 5.60189 | 0.41957 |
| Full cut, opening 2.2, eccentricity 0.035 | 0.991 | 3.66301 | 5.52149 | 0.38876 |
| Full cut, opening 2.3, eccentricity 0.035 | 0.992 | 3.78154 | 5.43892 | 0.34823 |
| Full cut, opening 2.4, eccentricity 0.035 | 0.992 | 3.96973 | 5.35388 | 0.29050 |
| Full cut, opening 2.04, eccentricity 0.2 | 0.982 | 3.74315 | 5.63997 | 0.38842 |
| Full cut, opening 2.1, eccentricity 0.2 | 0.983 | 3.76127 | 5.59563 | 0.37756 |
| Full cut, opening 2.2, eccentricity 0.2 | 0.986 | 3.79958 | 5.52393 | 0.35764 |
| Full cut, opening 2.3, eccentricity 0.2 | 0.989 | 3.88228 | 5.44917 | 0.32661 |
| Full cut, opening 2.4, eccentricity 0.2 | 0.991 | 4.03837 | 5.37096 | 0.27767 |
| Enneper .8352 | 0.462 | 1.86076 | 2.71902 | 0.36209 |
| Enneper .865766 | 0.496 | 2.00413 | 2.92573 | 0.36126 |

The 24 inputs fail the required common-metric accuracy for any initial connection with the requested reach and the specified hard initial and final placements. For the two Enneper inputs this conclusion applies beyond the previously studied normal-core surfaces. For the radial disks it applies to the true widened outer support as well as the original support whenever the opening, the positions used here, and the true bottom witness are preserved. Altering just the middle attachment cannot change (1)–(3). A new position or orientation of a hard component, a new material identification at the reported marks, or a lower surface whose cap cannot be filled in this way changes the hypotheses and needs a fresh evaluation.
