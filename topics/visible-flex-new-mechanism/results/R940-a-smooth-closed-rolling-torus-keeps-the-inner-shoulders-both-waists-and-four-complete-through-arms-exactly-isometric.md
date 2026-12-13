# A smooth closed rolling torus with four isometric through arms, both waists and the full inner shoulders

**Proved by construction and a finite inequality check.** There is a continuous $C^2$ motion of a smooth embedded closed torus with all the following properties in the same units.

* Its initial diameter $D_0$ is less than $9.996$.
* Its reach is at least $1.0005$ for every time.
* Opposite marked tips force displacement greater than $3.003$ after every rigid motion. The unmarked Hausdorff displacement at that same time exceeds $1.046$.
* It has one exact metric throughout the motion on a connected subsurface obtained by removing eight disks. This includes the entire inner wall and rounded shoulders with flat annular collars, an entire outer waist belt and all four through arms from the inner structure to the outer waist on **both** sides. Each of these has positive width. The same material labels are used at the intersections and on the closed torus.

The eight disks now have actual smoothly attached interiors and the same joint tube as the rest. Their induced metrics need not agree at different times. The common metric problem there remains open.

The [two independently variable rises](R940-changing-both-straight-rises-cannot-close-the-reciprocal-saddle-corners.md) did not resolve the earlier obstruction. We change the waist shape itself. A diagonal constraint adjusts the circumference throughout the motion and also prevents a rising arm from meeting a particular sloped return. A second, fixed-direction planar constraint treats the other order. The two results together allow a full solid construction.

## Core and moving profiles

All solids are closed. Use the constants
$$
 s=1.001,\quad C=2.012,\quad H=2.12,\quad
 c=2.014,\quad e=.0001,\quad A=c+2e,\quad B=c+e.
$$
We will enlarge a solid by the ball of radius $s$. Coordinates $x,y$ in the inequalities below denote **absolute** horizontal coordinates and $z$ denotes absolute height. Impose reflection symmetry in all three planes.

Make the fixed hole outline $D_i$ the sum of a disk of radius $2.008$ and a smooth convex fourfold symmetric set with intercept $.006$, straight tip half-width greater than $.005$ and contained in the square of half-side $.006$. To make the latter set, start with the square of half-side $.0055$ rounded by adding a disk of radius $.0005$. Convolve the tangent angle in unit arclength with a smooth even nonnegative kernel of sufficiently small support and integral one. Integrate the unit tangent, center by symmetry and rescale to the specified intercept. The symmetries preserve closure and the flat parts lose arbitrarily little width. This gives the desired smooth convex outline by monotone turning. Thus $D_i$ has intercept $c$, the same strips at its tips, rolling disks of radius $2.008$ inside and maximum radius less than $2.017$.

For $0\le t\le1$ take the two rows of data
$$
\begin{array}{c|ccc}
 & a_i & h_i & L_i\\ \hline
 x & 2.04+3.004t & .015+.62t & 4.04\\
 y & 3.976-1.948t & .015+.64t & 2.90.
\end{array}
$$
Use $a=a_x,\ b=a_y$. On each axis solve
$$
 X_i=a_i+C(1-\cos\beta_i),\qquad Z_i=h_i+C\sin\beta_i,
$$
$$
 h_i+C\beta_i+\sqrt{(X_i-A)^2+(H-Z_i)^2}=L_i,\qquad
 k_i=(X_i-A)/(H-Z_i). \tag{1}
$$
The bounds below include $0<\beta_i<1.4$ and $Z_i<H-.01$. The derivative of the left side in $\beta_i$ is $C(1-\cos(\beta_i+\phi_i))$ with $\phi_i=\operatorname{atan2}(X_i-A,H-Z_i)$. It is positive through the bracketing interval. Hence the solution is unique there and continuous. Define
$$
 g_i(z)=
 \begin{cases}
 a_i & 0\le z\le h_i,\\
 a_i+C-\sqrt{C^2-(z-h_i)^2} & h_i\le z\le Z_i,\\
 A+k_i(H-z) & Z_i\le z\le H.
 \end{cases}
