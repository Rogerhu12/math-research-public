# A nonround constant-curvature cap and the exact planar fixed-length tangent test

An equatorial patch of a constant-positive-curvature surface of revolution provides a full material disk of intrinsically round metric with an anisotropic physical shape. Its material polar center is a regular equatorial point of that surface. The two reflection meridians have different positions, tangents and normal curvature at the *same* material radius. A planar bounded-curvature path with fixed positions, tangents and arclength has a separate two-real-variable reachability test. Together these give realizable boundary data for testing the complete weak and strong meridians of the [thick Cauchy annulus](R940-two-long-periodic-common-metric-saddle-shoulders-have-reach-0944-and-a-sharp-necessary-diameter-test-for-the-closed-carrier.md).

## A full regular disk

Fix $R>0$, $a>0$, $h=a/R$, and material polar radius $0\le\theta\le\alpha<\pi/2$. For angle $u$ define the latitude and longitude on the model round sphere by
$$
\lambda=\arcsin(\sin\theta\sin u),\qquad
\psi=\operatorname{atan2}(\sin\theta\cos u,\cos\theta).
$$
Put $c(\lambda)=\sqrt{1-h^2\sin^2\lambda}$ and assume $h\sin\alpha<1$. The spatial cap is
$$
Y=\left(a\cos\lambda\sin(\psi/h),\
 H+a[\cos\lambda\cos(\psi/h)-1],\
 R\int_0^\lambda c(t)\,dt\right).
$$
The meridian arclength derivative has norm $R$, and the angular derivative has norm $R\cos\lambda$ with zero cross term. Its metric throughout the disk is exactly $R^2(d\theta^2+\sin^2\theta\,du^2)$. The Cartesian latitude-longitude chart near $(\lambda,\psi)=(0,0)$ makes the center regular. The increasing third coordinate identifies $\lambda$, and $|\psi|\le\alpha$ makes the angular immersion globally injective if $\alpha/h<\pi$. These assertions involve only the regular cap, regardless of the behavior of the spindle at distant latitudes.

The actual outward normal and principal curvatures are
$$
N=(c\sin(\psi/h),c\cos(\psi/h),h\sin\lambda),\qquad
k_{\parallel}=\frac{c}{a\cos\lambda},\qquad k_{\rm mer}=\frac{a\cos\lambda}{R^2c}.
$$
Their product is $1/R^2$. The extrema needed for thickness occur at $|\lambda|=0,\alpha$, since $k_\parallel^2=(h^2+(1-h^2)/\cos^2\lambda)/a^2$. If both curvatures are less than $1/r$, every prescribed cap point is on the boundary of an actual convex solid with inside rolling radius $r$. Indeed the rotational radius and height of its inward parallel are
$$
b(\lambda)=a\cos\lambda-r c,\qquad z(\lambda)=R\int_0^\lambda c(t)\,dt-rh\sin\lambda .
$$
Here $b>0$, $z'>0$, and $db/dz=-h\sin\lambda/c$ strictly decreases. The solid of revolution with slices $\{\rho\le b(z)\}$ and the two planar end disks is convex, being the hypograph in radial coordinates of a positive concave function. Its outer parallel at distance $r$ contains the entire specified cap on its boundary with the displayed normals. Convex support and the contained interior balls give all ordinary and opposite signed normal-ball tests within the cap itself.

