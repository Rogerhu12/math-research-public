# The straight wings of the smoothed crown constrain the same spherical roof velocity

Use the cropped rolling sphere at $\lambda_*=261125/262144$, with skeleton sphere center $C_0=(0,0,3.1212)$, radius $S=3.991$, roll radius $r=.998$, and the actual radial convolution of range $\epsilon=10^{-9}$ and kernel proportional to $(1-|h|^2/\epsilon^2)_+^6$. The following conclusions concern time derivatives at this specific initial surface. A $C^2$ infinitesimal isometry on it suffices. The moving material hard strip extends to $|y|\le .30$. The upper walls above that strip are free in the full completion problem. The source for the true physical charts is [the restored world-space evaluator](../scripts/r940_evaluate_the_relative_signed_distance_smoothing_of_the_complete_initial_rolling_sphere_in_orthonormal_physical_tangent_charts.py). The unit-speed fixed-material longitude is given by [the directed longitude evaluator](../scripts/r940_verify_the_saved_short_path_across_the_actual_new_crown_with_directed_world_points_and_an_inner_roof_winding_number.py).

## The exact contact exponent

On the interior of an original straight segment take $T=\Gamma'$, $U=T\times e_y$, $n=-U$. Use $x$ along $n$ from the skeleton plane of $Q=\Gamma+rU$, and polar coordinates $(\rho,\theta)$ in that plane about the foot of $C_0$. Write $b^2=S^2-((Q-C_0)\cdot U)^2$. At the initial plane-to-roll seam the skeleton sphere intersects the plane in $\rho=b$. In a neighborhood of each interior seam point, before smoothing, the signed distance equals
$$
 x-r+\frac{(\rho-b)_+^2}{\sqrt{x^2+(\rho-b)_+^2}+x}.
$$
Indeed the closest skeleton point lies on the plane on one side and on its circular edge on the other. The normal fan toward the ball has strictly positive angle. This includes a whole one-sided neighborhood in every interior angular subsector away from the ends of the physical straight segment. All such seams have $y>.42$ and use full convolution. The straight plane below remains exactly planar through the cutoff wherever the convolution ball sees only this plane.

