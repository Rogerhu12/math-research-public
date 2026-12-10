# A closed thick initial torus carrying the connected short-nose motion at its own fixed metric

**Proved.** There is an explicit class of closed embedded $C^2$ initial tori with
$$
 D_0<9.45,\qquad {\rm reach}\ge .98 > .1D_0 .
$$
For each of the choices below let $g$ be the **actual induced metric on the entire initial torus**. An essential annulus on this torus has an exact $g$-isometric movie for $.02\le\lambda\le1$, continuous in $C^2$, with initial embedding exactly the specified one. It contains two opposed long rectangular panels and two saddle returns connecting them with open overlaps. All ordered signed surface-normal balls at radius $.995$ hold on this moving portion. For **any** full continuation with the requested tube, the same terminal labels give
$$
 \delta_{\rm mat}>3.114>.3295D_0,\qquad \delta_{\rm E}>.067 .
$$
**The short convex completion used here is ruled out for the moving complement**, by the marked shortcut in §6. The frozen inner annulus and the initial tube are simultaneous statements, not evidence of a closed continuation for this metric. The construction changes the transverse extent and the second generator of the [short-nose annulus](R940-two-short-exact-saddle-noses-join-the-full-mirrored-translation-disks-on-a-single-thick-macroscopic-annulus.md). It does not claim that the previous full superellipses fit on the present torus.

## 1. The two closed plane curves

Use $k=.99$, $X=3.30$, $H=1.015$. The signed arclength $x$ of a closed profile $(a,u)$ starts at its bottom, and on $|x|\le X$ set
$$
 a(x)=\arctan(\sinh(kx))/k,\qquad
 u(x)=\log\cosh(kx)/k .
$$
Write $p=u'=\tanh(kx)$, $c=a'=\operatorname{sech}(kx)$. The tangent angle increases with derivative $kc$, and $c^2+p^2=1$. Use a smooth convex completion with $u\ge0$, curvature at most $1/.98$ and
$$
 \sqrt{a^2+(H+u)^2}<4.711 .                              \tag{1}
$$
Here and below sufficiently small **fixed** smoothings refer to constructing a single initial metric, not to refining the isometry error.

Indeed continue beyond $X$ by a circle of radius $R=.98$ to horizontal tangent pointing left, then by a horizontal line to the symmetry axis $a=0$, and reflect in that axis. In the $(a,H+u)$ plane the circle center is
$$
 (a(X)-Rp(X),\ H+u(X)+Rc(X)).
$$
The coordinates lie in $(.5325,.5326)$ and $(3.6909,3.6910)$, so its norm plus $.98$ is less than $4.710$. The horizontal length is positive; on the original arc the radius increases with $|x|$. For a smooth version use the original curvature slightly beyond $X$, smoothly interpolate to $1/R$ over a short interval, and turn it off smoothly to zero at the far end, adjusting the constant-curvature duration to keep the final tangent exactly horizontal. The total angle is affine in that duration with derivative $1/R$. By convergence of integrated positions and tangents the final horizontal length stays positive and (1) holds. The curvature bound persists by convex interpolation. The curve is simple and convex: on the right half the tangent angle increases from zero to $\pi$, the height increases until the final line, and the horizontal coordinate stays positive until that line meets the axis. This also constructs it smoothly across both reflections.

The second plane is the spatial $(y,z)$ plane, centered at the origin, with the mirror plane now $z=0$. Construct a smooth convex loop $C_1(s)$ in arclength $s$, symmetric in both axes, with a straight top interval $(s,H)$ for $|s|\le b=.005$. The outward normal is $n_1$, the nonnegative clockwise turning rate is $\kappa_1$, so $n_1'=\kappa_1 C_1'$. We need
$$
 0\le\kappa_1<.99,\quad
 |C_1-H n_1|<.012 .                                     \tag{2}
