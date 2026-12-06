# A side meridian excludes the full range of positive round hemispheres in the longitudinal graph class

Take the actual two hard disks, original receiver of radius \(1.15\), and full rectifying annulus of width \(0.15\). They give \(D_0>9.8797452\). Consider completing its free rim to the equator of a positive round hemisphere of radius \(R\), centered at \((c_\lambda,0,-1.015)\), with its pole in the positive \(x\) direction. Allow \(R\) and the whole center trajectory to be chosen. Suppose the new bridging annulus is a regular increasing-\(x\) radial graph, carries the two spatial reflections in the given material coordinates, and has the same designated side meridian across phases. Assume \(D_0\le9.941\). Then the candidate cannot simultaneously have reach \(0.1D_0\) and a common material metric within one part per million.

Write \(r=.9879\), strictly below the necessary reach from the true included diameter. In the positive side mirror the joining meridian is \((x,y(x),-1.015)\). It is a surface geodesic since it is the fixed curve of a spatial reflection. Its signed plane curvature has magnitude at most \(1/r\). If its ordinate had an interior minimum below \(r\), the negative side mirror would furnish a point of the surface at chord \(2y\) on the same normal line, implying reach at most \(y\). Both ends have ordinate at least \(r\) because the source has ordinate above \(3\) and the hemisphere requires \(R\ge r\). Consequently \(y\ge r\) on the entire segment.

## Upper bound on the initial side length

Let \(X=c_0-x_0\) be its horizontal span, \(Y_0\) its starting ordinate, and \(g_0<0\) its starting heading relative to the positive \(x\) axis. The terminal heading is zero at a true hemisphere equator. Put \(u=\sin g\). The curvature inequality reads \(|u_x|\le1/r\) and \(dy/dx=u/\sqrt{1-u^2}\). Reaching the first zero of \(u\) consumes at least \(-r\sin g_0\) in horizontal width. Thus all subsequent excursions together have width at most \(U=X+r\sin g_0\); \(U<0\) already excludes the case.

On one excursion starting and ending at zero, the speed envelope is bounded by the tent \(r^{-1}\min(x,a-x)\) on a horizontal interval of length \(a\). Hence the maximum rise or descent is bounded by
\[
 F(a)=2r\bigl(1-\sqrt{1-(a/(2r))^2}\bigr),\qquad 0\le a<2r.
\]
Set \(F(a)=+\infty\) for \(a\ge2r\). This increasing convex bound is superadditive before the cutoff and so bounds the sum over disjoint same-sign excursions of any countable multiplicity. Denote the total rises by \(A\). After the first zero, the coordinate begins at or above \(r\) and ends at \(R\), so \(A\le R-r+\) total subsequent descents. The positive and negative horizontal lengths add to at most \(U\). At least one is at most \(U/2\). Therefore
\[
 A\le \min\{F(U),\ R-r+F(U/2)\}.
\]
The signed total decrease is \(Y_0-R\), hence the unsigned vertical variation is \(Y_0-R+2A\). Moreover \(1\le\cos g+|\sin g|\), and the integral of the excess along the first turn has the explicit lower bound
\[
 r\int_{g_0}^{0}(\cos g-\sin g-1)\,dg
 = r(1-\sin g_0-\cos g_0+g_0).
\]
This uses \(|g_s|\le1/r\) with true arclength \(s\); the heading need not change monotonically. It follows that
\[
 L_0\le X+Y_0-R+2A-r(1-\sin g_0-\cos g_0+g_0).
\]

The original receiver supplies a diameter constraint on \(c_0\). Its farthest point from the sphere center is at distance \(\sqrt{(\sqrt{c_0^2+4.4^2}+1.15)^2+.2^2}\). The opposite radial point on the sphere lies in the positive hemisphere because \(c_0>0\) and the receiver point has negative \(x\). The sum of this distance and \(R\) is an actual chord of the enlarged initial set. Consequently
\[
 c_0\le\sqrt{\left(\sqrt{(9.941-R)^2-.2^2}-1.15\right)^2-4.4^2}.
\]
The first-turn width also gives \(c_0\ge x_0-r\sin g_0>4.34\), whence \(R<2.62\).

## Lower bound at phase \(1/5\)

Write \(Y_2,g_2\) for the true starting ordinate and heading there. For any curve of length \(L_2\), the angular rate from either endpoint bounds \(\sin g(s)\) from below by the lower envelope obtained by rotating toward \(-\pi/2\) at speed \(1/r\), then staying there. The two endpoint intervals do not overlap since \(L_2\ge Y_2-R>r(\pi+g_2)\) throughout \(R<2.62\). Integrating \(1+\sin g\) gives
\[
 L_2\ge Y_2-R+r(\pi+g_2-\cos g_2-1).
\]
The directed Arb interval calculation below covers the full remaining range \(r\le R\le2.62\). Where the first-turn width permits a candidate, it gives \(L_2>1.003L_0\) and \(L_2-L_0>.02\). A common metric with relative spectral error \(\epsilon\) would give \(L_2/L_0\le\sqrt{(1+\epsilon)/(1-\epsilon)}\) on the fixed material arc. The ratio bound requires \(\epsilon>((1.003)^2-1)/((1.003)^2+1)>.00299\).

The hypotheses here include the mirror meridian and a sphere cut exactly at its equator. A shallower cap changes the terminal heading and length inequalities. An exact common-g completion with the same spatial mirror gives the same material reflection whenever its actions already coincide on a prescribed open native patch, by uniqueness of an isometry from its restriction to an open set. An arbitrary near registration requires the stated fixed-meridian hypothesis.

## Source and receipt

The run used 85 radius tests and certified 43 leaves with zero unresolved intervals. The true initial side endpoint has \(x_0\in[3.370077,3.370123]\), \(Y_0\in[3.307948,3.308052]\), and the later side ordinate lies in \(5.7157\pm .0000755\). [Directed source](../scripts/r940_certify_two_full_curvature_bounded_and_positive_radius_mirror_meridians_to_a_genuine_subhemispherical_fixed_metric_cap_at_five_poses.py) blob `d102042def73a289fff0b1df532fb8b696952546`, configuration `f9ced06e00760ffaf1f45ae77dfe2fa4f0ac843f`, trigger `c99a09ed1ce5f7f48b6a254cf924b605db0af390`. Run `47692006780`, job `146216395429`, artifact `16005885709`, 4078 bytes, SHA-256 `6f98c68f1164c3a74831f00c82cdecd86680b6336fc159f4b1696ae2727c67a8` retains the entire radius partition and genuine mirror frames.
