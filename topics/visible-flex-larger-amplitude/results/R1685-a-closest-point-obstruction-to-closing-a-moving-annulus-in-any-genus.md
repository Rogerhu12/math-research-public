# R1685. A closest-point obstruction to closing a moving annulus, in any genus

**Proved.** The full quarter turn matters. An individual position may still admit a cap with early cuts, as in [R1679](R1679-a-horizontal-crossing-that-no-deep-inward-collar-can-make.md). Tracking the closest **material labels** through the turn rules out every closed continuation with the measured entrance bounds below. No radial continuation, pole, separation of the annulus, topology of the missing piece or symmetry of the closed motion is assumed. The obstruction tolerates the prescribed one part per million in squared lengths. The [measurements](../notes/2026-12-10-r1685-contact-intervals.md) on the asymmetric trial of [R1677](R1677-unequal-sectors-at-one-aperture-and-the-cost-of-radial-drift.md) motivate the inequalities. They are numerical and do not prove the hypotheses for a limiting surface.

## Hypotheses

Use a smooth compact connected closed material surface with a continuous movie of $C^2$ embeddings in three-space. Measure all lengths in units of one common reach lower bound. Suppose every material curve length at every time differs from its initial value by a factor in $[1/B,B]$, where
$$
 B=1.0000011 .
$$
This follows from relative metric errors at most $10^{-6}$ against one common metric since $\sqrt{(1+10^{-6})/(1-10^{-6})}<B$.

There is a material annulus between circles $\Gamma$ and $C$. Use coordinates $0\le v\le V,\ u$ modulo $2\pi$, increasing from $\Gamma$ to $C$. At time $t\in[0,\pi/2]$, allow a continuous choice of Euclidean frame, and use $\theta=u+t$. Let $e(\theta)$ be the horizontal radial unit vector at that angle, $h$ the unit vertical. Assume

* the annular metric is $dv^2+R(v)^2du^2$, $R>0$, at each time. At $\Gamma$ the position is $d e(\theta)$ and $F_v=-e(\theta)$, with $3.8\le d\le4$ and $1.80\le V\le1.86$.
* On $V-.01\le v\le V$, $|R'/R|\le1$, and at $V$ this is at most $.38$. Thus the intrinsic curvature of the curve $C$ as a curve in the surface has absolute value at most $.38$.
* The following point and frame tests hold at **every** time. They are static for a compensated shift. Use $P(\theta)=F_t(V,\theta-t)$, $E(\theta)=(F_t)_v(V,\theta-t)$, either normal $N$, and horizontal projection subscript $h$. Define $a_j=j\pi/2$, $b_j=\pi/4+j\pi/2$, and $\epsilon_j=-(-1)^j$. All angle distances are circular.

**Opening.** Everywhere on $C$, $|P_h|\le3.1$. At each $a_j$ require
$$
 2.14\le |P_h|\le2.18,\quad
 |\arg P_h-a_j|\le.01,\quad |P_z|\le.06,\quad |P\cdot N|\le.085 .
 \tag{1}
$$

**Signed arcs.** For $|\theta-b_j|\le\pi/12$, require
$$
 \epsilon_j P_z\ge1,\qquad \epsilon_j E_z\ge .92 .
 \tag{2}
$$

**Two ranges of opposite labels.** Use both signs $\sigma=\pm1$ and put $\theta_1=\alpha+\sigma\delta$, $\theta_2=\alpha+\pi-\sigma\delta$. For $Q=P,E$ write $\Delta Q=(Q(\theta_1)-Q(\theta_2))/2$.

* For $0\le\delta\le.30$ and $\alpha=b_j$, set $y=e(\alpha)$ and require
$$
 y\cdot\Delta P\ge2.42,\qquad y\cdot\Delta E\ge-.44 .
 \tag{3}
$$
* For $.30\le\delta\le\pi/6$ and $\alpha=a_j$, set $y=.55 e(\alpha)-\sigma(-1)^j\sqrt{1-.55^2}\ h$ and require
$$
 y\cdot\Delta P\ge1.86,\qquad y\cdot\Delta E\ge.19 .
 \tag{4}
$$

These hypotheses are incompatible.

## The missing surface and possible shortcuts

Delete the open annulus and let $Y$ be the compact component incident to $C$. Its boundary is $C$ alone or $C\cup\Gamma$. In the second case the internal distance in $Y$ between the two boundary circles is at least $\pi+.7$ at every time. Indeed a shortest connection starts perpendicularly from $\Gamma$ with tangent $+e$, with no boundary contact in its interior. Since all geodesics have absolute spatial curvature at most one, its advance in direction $-e$ is at most $-\sin s$ in length $s\le\pi$ and at most $s-\pi$ thereafter. It must advance at least $d-3.1\ge.7$.

