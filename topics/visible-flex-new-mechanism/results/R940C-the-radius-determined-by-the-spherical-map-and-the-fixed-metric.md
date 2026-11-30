# The squared radius determined by a spherical direction map and a fixed material metric

Let $(M,g)$ be a compact smooth surface, possibly with boundary. Fix a center $c$ in space. On an open chart prescribe a $C^2$ map $P$ into the unit sphere with positive pullback metric $k=P^*g_{S^2}$. We seek $Y=c+RP$ with $R>0$. Both $P$ and $R$ refer to original material labels. On a fixed open grip their values and derivatives are those of the actual prescribed map. A change of $P$ can change the physical shape even when the material labels stay fixed. The fixed-$g$ squared-distance reconstruction in the preceding R940C result takes the radius as input. Here we determine its only possible value when the direction map is given.

## Exact elimination and regularity

Write $h=Y^*g_{\rm Eucl}$. Orthogonality of $P$ to both its derivatives gives

$$h=dR\otimes dR+R^2k.$$

In a $k$-orthonormal tangent frame, the two eigenvalues of $h$ are $R^2$ and $R^2+|dR|_k^2$. Define $\lambda$ as the smaller generalized eigenvalue of $(g,k)$. Thus the exact equation $h=g$ forces

$$ R=\sqrt\lambda,\qquad d\lambda\otimes d\lambda=4\lambda(g-\lambda k). \tag{1}$$

Conversely if $\sqrt\lambda$ has the requisite regularity, (1) gives the complete physical first form at every point. For a $C^2$ embedding one needs $R,P$ of class $C^2$ with shared two-jets on every seam. At a repeated eigenvalue both forms are proportional and the exact solution has $dR=0$. A collision of eigenvalues alone gives no regularity of $\sqrt\lambda$. Where the eigenvalue is simple it is $C^1$ for $C^2$ data. In a fixed material frame choose a $k$-unit generalized eigenvector $e$. The derivative in any direction $v$ is

$$d\lambda(v)=(\partial_v g-\lambda\,\partial_v k)(e,e).$$

One obtains this by differentiating $ge=\lambda ke$ and multiplying by $e^T$; the two terms involving the derivative of $e$ cancel. Consequently (1) uses at most the second material derivatives of $P$ and the first of $g$ on that region. For a global diffeomorphism $P$ of a material sphere onto $S^2$, a positive $C^2$ radius gives an embedded radial graph. A radial metric dependence or a sign of curvature is unnecessary. The original full-time, fixed-grip, reach and displacement conditions must still be verified on the resulting family.

In a $g$-orthonormal frame let the eigenvalues of $k$ be $0<a\le b$ and the corresponding orthonormal tangent covectors be $e_a,e_b$. Then $\lambda=1/b$. If $a<b$, (1) is equivalently the pair of first-derivative conditions

$$d(\lambda/2)\cdot e_b=0,\qquad [d(\lambda/2)\cdot e_a]^2=\lambda(1-\lambda a).$$

The sign in the second condition can vary only across the zero set of its continuous right-hand square root, after fixing the local orientation of the eigenline. No division by this square root is needed in (1).

## A necessary condition with a uniform relative error

Suppose $(1-\eta)g\le h\le(1+\eta)g$ on the whole patch for $0\le\eta<1$. Monotonicity of the minimum generalized eigenvalue in the numerator forces

$$(1-\eta)\lambda\le R^2\le(1+\eta)\lambda. \tag{2}$$

This pointwise conclusion holds at multiple eigenvalues as well. There is no implication for the derivative of the difference between $R$ and $\sqrt\lambda$. There is instead an integral test that uses only the sound bound (2). For a piecewise $C^1$ material path from $A$ to $B$, its actual radial variation obeys

$$|R(B)-R(A)|\le\int_A^B\sqrt{(1+\eta)g(\dot x,\dot x)-(1-\eta)\lambda k(\dot x,\dot x)}\,dt. \tag{3}$$

Indeed the square of $dR(\dot x)$ equals $h(\dot x,\dot x)-R^2k(\dot x,\dot x)$, which is bounded by this integrand squared. At each endpoint use the radius interval from (2), intersected with the prescribed hard radius when available. The distance between those two intervals must be no larger than (3). If either intersection is empty, that endpoint already excludes this $P,c,\eta$. A strict separated comparison excludes the given $P$ even if $R$ can be changed arbitrarily. A different angular direction map requires a fresh comparison. For $\eta=0$ the bound becomes zero along the $b$-eigenline; the exact radius is constant on its integral curves.

## Actual fitting in the smooth physical family

At a nonzero gap (1) also gives a radius value and two signed first-derivative targets for a smooth fit of the scalar $w=R^2/2$. At a repeated eigenvalue use the common value and the zero gradient. Near a small gap it is safer to use the undifferentiated tensor
$dw\otimes dw-2w(g-2wk)$ and to keep both orientations. At simple points a change of angular shape has $\delta\lambda=-\lambda\delta k(e,e)$ at fixed $g$. Correlated changes in $w$ and $P$ therefore have deterministic value and derivative residuals. A clamped periodic spatial fit may use these rows along with the original three physical metric components.

An actual finite trial uses a fitted $C^2$ scalar $f$ and a separate $C^2$ space vector $V$. With $x=X-c$ its position is
$$Y=c+\sqrt{|x|^2+2f}\,(x+V)/|x+V|.$$
Value positivity and a nonvanishing spherical direction are required on the domain of the evaluated trial. True first and second derivatives follow by differentiating this formula. Neither changing the metric to a fitted one nor substituting the first derivative of an eigenvalue for a second physical derivative is part of this construction. A zero value in (1) at finitely many labels is a property of those labels. A finite positive curvature, ball or displacement margin has its own sampling scope.
