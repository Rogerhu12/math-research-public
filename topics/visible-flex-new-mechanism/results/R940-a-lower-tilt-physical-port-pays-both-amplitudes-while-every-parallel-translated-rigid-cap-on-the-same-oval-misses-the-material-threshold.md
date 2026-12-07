# A lower-tilt port pays both amplitudes, while rigid parallel translations over the same oval miss the material threshold

The stationary oval and its circular aperture are those of [the complete spherical embedding](R940-one-complete-moving-tilted-port-over-an-oval-base-pays-both-congruence-amplitudes-and-the-actual-initial-diameter.md). The new upper disk has \(\cos\beta=135/377,\ \sin\beta=352/377\), radius \(a=37/20\), and center height \(H=877/200\). The aperture has radius \(b=371/100\); the base half-height is \(h=203/200\). The previous formula for the actual entire annulus gives a \(C^2\) embedded sphere at every phase. Its projected ellipses remain nested. The earlier lower separation improves as the tilt decreases; the initial-diameter calculation is independent of tilt and gives \(9.83\le D_0\le9.953\). The two source orientations and the common phase definition are fixed over the whole sphere.

## The actual rigid displacements

In the horizontal midplane the retained convex side has antipodal boundary points on every ray at radius at least \(b_s=9547/2000\). At height zero the core section is the ellipse with semiminor radius \(3.73(3.91/3.87)\). Its horizontal parallel body of radius \(1.005\) lies in the midplane section of the full solid. Extremal radial points belong to the retained side, which has no excised material at this height.

For an arbitrary proper alignment with unit quaternion \(q\), let \(p\) denote the relative terminal rigid rotation of the upper disk, and write \(e_0=(1,0,0,0)\). The largest error on antipodal points is at least the square root of the sum of their center error squared and the squared error of one radius vector. A plane contains a direction perpendicular to the relative rotation axis. Apply this separately to the fixed side and moving upper disk, then average their squared bounds with weights \(w,1-w\). Minimization over translations leaves the term \(w(1-w)|QHe_z-He_z|^2\). Thus the square of the maximum rigid-material displacement divided by four is bounded below by the minimum eigenvalue of
\[
 w b_s^2(I-e_0e_0^\top)+(1-w)a^2(I-pp^\top)+w(1-w)H^2\operatorname{diag}(0,1,1,0).
\]
At the terminal phase \(\gamma=\pi-\eta,\cos\eta=49/50\), write
\[
 p_0=1-(1-\cos\beta)(1+\cos\eta)/2,\quad
 |p_h|^2=\sin^2\beta(1+\cos\eta)/2,\qquad
 p_z^2=(1-\cos\beta)^2(1-\cos^2\eta)/4.
\]
The direction of \(p_h\) drops out, so positivity after subtracting \((3.017/2)^2I\) is a rational rank-one Schur test. With \(w=59/400\) its strict remainder is
\[
 \frac{11018526513808536131025230189}{9854602104564543927732721735600}>0.
\]
The fixed bottom disk and the two real centers give the earlier improper-alignment bound \(2b(H+h)/\sqrt{4b^2+(H+h)^2}>4.3\). Consequently \(\delta_{\rm mat}>3.017>.3D_0\) at the given terminal phase. The maximal lower elliptical plane component and the upper circular plane component again distinguish the unmarked images: the absolute inner product of the major-axis unit vector and the upper disk normal changes from \(352/377\) to \((352/377)(49/50)\). Compactness gives \(\delta_E>0\) at that same phase. The proof uses the positive-width actual hard regions.

The whole hard cloud of this new input passed signed cross-component center separation \(>2.15\), and the diameter of the union of all required hard inward unit balls is \(<9.999\). For each pair from different hard components at least one of the four normal-focus separations is \(>1050977/262144>4\). This prevents exclusion by the free two-end bounded-curvature pursuit test. It does not establish whole-surface reach. For the actual graphical \(C^2\) completion a held 127-by-263 layout gave angular-mean relative Gram error 1.33547432 and maximum principal curvature magnitude 4.57446363; its shortest and longest sampled fixed-angle meridians have lengths 3.47728 and 6.76915. No common metric or required full tube is certified for this graphical completion.

## Excluding every horizontally translated parallel upper disk on this base

Here the upper disk stays horizontal with upward outward normal, has arbitrary radius \(a>0\), height \(H=h+Z\) with \(Z\ge0\), and its center revolves at any horizontal offset \(d\). Its material vectors within the disk retain their world orientation. The base and all its materials remain fixed. We exclude paying the required material displacement using the two rigid components in this class, for any completing surface with the required common metric and reach. A free shoulder whose own markings supply the displacement is outside this statement.

