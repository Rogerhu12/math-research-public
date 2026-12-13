# A fixed inner wall and two whole rigid shoulders serving four bending arms

**Proved.** Replace the physical profiles that failed the [two distance tests](R940-the-two-material-distance-tests-on-the-six-torus-cylinders-rule-out-every-choice-of-the-two-wall-heights.md). Both inner turns now have a fixed station in both directions. At each end of the fixed inner wall there is a full fixed rounded shoulder and a planar annulus reaching all four sides of a square. Each of the four moving arms still connects both shoulders through the outer waist by a complete exact strip. The new bend starts by going **out** from the waist, with a compensating slope returning towards the hole.

The union, including the whole moving outer waist collar, has one smooth metric, initial diameter below $9.966$, marked growth above $3.014$, and both signed normal ball tests at radius $1.001$ for all times. The upper and lower fixed annuli and the four arms admit a further intrinsic comparison. For either axis at a time, the **entire fixed part and both moving arms on that axis** have a simultaneous complete smooth isometric extension with reach at least $1.001$. It is noncompact. This supplies a common distance for every pair in that extension at every time, including both tangent directions of a common geodesic. Moving points on distinct axes outside the fixed part have no short chords with one another. Among all pairs on the prescribed pieces only the outer waist against an arm still needs a short-chord comparison. This is a reduction of the distance problem, with the eight actual disks still open.

## Profile and certified parameter ranges

Keep the planar outlines $D_t,D_i$ of the [six-cylinder construction](R940-two-waist-and-four-complete-meridian-cylinders-have-one-exact-metric-and-all-rolling-ball-tests-through-a-large-torus-opening.md), their constant perimeters and the same waist arclength labels. The central hole $D_i$ has interior rolling radius $2.008$, flat tips of half-width at least $.014$ with intercept $2.026<c<2.0261$, and lies strictly inside $D_t$. Write
$$
 s=1.003,\quad C=2.02,\quad H=2.07,\quad e=.0001,\quad
 A=c+2e,\qquad B=c+e.
$$
In each case $a$ below denotes the **outer core** intercept on the selected axis. Use the following choices of the height $h$ at which to begin bending and the length parameter $L$.
$$
\begin{array}{c|c|c|c}
 & a & h & L\\ \hline
 x & a_t & .075+.32t & 4.01\\
 y & b_t & .25 & 2.95
\end{array}
$$
In an axial half-plane with radial coordinate $r$, the upper boundary of the material inside the offset is described first. Starting at $(a,0)$ rise straight to $(a,h)$, follow
$$
 (r,z)=(a+C(1-\cos v),h+C\sin v),\qquad 0\le v\le\beta,
$$
to $(X,Z)$, go straight to $(A,H)$, horizontally to $(c,H)$, and down the inner side to $(c,0)$. Reflect at $z=0$. The moving outer portion has length $L$ by
$$
 h+C\beta+\sqrt{(a-A+C(1-\cos\beta))^2+(H-h-C\sin\beta)^2}=L. \tag{1}
$$
In particular both the upper and lower returns along the outward offset at $s$ have lengths
$$
 H+2e+L+\pi s.
$$
The outer circular arc shortens by $s\beta$, and the outward corner arcs add $s(\pi+\beta)$.

Here are strict bounds justifying the construction. From the earlier estimates on the two affinely interpolated supports and the subsequent flat insertions,
$$
 .0444+3.014t<a_t-A<.0455+3.016t,\qquad
 .063<b_t-A<1.911.
$$
For the first upper bound, at $t=0$ one has $a_0\le 2.056392+.0151$ and the change of the support before insertion is at most $3.015$. The insertion varies by at most $.0001$. At $\beta=0$ the left side of (1) is strictly below $L$, by the affine upper bound and convexity in $t$ in the first case, and the displayed constant bound in the second. For positive $\beta<\pi/2$ its derivative is
$$
 C(1-\cos(\beta+\phi)),\qquad
 \phi=\operatorname{atan2}(X-A,H-Z),
$$
strictly positive while $Z<H$. The following upper trials each give $Z<H$ and left side greater than $L$ throughout their intervals.
$$
\begin{array}{c|c|c|c}
  &t&\beta_{\rm trial}&
 \text{lower bound for }h+C\beta_{\rm trial}+a-A+C(1-\cos\beta_{\rm trial})\\ \hline
 x &[0,.2]&1.246&4.011\\
 x &[.2,.5]&1.08&4.035\\
 x &[.5,1]&.8&4.014\\
 y &[0,1]&1&3.25
