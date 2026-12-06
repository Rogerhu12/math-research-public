# Both complete side ribbons and the whole spherical disk satisfy all ordered rolling-ball inequalities

Use the [two complete common-metric ribbons and their true spherical overlap](R940-two-complete-side-ribbons-with-one-exact-metric-join-the-flat-helical-rim-seats-to-open-subsets-of-the-same-positively-curved-polar-disk.md). Their half-width is \(W=.075\), their product intervals have length 6.44, the retained sphere has radius 2 and aperture \(\alpha=.13\), and the rolling radius is \(r=.991\). For every phase \(.02\le\lambda\le1\), every pair among these three physical components satisfies
\[
 |Y(q)-Y(p)-dN(p)|\ge r,\qquad d\in\{-r,r\}.
\]
This covers their full widths and the interior of the spherical disk. The strips retain their earlier open joins and exact common first form. Comparisons with the rest of the original translation disks and helical annulus are separate.

## A complete graph for the positive-side ribbon

Write \(C_\lambda(s)\) for the positive planar side rail, \(n\) for its left unit normal, and translate the spherical center to the origin. Its product part is \(C_\lambda(s)+w e_z\). On the terminal interval set \(\Delta=.26,\ z=(s-6.44)/\Delta,\ \beta=.26-(s-6.44)/2,\ n=(\cos\beta,\sin\beta,0),\ t=(\sin\beta,-\cos\beta,0)\). Here \(n_s=t/2\). The physical chart is \(Y=a n+w e_z,\ a=2+\chi(z)f(w)\), with \(\chi=10z^3-15z^4+6z^5\) up to \(z=1\), then one. The spherical profile \(f=\sqrt{4-w^2}-2\) is extended without altering any physical point. Retain it up to \(w_0=.082\). For \(w=w_0+Dt,\ D=.1,\ 0\le t\le1\), write \(f_0,v,b\) for its true value, first and second derivatives at \(w_0\), and set
\[
 f=f_0+Dv(t-t^3+t^4/2)+D^2b(t^2/2-2t^3/3+t^4/4).
\]
Continue by its final constant and use the even reflection for negative \(w\). Endpoint first and second jets coincide.

With \(m^2=1+(2a_s/a)^2+a_w^2\), the normal is \((n-(2a_s/a)t-a_w e_z)/m\). The Gram matrix in \((s,w)\) is \({\rm diag}((a/2)^2,1)+ da\,da^T\). Taking the positive-normal Hessian convention, the three entries of \(m\,II\) are
\[
 a_{ss}-a/4-2a_s^2/a,\qquad a_{sw}-a_s a_w/a,\qquad a_{ww}.
\]
On both transverse pieces 68 and 348 Arb boxes cover both full parameter rectangles. Every first minor of \(I\pm r II\) exceeds .01977, and every determinant exceeds .001124. The projected speed \(x_s>.11550\) and both signed-center \(y\)-coordinates exceed .12025. The constant transverse extension is covered by the endpoint boxes.

