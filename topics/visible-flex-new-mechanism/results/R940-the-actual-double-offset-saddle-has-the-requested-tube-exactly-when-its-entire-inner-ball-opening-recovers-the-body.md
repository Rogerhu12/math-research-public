# An exact inner-ball test for the prescribed tube of the actual double-offset saddle

Let $R=.49$, $r=.482$, $L=R+r=.972$, and use the complete initial visible core $\Omega$ already enclosed for the two-separator saddle. Define
$$
 \Gamma=\{y:d_\Omega(y)\ge L\},\qquad
 C=\{x:d_\Gamma(x)\ge r\},\qquad
 T=\{u:d_\Gamma(u)\ge 2r\}.
$$
For this closed body the following three conditions are equivalent.

1. The two-sided reach of $\partial C$ is at least $r$.
2. $C=T+\overline B_r$.
3. Every $x\in\partial C$ is at distance $r$ from $T$.

These conditions test the actual closing. They do not require a uniform bound on all the normals of $\Gamma$.

The visible core is compact and star shaped about $O_2$. The first parallel body has the kernel ball $\overline B(O_2,L)$. The erosion retains $\overline B(O_2,R)$ in its kernel. The closed radial solid $C$ is the closure of its interior and its boundary is a topological sphere. Its hard inward balls and the two separators are contained in $C$. The hard outer balls exclude the interior of $C$ and give their original material contacts. The enclosing diameter remains $4.82$ and the two actual antipodal radius-$.49$ balls attain it. These assertions use the exact diameter and the independent inclusion theorem for the double offset. [Kernel and hard-ball preservation](R940-double-offsets-preserve-the-complete-saddle-hard-patches-and-give-an-explicit-positive-reach-through-the-whole-motion.md) · [Two attaining hard-interior balls](R940-the-two-directed-safe-centers-realize-the-full-4point82-diameter-of-the-maximal-saddle-body.md)

## Proof including the endpoint radius

A closed ball $\bar B(u,r)$ lies in $C$ if and only if $d_\Gamma(u)\ge2r$. Sufficiency follows from the distance triangle inequality. For necessity take an actual nearest point $z\in\Gamma$. If $d_\Gamma(u)<r$ then $u\notin C$. Otherwise the point on $[u,z]$ at distance $r$ from $u$ lies at distance $d_\Gamma(u)-r$ from $\Gamma$, which must be at least $r$. Thus $T$ is precisely the set of allowed centers of inner balls.

At any boundary point $x$ one has $d_\Gamma(x)=r$. A nearest $z\in\Gamma$ gives an open exterior ball $B(z,r)$ and $T$ is compact. In particular $T+\bar B_r\subset C$ and $d(x,T)\ge r$ at the boundary. This proves that condition 2 implies condition 3.

If condition 3 holds, an actual inner ball touches at each boundary point. Its center and the exterior ball center must be opposite about $x$, since their interiors are disjoint and both are at distance $r$ from $x$. This also determines the unit normal $n$ uniquely at $x$. For all $y\in\partial C$ the two balls give
$$
 |n\cdot(y-x)|\le |y-x|^2/(2r).
$$
Every nearest-point direction at $x$ is parallel to $n$. To see this without assuming prior smoothness, take small $u\perp n$. The line through $x+u$ parallel to $n$ crosses the two tangent balls. Between them it meets the boundary at a point of the form $x+u+O(|u|^2)n$, with the quadratic estimate from the two sphere graphs. The first variation of squared distance to these boundary points, using both $u$ and $-u$, gives the assertion. If a point at distance $d<r$ has a second nearest boundary point $y$, equality of the two distances and the displayed inequality give $|y-x|^2\le (d/r)|y-x|^2$. Thus $x=y$. This proves condition 1 from condition 3.

Finally suppose condition 1 holds. Any point $p\in\operatorname{int} C$ at distance at least $r$ from the exterior is itself a valid inner ball center. If that distance is $d\in(0,r)$, let $x$ be its nearest boundary point. The proximal normal ray from $x$ through $p$ stays at its normal distance to $\partial C$ up to every radius less than $r$, by the normal-ray characterization of reach. It stays on the interior side. Taking its endpoint at distance $r$, continuity of the distance gives a closed inner radius-$r$ ball containing $p$. Since $T+\bar B_r$ is closed, $C=\overline{\operatorname{int} C}$ gives condition 2, including every boundary point.

A previous sufficient condition requires the convex hull of the nearest core points to every exterior-level point to stay at distance at least $2r$. At a level point where that test succeeds, a proximal normal can be extended a full $2r$ into the complement of $\Gamma$. Every distance-$r$ point reached from it already has the inner ball required above. Consequently unresolved level regions can be tested by the equality $C=T+\bar B_r$ using directed distance fields. A verified $x\in C$ with $d(x,T)>r$ suffices to exclude the requested tube. Finite plots of the two boundaries do not establish that strict inequality.
