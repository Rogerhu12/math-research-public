# Equal-length meridians on one physical sphere

Consider the upper half of an embedded marked sphere $Y(t,u)$, with waist $t=0$, pole $t=T$ and longitude $u$ periodic. In these coordinates suppose $Y$ is $C^2$ up to the two boundary circles of the parameter cylinder, $|Y_t|>0$ even at $T$, and $Y(T,u)$ is the single polar point. The statement also applies to an annulus with two ordinary end circles. The conclusion concerns a physical change followed by one coordinate change. Neither change uses an independent collection of metrics.

### A convex scalar equation at every longitude

Choose a $C^2$ scalar $f(t,u)$ supported in the free region, away from both ends, and set $V=fY$. With the base meridian tangent $\mathcal T=Y_t/|Y_t|$ and its physical arc length $\ell$, assume

$$
d(u)=\int_0^T\mathcal T\cdot V_t\,dt
=-\int f\,Y\cdot\frac{d\mathcal T}{d\ell}\,d\ell\ge d_*>0.
$$

For example, take a smooth cutoff $\chi\ge0$ supported inside the free region. If every meridian has $\int\chi(Y\cdot d\mathcal T/d\ell)^2\,d\ell>0$, the minimum of these integrals is positive by compactness. A sufficiently close uniform smooth approximation to $-Y\cdot d\mathcal T/d\ell$, multiplied by $\chi$, supplies $f$. When the position and the free region respect the prescribed mirrors, average this approximation under the reflections. On meridians away from the mirror axes the curvature vector in this test includes its tangential component.

Define $\mathcal L(u,a)=\int_0^T|Y_t+aV_t|\,dt$, $\Lambda=\max_u\mathcal L(u,0)$, and $A=(\Lambda-\min_u\mathcal L(u,0))/d_*$. Assume $|Y_t+aV_t|>0$ throughout $0\le a\le A$. The bound $\inf |Y_t|>A\sup |V_t|$ suffices. If the position is a radial graph whose direction map is regular along each meridian, positivity of $1+af$ also suffices on the support. Norm convexity gives $\partial_a\mathcal L(u,a)\ge d(u)$ and
$\mathcal L(u,A)\ge\mathcal L(u,0)+Ad(u)\ge\Lambda$. Thus a unique $a(u)\in[0,A]$ gives $\mathcal L(u,a(u))=\Lambda$, including exactly zero on initially longest meridians. Put $Z=Y+a(u)V$. It agrees with the original position on every protected open set where $f=0$. If the whole original position is a radial graph about the same origin and $1+a(u)f>0$, the new position is an embedded radial graph on the same sphere.

Here $a$ is $C^2$ for a $C^2$ position. The following identity also applies to any partial arc $[0,t]$. For $X=Y+aV$ at fixed $a$ and $\tau=X_t/|X_t|$, its length has second angular derivative

$$
[\tau\cdot X_{uu}]_0^t+
\int_0^t\left(\frac{|(I-\tau\tau^\top)X_{tu}|^2}{|X_t|}-\tau_t\cdot X_{uu}\right)dt'.
$$

For smooth $X$ this follows by integration by parts. $C^2$ approximation on the cylinder (or on its local extension) preserves the strict speed bound. Positions and the displayed integrals, together with the first derivatives, converge uniformly, giving the identity in $C^2$. Angular and $a$ derivatives together follow by the same parameter argument and polarization. The implicit function theorem now applies also at values $a=0,A$, by locally extending the regular integrand. On the root,

$$
a_u=-\mathcal L_u/\mathcal L_a,\qquad
a_{uu}=-(\mathcal L_{uu}+2\mathcal L_{ua}a_u+\mathcal L_{aa}a_u^2)/\mathcal L_a .
$$

These derivatives and the physical jets of $fY$ control the cost in $C^2$. Small $A$ alone need not preserve a curvature margin. In the special case where only two mirror arcs must be equalized, one may leave the longer arc untouched, choose the support near the shorter arc, and solve the single convex scalar equation with bound $(L_{\rm long}-L_{\rm short})/d_{\rm short}$. That assertion needs no positive response on the other meridians.

### A star-shaped sphere admits the correction without a response hypothesis

