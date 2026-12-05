# Correlated cap and body jets certify fourteen positive-volume neighborhoods in the two moving spindle transition belts

For the corrected sphere of run 47495688726, both measured transition maxima now lie inside closed three-parameter boxes on which the two principal curvatures have absolute value below \(1.358\). All fourteen saved extremum locations from [the physical search](../notes/2026-12-05-47509543207-the-two-real-spindle-transition-belts-have-measured-curvature-peaks-below-the-midpoints-of-their-interval-enclosures.md) have such a neighborhood with bound \(1.329\) at the smaller radii below. The two maxima are numerical locations. The bounds on their specified boxes are directed enclosures for the continuous surface.

## The surface in the moving cap frame

Write \(X=C+w(B-C)+V\), where \(C\) is the actual moving cap, \(B\) is the Fourier body's radial polynomial, \(V\) is the pair of compact normal corrections and \(w\) is the original quintic cutoff. Subtract the same moving material pole from \(B\) and \(C\) before enclosing their position difference. Put \(P=S\sin\theta\) and \(P_s=-\operatorname{side}\cos\theta\). The three vectors \(C_s,C_u/P,N_C\) form an orthonormal basis. Write \([v]\) for the three coordinates of an ambient vector in this basis and put \(Z=w(B-C)+V\).

The five fields used in the curvature test are
\[
 e_1+[Z_s],\quad e_2+[Z_u/P],\quad
 b_{ss}e_3+[Z_{ss}],\quad
 (b_{su}/P)e_3+[(Z_{su}-(P_s/P)Z_u)/P],\quad
 (b_{uu}/P^2)e_3+[(Z_{uu}+PP_s Z_s)/P^2].
\]
Here \(b_{ij}\) are the cap's own signed normal second derivatives. The subtracted Christoffel terms are tangent to the complete \(X\). The five vectors therefore determine the true first and second fundamental forms in the same scaled material directions. In particular, forming their ordered cross product works with either orientation of the moving frame for the absolute principal-curvature test.

For each of the five body-minus-cap derivative vectors, the calculation evaluates the vector at the center and encloses its three first variations over the complete box. It also uses the first derivative vectors in the enclosure of the position difference. The cap gradients differentiate its explicit spherical coordinates, the quaternion rotation, the angular parameter and the two cap curvatures. The Fourier gradients come from positive blossom restrictions of the original integer control nets. For each control curve, interpolation between the two true angular endpoints has error at most the squared angular width times its second derivative bound divided by eight. Every radial or temporal source knot crossing splits the box into its true analytic pieces.

The two inequalities \(B I\pm II>0\) are checked on the complete interval with directed arithmetic. All intervals below have time and signed-meridian half-width \(d\) and longitude half-width \(5d/2\), intersected with the actual time interval and the transition region.

| \(d\) | Saved locations passing \(B=1.3875\) | Largest certified upper bound among the passing locations |
|---:|---:|---:|
| .0001 | 14 of 14 | 1.311890 |
| .0004 | 14 of 14 | 1.328156 |
| .001 | 11 of 14 | 1.357819 |
| .002 | 1 of 14 | 1.346039 |

At the leading southern location \((1,-6.166009226701158,1.8924468709673403)\), the box with \(d=.001\) gives \(1.357819\). At the leading northern location \((0,6.1252321722584355,1.4159241738527029)\), it gives \(1.355713\). The .004 and .008 boxes did not clear this test. The boxes may overlap. Curvature enclosure on the rest of the two mixed belts and global reach remain open.

## Computation

Run 47511242028, job 145646754911, reused the fourteen archived centers with zero new extremum searches. It tested 84 complete boxes in 2.939119976 seconds. The [source kernel](../scripts/r939_enclose_the_true_spindle_transition_near_its_extrema_in_a_moving_orthonormal_cap_frame_with_bernstein_difference_gradients.py) has blob `9f09fcd1a14c84f4d017c55cf70aa1045a4acac1`, with trigger `7ffc7efeace6989d63c149ac27f9983d55bb5e1f` and configuration SHA-256 `1a1f0703c48415bda0df3345908047431c05283ab2494b70d66cfd0de1197bdb`. The 18633-byte summary has SHA-256 `a31cba6547fb12b83931d8673fe82fdc7f90d55e02826f5fd7ccd9a4b98efa64`. Artifact 15928697389 has SHA-256 `f669845e0f0f8e4cd08e71c08f47ca14e8203bbb85f0aaba6239caf7cbea30ff`.
