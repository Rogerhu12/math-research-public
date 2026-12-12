# R2302. One exposed level per positive component even with saddle holes

**Theorem.** Fix a closed $C^2$ immersion $P$. Consider the cone of the physical first variations and nonnegative local saddle covector squares in R2258. The following is a sufficient condition for its uniform density in **all** continuous symmetric two-tensors. It permits holes of negative curvature inside the positive region, several positive components, and caps with no single planar projection.

* Assume the parabolic set is covered by countably many regular $C^1$ arcs and a length-null set, with $B(\tau,\tau)\ne0$ at length-almost every parabolic point of the arcs for their tangent $\tau$ and the second form $B$.
* Separate the material surface if desired by open complete saddle height bands as in R2357. In each resulting compact piece assume finitely many connected components of $K>0$ and continuation of zero equilibrium stress through each component. The piecewise analytic interior and regular seam condition from R2286 suffices.
* In a piece order the positive components $D_1,\ldots,D_m$. For each $j$ choose a constant ambient vector $e$ and a point $p\in\overline{D_j}$ maximizing $h=e\cdot P$ over $\bigcup_{i\ge j}\overline{D_i}$. Require that $P$ be analytic near $p$, $dh(p)\ne0$, and $B(\tau,\tau)\ne0$ on the nonzero tangent to the level of $h$ there. Neither uniqueness of the maximum nor strict convexity of a projected region is needed. Different steps may use different $e$.

For a physically $C^2$ continuous movie with uniformly spatially Lipschitz second derivatives satisfying the test at every time, every continuous target $H_t$ vanishing at zero can be achieved as a metric increment $\epsilon H_t+o(\epsilon)$ uniformly by genuine $C^2$ movies with the initial position fixed and $o(1)$ spatial $C^2$ cost. The ordering and exposing directions need no time continuity.

### Stress confinement

Let $\sigma$ be nonpositive on the cone. It annihilates both signs of every physical variation, in particular $B:\sigma=0$. By the R2357 matrix test it is negative semidefinite on the open saddle set. It has zero restriction to the parabolic set. For clarity, on a regular arc flatten the arc and use tests vanishing on it with prescribed transverse derivative, supported in shrinking tubular neighborhoods with uniformly bounded gradient. The transverse column vanishes on the arc by immersion. Only the tangent square remains. Contraction with $B$ kills this except on a length-null set. The two ambient equilibrium fluxes in material coordinates are distributional rotated gradients of locally integrable potentials, so neither charges a set of zero length by the two coordinate-cylinder tests of R2258.

The two height tests of R2357 kill the stress on the open separating bands. Restrictions to the separated pieces are themselves equilibrium stresses by cutoffs across the bands. Equivalently choose cuts strictly inside the open bands at regular levels before restricting, leaving an open zero collar on both sides of each cut.

Suppose the first $j-1$ components have been cleared. Put $a=h(p)$ using the next direction. In the piece on $h>a$, the stress is now negative semidefinite as a measure. Test with $V=\chi(h)e$ for a smooth function with derivative zero below $a$ and strictly positive above. This shows $\sigma(dh,dh)=0$ on that open set, and hence $\sigma(dh,\cdot)=0$ there. Testing by $\psi(h)P$ for $\psi$ zero below $a$ and positive above shows its trace measure vanishes there. Thus the entire stress in the piece is supported on $h\le a$. This is the crucial restriction on the **stress**, even though points of the actual surface can extend far past the exposing level.

### Analytic uniqueness at the exposed level, including singular measures

Use local analytic coordinates $(x,y)$ at the exposed point with $x=h-a$. The analytic coefficient $B_{yy}$ is nonzero. Express $\sigma^{yy}$ in terms of the two measures $u=(\sigma^{xx},\sigma^{xy})$ using the normal equation. In coordinate densities the tangential equations are
$$
 \partial_i\sigma^{ik}+\Gamma^k_{ij}\sigma^{ij}=0 .
$$
They follow by prescribing the covector $dP^T V$ in the tangential tests. Consequently the system is
$$
 \partial_x u+\partial_y(Au)+Cu=0
$$
with analytic matrix coefficients, and $u=0$ on $x>0$.

Here is a direct local uniqueness argument. Change to $s=x-y^2$ and $y$. The normal coefficient $I-2yA$ remains invertible near zero. For the formal adjoint and either constant coordinate vector $b$ solve with right side $b\exp(\xi s+\nu y)$ and zero data at $s=-d$, for small positive $d$. The analytic Cauchy theorem with parameters gives solutions on a fixed small box for $d,\xi,\nu$ sufficiently close to zero. Indeed translate $s$ by $d$, include the three parameters as additional tangential variables, and use the invertible normal coefficient. Choose a smaller box and fix $d>0$ so that the entire cap $s\ge-d$, $s+y^2\le0$ fits strictly inside it.

Multiply the solution by a cutoff equal to one on this cap and supported in the box. Also cut from zero to one on $-d<s<-d+\delta$ with derivative bounded by $C/\delta$. Since the Cauchy data vanish, the derivative term against the measure is bounded by a constant times its mass on that open strip, tending to zero. The strip omits any mass on its bottom edge. The fixed cutoff derivatives are off the support in $s>-d$. The adjoint identity now states that the restriction of each component of the pushed-forward measure to $s>-d$ has vanishing Laplace transform for $(\xi,\nu)$ in an open neighborhood of zero. More precisely this is the restriction in the box, a compactly supported finite measure after extension by zero. All polynomial moments vanish, so this restriction is zero. The measure has vanished near the exposed point.

Thus an open part of $D_j$ is cleared. Continuation clears its entire connected interior. Repeat through the ordered list on each piece. The remaining measure is negative semidefinite on the whole surface. Testing with $P$ shows it is zero. Hahn–Banach proves the asserted density. The time partition and physical-wave theorem of R2258 give the movie statement.

### What the actual strip buys

For R2151, R2319 supplies complete separating strips at both signs of physical height. The test can therefore be made independently on the two outer regions and near the waist. For instance, a lower supporting height of the closure of a positive cap component may clear its entire interior even if the region contains saddle holes. A single exposed regular level suffices for that component. It is unnecessary to prove a convex planar projection of its nonnegative set. The actual component, seam and parabolic tests still have to be supplied. No quantitative uniform right inverse or iteration rate follows from the theorem.
