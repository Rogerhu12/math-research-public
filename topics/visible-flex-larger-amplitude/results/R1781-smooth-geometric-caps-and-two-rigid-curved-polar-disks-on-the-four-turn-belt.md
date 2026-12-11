# R1781. Smooth geometric caps and two rigid curved polar disks on the four-turn belt

**Closed construction with a partial common metric.** Both boundary components of [R1777](R1777-four-alternating-cylindrical-turns-give-an-exact-closed-flat-belt-with-a-large-change-of-radius.md) can be filled in one strong spatial-$C^2$ family of closed embedded spheres. We obtain
$$
 D_0<9.97,\qquad
 \inf_t\operatorname{reach}(F_t)>.998,\qquad
 \delta_{\rm mat}>2.04,\qquad \delta_{\rm E}>.24 .
$$
The two displacement estimates refer to the same terminal time. In particular the final image discrepancy in this geometric example is bounded away from zero without any small identification markers. The entire R1777 belt and one small disk with actual curvature of both signs at each pole have a fixed common metric. The first forms on the two intervening annuli are left uncontrolled. This does not establish the required isometric motion.

## Preserving the moving belt and adding two level disks

Use the full enlarged belt of R1777, including $|Y|\le w_*=1.043$. To avoid confusing the position map on that belt with the later global one, denote it here by $G_t$. Write $U=G_t+N$, with $N$ the inward normal. All parameters $d,b,A,Z,k,h,s,c,S,B,M,\epsilon$ and the orthonormal directions $p,q,R,D,z$ below have the meaning in R1777. Put
$$
 m_0=M-\sin B,\qquad
 L_t=h\left(S/\sqrt2+w_*+.001\right)+m_0 .
$$
Take the closed convex hull $K_t$ of the entire inward centre set and the two horizontal disks of radius $.003$ centred at $\pm L_t z$. The sets vary continuously in Hausdorff distance, contain the origin, and satisfy $|x\cdot z|\le L_t$ for $x\in K_t$. In fact the height of a centre in a turn is
$$
 c h v-\sqrt2 s(m(u)-\sin\phi(u)).
$$
Use $|v|\le |k|S+w_*/c$, $|s|\le1/\sqrt2$ and $|m-\sin\phi|\le m_0$. The alternating signs give the same bound on every turn and panel interpolation covers all remaining centres.

We check that the added disks retain **all** belt supports. A panel half-space from (5) of R1777 is
$$
 (h f-kz)\cdot x\ge -D_t,\qquad
 D_t=h(d/2-cS)+\sqrt2 c m_0
$$
in its own frame, by direct substitution. Thus we need $.003h+|k|L_t\le D_t$. Since $\sqrt2 c\ge1\ge |k|$, it suffices to check
$$
 b-|k|w_* \ \ge\ .003+.001|k|+
              |k| S(1/\sqrt2-|s|).
$$
The left side exceeds $h+.005$ by (4) of R1777. For the last term use
$$
 1/\sqrt2-|s|\le (1-|k|)/\sqrt2,\qquad
 |k|(1-|k|)\le |k|h^2\le h/2 .
$$
It is therefore below $.56h$ when $h>0$ and is zero when $h=0$. This proves all the flat panel inequalities, including the limiting horizontal panels. In each turning frame the $p$ coordinate of every new centre is at most $.003<P-\cos B$ in the notation of R1777. Together with the two neighboring panel inequalities this is exactly the sufficient comparison for all intermediate normals proved there. Hence (5) remains valid with $K_t$.

Write $d_t(x)=\operatorname{dist}(x,K_t)$. The reference surface
$$
 \Sigma_t=\{x:d_t(x)=1\}=\partial(K_t+\overline B_1)
$$
contains the exact enlarged belt. At a belt label the point $G_t=U-N$ is one unit outward on a supporting normal at $U$. This makes $U$ its nearest point in $K_t$. Likewise both planar disks at heights $\pm(1+L_t)$ of radius $.003$ belong to $\Sigma_t$ with the indicated vertical normals. These disks are separate from the belt. The turn projections have large positive $p$ coordinate, and on a panel $A-|k|w_*>.005$ by R1777.

## A common smoothing which leaves the prescribed pieces untouched