$$
Call the first two pieces the rise and the last the slope. The entire slope half-space contains the preceding rise.

Write $X=X_x,\ Y=X_y$ and set
$$
 R=3.990+3.5t,\qquad S=R+.006,\qquad p=X-.006,\quad q=Y-.006 .
$$
The solid $K_t$ is specified by
$$
 z\le H,\qquad x\le g_x(z),\quad y\le g_y(z),\qquad (x,y)\notin\operatorname{int} D_i, \tag{2}
$$
$$
 x^2+y^2\le R^2,\qquad x^2+y^2+z^2\le S^2,\qquad x+.4y\le X+.005, \tag{3}
$$
$$
 (x-.007)/p+(y-.007)/q\le 1+d. \tag{4}
$$
Here $d\ge0$ is determined below. Before subtracting the hole each horizontal section is convex, invariant under both coordinate reflections and contains a full neighborhood of $D_i$. Indeed $g_i\ge A>c$, $X>3.46,\ Y>2.64$, and even the line (4) at $d=0$ is at distance at least $pq/\sqrt{p^2+q^2}>2.08$ from the origin. This also leaves the stationary top and bottom strips out to distance $e$ from $D_i$.

All the profiles (1) occur with room to spare on the physical boundary. For example at transverse distances up to $.005$, (4) contains the two tips of respective radii $X,Y$ strictly since at zero adjustment its line goes through $(X+.001,.007)$ and $(.007,Y+.001)$. The fixed-direction cut in (3) also has strict room at both tips. The vertical cylinder and sphere have room by
$$
 R>\max(X,Y)+.010,\qquad
 S>\sqrt{X_i^2+Z_i^2}+.010.
$$
For the latter use monotonicity to the corner and convexity of the norm on the slope, including the other endpoint $(A,H)$. The perpendicular strip bound in (2) never interferes there. Near a tip of the inner wall the hole has a flat face of the requisite width.

## Fixing the perimeter

Let $D_t$ be the horizontal outer section at zero before removing the hole. In fact this section stays unchanged up to height $.012$ since both rises are vertical and the sphere there is strictly outside the vertical cylinder. Choose $d$ so that the quarter perimeter of $D_t$ is exactly
$$
 P=5.5515.
$$
At $d=0$, if just the rectangle $[0,a]\times[0,b]$ and diagonal (4) are used, the upper and right straight lengths from the axial tips are respectively
$$
 i=.007+(Y+.001-b)p/q,\qquad
 j=.007+(X+.001-a)q/p.
$$
They are positive and less than $a,b$, respectively. The quarter perimeter of this larger unconditional convex set is
$$
 i+j+\sqrt{(a-i)^2+(b-j)^2}<P . \tag{5}
$$
Here and below take the reflected set when comparing perimeters. At large $d$ the diagonal constraint disappears. An inscribed polygon then has straight lengths
$$
 i=\min\{a,\sqrt{R^2-b^2},X+.005-.4b\},\qquad
 j=\min\{b,\sqrt{R^2-a^2},(X+.005-a)/.4\}.
$$
Its quarter perimeter, by the same expression as (5), is **greater** than $P$. Both inequalities are certified below.

The perimeter is continuous and strictly increasing in $d$ until the last cut disappears. This follows by integration of widths of nested convex sets, since any proper enlargement increases widths on an open set of directions here. Equivalently integrate the absolute projection of the unit tangent of the boundary onto each direction, obtaining twice the width by convexity, then interchange integrals. All the sections vary continuously in Hausdorff distance with the parameters by their common strict interior at the origin and continuity of the defining inequalities. It follows that the required adjustment exists uniquely and varies continuously in time.

## Controlling active contacts

When a rise is active, the contact of an additional plane with oppositely directed vertical normal component could spoil the exterior rolling inequality. We rule out the problematic pairs.

1. Two simultaneous rises would have $x\ge a,y\ge b$. By the absolute coordinate inequalities, $(a,b)$ would belong to $D_t$ and its quarter perimeter would be $a+b>P$, a contradiction.
2. An $x$ rise cannot meet a $y$ slope. Such contact needs $Z_x\ge Z_y$. Put $k=.4k_y$. Throughout the rise, including its straight part,
$$
 g_x(z)+.4(A+k_y(H-z))
 \ge a+.4A+k(H-h_x)+C(1-\sqrt{1+k^2})>X+.005.