Use the initial internal distance $l(X)$ to $C$ in $Y$. Write
$$
 L=2.60,\qquad K(X)=\{u:\text{label }u\text{ on }C\text{ is closest to }X\text{ in }Y\text{ initially}\}.
$$
For $l=l(X)\le L$ and any time, the internal distance to $C$ lies between $l/B$ and $Bl$, and the distance to each of these particular labels is at most $Bl$. The same is true for distances on the whole surface. In fact any route reaching $C$ first via $\Gamma$ must spend at least $\pi+.7-Bl$ getting to $\Gamma$ in $Y$, and then at least $V$ crossing the annulus, more than $Bl$ in total. With only one boundary there is no such route.

## The nearly normal start at a closest label

Suppose $1.8\le l\le L$ and $u\in K(X)$. At any time there is a shortest geodesic from its position $P$ to $X$ whose starting direction makes angle at most $.0047$ with $E$. Its length is in $[l/B,Bl]$.

First use a smooth embedding. The excess of the geodesic length over distance from $C$ is at most $(B-1/B)L<.00000573$. Let $Q$ be the point one unit along the geodesic. Vary the starting point by arclength $a$ on $C$, $|a|\le.0025$, retaining $Q$. The short geodesic branch to $Q$ has length $w(a)$ with $w(0)=1$, first derivative at zero equal to minus the tangential component of the original departure along $C$, and $w''\le1.75$.

To check the last bound, allow even Gaussian curvature in $[-1.001,1.001]$ and absolute geodesic curvature of $C$ at most $.4$. The radial Jacobi coefficient from $Q$ with initial values $(0,1)$ is positive up to length $1.01$, by comparison with $\sin(\sqrt{1.001}s)/\sqrt{1.001}$. Its logarithmic derivative is at most $\sqrt{1.001}\coth(\sqrt{1.001}s)$ by comparison with the hyperbolic sine. Both follow by differentiating the two-solution Wronskian. The length branch continues throughout the arc by the local inverse of the exponential map, since $|w'|\le1$ and the lengths stay in $[.9975,1.0025]$, away from singularity. In these polar coordinates the distance Hessian has radial entry zero and transverse entry the logarithmic derivative just bounded. Adding $.4$ proves the claim.

The shortcut obtained by continuing from $Q$ along the old path gives $w(a)\ge1-.00000573$. Taking the favorable sign of $a$ gives
$$
 |w'(0)|\le .00000573/.0025+1.75(.0025)/2<.0046 .
$$
The tangential estimate remains valid on a $C^2$ surface. Smooth the embedding in $C^2$ at this fixed time, keeping the material labels. The curvature and curve bounds with slack just used hold eventually by convergence of the two derivatives and the initial curvature bound from reach. Lengths and distances converge by uniform metric comparisons, so the strict excess bound persists. Shortest curves subconverge in position and unit tangent by the uniform spatial curvature bound. Their limit is shortest and satisfies the estimate.

The starting direction must point into $Y$. Otherwise it initially has $v'<-.99$ in the annulus. The geodesic equation $|v''|\le |R'/R|$ prevents return to $C$ in the first $.005$ units. A later return would exceed the available excess, and departure through $\Gamma$ is excluded by the previous distance comparison. This proves the angle bound.

For a unit direction making initial cosine $q$ with $E$, let
$$
 f_l(q)=\int_0^l\cos((\arccos q-s)_+)\,ds .
$$
The projected displacement to $X$ is at most $f_l(q)+.013$, allowing $.0047Bl$ for the direction and $(B-1)l$ for length. The function is increasing and concave in $q$ by the two formulas of R1661 or [R1677](R1677-unequal-sectors-at-one-aperture-and-the-cost-of-radial-drift.md). It is convex in $l$ since the integrand is nondecreasing.

## Wide pairs cannot be closest simultaneously

For $l\le L$, no two labels in $K(X)$ can be separated by at least $2\pi/3$. Represent their difference as $\pi-2\sigma\delta$ modulo $2\pi$, $0\le\delta\le\pi/6$. During the quarter turn the angle of the first label minus $\sigma\delta$ crosses a $b_j$ in case (3), or an $a_j$ in case (4). This includes a crossing at either endpoint time. Use that one time for both labels. By their chord lower bound in (3) or (4), $Bl\ge1.86$ and the preceding departure estimate applies.

Project the two displacements to $X$ respectively on $-y$ and $y$. The sum divided by two is $y\cdot\Delta P$. By concavity in initial cosine it is at most $f_l(-y\cdot\Delta E)+.013$. Yet
$$
 \max_{0\le l\le L} f_l(.44)+.013<2.40,\qquad
 \max_{0\le l\le L} f_l(-.19)+.013<1.84 .
$$
For these bounds check the two endpoint lengths, using $f_L(q)=L-\arccos q+\sqrt{1-q^2}$ here. Both alternatives are impossible.

## A forbidden height on the level $l=L$

Fix a material point on this level. At every time it has distance greater than $2.59999$ from $C$. We claim it cannot have height zero.

