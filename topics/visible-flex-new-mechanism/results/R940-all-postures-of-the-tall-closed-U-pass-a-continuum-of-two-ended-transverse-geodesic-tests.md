# All postures of the tall closed U pass a continuum of two-ended transverse geodesic tests

The [shorter-height balanced U](R940-a-balanced-material-clock-rotates-both-U-bends-and-both-terminal-caps-at-one-rate.md) fails a transverse distance test even if the entire completed surface outside its waist is replaced at the last time. The [taller closed U with its corrected whole-waist clock](R940-one-thick-moving-U-is-exactly-isometric-on-the-whole-waist-and-three-complete-transverse-cuts.md) passes the following tests with a strictly positive margin. Choose any **two poses in either order**, either leg, either the upper or the lower crossing, and any two opposed straight-wall points in the source pose satisfying
$$
 |y_o-y_i|\le .94,\qquad |z_o|,|z_i|\le.025.
$$
The source's real flat prismatic shoulder gives a particular crossing geodesic at these endpoints. Transport its endpoint positions, tangent vectors and surface normals using the actual common waist registration. For **every spatial projection direction**, the specified two-end curvature tests, including the endpoint normal derivative constraint, have length slack greater than $.02$ at radius one. This radius exceeds the ratio-required $D_0/10$ for the same true closure. The calculation allows every axial position on the source straight walls, including pairs where a material endpoint enters a curved bend or a terminal in the other pose. The [directed certificate](../scripts/r940_price_all_normal_and_tangent_projections_on_transverse_geodesics_of_the_tall_U.js) bounds all the indicated data. Existence of a common isometric shoulder with the complete prescribed endpoint frames requires additional conditions.

## The two endpoint supports

For a unit-speed geodesic on a surface with $|S|\le1/r$, write $T$ for its spatial tangent and $N$ for its surface normal. Fix a unit projection direction $e$ and one endpoint. Put $\beta=\arccos(e\cdot T)$ and $\alpha=\arcsin|e\cdot N|$, using the forward-oriented $T$ at both ends. At distance $ru$ from this endpoint, either measured forward or backwards into the arc,
$$
 e\cdot T(ru)\ \le\
 \min\{1,\cos((\beta-u)_+),\ \cos\beta+J_\alpha(u)\},\qquad
 J_\alpha(u)=\int_0^u\sin(\min(\pi/2,\alpha+s))\,ds .
$$
The first angle estimate follows from $|T'|\le1/r$. In addition, $T'$ is a multiple of $N$, and the spherical distance of $N$ from its endpoint value is at most $u$. This gives the last bound including the actual endpoint normal. Let $\Lambda(\beta,\alpha)$ be the integral from zero to $\pi$ of one minus the displayed minimum. If the whole length is $L\ge2\pi r$, integrate over the two disjoint endpoint intervals, using $e\cdot T\le1$ on the remainder. The necessary test on the directed terminal chord $\Delta$ is
$$
 e\cdot\Delta+r[\Lambda(\beta_i,\alpha_i)+\Lambda(\beta_o,\alpha_o)]\le L .
$$
It also includes the ordinary estimate using only the two endpoint tangents. The loss increases with $\beta$ and decreases with $\alpha$, so its largest allowable value at a given $\beta$ is $\Lambda(\beta,0)$. This prices even the least favorable possible normal projections. For $\alpha=0$ one has $J_0(u)=1-\cos u$ up to $\pi/2$, and $1+u-\pi/2$ thereafter.

## The actual source geodesic

Take the upper crossing, the lower one being its reflection. The straight leg is a product in the axial coordinate $y$. Unroll its transverse meridian using its arclength. The straight line between the two endpoint labels in this development lies along that leg, since its axial coordinate varies linearly between the two given $y$ values. It is a genuine source geodesic, with length $L=\sqrt{S^2+m^2}$, where $m=y_o-y_i$ and $S$ is the transverse distance around the upper meridian. Boundary stations on the joins follow by continuity. The section below its axis has the same length as the section above. Its convex filled plane domain contains the ideal height-$2W$ stadium because $Q_\eta\le(-v)_+^2$. Perimeter monotonicity for plane convex bodies, with the two unchanged straight sides of length $2W$ each removed, gives upper cap length at least $\pi$. Thus $S\ge S_0=4.5+\pi-.05$. The source unit tangents at the two feet make angle at most $\arctan(|m|/S_0)$ with the upward and downward vertical directions respectively. The actual waist map fixes the vertical direction and preserves the metric at each of these endpoints, so the angle bound persists in **both** poses, including when their horizontal tangent lines cease to be parallel. The material heights are unchanged.

## A finite-time estimate for horizontal displacement