We give details of the smoothing and tube estimate. For any closed convex set $K$, projection is unique, the squared distance is continuously differentiable, and off $K$ the distance has gradient the outward unit ray from the nearest point. These facts follow by the two nearest-point inequalities, which also give
$$
 |(x-\operatorname{proj}_K x)-(y-\operatorname{proj}_K y)|\le |x-y|.
$$
For vectors of norm at least $a>0$ normalization is $1/a$-Lipschitz, by expanding the square in their two lengths and angle. Thus the distance gradient has the same Lipschitz bound on the region of distance at least $a$. The gradients depend continuously on $(t,x)$ away from the sets, by uniqueness of nearest points and Hausdorff continuity. Every $\Sigma_t$ is a regular $C^1$ sphere, star-shaped about the origin. The outward unit normal $n$ satisfies $n\cdot x\ge1$ by the unit ball at the origin. There are both interior and exterior tangent balls of radius one, the former by construction and the latter by convexity.

On open neighborhoods of the prescribed portions we have much better regularity. In the belt use
$$
 (t,X,Y,\sigma)\longmapsto(t,G_t(X,Y)-\sigma N_t(X,Y)).
$$
This is a local smooth diffeomorphism for small $|\sigma|$ by the normal-map calculation in R1777. At these points $d_t=1+\sigma$ by the same support. Similarly the distance is affine in the vertical coordinate near interior points of the two level disks. Use the excess widths to retain $|Y|\le1.04$ and polar disks of radius $.002$. By compactness choose a smooth space-time cutoff $\chi$ equal to one on neighborhoods of these retained sets and supported strictly inside the just described smooth regions. The choice can be made on a closed time interval, using one-sided smoothness at the two ends.

Extend the distance family beyond the endpoints by constant time values and let $d^\eta$ be its convolution with a nonnegative smooth unit-mass kernel supported in a space-time ball of radius $\eta$. Define
$$
 f^\eta(t,x)=\chi(t,x)d_t(x)+(1-\chi(t,x))d^\eta(t,x).
$$
It converges uniformly to $d_t$ on compact sets, and in the spatial $C^1$ norm on any compact region of positive distance. On the support of $\chi$ there is also uniform convergence of $d^\eta$ to $d_t$ through **two spatial derivatives**, since those derivatives are continuous there even with the constant time extension. In particular all first and second spatial derivatives of the cutoff multiplying differences of the two functions or gradients cost $o(1)$ for the fixed cutoff. The resulting $f^\eta$ is smooth on the time interval, with the exact original pieces near the protected sets.

Here are explicit allowances for the global tube. For $|d_t-1|\le.00010$ take $\eta$ so small that every space-time value used by the convolution has distance at least $.9998$. Then on this region the spatial gradient of $d^\eta$ has local Lipschitz constant at most $1/.9998$ by the gradient estimate and averaging. The same bound holds for the spatial Hessian of $d_t$ wherever it is used in the smooth interpolation. Shrinking $\eta$ gives
$$
 \|D_x^2 f^\eta\|\le1.0004,\qquad |\nabla_x f^\eta|\ge.9999 .
$$
The regular level $f^\eta=1$ is a single smooth sphere, converging uniformly to $\Sigma_t$ as a radial graph including first derivatives. Indeed a zero of $f^\eta-1$ must be near the old level, where the outward radial derivative has a uniform positive lower bound by the support inequality. On each ray this gives a unique crossing. Far away the compact family of centres and the unit neighborhoods used in convolution give uniform growth, excluding any further component.

Write $n^\eta$ for its outward unit normal. At pairs of points of this level separated by less than $.00004$ the straight segment lies in the preceding Hessian region for small $\eta$, since $d_t$ is 1-Lipschitz in space. Taylor's formula gives
$$
 |n^\eta(x)\cdot(y-x)|\le \frac{1.001}{2}|y-x|^2. \tag{1}
$$
For all other pairs the same estimate follows uniformly from the compact radial graphs and normals. The original levels satisfy the inequality with coefficient $1$ instead of $1.001$ by the two tangent balls, so the fixed positive separation gives strict room. This argument controls either sign of the small curvature errors at the transition. Equation (1) gives reach at least $1/1.001$. Indeed any nearest point is on a normal line, and expanding the squared distances using (1) excludes a second nearest point at distance below that radius.