$$
The first bound uses $\cos v+k\sin v\le\sqrt{1+k^2}$. In the finite verification a lower bound on $k$ may first be substituted on the left since $H-z\ge0$.
3. A $y$ rise cannot meet an $x$ slope. This time $Z_y\ge Z_x$ and $x\ge A+k_x(H-Z_y)$. If such a point exists, $(b_*,b)$ belongs to $D_t$, where
$$
 b_*=\min\{a,A+k_x(H-Z_y)\}.
$$
The polygon from $(a,0)$ through $(b_*,b)$ to $(0,b)$ gives quarter perimeter at least
$$
 b_*+\sqrt{(a-b_*)^2+b^2}>P.
$$
The numerical bound here uses the actual sloped return and the fixed length of the entire waist.

At a rise parameter $v$, with normal in axial and vertical components $(\cos v,-\sin v)$, the scalar product with the radius vector is
$$
 (a_i+C)\cos v-C-h_i\sin v
$$
on the arc. It is positive throughout the $y$ rise, and on the $x$ rise for $v\le1.03$, by the checks below. The straight parts have positive scalar product as well.

For $v\ge1.03$ on the $x$ rise the sphere in (3) is strictly inactive. Indeed the squared radius is at most
$$
 x^2+z^2+((X+.005-x)/.4)^2,\qquad x=a+C(1-\cos v),\quad z=h_x+C\sin v .
$$
As a function of $x$ this is convex. The second derivative contributed by the first two squares is $-2h_x/(C\sin^3v)$, and the last square contributes $12.5$. Test the endpoints $v=1.03$ and $v=\beta_x$. The first has the separate steep-arc check below. At the second use $S>\sqrt{X^2+Z_x^2}+.010$ and the transverse bound $.005/.4=.0125$ in the squared norm.

## The finite verification

Run [the checker](../scripts/r940_close_the_two_sided_opening_torus_with_crossing_full_arm_and_waist_cylinders.js) at commit `aa06c2881a138d745af71b9ad03bc95cee47b100` under Node without arguments. Its single JSON line with LF in V8 had SHA-256 `f93fc15c7c1e93cdd5bc19fd68a3f1e7bdd8ab4383003e32ef5029eda3855db9`. The input is included in the source.

There are 4096 closed dyadic intervals. In each interval take the endpoint ranges of $a_i,h_i$. Equation (1) increases separately in both of these variables through the angle bracket, as the partials are $\sin\phi_i,1-\cos\phi_i$. Bracket the roots at the simultaneous upper and lower endpoints by final sign tests, using bisection for proposals only. This encloses $\beta_i$ and hence $X_i,Z_i$ by monotonicity of the arc components. Their bounds have explicit padding $10^{-8}$. The lower bound on $k_i$ uses lower $X_i,Z_i$ and another such padding.

For (5) bound $i,j$ above using upper $X,Y$, lower $a,b$ and lower denominators. For the inscribed polygon use lower $X,R$ and upper subtracted coordinates. The length expression increases separately with each straight length and with the axial intercepts as long as the straight lengths lie in their respective intervals. The two mixed contact tests use their overlapping height ranges only. In the third test take lower $a,k_x$ and upper $Z_y$ for $b_*$, then lower $a,b$ in the perimeter bound. The remaining angle and sphere tests use monotonicity of each term as displayed above.

Some minima of the resulting strict slacks, rounded down, are as follows.

| Quantity tested | Slack above |
|---|---:|
| Final signed root residuals | $5.68\cdot10^{-8}$ |
| $H-Z_i-.01$ | $.00710$ |
| $X-3.46,\ Y-2.64$ | $.00268$ |
| $R-X_i-.010$ | $.00379$ |
| $S-\sqrt{X_i^2+Z_i^2}-.010$ | $.00955$ |
| Diagonal and polygon perimeter margins | $.00240$ |
| Rise versus the other slope, first order | $.03200$ |
| Rise versus the other slope, reverse order | $.07072$ |
| Radial scalar products | $.06105$ |
| Steep-arc gap to sphere | $.33323$ |

