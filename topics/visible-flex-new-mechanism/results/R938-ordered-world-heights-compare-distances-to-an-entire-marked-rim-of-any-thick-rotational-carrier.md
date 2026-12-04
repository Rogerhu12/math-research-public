# Ordered horizontal sections compare the distance from different marked points to an entire rim

Let $\Sigma$ be a compact embedded $C^2$ sphere, with reach at least $r>0$. Two disjoint marked Jordan curves $C_0,C_1$ bound its registered closed annulus $A$. Assume the metric in these material coordinates obeys $(1-\varepsilon)g\le I\le(1+\varepsilon)g$ on the entire sphere for a rotational metric $g=ds^2+p(s)^2du^2$. The curves correspond to $s=s_0,s_1$ with $s_1>s_0$. Write $L=s_1-s_0$. The coordinate $s$ is a globally defined real-valued 1-Lipschitz function for $g$, including both regular poles. Every point of $C_1$ has a material meridian of $g$-length $L$ to $C_0$, contained in $A$. Every path in the whole sphere from $C_1$ to $C_0$ has $g$-length at least $L$.

## Anchoring both boundaries

Join finitely many points of $A$ by the triangles of an abstract annulus, giving a continuous piecewise affine map to space. Its polygonal boundaries use the two actual ordered lists of rim vertices. For every pair of consecutive boundary vertices $P,Q$, let $\gamma:[0,1]\to C_i$ be the actual registered arc from $P$ to $Q$ in the indicated order. Attach a strip using the map
$$
Y(v,t)=(1-t)\gamma(v)+t\big((1-v)P+vQ\big).
$$
Adjacent strips agree on their common ends. Their outer boundaries are exactly the physical curves with their supplied parametrizations. If the whole arc has length at most $b<r$, then each point of that strip is at distance at most $b$ from $P\in\Sigma$. For uniform samples in the registered $u$, the conditional bound $b=2\pi\sqrt{1+\varepsilon}\,p(s_i)/m$ suffices, where $m$ is the number of samples around $C_i$.

Suppose every spatial triangle has vertex diameter at most $d<r$. For a convex combination $Y=\sum w_iX_i$ of its three vertices take its nearest point $P_*$ on $\Sigma$, which exists uniquely since $\operatorname{dist}(Y,\Sigma)\le d$. Write $e=|Y-P_*|$. The two open radius-$r$ tangent balls at $P_*$ contain no point of $\Sigma$. Applying the ball inequalities to the vertices and summing gives
$$
2re\le e^2+\sum_{i<j}w_iw_j|X_i-X_j|^2\le e^2+d^2/3.
$$
The branch $e<r$ gives $e\le e_d=d^2/[3(r+\sqrt{r^2-d^2/3})]$. This is the triangle estimate from [the hard-anchored net](R938-a-hard-anchored-triangle-net-encloses-every-possible-thick-carrier-and-transfers-certified-boundary-distances.md).

Nearest projection now gives a continuous map $F=\pi Y$ on the entire annulus including both strips. Its restrictions to the two outer boundary circles are the two original marked curves pointwise, since those points already belong to $\Sigma$. Suppose one genuine lower polar point lies strictly farther than $e_d$ from all triangle images and farther than $b$ from all the corresponding strips. These conditions ensure that $F$ omits that point. Identify the punctured sphere with the oriented plane by a homeomorphism. For each $P$ in the interior of $A$, the sum of winding numbers about $P$ of the two boundary images, oriented as the boundary of the parameter annulus, is $+1$ or $-1$. Indeed $P$ lies between two nested Jordan curves in that plane. The puncture lies in the component beyond $C_0$ and the other polar cap lies inside $C_1$. Only one curve encloses $P$. If $P$ did not belong to the image of $F$, the two boundary loops would be homologous with the same parameter orientation in the plane minus $P$, contradicting the computed boundary sum. Consequently every point of the genuine annulus occurs as a nearest projection from this mesh or a strip. This use of surjectivity allows folded triangles.

## Distance inequalities for one physical surface

Choose increasing heights $z_i$ strictly above the entire lower rim and strictly below the entire upper rim. Keep all chosen levels farther than $b$ from the height ranges of both strip images. Any path in $A$ from $C_0$ to an upper marked point crosses the listed levels in order, by selecting the first crossing of each successive level. At each crossing the surjectivity just proved supplies a point $Y$ in a mesh triangle within $e_d$. Thus that triangle meets the closed slab $[z_i-e_d,z_i+e_d]$. Project the slab intersection horizontally, enlarge it by $e_d$ in each coordinate and place that set at height $z_i$. The union of all resulting boxes covers every possible crossing. Grouping triangle intersections in larger boxes only weakens the resulting lower bound.

Start at a covering of $C_0$ by sets $B$. Set the initial cost to zero. Carry the costs through the successive slabs using
$$
D_{i+1}(C)=\min_{B}\{D_i(B)+\operatorname{dist}(B,C)\}.
$$
Use the actual upper marked point as the final singleton. The resulting number $l_*$ bounds from below the $I$-length of every annular path to this point, hence $l_*\le\sqrt{1+\varepsilon}\,L$. This calculation allows a different spatial position within the same box on each incident edge. A witnessed curve that remains in those boxes still pays at least this sum.

For an independently chosen point of $C_1$ and an actual endpoint on $C_0$, take any chain of points on the full sphere with successive ambient chord lengths $d_j<2r$. The intrinsic-distance bound for a set of reach at least $r$ gives a path of length at most
$$
u_*=\sum_j2r\arcsin(d_j/(2r)).
$$
The short connecting arcs may leave the annulus. Their full-sphere $I$-length is still at least $\sqrt{1-\varepsilon}\,L$. The ratio at two different upper points therefore obeys
$$
\frac{l_*}{u_*}\le\sqrt{\frac{1+\varepsilon}{1-\varepsilon}}.
$$
A strict violation excludes the simultaneous reach and metric requirements on the specified physical object with those marked material boundaries. The test uses the lower bound for reach supplied by an actual diameter witness; a larger design radius requires an independent reach hypothesis. To conclude a strict numerical exclusion one must enclose the material locations, all relevant hard arcs and triangle vertices, distances and dynamic-program values outwards on the proper side. A floating-point positive difference alone does not supply those enclosures.

For physical shape changes one may also minimize the feasible upper chain length independently at every marked endpoint. Along a fixed active chain with nonzero chords and fixed tested radius, its derivative is
$$
\sum_j \frac{\widehat{X_{j+1}-X_j}\cdot (\delta X_{j+1}-\delta X_j)}
{\sqrt{1-|X_{j+1}-X_j|^2/(4r^2)}}.
$$
This gives a physical proposal to reduce the spread of chain upper bounds. Multiple minimizing chains may exchange as the surface moves. The slab lower bound and new minimizing upper chains must both be evaluated on the new position. Equality of several upper bounds would not establish a rotational metric.
