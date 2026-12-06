# A released Enneper cap must tilt or move its pole away from the static opening

Allow an independent proper rigid motion of the entire upper associated disk at every time, continuous from the prescribed initial cap. Keep the two actual material patches and either of the original raised initial metrics from [the explicit weak-meridian bound](R940-a-short-weak-meridian-excludes-the-prescribed-terminal-pose-on-both-complete-raised-enneper-reference-spheres.md). Write \(C_t\) for the world position of the upper pole, \(Q_t\) for the extra rotation about that pole and \(n_t=Q_t e_z\) for its normal there. Height, yaw and both horizontal translation coordinates can all change. The inequalities below are necessary even if the free bridge is replaced at every time.

Denote \(A=q^2,\ y=q-q^3/3,\ M=q+q^3/3\). Let \(\theta\in[0,\pi/2]\) bound the tilt of \(n_t\) from \(e_z\) throughout the film and let \(b\) bound the horizontal displacement of \(C_t\). Set
\[
 d_0=\max(a-y,M-a),\qquad D_\rho=d_0+b+(1-\cos\theta)M+A\sin\theta .
\]
Let \(r\) be a lower bound for the required reach at every time and \(k=\sqrt{(1+\epsilon)/(1-\epsilon)}\). Provided \(H+A>\pi r k\) and \(D_\rho<2r\), one must have
\[
 k U \ \ge\ 2A\cos\theta+\sqrt{4r^2-D_\rho^2}. \tag{1}
\]
Here \(U\) upper bounds either of the two reflected short paths from the weak material marks \(\pm iq\) to their respective fixed opening points. The initial upper core, both unraised weak meridians, and the round opening have the reflection that exchanges these paths; eccentricity of the outer rim does not enter. The whole opening circle is fixed as material.

Indeed, either initially strong mark \(\pm q\) has initial distance from *every* label of the opening circle at least \(H+A\), already by vertical separation. If its chord to any of these labels at any time were less than \(2r\), the closed-reach chord–arclength estimate would bound the current intrinsic distance by less than \(\pi r\); the common metric comparison would bound the initial distance by \(k\pi r\). Hence each strong mark remains at least \(2r\) from the whole opening. Before applying \(Q_t\), its horizontal radius lies in \([y,M]\), and its height relative to the pole has absolute value at most \(A\). The planar projection of \(Q_t\) restricted to the horizontal plane has singular values \(1,\cos\angle(n_t,e_z)\); its polar rotation therefore differs from that projection by operator norm at most \(1-\cos\theta\). The relative vertical coordinate adds at most \(A\sin\theta\) to the horizontal displacement. The distance of the new planar projected point from the fixed opening circle is thus at most \(D_\rho\). Continuity from its initial positive height implies that its height at every time is at least \(\sqrt{4r^2-D_\rho^2}\).

At the last phase \(\pi/2\) the midpoint of the two old weak marks is \(C_1+A n_1\). Each of these marks must be within \(kU\) of its own fixed initial opening endpoint, so \(C_{1,z}+A n_{1,z}\le kU\). The final midpoint of the two old strong marks is \(C_1-A n_1\), and both satisfy the preceding positive height bound. Subtracting gives (1). The argument uses continuity only for the sign of height. Restricting the tilt or the horizontal movement at the final time alone would be insufficient.

For either initial surface, the separation of an original high point from an opposite static bottom point gives \(D_0\ge\sqrt{(y+\ell)^2+(H+A+2r_s+e)^2}\). The bottom flat contains the centered disk of radius \(\ell\), and its true drop is \(2g+e\ge 2r_s+e\). This pays the conservative \(r=.3972\) on the smaller reference and \(r=.4252\) on the larger. The following entries are strict lower bounds for the required *maximum* horizontal pole displacement at one ppm if the tilt stays within the displayed bound at every time.

| Tilt bound | Smaller \(q=.8352\) | Larger \(q=.865766\) |
|---:|---:|---:|
| 0° | .460 | .433 |
| 5° | .395 | .362 |
| 10° | .318 | .280 |
| 15° | .231 | .187 |
| 20° | .132 | .083 |
| 25° | .020 | — |

The eleven strict rational tests used the sine/cosine alternating bounds of the original exact meridian proof. Run 47648309085, job 146078307043, artifact 15986777617, 465 bytes, SHA256 557535447556bcd90c91768a3a8fe7aeb65274e6ddca51911f30f720a19891cc. [Arithmetic verifier](../scripts/r940_certify_the_minimum_axis_tilt_or_horizontal_pole_travel_of_a_released_enneper_disk_on_two_actual_raised_metrics.py)

## Independent pose searches using the original hard labels

Run 47647184295 fitted seven full upper rigid placements of the smaller cap with the static lid unchanged. It reused the previously stored 385-by-4898 material path matrix. Six signed cross-pair ball tests, both endpoint tangent losses and the two determinant branches of the marked Procrustes bound were read separately. All six moving candidates violate some direct hard tests. At the middle phase the largest necessary length excess was .44684 and the signed \(r=.465\) ball gap was −.45959. At the last phase, the selected pose nearly turns the pole through \(\pi\) around the horizontal \(y\) axis and lowers it by .14932. Its length excess was .17400 and its ball gap was −.14730. The weighted marked lower bounds on its two determinant branches were 1.38200 and 1.50541, insufficient together to certify the original marked target. The previous coaxial marked argument uses the four upper marks **and the stationary lower support circle**. Its quoted lower bound cannot be transferred under a newly released upper pose. The new pose artifact is 15986617817, 433,830 bytes, SHA256 64302ae1ff02a5e27127779d780c6f95b07b945d2e0684e6a039aafd9ae50603. [Seven-pose source](../scripts/r940_release_the_full_terminal_and_intermediate_rigid_poses_of_the_smaller_marked_enneper_disk_against_all_saved_initial_paths_and_true_lid_balls.py)

For each of 18 fixed rotations at each of phases \(\pi/4,\pi/2\), a second test eliminated the axial position analytically and subdivided both horizontal translation coordinates. At each horizontal box the initial path upper bounds intersect closed height intervals. The reach chord lower bounds and the six real opposite-side ball tests remove open height intervals. The original weak pair bounds the pole to the interior of the starting cube throughout these cases. All 36 numerical covers became empty in 1,610 planar boxes. The positions and paths in that test are floating-point reads and the 36 orientations are a finite subset of \(SO(3)\). Run 47647842145, artifact 15986762949, 623 bytes, SHA256 647a3d31d75cd2b5ae58ed07b283bfd5f8703377f8935c88f9185412d56a197b. [Complete-height source](../scripts/r940_eliminate_every_upper_cap_height_and_cover_horizontal_translations_at_the_actual_smaller_enneper_hard_poses.py)
