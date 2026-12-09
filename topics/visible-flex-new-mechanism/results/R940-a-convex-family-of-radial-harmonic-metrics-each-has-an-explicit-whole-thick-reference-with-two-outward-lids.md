# A convex choice of radial metrics with an explicit thick reference for every feasible choice

Let $r\in[0,1]$, $s=r^2$, and $H_*=e^{h(s)}|dz|^2$ on the material disk. A clamped quintic B-spline $h$ has its last six controls zero, so that on a final collar $s_b\le s\le1$ it vanishes. On the preceding span it equals $k(s_b-s)^5$. Write $p=h'$, $w=p+sh''$. Fix $q=49/50$, $c=249/100$ and any $\eta>0$. Impose
$$
 h(0)\le3/2,\qquad \eta(s_b-s)^4\le -p,\qquad -sp\le q,\qquad -2p\le c^2
$$
on $0\le s<s_b$, together with the matrix inequality
$$
 \begin{pmatrix} c^2(2-q)(1+h)&2w\\2w&-p\end{pmatrix}\succeq0 .
$$
All the listed functions and matrix entries are affine in the spline coefficients. They can be imposed conservatively by their degree-five Bernstein control values on each span. On the last nonflat span first apply the congruence $\mathrm{diag}(1,\tau^{-2})$, $\tau=(s_b-s)/(s_b-s_{\rm left})$, before taking the matrix controls. Its entries remain polynomials extending to $\tau=0$ since $p=O(\tau^4)$ and $w=O(\tau^3)$. This removes an unnecessary order-of-vanishing obstruction in the control matrices. The last collar itself contributes only the flat metric. An interior baseline is a sufficiently small positive multiple $\mu(s_b-s)_+^5$ with $\eta<5\mu$; one chooses $\mu$ first small enough for the finitely many matrix controls and then $\eta$. To see strictness on a fixed mesh, the lower-right control is a positive multiple of $\mu$ (the last span is factored), the off-diagonal control is $O(\mu)$ and the upper-left control tends to the positive constant $c^2(2-q)$. The clamped spline coefficients for this truncated power on its free controls are $\mu\prod_{j=1}^5(s_b-k_{i+j})$ in terms of the knots.

For each feasible control vector the surface of revolution has horizontal radius and outward height
$$
 C(r)=r e^{h/2},\qquad
 Y(s)=\tfrac12\int_s^1 e^{h(u)/2}\sqrt{-2p(u)-u p(u)^2}\,du .
$$
Indeed $dC/d\ell=1+sp\ge1-q>0$ for the outward meridian length element $d\ell=e^{h/2}dr$. The revolved profile has exactly $H_*$. At the material origin $-p(0)>0$, so $Y$ is a smooth function of $r^2$ near zero. At $s_b$ its first derivative is a smooth positive factor times $(s_b-s)^2$ on its interior side, hence $Y$ and its first two derivatives agree with the outer constant. All intermediate joins are at least $C^2$. The two squares of its principal curvatures are
$$
 e^{-h}(-2p-sp^2),\qquad 4 e^{-h}w^2/(-2p-sp^2).
$$
The first is at most $c^2$ since $h\ge0$. For the second use $-2p-sp^2=(-p)(2+sp)\ge(2-q)(-p)$ and $e^h\ge1+h$ in the determinant inequality. Both curvatures extend continuously to the flat collar with the required bounds. This is a closed-disk construction of the reference, so the sign of its Gaussian curvature may vary without requiring a hyperbolic Cauchy continuation.

Install this disk above $y=0$ and its reflected copy below $y=-.81$ using the fixed shell $\partial(K+.4B)$ with both flat radius-one disks removed, as in the [outward closure](R940-an-outward-annular-lid-can-keep-the-complete-rolling-ball-tube-and-its-half-turn-has-an-explicit-material-witness.md). The convex center body has radius at most 1.001 and lies between $y=-.41$ and $-.4$, with both its rounded transitions outside radius one. Each $|t|<.4$ normal offset of either lid projects diffeomorphically onto the same unit horizontal disk. The radial derivative has the factor $1-t\kappa_{\rm mer}>0$ and the angular factor is also positive; the outer collar fixes the boundary radius. At a fixed horizontal point, the heights of the upper offsets are strictly ordered by $t$, with derivative $1/N_y>0$ for the upward normal. The reflected offsets have the opposite strict order. Upper and lower offset regions are disjoint since their heights are respectively above $-.4$ and below $-.41$. All remaining offsets of the convex body are the corresponding portions of the nested $\partial(K+(.4+t)B)$ and lie outside the open horizontal disks. Their flat rim germs match those of the lids. Thus the complete normal tube of the assembled reference is injective up to radius .4.

The diameter follows from the same coefficients without a numerical height integration:
$$
 Y(s)^2\le\frac{1-s}{2}\int_s^1-e^{h(u)}h'(u)\,du
       =\frac{(1-s)(e^{h(s)}-1)}{2}.
$$
This is Cauchy–Schwarz after dropping the nonpositive term $-u p(u)^2$ under the square root. Consequently $Y\le\sqrt{7/4}$ because $e^{3/2}<9/2$. The horizontal radius increases from zero to one. Both graphs lie in the ball of radius $\sqrt{1+(.405+\sqrt{7/4})^2}$ about the midplane center. The fixed side lies in the smaller ball of radius $\sqrt{1.001^2+.005^2}+.4$. Hence the initial diameter is less than 3.994 and these exact closed references all satisfy $\operatorname{reach}\ge.4>.1D_0$. Each such reference is stationary and has zero marked amplitude. Its use is to fit a physically admissible full comparison metric while independently changing the actual noncircular physical lid and its material chart.

