# Negative Gaussian curvature required of a thick, macroscopically moving sphere

Let $\mathcal N(S)=\int_S\max(0,-K)\,dA$. A quantitative lower bound holds for the new mirror-cap design under its single outward excursion hypothesis. The numerical bound concerns their whole Gaussian curvature budget. A circle action or a nonround closed cap has not been constructed by this argument.

## Directional budget of a physical mirror sphere

Let a $C^2$ embedded sphere be divided by its horizontal mirror into upper and lower disks, with common equatorial curve $C\subset\{z=0\}$. Write $h_0(\theta)=\max_{C}X_h\cdot n_\theta$, $n_\theta=(\cos\theta,\sin\theta)$, and set
$
 b(\theta)=\sup_{(y,z)\in S,\ z>0}\frac{(y\cdot n_\theta-h_0(\theta))_+}{z}.
$
Then
$
 \mathcal N(S)\ \ge\ \int_0^{2\pi}\frac{b(\theta)}{\sqrt{1+b(\theta)^2}}\,d\theta. \tag{1}
$
The value at $b=\infty$ is one. For a tilted direction $v=(\cos\lambda\,n_\theta,\sin\lambda)$ with $|\tan\lambda|<b(\theta)$, choose an upper point and its lower reflection whose two heights exceed the maximum of $v\cdot X$ on $C$. They are in different components of that open superlevel set. Almost all such directions give a Morse height function: the Gauss map is $C^1$ and almost every $v,-v$ are regular values by equal-dimensional Sard. There are at least two local maxima, at least one minimum and, by the Morse Euler identity on a sphere, at least one saddle. The area formula for $N:S\to S^2$, counting both normal signs, says the integral of the number of saddles over directions is $2\mathcal N(S)$. Integration of $\cos\lambda\,d\lambda\,d\theta$ gives (1). This uses the [earlier mirrored saddle-area argument](R730-all-collar-chords-and-the-negative-Gauss-area-of-a-mirrored-cylinder-cap.md) and [the material separating-circle estimate](R938-a-separating-circle-and-a-marked-segment-under-an-intrinsic-negative-curvature-budget.md). In (1) the winning upper point can vary with every azimuth.

## Equal meridian lengths require outward travel on the short axis

Assume the two other coordinate mirrors, genuine vertical quarter-phase intrinsic circle, two poles $(0,0,\pm H)$, simple central equator, and physical waist extrema $(\pm A,0,0),(0,\pm B,0)$, $A>B>0$. The whole equatorial waist need only have upward vertical initial meridian tangent for this argument. The two pole-to-waist mirror meridians have the same true length $L$: they are interchanged by the intrinsic quarter-turn. The [global three-mirror criterion](three-mirrors-select-the-only-conformal-waist-circle-and-preserve-four-true-material-marks.md) fixes this registration. At the pole each such meridian has horizontal tangent pointing inward. Assume reach is at least $r$; each mirror meridian is both a planar curve and a surface geodesic, so its true plane curvature has absolute value at most $1/r$. The two poles are opposite normal endpoints, giving $H\ge r$ by the ordered normal-ball inequality. In what follows $A\ge r$.

Measure the tangent angle in a vertical meridional plane from the inward horizontal axis toward the upward vertical. For a fixed $0\le\varphi\le\pi/2$, project the long-axis meridian onto the direction of angle $\varphi$. Subtracting projected length from length gives $\int(1-\cos(\theta-\varphi))\,ds$. Since $|d\theta|\le ds/r$, this is at least $r$ times the smaller angular integral between the two endpoint tangents. The direct quadrant contributes $\pi/2-\sin\varphi-\cos\varphi$; the complementary arc contributes more, and any lifted tangent history has at least the smaller weighted variation. Maximizing the resulting projection bound gives
$
 L\ge \sqrt{(A-r)^2+(H-r)^2}+\pi r/2. \tag{2}
$
For the short-axis curve with coordinates $(y,z)$, define $V$ as total *outward* $y$-travel and $W$ as total *downward* $z$-travel. Its Manhattan length is $B+H+2(V+W)$. Its excess over true length is $\int(|\cos\theta|+|\sin\theta|-1)\,ds$. The integrand is nonnegative, has the same integral $2-\pi/2$ over every quadrant, and the endpoint tangents force at least one quadrant's worth. Consequently
$
 2(V+W)\ge\sqrt{(A-r)^2+(H-r)^2}+2r-B-H. \tag{3}
$
No monotonicity is used in (2) or (3).

For either the [finite J12 waist](a-finite-turning-angle-waist-for-a-thick-whole-sphere-with-a-rotational-polar-marker.md) or the [broad plateau waist](a-broad-turning-mass-plateau-supports-the-entire-marked-quarter-phase-with-both-poles-free.md), use the established $A-B>.93,\ A\le .36+.32\pi<1.366,\ \rho(\theta)\le12$, where $\rho=h_0+h_0''$ is the planar curvature radius. Require $D\le3.10$ and reach $\ge D/10$, and put $r=D/10$. We have $H\le D/2$ by the opposite poles. The right side of (3) decreases with $H$. At $H=D/2$, the Euclidean norm is at least the sum of its two nonnegative components divided by $\sqrt2$. It follows that
$
 2(V+W)\ge (A-B)-(1-1/\sqrt2)(A+.3D)>.256. \tag{4}