\end{array}
$$
Thus the roots vary smoothly and have uniform strict margins. At time zero the sharper trials $1.2454$ and $.086$ work for $x$ and $y$ respectively, using $b_0-A>1.9095$ and retaining the vertical term in (1). They imply
$$
 \sqrt{X^2+Z^2+.012^2}<3.979\quad (x),\qquad
 \sqrt{X^2+Z^2+.012^2}<3.967\quad (y).
$$
These bounds use $a_0<2.0716$, $b_0<3.9362$. The trigonometric comparisons follow for example by the alternating series through degrees $12,13$.

## Two noncompact extensions before smoothing

Use coordinates $(x,y,z)$ in the $x$ construction and interchange $x,y$ for the other one. Denote by $g(|z|)$ the radial graph along the straight rise, circular bend and sloped return from $(a,0)$ to $(A,H)$. Take the unbounded solid
$$
 |z|\le H,\qquad |x|\le g(|z|),\qquad
 (x,y)\notin\operatorname{int}D_i. \tag{2}
$$
Its boundary consists of an inner wall, two planar faces perforated by $D_i$, and the two moving walls, with no end condition on $y$. The boundary of the $s$ enlargement has a simple description. Round the inner edge by quarter-circles of radius $s$ in the vertical normal planes of $\partial D_i$. The parallel inner wall has outline $\partial(D_i\ominus B_s)$, where $\ominus B_s$ means erosion by the closed disk of radius $s$. At $z=\pm(H+s)$ the flat part has $|x|\le A$ outside $D_i$. Beyond it use the outward planar offset of each moving profile extruded along the entire $y$ line, including the circular arcs filling its corner normal cones.

We verify this description and its rolling radius. For every boundary point $P$ of (2) and every outer unit normal $n$ in the indicated smooth directions or corner cones, the ball with center $P+2s n$ and radius $2s$ has open interior disjoint from (2).

* At the inner edge a horizontal inward normal has this property from the tangent disk of $D_i$. If its horizontal component has length $d\in[0,1]$, the horizontal distance to points outside $D_i$ is at least $2sd$, by the nested smaller tangent disk. The remaining vertical distance is at least $2s\sqrt{1-d^2}$ on the corresponding top or bottom. Flat tops separately give the vertical inequality.
* On the positive upper circular bend the disk of radius $C$ about $(a+C,h)$ avoids the whole planar projection of the solid in its interior. The initial rise remains to its left, and above $Z$ the right boundary goes left from $X$ while the height increases. The lower half is farther away than its reflection. On the bend the radius-$2s$ disk is nested in this disk. At any height along the initial straight rise the same disk argument works after translating the center down to that height, using reflection for negative heights.
* The sloped face has a supporting line with normal $(\cos\phi,\sin\phi)$, since all of the lower profile up to $Z$ is left of or at $X$, and the flat top ends at $A$. At $(A,H)$ both limiting normals are supporting. At $(X,Z)$ the unit normals run from angle $-\beta$ to $\phi$. For every other projected point $Q$ of the solid, the radial component of $Q-(X,Z)$ is nonpositive. Its dot product with a unit vector in that angular interval is maximal at an endpoint. Both endpoints already satisfy $2(2s)n\cdot(Q-P)\le |Q-P|^2$, which gives the assertion throughout the cone. All other cases follow by reflection.

In particular $P+sn$ has distance exactly $s$ from the solid with unique nearest point $P$, by the strict inequality for radius $s$ away from $P$. Conversely any point at distance $s$ has such a nearest point and normal, by one-sided minimization on the faces. There are no intersections between unrelated normal cones since the inner edge is separated from the outer edge by $2e$ or more at the top. This proves the offset description. Its interior and exterior ball centers at radius $s$ are respectively $P$ and $P+2sn$. Every such pair of opposite centers is at distance at least $2s$ even for different feet. The displayed faces join tangentially, giving a $C^{1,1}$ embedded boundary. Opposite centers or the two signed balls imply the usual unique normal projection for distances less than $s$.

The part $|x|\le B$ of this surface is fixed. Its complement consists of two generalized cylinders with parallel straight directions $y$ and with constant lengths between their two horizontal joins by (1). The joins are in the middle of flat intervals. Thus the complete noncompact surfaces have an exact common metric by the identity on the fixed part and physical arclength times $y$ on each moving part. In particular the common fixed area contains the inner wall, the rounded shoulders and the two flat square annuli with footprints
$$
 [-B,B]^2\setminus\operatorname{int}D_i. \tag{3}
$$
Those same parts are fixed in the second noncompact family.

## Smoothing without a moving station on either shoulder