$$
The other loops $C_\lambda$ will have the same arclength coordinate, the same top segment and the same symmetries, with corresponding $\kappa_\lambda,n_\lambda$. They have $0\le\kappa_\lambda<.99$. Starting from the right endpoint of the straight interval, let $s_*=s-b$ and set
$$
 t_*=.005,\qquad L=t_*+\pi H/2 .
$$
Use the following scalar construction on $0\le s_*\le L$ and reflect to complete every loop.

The limit turning rate is zero up to $t_*$, then $1/H$ until $L$. Its total angle is $\pi/2$ and its vertical drop is $H$. Choose a smooth step $\zeta$ zero up to zero, positive afterwards and one after $.001$. Let $\chi_\nu$ be a smooth increasing step from zero to one on $[t_*-\nu,t_*+\nu]$, for $0<\nu<.0005$. Start with
$$
 \widehat\kappa_\lambda=
 (1-\chi_\nu)\epsilon\zeta/\lambda+\chi_\nu/H .
$$
Correct by adding two smooth bump functions with two scalar coefficients, supported on separated ordered intervals strictly inside $(.2,1.3)$. Choose each nonnegative of integral one. Restore exactly the two equations for $\theta(l)=\int_0^l\kappa_\lambda$:
$$
 \theta(L)=\pi/2,\qquad \int_0^L\sin\theta(l)\,dl=H .
$$
At the limit the two derivative columns are $(1,\int f_i(z)W(z)dz)$ where $f_i$ are the two bumps and $W(z)=\int_z^L\cos\theta(l)\,dl$ is strictly decreasing on both supports and between them. Thus the matrix is invertible. Dependence of the two equations and their coefficient derivatives on the uncorrected rate is continuous in $L^1$. Uniform implicit inversion gives continuous coefficients tending uniformly to zero for $\epsilon,\nu\downarrow0$. Fix these constants sufficiently small. On the open turns the rates are positive and less than $.99$; on the two bump intervals the ratios $\kappa_1/\kappa_\lambda$ are less than $1.003$. Elsewhere on the turns this ratio is at most one. In particular
$$
 \kappa_1/\kappa_\lambda <1.003,\qquad
 \kappa_\lambda=\kappa_1/\lambda\quad(0<s_*<.004).
                                                               \tag{3}
$$
The tangent is $(\cos\theta,-\sin\theta)$, so reflection across $z=0$ completes the right end smoothly (the rate is constant near $L$); the opposite end follows by reflection in $y=0$. These convex curves are simple by strict monotonicity of the two coordinates on open quarter turns. In the limit the loop consists of a stadium with half-straight length $b+t_*=.010$ and radius $H$. On it $|C-Hn|\le .010$. Uniform convergence of the integrated positions and tangents gives (2).

## 2. The actual closed initial immersion and all offsets

In $\mathbb R\times\mathbb R^2$ set
$$
 Y_1(x,s)=\big(a(x),C_1(s)+u(x)n_1(s)\big),\quad
 g=dx^2+(1+\kappa_1(s)u(x))^2ds^2 .                      \tag{4}
$$
Both parameters are periodic on their entire arclength circles. The derivatives in the two directions are orthogonal, of the stated positive lengths. Equations (1) and (2) give $|Y_1|<4.711+.012=4.723$ and $D_0<9.446<9.45$. The normal into the solid bounded by the torus is
$$
 \mathcal N=(-u',a'n_1).
$$
Indeed filling the convex profile by its interior in coordinates $(a,u)$ and using $u\ge0$ gives an embedded solid torus by the exterior normal coordinates of the base loop. This map has nonvanishing Jacobian on the filled region, and the indicated profile normal points towards that interior.

For clarity, a smooth simple convex plane curve of curvature $\le1/R$ has injective signed normal coordinates at exterior-normal distances $d>-R$. To see this, the offset derivative is a positive multiple $1+d\kappa$ of the original oriented tangent. Its tangent makes one monotone turn. The line with each prescribed exterior normal supports the offset at the corresponding point, since the derivative of the projection has constant sign on each half turn. All maxima for the same normal lie on a single oriented line segment, traversed without reversal. This proves simplicity (distinct supports at a common point with different normals would require either a corner or a zero-length arc swept through a positive angle, whereas the offset is regular), and the support value in every direction increases by exactly $d$. The different offsets are strictly nested.