For the arithmetic, use binary64 with correctly rounded basic operations and square root. Sine and cosine use 12-step Taylor recurrences on $[0,1.4]$. The first omitted terms are at most $1.4^{26}/26!$ and $1.4^{27}/27!$. At most 80 rounding factors on any term and the absolute sum bounded by $\exp(1.4)$ give total error below $10^{-13}$ including truncation. The errors in the affine inputs are below $10^{-14}$. In the final bracketing signs the component errors cost less than $10^{-12}$ by the norm inequality and all other arithmetic adds less than $10^{-12}$. Thus the proposals at their exact binary arguments bracket the mathematical roots. The explicit padding on $X_i,Z_i$ dominates the errors in their formulas. In the slope division use these padded endpoints directly, with denominator greater than $.01$ and quotient below $400$. Arithmetic on these binary endpoints and the constant $A$ costs less than $10^{-10}$, within the additional padding. The padded bounds also make the branch comparisons of the two heights inclusive on the true overlapping ranges.

For the remaining tests use the padded bounds as exact outward inputs. The denominators $p,q$ exceed $2.6$. The radicands of the two coordinate differences under square roots in the polygon check exceed $.10$ since $R\ge3.99$ and $b\le3.976$, with $R-a$ even larger. At most 40 arithmetic operations per expression on coordinates below 10, or on the already bounded slope ratios below 400, give errors below $10^{-9}$. For instance the two products of a slope with a height difference and their subsequent sums each cost below $10^{-11}$, and use the 1-Lipschitz property for the norms. The $10^{-8}$ final guard suffices. Only the sign is needed for each strict check.

## Every exterior disk and a closed torus

At every point $P$ of the boundary of $K_t$, every allowable outward unit normal $n$ satisfies
$$
 2(2s)n\cdot(Q-P)\le |Q-P|^2,\qquad Q\in K_t. \tag{6}
$$
Here normals include the normalized nonnegative combinations of active face normals at the corners. The assertion at the hole and its top and bottom edges follows by the interior rolling disk of $D_i$. Explicitly, for a horizontal inward component of length $d_0\le1$, the radius-$2sd_0$ disk at the contact lies in $D_i$. The vertical distance to the corresponding exterior center at a top or bottom edge is at least $2s\sqrt{1-d_0^2}$. These are the only other faces active at the hole. Where all active inequalities are convex, their supporting planes suffice.

For an active rise, the individual axial test follows from the radius-$C$ disk at $(a_i+C,h_i)$ avoiding the upper solid in its axial projection. Below $h_i$ the rise stays to its left. Above $Z_i$ the slope decreases the radius while the height increases. Negative heights are farther away than their reflections. For a contact on the straight part use the same disk translated down to that height. Its interior still misses the solid, by the same comparison from the end of the straight part onward. The exterior disk of radius $2s<C$ is nested in it, so (6) holds. At its own slope corner the normals from the rise angle $-\beta_i$ to $\phi_i$ obey (6) as well. The axial displacement of any $Q$ from that corner is nonpositive, so its dot product with a unit vector of angle in that interval is largest at an endpoint, both already tested.

Other active normals at a rise or its slope corner can now only be convex normals from (3) and (4). The active sphere has nonnegative scalar product with the rise normal as proved above. The other two types have only horizontal components, with matching axial sign. All also have nonnegative scalar product with the same-axis slope normal. Thus if $n_0$ is a unit normal already tested on the axial part, any further combination has the form
$$
 n=(\lambda n_0+v)/|\lambda n_0+v|,\qquad
 \lambda\ge0,\qquad n_0\cdot v\ge0,\qquad v\cdot(Q-P)\le0,
$$
where $v$ sums supporting normals with nonnegative coefficients. The denominator is at least $\lambda$, preserving (6).