Convolve each full closed offset meridian in its periodic unit arclength with a smooth even nonnegative kernel of mass one supported in $[-\eta,\eta]$, for fixed sufficiently small $\eta\ll e$. The reflection symmetries preserve the two waist centers. Every straight neighborhood of radius $\eta$ remains unchanged. Both flat joining lines at $|x|=B$ therefore remain fixed. On the inner rounded part use the identical convolution of the two scalar components in the vertical normal plane at each point of $\partial D_i$. This agrees exactly with the planar construction on the flat tips. The operation is well-defined through the horizontal join to the planar annulus, by continuing the shoulder for a short horizontal interval beyond its top. In the final $\eta$ of the rounded turn the displacement along the outward normal of $D_i$ can already be positive, by at most $2\eta$. Use that displaced point for the join to the planar piece. The flat annulus in (3) may lose a width at most $2\eta$ along the hole. It retains a full planar annulus. The inner and moving convolutions have disjoint transition regions.

After convolution, restore the original upper return length $H+2e+L+\pi s$ by varying $\beta$ near its root. To see this uniformly, the unsmoothed curves have bounded curvature on finitely many pieces with smooth endpoints and uniformly nonzero piece lengths near the roots. The convolved speeds approach one uniformly. The derivative of the total length with respect to $\beta$ converges to the derivative before convolution. Indeed outside an $\eta$ neighborhood of the joins the differentiated unit tangents are uniformly smooth on the individual pieces and the derivative of their norm is zero. In the join neighborhoods all parameter derivatives of the unit tangent needed for this first derivative are bounded on each side at fixed arclength, with no delta term because the tangent is continuous. These neighborhoods have total length $O(\eta)$. The moving arclength endpoint contributes the original derivative as the speed there is one. This also follows by computing separately from the middle of one flat interval to the next. The positive derivative in (1) now gives smooth nearby roots, uniformly converging to the original ones. The flat joining lines, the whole inner shoulder and the vertical waist lines remain exactly registered. Arclength on the smoothed meridians gives the common metric as before.

Here are details on preservation of the uniform tube. The planar meridians before convolution have absolute curvature at most $1/s$, since $C-s>s$. After convolution the second derivative is bounded by $1/s$ and the speed tends uniformly to one. The fixed inner shoulder has the same meridional estimate. Its other principal curvature is bounded by $1/(2.008-s)$ since its inward displacement from $\partial D_i$ is at most $s$ and the generating curve has unit normal components bounded by one. This follows directly by differentiating the parallel planar curves. The two directions are principal because the vertical normal plane at a fixed base point of $\partial D_i$ is independent of the meridian parameter. Thus all principal curvatures are bounded above in absolute value by $1/s+o(1)$.

For clarity, choose $s'=1.001$. On sufficiently small tangent graph charts the graph Hessian has norm strictly below $1/s'$ for all small $\eta$, by the curvature estimate and arbitrarily small slope. Such charts are uniform by $C^1$ convergence on the fixed finite pieces and their tangential joins, also in the extruded ends where translation removes the unbounded coordinate. In particular a tangent $s'$ ball of either sign misses the local sheet except at its foot by comparison with the quadratic graph at that foot. Opposite $s'$ balls at nearby feet cannot overlap. Otherwise the midpoint of their centers lies in both open balls and near the common limiting foot. On its vertical line in the chart, the graph would have to lie both above and below this midpoint, since each center is strictly on its own side of the graph at that horizontal coordinate. For separated feet strict separation at $s'$ before convolution follows by shrinking from $s$ in the opposite-center inequality. Equality would require both normals identical and then the same foot. Compactness gives the result after convolution. In taking limits, pairs tending together to infinity in the transverse direction reduce by translation to the unperforated planar product, and pairs of unbounded separation need no test. This argument also gives the two ordinary tangent ball tests. The resulting extensions are smooth, proper and complete, with reach at least $s'$.

## A single bounded union and its cross tests

Take the common fixed inner wall, both shoulders and the planar parts truncated to the square (3). To these add the two complete strips on each axis of half-width $.012$ in the corresponding transverse coordinate. This uses both noncompact families and discards their other extruded parts. Finally add the outer waist cylinder over $\partial(D_t+s\overline{\mathbb B}^2)$ at $|z|<.060$, where $\overline{\mathbb B}^2$ is the planar unit disk. At each outer crossing it exactly overlaps the matching arm on a flat rectangle, since $h\ge .075$ and the flat tip half-width is at least $.0149$. The registration is fixed there and at the inner joins. These charts give a bounded embedded surface with boundary, with the same full Gram tensor at every time. One can take slightly narrower closed strips in referring to its eight complementary disks in the torus. In each half the four strips connect the outside square of the fixed annulus to the outer waist in cyclic order.