Before the original rail starts extend its straight first dwell indefinitely. After the terminal transition, continue the circular rail to any desired \(\beta_*>0\) below the physical cutoff \(.10\). Taper the signed curvature from \(-1/2\) to zero in arclength less than \(\beta_*\), with no values outside \([-1/2,0]\), then continue along its straight tangent. On this final extension \(Y=C+fn+w e_z\). Its curvatures up to common sign are
\[
 \frac{\kappa_C}{(1-\kappa_C f)\sqrt{1+f'^2}},\qquad
 \frac{f''}{(1+f'^2)^{3/2}} .
\]
The computed tail margin for \(1-r\max\{1/(2-|f|),|f''|\}\) exceeds .02019. The tangent maintains positive \(x\)-component throughout. The source centerline has positive \(x_s=\cos\gamma\) on its entire physical rail as established in the [continuous meridian construction](R940-two-complete-fixed-length-mirror-meridians-and-one-separated-positively-curved-round-disk-exist-through-the-entire-translation-disk-motion.md). The result is a complete graph over \((x,w)\).

For \(|d|<r\), the regular offset \(Y+dN\) has the same unit normal with positive \(y\)-component. Its projection to \((x,w)\) is a local diffeomorphism, and differs from identity in graph coordinates by a vector bounded by \(r\). It is proper, hence covers the plane once. At fixed projected point the derivative of the graph height in \(d\) is \(1/N_y>0\). All open normal segments are therefore disjoint. Properness supplies a minimizing surface point for any alleged intruding ball. Its displacement to the center would be normal, contradicting the injectivity just proved. Continuity gives both endpoint radii. In particular this proves the product-to-transition inequalities in both orders for all separations. Reflection in \(y=0\) can only increase the distance from a positive \(y\)-center to a positive \(y\)-target. The center sign on the terminal spherical part is the sign of \((2+d)\sin\beta\) times the nonnegative radial projection. On the product it follows from the known strict planar center clearance. This proves the opposite-ribbon tests as well.

## Reduction to whole-sphere feet

For a source \(P=a n+w e_z\) in the transition, test the three vectors \(C=P+dN,\ d=0,\pm r\), with spherical center as origin. They all have \(C_x,C_y>0\). When maximizing \(C\cdot u\) on \(|u|=1,\ u_x\ge\cos\alpha\), the transverse azimuth is that of \((C_y,C_z)\). The height of the corresponding point \(2u\) has absolute value
\[
 \min\left\{2|C_z|/|C|,\quad 2\sin\alpha\,|C_z|/\sqrt{C_y^2+C_z^2}\right\}.
\]
A further 212 exact-cover boxes give upper bound \(.082-.00001982\), and \(C_y>.13060\). Hence this minimizing point is in the spherical part of the auxiliary graph for some \(\beta_*>0\). For a spherical source the distance to \(P\) is minimized over its signed centers \((2+d)u\) by the same \(u\) for \(C=P\). Thus the graph proves both orders for the whole spherical disk. Points already on the spherical continuation are covered by the ordinary sphere bound.

For a product source the two offsets have axial coordinate \(x-d\sin\gamma\), increasing since its derivative is \((1-d\kappa)\cos\gamma>0\). The inward center therefore has maximum coordinate \((2-r)\cos(.26)\). Every spherical point has coordinate at least \(2\cos(.13)\), leaving an axial distance greater than \(r+.01703629\).

The side-rail radius \(R(s)\) has its minimum at an endpoint or a horizontal tangent. Ten directed phase intervals give \(R(0)>1\). The other endpoint is \(R(L)=2\sin(.26)\). At an interior minimum, positive axial speed gives \(\cos\gamma=1\); the signed planar clearance gives \(R>r\). Hence \(R\ge2\sin(.26)>(2+r)\sin(.13)+.12642\). This also bounds the outward product-center radius \(R+r\cos\gamma\) from below. For each spherical latitude with transverse radius \(\rho\), comparing an arbitrary azimuth \(\phi\) against its positive meridional point adds
\[
 w^2-2w\rho\sin\phi+2C_y\rho(1-\cos\phi)
 \ \ge\ (w-\rho\sin\phi)^2
\]
whenever \(C_y\ge\rho\). Use \(C_y=R+r\cos\gamma,\ \rho\le2\sin\alpha\) for the outward product source, and \(C_y=R,\ \rho\le(2+r)\sin\alpha\) for either spherical source. The remaining planar comparisons are precisely the earlier verified meridian-to-true-cap tests.

The [directed kernel](../scripts/r940_certify_every_ordered_rolling_ball_between_both_complete_isometric_side_ribbons_and_the_entire_positive_spherical_disk_using_complete_graph_extensions.py) has blob 272298a84e5a76982c29cc5bdd7e7ba9390e6b93 and configuration 20281012822d8ad35a78fa8a6eb6fa6568347067. Trigger fe4c4ef8a54bbb087e6f42d99c4f6fe563c12867 ran job 146248161838 in run 47702076796. Wall time including imports was .654912542 seconds. Artifact 16008883436 has 1,873 bytes and SHA-256 3d804edd47cbb1cec8e621a5e4e0fc3db5cae153eb0d9fbaa8b9c1950e24d4ee. The earlier diameter \(D_0\le9.9047031\), unmarked displacement \(>.5789635721\) and four-point bound \(>2.982138\) persist. The remaining boundary sectors still require common-metric surfaces and comparisons with the rest of the object.