These cones include the direction to any point outside the solid having nearest point $P$. Indeed at every active collection there is a common strictly inward vector. At an outer slope corner take a direction strictly inward in the active horizontal coordinates with a sufficiently small vertical component toward zero if needed. At an absolute coordinate equal to zero take zero in that coordinate, using the other nonzero coordinate for a strict linear cut. At a hole edge move outward from the hole and toward the middle height. Thus every direction satisfying the linearized inequalities is approximated by strictly feasible directions, and the polar cone is precisely the cone of active normals. This is the necessary condition from minimizing squared distance.

It follows directly from (6) that the solid has unique nearest points out to distance less than $2s$. Indeed for $0<d_0<2s$ the squared distance from $P+d_0n$ to any $Q\ne P$ in the solid is at least $d_0^2+(1-d_0/(2s))|P-Q|^2$. Its enlargement by radius $s$ has boundary
$$
 \Sigma_t=\{d_{K_t}=s\}.
$$
At $P+sn$ the centers $P$ and $P+2sn$ give tangent balls of radius $s$ on the two sides. The first lies in the enlarged body with its ball, and the other open ball is outside by (6). Conversely every such boundary foot has these centers. The nearest point formula gives a $C^1$ level surface with Lipschitz normal. For example (6) at two points gives a projection Lipschitz constant $1/(1-d_*/(2s))$ in a shell of distances at most $d_*<2s$ by adding the two normal inequalities. The derivative of squared distance is twice the vector from this continuous projection, by using the nearest point at either end of a difference quotient. Consequently $\Sigma_t$ is $C^{1,1}$ with reach at least $s$ by the two tangent balls.

For the topology take a horizontal slice of the enlarged solid at signed height $z_0$, $|z_0|\le H+s$. It is the union over original signed heights $z_1\in[-H,H]$ with $|z_1-z_0|\le s$ of the corresponding original slice enlarged in the plane by radius $d_1=\sqrt{s^2-(z_1-z_0)^2}$. Each such planar enlargement is the convex outer section enlarged by $d_1$ with the interior of $D_i\ominus B_{d_1}$ removed, where $\ominus$ is erosion by a disk. This follows separately inside and outside the hole by nearest points on its boundary or on the outer convex set. All these planar annuli contain $\partial D_i$. Their radial intervals in any horizontal direction therefore unite to one interval of strictly positive width, with positive inner radius. Its endpoints vary continuously in direction, height and time, by the continuous outer convex sections and the continuous compact interval of admissible $z_1$. Thus the enlarged solid is a circle times a closed rectangle in radial and vertical coordinates, with the end annuli at $|z_0|=H+s$. Its boundary is a torus. The same section argument gives continuous variation of the original solids. The distance functions and their first derivatives in a fixed shell about the surfaces vary continuously by compactness and uniqueness of projection.

## Smooth realization with the prescribed metric on all the through pieces

We give the details because a general smoothing of the closed surface need not preserve any of the lengths. First work in neighborhoods with slack around the chosen pieces. The conclusions about inactive constraints above provide the following product charts on $\Sigma_t$.

* A waist cylinder over $\partial(D_t+B_s)$ extends to absolute height $.012$. At each point of that planar offset the center in $D_t$ and its exterior horizontal direction are admissible for (6) at each such height. Its quarter perimeter is $P+s\pi/2$ by the parallel curve formula, or by addition of the widths of the disk.
* At each of the four axial tips the entire meridian of the enlarged planar profile is extruded over transverse distances less than $.005$. In the outer part use the true rise and slope and their offset rounds, including every normal in their corner cones. In the inner part use the flat tips of $D_i$, the inner vertical wall and the round of radius $s$ leading to the flat top or bottom. All these offset points are genuine level points by (6).
* Around the entire hole the fixed inner part joins the planar horizontal annuli. Its coordinates are the inward parallel of $\partial D_i$ at distance $s$ on the wall and the usual quarter-circle meridian round in each vertical normal plane. These are regular since $D_i$ has inner rolling radius $2.008>s$. Continue horizontally to distance $e$ outward from $D_i$ at height $H+s$ and reflect below. There is extra room since the axial cap for the original top is $A=c+2e$.

