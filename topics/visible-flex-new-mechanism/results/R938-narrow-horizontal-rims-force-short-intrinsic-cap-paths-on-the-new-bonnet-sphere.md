# Narrow horizontal rims force short intrinsic cap paths on the new Bonnet sphere

**Proved.** The [new compact metric with two Bonnet cores](R938-a-new-compact-metric-with-no-belt-shortcuts-and-two-isometric-bonnet-cap-cores.md) correctly preserves all pairwise belt distances. Keeping its actual complete **terminal** belt and both terminal fillets, including their physical rim positions and tangent planes, leaves no full-metric solution by arbitrary changes to the two deep caps. This holds even when those replacement caps are allowed to change their areas and to bend in three dimensions. Assume that the two belt seam circles are carried as a pair under the material registration, possibly exchanged, that the initial embedding is the specified Bonnet sphere, and that the complete terminal embedding has reach at least one tenth of its actual initial Euclidean diameter. Under these assumptions the smallest relative metric eigenvalue somewhere is less than $16/25$. If the repaired terminal area element also equals the initial one, the largest relative metric eigenvalue somewhere exceeds $25/16$.

## A two-sided rolling radius controls projected sheets and their intrinsic lengths

Let a compact embedded cap meet the end of a fillet along the regular plane boundary of a convex disk $\Omega$, with horizontal tangent planes all along the rim, and with the cap-side conormal projecting inward. Suppose $\Omega$ lies in a strip of half-width $w<\tau$ and the entire surface has reach at least $\tau$. We recall the [rim crossing argument](R938-total-area-of-the-closed-oval-and-why-a-thick-replacement-cap-must-leave-its-old-footprint.md). For points over $\Omega$ the horizontal distance to its rim is at most $w$, by intersecting a line in the short direction with the convex disk. The two tangent balls at a nearest rim point give for the height $z$ above the rim plane
$$
 2\tau |z|\le w^2+z^2.
$$
In a collar on the interior side, projection lies inside $\Omega$ and height starts on the small branch $|z|\le h=\tau-\sqrt{\tau^2-w^2}$. A connected interior path first touching the projected rim must stay on this branch until the first crossing. At the crossing the two balls at that very projected rim point force $z=0$ or $|z|\ge2\tau$. With $z=0$ the interior point coincides spatially with a material boundary point. Embedding rules this out. Thus all interior projections remain inside $\Omega$ and $|z|\le h$ on the whole cap.

Suppose now that $4h<\tau$. At any interior point take a unit tangent with vertical component $\sigma\ge0$, reversing its direction if necessary. Start a unit-speed intrinsic geodesic there on the complete surface. Absolute normal curvature is at most $1/\tau$ by the two tangent-ball inequalities and the second jet. The vertical velocity can therefore drop at rate at most $1/\tau$. The curve cannot exit the cap before arclength $\tau\sigma$, since at its first rim point every tangent is horizontal. Its height gain through $\tau\sigma$ is at least $\tau\sigma^2/2$, whereas the whole vertical range is at most $2h$. This gives
$$
  \sigma^2\le4h/\tau,\qquad
  |d\pi(v)|\ge\sqrt{1-4h/\tau}\,|v|
$$
on the cap for horizontal projection $\pi$ and every tangent $v$. This argument also applies if a first rim contact occurs exactly at $\tau\sigma$.

In particular $\pi$ is a local diffeomorphism with inverse differential bounded by $1/\sqrt{1-4h/\tau}$. From any interior projection follow its short-axis line segment to the nearer endpoint on $\partial\Omega$. Its length is at most $w$. Lift the segment from the original surface point by the local inverses. The speed bound and compactness give a limiting point at any possible first termination. If the segment is still in the interior of $\Omega$, that point cannot lie on the cap boundary, so its local inverse continues the lift. At the endpoint the lift must be on the rim since no interior material point projects to $\partial\Omega$. We obtain the global path bound
$$
 \operatorname{dist}_{\rm cap}(p,\text{rim})\le
 \frac{w}{\sqrt{1-4h/\tau}} .
$$
It permits all initial projection multiplicities; no graph assumption is needed.

## Apply the bound to both actual Bonnet fillets

Use $r=.24$, $R=.235$, $\epsilon=.001$, $b=.035$, the fixed initial extension $a_0=.47$ and the ellipse scale $1.10<c<1.195$. The original unit-circle belt gives $D\ge2$, so terminal reach $\ge .1D$ supplies $\tau=1/5$. The fixed terminal footprint is the inward parallel disk of $rB+cE$ at depth $d_a(\ell)\ge .235$. Its short half-width is
$$
 w=r+bc-d_a(\ell)<.047.
$$
In particular $h<.006$, $4h/\tau<.12$ and every cap point can reach its own fillet rim along a path of length less than $.051$. This estimate applies to all possible embedded replacement caps, including noncongruent negative-curvature patches.

The terminal value $a_1$ selected by the original area equation satisfies
$$
 a_1<a_0+\frac{(1-r)^2-bc^2+.01}{1.5}<.835 .
$$
Here $\partial_a A_1>1.5\pi$ and the collar/core area correction relative to the initial one is less than $.01\pi$. This bounds the already specified terminal fillets even when the **replacement** caps use different areas. The meridian length on a preliminary fillet is exactly $\ell+a_1$ with $\ell=\pi R/2+\epsilon<.371$. As in the Bonnet construction take its fixed Cauchy width sufficiently small, so the actual added arclength of each cutoff meridian is less than $.001$ uniformly. This follows from the stated uniform $C^1$ convergence of the compactly supported correction on $0\le v\le2\tau_{\rm collar}$. That collar width is independent of the rolling radius $1/5$. From any point on the whole cap-side component of the terminal belt seam, including a point already on its fillet, we have a path to the seam of length less than
$$
 .051+.371+.835+.001=1.258<1.27.
$$

For the initial reference first suppress its Bonnet graph, returning to the rotational surface. Its pole-to-seam meridian length is $J=\ell+a_0+1-d_{a_0}(\ell)>1.59$, using $d_{a_0}(\ell)<.237$ and $\ell>.36$. Meridional arclength is a $1$-Lipschitz coordinate, so this is the intrinsic distance from each pole to its own belt seam. On the true initial sphere the cutoff Bonnet graph changes the planar metric by the nonnegative square of a vertical differential, and the rest of the initial geometry is the same. Consequently the same two original material poles still have distance at least $J$ from their respective seams. This compares full intrinsic paths: any path to the opposite side has to hit the source seam first.

Set $m=\min_M\lambda_{\min}(g_0^{-1/2}Z^*e\,g_0^{-1/2})$ for an arbitrary admissible terminal cap repair. The seam registration sends each complementary disk component to a disk component, and the terminal image of either original pole has a path of length below $1.27$ to its corresponding seam. Pulling that path back gives $\sqrt m\,J<1.27<(4/5)\,1.59$. It follows that $m<16/25$. Under exact area, the reciprocal eigenvalue at the same point exceeds $25/16$, so the relative operator defect exceeds $9/16$. The new Bonnet input has removed the former belt-to-belt obstruction; the remaining obstruction here connects the **deep interior** of each cap to its full belt seam. It depends on retaining the two full terminal turning regions. A different physical fillet or a changed rim with new normal data is outside this exclusion.