# An exact price on genuine contact arcs at positive radius

**Proved.** Suppose a compact oriented embedded $C^{1,1}$ surface $S$ has reach at least $r>0$ and
$$
                    -1+\delta\le r^2 K<1\quad\text{a.e.},\qquad \delta>0.       \tag{1}
$$
Suppose also that each fiber of each center $C_\sigma(x)=x+\sigma rN(x)$ is contained in an open hemisphere of its supporting sphere, contains the shorter great arcs between its points, and has angular diameter at most $d<\pi$. Use the pressure identity
$$
 \sum_{\sigma=\pm1}\int\big(-N\cdot DV N+2u\cdot DV u-\sigma rN\cdot D^2V[u,u]\big)\,dF_\sigma
                   +\int DV:dT+\int V\cdot d\lambda=0,                           \tag{2}
$$
for arbitrary smooth compactly supported ambient fields, with finite nonnegative focal pressure, tangent matrix stress and ambient vector load as in the [small-radius estimate](./R940-less-than-327-millionths-of-the-stress-budget-for-small-tube-pressure.md). Actual ordered pressures can first be [spread on their spherical arcs](./R940-every-actual-double-contact-can-be-spread-as-positive-focal-pressure-on-its-entire-short-arc.md).

Every nonsingleton fiber is a closed circular arc. Its **relative interior meets no arc or endpoint of the other sign**. Let $I$ be the union of these relative interiors over both signs. For $x\in I$, write $\ell(x)$ for the angular length of its unique arc and $t(x)$ for its angle from either endpoint. Then
$$
 F(1)\le\int_I
   \left(\frac{\cos(t(x)-\ell(x)/2)}{\cos(\ell(x)/2)}-1\right)
                  d(|T|_*+r|\lambda|)(x)
 \ \le\ (\sec(d/2)-1)(\|T\|_*+r\|\lambda\|).                          \tag{3}
$$
In particular a nonzero pressure with $T=0$ and an area density for the load requires **positive area of actual contact arcs**. No area control on accumulation sites is needed. The first bound has an exact signed version in (8) below. Variation on endpoints costs nothing even when it is nonzero.

## Arc geometry at an individual site

If a fiber contains three points not on one great circle, project centrally onto a plane using its open hemisphere. The short arcs give a planar triangle and hence a relatively open spherical patch in $S$. On that patch $r^2K=1$, contradicting (1). Thus the nonsingletons are closed arcs. Their endpoints and lengths are Borel functions of the center. Indeed the subset with diameter at least $1/j$ in ambient length is compact. The diameter is upper semicontinuous, and the pair attaining it is unique up to order. To see measurability of this pair, maximize the chord separately on any closed set of unordered pairs as well. Equality to the positive diameter means precisely membership of the maximizing pair in that closed set. The restricted maximum, with a negative value for the empty fiber, is again upper semicontinuous. Order the two endpoints lexicographically if needed. Relative interiors and endpoint sets on the surface are therefore Borel.

Scale to $r=1$ temporarily. Suppose arcs of opposite signs issue from $x$ with inward unit tangents $v,w$, respectively. The ball inequalities give
$$
                   |N(y)-N(z)|\le |y-z| .                            \tag{4}
$$
Indeed opposite unit centers have distance at least two, in both orders. Square and add. Since the derivatives of $N$ at $x$ along the two arcs are $-v$ and $w$, respectively, (4) gives $v\cdot w\le0$. If either arc has $x$ in its relative interior we may reverse one tangent, so $v\cdot w=0$.

Even equality is impossible. Represent $S$ near $x$ by a graph $z=g(y)$ over its tangent plane with vertical axis $N(x)$ and $g(0)=0$, $Dg(0)=0$. Along a subsequence $\rho\downarrow0$ the functions $g(\rho y)/\rho^2$ converge in $C^1$ on bounded sets to $G$, with Hessians bounded there and converging weak star. By (4), $\nabla G$ is 1-Lipschitz. On the positive rays along $v,w$ it takes the respective values $s v,-s w$ at parameter $s$. For any two points on distinct rays these values achieve equality in the Lipschitz bound. Hence on every joining segment the gradient is given by affine interpolation, by equality in the triangle inequality. On the open quadrant it is the reflection with eigenvalues $1,-1$.

On the other hand, the graph curvature formula gives a lower bound $-1+\delta-o(1)$ for the Hessian determinants on bounded sets of the rescaled graphs. This passes distributionally to the determinant for $G$. Indeed
$$
                \det D^2 G=\partial_1(G_1G_{22})-\partial_2(G_1G_{12})
