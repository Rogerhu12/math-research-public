# R826. The actual thick cap geometry forces the principal two-ray winding branch

Keep the single R814 annular metric
\[
 g=(1+W(r)^2)\,dr^2+r^2d\phi^2,\qquad .075\le r\le .22,\quad 0<W<.677
\]
in the open annulus, its complete flat rim traces, the real eccentric outer cap of [R680](../../visible-flex-new-mechanism/results/R680-smaller-tilt-offset-cap-and-positive-hoop-curvature-phase-input.md), and the actual rigid inner cap. Consider an exact \(C^2\) isometric embedding of this material as a closed embedded surface, with the reflection and the ordered two true rim frames used in [R821](R821-full-angular-Codazzi-elimination-and-finite-tilt-cap-closure.md) and [R824](R824-full-odd-kernel-and-finite-angle-two-ray-closure.md). Let \(D\) be the diameter of its actual initial whole image. Assume its reach at the phase in question is at least \(.03D\). The outer rigid cap may have moved by a common Euclidean motion; use that motion to put it in its original frame.

**Claim.** If the actual relative inner rotation has its principal signed angle \(|\theta|<.274\), then the two lifted R824 ray angles satisfy
\[
 A_0=\theta,\qquad A_\pi=-\theta .
 \tag{1}
\]
In particular the integer \(k=(A_0+A_\pi)/(2\pi)\) is zero. This follows at each such thick configuration individually, without assuming an already constructed continuation from the rotational state. It applies to the target \(\sin\theta=.22\) on its prescribed small positive branch.

## The real retained outer cap gives a lower bound for the whole initial diameter

Write \(P\) for the original convex hull of the disk of radius \(.285\) in \(z=0\) and the remote point \(p=(.56,0,-.29)\). The actual smooth convex body \(K\) underlying R680 satisfies
\[
 P+B_{.04499}-.045e_z\ \subset K .
 \tag{2}
\]
This is the original distance-mollification and outer-parallel inclusion; it is an inclusion for the actual smooth body, not a replacement of its boundary by a polyhedron. Let \(v=(-.285,0,0)\) and \(u=(p-v)/|p-v|\). The width of \(K\) in this direction is consequently at least
\[
 h_K(u)+h_K(-u)
 \ge |p-v|+2(.04499)
 =\sqrt{.845^2+.29^2}+.08998>.983 .
 \tag{3}
\]
The last strict inequality follows, for example, from
\(.845^2+.29^2=.798125>.8931^2\).

The two supporting boundary points in (3) remain on the actual outer cap. Indeed the only part removed from \(\partial K\) is the interior circular top disk of radius \(.22\); every point of that removed open planar piece has only the vertical supporting normal. Neither \(u\) nor \(-u\) is vertical. Thus maximizers in these directions can be taken in the retained cap. Their distance is at least their projected separation (3). The whole initial image contains that rigid cap, giving
\[
 D>.983 .
 \tag{4}
\]
No claim that the whole diameter equals the cap diameter, or that the current moved annulus lies in \(K\), is needed.

## An exact material meridian has too little length to acquire an extra full turn

Every constant-\(\phi\) meridian of this radial metric, parametrized by its material arclength, is a unit-speed intrinsic geodesic. This follows directly from \(g_{r\phi}=0\) and \(\partial_\phi g_{rr}=0\). Its entire cap-to-cap length is
\[
 S=\int_{.075}^{.22}\sqrt{1+W(r)^2}\,dr
 <.145\sqrt{1+.677^2}<.1752 .
 \tag{5}
\]
For the last bound, \(1+.677^2=1.458329<1.208^2\), and \(.145(1.208)=.17516\).

For a \(C^2\) embedded surface of reach at least \(\tau\), every normal curvature has absolute value at most \(1/\tau\). One can see the precise implication used here directly from the two tangent balls: for \(0<t<\tau\), the balls centered at \(F(p)\pm t\nu_p\) contain no surface point. Along any unit-speed surface curve with initial tangent \(v\), expand
\[
 |F(s)-F(0)|^2\mp 2t\,\nu_p\cdot(F(s)-F(0))\ge0
\]
to second order at zero. It gives \(1\mp t\,\mathrm{II}(v,v)\ge0\). Let \(t\uparrow\tau\). Because a material meridian is a geodesic, its ambient acceleration is precisely that normal curvature times the unit normal.