Assume the sphere is a positive radial graph about the origin and the direction map along each open meridian is regular. Suppose a band spanning all meridians lies entirely in the free region. Choose $f=\chi(t)\ge0$ supported there, with maximum one. Let $r_*=\min|Y|>0$, $L_{\max}=\max_u\mathcal L(u,0)$, and choose any $\Lambda>L_{\max}$. For each angle, the vector curve $V=\chi Y$ starts and ends at zero and attains magnitude at least $r_*$. Thus $\int|V_t|dt\ge2r_*$ and
$
\mathcal L(u,a)\ge 2ar_*-\mathcal L(u,0).
$
For $a\ge0$ the radial factor $1+a\chi$ stays positive and the meridian stays regular. Every angular equation has a positive root at most $A=(\Lambda+L_{\max})/(2r_*)$. At any such root convexity gives
$\mathcal L_a\ge(\Lambda-\mathcal L(u,0))/a\ge(\Lambda-L_{\max})/A>0$.
A positive root is consequently unique. The same implicit argument gives one $C^2$ function $a(u)$ and one embedded radial sphere agreeing with the old sphere outside the band. This unconditional geometric construction imposes equal meridian lengths; the size of the change and its two angular derivatives may cost the original reach or diameter reserve.

There is also a useful sufficient condition for the smaller target $\Lambda=L_{\max}$ of the first construction. Suppose the upper pole is at positive height on the vertical axis, with horizontal tangent plane, and the height function of the embedded sphere has negative definite Hessian there. At that point $Y\cdot d\mathcal T/d\ell$ is the pole height times the second derivative of height along a unit tangent. This is uniformly negative over the tangent directions. By continuity it remains negative on a small full regular annulus approaching the pole, provided the meridian speeds at the pole are nonzero. A nonnegative cutoff in any free such annulus provides $d_*>0$. If that annulus was required to retain a given donor position, one must either release it or verify the response on a different free band.

### A finite size test on the two actual axes

For the shorter and longer mirror arcs write $D_L=L_{\rm long}-L_{\rm short}>0$. Choose two smooth radial displacement fields $V_s,V_l$ supported away from the waist, pole and swept patch. Their supports miss the other mirror axis. Let $\partial_a\mathcal L_s(0)=b_s>0$ and $\partial_a\mathcal L_l(0)=-b_l<0$. Set amplitude limits $A_s,A_l\ge0$. Keep every meridian used below regular. On the longer arc a sufficient second-derivative bound is
$
C_l=\int\frac{|(V_l)_t|^2}{|Y_t|-A_l |(V_l)_t|}\,dt,
$
with positive denominator. Indeed the exact second derivative of the length integrand in $a$ is $|\Pi_{(Y_t+a(V_l)_t)^\perp}(V_l)_t|^2/|Y_t+a(V_l)_t|$. The longer length decreases throughout the amplitude interval if $A_l C_l<b_l$, and its decrease at $A_l$ is at least $b_l A_l-C_lA_l^2/2$. The shorter length increases by at least $b_s A_s$. Thus
$
D_L\le b_s A_s+b_l A_l-C_l A_l^2/2
$
guarantees that the two achievable intervals intersect, and the two scalar equations at any common value in their intersection have unique roots. The shorter-only version takes $A_l=0$ without the condition on $b_l$. One may use the actual integrals of the two convex lengths on each interval in place of these one-sided estimates. The amplitudes can obey an independent geometry budget.

