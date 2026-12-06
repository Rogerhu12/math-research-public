# Above the entire soft return, each component of the closed stadium body is convex

**Proved, conditional on a complete exact fixed-metric family from the stated initial surface.** Let $\Omega$ be the bounded solid enclosed by the candidate surface. Each whole positive cap has $N_{\rm out}\cdot Y_{ij}\preceq0$, including its open developable parts, by the [complete-cap sign theorem](R940-the-actual-asymmetric-positive-stadium-cap-stays-locally-convex-through-every-exact-fixed-metric-bending.md). Both caps begin convex and the sign argument applies separately. This gives global spatial restrictions on sufficiently high parts of the *closed solid*.

## The halfspace statement

Suppose a closed connected $C^2$ embedded surface bounds a solid $\Omega$. Write $E$ for any closed set containing every boundary point that lacks a neighborhood in which $N_{\rm out}\cdot Y_{ij}\preceq0$. Choose a unit $e$ and $h>\sup_{x\in E} e\cdot x$. Every connected component of
$$
 K=\overline\Omega\cap\{x:e\cdot x\ge h\}
$$
is a convex set in ordinary Euclidean space.

Here is a direct proof. Near each boundary point of $K$ coming from the original surface, a small patch is the graph of a $C^2$ function over a disk in its tangent plane. Choose the positive vertical direction along the outward normal there. It stays on the same side throughout the disk, so the sign of the second form makes the graph function concave. Locally the enclosed solid is the hypograph, hence locally convex. At internal points of the solid a ball is already convex. Cutting these neighborhoods by one closed halfspace keeps local convexity, also at points where the plane is tangent. Thus every point of $K$ has a relative neighborhood obtained by intersecting with an open convex neighborhood of space, and this intersection is convex. In each connected component two points are joined by a polygonal path using finitely many such neighborhoods (the polygonally reachable set is both open and relatively closed there). A shortest path in that component exists by compactness and reparametrization by arclength. In every small convex neighborhood, it is straight by shortening. It is consequently a single Euclidean segment. This is the bounded case of the Tietze–Nakajima theorem and requires neither transversality to the cutting plane nor global support of all tangent planes of the original cap.

In particular, if two surface material points $p,q$ have $e\cdot Y_p+e\cdot Y_q-2h$ greater than the length of a surface path joining them, that path cannot touch the cutting plane and the two points are in the same component (provided both are above it). Any true material path bound will suffice. At exact common metric one may use its initial length $U$. The path comparison alone also holds with $U/\xi$ when two metrics are within one ppm of a common tensor, $\xi=\sqrt{(1-10^{-6})/(1+10^{-6})}$; the local sign on the caps is an independent hypothesis. Provided both endpoints have height strictly above $h$, their two outer tangent planes support this entire convex component. Hence
$$
 (Y_q-Y_p)\cdot N_p\le0,\qquad (Y_q-Y_p)\cdot N_q\ge0 .
$$
This has no $\pi r/2$ restriction on $U$. For any known exterior ball $B(C,r)$ of the same closed solid it also gives
$$
 \min_{0\le t\le 1}|(1-t)Y_p+tY_q-C|\ge r .
$$
More generally, an endpoint whose inward tangent-ball center has height at least $h+r$ has its whole inward ball above the cut. In particular, if an endpoint has height greater than $h+2r$ and the surface has reach at least $r$, its entire interior tangent ball lies in this same component by continuity from radii below $r$. Convex hulls of all such certified subsets remain in $\overline\Omega$.

## A numerical cutting plane that does not use the new cap placement

Use the terminal phase $.95$ with the planar waist and the material shift $.32$ in the $d=.18$ strong reference. The fixed hard belt has $|y|\le.30$ since its physical unit-speed radial curves start at the planar waist. At the initial phase every return point is within material length $1.06$ of that belt. To see this, use the [controlled return](R940-weighted-angular-derivatives-continue-the-whole-stadium-cauchy-belt-until-an-explicit-amplitude-bound.md) $Y(y,s)=X(j(y),s)+(y-j(y))e_y$ with $y$ between $.30$ and $1.34$, its reflected copy for the lower cap, and $V=X_j$. The clock ascends once from $.30$ to $J=\sqrt{.20464}$, then descends to zero. Its slope has magnitude at most one. On this entire input the positive characteristic variables satisfy
$$
  p,q\le M(j)=\frac{4.14\cosh(.18j)}
                     {\sqrt{1-4.14^2\sinh^2(.18j)}} .
$$
This follows by comparing each Riemann-variable equation with $M'= .18\tanh(.18j)M(1+M^2)$. Because $|V_j|=2(.18)pq/(p+q)$, $|V_j|\le.18M(J)<.795= B_0$. For a crude rational check use $J<.453$, $.18J<.08154$, $\sinh(.08154)<.08164$ and $\cosh(.08154)<1.00333$ by their positive Taylor series with geometric tails. These imply $.18M(J)<.795$ by squaring. Also $V(0,s)=e_y$, so $1-V_y\le B_0^2 j^2/2$. The exact speed is $\sqrt{1+2(j'^2-j')(1-V_y)}$. On ascent it is at most one. On descent it is at most $1+B_0^2(-j')j^2$. Integrating over the full return, or truncating at any material point on it, yields
$$
 U\le1.04+B_0^2 J^3/3<1.0596 .
$$
All points of both soft return pieces therefore satisfy $|y|<.30+1.0596/\xi<1.36$ in the prescribed terminal hard world, independently of their unknown placement. The only other surface pieces are the two locally convex caps. Thus each component of the actual closed upper truncation $y\ge1.36$ is convex, and so is each component for $y\le-1.36$. For other phases or nonplanar belt controls, replace the hard height range by the range of that actual input. These convexity conditions constrain the free cap and its whole-solid contacts. They do not presume that the two caps are globally convex or that a common-metric complete closure has already been constructed.