For the joint ball tests, pairs from the same noncompact extension are already covered. Before smoothing, every interior ball center of one meridian strip has absolute axial coordinate at least $c$, whereas both ball centers on a perpendicular strip have that coordinate at most $.012$ in absolute value. The gap is strictly greater than $2s$. The same argument works in reverse and separates the feet and the corresponding open normal segments.

It remains to compare the outer waist to the strips and fixed parts. We first work at radius $s$ before smoothing. The waist interior centers are on $\partial D_t$ with $|z|\le .060$. Its exterior centers are on the outward parallel at $2s$.

* A fixed interior center lies either on the inner wall inside $D_t$ in planar projection, or on the upper or lower face with $|z|=H$. In the latter case $H-.060=2.01>2s$. These cover the order against waist exterior centers. In the reverse order use the inner tangent disks against the waist interior centers outside $D_i$, with the vertical component as in (2) at an inner corner. A flat planar face by itself uses the vertical normal.
* An interior center of an arm whose radial coordinate $r$ is at most $a$ has planar projection in $D_t$ by the flat tip. For $r>a$ put $v=r-a$. The planar distance to an exterior waist center is at least $2s-v$ by comparison with $(a,y)$ on that flat tip. Here $v\le C(1-\cos\beta)<2s$. On the upper bend $(2s-v)^2+(z-h)^2\ge 4s^2$ since $C>2s$. On the sloped return $v$ decreases and $z$ increases. The same inequalities apply below after reflection.
* For the reverse order the exterior center on the straight outer rise or the circular bend has axial coordinate at least $a+2s$ on the positive side. At the outer corner this remains true for normal angles between $-\beta$ and zero. For angles between zero and $\phi$ the waist interior centers lie behind the supporting plane through the corner, since their axial coordinates are at most $a$ and their heights at most $.060$. This also covers the sloped return. At the top join to the flat part the same supporting plane and the horizontal top plane give the cone condition. The signs and axes reflect as before.

The two ordinary tests follow from the opposite-center separation by subtracting one radius. All of these separated tests persist at $s'$ after smoothing by the same shrinking argument. The only possible common feet between the outer collar and an arm are in the flat overlap or its closure, with a common flat neighborhood in the extended charts. Indeed before smoothing, an arm point at $|z|\le .060$ is on a straight wall, since the upper circular bend has height at least $h$ after offset, as does the beginning of the outer corner. Only the outer straight wall meets the waist. Thus near these coincidences both signs agree with the common plane. This proves the joint normal tests and embedding including through the crossings.

The initial radius of every unsmoothed strip core point is below $3.979$ by the trials following (1), convexity along the return segments and monotonicity along the bend. For the stationary square the core bound is $\sqrt{2B^2+H^2}<3.54$. Waist core points have norm at most
$\sqrt{(3.921+\sqrt2(.0151))^2+.060^2}<3.944$.
Adding $s$ and taking sufficiently small fixed $\eta$ thus keeps diameter below $9.966$. Both displacement witnesses survive exactly on the outer waist. Its opposite $x$ half-chord grows by more than $3.014$ and ends above $6.088$. Thus any closed completion keeping the initial cap inherits $\delta_{\rm mat}>.3024D_0$ and $\delta_{\rm E}>1.105$ at the same time.

## Which pair distances remain to be checked

The fixed portion and either pair of parallel arms lie in one complete smooth comparison family throughout the motion. All short-chord upper and geodesic lower bounds with radius $1.001$ hold there on the **same intrinsic distances** for those labels, since the surfaces are properly embedded, have the asserted tube and are isometric. This includes the inner rises, the turns, and their entire transverse widths. If two arm points outside the fixed portion are on perpendicular axes, their absolute axial coordinates are at least $B$, hence their distance is at least $\sqrt 2(B-.012)>2.84$. The outer waist has its own complete isometric cylindrical extension. For the waist against the fixed part there is no chord shorter than $2s'$. This follows from the vertical bound $H-.060>2s$ at and above the shoulder turn, and from the planar separation above $2s$ between the two parallel outlines along the inner wall. The small smoothing region near the initial shoulder turn still has the strict vertical margin.

Consequently the one remaining class for these pairwise short-chord tests is a moving arm outside the fixed region against the moving outer waist. In particular a positive distance window just for this last class would still leave the simultaneous realization problem. Individual comparison surfaces need not produce a single global distance function. They do not determine a common metric on the eight disks, or a closed extension with the tube.
