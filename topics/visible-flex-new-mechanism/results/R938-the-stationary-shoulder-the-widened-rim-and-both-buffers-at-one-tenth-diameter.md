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

## The original upper flange and cone violate a normal ball without any metric hypothesis

At its true right cut the R910 cone is a centered horizontal oval $\Gamma$ at $z=Z_c$. For every specified $|\gamma|\le.15$, R910 §§2–3 give $1.198<D_*<1.213$, $|\Gamma_h-D_*e_r|<.104$, and $.268<Z_c-Z_t<.297$. The last follows from the R902 turn height integral and the original exterior height smaller than $2\cdot10^{-10}$. For each $q\in\Gamma$ take $p$ at the same physical polar angle on the hard rim $r=R_b$ in the plane $z=Z_t$. Its upward unit normal is $e_z$. Their horizontal distance is smaller than $.227$. Thus
$$
 |q-p|^2<.227^2+.297^2<.140,\qquad
 2(D/10)e_z\cdot(q-p)>2(.26398)(.268)>.141 .
$$
The ordered upper-rim normal ball contains a point of the cone. This holds for all the registered amplitudes, independent of the two intervening surfaces, the sidewall, and the choice or accuracy of their metrics. A new physical input retaining those patches must change their relative placement or shape.

## The first length at the requested finite tolerance

Suppose the first connector retains both prescribed open Enneper patches in their R917 placements and has material length $l=47/40$ in a metric $ds^2+d(s)^2d\phi^2$. Only the two known open end metrics will be used for angular estimates. Let its relative spectral Gram error throughout the closed surface be at most $\eta=10^{-6}$. The hard rim and the new reach ratio give $\operatorname{reach}>.3299$. Use the smaller radius $\tau=.21$ for a necessary tangent-turn estimate. At the $\phi=\pi/2$ ends $A,B$, with forward radial tangents $T_0,T_1$, [R917 §1](R917-a-two-tangent-length-obstruction-and-a-longer-tilted-ring-connector.md) gives for $e=(0,5,12)/13$
$$
 e\cdot(B-A)>.85,\quad -.79<e\cdot T_0<-.77,\quad .32<e\cdot T_1<.34 .
$$

Apply the clamped-arclength argument of R917 §2 at its two genuine offset markers $s=-h,l+h$, $h=.02$. The shortest spatial-surface geodesic has length $a$ bounded above by the length of the registered meridian. The clamped coordinate has Lipschitz constant $k=(1-\eta)^{-1/2}$ and net increase $l+2h$. Its total excess is
$$
 0\le Q=ka-(l+2h)\le (l+2h)(\sqrt{(1+\eta)/(1-\eta)}-1)<1.3\cdot10^{-6}.
$$
Split at the first crossing of $s=0$ and last crossing of $s=l$. Each end segment has length at most $(h+Q)/k<.020002$, remains on its prescribed Enneper patch, and contains at least $h$ of unclamped arclength. The tilted ring is wider than $.03749$, preventing a shortcut past its other rim. Both endpoint neighborhoods have $1.1<d<1.25$. Along each end segment Clairaut's constant $p=d^2\phi'$ gives $|p|\le1.25\sqrt{2Q/h}$ and a forward angular tangent component $|p|/d<.013$. The forward radial sign follows from the net increase and the impossibility of $|p|/d=1$. The angular change is at most $(\sqrt{2Q(.020002)}+Q)/1.1<.0003$, using Cauchy–Schwarz off the clamped set and its length at most $Q/k$ on the clamped set. Thus each crossing is within $.000375$ of the designated point. Since $|\partial_\phi T_i|<4$ there, each actual crossing tangent is within angle $.016$ of the designated radial tangent.

Write $\theta_i=\arccos(e\cdot T_i)$. The displayed bounds give $\theta_0-\sin\theta_0>1.80$, $\theta_1-\sin\theta_1>.20$, $\theta_0<2.50$ and $\theta_1<1.26$. The corresponding two subarcs of lengths $\tau$ times the true crossing angles fit disjointly inside the middle geodesic, whose length is at least $l/k$. Its spatial curvature is at most $1/\tau$. The integration of $1-e\cdot T$ from both ends, using the $2$-Lipschitz function $\theta-\sin\theta$, requires its length to be greater than
$$
 .85-.00075+.21(2-4\cdot.016)>1.25 .
$$
Yet that length is at most $\sqrt{1+\eta}(l+2h)-2h<1.176$. The contradiction applies directly to the individual $10^{-6}$ threshold, retaining both true open end pieces and the prescribed first length. In particular, reshaping the first radius pulses alone cannot repair this branch.

Finally the original third bridge of length less than $.410$ gives a separate exact meridional test. At the right cone cut R910 §3 gives $F_s\cdot e_r<-.59$ in the material radial direction, and the hard outer plane has terminal tangent $+e_r$ at the same marker. Their angle is greater than $2$. An exact fixed-angle meridian in the radial metric is a unit-speed geodesic and can turn by at most $.410/.3299<1.25$. This final meridional argument assumes an exact isometry. The ordered two-patch ball above already covers arbitrary metric error in the original placement.
