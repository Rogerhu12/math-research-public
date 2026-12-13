# What an exact planar period requires of a two-way Goursat strip, including a zero of the separation

**Proved.** There is a local restriction at one periodic material geodesic in the [two-way crossing law](R940-an-exact-two-way-crossing-for-perpendicular-goursat-and-translation-bends.md). It applies even when the spectral functions coincide on part of the geodesic. The total signed turning carried by the moving part must cancel separately for every set of parameter values. The full net turning occurs on the stationary part. Moreover **the transverse parameter function has to be constant in a whole collar**, and each point of nonzero moving curvature lies on a straight segment crossing that collar. One can realize the period by using paired turns on the moving parts and four stationary corners. This gives a prescription for changing the planar curves themselves when trying to close a surface.

The argument uses only an annulus. It is independent of the [complex continuation test for a closed immersion](R940-a-full-sphere-of-positive-curvature-must-survive-complex-continuation-of-a-closed-isometric-bending.md). In particular it does not require the entire closed surface to have a conjugate net.

## Annular hypotheses

Use a fixed regular metric in smooth coordinates $(u,v)$ with $u$ periodic and $|v|<h$. Take a common-metric family with second forms
$$
       h_t=fL\,du^2+f^{-1}N\,dv^2,\qquad
              f=\sqrt{\frac{1+t b(v)}{1+t a(u)}}.                       \tag{1}
$$
Use smooth data for definiteness. All parameters $t$ in an open interval containing zero are admitted, with positive square root arguments. Equality $a=b$ is allowed anywhere and no sign of $D=b-a$ is imposed. The coefficients $L,N$ need not be nonzero. Assume $v=0$ is an intrinsic geodesic and its planar turning number is nonzero, for example a simple embedded loop. A closed coordinate geodesic is automatically planar in this setting. Indeed its normal in the tangent plane is parallel along it intrinsically, with zero normal derivative component as well since $h_{uv}=0$. The resulting constant vector is perpendicular to the entire curve. Use a consistent orientation for signed turning.

Write $p=\sqrt{g_{11}(u,0)}$ and $\kappa=L(u,0)/p^2$. Choose the orientation so the turning at zero is $2\pi m=\int\kappa p\,du$. Denote $b(0)=b_0$. The first conclusion, as an identity of finite signed measures on the real line, is
$$
                 a_*(\kappa p\,du)=2\pi m\,\delta_{b_0}.               \tag{2}
$$
In fact the speed remains $p$, the signed curvature is $f\kappa$, and the continuous integral of its turning is an integer multiple of $2\pi$, hence stays constant. Divide by $\sqrt{1+t b_0}$. Each coefficient of the series of $(1+t a)^{-1/2}$ then gives the corresponding polynomial moment in (2). The series can be integrated for sufficiently small $t$ by boundedness on the loop. Polynomial approximation on a common compact interval containing the range and $b_0$ proves (2).

In particular the full net turning must occur where $a=b_0$. If $\kappa$ has one weak sign, then $a=b_0$ at every point of nonzero $\kappa$, since any contrary point has a neighborhood giving nonzero mass away from $b_0$. The entire curvature function is fixed and the marked curve moves only by ambient isometries. This rules out the [moving central rounded rectangle](R940-a-closed-thick-sphere-carrying-three-full-moving-ovals-and-more-than-sixty-seven-units-of-common-metric.md) as one period of (1), even allowing arbitrary transverse data and changing the geometry off that period.

## Propagation through points with coincident parameters

The Codazzi equations at zero are
$$
 N_u=\Gamma^2_{12}N-\Gamma^1_{22}L,\qquad
 L_v=\Gamma^1_{12}L-\Gamma^2_{11}N .
$$
Writing them at one nonzero $t$, using (1) and subtracting gives the identities
$$
                 -a' N=2D\Gamma^1_{22}L,\qquad
                  b' L=2D\Gamma^2_{11}N.                               \tag{3}
$$
These require no division by $D$. In the open region $D\ne0$ they give
$$
 \partial_u(N\sqrt{|D|})=\Gamma^2_{12}N\sqrt{|D|},\qquad
 \partial_v(L\sqrt{|D|})=\Gamma^1_{12}L\sqrt{|D|}.                       \tag{4}
$$
On a fixed coordinate line a component of $D\ne0$ approaching a zero of $D$ must have the corresponding weighted coefficient identically zero. Its limit there is zero by boundedness, and the scalar linear equation has a finite nonzero transport factor over each compact interval. Thus if a coordinate line meets $D=0$ at all, the corresponding product in (4) vanishes on that entire line, including at all its other zero contacts. This argument includes infinitely many components.

By (2) there is some $u_*$ with $a(u_*)=b_0$ and $L(u_*,0)\ne0$. Apply the second propagation statement on this vertical line. By continuity $L(u_*,v)\ne0$ on an interval $|v|<h_1$, so
$$
                      b(v)=b_0 \quad (|v|<h_1).
$$
For each $v$ in this interval, the horizontal line through $u_*$ now gives $N\sqrt{|D|}=0$ everywhere. Thus $N=0$ on the open part where $a(u)\ne b_0$. At each such $u$ with $L(u,0)\ne0$, the second Codazzi equation implies $L(u,v)\ne0$ throughout the collar. Equation (3) gives $\Gamma^1_{22}=0$ there. Hence the $v$ curve has both zero normal curvature and zero geodesic curvature. Its image at every pose is a straight segment. In particular all moving turns have to admit a positive width of straight rulings, uniformly over the period. Only the stationary pieces may have genuine transverse bending within this collar.

## A way to satisfy the period

A pair of opposite turns of equal length with respective signed curvature profiles $\lambda k(s)$ and $-\lambda k(\ell-s)$, separated by a straight segment, carries zero net turning, while its endpoint displacement can change substantially. Let four such sides alternate the initial sign and be separated by fixed quarter turns. Use central symmetry so the second pair of sides are the negatives of the first pair with the same angular rates. The tangent and position both close exactly. Extruding the planar loop perpendicular to its plane gives the straight ruling collar. On this collar one may take $b=1$, $a=0$ on the moving turns, $a=1$ on the stationary turns and use $1+t=(\lambda/\lambda_0)^2$ with a positive reference scale $\lambda_0$. To make $a$ smooth include a straight interval of any fixed positive length between the two types and interpolate there. The second entry is zero throughout the collar. At a stationary corner one can continue by fixed transverse bending within the region $a=b=1$. This realizes the local period conditions. A genuine closed solution still requires the rest of the surface with a common metric and global tube.
