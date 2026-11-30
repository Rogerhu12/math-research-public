# The widened rim, its stationary shoulder, and both buffered bridges at reach $D/10$

Write $D$ for the whole phase-zero Euclidean diameter, and $d(s)$ for the circumferential radius in a connector. The revised requirement is $\operatorname{reach}(F_t(M))\ge D/10$ at every phase. Phase zero suffices below.

## The actual stationary shape

R910 §2 fixes the horizontal circle of radius $R_b=\operatorname{fl}(1.02)+3/10>1.3199$ on the upper plane. Its antipodal points give $D\ge 2R_b$. R910 adds $3/10$ to the radius of the R906 stationary meridian while keeping its tangent and normal. In the R906 shoulder let $\theta$ be tangent angle, $\sigma$ meridional arclength, and $n=\sin\theta\,e_r+\cos\theta\,e_z$. The true meridian has
$$
 X_\sigma=\cos\theta\, e_r-\sin\theta\,e_z,\qquad
 X_{\sigma\sigma}=-n/L,\qquad
 L=\frac18+\frac{c}{\sqrt{\sin\theta}}+
 \frac{35(61/64)}{32(1/16)}[1-256\cos^2\theta]_+^3 ,
 \quad c=\operatorname{fl}(.003).
$$
At $\theta=\pi/6$ the band term vanishes. Let $p$ be any point on that circle. The two open normal balls with radius $\rho<\operatorname{reach}$ imply $2\rho|n_p\cdot(q-p)|\le |q-p|^2$ for all $q$. Take $q$ on the unit-speed meridian, divide by the square of the arclength separation and take the limit. Then $\rho/L\le1$. Letting $\rho$ increase to the reach gives
$$
 \operatorname{reach}\le\tfrac18+\sqrt2\,c<.130,\qquad D/10>.26398 .
$$
This excludes the old stationary geometry for every completion, at any metric tolerance. The historical solver used an absolute normal-ball radius of $0.12$ and a separate diameter comparison under the old $0.03D$ requirement.

The constants and six physical traces are given in the [R851 constants](../scripts/r851_marked_closed_shell.py), [R893 meridian](../scripts/r893_stationary_full_marked_surface.py), [R906 deformation and curvature](../scripts/r906_equatorial_stationary_shell_and_all_hard_jets.py), and [R910 widened rim](../scripts/r910_entire_wider_stationary_shell_and_hard_jets.py).

## A diameter bound valid after replacement of the sidewall

Let $\Sigma$ be any closed embedded $C^2$ surface of reach at least $\rho>0$. For distinct $p,q$ put $\ell=|p-q|$, $u=(p-q)/\ell$ and choose unit normals $n_p,n_q$. Then
$$
 \operatorname{diam}(\Sigma)\ge\ell+\rho(2-|u\cdot n_p|-|u\cdot n_q|).
$$
At $p$ choose the unit tangent along the tangent-plane projection of $u$. Its angle from $u$ is $\alpha=\arcsin|u\cdot n_p|$. When the projection vanishes take a zero-length path. Otherwise continue a unit-speed geodesic with this initial tangent to $s=\rho(\pi/2-\alpha)$. For a $C^2$ immersion the geodesic equation has continuous coefficients, speed is conserved, and compactness of the unit tangent bundle permits continuation. Uniqueness is unnecessary. The normal-ball inequality gives $|\kappa_i|\le1/\rho$ in both principal directions. Hence the spatial velocity turns at rate at most $1/\rho$. Its projection along $u$ is at least $\cos(\alpha+s/\rho)$ up to the stated length. Integration gives outward gain at least $\rho(1-|u\cdot n_p|)$. Start at $q$ with outward direction associated to $-u$ and add its gain. The distance of the two reached points bounds their projected separation.

At opposite R910 rim points, $u$ is tangent to both planes. Hence $D\ge2R_b+2\rho$ for any completion retaining those jets. At $\rho=D/10$ this gives
$$
 D\ge5R_b/2,\qquad \rho\ge R_b/4>.3299,\qquad \rho^{-2}<9.2 .
$$
On an exact isometric $C^2$ completion the Gauss equation implies $|K|\le\rho^{-2}$ at every smooth material point.

## An intrinsic violation on each original buffered bridge

The [two-buffer metric, §§2–3](R938-two-curvature-buffers-and-the-fixed-material-on-all-three-shoulders.md) gives $g=ds^2+d(s)^2d\phi^2$ and $K=-d''/d$. Each unit-mass pulse has density $30v^2(1-v)^2/w$ on an interval of width $w$, with maximum $15/(8w)$ at its center. The material uses $d''=\beta-Af_-+Bf_+$. We use its published rational bounds for each different pair of masses and the actual [R917 ring jets](../scripts/r917_tilted_annulus_and_exact_three_connector_material.py).

On the second bridge $l=13/20$, $d(0)<1.220$, $d'(0)<1.01$, $0<\beta\le1/4$, $A>2.18$. At the negative pulse center $c=9l/16<.37$ its width is $w=3l/8=39/160$ and the positive pulse has not begun. Thus
$$
 d(c)<1.220+1.01(.37)+(.37)^2/8<1.62,\qquad
 -d''(c)>2.18\,15/(8w)-1/4>16.5 .
$$
Consequently $K(c)>10$.

On the first bridge $l=47/40$, $c=25l/32$ is the center of the positive pulse of width $w=5l/16$. Here $d(l)<1.20$, $d'(l)>1$, and $2.4<B<3.5$. From $c$ to $l$ the base acceleration satisfies $0<\beta\le1/4$, including the actual right tilted Enneper collar, and the negative pulse is over. The right-half first moment about the pulse center equals
$$
 \int_c^{c+w/2}(t-c)f_+(t)\,dt
 =w\int_0^{1/2}30z(1/4-z^2)^2\,dz=5w/64 .
$$
Since $.25<l-c<.26$ and $3.5(5w/64)<.102$, backward integration gives
$$
 d(c)\le d(l)-(l-c)d'(l)+(l-c)^2/8+5Bw/64<1.07 .
$$
At this pulse center the base acceleration is exactly $1/4$, since it lies in the constant central segment. Hence $d''(c)>.25+2.4(6/l)>12.4$. Thus $|K(c)|>11$. Both test circles are in smooth open portions. These strict intrinsic inequalities exclude an exact isometry even after replacement of all the stationary side and all unfixed spatial controls. They give no stated $10^{-6}$ bound for an individual approximate metric. The exact-angular first-bridge theorem continues to give its proven angular coefficient on the original open bridge.

The [radial source](../scripts/r938_two_curvature_buffers_and_the_fixed_three_shoulder_metric.py) gives the acceleration, moments and pulse placement in the pulse function and the constructor and jet method of Bridge.
