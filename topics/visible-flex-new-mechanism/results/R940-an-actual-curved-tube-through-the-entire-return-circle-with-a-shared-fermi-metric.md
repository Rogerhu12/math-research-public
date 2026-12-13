# An actual curved tube through the entire return circle with a shared Fermi metric

**Proved.** For every pitch $-.245\le h\le1.557$ take the original centerline $X(w)$ at screw coordinate zero, its outward normal $N(w)$, and $C_-=X-.87N$ of [the revised screw](./R940-a-complete-rolling-meridian-on-the-moving-screw-forms-a-punctured-torus-with-an-embedded-compressing-disk.md). Let $w_*=121\pi/48$. The actual curved axis
$$
                 \gamma(w)=C_-(w)-.03N(w_*)
$$
carries a circular tube of radius $a=.90$, with **all** angular coordinates and signed axis arc length $|s|\le.99$ about $w_*$. As a compact annulus with boundary it has reach at least $.87$, and the full two orders of the opposite ball inequalities hold. Its central circle is exactly the return circle with the previous exterior normals.

In the same tube there is a full band with geodesic transverse length $.00990$, a fixed metric and whole-pitch, whole-material relative Gram error below $.96$ ppm. The band keeps the two-sided rolling estimates with the surface normal. There is real change in Gaussian curvature at its marked initial circle. This is a moving part with boundary. The estimates on the long tube concern its own feet. They do not glue its full width to the intersecting screw strip or prove a fixed-input descent to zero for this band.

## Actual curvature over the full interval

Use [the directed second-jet calculation](../scripts/r940_curvature_of_the_true_inner_center_spine_and_a_tube_through_the_return_circle.js) with [the prescribed rational profile and frequency proof](../scripts/r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js). Run the former with Node. The following are outward bounds, with $T=\gamma'/v$, $v=|\gamma'|$, $J=T\times N$, and $s$ increasing with $w$. The two frame components are $U=T_s\cdot N$, $V=T_s\cdot J$, and $\tau=N_s\cdot J$. The normal $N$ is perpendicular to $C_-'$.

|Window half-width in $w$|Boxes|$v$|$\lVert T_s\rVert$|$U$|$V$|$\tau$|
|---|---:|---|---|---|---|---|
|$\le .2$|8400|$(4.969,5.917)$|$<.298$|$(.194,.280)$|$(-.113,.056)$|$(-.128,.032)$|
|$\le .0014$|4480|$(5.557,5.774)$|$<.262$|$(.21976,.26020)$|$(-.02138,-.01761)$|$(-.101,.101)$|

