# Uniformly finitely many long contact arcs across all exact poses and radii

**Proved.** Use the [one rational polynomial middle](./R940-one-rational-polynomial-middle-excludes-the-contact-oscillator-at-every-allowed-radius.md) and its fixed smooth metric $g$. For every $h>0$ there is a number $n(h)<\infty$ with the following property. For any $C^{1,1}$ isometric embedding of $(M,g)$ and any $0<r\le R_1$ within its reach, at most $n(h)$ distinct signed radius-$r$ rolling centers have a contact arc of length at least $h$. The bound is independent of the pose. In particular in the absence of antipodes, all genuine multiple feet lie on at most countably many closed circular arcs, even if their union is dense.

More generally a failure of uniform finiteness for a fixed smooth metric with the same strict curvature gap forces the contact oscillator on an entire nontrivial geodesic segment at a limiting positive radius. The proof uses pairs of arcs in the same embedding but permits the embedding to change from pair to pair.

## Extracting two nearby geodesics

Use shorter circular subarcs of uniform positive length, with their midpoints and a chosen orientation. Their pullbacks are unit speed material geodesics by the [rolling arc comparison](./R940-positive-area-of-rolling-contacts-forces-an-intrinsic-harmonic-oscillator-on-a-geodesic.md). Contact arc length means the length of an embedded arc, so the given lower bound implies $r\ge h/(2\pi)$. Since radii are bounded below we may always take the subarcs short enough. If there is no bound on the number, compactness of the material unit tangent bundle and a packing argument give, in successive embeddings, pairs of distinct centers of the same sign with mid-geodesic data approaching each other. Pass to one sign, a limiting radius and limiting initial data.

For each pair rescale lengths by $1/r$ to make the two radii one. Write $t,y$ for Fermi coordinates along the first geodesic and $k(t)$ for its rescaled intrinsic curvature. The charts on a common small rectangle have uniform smooth bounds since the data and radii range over compact sets. The second geodesic is a graph $y=u(t)$ on a common interior interval, with $u\to0$ smoothly. Set
$$
          \epsilon=(u(0)^2+u'(0)^2)^{1/2}.
$$
This is nonzero: coincidence of unparametrized geodesics on the interval would identify the same-sign centers. On a smaller fixed interval $u/\epsilon$ converges smoothly along a subsequence to a nonzero scalar Jacobi field $J$, with $J''+k_\infty J=0$. Indeed the initial data after division by $\epsilon$ have norm one, and the transverse linearized graph equation along a geodesic in Fermi coordinates is the normal Jacobi equation. This conclusion also follows by differentiating the geodesic flow with respect to the two initial data and taking the transverse component, which is unchanged to first order by graph reparametrization.

## Difference of the two actual centers

Use $Y$ for the rescaled immersion, $T,E$ for the unit longitudinal and transverse fields, and $n$ for the unit normal pointing toward the first center. On the first arc $E(t,0)=e$ is a fixed unit vector. With $b,c$ the mixed and transverse second form entries, one has $n_y=-bT-cE$. By [(5) of the single arc estimate](./R940-a-single-saturated-circular-geodesic-forces-a-Jacobi-inequality-and-a-second-equality-test.md), on compact subintervals
$$
 \|b(\cdot,y)\|_2=O(|y|),\qquad
 \|c(\cdot,y)-k\|_1=O(|y|).
$$
The constants are uniform: in those estimates the metric, the longitudinal cutoff derivatives and the unit curvature bound suffice, and the first derivatives of the moving frame are uniformly bounded by the same data. The difference from transverse intrinsic curvature at zero costs $O(|y|)$ by smoothness. Therefore
$$
             \|n_y(\cdot,y)+k e\|_1=O(|y|).
$$
Integrate over the strip $|y|\le C\epsilon$ containing the second graph. Fubini and absolute continuity on transverse lines give
$$
       n(t,u(t))-n(t,0)=-k(t)u(t)e+O_{L^1}(\epsilon^2).
$$
No weak second derivative was restricted to the second graph. Also $Y(t,u(t))-Y(t,0)=u(t)e+O(\epsilon^2)$ uniformly. Since the two centers are constant on the respective arcs, their difference projected onto $e$ is a constant $d$ with
$$
                    d=(1-k(t))u(t)+O_{L^1}(\epsilon^2).
$$
Divide by $\epsilon$ and take the limit. We find $(1-k_\infty)J$ constant, necessarily nonzero by the strict gap. Substituting in the Jacobi equation gives $(k_\infty/(1-k_\infty))''+k_\infty/(1-k_\infty)=0$. In the original metric this is precisely the oscillator at the limiting radius, excluded for the chosen middle. This proves the uniform bound. In the nonantipodal case, the description of single center fibers as closed arcs follows from the [strict curvature arc decomposition](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md). Take the union of the finite sets for $h=1/m$.

The conclusion does not require the weaker positive-area hypothesis and also excludes an uncountable, zero-area family of contact arcs. It allows arbitrarily short contacts and does not assert a common bound on their total length.
