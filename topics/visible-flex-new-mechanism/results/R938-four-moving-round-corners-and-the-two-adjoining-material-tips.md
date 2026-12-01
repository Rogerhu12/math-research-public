# Four mobile round corners control both material tips on the strong reference

The [strong rounded strip](../scripts/r938_the_rounded_material_strip_and_its_whole_cartesian_reference.py) has $L=.78,W=.02,R=.105,\sigma=2^{-30}$. In the straight tails of its analytic initial bend the material coordinates $(u,y,h)$ are related to physical space by rigid maps. Consider an exact isometric $C^2$ path from that initial sphere with reach at least $.1D_0$. Its initial labelled diameter exceeds $.988$, so $\tau=.0988$ is available at every phase. At either axial end and on either side of the $y$-strip there is an anchored rigid pose. The four poses may vary independently in time. Each controls its entire spherical material corner to position error below $.009$ and unit tangent discrepancy below $.103$. In that same pose the axial tip, beyond the spherical patch across the narrow straight strip, has position error below $.0021$. Both adjacent poses must therefore predict each tip to within $.0042$ of each other.

Write $p_\sigma(x)$ for the actual squared hinge. For $x\ge\sigma$ it equals $(x-\sigma/2)^2+\sigma^2/28$. On the corner $s_xu\ge L/2+\sigma,\ s_yy\ge W+\sigma$, where $s_x,s_y\in\{-1,1\}$, the level
$$
 h^2+p_\sigma(|u|-L/2)+p_\sigma(|y|-W)=R^2
$$
is on the sphere about $(s_x(L/2+\sigma/2),s_y(W+\sigma/2),0)$ of radius $r=\sqrt{R^2-\sigma^2/14}$. Choose the material root
$$
 y_*=s_y(W+3\sigma),\qquad h_*=0,\qquad
 u_*=s_x\left(L/2+\sigma/2+\sqrt{r^2-(5\sigma/2)^2}\right).
$$
The root direction and every direction in this corner have positive dot product: their signed axial and transverse coordinates relative to the center are positive, and the root has zero third coordinate. The shorter great circle from the root has length at most $\pi r/2$ and remains in the spherical portion. Indeed its sine interpolation is a combination with positive coefficients summing to at least one, so each of the two signed coordinates remains above its defining threshold.

At the root choose the rigid pose that agrees with the position, the two labelled unit tangents and the correspondingly oriented normal. On a round patch the positive principal curvatures of an exact realization retain their sign throughout the path. Their product is $1/r^2$ and each is at most $1/\tau$. The [relative material frame estimate](R938-positive-curvature-cap-control-from-the-normal-tube-and-the-relative-material-frame.md) thus gives a rotation derivative of norm at most $e=1/\tau-1/r$. Here $r>\tau$ and the other spectral endpoint $1/r-\tau/r^2$ is smaller. Integration first for the labelled tangent frame and then for position gives respectively
$$
 { \pi\over2}{r-\tau\over\tau}<.103,\qquad
 {\pi^2\over8}{r(r-\tau)\over\tau}<.009 .
$$
Both inequalities follow using $r\le .105,\tau=.0988,\pi<22/7$. These are simultaneous estimates on all material points of this particular corner.

## Passing through the zero-curvature strip

For the cap at sign $s_x$ take the meridian from that root to the measured material tip at $y=h=0$. Use the coordinate $z=s_y y\in[0,W+3\sigma]$. Its position, in the same initial tail frame, is
$$
 (s_x(L/2+\sigma/2+f(z)),s_y z,0),\qquad
 f(z)=\sqrt{R^2-\sigma^2/28-p_\sigma(z-W)}.
$$
It lies entirely on the quadratic axial branch. It is a genuine material geodesic even across the two transverse hinge boundaries. In a neighborhood of this curve rotate $(f,0)$ to $(f\cos\alpha,f\sin\alpha)$ in the axial and vertical plane, retaining $z$. The induced metric is $(1+f'^2)dz^2+f^2d\alpha^2$ there; $\alpha=0$ has zero transverse Christoffel acceleration after arclength reparametrization. In the cylindrical part $f$ is constant. On the other part $p_\sigma$ is nonnegative, increasing and convex, which makes $f$ concave. At the root
$$
 f>.10,\qquad |f'|={5\sigma\over 2 f}<25\sigma .
$$
The full reference tangent therefore turns monotonically through at most $25\sigma$ radians. Its arclength is at most $(W+3\sigma)\sqrt{1+(25\sigma)^2}<.02000001$. The image of the same geodesic at each phase has spatial curvature at most $1/\tau$. Match its initial unit tangent at the root using the same rigid pose as before. For arclength $l$, integrating its acceleration and that of the initial curve yields the tip position error bound
$$
 {l^2\over 2\tau}+25l\sigma<.0021.
$$
For instance $(.02000001)^2/(2\cdot.0988)<.00203$, and the second term is less than $.000001$. This argument uses the true meridian across the strip where the surface Gaussian curvature can vanish.

All constants concern the analytic strong reference and exact isometries. They impose no stationary cap. They give no upper bound for the amplitudes of independent rigid motion of the four corner poses. A finite Cartesian field can measure its own root using the proper polar factor of the map on source tangents and unit normal. The actual phase-dependent residuals at the corners and tips can then be differentiated using only the two spatial jets. In particular, for $A=QS$ the rotation derivative satisfies $S\Omega+\Omega S=Q^T\dot A-\dot A^TQ$ and $\dot Q=Q\Omega$. Measurements on the finite material grid alone do not give the continuum bounds for a field with a nonzero Gram and connection defect.