$$
holds for $C^{1,1}$ functions by smoothing, and the products have one strongly converging factor. The quadrant would give $-1$. This proves strict obtuseness at any common endpoint, and the asserted exclusion in relative interiors.

## One equation per center

Apply [the separation of the two pressure operators](./R940-a-gap-above-the-most-negative-curvature-splits-the-two-focal-pressure-operators-into-finite-measures.md). In its notation
$$
 \int (D_N f+\sigma rD^2f[u,u])\,dF_\sigma=\int f\,dm_\sigma,\qquad
               m_++m_-=-\frac{\mu_+-\mu_-}{r}+H,                     \tag{5}
$$
where $\mu_\sigma$ is the site projection, $|H|\le |T|_*/r+|\lambda|$, and $H=N\cdot\lambda$ if $T=0$. The individual operators in (5) localize to their respective centers. Both measures in each individual equation vanish over singleton centers.

Fix a sign. Disintegrate that equation against the projection of $\mu_\sigma+|m_\sigma|$ to centers, using the same projection measure for both sides. Use a countable dense set of ambient scalar tests in the $C^2$ norm on a compact neighborhood to have the equation for all tests on almost every fixed fiber. The following argument is on one such nonsingleton fiber.

Let $x(t)$ denote its arc parametrized by central angle, $0\le t\le\ell$. A test equal to half the squared distance to the plane of this circle has zero value and gradient there. Its Hessian is the projection onto the line orthogonal to the plane. The sign in (5) is fixed and the conditional pressure is nonnegative, hence $u$ lies in this plane almost surely. It is tangent to $S$ and thus $u=\pm x'(t)/r$. As $x''(t)=\sigma rN(x(t))$, the operator in (5) is $\sigma/r$ times the ordinary second angle derivative. All smooth tests in $t$ are available by using a smooth ambient angle chart near this closed arc and a cutoff. Thus, writing $P$ for the conditional position measure and $M$ for the conditional $m_\sigma$ in angle coordinates, **on the whole real line after extension by zero**,
$$
                           P''=\sigma r M .                           \tag{6}
$$
Integrating this measure twice gives a Lipschitz density $p$ for $P$ with first derivative locally of bounded variation. For instance $\sigma r\int (t-s)_+\,dM(s)$ gives such a density up to an affine function. Since $P$ is supported on the arc interval, $p(0)=p(\ell)=0$, and $p$ is nonnegative.

Write $I_\sigma$ for the corresponding union of open arcs. The other sign contributes neither $m_{-\sigma}$ nor $\mu_{-\sigma}$ there, by the exclusion and singleton conclusions. Thus $H$ restricted to $I_\sigma$ has conditional measures $H_c=M+\sigma P/r$ on the **open** intervals with the same dominating center measure. From (6)
$$
                   p''+p=\sigma r H_c\quad(0<t<\ell).                \tag{7}
$$
There can be endpoint atoms in $M$, equal to $\sigma p'(0+)/r$ and $-\sigma p'(\ell-)/r$. They were not dropped in (6). Their combined transmission between signs need not be estimated in (7).

## The exact signed formula

The solution of $-w''-w=1$ with zero endpoint data is
$$
                       w(t)=\frac{\cos(t-\ell/2)}{\cos(\ell/2)}-1 .
$$
Integration by parts in (6) using $w$ extended smoothly past the ends gives $\int p=-\sigma r\int_{(0,\ell)} w\,dH_c$. Reassemble the conditional measures. With $w(x)$ given by this same expression on each arc, the result is
$$
                       F(1)=-r\sum_\sigma\sigma\int_{I_\sigma} w(x)\,dH(x).        \tag{8}
$$
Here $0<w\le\sec(d/2)-1$, and the two open-arc sets are disjoint. This gives (3).

One can also keep the full directional pressure in this description. On almost every fiber the signless line is the arc tangent, and
$$
 p(t)=-\sigma r\int_{(0,\ell)}
       \frac{\sin(\min(t,s))\sin(\ell-\max(t,s))}{\sin\ell}\,dH_c(s).
$$
This follows from the Dirichlet Green kernel because $\ell<\pi$. In particular the pressure has no mass at endpoints. When actual ordered pressures were first spread, these statements apply to the spread measure and (3) still bounds the original total mass.
