# R1677. Unequal sectors at one aperture and the cost of radial drift

**Proved reduction.** A single disk as in [R1661](R1661-four-moving-marks-on-a-single-circular-disk-and-a-deep-backing.md) can use high and low marks with different radii and different absolute heights. We give the registration test with a smaller exterior and a necessary condition on **every** displacement of the compensated disk. The latter constrains the aperture available for closing it even if the characteristic curves between the sectors move. The [experiments](../notes/2026-12-10-r1677-unequal-apertures.md) test passage beyond unit radial derivative with changed profiles. They do not complete a disk.

## A common static input

Use the regularity, metric and planar two-jet of the disk in R1661. For $u_j=\pi/4+j\pi/2$ let the four positions on one latitude be
$$
 P_j=
 \begin{cases}
 A e(u_j)+z_+h & j\ {\rm even},\\
 B e(u_j)+z_-h & j\ {\rm odd}.
 \end{cases}
$$
Here $e(u)=(\cos u,\sin u,0)$, $h=e_z$, $A,B>0$ and the two heights are signed and may be interchanged. Require
$$
 W=\sqrt{(A-B)^2+(z_+-z_-)^2}\ \ge\ .5008,\qquad
 AB\ \ge\ (z_+-z_-)^2/2 .
 \tag{1}
$$

Use the following exterior in the same units as the starting circle of radius one. In the notation of R1661 use top annulus up to $1.0001$, upper bend radius $.25055$, cylinder ending at $z=-.30$, lower bend radius $1$, and coefficient $10^{-6}$ instead of $10^{-5}$ multiplying $1/\sqrt{\sin 2\beta}$ on both bends. Thus the cylinder radius is $1.25065+\eta$ and the bottom disk has radius $.25065$ and depth $1.30+\eta$, with $0<\eta<.000004$. The comparison bends relative to $O=-.28h$ now give
$$
 \sqrt{1.0001^2+.02945^2}+.25055+2\eta<1.252,\qquad
 \sqrt{.25065^2+.02^2}+1+3\eta<1.252 .
$$
The inward meridian offset of R1661 applies at radius $.25055$. Require an initially embedded assembly with $|F-O|<1.252$ on the disk and both static chord tests of R1661 at $\rho=.2505$.

As in R1661, use $F_t(v,u)=R_{-t}F(v,u+t)$ on the disk for $0\le t\le\pi/2$ with rotation about $h$, and keep the exterior fixed. Before adding bumps all these images rotate rigidly, so the static tests ensure the required tube at every time. The planar two-jet gives the $C^2$ attachment and the radial metric is fixed on the full movie. Add the five sufficiently small bumps of R1661 on the top ring at radius $1.00005$. By its compactness and curvature-maximum arguments this gives $D_0<2.504$, all-time reach at least $.25045>.1D_0$ and positive image separation. Indeed the disk still has only its pole as a possible strict positive local curvature maximum. The four uniquely distinguished noncoplanar bump centres force any congruence to be the identity, and equality of the disk images would force the boundary-fixing isometry to fix the four marks.

For $(Q,b)\in O(3)\ltimes\mathbb R^3$ compare $Q P_j+b$ to the new positions at $\pi/2$. With $\bar z=(z_++z_-)/2$, the exact mean squared error is
$$
 |b+(Q-I)\bar z h|^2+(A-B)^2+
 AB(2-Q_{11}-Q_{22})+\tfrac12(z_+-z_-)^2(1+Q_{33}).
$$
The opposite pairs cancel all horizontal-vertical cross terms. If $Q_{33}\ge0$ then $Q_{11}+Q_{22}\le1+Q_{33}$ by the singular values of the horizontal block. Thus the maximum error is at least $W$ by (1). If $Q_{33}<0$ use the vertical chord from an unbumped point of the ring at radius $1.00005$ to the lower bend. Its length exceeds $.30+\sqrt{1-(1.00005-.25065)^2}>.96$, since the small radial correction is positive on that bend. Its endpoint errors have maximum greater than $.96/\sqrt2$. This proves $\delta_{\rm mat}\ge.5008>.2D_0$ for the proposed static input.

## Width of any compensated displacement