Use the narrower charts with waist heights $|z_0|\le.006$, arm transverse distances at most $.003$, and the entire fixed inner part through distance $e$. The arms cross the waist and join the fixed part with product neighborhoods. In each quadrant and each half the uncovered region is a disk. This follows also from the radial description of the torus, where the waist is a complete collar, the fixed part is another complete collar around the hole, and each intervening annulus is crossed by four disjoint strips in the cyclic order of the coordinate axes. The same holds after sufficiently small smoothings.

Let a smoothing width tend to zero. For the prescribed pieces carry out the following operations.

1. Smooth the tangent angle in arclength of the outer planar waist by the symmetric convolution already used above. This preserves its entire arclength, both reflections and closure. Its curvature is at most $1/s$ by the same bound on $\partial(D_t+B_s)$. Its axial intercepts have changed by $o(1)$. Denote them by $\tilde a_i+s$. At each tip the straight half-width remains greater than $.004$, so transverse coordinate there still equals signed arclength from the tip. The original parametrized curves depend continuously in $C^1$ on time by the curvature bound, Hausdorff continuity and constant length. Indeed any subsequential $C^1$ limit is the unique oriented unit-speed traversal starting at the specified intercept.
2. On each entire meridian use the corresponding $\tilde a_i$ in place of $a_i$ and take a nearby root of (1). Use the smoothing and length restoration in the [complete shoulder extensions](R940-a-rigid-inner-wall-two-fixed-shoulders-and-four-full-bending-arms-with-common-distances-through-a-large-torus-opening.md). In detail, before convolution the upper length from outer waist to inner waist is
$$
 H+2e+L_i+\pi s .
$$
The rise offset loses $s\beta_i$, the first corner gains $s(\beta_i+\phi_i)$, the top corner gains $s(\pi/2-\phi_i)$ and the inner round gains $s\pi/2$. Convolve in arclength with even support much smaller than $e$, then restore the same length by varying $\beta_i$ near the root. The length derivative tends uniformly to the positive derivative of (1). On unchanged smooth arcs this follows by differentiation. At moving joins the differentiated tangent stays bounded on each side with no jump measure, since the tangent is continuous. The joining intervals have vanishing length. All straight neighborhoods at the two waists and the lines at $B$ remain exactly registered. Use physical arclength on the newly smoothed meridians.
3. At the inner wall apply the identical meridian smoothing in its vertical normal planes around $\partial D_i$, continuing a little onto the horizontal annulus. This is the same fixed surface for every time and agrees with each axial meridian on a neighborhood of its flat join at $B$. A flat annulus of positive width remains since the smoothing extends by at most twice its width beyond the start of the flat piece. The second principal curvature around the inner wall and its rounds has magnitude at most $1/(2.008-s)$ by the parallel curve formula. The meridian curvature has magnitude at most $1/s+o(1)$ by convolution and uniform convergence of the speed to one, using $C-s>s$. The moving products have this same latter bound.

These prescriptions fit exactly on open overlaps. At the waist use arclength times height and on the arms use arclength times transverse coordinate. This gives one exact metric on all these material pieces, with the identity on the fixed shoulders and their complete wall. The replacements converge in $C^1$ to the corresponding level charts uniformly in time. For each fixed positive smoothing width they are smooth in space and continuous in time in each fixed spatial derivative.

## Simultaneous smoothing of the remaining disks

Here is a way to place those prescribed charts on smooth closed surfaces, with a single tube bound. Let $f_t=d_{K_t}-s$ on a fixed small shell about $\Sigma_t$. This is signed distance to $\Sigma_t$ there, since the 1-Lipschitz bound gives one inequality and extension along the nearest normal to distance $s$ gives the other. At a shell point of the form $P+d_0 n$ it has touching lower and upper functions
$$
 s-|\,\cdot-(P+2sn)|,\qquad |\,\cdot-P|-s
$$
by (6). Thus where $|f_t|<\delta$, the Hessian is bounded between $\pm I/(s-\delta)$ almost everywhere. This follows by differentiating the touching inequalities at points of twice differentiability. The gradient is Lipschitz, so the same bounds hold in the weak sense. Spatial convolution in balls of vanishing radius gives smooth defining functions with uniform $C^1$ convergence and Hessian norm at most $1/s+o(1)$ at points tending uniformly to the level.

