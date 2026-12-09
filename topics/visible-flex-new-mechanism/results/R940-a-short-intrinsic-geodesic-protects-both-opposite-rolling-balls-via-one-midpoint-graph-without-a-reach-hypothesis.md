# Opposite tangent balls on a short intrinsic geodesic

Let $M$ be a compact closed $C^2$ immersed surface in $\mathbb R^3$ with $\|S\|_{\rm op}\le1/r$ everywhere. Take coherent normals on the patch below (in particular the global outward normal for a closed embedded boundary). For two material points $p,q$ with $d_M(p,q)<\pi r/2$, the open radius-$r$ ball centered at $p+rn_p$ and the one centered at $q-rn_q$ are disjoint. The statement also holds after reversing both signs. No reach or exterior-pair distance hypothesis enters the proof. The bounds apply to this coherent sheet even if distant sheets approach it.

**One ordinary ball.** A unit-speed spatial $C^2$ curve $c$ of length $s\le\pi r$ with $|c''|\le1/r$ has chord $d=c(s)-c(0)$ with $|d|\ge2r\sin(s/(2r))$. Indeed the tangent dot products in $|d|^2=\int\!\int T(v)\cdot T(u)\,dv\,du$ dominate $\cos((v-u)/r)$. In addition the angle between $d$ and $T(0)$ is at most $s/(2r)$. Set $a=s/(2r)$ and let $e$ be any unit vector perpendicular to $T(0)$. The vector $w=\cos(a)e-\sin(a)T(0)$ has angle $\pi/2+a$ to $T(0)$, and
$$w\cdot T(u)\le \sin(u/r-a),\qquad 0\le u\le s.$$
The angle bound on $T(u)$ gives this inequality since $s/r\le\pi/2+a$. Integration gives $w\cdot d\le0$. For $a<\pi/2$, varying $e$ proves the chord-angle statement. At $a=\pi/2$ the same inequality directly gives $d\cdot T(0)\ge0$. Thus for every initial unit normal $n$,
$$|d\cdot n|\le |d|\sin a\le |d|^2/(2r).$$
The endpoint avoids both ordinary open tangent balls at its start. This conclusion applies in particular to minimizing intrinsic geodesics of length at most $\pi r$.

**One graph over a real tangent disk.** Choose any minimizing geodesic from $p$ to $q$ and let $m$ be its midpoint. Identify $T_mM$ with a plane in world space and let $\pi_m$ be orthogonal projection onto this plane, measured from $m$. For every point in the intrinsic open ball $B_M(m,\pi r/2)$ its tangent plane makes angle less than $\pi/2$ with $T_mM$. Parallel along a minimizing path, the world normal has speed at most $1/r$. Even without a global choice of sign, each plane here has its local normal with positive dot product with $n_m$. Projection has invertible differential.

For any point at intrinsic distance $\pi r/2$ from $m$, let $T_0$ be the initial unit tangent of a minimizing geodesic to it. Its projected displacement in direction $T_0$ is at least $\int_0^{\pi r/2}\cos(u/r)du=r$. Consequently the restriction of $\pi_m$ to
$$Z=B_M(m,\pi r/2)\cap\pi_m^{-1}(B_{T_mM}(0,r))$$
is proper as a map to the open plane disk. The preimage of a compact subset cannot approach the intrinsic sphere, and $M$ is compact. It is also a local diffeomorphism. The component containing $m$ covers the entire disk, and the disk is simply connected, so this component is one graph. No uniqueness of polar geodesics or absence of a cut locus was used. Minimizing geodesics exist by compactness for the induced $C^1$ metric, and their ambient accelerations equal their normal curvatures. Equivalently, in a coordinate patch the first variation of energy gives the Euler–Lagrange equation in the weak sense. The bounded-speed minimizer then has continuous velocity and satisfies the geodesic equation with continuous Christoffel symbols.

**The common lens.** Write $d_M(p,q)=2ar$ with $0<a<\pi/4$. Both feet lie on this graph, since their intervening arcs from $m$ have length at most $ar<r$. The midpoint of the *world positions* $p,q$ deviates from $m$ by at most $r(1-\cos a)$: integrate $|T(v)-T(-v)|\le2\sin(v/r)$ on $0\le v\le ar$ along the centered unit-speed geodesic. Likewise $|n_p-n_q|\le2\sin a$. The midpoint of the two opposite ball centers therefore projects within
$$r(1-\cos a+\sin a)<r$$
of $m$. The same bound holds for the other ordered signs.