For reproducibility write $g=\sqrt{j^2-h^2}$, $r=g/\omega$, $K_0=j'^2+(Z'_0)^2$. On these windows the unshifted meridian has
$$
 Z'=-\sqrt{(j^2/g^2)(K_0-r'^2)},\quad U_{\rm az}'=-hZ'/j^2,\qquad
 N=\frac{(g Z',h r',-g r')}{j\sqrt{K_0}}
$$
in the cylindrical basis. The negative square root follows from the certified sign of $\sin((w-w_{\max})/2)$. The actual angle rate is $\Omega=\omega(L'+U_{\rm az}')$ and the height rate is $Z'+h(L'+U_{\rm az}')$. The script differentiates the displayed scalar expressions as interval triples of value, first and second derivative, including the factor two in the product rule. Add $\Omega e_z\times$ to componentwise differentiation for rotating vectors at each derivative. The constant translation of the axis contributes zero. On the two sides of zero pitch separately enclose the maximizing argument and frequency by their endpoint hulls, using the monotonicity in $|h|$ of the certified branch. The broad window uses 12 and 72 pitch bins by 100 latitude bins. The narrow one uses 80 and 480 by 8. In particular $.2(4.969)>.99$ on each side. The endpoint values of $U(w_*)$ belong to $(.25900,.25901)$ and $(.22244,.22245)$ respectively.

## Reach including the ends

For $s\ne t$ write $l=|s-t|$. For any normal $d\perp T(s)$ of unit length and $0\le b\le1.77$, the vector $\gamma(t)-\gamma(s)-bd$ has component along $\operatorname{sgn}(t-s)T(t)$ at least
$$
               l\{\cos(.298\cdot1.98)-1.77\cdot .298\}>0 .
$$
Indeed integrate the unit tangents and use $|T(t)-T(s)|\le.298l$. Thus every such point of the normal disk has its unique nearest axis point at $s$, by differentiation of squared distance along the axis. This gives injection of the tube. Its parallel frame expression below gives regularity. Its positive and negative centers have distances $1.77$ and $.03$ from the same compact axis. The distance function is one-Lipschitz, giving separation at least $1.74$ between every pair of opposite centers, and at least $.87$ from each center to every surface point. Either order is covered. Ordinary ball inequalities for both signs follow.

At an end the outward unit conormal is $\pm T(s)$, pointing away from the segment. By the very same component bound with $s,t$ interchanged, its dot product with every chord starting at that end is nonpositive. A unit proximal normal at the boundary is the sum of an outward conormal with nonnegative coefficient and a surface normal with coefficient of modulus at most one. The latter satisfies the absolute chord bound $|\nu\cdot D|\le |D|^2/(2\cdot .87)$ for any chord $D$ starting at its point by the two balls. Thus the one-sided upper bound holds for every unit proximal normal, boundary included. Two nearest points at positive distance less than $.87$ would violate it by expansion of the equal squared distances.

## Geodesic coordinates through the marked circle

Transport the initial $N_*,J_*$ along $\gamma$ by normal parallel transport. Write $d(s,\theta)$ for the parallel transport of $N_*\cos\theta+J_*\sin\theta$. The tube position $\gamma(s)+a d(s,\theta)$ has metric and Gauss curvature
$$
       \lambda^2 ds^2+a^2d\theta^2,\qquad
       \lambda=1-aD,\quad D=T_s\cdot d,\qquad
       K=-D/(a\lambda).
$$
These follow from $d_s=-DT$ or by differentiating the diagonal metric. At $s=0$ the circle is a geodesic since the angular coefficient is constant. Let $y$ be signed unit-speed geodesic distance starting in direction $T(0)$ at circle label $\alpha$. In Fermi coordinates the metric is $dy^2+a^2 H(y,\alpha)^2d\alpha^2$ with $H(0)=1$, $H_y(0)=0$, $H_{yy}=-KH$. This follows from the orthogonal Jacobi equation for the variation in $\alpha$.

Up to $|y|\le .00495$, one has
$$
 |s|\le .00495/.7642<.00648,\qquad
 |\theta-\alpha|\le .262\,y^2/(2a\cdot .7642)<.00000467 .
$$
Indeed the narrow window gives $\lambda\ge .7642$, and extends for axis length at least $.0014(5.557)>.00777$ on each side. The geodesic equation for $z=a\,d\theta/dy$ gives $|z'|\le .262/.7642$ since $|\lambda_\theta|\le a\cdot .262$. These estimates hold up to first exit and preclude exit. There is no chart overlap. For example continue each trajectory to $|s|=.0065$ in its respective direction. Up to this stop or $|y|=.009$ the same estimates give $ds/dy=\sqrt{1-z^2}/\lambda>.80$, so the stop is attained. The bound $|K|<.382$ and two integrations give $|H-1|\le .382 y^2/(2-.382y^2)$ on this extension. At each fixed $s$ the angle map from $\alpha$ is therefore locally invertible by the nonzero Jacobi determinant and $ds/dy>0$. Its degree is one by continuation from $s=0$. It is globally one-to-one.

## The fixed form

Set
$$
    D_* = .240\cos\alpha-.0195\sin\alpha,\quad
    K_*=-D_*/(a(1-aD_*)),\qquad
    g=dy^2+a^2(1-K_*y^2/2)^2d\alpha^2 .
$$
The frame $(N,J)$ differs from the parallel frame by an angle bounded by $.101|s|$. Thus the component bounds give
$$
 |D-D_*|\le \sqrt{.02024^2+.00189^2}
                +.262(.101\cdot .00648+.00000467)<.02052 .
$$
The derivative of $-D/(a(1-aD))$ has magnitude at most $1/(.9\cdot.7642^2)$, so $|K-K_*|<.03905$. Now $H$ differs from $1-K_*y^2/2$ by at most
$$
              \frac{y^2}{2}\left(.03905+.382\frac{.382 y^2}{2-.382y^2}\right).
$$
Squaring the relative ratio at $|y|\le.00495$ gives error less than $9.60\,10^{-7}$. The other eigenvalue is identically one. This uses the same material rectangle with the angular ends identified at every pitch, including zero. The signed root, parallel frame and geodesic equations depend smoothly on pitch on the window. All spatial jets through order two vary continuously there.

Finally at $\alpha=0,y=0$ the distinct endpoint intervals for $U$ above give distinct Gauss curvatures. In particular for these very registrations and two fixed physical end bands no refinement of evaluation alone can tend to an exact common metric. An actual change in the geometry or in what is kept fixed on the tube will be needed for that objective.
