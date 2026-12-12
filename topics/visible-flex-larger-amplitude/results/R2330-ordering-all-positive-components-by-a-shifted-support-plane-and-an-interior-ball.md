# R2330. Ordering all positive components by a shifted support plane and an interior ball

**Proved geometric criterion.** Let a closed $C^2$ embedded sphere have outward unit normal $n$, position $P$, height $z$, and $W=\operatorname{diag}(1,1,.12)$. Suppose
$$
 n\cdot WP>.11476+.3308\,n\cdot Wn,\qquad
 \operatorname{reach}(P)>.33,\qquad |z|<2.27 .
$$
It suffices that the first inequality hold on the nonnegative curvature set. Assume one can separate the sphere by complete strictly saddle height strips at a positive and a negative height between $-1.28$ and $1.28$. Then in **every** chamber and for **every** nonempty finite collection of closures of positive-curvature components in that chamber there is an open set of height directions with no critical point at any maximum on their union. The directions may depend on the surviving collection. No bound on total positive curvature is needed, no common sign of the elliptic forms is required and there may be saddle holes.

### Low heights and the high part of a cap

A vertical normal would give
$$
 .12|z|>.11476+.3308\cdot.12=.154456.
$$
In particular no height with $|z|\le1.28$ is critical. In the central chamber the vertical height suffices. In the upper chamber, if the minimum height of the given union is at most $1.28$, use $-z$ and this same test.

In the remaining case all points of the union are above $1.28$. We claim that the ordinary support relative to $O=1.27e_3$ is strictly positive **on this union**. Indeed,
$$
 n\cdot(P-O)>.44556-.291104 n_z^2+(.88z-1.27)n_z .
$$
If $n_z\ge0$, the last term is at least $-.1436$, leaving more than $.0108$. If $n_z=-s<0$, the ball of radius $.33$ centered at $P-.33n$ is in the closed bounded body by the reach assumption. The body has the same maximum height as its boundary, so
$$
 z+.33s+.33<2.27.
$$
It follows that
$$
 n\cdot(P-O)>.44556-.4372s-.000704s^2\ \ge\ .007656 .
$$
This calculation uses a bound on **height**, not a bound on the weighted position $WP$. For the lower chamber reflect the vertical coordinate and use the reflected center.

Write $C$ for the given compact union in the high part. Along any continuous path of unit directions from $-e_3$ to $e_3$ the function
$$
 e\longmapsto\max_{p\in C} e\cdot(P(p)-O)
$$
changes sign. At a zero all the supporting planes pass through $O$. At any maximizing point a critical height would give $e=\pm n$, contradicting the ordinary support just proved. In each of the cases the noncritical conclusion persists on an open set of directions, by compactness and passage to a subsequence of maximizing points. This proves the geometric assertion.

### Consequence for the full time interval

For an analytic nonflat surface with a finite parabolic graph and only finitely many null tangencies, avoid all exceptional great circles as in R2385. On a regular arc at a noncritical maximum the level tangent is the arc tangent, so the good direction is also noncharacteristic. Choose a maximizing component and remove it. Apply the geometric assertion anew to the remaining collection, so no previously removed interior has to satisfy the new maximum condition. The resulting order gives exactly the stress-removal condition of [R2302](R2302-one-exposed-level-per-positive-component-even-with-saddle-holes.md).

For any movie satisfying the strict hypotheses uniformly, with no flat points, the approximation and positive-time degree-five perturbation of [R2322](R2322-avoiding-characteristic-parabolic-arcs-at-every-positive-time-while-keeping-the-initial-sphere.md) therefore give arbitrarily close centers with all fixed-initial tensor directions physically attainable to first order. The perturbed maps need not preserve the original mirror symmetries. The strict tube bound persists under sufficiently small $C^2$ perturbations. For instance a violating sequence of distinct contact pairs in the chord-to-tangent-plane formula would converge either to a distinct violating pair or to one point, where the second-order Taylor expansion gives the reciprocal curvature bound. Both cases contradict the original strict bound. This is also uniform over the compact time interval.

For R2151 the weighted inequality is the R2176 support estimate, the tube is in R2245 and the cutting heights can be $\pm.2$ by R2319. The height and nonflatness requirements for the **entire** movie are separate from R2393, which provides nonflatness only for the original initial section. The geometric criterion does not use or assert that the unperturbed piecewise analytic immersion has only isolated characteristic tangencies.
