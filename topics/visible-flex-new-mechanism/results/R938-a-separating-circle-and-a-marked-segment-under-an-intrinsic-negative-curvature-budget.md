# A separating circle, a marked segment and the negative intrinsic curvature budget

Let $X$ be a $C^2$ immersed material sphere, with $N_- =\int_M(-K)_+\,dA<2\pi$. Let $C$ be an embedded simple circle **in the material sphere**, with two marked points $P,Q$ in opposite complementary disks. All positions below are their actual images under $X$. Put $c=1-N_-/(2\pi)$ and $s=\sqrt{1-c^2}$. For any unit vector $e$, choose a finite cyclic polygon of material samples $Z_j$ on $C$ and a known upper bound $\epsilon$ on the distance of each point of the whole circle image to the polygon's union of line segments. Set
$$
 m=\min(e\cdot P,e\cdot Q)-\max_j e\cdot Z_j,\qquad
 B=\max_{Y\in\{P,Q\},j}|(I-ee^T)(Y-Z_j)|.
$$
Then
$$
 c\,m-s\,B\le\epsilon.\tag{1}
$$
The formula with the entire circle uses $\epsilon=0$ and suprema in place of finite maxima. Finitely many arbitrary candidate directions can be tested independently. The bound also applies to any pair of points chosen in the opposite disks, even if the image of the material circle has a self-contact.

For a direction $v$ with $v\cdot e=\cos\beta\ge0$, every difference $v\cdot(Y-Z_j)$ is at least $m\cos\beta-B\sin\beta$. Linear interpolation along a segment preserves this bound. Passing to the whole circle costs at most $\epsilon$. If (1) failed, then $m>0$ and this lower bound would remain strictly greater than $\epsilon$ throughout a spherical cap with angular radius slightly larger than $\arccos c$. The cap can be chosen in a hemisphere since $c>0$. On each of the two complementary closed material disks, the maximum of $v\cdot X$ would occur in its interior. For almost every such direction the height is Morse and has a saddle, with normal $v$ or $-v$. The area formula, counting the two signs over disjoint antipodal caps, requires $N_-$ at least the area of the first cap. That area exceeds $2\pi(1-c)=N_-$. This gives (1), including $N_-=0$.

There is a distance interpretation. If the compact convex segment $[P,Q]$ and $\operatorname{conv}(X(C))$ are disjoint, take $e$ along the shortest connector pointing toward the segment. The projection theorem for the closest points of the convex sets gives $m=\operatorname{dist}([P,Q],\operatorname{conv}(X(C)))$. Hence the distance is at most $sB/c$. A global true diameter can replace $B$ if desired. If the segment meets the hull this distance is already zero. With a finite polygon the same convention gives (1) for its hull and the same certified $\epsilon$.

For an exact unit-speed material geodesic and reach at least $\tau$, consecutive samples separated by material arclength $h$ give $\epsilon\le h^2/(8\tau)$ on their subarc. Indeed interpolation between the endpoints has the interval Dirichlet Green kernel for $X''$, whose absolute integral is at most $h^2/8$, and $|X''|\le1/\tau$. A generally curved prescribed material arc uses its own bound on space acceleration. With only a speed upper bound one can instead reach the nearer of the two vertices by at most half the upper path length. The curvature budget in (1) is still that of the measured surface or of an exact target. Pointwise near equality of the first form does not by itself transfer $N_-$.

The [bounded strong-turn comparison](R938-a-curvature-area-obstruction-to-bounded-corrections-of-the-strongly-turned-sphere.md) applies the same sphere argument to one explicit direction cap. Formula (1) permits a different test direction, a different circle or a completely different material sphere. For multiple separators, the union of any directions in one hemisphere forced to have a saddle also has area at most $N_-$; overlapping directions are counted once unless additional distinct saddles are forced by the material subdivision.