For any signed normal distance $|d|<.98$ on (4), the point has coordinates
$$
 (a-du',\ C_1+(u+da')n_1).
$$
The second coordinate uniquely gives $s$ and $u+da'$ by the planar fact, since $u+da'>-.98$ and $\kappa_1<.99$. Now $(a-du',u+da')$ gives the profile coordinate and $d$ by that same fact applied to the other closed curve. This proves full normal injectivity, hence reach at least $.98$, because a nearest point to a closed embedded surface is a normal foot. The proof does not estimate only a sampled focal radius.

## 3. The moving material is on this very metric

On the long panels $|x|\le X$ and along both straight intervals and the entrance parts $s_*<.004$, use
$$
 a_\lambda(x)=\int_0^x\sqrt{1-\lambda^2 p(v)^2}\,dv,\qquad
 Y_\lambda(x,s)=\big(a_\lambda(x), C_\lambda(s)+\lambda u(x)n_\lambda(s)\big).
                                                               \tag{5}
$$
By (3) this has exactly (4) as its first form there, including across the flat-to-saddle entrance. At $\lambda=1$ it is the original torus. At $x=0$ the $s$ curve is the actual $C_\lambda$ with inward normal $(0,n_\lambda)$, mixed curvature zero and longitudinal curvature $-\kappa_\lambda$. All these statements also follow immediately from (5) on the entrance overlaps.

Between stations $s_*=.002$ at the two ends of either return, prescribe this plane centerline, longitudinal curvature and frame, with mixed curvature zero. It is a material geodesic by $u'(0)=0$. From (4) the curvature of the fixed metric is
$$
 K=-\frac{\kappa_1(s)u''(x)}{1+\kappa_1(s)u(x)} .
$$
It is strictly negative on these two compact pieces for sufficiently small transverse width, since $u''(0)=k$. The longitudinal curvature is separated from zero there for our single fixed choice of $\epsilon,\nu$. At the center the Gauss equation therefore prescribes transverse curvature
$$
 k\kappa_1(s)/\kappa_\lambda(s)<.993 .
$$
It agrees with $\lambda k$ on the entrances. The [two-sided transverse evolution and overlap proof](R940-an-exact-six-degree-bridge-matches-two-moving-open-end-patches-without-changing-the-installed-U-metric.md) now gives a common positive width about $x=0$, for all phases on both turns. No inverse at the zero-curvature boundary is involved. This immersion agrees with (5) on open entrance rectangles and with the entire original torus in the claimed region at $\lambda=1$, by Cauchy uniqueness. Thus this is the original metric, not the metric of an initial cutoff. The retained annulus contains the full $s$ circle and the two rectangles on the straight portions; it may be rounded outside them in the extra overlap. Its complement in the torus is a single annulus.

## 4. Ordered normal balls on the moving pieces

First keep only the two straight rectangles and the center loop. On one rectangle (5) is a cylinder over the planar graph $(a_\lambda,\lambda u)$ of curvature $\le .99\lambda$, with signed unit-ball inequalities by the proper-graph argument in the short-nose proof. The other rectangle has the same property and the two are separated by at least $2H>2$. The center loop has unit-ball inequalities by the convex offset argument above. To compare a point on the top panel with a loop point $Q$, write their difference as
$$
 A+D=(a_\lambda,0,\lambda u)+(0,s-Q_y,H-Q_z).