At the two upper mirror endpoints let $x$ denote the horizontal radial coordinate on the corresponding axis and $y$ denote world height. The meridian tangent pointing *into* the cap has components $(\sin\beta,\cos\beta)$ in $(x,y)$. For the first axis the rim data are
$$
(x,y,\beta,\beta')=\left(a\sin(\alpha/h),\,H-a[1-\cos(\alpha/h)],\,\alpha/h-\pi/2,\,-1/a\right).
$$
For the perpendicular axis they are
$$
\left(R\int_0^\alpha c(t)\,dt,\,H-a(1-\cos\alpha),\,
\arcsin(h\sin\alpha)-\pi/2,\,-a\cos\alpha/(R^2c(\alpha))\right).
$$
The formulas use physical meridian arclength for $\beta'$. Thus one may change the polar cap's spatial end Cauchy conditions by a finite amount with $a/R$, without altering its exact round intrinsic metric for fixed $R,\alpha$.

## An exact endpoint criterion for bounded-curvature plane meridians

Let $T(\beta)=(\sin\beta,\cos\beta)$, let the endpoints have displacement $D\in\mathbb R^2$ and tangent angles $\beta_0,\beta_1$, and prescribe arclength $L$ and $|\beta'|\le1/r$. One must test the lifts $\beta_1+2\pi j$ consistent with $L/r$. Fix such a lift. Choose $l\le\min(\beta_0,\beta_1)$ and $b\ge\max(\beta_0,\beta_1)$ and one of the ordered lists $A=(\beta_0,l,b,\beta_1)$ or $(\beta_0,b,l,\beta_1)$. Define
$$
L_A=r\sum_{i=0}^2 |A_{i+1}-A_i|,\qquad
D_A=r\sum_{i=0}^2 \int_{\min(A_i,A_{i+1})}^{\max(A_i,A_{i+1})} T(\beta)\,d\beta.
$$
A unit-speed planar $C^{1,1}$ curve with those hard conditions exists if and only if, for some such choice,
$$
L_A\le L,\qquad D-D_A\in (L-L_A)\operatorname{conv}\{T(\beta):l\le\beta\le b\}.
$$
For necessity take $l,b$ to be the minimum and maximum actual tangent angle, and split time at their visits in the appropriate order. On each segment any nonnegative continuous test function $f$ satisfies $\int f(\beta(s))\,ds\ge r|\int_{\beta_{\rm start}}^{\beta_{\rm end}}f(t)\,dt|$ by the chain rule and the speed bound. The occupation measure therefore contains precisely the stated mandatory measures as a lower bound. The residual positive measure has total mass $L-L_A$ and its tangent barycenter lies in the displayed convex hull. For sufficiency visit the three required angle intervals monotonically at rate $1/r$. Spend the remaining length on straight segments at at most three visited headings representing the residual barycenter. This constructs the requested actual curve. If $0\le b-l\le2\pi$, convex-hull membership for the residual vector $v$ at mass $m$ is equivalent to
$$
|v|\le m,\qquad v\cdot T((b+l)/2)\ge m\cos((b-l)/2).
$$
For larger angle spans only the first condition is needed. The test neither requires an embedded planar arc nor supplies other-surface clearance or a common material metric for an interval of angular directions. Those further conditions must be paid on actual spatial fields, even when both mirror endpoints pass.

## The physical experiment

The source takes the two measured world endpoints, true tangents and meridian normal curvatures at $v=.80$ from the 131,072-angle reciprocal Cauchy solution. It varies the complete cap parameters and a shared arclength, and realizes each entire candidate axis as the integral of a cubic B-spline tangent angle. The endpoint angle derivatives in the spline are matched to the actual hard traces. The independent re-evaluation integrates on 1,601 meridian stations, samples the complete positive cap on 51 radial rows and 512 angles, and includes all 2,048 retained saddle rim stations with their signed normals. The unfilled angular sectors are not included in any spatial clearance value from this test. [Physical meridian and full cap source](../scripts/r940_fit_two_full_length_controlled_meridians_to_a_genuine_anisotropic_constant_curvature_polar_cap.py)


All three runs from the $v=.80$ Cauchy data left positional endpoint discrepancies of approximately $.0985$, maximum mirror curvature above $1.21$, an inner-ball diameter above $9.48$ and penetration of opposite normal balls. The three realizations do not provide a closing strip. [Independent dense spatial fields](https://github.com/Rogerhu12/math-research-public/actions/runs/47847959023/artifacts/16072916271)

A second experiment starts with the actual position, tangent and curvature along both meridians of the complete nonconvex closed reference with 498,434 vertices. It recovers the tangent angles in each physical plane and matches the measured $v=.43$ Cauchy data to the Cauchy data of a single positive cap. Each axis has two free coefficients that correct its two endpoint coordinates on an independent integration mesh. This yields three actual pairs of arcs of common length near $5.0169$, with endpoint discrepancy at most $1.3\,10^{-15}$ and cap curvature below $.844$. Each of the three corrected paths reaches curvature above $1.3857$. The 69,400-station union of both mirror meridians, the entire cap and the saved hard rim has inner-ball diameter above $9.4236$ and opposite-center clearance below $-.00154$ for $r=.944$. The earlier certified full static geometry remains available with its original cap. [Continued meridians and full off-axis cap data](https://github.com/Rogerhu12/math-research-public/actions/runs/47849841012/artifacts/16071774628) · [Arclength continuation source](../scripts/r940_continue_the_actual_equal_length_racetrack_meridians_to_a_full_anisotropic_cap_from_their_genuine_closed_reference.py)

A third construction imposes the curvature bound directly. It integrates constant-curvature turns joined by short linear-curvature ramps, matching the actual initial and final signed curvatures and allowing nonnegative straight intervals at visited headings. In each mirror plane the two endpoint coordinates and the common arclength are affine equations in the dwell lengths. The finite full-cap realization with $R=10.91717531$, $a/R=.4964671085$, $H=4.38408494$ and cap geodesic radius $1.06764433$ gives both meridian lengths $4.38230619$. The largest endpoint or length discrepancy in the independent evaluation is $4.5\,10^{-16}$. The turning segments satisfy $|\kappa|\le1/.9505$, the positive cap satisfies $|\kappa|\le.18517$, and the retained spatial fields give diameter $9.298057$ including the inward balls. The minimum sampled opposite-center clearance at $r=.944$ is $-3.17\,10^{-11}$. A second cap at $R=3.06480326$, $a/R=.68141005$ and intrinsic radius $1.18761633$ gives equal lengths $4.40444544$, cap curvature below $.49975$ and diameter $9.351211$. These constructions realize the entire pair of mirror arcs, the hard rim and the complete positive cap. The off-axis parts of a full closing annulus require their own construction and global metric equation. [Independent archived physical curves and caps](https://github.com/Rogerhu12/math-research-public/actions/runs/47851152286/artifacts/16071684726) · [Positive-dwell source](../scripts/r940_construct_two_globally_curvature_bounded_mirror_meridians_to_a_real_anisotropic_cap_by_positive_dwell_times.py)