Now measure distances in units of a reach lower bound $\rho$ for the original body, with $D_0\le10\rho$. Write $d$ for the radius of the planar starting circle in these units. The two opposed interior unit balls tangent there require $D_0/\rho\ge 2(d+1)$, since the enclosed body and its boundary have equal diameter. Hence $d\le4$.

At any time and any angle, take the initial and compensated positions of the **same** label at unit-speed meridian length $T>0$ from this circle. Their meridians start at the same point with the same unit tangent $-e$. Let $Y$ be their nonzero difference in these units, $a=|Y\cdot e|/|Y|$, $\theta=\arccos a$. Then
$$
 |Y|<G_T(a)=
 \begin{cases}
 2\sqrt{1-a^2}(1-\cos T) & T\le\theta,\\
 T-\theta+(2-\cos T)\sqrt{1-a^2}-a\sin T & \theta\le T\le\pi-\theta,\\
 2T-\pi+2\sqrt{1-a^2} & T\ge\pi-\theta .
 \end{cases}
 \tag{2}
$$
Indeed project the difference onto its unit direction. Each meridian is a geodesic with absolute curvature at most one, and the initial angles for the two signed projections are $\theta,\pi-\theta$. The unit projected speeds are bounded above by $\cos((\theta-s)_+)$ and $\cos((\pi-\theta-s)_+)$. Integration gives (2). Equality would require the tangent on at least one meridian to turn at unit speed immediately, whereas both meridians start with zero curvature.

In particular
$$
 G_T(a)\le G_T(0)-c_T a^2,\quad
 G_T(0)=\begin{cases}2(1-\cos T)& T\le\pi/2,\\
 2+2T-\pi&T\ge\pi/2,\end{cases}
 \quad
 c_T=\begin{cases}\min(1-\cos T,4/(3\sqrt3))&T\le\pi/2,\\
 4/(3\sqrt3)&T\ge\pi/2.
 \end{cases}
$$
For the proof write $G_T(a)=f_T(a)+f_T(-a)$ where $f_T(q)$ is the integrated bound with initial angle $\arccos q$. The two formulas agree in first derivative at their transition. The second derivative is $-(1-\cos T)/(1-q^2)^{3/2}$ on the first part ($T\le\arccos q$) and $-1/((1+q)\sqrt{1-q^2})$ on the second. Both are at most $-c_T$. This proves the inequality by integration and continuity.

The identity registration is available at every time. Therefore any such movie achieving the target has some label with $|Y|\ge.4(d+1)$, forcing
$$
 d-T<4-\pi/2 .
$$
For $T\le\pi/2$ use $d<4-5\cos T$ and the chord bound $\cos T\ge1-2T/\pi$. For larger $T$ use $d\le4$ directly. This is a bound on remaining radius under straight continuation. The actual intermediate meridians may already have turned. For the witnesses in (1) use $|Y|=W/\rho$ and $a=|A-B|/W$ in (2). They pay a directional loss even when the additional radial difference helps the registration bound.

## Moving the separating characteristic

On the positive side of the characteristic use the variables in [R1674](R1674-the-radial-derivative-must-exceed-one.md), with $L=1$, $P=\phi$, $w=M/Q$ on the edge parametrized by $X$. The angular coordinate and transverse slope satisfy
$$
 \gamma'=-\phi,\qquad w'=a\phi-bw+gw(1-\phi w)
$$
by its equation (3). Here $a,b,g$ are the coefficients in that equation. Across the edge use reflected angular coordinates, opposite second-form sign and data $-\phi,-w$. The edge equations are invariant under this simultaneous change. Formula (4) there makes the pure entries odd and the mixed entry even under negation of $\phi,w$ **before** the coordinate reflection and sign change. Thus the physical tensor agrees continuously at the separating curve. Its Codazzi identities hold weakly across the curve by cancellation of the boundary terms.

One can now use mirrors at $u=\pm\pi/4$ with the same sign of the tensor on either side of each mirror. If both incoming fronts reach the mirror with reflected data, uniqueness in the regular Goursat chart enforces the reflection there, giving zero mixed entry on it. The opening and its reflections can use the same law of $r$ while the two mirror data differ from one another. This matching calculation presupposes regular charts and the indicated traces. Neither the local equations nor the measured passage through unit radial derivative ensures a complete annulus or its cap.