$$
The two vectors have nonnegative scalar product because $Q_z\le H$. On the panel the inward normal is $(-\lambda p,0,a_\lambda')$. The absolute projection of $A$ is bounded by $.99\lambda |A|^2/2$, and that of $D$ by $|D|^2/2$ using the planar comparison at $(s,H)$. At $Q$ the projection of $A$ is bounded by $\lambda u\le .99\lambda |A|^2/2$ by the graph comparison at zero, and the projection of $D$ by the other order of the planar test. The lower rectangle follows by reflection. This covers both orders on the entire union, with no coincidences other than the intended identifications.

As in the short-nose proof, thicken the center loop and extend the straight panels a little into (5), using the genuine overlaps and fixed regular extended charts. Any failure of the $.995$ inequalities for arbitrarily small widths must have coincident limiting feet, by the unit comparisons. At such a point second-order Taylor expansion contradicts the curvature bound $<.993$ (including the entrance charts). The first-order version guarantees injectivity. Compactness in phase gives a single choice of widths. This also justifies rounding the annular material boundary.

## 5. Four unchanged material labels, two independent tests

Use $x=\pm X$ at the two straight midpoints; fix $l=.02$. At phase $\lambda$ these four points, independently indexed by the two signs, are
$$
 (\pm a_\lambda(X),0,\pm(H+\lambda u(X))).
$$
For any rigid alignment, the average squared displacement of the four marks is bounded below by the sum of the squares of the changes in the two half-widths: the signs are orthogonal under averaging, translation adds a nonnegative square and the reverse triangle inequality applies to each coefficient vector separately. Consequently
$$
 \delta_{\rm mat}\ \ge\
 \sqrt{(X\sqrt{1-l^2}-a(X))^2+(1-l)^2u(X)^2}>3.114 .
$$
Here $a(X)<1.5097$, $u(X)>2.6013$ and $\sqrt{1-l^2}>.99979$ by substitution in the explicit formulas. The loose displayed decimal inequalities in this construction may for example be checked using the positive exponential series through degree 60 (bound its tail by the next term divided by $1-7/62$ for arguments in $[0,7]$), $\arctan z=\pi/2-\arctan(1/z)$ for $z>1$ with the alternating series, and monotonicity of the exponential to test logarithms.

At the two opposite extrema $(X,\text{top})$ and $(-X,\text{bottom})$ the terminal interior ball centers at radius $r$ have half-distance
$$
 |W(r)|=\sqrt{(a_l(X)-rlp(X))^2+
       (H+l u(X)+r\sqrt{1-l^2p(X)^2})^2}.
$$
For a closed completion through these prescribed maps and with reach at least $D_0/10$, the signs are fixed by continuity from the initial torus. The [inward-ball diameter argument](R940-two-terminal-hard-ball-centers-certify-unmarked-diameter-growth-for-the-complete-unfolding-translation-disk-family.md) gives
$$
 \delta_{\rm E}\ge |W(D_0/10)|-.4D_0 .
$$
The right side is decreasing in $D_0$ since $W$ has unit slope in $r$. At $9.45$ it exceeds
$$
 \sqrt{(3.30\cdot.99979-.945\cdot.02)^2+
 (1.015+.02\cdot2.6013+.945\cdot.99979)^2}-3.78>.067 .
$$

## 6. A fatal material shortcut on this particular closed profile

The outer arc of the closed profile between $x=-X$ and $x=X$ has limiting length
$
 L_{\rm back}=2\left\{R\left(\pi-\arcsin p(X)\right)+a(X)-Rp(X)\right\}<4.30 .
$
Indeed $\pi-\arcsin p(X)=\pi/2+\arcsin c(X)<1.648$. Take the smoothing in §1 sufficiently short that this length is less than $4.31$. At constant $s$ in the straight top panel this is a material path of that length in **the same** metric (4). But at $\lambda=.02$ its endpoints have prescribed distance at least $2X\sqrt{1-l^2}>6.598$. A metric with relative spectral error $\eta$ allows path length at most $4.31\sqrt{1+\eta}$; hence it requires $\eta>(6.598/4.31)^2-1>1.34$. Even a one-ppm completion is impossible. This concerns the short outside profile; the same objection cannot be assigned to the short-nose construction with different complementary material without identifying an actual path.

The positive inner construction is useful with a different return, including other topology. One must remove **all** short opposite-side paths; changing the metric only on the initial caps without checking this family of paths is insufficient.