On each of the two reflection meridians, the whole curve and its radial tangent lie in the fixed reflection plane. The continuous plane tangent has the real lifted rotation used in R824. With \(x=\log(r/.075)\), \(e=\sqrt{1+W^2}\), and its dimensionless radial shape entry \(a\), its signed rotation is \(\int e a\,dx\), while \(ds=r e\,dx\) and its normal curvature is \(a/r\). Hence
\[
 |A_0|,\ |A_\pi|
 \le\int_0^L e|a|\,dx
 \le \frac{S}{.03D}
 <\frac{.1752}{.03(.983)}
 <6 .
 \tag{6}
\]
The final strict comparison needs only \(.1752<6(.02949)=.17694\). This estimate bounds the total variation as well as the absolute net angle, so arbitrarily many opposite small rotations do not evade it.

## Both endpoint lifts are the principal lifts

The genuine ordered inner rim frame is a rotation \(R_y(\theta)\) of the outer one. In R824's fixed orientation the two opposite radial tangents therefore give integers \(j_0,j_\pi\) with
\[
 A_0=\theta+2\pi j_0,\qquad
 A_\pi=-\theta+2\pi j_\pi .
 \tag{7}
\]
If either integer were nonzero, the corresponding absolute angle would be at least \(2\pi-|\theta|>2\pi-.274>6\), contradicting (6). Thus both integers vanish, proving (1). In the exact potential coordinates this removes the apparent choice of a free winding fee:
\[
 \int_0^L V^+(x,0)\,dx-\int_0^L e_x(m-w)\,dx=0,\qquad
 \int_0^L V^-(x,0)\,dx=\theta .
 \tag{8}
\]
Together with R824's two-component diameter-position integral, these are necessary finite-angle conditions for this actual thick input. They hold for each configuration satisfying the stated exact hypotheses, whether or not it has already been joined to the original state.

## The same geometric conclusion at the actual positive Gram tolerance

There is also a version which needs no derivatives of the metric discrepancy. Let \(F\) be a \(C^2\) embedded realization with the same genuine cap positions and ordered frames, and suppose
\[
 (1-\varepsilon)g\le F^*e_{\mathbb R^3}\le(1+\varepsilon)g,
 \qquad 0\le\varepsilon\le10^{-6}.
\]
Assume its **actual spatial reflection** is exact: \(F(r,-\phi)=J F(r,\phi)\), where \(J\) is reflection in the fixed plane containing the two ordered rim diameters. This condition concerns the real Cartesian surface, not just parity imposed on an approximate shape matrix.

Then the curves with \(\phi=0,\pi\) are geodesics of the actual induced metric. To verify this without differentiating the Gram error, at a point on either curve the differential of the material reflection has one positive and one negative tangent eigenline. Equivariance and injectivity of \(dF\) place the positive eigenline in the reflection plane and the negative eigenline perpendicular to it. The unit normal lies in the plane. The unit-speed fixed curve has its acceleration in that plane and perpendicular to its tangent. Its tangential component in the other surface direction is therefore zero. This is precisely the geodesic assertion.

Each of those actual curves has length at most \(\sqrt{1+\varepsilon}S<.175201\), by the pointwise metric inequality alone. The same true normal-curvature bound from the reach now gives
\[
 |\widetilde A_0|,\ |\widetilde A_\pi|
 <\frac{.175201}{.03(.983)}<6 .
\]
Their actual endpoint frames are still (7), so the two genuine lifted angles again equal \(\theta,-\theta\). Thus an exactly reflected, closed, thick candidate cannot evade this winding conclusion by a small allowed Gram perturbation. The estimate does not demand any bound on derivatives of that perturbation.

For an approximate Gauss–Codazzi system the prescribed coefficient integral \(\int e a\,dx\) need not equal the actual curve angle \(\widetilde A\). The potential identities (8) continue to concern the exact compatible system, or a separate proved error comparison. This corollary gives the winding of the actual Cartesian rays; it does not identify unrelated coefficient residuals with physical angles.

The argument does not certify the reach of a candidate: it uses the required reach to identify its possible winding branch. Without exact spatial reflection, mere small pointwise Gram error would not make the radial coordinate curves geodesics, and this positive-tolerance argument would not apply. If the material is redesigned, its meridian length, retained cap width and ordered endpoint data must be checked again on that one new input.