Put $a=b-\epsilon$. The plane persists up to $\rho=a$. For $\rho=a+\delta$ take $t=\rho'-b$ at a convolution integration point beyond the skeleton circle. Then $0<t<\delta$. With $u$ the difference in the axial coordinates, change angular difference to $z=2\sqrt{\rho\rho'}\sin((\theta'-\theta)/2)$. Locally this is an analytic change with strictly positive even Jacobian. For fixed $t$, the integration disk is
$$
 u^2+z^2<J,\qquad J=(\delta-t)(2\epsilon-\delta+t).
$$
The integrand from the correction is $t^2(J-u^2-z^2)^6$ times a strictly positive real analytic factor in the parameters and in $u,z$. After scaling this disk by $\sqrt J$, odd powers integrate to zero. Its integral is consequently $t^2J^7$ times a positive analytic factor in $J,t,\delta,x$ near $(0,0,0,r)$. Setting $t=\delta v$ and integrating $0\le v\le1$ gives $\delta^{10}$ times a positive real analytic function. This also proves strict positivity of its leading coefficient; the constant contains $\int_0^1v^2(1-v)^7\,dv>0$. By the analytic implicit function theorem the actual smoothed surface near the edge, written as a graph in the wall normal direction, has
$$
 x-r=\phi(a+\delta)=-\delta^{10}A(\delta),\qquad A(0)>0
$$
on the curved side, and is zero on the plane. In particular $\phi'(a+\delta)=-\delta^9H(\delta)$ with $H(0)>0$ analytic. The Gaussian curvature vanishes to order seventeen from the curved side. Giving the right-hand curvature of the unsmoothed toroidal edge to this smoothed seam would give the wrong equation.

## The normal velocity on the contact arc is analytic

Write $w=n\cdot V$ for an infinitesimal isometry $V$, with $n$ the constant plane normal. On a graph $(p,\phi(p))$ the vanishing of its first metric variation gives $\operatorname{sym} D V_{\parallel}=-\operatorname{sym}(d\phi\otimes dw)$. The planar compatibility equation is $\operatorname{cof}D^2\phi:D^2w=0$. In polar coordinates it is
$$
 (\phi' w_\rho)_\rho+\frac{\phi''}{\rho}w_{\theta\theta}=0.
$$
Set $p=9$, $t=2\sqrt{\rho-a}$ and $B=H'/H$ at $\rho-a=t^2/4$. Regard $t$ as the length of a vector $z\in\mathbb R^{18}$. The lifted function $W(z,\theta)=w(a+|z|^2/4,\theta)$ is $C^2$ at the axis and solves there, by continuity,
$$
 \Delta_z W+\tfrac12 B\,z\cdot\nabla_zW
 +\frac{p+|z|^2B/4}{a+|z|^2/4}\,W_{\theta\theta}=0.
$$
This is a uniformly elliptic operator with analytic coefficients near the axis. Interior analytic elliptic regularity gives analytic $W$ there. Its rotation invariance in the eighteen variables gives the series $\sum_{j\ge0}|z|^{2j}w_j(\theta)$. The coefficient $4(j+1)(j+p)$ of $w_{j+1}$ in the equation determines it from earlier terms. Thus the trace $w_0$ is analytic along each such contact arc and uniquely determines $w$ on the curved side. In particular a support window which vanishes on an open part of a connected analytic arc cannot produce a nonzero contact velocity elsewhere on that arc. The equation here uses the wall normal, which is horizontal. The condition $e_y\cdot V=0$ on a hard vertical wall uses a different component.

If $w_0$ has finitely many angular Fourier modes, the solution in the rotational shoulder has the same modes. Each regular radial coefficient obeys $(\phi' z_m')'=m^2\phi'' z_m/\rho$ and $z_m'(a)=m^2 z_m(a)/a$. The tangential components in a co-rotating frame have finite angular spectrum also. At the plane the planar in-plane velocity is a Euclidean Killing field. Through the graphical collar, with $u=V_\parallel\cdot e_\rho$, $v=V_\parallel\cdot e_\theta$, the first two strain equations give
$$
 u_\rho=-\phi' w_\rho,\qquad (v/\rho)_\rho=-(u_\theta+\phi'w_\theta)/\rho^2 .
$$
The separated data therefore continue without secular angular terms.

Inside the straight-wing corridor the rest of the roll, including its roll-to-roof smoothing, is locally rotational about the line through $C_0$ parallel to $n$. The original rolling body there is locally the parallel body of the intersection of a ball and a half-space. The open roll has positive curvature away from its first contact with the plane, as both curvatures of the circular meridian swept around that axis are positive on the convex side. The isotropic convolution retains positive tangent Hessian on compact subarcs in this corridor: the Hessian of each local signed distance is positive semidefinite, and the kernel averages strictly positive tangent contributions from an open set of integration points. Past that region the smoothed spherical roof is an exact sphere. A finite angular expansion continues along meridional arclength through these rotational charts. Equivalently project the linearized Gauss–Codazzi equations onto these modes: the circumferential normal curvature is nonzero on each compact positive part, so the radial system is a regular linear ODE. Develop the resulting frame/position variations from the incoming trace. The difference from the original infinitesimal isometry vanishes on an open collar and hence throughout each connected positive continuation by unique continuation for the locally uniformly elliptic linearized Darboux equation. This argument allows a meridian to become vertical in the first graph coordinates.

## Two wings and one roof

For this crown the required common spherical component is available. The [certified complete product-annulus construction](https://github.com/Rogerhu12/math-research-public/commit/625e98b2) gives planar two-sided reach at least one for the simple closed initial longitude. Moving its inward parallel from distance $.998$ to $.998+10^{-8}$ therefore still gives a regular simple closed curve bounding a connected interior. Each interior compact subarc on the upper spherical roof above that smaller core is outside the convolution's edge neighborhood: horizontal projection of any $\epsilon$-shift on the parallel roof back to the skeleton sphere changes the skeleton point by less than $2\epsilon$, since the sphere radial foot has differential norm at most $S/(S+r-\epsilon)$. The straight-wing corridors enter this one upper spherical component. The construction of the cropped phase and its cylindrical foot is recorded in [the original reference](R940-a-small-certified-change-of-initial-time-gives-the-complete-area-preserving-rolling-spheres-a-global-radial-reference-and-an-exact-product-collar.md).

Consider two straight wings with nonparallel wall normals and corridors leading to this component. If each contact trace is a finite trigonometric polynomial about its own physical axis, the roof velocity is one ambient Euclidean Killing field. Here is a global reason. On a round sphere of radius $R_s$, the tangent part $Z$ of the velocity is a conformal vector field, because the trace-free part of the first metric variation is $\operatorname{sym}_0\nabla Z=0$. Its normal part is fixed by $\operatorname{div}Z$, with sign given by the outward orientation. In a stereographic chart with one wing's axis as polar axis, write the complex coefficient of $Z$ as the holomorphic function $G(\zeta)$. A physical axial rotation of angle $\alpha$ pulls the coefficient back to $e^{-i\alpha}G(e^{i\alpha}\zeta)$. Finite angular spectrum on an open set forces $G$ to be a finite Laurent polynomial, by the Euler equation for $\zeta\partial_\zeta-1$ with its distinct Fourier eigenvalues. It therefore defines a meromorphic vector field on the Riemann sphere whose only possible poles are this axis's two poles. The other axis gives a second such extension in its own chart. The identity theorem equates the two extensions through the connected roof. Their two possible pole sets are disjoint. Thus the extension is holomorphic on the whole Riemann sphere. Its complex coefficient in any stereographic chart has degree at most two. These six real dimensions are exactly the restrictions of the three ambient translations and three rotations (their tangential parts are independent and their normal components are determined). Positive-region continuation back to each wing shows that its normal contact velocity is the restriction of this same Killing field. Such a trace has only the constant and first angular modes.

In particular, holding both wings rigid all the way up to their contacts requires their material rigid velocities to agree if their motions are fixed on planar neighborhoods, including the tangential components. In the actual central straight $T=e_x$ while on the first outboard straight $T=(\cos\psi,0,\sin\psi)$ with $\psi=.42\arcsin(\lambda P)/\arcsin P$ and $P=\tanh(.99\cdot2.35)$. Their angular velocities about $e_y$ then differ for a nonstationary initial $\lambda$. A hard collar only up to $y=.30$ does not prescribe those high-wing contacts. No differentiability in time follows from continuity in the spatial $C^2$ topology.

## A finite exact control in a free high wing

In plane material coordinates $(\xi,y)$ put $\xi=(Q-C_0)\cdot T$. Inside a straight wing the first smoothed contact arc obeys $\xi^2+y^2=a^2$. Choose two points $A_i=(\xi_i,\sqrt{a^2-\xi_i^2})$ in the pure flat portion of this arc. Let $e_s$ be their chord direction, $e_v$ its unit in-plane perpendicular toward the circular segment, and $(s,v)$ orthonormal plane coordinates with the chord at $v=0$. A fixed material cap segment above the chord has the exact deformation
$$
 Y_\alpha(s,v)=A_L+s e_s+\int_0^v
 \left[\cos(\alpha t_+^2)e_v+\sin(\alpha t_+^2)n\right]\,dt .
$$
The notation identifies $A_L$ with its physical wall-plane point. The map has identity Gram, coincides through full second jets with the original plane at the chord, and its nonzero principal curvature in magnitude is $2|\alpha|v$ when $v>0$. Its first-order normal contact trace equals $(a\cos(\theta-\theta_0)-d)^3/3$ on the active arc, where $d$ is the perpendicular distance of the chord from the circular center. This is a genuine exact high-wing control with arbitrarily small curvature for small amplitude. A strictly interior cutoff which makes it zero on an open part of the same contact arc fails the analytic trace test. Using the polynomial control independently on two nonparallel whole wings also fails the spherical matching test. A more general control has to match the same roof field, and can have a genuine infinite angular expansion. The construction on the flat material does not itself fill the roof.

For reference, the central maximal line is $4.744\le l\le7.944$, including the two length-.050 adjoining native straight tails. The two more upper-half lines are the fourth and sixth pieces in zero-based numbering, initialized by the true segment lengths in the directed source above. At the cropped initial phase their nominal station intervals are $[15.064986,16.649695]$ and $[19.824560,22.531291]$. The two raw straight endpoints give the following scale checks, prior to any additional small station trim for a pure convolution neighborhood.

| Wing | Plane heights at the contact endpoints | Circular segment sagitta |
|---|---:|---:|
| Central | 1.86408, 1.86408 | .59250 |
| Fourth piece | 3.27220, 1.08343 | .23815 |
| Sixth piece | 1.04784, 3.75191 | .50223 |

The actual tests above are analytic. The scale checks are floating-point evaluations of the original source formulas. Fixed material intervals inside the outboard lines persist for a small initial phase interval; their endpoints move at larger phases. The reference proof addresses infinitesimal isometries about the true smoothed initial surface. In a finite comparison the cofactor in the height-difference equation also contains the second shape operator of the unknown immersion. The initial curvature product of order seventeen and a pointwise curvature bound do not by themselves identify the vanishing orders and angular coefficients of that second operator. The eighteen-dimensional linear lifting accordingly gives no uniqueness theorem for arbitrary finite $C^2$ isometries at this interface.

## Finite comparison with a one-sided spatial regularity assumption

There is a finite rigidity result when the straight wing stays in its given plane through an open contact arc. Assume the material map agrees with a rigid placement on the planar side of that arc, and its height relative to that placed plane is $C^{12}$ up to the arc **from the curved side** in the initial meridional arclength and angle. No derivative with respect to time is assumed. Choose the sign of the positive curvature branch to agree with the initial immersion. Reversing this choice gives its reflection in the clamping plane.

Write $u=s-s_0$ for meridional arclength into the bend, so $g=du^2+P(u)^2d\theta^2$, $P(0)=a$, $P'(0)=1$. Arclength on the initial graph is obtained by integrating $\sqrt{1+\phi'^2}$, an analytic function on the curved side with value one at the edge. Thus its initial signed height $h_0$ has the expansion $c u^{10}+O(u^{11})$, $c\ne0$, and $K=k_{17}u^{17}+O(u^{18})$, $k_{17}>0$. The candidate height $h$ has $h=h_u=0$ at the arc. Its full Darboux equation is
$$
 h_{uu}(h_{\theta\theta}+PP'h_u)
 -(h_{u\theta}-P'h_\theta/P)^2
 =KP^2(1-h_u^2-h_\theta^2/P^2).
$$
The $C^{12}$ assumption supplies expansions with two angular or radial differentiations wherever used below. If the first term is $a_j(\theta)u^j$ with $2\le j\le10$, the leading left coefficient is $a j^2(j-1)a_j^2 u^{2j-3}$. The mixed square starts one order later. Applying this successively at all angles rules out every jet from two through nine and forces the tenth coefficient to equal $c$ on the chosen branch. In particular, at order ten one can compare both sides including where a candidate coefficient might have vanished, because the curvature coefficient is strictly positive. This derivation uses the new height itself; it does not assume that a second shape operator degenerates at the initial rate.

Set $H=(h+h_0)/2$, $w=h-h_0$, and
$$
 A=H_{\theta\theta}+PP'H_u,\qquad B=H_{uu},\qquad C=H_{u\theta}-P'H_\theta/P .
$$
The coefficients $A/u^9$, $B/u^8$, $C/u^9$ extend with bounded first derivatives to small closed angular subarcs. For example $A,C$ have ten continuous derivatives, so division by $u^9$ after their first nine vanishing Taylor coefficients leaves a continuously differentiable quotient. Their respective boundary values are $10ac,90c,0$. Consequently $PP'B/A-9/u$ is bounded. Subtracting the two nonlinear equations uses exactly these averaged coefficients since both the determinant of a two-dimensional symmetric matrix and the squared gradient are quadratic. For $u>0$ it gives
$$
 w_{uu}+\frac{B}{A}w_{\theta\theta}
 -2\frac{C}{A}w_{u\theta}
 +\left(\frac{PP'B}{A}+\frac{2KP^2H_u}{A}\right)w_u
 +\left(\frac{2P'C}{PA}+\frac{2KH_\theta}{A}\right)w_\theta=0.
$$
Put $u=|z|^2/4$ for $z\in\mathbb R^{18}$ as above, and $W(z,\theta)=w(u,\theta)$. The lifted principal part is
$$
 \Delta_z W+\frac{u B}{A}W_{\theta\theta}
 -\frac{C}{A}\,z\cdot\nabla_z W_\theta .
$$
Indeed the $9/u$ term supplies the remaining radial terms of the eighteen-dimensional Laplacian. The coefficients of $z\cdot\nabla_z W$ and $W_\theta$ are respectively $(PP'B/A-9/u+2KP^2H_u/A)/2$ and $u(2P'C/(PA)+2KH_\theta/A)$, both bounded. The principal coefficients are Lipschitz and are uniformly elliptic in a small full neighborhood of the axis: on it the symbol is $\operatorname{diag}(I_{18},9/a)$. The lifted difference solves the equation weakly across that axis. It is $C^2$ there, and the axis has zero Lebesgue measure. It vanishes identically on the axis and is invariant under every rotation of $z$.

For clarity, zero values on such a high-codimension axis work here because of the rotation invariance of the **solution**. Suppose it is nonzero in every neighborhood of an axis point. Strong unique continuation for uniformly elliptic equations with Lipschitz principal parts and bounded first-order terms implies finite order of vanishing there. Thus along some $r_j\downarrow0$ the ratios of the squared $L^2$ integrals over $B_{2r_j}$ and $B_{r_j}$ stay bounded: if every sufficiently small doubling ratio exceeded any assigned power of two, dyadic iteration would give infinite order. Normalize the functions on the rescaled unit ball to have $L^2$ norm one. On the doubled ball their $L^2$ norms are bounded. Interior estimates for these uniformly elliptic equations give a subsequence converging locally uniformly on the doubled ball, as well as strongly in $L^2$ on the unit ball. One can use the divergence form after absorbing the bounded derivatives of the principal coefficients into the first-order terms, followed by Caccioppoli and interior Hölder estimates. The constant-coefficient limiting equation is elliptic, the lower-order coefficients scale to zero, and the limit still has norm one. It is analytic, rotationally invariant in $z$ and zero on the $\theta$-axis. The radial power-series recursion used above for the frozen operator forces it to vanish, a contradiction. Thus $h=h_0$ locally. See [Garofalo and Lin, Unique continuation for elliptic operators](https://doi.org/10.1002/cpa.3160400305).

On this same one-sided collar the horizontal projected metrics of the two maps equal $g-dh_0^2$ and their projected images are regular. Two orientation-compatible local Euclidean isometries with the same projection on the planar edge therefore agree. A curve arc already excludes the reflected planar Euclidean motion if needed. This gives equality of the actual immersions there. Any extension along a connected strictly positive part to which positive-curvature unique continuation for the two actual immersions applies consequently keeps that rigid placement. For example the properly oriented $C^{2,1}$ case is covered by [Ghomi and Spruck, Rigidity of nonnegatively curved surfaces relative to a curve](https://arxiv.org/abs/1805.02580). The local finite comparison at the edge uses the stated one-sided $C^{12}$ and a planar clamped wing. The problem's spatial $C^2$ bound and the low hard strip alone supply neither of these conditions.
