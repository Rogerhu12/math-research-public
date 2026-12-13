# The second meridian clears the three polar components and the two compression disks are disjoint

Take the [length-8.55 meridian at \(88/192\)](R940-a-second-full-length-meridian-on-the-three-pole-screw-has-a-uniform-finite-contact-window.md) on the same moving three-pole handle. At every pitch the entire meridian clears the two original polar regions, their original waist, the relocated third hemisphere and the polar return ribbon including its final full circular segment. At \(R=.87\) the two orders of opposite signed centers have distances greater than \(1.740504\) and \(1.7400100061\). The initial mixed inward-center diameter against all these components is less than \(6.914813\).

The new **complete planar compression disk** and the reference primary disk at \(121/192\) are at least \(0.15050719\) apart at every pose. This concerns the disk interiors as well as their boundaries. Together with the [entire .805-wide material tongue](R940-the-closed-convex-meridian-clears-the-entire-sweeping-tongue-of-the-three-pole-handle.md) and the finite contact window, the remaining opposite-center check is on the other latitudes of the moving old screw. Positive-width attachment and a closed thick metric completion require further arguments.

The [actual hyperbolic return](R940-two-genuine-polar-disks-on-the-same-exactly-isometric-thick-punctured-torus.md) agrees with the circular waist on the stated rigid arc. The closing controls in the short crossing window give convergence of the complete waist and its conormals in the first-jet norm as the construction windows shrink. Thus the displayed strict bounds for the reference data transfer with any stipulated smaller strict margin to sufficiently small positive windows. In particular the modified primary waist bounds a small first-jet deformation of its flat disk. One can fill its plane projection using a short collar and extend the small height by a smooth cutoff. Along its edge the disk's inward tangent retains a strict component in the direction of the interior surface normal. A sufficiently short inner collar therefore lies in the open inward balls, and compact subsets of the disk interior retain the original strict ball covering. This gives an actual disjoint compression disk with separation greater than .15050. The exact half-space calculation below uses the reference disk.

## Relative frame and polar domains

Use the material meridian with \(s=0\). In its co-rotating frame write \(g=j^2-h^2\), \(d=j'/\sqrt{K_m}\), and use \(K_m\) for the meridian coefficient of the source metric. The old frame has axial direction \(T/|T|\) at \(121/192\) and its origin is the center of the original unit disk. The new frame is fixed by the physical derivatives at \(88/192\), using the same three-degree rotation of the old inward-center tangent as in the six-profile construction.

The integrator goes from the first station to the second in the actual relative rotation and height. Write \(\gamma=(1-h^2/j^2)\zeta'\). In orthogonal meridian coordinates, \(\gamma/\sqrt{K_m}\) is the axial component of a unit geodesic tangent. The global curvature bound \(1/.92\) therefore gives
\[
 |\gamma'|\le |K_m'|/(2\sqrt{K_m})+K_m/.92,\qquad U'=-h\gamma/g.
\]
The checker encloses the midpoint integral error over every step of length \(\Delta w\) by the corresponding first-derivative bound times \((\Delta w)^2/4\). It restores the material shear \(L(w)-L(w_0)\) in both the angle and the height.

For the normal and its derivative it intersects the original directed frame with independent formulas. The circumferential and axial components are \(N_\phi=hd/(\omega\sqrt g)\) and \(N_z=-d/\omega\). For \(T_h=h^2\), the squared radial component \(D=N_\rho^2\) satisfies
\[
 \partial_{T_h}D=(1-D)\big((j(w_*)^2-T_h)^{-1}-(j(w)^2-T_h)^{-1}\big),
\]
where \(w_*\) is the already certified maximizing latitude for the screw frequency. The sign follows from the true branch on the meridian. The calculation also differentiates the two explicit components with respect to \(w\), recovers the radial derivative from unit length when permitted, and includes the rotation of the cylindrical basis.

The finite records use one-degree cells on the original fixed assembly. They use the actual southern angular sectors and neck, the positive elbow \(86^\circ\) to \(224^\circ\), the northern sphere sector \(84^\circ\) to \(226^\circ\), its polar windows, and the existing oriented circular return ribbon. The reference waist for these directed numbers is a complete unit circle in its plane. For a new center \((X,Y,Z)\) its squared distance to the opposing waist center circle of radius \(b\) is \(X^2+(\sqrt{Y^2+Z^2}-b)^2\). The initial farthest test has the plus sign. The existing full-hemisphere and full circular terminal-arc extrema are evaluated separately. Thus near a waist extremum the entire circle is covered at once.

## Whole moving profiles and the two disks

For each of the 256 closed normal-angle sectors the code finds every core vertex that can support that sector by checking the two adjacent edges. In coordinates about the center of the angular sector the two componentwise supports for an interpolated edge are enclosed by the positive convex weights of the two profile records. The added normal is scaled by \(.9\pm R\). The resulting rectangles are divided to widths of at most .025 before transforming into the frame of the first meridian. Integer box distance comparisons take place in millionths with outward rounding and checked coordinate bounds. The initial upper bound against the third hemisphere uses all original core vertices and the extra inward offset \(.9-R\).

For the disk test let \(x\) denote the \(121/192\) axial coordinate, so its complete old disk lies in \(x=0\). If \(C,e,N\) are the origin and orthonormal planar basis of the new profile, the largest \(x\) on its filled disk is exactly
\[
 C_x+h_{K_t}(e_x,N_x)+.9\sqrt{e_x^2+N_x^2}.
\]
The support for \(K_t\) is the weighted sum of the two polygon supports, each determined by its full vertex list. Across 24 clock groups, 34 time visits and 29 positive leaves give an upper bound of \(-.15050719985\) for this coordinate. The entire filled second disk therefore stays strictly on the negative side.

At the common point of the old moving screw and the new meridian, write \(T=X_w\), \(M=N_w\), and let \(e,E\) be the new meridian tangent and axial unit vectors. Averaging the two already certified quadratic contact remainders in the limit at the common point gives
\[
 (T\cdot E)^2-R^2\bigl(|M|^2+(e\cdot M)^2\bigr)>.04000073 .
\]
In particular \(|T\cdot E|>.2\) throughout the motion. The two material curves meet transversely in the common tangent plane with a fixed intersection sign.

## Directed execution

The [checker](../scripts/r940_price_every_convex_crosscut_pose_against_the_three_complete_polar_materials.js) accepts clock groups 0 through 23, or the argument \(\texttt{disks}\) for the separate filled-disk comparison. The polar run used 900 quadrature steps between the two stations. It visited 430 time cells, accepted 227, priced 2,646,043 signed center boxes, and had no pending cell. The maximum dyadic depth was seven. The counts of accepted cells were
\[
 (2,2,2,1,2,2,2,2,2,2,2,2,3,4,4,4,5,8,8,11,16,20,35,86).
\]
The third-hemisphere lower bounds taken separately exceed \(4.23245763\) and \(3.94979039\). The initial upper bounds are \(6.91481232\) on the fixed polar tables and ribbon, \(4.71490672\) on the original waist, and \(6.82086786\) on the relocated full end. The disk-plane calculation uses 320 integration steps for each time cell and encloses all its own time intervals.