Every point $x$ on the graph above the plane disk has $d_M(x,p),d_M(x,q)<(\pi/2+a)r<\pi r$. The ordinary-ball result excludes $x$ from the interiors of all four tangent balls. For each open ball, its projected disk intersected with $B_{T_mM}(0,r)$ is convex and contains the projection of its foot. Over this connected intersection the vertical fiber of the ball is an open interval and stays on one side of the graph. At its foot the upward-normal ball is above the graph and the downward-normal ball is below, since both normals have positive dot product with $n_m$. If the two opposite centers were less than $2r$ apart, their midpoint would be interior to both balls, project into this disk, and be simultaneously above and below its graph. That contradiction proves both ordered inequalities. The case $p=q$ gives equality directly.

For distinct world feet, write $k_{pq}$ for the reciprocal critical radius from the two signed normal comparisons. On a complete surface with $B=\sup\|S\|_{\rm op}>0$, the result implies $k_{pq}\le B$ for $d_M(p,q)<\pi/(2B)$. Conversely any known path of length at most $L$ between the feet gives the numerical lower certificate
$$B\ge\min\{k_{pq},\pi/(2L)\}.$$
A short ambient chord alone does not upper-bound $d_M$. The local result does not remove the need to check remote material pairs.

[Opposite critical radius formula and actual torus](R940-the-first-supported-tangent-and-curvature-step-on-the-expanded-torus-reduces-its-certified-initial-diameter-and-stands-a-new-opposite-radius-test.md). [Earlier single-arc ordinary criterion](R940-one-short-material-arc-bounds-both-endpoint-rolling-balls-on-the-actual-selected-torus.md).

## The distance cutoff extends to $2r$

For $d_M(p,q)=2ar$ with $0<a<1$, let $P_m$ project onto the tangent plane at the geodesic midpoint. The acceleration of a unit-speed surface geodesic is normal. Its normal turns by at most $|s|/r$ from $n_m$, so $|P_m\gamma''(s)|\le\sin(|s|/r)/r$ on $|s|\le ar$. Its centered second difference now satisfies
$$\left|P_m\left(\frac{p+q}{2}-m\right)\right|\le\int_0^{ar}(ar-s)\frac{\sin(s/r)}r\,ds=r(a-\sin a).$$
The normal difference in the projected center midpoint contributes at most $r\sin a$. Thus that midpoint lies at projected radius at most $ar<r$. Both feet and their subarcs to $m$ also project within this radius. Each point in the midpoint graph is at intrinsic distance less than $(\pi/2+a)r<\pi r$ from either foot. The same graph and ball-side argument proves both opposite inequalities. The endpoint $d_M(p,q)=2r$ follows by continuity along this minimizing geodesic. Consequently every connecting path of length at most $L$ gives
$$\sup_M\|S\|_{\rm op}\ \ge\ \min\{k_{pq},2/L\}.$$
The comparison uses the normal acceleration of the minimizing geodesic. The path supplying the upper length estimate may be arbitrary.

## Curvature needed in a local certificate

Suppose a specific path from $p$ to $q$ has length at most $L\leq 2r$. It suffices to know $|S|\leq 1/r$ on the intrinsic open ball $B_M(p,\pi r/2+L)$, with its boundary value supplied by continuity. Write $m$ for a midpoint on a minimizing geodesic, $a=d_M(p,m)=d_M(q,m)\leq L/2$, and $b=d_M(x,m)<\pi r/2$ for a point of the projected graph. On a minimizing curve from either foot to $x$, a point at parameter $s$ from that foot has distance from $m$ at most $\min(a+s,b+\ell-s)\leq (a+b+\ell)/2\leq a+b$. Thus the entire curve lies within $2a+b\leq L+b$ of $p$. The midpoint projection construction needs only the smaller intrinsic ball about $m$. All curvature comparisons and the two local ball-side tests above consequently take place inside the stated patch. This form requires an intrinsic clearance from its boundary, which can itself be certified by a lower metric bound in a chart.
