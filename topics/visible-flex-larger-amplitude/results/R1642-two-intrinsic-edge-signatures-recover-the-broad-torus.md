# R1642. Two intrinsic edge signatures recover the broad torus

Consider the whole broad construction of [R1607](R1607-two-macroscopic-quarter-screw-torus-families.md). One may vary the actual centerline curvature, the section radius, the ramp length and the angle of section turning. Each can be an arbitrary real analytic function of the longitudinal label with period $\pi/2$, continuous in the motion with its spatial derivatives. Keep the R1607 twist $\tau(q)$, straight width $2b$, tilt $\eta(q)$ and density law. Keep the closed frame convention and the same type of ramps at both front edges. Allow also a uniform change of center speed and an overall similarity. Among these surfaces a continuous path with **one exact metric in any continuous material registration** starting at the original torus is constant modulo rigid motions. In particular no degree of Fourier refinement in those four functions can supply the flex.

The returning characteristic in [R1637](R1637-a-returning-characteristic-forbids-any-C2-extension-of-the-moving-front.md) tested a given front motion with arbitrary material extensions at a particular time. Here the entire front motion can change. The two analytic ramps are essential. The result survives changes of their physical widths and changes of the coefficient of a much higher order angular rotation. The [spatial continuation trials](../notes/2026-12-10-r1642-full-space-and-curvature-continuations.md) include a second family without these ramp hypotheses. Neither the proof nor the sampled fits give a ppm impossibility theorem.

## Fixing the face without prescribing labels

Use positive pre-density ramp length $d(q)$, radius $R(q)>0$ with $\pi R>d$, and turning multiplier $f(q)$ in $\sin^3(\alpha) f(q)$, where $\alpha$ is the ramp angle. Use $\kappa$ for the moving frame coefficient, with $T'=\kappa H,H'=-\kappa T+\tau B,B'=-\tau H$. Assume its mean is nonzero. The center derivative is $a T$ for a spatial constant $a>0$ and the total scale is $\lambda>0$. We may assume $a>.5$ by continuity up to any first attempt to leave that range.

Write the two straight edges before scaling as $z=\pm b$ on the front, and use a coordinate $y$ pointing from each edge into the respective ramp, equal to pre-density distance multiplied by $1+e$ where $e$ is the fixed coefficient in the speed density $1+e\cos^{12}\alpha$. The analytic straight continuation has $z=\pm(b+y)$ there. At either edge its normal direction is $(z\tau,a,0)$ in the moving frame. Its axial second derivative dotted with this vector is
$$
 A_z^a=\kappa(a^2+z^2\tau^2)-az\tau'.
$$
It cannot vanish identically since the summands are respectively periodic and antiperiodic over a quarter, and $\kappa$ is not identically zero. The first correction to position has order five and is a nonzero multiple of $H+\eta T$. The normal component is nonzero since $|z\tau\eta|<.011$. Thus at a dense open subset of each edge the curvature has a one-sided cubic discrepancy from its straight continuation. Neither the unit normal nor the first form changes through this order.

Use the curvature locus with no $C^3$ neighborhood. It is intrinsic for these $C^3$ metrics. Indeed the isometry equation for the connections raises a $C^2$ registration to $C^3$. Both front circles are isolated connected components of this locus, including the exceptional points by closure. The union of any one of the moving circles pulled back to time zero is a connected subset of that fixed locus by continuity. It therefore stays in its original circle, and a circle embedded there fills the whole circle. This works even when the seams change their material coordinates in the original parametrizations. The intervening front annulus is preserved since the two possible complementary annuli cannot be interchanged continuously.

The metric on this annulus is
$$
 \lambda^2\{dz^2+(a^2+z^2\tau^2)dq^2\}.
$$
Its width within the annulus equals $2\lambda b$. Its edge length at scale one increases strictly with $a$. Intrinsic invariance forces $\lambda=a=1$ throughout, which also justifies the temporary restriction on $a$. Equality in the inequality bounding path length below by the change in $z$ holds between the edges only on monotone generators. Thus the isometry keeps $z$ and sends $q$ to a function of $q$ alone. The middle line then forces a circle isometry, and the other lines require preservation of $\tau^2$. This is a nonconstant trigonometric polynomial, so the group of such circle isometries is finite. Continuity from the identity fixes $q$ itself. One can always use the initial registration to label the common material surface.

## Intrinsic coefficients of successively higher order

