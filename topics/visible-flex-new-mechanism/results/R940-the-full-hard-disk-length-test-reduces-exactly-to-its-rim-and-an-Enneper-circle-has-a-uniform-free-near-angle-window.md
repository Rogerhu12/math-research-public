# The full hard-disk length test reduces exactly to its rim

Let $M$ be a compact Riemannian surface, and let $D$ be a compact hard subdomain with smooth boundary $\Gamma$. Write $C=\overline{M\setminus D}$ for the closing region. For a $C^1$ map $F:D\to\mathbb R^3$, set $k=\sup_D\|dF\|_{\mathrm{op}}$. Distances $d_M,d_D,d_C$ are the respective intrinsic length distances, measured with the same initial metric. Distinct components of $C$ have distance $+\infty$. Then the exact global stretching factor on the hard set is
$$
\sup_{p\ne q\in D}\frac{|F(p)-F(q)|}{d_M(p,q)}
=\max\left(k,\sup_{a\ne b\in\Gamma}\frac{|F(a)-F(b)|}{d_C(a,b)}\right)
=\max\left(k,\sup_{a\ne b\in\Gamma}\frac{|F(a)-F(b)|}{d_M(a,b)}\right).
$$
A supremum over an arbitrary set of times may be taken on both sides. For an isometric hard patch, $k=1$ at every time. Thus a certificate on the entire closing cap can resolve this necessary two-point test for all pairs of hard material labels by checking boundary pairs alone. It does not provide an isometric motion of the closing cap.

### Proof

Let $K$ be the first maximum on the right. Join $p,q\in D$ by any arclength-parametrized rectifiable curve $\gamma:[0,L]\to M$. The set of times when $\gamma$ is outside $D$ is a countable disjoint union of open intervals. For each interval $(a,b)$, both end points of the material path lie on $\Gamma$. The curve on $[a,b]$ is in $C$, so the chord joining $F(\gamma(a))$ to $F(\gamma(b))$ has length at most $K(b-a)$.

Use $F\circ\gamma$ at times in the hard set, and interpolate these endpoint values affinely on each complementary interval. This defines a Lipschitz path. Indeed $F$ admits a $C^1$ extension through the smooth boundary, followed by a cutoff on $M$. Its composition with $\gamma$ is Lipschitz, and linear interpolation over arbitrary disjoint gaps preserves a Lipschitz bound. Almost everywhere on the closed hard-time set, the interpolation and the extended path have the same derivative, since their difference vanishes there. On those times the derivative norm is bounded by $k$. On the open gaps the derivative norm is bounded by $K$. Integration gives $|F(p)-F(q)|\le KL$. Infimizing over curves proves the upper bound.

Restriction to $\Gamma$, together with $d_M\le d_C$, gives the boundary lower bounds. Local difference quotients at interior points of $D$ recover $k$, including a boundary supremum by continuity. This also proves the second equality, since the fraction on $\Gamma$ with denominator $d_M$ lies between the first boundary fraction and the left side.

If all induced metrics are within relative spectral error $\epsilon$ of one fixed metric, the admissible stretching factor between times is at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$. The same reduction applies to this finite tolerance. It uses distances on one specified initial surface and requires no comparison of Levi-Civita connections between different times.

### A whole near-diagonal window for the Enneper hard disk

On the complete abstract Enneper parameter plane the metric is $(1+p^2)^2|dz|^2$. This simply connected complete surface has negative Gaussian curvature. Its intrinsic distance from the pole is $p+p^3/3$, so the hard set $p\le q$ is a geodesically convex ball by Cartan–Hadamard. Its boundary has arclength element $P(q)\,du$ with $P(q)=q(1+q^2)$.

Suppose an initial smooth closed embedded completion has reach at least $r$. Its injectivity radius is at least $\pi r$. Indeed its sectional curvature is at most $1/r^2$, which puts the first conjugate radius at least $\pi r$. The remaining alternative in the global injectivity-radius estimate is a closed geodesic. Viewed in space, its curvature is at most $1/r$ and its total curvature is at least $2\pi$, so its length is at least $2\pi r$. [Detailed injectivity-radius argument](R940-a-shortening-separating-collar-cannot-be-closed-between-two-distant-hard-pieces-under-the-required-normal-radius.md)

For rim endpoints $a,b$ the hard disk contains an ambient-surface geodesic of length at most $P(q)|\Delta u|$, where $|\Delta u|\le\pi$ is their smaller angular separation. If $P(q)|\Delta u|<\pi r$, this geodesic is globally minimizing in the whole initial completion. Consequently $d_M(a,b)=d_D(a,b)$ and every subsequent hard isometric image satisfies the required chord inequality for this pair. The same argument applies to any hard subdomain in which a connecting geodesic of length below $\pi r$ is known.

For $q=1.075$ and $r\ge.428$ one may omit all separations up to $.58$ radians. For $q=1.10$ and $r\ge.442$ one may omit all separations up to $.57$ radians. These are conditional statements about a completion carrying the indicated reach and the exact initial hard metric. The independent finite cap meshes and material data are available in the [complete broad-cap comparison](R940-broadening-the-physical-Enneper-cap-removes-the-detected-oblique-material-shortcuts-over-a-macroscopic-motion.md).