Use instead the smooth signed distances of the prescribed replacements on smaller neighborhoods of their charts. These defining functions are available in open cylinders about the charts with uniform space to spare. To see this, in sufficiently small tangent graph coordinates the slopes are uniformly small by $C^1$ convergence, and the Hessians are uniformly bounded by the curvature bounds. For points in a smaller cylinder the squared distance as a function of the horizontal graph variable is strictly convex in that chart, since its Hessian is twice the sum of the identity, a nonnegative gradient square and a term bounded by vertical distance times the graph Hessian. Restricting further puts the minimizer in the chart interior. The resulting local signed distances converge in $C^1$ to $f_t$ by uniqueness and convergence of the normals, choosing the outward sign throughout. Their parallel Hessians at points tending to the level have norm at most $1/s+o(1)$ by the bound on the principal curvatures and the formula $\kappa/(1\pm d\kappa)$ at distance $d$.

Blend these functions and the general convolution by a fixed smooth partition of unity on a neighborhood of the compact level family in space and time. Choose the general convolution's weight zero near the narrower prescribed charts and the other weights supported in the open replacement neighborhoods. There is room for this partition because the replacements on product overlaps agree beyond the specified widths. Take the neighborhoods small enough that on overlaps near the prescribed union the local nearest points are in these common charts. This can be done first on the limiting surfaces and then uniformly for the replacements by the graph argument. Thus the zero level is exactly the prescribed replacement there. Derivatives of the partition in the Hessian contribute $o(1)$ by common $C^1$ convergence. The gradient norm tends uniformly to one on the resulting zero sets, giving principal curvatures bounded by $1/s+o(1)$. The functions at each fixed smoothing width vary continuously in time in every fixed spatial derivative.

Each zero set in this shell is a single small normal graph over $\Sigma_t$ by monotonicity along the old normals and opposite signs on the two sides of the shell. Thus it is an embedded torus. To check reach, use $r=1.0005<s$. At separated feet of $\Sigma_t$ the two radius-$r$ tangent ball tests have strict margins by shrinking from $s$, uniformly for a prescribed positive separation by compactness. Hence they persist on the smoothed surfaces. At nearby feet take uniform tangent graph neighborhoods, using the uniform $C^1$ convergence to the $C^{1,1}$ family. The slopes can be made small enough that the curvature bound yields graph Hessian norm below $1/r$ for all sufficiently small smoothing widths. At the tangent origin the graph then satisfies $|z|\le |x_{\rm tan}|^2/(2r)$, giving both tangent ball inequalities. The signed tests imply unique nearest points at distance less than $r$, by the same elementary squared distance comparison used for (6). This proves the whole-time reach bound.

For a single material parametrization of the closed movie, first trivialize locally in time by projection along the normals of a fixed smooth time slice onto the nearby smooth surfaces. On a neighborhood of the prescribed material subsurface correct this map to the explicit material correspondence. In the reference slice the correction is a map close to the identity in $C^2$, obtained by composing the prescribed correspondence with the inverse projection. Extend it by multiplying its short tangent displacement in the exponential chart by a cutoff which is one on the desired material set and zero outside the larger neighborhood. This is a diffeomorphism for sufficiently close times by $C^1$ closeness to the identity on a compact surface. The construction uses the extra widths on the overlaps, including the through arms and both annuli. Composing on finitely many successive time intervals now gives embeddings of one material torus continuous in $C^2$ with the required correspondence throughout.

## The two displacements

At zero time the full unsmoothed enlarged body fits in the ball of radius $3.996+s=4.997$ by (3). The smooth initial diameter is therefore below $9.996$ for sufficiently small fixed smoothing. At the two opposite $x$ labels the limiting half-chords are $3.041$ and $6.045$. Their growth stays above $3.003$, a lower bound on the largest marked displacement under any rigid alignment. The terminal diameter is at least twice the final half-chord, so its excess over the initial diameter gives unmarked Hausdorff displacement above $1.046$ by taking half the excess. Both apply to the same smoothed closed family with reach at least $1.0005$. They use no estimate on the metric error in the eight remaining regions.
