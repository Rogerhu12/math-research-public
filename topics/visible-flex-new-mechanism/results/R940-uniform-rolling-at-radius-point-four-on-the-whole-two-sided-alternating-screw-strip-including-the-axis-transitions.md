# Both sides of the actual screw strip admit empty normal balls of radius .4

Use the [space waist and its flat strip](./R940-four-alternating-helices-give-a-smooth-space-waist-with-an-exact-flat-screw-strip-and-a-large-four-mark-displacement.md). For all sufficiently small smoothing widths $\epsilon$, take a positive half-width $b_0\le\epsilon^2$. Every two distinct points $P,Q$ of the entire strip satisfy
$$
 2|(Q-P)\cdot N(P)|/|Q-P|^2<2.4 .
$$
Also $|P|<1.16$, its distance to the vertical axis exceeds $.99$, and $P\cdot N>.44$. These estimates include both seam circles, both sides of the waist, and the smoothing transitions. The claim is an empty-ball bound for the surface normals, with no claim on other normals in the boundary normal cone.

For the limit, use the displayed frame of the waist. At parameter $-t$ its squared horizontal radius is $\tfrac12[(1+\cos(wt)/w)^2+t^2]$. This is decreasing on $0\le t\le1$ since $\sin(wt)\ge t$. Its minimum is one. The oriented determinant of horizontal position and horizontal unit-speed derivative is
$$
 (1+\cos(wt)/w+t\sin(wt))/2,
$$
which is increasing with minimum $(1+1/w)/2$. Here the derivative is with respect to space arclength. The angular speed around the axis is therefore at least $1/(1+1/w)>.61$. Also $\gamma\cdot N=a(\cos(wt)+1/w)\ge a/w>.45$. The three spatial estimates follow by uniform convergence and the norm bound in the waist construction. In fact the smoothed frames converge uniformly by the integrated frame equations, while $p$ stays bounded and $b_0\max|p'|=O(\epsilon)$.

On the limit waist take the shorter arclength $l$. For $l\ge1.55$, both angular arcs project to angular lengths at least $.61\cdot1.55$ because the projection winds once. The spatial chord is at least $2\sin(.61\cdot1.55/2)>.90$. The claimed ratio is then below $2/.90$ on this range. For $0<l\le1.55$, a unit-speed curve of curvature bounded by $c$ gives
$$
 |Q-P|^2\ge l^2(1-c^2l^2/12),\qquad 2|(Q-P)\cdot N(P)|\le cl^2 .
$$
The first estimate follows by integrating $T(s)\cdot T(t)\ge1-c^2(s-t)^2/2$ twice, the second by integrating the derivative difference from the initial tangent. Use $c=\pi/(2\sqrt2)$ here. The ratio is below 1.5.

If the assertion for the strips failed along a sequence of widths tending to zero, pass to limiting material abscissae. Different limits contradict the last two estimates. For equal limits take the straight segment on the unwrapped flat strip between the two labels. Its length tends to zero and it is an intrinsic geodesic. Its image has curvature bounded by
$$
 \sup c(1+p^2)/(1-bp') < 2.3
$$
eventually. Apply the same integrated tangent bounds on this segment to obtain a contradiction. This proves the estimate with a uniform strict margin relative to the reciprocal of $.4$.

In particular the normally tangent balls of radius $.4$ avoid all other strip points, and any new point on the vertical axis is more than $.99$ away. The latter separation handles both directions of strip-to-pole contact with the same ball radius. A global check still has to include intermediate points on both caps and the additional physical bump.