Indeed choose a truly closest point on $C$ at the current time. Its minimizing segment to $X$ starts along $E$ and continues the incoming meridian from $\Gamma$. If $X_z=0$, write $x=|X_h|$. The path has length at most $1.86+BL<\pi+1+\pi/2$. It starts horizontally inward, and cannot revisit $\Gamma$ by the boundary separation above. The rise and descent argument of R1679 therefore gives $x<d$. Explicitly, crossing radius $d$ would require absolute height at least two by the two tangent balls at the starting circle. Reaching that height with horizontal tangent at a maximum requires length at least $\pi$ and the return to zero height at least $1+\pi/2$ more.

A shortest path from $\Gamma$ starting toward the annulus takes at least $V+2.59999>\pi+\arccos(1/3)$. Starting the other way takes at least $\pi+d-x$, as before. Hence $X$ is at intrinsic distance at least $\pi$ from $\Gamma$ and $x\le d-2$ by the short-chord bound. Substitution gives distance at least $\pi+\arccos(1/3)$. Applying (3) of R1679 at the planar circle with that extra delay gives $x\le d-\sqrt8<1.18$.

Choose a sample (1) with initial axis closest to $X_h$. Write $D=|P-X|$ and $b=|(X-P)\cdot N|$. We must have
$$
 3.71<4\sin^2(2.59999/2)\le D^2
 \le U=4.756+x^2-2.99x,\qquad b\le b_* = .085+x .
$$
Here $2(2.14)\cos(\pi/4+.01)>2.99$. Thus $x<.42$. From $P$ follow a geodesic toward the tangential projection of $X-P$ for length $s=.66$. As in R1679, since $\sqrt{D^2-b^2}>\sin s$, the squared endpoint distance to $X$ is at most
$$
 D^2-2\sqrt{D^2-b^2}\sin s+2(1+b)(1-\cos s)
 \le U-2\sqrt{U-b_*^2}\sin s+2(1+b_*)(1-\cos s).
$$
The left expression increases in $D^2,b$ in these ranges. The right one is convex in $x$ since the radicand is affine. Its two endpoint values at $0,.42$ are below $2.56$. But the remaining intrinsic distance is at least $2.59999-s$, requiring squared chord at least $4\sin^2((2.59999-s)/2)>2.70$. This proves the claim.

## The degree contradiction

For $l(X)=L$ the sign of the height of $X$ is therefore fixed throughout the movie. Whenever a closest label is in (2) at some time, that sign is $\epsilon_j$ since $f_L(-.92)+.013<.28$. Here use the projected displacement toward the plane, with $f_L(-.92)=-.92\sin L+\sqrt{1-.92^2}(1-\cos L)$.

Every material label visits a $b_j$ in the closed time interval. A label initially at angular distance at most $\pi/12$ from any $b_j$ visits both signs in (2), using the two endpoint times. Such labels are impossible in $K(X)$. The remaining labels belong to four open intervals of half-width $\pi/6$ centred at the $a_j$. On each interval the visited median has one fixed sign, alternating between intervals. Opposite intervals are separated by at least $2\pi/3$, prohibited for a closest pair. Thus **all closest labels of a given level point lie in one of these four intervals**.

For completeness, make a continuous circle map on the shallow part without assuming any regularity of the cut locus. The correspondence $K$ has compact graph. At every point with $l\le L$ its labels lie in an open semicircle by the wide-pair exclusion. To see this rotate one label to angle zero. All the others lie between $-2\pi/3$ and $2\pi/3$, and the span of the two extremes must be less than $2\pi/3$ by their own circular distance.

Take a finite open cover of $Y$ of small mesh, choose one closest label at a point of each set, and average their unit circle vectors by a subordinate partition of unity. For sufficiently small mesh the average is nonzero on $l\le L$, its direction on $C$ has degree one in the material coordinate, and the direction on $l=L$ misses $e(b_0)$. Indeed at each limit point all participating labels approach its closest set by compactness. Apply the open semicircle property, the singleton closest set on $C$, and the single-interval property at level $L$, respectively. Failure along any sequence of shrinking meshes would contradict one of these three facts at a subsequential limit.

Normalize that average. In a neighbourhood of the level $L$ the direction avoids $e(b_0)$, so a continuous real angle can be used there. In a narrow band just above $L$ interpolate that angle to a constant and extend constantly to the rest of $Y$. If the level is empty the shallow part is already all of $Y$. The resulting circle map has degree one on $C$ and degree zero on the possible second boundary $\Gamma$, which is farther than $L$. This is impossible in any genus. With coefficients modulo two the boundary circles sum to zero in the homology of $Y$, as seen by summing all faces of a triangulation. Their images would sum to one.

The argument uses the given annular positions and directions. Moving the entrance outside the inequalities, changing the phase sweep, or changing the band itself remains open.