Here is a comparison that avoids any assumption of spatial analyticity for the registration itself. Along the identified edges take outward (into the ramp) unit-speed intrinsic normal geodesics at each $q_0$. The two metrics agree on the ruled side. Suppose in the two physical charts $(q,y)$ the positions, after placement, first differ at order $m\ge5$ by
$$
                 y^m V(q)+O(y^{m+1}).
$$
The comparison also works against each map's own straight continuation before the centerlines have been matched. Use one-sided smooth expansions. The metric difference is $O(y^{m-1})$ and the connection difference $O(y^{m-2})$. The two geodesics in coordinates at length $s$ differ by $O(s^m)$ in position. Indeed their initial velocities are $(0,1)$, the change in acceleration at the same coordinates and velocities is $O(s^{m-2})$, and the other acceleration difference is Lipschitz in position and velocity. Integrating and using Gronwall first gives velocity difference $O(s^{m-1})$ and then the position claim.

Let $D=1+b^2\tau^2$, $A_z=\kappa D-z\tau'$ at $z=\pm b$, and $N=(z\tau T+H)/\sqrt D$. Only the $yy$ coefficient of the second form can change at order $m-2$. Thus the difference in the two Gaussian curvatures evaluated at **equal geodesic distance** from the identified edges is
$$
 s^{m-2}\frac{m(m-1)A_z}{D^{3/2}}\, N\cdot V+O(s^{m-1}) . \tag{1}
$$
All coefficients in this display are at $q_0$. Bounded first curvature derivatives absorb the geodesic position error. For the separate straight comparisons the continuation has intrinsic metric $dy^2+(1+(b+y)^2\tau^2)dq^2$ in both charts and hence the same curvature at the same normal distance from the same edge point.

On either side the outgoing ramp derivative in $y$ has components
$$
 \frac{1+e\cos^{12}\alpha}{1+e}
 \left(-\sin\alpha\,\mathcal R_{\sin^3\alpha\, f}(\eta,1),\
              \pm\cos\alpha\right)
$$
where $\mathcal R$ rotates in the $(T,H)$ plane. The same transverse sign on the two sides follows by using the suffix integral at the lower edge. In the ramp formula put $t=y/((1+e)d)$. Then
$$
 \alpha=\frac dR t^4(5/2-3t+t^2)=U y^4+W y^5+O(y^6),
 \quad U=\frac{5}{2(1+e)^4d^3 R},\quad
 W=-\frac3{(1+e)^5d^4R}.
$$

First subtract each straight continuation. The position term of order five is $-U(H+\eta T)/5$. Formula (1) makes the two quantities
$$
          U(\kappa D-b\tau'),\qquad U(\kappa D+b\tau')
$$
intrinsic, since the removed factors $-4(1+z\tau\eta)/D^2$ are known and nonzero. Their difference determines $U$ wherever $\tau'\ne0$, hence everywhere by continuity. Their sum gives $\kappa$ everywhere. Integrating the frame and center equations now aligns the two full centerlines and frames by a single rigid placement.

At order six compare the actual positions directly. The difference coefficient is $-\Delta W(H+\eta T)/6$. Formula (1) and equality of intrinsic curvatures give $\Delta W=0$ on the dense open set where $A_b\ne0$, hence everywhere. Since $W/U=-6/(5(1+e)d)$, this determines $d$ and then $R$ separately. No inspection of the other end of the ramp was needed.

Finally only the turning multiplier can differ. The rotation acts on the transverse component, which already vanishes to order four. The velocity difference has leading term $U^4y^{16}\Delta f(T-\eta H)$. After integration the first possible position difference thus has coefficient $V=U^4\Delta f(T-\eta H)/17$ at order seventeen. Formula (1) forces
$$
              A_b(b\tau-\eta)\Delta f=0.
$$
The analytic factor $b\tau-\eta$ cannot vanish identically since $\tau$ is quarter-antiperiodic and nonzero as a function and $\eta$ is quarter-periodic. Hence $\Delta f=0$ everywhere. This identifies the full section by its prescribed law away from the edges as well.

The original labels are fixed on the front. Once the image has been aligned, the remaining registration is an intrinsic isometry equal to the identity there. It fixes the entire connected torus by uniqueness of geodesics in successive normal neighborhoods. This rules out both forms of displacement in this class. A change to the front or a genuinely different continuation law can escape this argument.