Write \(r=D_0/10\). The retained major diameter gives \(r\ge.983\). The two parallel retained faces share a vertical normal through actual material points off the hole. Their ordinary inward \(r\)-balls give \(r\le h=1.015\). At any phase write \(2d_s\) for the center displacement. Translating by its half bounds the rigid-marker error by \(d_s\le d\), so a paying phase has \(d_s\ge3r\), \(d\ge3r\).

Let \(P\) be the initial upper center and \(Q\) the nearest stationary circular-rim point at height \(h\). If \(|P-Q|<2r\), the standard reach chord–intrinsic-distance bound gives \(d_{I_0}(P,Q)<\pi r\). At the paying phase the same two materials have chord \(>6r-2r=4r\), which exceeds even \(\pi r\sqrt{(1+10^{-6})/(1-10^{-6})}\). This proves \(|P-Q|\ge2r\). The opposite normal-center pair at these same neighboring materials must also be separated by \(2r\), so
\[
 (b-d)^2+Z^2\ge 4r^2,\qquad
 (b-d)^2+(Z-2r)^2\ge4r^2 .
\]
At the far side take the core's support point in the horizontal direction opposite the initial upper center. Its outward normal is horizontal, and the retained side's inward-ball center has support at least \(b_s-r\) in that direction. Comparing to the far point of the upper disk yields
\[
 (d+a+b_s-r)^2+(H-r)^2\le(8r)^2 .
\]
In particular \(d\le9r-b_s<4.38\). On every remaining box \(v=\sqrt{4r^2-(b-d)^2}>r\); the first two inequalities then imply \(Z\ge2r+v\).

A single explicit proper alignment controls the whole rigid material at each phase. In the vertical plane of center displacement choose its horizontal direction as the first coordinate. The initial and final center coordinates along it are \(-d_s,+d_s\). Rotate about the transverse horizontal axis by \(\theta\) with \(\sin(\theta/2)=.034d_s\). In the half-rotation frame choose a horizontal translation \(.763d_s\). For a fixed base point \((x,z)\), the rotation displacement in this frame is \(2\sin(\theta/2)(z,-x)\). The base lies in \(|x|\le4.915,\ |z|\le h\). For an upper point the vertical term is \(-2\sin(\theta/2)\xi\), where \(\xi\) is its material coordinate from the center, \(|\xi|\le a\). The resulting uniform rigid error is at most
\[
 d_s\max\!\left\{
 \sqrt{(.763+.068h)^2+(.068\cdot4.915)^2},\
 \sqrt{(1.237-.068H)^2+(.068a)^2}
 \right\}.
\]
The sign in the high horizontal bound follows from \(.763+.068H<2\cos(\theta/2)\) throughout the permitted box. We compared this explicit upper bound to \(3r\) after replacing \(d_s\) by \(d\). The complete outward-rounded certificate has 23 leaves: 2 fail the half-translation threshold, 12 fail the inward-ball diameter, and 9 admit a strictly better explicit alignment. Their smallest certified positive slack is \(1486/262144\). There are no unresolved leaves. This argument includes all initial horizontal offset directions and both components of the full Euclidean group, since one explicit proper alignment already suffices for the upper bound.

## Actual computations and the preceding larger tilt

[Exact two-branch calculation](../scripts/r940_certify_the_complete_rigid_alignment_of_the_lower_tilt_true_port_and_exclude_parallel_translating_caps_on_the_same_oval.py), blob 9d192c4584058de0bb83200750ac52d4bde69e2d. Run 47822977746, job 146641951452, produced artifact 16061870444, 1,393,327 bytes, SHA-256 a87cf4ce2799d199d66b602c330929cf6e079059fdf5c72767d0e878d8fb4a77. The 23-leaf certificate has SHA-256 abd39a12c1aab7abb92179bed60ac2659ef69c546eee3e7baca7d5bd014a3771. It also contains the new 99-by-131 six-jet world field, both actual hard interfaces, and every new hard-ball interval.

On the preceding \(180/181\) input, [the complete bounded Darboux calculation](../scripts/r940_evolve_the_complete_single_port_darboux_frame_with_bounded_bending_and_test_the_actual_closed_cartesian_shoulder.py), blob 5b9bee4a4bea523ad5e2377b779ef27b1d78829b, coupled 235 controls to actual Gram, focal, ordinary-ball, opposite-ball and diameter rows. After 290 optimization steps the raw axial control norm was below .923, but the raw end-position error was 5.0113 and the terminal rotation difference had Frobenius norm 2.82825. Closing the two physical collars gave held Gram peak 4.11799 and curvature magnitude 10705.8, with diameter 10.4176 and required-ball diameter 11.7834. The full directional-derivative relative difference was \(1.52\,10^{-9}\). Run 47821199611, job 146635856750, artifact 16058319858, 10,686,729 bytes, SHA-256 eaa9794137241a5578b107ace3e3229429ab1589dd318f8342948c3cde9421f5. Bounded raw rod controls did not transfer through this large physical closure correction.