Here is one sufficient geometry budget stated entirely on the original sphere. Let $g_0$ be its induced metric; let $R_0=\sup|Y|$, $\sigma_0=\inf Y\cdot N$ and $B_0=\sup|\kappa|$. Assume outward orientation and $\sigma_0>0$. For $j=0,1,2$ take
$
d_j=A_s\|\nabla^j V_s\|_\infty+A_l\|\nabla^j V_l\|_\infty ,
$
using $g_0$, its Levi-Civita connection and the Euclidean target connection. For the second derivative it suffices to use the supremum over unit quadratic directions. If $d_1<1$, every intermediate $Y'=Y+a_sV_s+a_lV_l$ is regular with induced metric at least $(1-d_1)^2g_0$. The outer normal $N'$ has tangential projection of norm at most $d_1$ onto the original tangent plane: apply $N'\cdot dY=-N'\cdot d(Y'-Y)$ to each $g_0$-unit direction. Along the straight homotopy its normal component stays positive, so $|N'-N|\le\eta(d_1)=\sqrt{2(1-\sqrt{1-d_1^2})}$. The old covariant Hessian of $Y$ in the ambient space is purely normal. Consequently all new principal curvatures have absolute value at most $(B_0+d_2)/(1-d_1)^2$ and
$
Y'\cdot N'\ge\sigma_0-d_0-R_0\eta(d_1),\qquad
\sup|Y'|\le R_0+d_0 .
$
In particular, assume for one $\rho>0$ that
$
\sigma_0-d_0-R_0\eta(d_1)>\rho,\quad
\rho(B_0+d_2)<(1-d_1)^2,\quad
2(R_0+d_0)\le 10\rho .
$
The maps $Y'+dN'$ for $|d|\le\rho$ have no focal points. Their supports are positive, so their radial projections are local diffeomorphisms of the closed material sphere onto the unit sphere, hence one-sheeted coverings. At fixed direction $\omega$ their radii increase with $d$, with derivative $1/(\omega\cdot N')>0$. Their material normal fibers are globally disjoint and $\operatorname{reach}(Y')\ge\rho\ge\operatorname{diam}(Y')/10$. A fixed macro witness of amplitude $m$ also retains its required fraction provided $m\ge .6(R_0+d_0)$ and its swept positions and marks are unchanged. These sufficient inequalities may be replaced by sharper checks directly on the actual root. For the full-angle root $a(u)$ use the bounds for the entire displacement $a(u)V$ and its two covariant derivatives, including the derivatives of $a$ given above.

### One metric component exact on the full angle

On $Z$ set $s(t,u)=\Lambda^{-1}\int_0^t|Z_t|\,dt'$ and retain the same angular label. The partial-arc identity gives $s\in C^2$ and $s_t>0$. Both ends are levels. On the cylinder this is a single coordinate diffeomorphism; in its coordinates $|\partial_s Z|^2=\Lambda^2$ **at every longitude**. A common change of $s$ can replace this constant by one fixed positive function of the new latitude.

For identity on a marked waist sector, it suffices that, on an open collar of that sector, the original speed $|Y_t(t,u)|$ be the same positive function of $t$ throughout the swept angular range. The correction has no support there. From the waist the integral defining $s$ is then independent of $u$ there. For an unchanged whole polar coordinate chart it suffices that the speed be independent of $u$ on its entire end collar. There one integrates backwards from the common value $\Lambda$. On each of these two collars use the inverse of its own common $s(t)$ as a reparametrization of $s$. After narrowing the end neighborhoods, these two increasing $C^2$ germs extend to one increasing $C^2$ diffeomorphism of the interval onto $[0,T]$. For instance, extend their positive first derivatives over arbitrarily short end pieces and interpolate positively in the interior with the prescribed remaining integral. The resulting coordinates agree with the old ones on both designated open sets and with the original polar smooth structure. Equatorial reflection gives a $C^2$ full-sphere chart if the original signed waist coordinates are regular and the correction is extended with that reflection: in particular, for the unnormalized signed arc length the speed of a reflected regular meridian is even. A common terminal change with the indicated waist germ preserves that reflection. Without the endpoint hypotheses the arc-length chart assertion is only on the parameter cylinder.

With the fractional arc-length parameter $s\in[0,1]$, let $F=Z_s\cdot Z_u$, $G=Z_u\cdot Z_u$, $J=(G-F^2/\Lambda^2)^{1/2}$. At regular circles choose the transverse surface unit vector in the direction of the perpendicular projection of $Z_u$. Write $k_g$ for the signed geodesic curvature of the meridian relative to this vector. Since $Z_s\cdot Z_{su}=\partial_u|Z_s|^2/2=0$,

$$
F_s=Z_{ss}\cdot Z_u=\Lambda^2 k_gJ .
$$

Thus if $F=0$ at the waist, any cross-term left by the physical correction is exactly the accumulated signed $k_gJ$. The equality of meridian lengths by itself neither removes it nor controls the angular range of $G$. For a quarter-phase family linked by longitude translation the two remaining entries must still fit the same positive metric on the full angle, throughout the range of phases. The radius field must preserve the material displacement, transported marks, diameter and reach margins in the actual new position. No numerical state is assumed to meet the response or geometry hypotheses here.

[Two-axis length and first variation](the-two-mirror-meridian-lengths-give-a-foliation-independent-metric-test-and-a-physical-shape-direction.md) · [One transported waist patch](four-axial-witnesses-and-one-transported-waist-patch-suffice-for-the-marked-radius-sphere.md)