$
For example $1-1/\sqrt2<.293$ and $.93-.293(1.366+.93)>.256$. These estimates use the plane $z=0$, so they apply to the actual flat half-height $.01$; they require no quarter-unit flat collar.

## A single outward excursion costs more than .031 in negative Gaussian area

If $z$ is nondecreasing on the short meridian and $y$ first increases from $B$ and then decreases to zero, (4) supplies a point $(0,y,z)$ with $y>B+.128$ and $0<z\le H\le1.55$. In the outward normal angular coordinate put $\alpha=\theta-\pi/2$. The waist radius upper bound and $h_0'(\pi/2)=0$ give, by the variation-of-constants formula for $h_0''+h_0=\rho$,
$
 h_0(\pi/2+\alpha)\le B\cos\alpha+12(1-\cos\alpha)
 \qquad (|\alpha|\le .14).
$
Thus the excess horizontal support supplied by the chosen point is greater than $f(\alpha)=.128-12.128\,\alpha^2/2$, positive over the indicated interval. The same holds around the opposite minor axis by reflection. For $0\le f\le.128$, $f/\sqrt{1.55^2+f^2}\ge f/1.56$. Applying (1) on these two angular windows yields the strict lower bound
$
 \mathcal N(S)>
 \frac4{1.56}\left(.14\cdot.128-\frac{12.128\, (.14)^3}{6}\right)>.031. \tag{5}
$
The test uses four mirror-related physical points and the continuous equatorial support. In particular it does not assume that off-meridian upper levels are planar.

Here are two precise ways to obtain the excursion hypothesis.

* If all horizontal sections are given by a strictly convex sectional support $h(\theta,z)$, the meridian height is its global coordinate. Along the short axis $y=h(\pi/2,z)$. The [support curvature identity](whole-horizontal-support-shapes-with-a-convex-reach-constraint-and-their-true-spherical-area.md) gives $K=-h_{zz}/[(h+h_{\theta\theta})(1+h_z^2)^2]$. Thus an initial nonpositive-curvature phase followed by a nonnegative-curvature phase gives the required single excursion, including flat intervals, as the initial slope is zero and $y$ ends at zero. Along the material mirror geodesic the meridian arclength parameter is increasing with $z$.
* One can drop all assumptions on horizontal sections for a strictly signed tail. After the optional initial flat cylinder suppose there is one open negative-curvature interval of meridian length $w<\pi r/2$, followed by $K>0$ throughout the open tail to the pole. Curvature may vanish at the sign transition and at the pole. The two rectangular material directions at a mirror are principal: reflection fixes the meridian tangent and reverses the other tangent. By continuity from the strictly convex waist curve, the angular normal curvature has its original convex sign on the whole first open negative interval; it cannot vanish there. Consequently the short meridian initially turns outward throughout this interval. The total outward turn is at most $w/r<\pi/2$, so its height continues to increase. Its signed curvature is nonzero and has a constant sign on the remaining positive interval. To determine that sign, orient the simple plane mirror section counterclockwise (from $(B,0)$ upward). Its total signed turn is $2\pi$. Reflection across the two coordinate axes maps the four successive arcs to one another while reversing both orientation conventions, so each has net positive turn $\pi/2$. Each reflection section is a single Jordan curve and each coordinate axis has just the two stated intercepts, as proved in [the flat-waist axis theorem](a-complete-flat-waist-fixes-the-only-possible-circle-axis-on-a-three-mirror-sphere.md). The final tail must therefore turn inward. The lifted tangent, which began upward and moved outward by less than $\pi/2$, increases monotonically to the inward horizontal direction. This gives exactly one outward excursion and nondecreasing height. Here a zero-curvature interval with uncontrolled signed shape in the middle of the tail is an additional case, not covered by this second assertion.

For the exact rotational metric $dt^2+p(t)^2du^2$, with $u$ of period $2\pi$ and mirror-symmetric caps, $\mathcal N=4\pi\int(p'')_+\,dt$ on one half. The new $p=1+t^4/64$ shoulder through $t=.327$ contributes $4\pi (.327)^3/16<.0275$ on both halves. Inequality (5) requires total negative area greater than .031 for an exact complete cap of the stated diameter and excursion type. Its later material must supply the difference; a smooth change of sign necessarily extends the negative phase past a quartic endpoint with $p''>0$. For the strictly signed case, the length condition is on the whole negative interval, including this transition. A second negative interval may instead permit outward variation after prior inward travel, changing the hypotheses of (5). Increasing the curvature budget does not by itself construct the cap. An embedding without these mirrors, a different diameter window, or multiple height folds is a different geometric design.