It is useful to bound the transported horizontal chord on the entire filled cross section, even though the middle of its straight segment is inside the solid rather than on the surface. First use the genuine incompressible horizontal velocity of the balanced-level construction. It is defined on the solid U and its flow preserves it. Every point of a straight segment between the two opposed source rails at central height lies on its own filled leg. A differential vector of the planar position flow, after dividing time by the constant reciprocal angular speed, satisfies
$$
 X'=-qY,\qquad Y'=X,\qquad 0\le q\le1,\qquad 0\le t\le\tau=3.96/2.05 .
$$
Here $q=Q_\eta''/2$ in the appropriate bend or terminal coordinate. Reversing time is reduced to the same system by reflecting $Y$. Interchanging the leg side only changes the choice of signs at the start. Parametrize the source segment from $0$ to $1$ so its derivative starts with horizontal coordinate $X=2$ and $|Y|=|m|$.

The argument of $(X,Y)$ is nondecreasing with rate $(X^2+qY^2)/(X^2+Y^2)\le1$. As $\arctan(.94/2)+\tau<\pi$, a vector initially in the first quadrant never reaches the third. While in the first quadrant, $X\le2$ and $Y\le |m|+2\tau$. Once in the second, $(X^2+Y^2)'=2(1-q)XY\le0$. A vector initially in the fourth quadrant has decreasing norm until it reaches the horizontal. Apply the same first-quadrant calculation from there with horizontal length at most $\sqrt{4+m^2}$. Integrating the resulting norm bound over the original straight segment gives the terminal horizontal chord bound
$$
 H(m)=\max\{\sqrt{4+(|m|+2\tau)^2},\ \sqrt{4+m^2}\sqrt{1+\tau^2}\}.
$$

This bound for the incompressible clock transfers with an arbitrarily small additive error to the **exact arclength clock** of the tall U. To verify the transfer uniformly, first take $\eta\downarrow0$. On the ideal waist the two clocks coincide exactly with the arclength shift $(h_s-h_t)/a$ from source pose to target pose. For the incompressible clock the vector fields converge uniformly with a uniform spatial Lipschitz bound on the material domain, giving convergence of their flows on the compact time interval. For the arclength clock the reference origins converge, each translated circular arc converges together with its arclength, and each joining strip has $O(\eta)$ length uniformly. Also $\rho_o,\rho_i\to a+1,a-1$ in the arclength shift. The arclength-parametrized waist maps therefore converge uniformly for every source and target time. Source straight-wall coordinates are identical at every $\eta$. One fixed sufficiently small regularization gives the chord estimate with any prescribed small uniform error, retaining the strict reach, area, and macro bounds of the same tall U.

## Enclosing every projected price

Reflect the vertical angle if necessary. For the colatitude $\theta\in[0,\pi/2]$ of the test direction relative to the nearer vertical, the two endpoint angles are bounded by $\theta+d,\pi-\theta+d$, truncated at $\pi$, where $d=|m|/S_0$. The terminal projection is at most $H(m)\sin\theta+.05\cos\theta+o(1)$. To enclose the losses, the script uses $2048$ equal intervals on $[0,\pi]$. At each mesh value of $\beta$, the integrand for $\Lambda(\beta,0)$ decreases with $u$, so a left rectangle sum is an upper bound. Each angular endpoint is rounded **up** to a grid value. Cosines use 44th-order Taylor sums on $[0,\pi]$, with absolute truncation error less than $\pi^{46}/46!$. The sum of absolute terms is less than $12$, and the script enlarges each trigonometric quantity by $10^{-10}$. The loss sum includes more than the accumulation error for $2048$ positive terms and the error of the mesh width.

The $1024$ direction intervals are crossed with $94$ closed absolute-offset intervals of width $.01$. On each, the horizontal bound and endpoint angles use the upper offset, and the source length uses the lower offset with $S_0$. The directed bound on the maximum excess of the radius-one test over the true source length is $-.03058110$ before the vanishing clock transfer. The same one fixed $\eta$ can thus give slack greater than $.02$ on all of these crossings. No assumption that the source geodesic minimizes distance in the completed surface is used.

## Why the earlier lower U cannot use this repair

On the earlier balanced example $H=5.12,W=.70$, use the two right opposed walls at $y=1,z=0$ in its initial pose. They stay in their straight sections under its prescribed waist clock, so their true terminal chord is $\sqrt{4+4((5.12-.04)/2.05)^2}>5.34$. Their initial path across the upper meridian has length at most $1.4+\pi+O(\eta)<4.55$. For example the convex section lies in the ideal stadium enlarged by $\eta$, giving the perimeter upper estimate. This rules out even a one-ppm realization which retains that genuine initial intrinsic metric and those terminal waist marks, for any choice of the rest of the terminal surface. The tall shape changes the initial meridian length and the amount of axial travel. Its certified windows address the particular endpoint tests above. They do not assert that all of its geodesics admit the complete common framed continuation.