## Fixed material coordinates on both disks and the belt

The centreline $Y=0$ makes one turn in horizontal projection about the vertical axis. On the way from one panel centre to the next it is in their intervening quadrant by the formulas of R1777, with the two ends along the neighboring axes. Thus it separates the two poles on the radial sphere. The complementary disks of the embedded belt each contain exactly one of the small prescribed disks.

For clarity, a single smooth family of material maps exists with the required registrations. Parametrize the smooth levels by their radial maps $W_t$ from the unit sphere. On the enlarged open belt and the open pole disks take the unit directions $g_t$ of their actual prescribed positions, with fixed belt coordinates $X,Y$ and with fixed horizontal Cartesian coordinates $q$ on each pole disk. Restrict to slightly larger open pieces than those to be retained, within the region where $f^\eta=d_t$. Each directional map is a smooth embedding since the level is a regular radial graph. The three images are disjoint. On the direction sphere prescribe the velocity
$$
 \partial_t g_t\circ g_t^{-1}
$$
on these images, using smooth cutoffs in their own material coordinates equal to one on the retained pieces, vanishing near the edges, and zero elsewhere. This is a globally defined smooth time-dependent field. Its flow $\Psi_t$ from the initial time is a diffeomorphism. By uniqueness the maps $W_t\circ\Psi_t$ follow the prescribed labels exactly. We use the direction sphere as the one material sphere. Retain the belt $|Y|\le1.04$ and polar disks $|q|\le.0015$.

For true curved polar data add to the heights on these disks a small smooth function of $q$ with a fixed sign pointing outward at each pole. For example take
$$
 b(q)=a_0\exp(-1/(1-|q|^2/r_0^2)),\qquad |q|<r_0=.001,
$$
extended by zero. The two disks now have fixed metric $|dq|^2+db^2$ and move by translations. Their Gaussian curvature is positive near $q=0$ and negative on an open annulus since the radial derivative starts at zero, becomes negative and returns to zero, with positive second derivative somewhere on the way back. Fix one sufficiently small $a_0>0$ after fixing $\eta$. The full normal maps through $.9985$ before this graph change are regular embeddings by (1), which gives both the curvature bound and strict nearest-point inequalities on those segments. Openness of embeddings in the $C^1$ norm on compact domains, uniformly over the time interval, retains this normal product for the changed surfaces. Hence each closed surface has reach greater than $.998$.

## Initial diameter, material change and whole-image change

Initially the belt centres lie in the ball of radius $3.98$ by R1777. The two extra centre disks do also since $L_t<2.16$. Thus the initial unsmoothed body is in the ball of radius $4.98$. Choose the smoothing and the subsequent graph size so that the images are within Hausdorff distance $.001$ of the original levels throughout. Then $D_0<9.97$. Since the belt is unchanged, its two opposite labels give the full Euclidean material discrepancy above $2.04$ at the other endpoint.

There is also a width test independent of any registration. In the initial $K_t$ take the four centres with $X=jd,Y=0$. They have horizontal projections along the four coordinate rays of common radius $a=A-h>2.7$ and alternating heights $\pm b$ with $b=|Z-k|>.42$ by the initial bounds and formulas of R1777. In any unit direction $(v_1,v_2,v_3)$ the largest support value of these four points is at least
$$
 \max\left(b|v_3|,\ \frac a2(|v_1|+|v_2|)\right).
$$
This exceeds $.25$ by considering $|v_3|\ge.60$ and the remaining directions. Thus initially the reference body contains the ball of radius $1.25$ and the width of its surface in **every** direction exceeds $2.50$. At the other endpoint $h=0$ and $L_t=m_0\le\epsilon/2$, so the vertical width of the reference body is at most $2.0002$. After the Hausdorff allowances at both times, the width difference in a suitable direction is above $.49$ under any rigid registration. The change of a width is at most twice the Hausdorff distance, proving the claimed image discrepancy.

This gives complete caps for the geometric tests with explicit hard pieces of their own. The direction-sphere flow fixes the seams and provides a material registration on both intervening annuli. Its Gram matrices on those annuli have no fixed-metric estimate. Achieving the metric requirement there would need control beyond geometric smoothing and material extension.
