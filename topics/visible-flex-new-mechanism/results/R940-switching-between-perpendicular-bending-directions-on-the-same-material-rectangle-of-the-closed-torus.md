# Switching bending directions on a whole rectangle while retaining the global material area form

**Proved with a finite enclosure.** A new closed torus motion has
$$
 D_0<9.996,\qquad \operatorname{reach}\ge1.0005,\qquad
 \delta_{\rm mat}>3.003,\qquad\delta_{\rm E}>1.046.
$$
Every material area element stays fixed. The part with the **same full metric** has area greater than $90.89$, including the two moving curvature signs and the old transverse distance chart. On the same $1$ by $.8$ rectangle of each $x$ arm the curvature first acts along one material coordinate, vanishes, and then acts along the perpendicular coordinate. The full intrinsic distances of all pairs within the rectangle are exactly constant throughout the motion.

Changing the physical disks is necessary here. On the [previous equal-area surfaces](R940-a-fixed-area-form-at-every-material-point-of-the-closed-large-motion-torus.md) with the prescribed arm and waist correspondence, one pair in that rectangle forces common metric error **above ten parts per million**. The new support plane removes this obstruction. The eight remaining disks still have unknown shear.

## A discrepancy that survives the old area adjustment

Use the notation of the [two-parameter solid](R940-a-full-curved-face-parameter-on-a-closed-rolling-torus-with-the-wide-material-crossings.md), $s=1.001$, $C=2.012$, $a=a_x$, $b=a_y$. Write $u$ for the core transverse tip width at $x=a$ and $\sigma$ for meridian arclength from the waist on the $x$ arm. Take one label at $\sigma=.49$ on the center of this arm and one at height zero on the waist, arclength $.39$ from the positive $x$ tip toward positive $y$. These labels are retained in the common metric part of the previous motion. Work first on the surfaces before smoothing.

At the initial state the two labels have distance at most
$$
 L=\sqrt{.49^2+.39^2}=\sqrt{.3922}.
$$
Indeed the entire strip $0\le\sigma\le.50$ with transverse distance up to $.40$ lies in the extruded axial chart, as checked below. The diagonal in those flat coordinates has the stated length.

At the terminal state $a=5.044$, $h_x=.635$, $h_y=.67$, $m=.52$, $.16\le d\le.21$ and $.01354<u<.01355$ by substitution. Suppose a path joining the labels has length
$$
 \ell\le L\sqrt{(1+10^{-5})/(1-10^{-5})}<.627.
$$
Its height $z$ satisfies $|z|<.56$ by the total vertical variation and endpoint heights $.49,0$. Its first coordinate exceeds $5.4$ by the distance from the arm point. At each visited height the horizontal core contains the whole waist polygon apart from the fixed hole, since both rises are still vertical and $d>0$. Thus every point of the path projects horizontally to the exterior or boundary of the waist polygon enlarged by $s$. Indeed any horizontal distance below $s$ to the waist polygon gives the same upper bound to the core, with the nearest point necessarily outside the hole by the first coordinate bound. This would contradict being on the parallel surface.

Write $w$ for the lifted arclength of nearest projection to this enlarged convex waist, from the positive $x$ tip, and $\delta$ for the outward horizontal distance to it. The length in $(w,z,\delta)$ is at most the original length. In each straight or rounded part this follows from the horizontal length element
$$
 (1+\kappa\delta)^2\,dw^2+d\delta^2,\qquad\kappa\ge0.
$$
The same inequality holds at joins by continuity on the pieces, or by the Lipschitz projection and the formula almost everywhere along the path. There can be no full turn since the length is below $.627$. Thus the endpoints in these coordinates are $(0,.49,0)$ and $(.39,0,0)$.

At any intervening point the Euclidean distance $h$ in these coordinates to the **line** of the two endpoints satisfies $\ell^2\ge L^2+4h^2$ by the two segment lengths, minimized at the midpoint for fixed $h$. At a crossing of $w=.14$ it follows that
$$
 \delta\le h<.00141,\qquad
 \left|z-.49(1-.14/.39)\right|\le hL/.39,\qquad z>.311 .
$$
The waist projection is on the radius-$s$ arc about $(a,u)$, with normal angle $\theta=(.14-u)/s$ and $\sin\theta>.125$. The old solid at this height contains
$$
 (a,u+\Delta,z),\qquad \Delta=.0136 .
$$
The first oblique plane permits up to $.016$ extra transverse width at $x=a$, and the second permits at least $.16(.311-.015)^2>\Delta$. Both axial constraints hold. Consequently
$$
 s^2\le(s+\delta)^2-2(s+\delta)\Delta\sin\theta+\Delta^2,
 \qquad
 \delta\ge\Delta\sin\theta-\frac{\Delta^2}{s+\sqrt{s^2-\Delta^2}}>.00160,
$$
a contradiction.

This obstruction applies uniformly for sufficiently small smoothing and area correction amplitudes and sufficiently high bending frequency in the previous construction. Otherwise take a sequence tending to the original parallel surfaces, choose convergent endpoint parameters in their compact intervals, and pass to a uniformly convergent subsequence of constant-speed terminal paths. The initial diagonals have lengths tending to $L$ by local $C^1$ convergence. The terminal limit on the actual parallel surface has length at most the displayed bound by lower semicontinuity, which has just been excluded. The material area correction fixes both labels. The intrinsic distance ratio required by any common metric with relative error at most $10^{-5}$ is therefore impossible for these old surfaces and labels.

## A physical change allowing a flat switch

Keep the entire family of parameters $t,d$, the core and the diagonal
$$
 m x+y\le c+d(z-.015)_+^2
$$
in absolute coordinates. Change only the other oblique inequality. Use
$$
 f(t)=\min(1,\max(0,(t-.82)/.03)),\qquad
 k_*=(1-f)k+.60 f,\qquad
 U_*=(1-f)(X_x+.005)+f(a+.60u)
$$
and impose
$$
 x+k_*y\le U_*. \tag{1}
$$
Here $k$ is the original coefficient $(X_x+.005-a)/(u+.016)$. For $t\ge.82$ one has $d>0$ and $m<.65$. The new endpoint plane $x+.60y=a+.60u$ passes through the waist vertex $(a,u)$. It supports the entire waist polygon obtained from the two axial and diagonal cuts, since $.60m<1$. Thus the exact waist length and shape are unchanged throughout. At the final stage the extra plane is redundant on the waist but active along a vertical segment through the vertex.

The earlier signed rolling-ball estimates persist. To detail the only changes, for $t\ge.82$ one has $Z_x<Z_y$ by the tests below, so $x$ rise against $y$ slope is impossible. The opposite order used the unchanged diagonal alone. The exclusion of a diagonal contact at an $x$ rise of angle $v$ used positivity of
$$
 (1-km)C(1-\cos v)+kd(z-.015)_+^2-.016 k .
$$
With (1) the corresponding expression is its convex combination with
$$
 (1-.60m)C(1-\cos v)+.60 d(z-.015)_+^2,
$$
strictly positive for the new times at $v>0$. It is also strictly positive at $v=0$ at the end of the straight rise. On the straight rise simultaneous diagonal contact still forces $d(z-.015)_+^2\le.016$, since the new plane at $x=a$ gives even less room. Thus every previous contact exclusion or signed dot product test still applies. Supporting normals of (1) are horizontal with nonnegative components in this octant, so the estimates on all combinations of normals hold unchanged. The lower cap and other quadrants are reflections.

For the old meridian widths when $t\ge.82$ it suffices to check just $x+.60 y\le a+.60u$ in addition to the old estimates. On the $x$ chart at transverse widths up to $.010$ use
$$
 .60(u-.010)>X_x-a,
$$
also covering the free bump neighborhood in the area correction. For larger prescribed widths the shoulder distance $j$ has $j<1.59$ and the core radius is bounded by $A+j$, $A=2.0142$. Then
$$
 x+.60 y\le A+j+.60\min(1.780-.47j,3.79-2.39j)<3.9<a
$$
by testing the two endpoints and the intersection. On the $y$ chart the transverse distance is at most $1.184$ and the axial radius at most $b+C<4.37$, so the new plane is again strictly clear. These width tests include the tips of the stationary shoulder polygon and leave room for the same blends. Initial size is unchanged. The core and its distance-$s$ level therefore have the same whole-family rolling and topology conclusions as before.

## Two bending directions on the same material rectangle

Write $w$ for signed waist arclength from the chosen $x$ tip, $\sigma$ for signed meridian arclength from the waist. Consider the full rectangle
$$
 |\sigma|\le.50,\qquad |w|\le.40 . \tag{2}
$$

For $t\le.85$ the surface in a slightly larger chart is the extrusion of the $x$ meridian with transverse distance $w$. Indeed for $|\sigma|\le.501$ the core angle on the rise is at most
$$
 \alpha=\max(0,(.501-h_x)/(C-s))<\beta_x.
$$
The core foot has first coordinate at most $a+B$, height at most $Z'$, with
$$
 B=C(1-\cos\alpha),\qquad Z'=h_x+C\sin\alpha .
$$
For all transverse distances at most $.401$ the extra clearance tests are
$$
 u-m B+\min(0,d)(Z')^2>.401,\quad
 X_x-a+.005-k(.401)>B,
$$
and when $t\ge.82$ also $.60(u-.401)>B$. Since $y<.402<A$ these suffice. The waist itself is straight in these coordinates and the chart metric is $d\sigma^2+dw^2$.

For $t\ge.85$ we have $h_x>.54$, $h_y>.61$. At heights up to $.501$ in absolute value the vertical line at the vertex $(a,u)$ remains in the core. Here we mean the entire portion of that line between these heights. The axial and new supporting planes are both active, so the level at distance $s$ contains the vertical extrusion of the rounded arc from normal angle $0$ to $\arctan(.60)$. This follows also by using the horizontal normal combinations in the rolling estimate. The straight waist segment before the vertex persists since the entire part at $x=a$, $0\le y\le u$ stays in the core. This describes (2) and an open neighborhood since $s\arctan(.60)>.53$. The material parametrization now uses the waist curve and translates it vertically by $\sigma$. Its metric is again $d\sigma^2+dw^2$.

The two prescriptions agree continuously. In a short time interval ending at $.85$ both the axial profile and the waist are straight throughout the slightly enlarged rectangle, by the strict bounds at $.85$. At the switch the same strict bounds on the straight pieces persist. Use the extruded smoothed meridian on the first interval and the extruded smoothed waist on the second. Straight pieces on a slightly smaller rectangle remain straight under the symmetric angle smoothings, with their common axial intercept. They fit the earlier waist and arm prescriptions, and their overlaps have the needed strict buffers. Extend by the same signed distance blending and material identification as in the [closed rolling construction](R940-a-smooth-closed-rolling-torus-keeps-the-inner-shoulders-both-waists-and-four-complete-through-arms-exactly-isometric.md). The moving curvature patches and the bumps used for area correction are away from (2). In particular the smoothing can keep (2) and its neighborhood exact.

Early on the curvature along $\sigma$ is nonzero on the circular rise while the curvature along $w$ is zero. Late on the curvature along $w$ is nonzero over the rounded part of the waist while the other is zero. There is a common open subset with both these endpoint behaviors, for instance near $\sigma=.30,w=.25$. The diagonal of (2) is shorter than $\pi(1.0005)$, so the [short geodesic energy inequality](R940-a-whole-short-distance-chart-replaces-the-obstructed-transverse-shoulder-and-the-exact-metric-exceeds-89-square-units.md#exact-intrinsic-distances-across-the-former-gap) gives the Euclidean coordinate distance as the actual full intrinsic distance between every two points there.

Compared with the previous area bound the newly exact portions add
$$
 8(.50-.006)(.40-.009)>1.545 .
$$
This counts both ends of the $x$ axis and both signs of each variable, excluding the old belt and the old narrow crossing. Each new rectangle enlarges the corner of the prescribed region along these two strips. The free parts are still eight disks. Starting with the strict bound $89.35$ leaves more than $90.89$ after arbitrarily small insets for the area correction collars.

## All-time area and finite checks

The [area proof and adjustment](R940-a-fixed-area-form-at-every-material-point-of-the-closed-large-motion-torus.md) apply with the new coefficients $(k_*,U_*)$. The horizontal line order and the four formulas for the widths still apply. In particular up to height $.015$ a persistent equality at $(a,u)$ when $f=1$ simply splits the same horizontal normal arc. The factor $1/(m(1-k_*m))$ used in derivative estimates stays below four, since the enclosure checks $m>.44,\ 1-k_*m>.58$.

Run [the switch checker](../scripts/r940_switch_the_bending_direction_on_one_material_rectangle_of_the_rolling_torus.js) at `90d032a15336497a4fc31fad552525bcdc4beac3` with no arguments under Node. The [area module](../scripts/r940_enclose_the_area_on_both_physical_edges_of_the_moving_rolling_torus.js) at `375707c631530e53ab8354cd7852beb38d79e9f2` takes the optional changing plane as input. The V8 run gave SHA-256 `857ad39d348052f672bb623fa60f278cc8ceac95bd23066d9fac4bc710cf65cf` for the single JSON line with LF.

The width tests take 8192 dyadic time intervals, including both applicable checks on intervals containing a breakpoint. The parameter enclosures are the earlier padded bounds. For the extra plane use the upper crest increment $C(1-\cos\beta_x)$ at upper angle. For the new rectangle use upper $\alpha$, upper $B,Z'$ from the upper height and this angle, and lower $X_x-a$ from the lower root. The returned strict margins are above

| Test | Margin |
|---|---:|
| Rise end angle beyond $\alpha$ | $.32545$ |
| Diagonal on early rectangle | $.01571$ |
| Original plane on early rectangle | $.00798$ |
| New plane on early rectangle when used | $.00942$ |
| Positive $d$ for $t\ge.82$ | $.00896$ |
| New plane at crest for width $.010$ | $.001344$ |
| $Z_y-Z_x$ for $t\ge.82$ | $.65425$ |
| Late vertical height above $.501$ | $.04106$ |

The angle functions use the sine and cosine recurrences of the preceding checks. The new operations on these padded bounds have errors below $10^{-10}$ by the same degree bounds and fewer than 50 additional operations on quantities of magnitude below ten with denominator $C-s>1$. The table entries are rounded down beyond this error. For area take the full old check through $.82$, then check both new boundaries on $[3358/4096,1]$ starting with step $1/4096$. Form $k_*,U_*$ by adding the interval fraction times the coefficient differences to the old coefficients. The fraction is monotone and its endpoint rounding is covered by the original $10^{-13}$ expansion after division by $.03$. The height integration, derivative bounds and outward arithmetic are otherwise unchanged. With 1526 accepted time intervals and 300533 height panels, the new ranges give
$$
 I(t,d_-(t))<30.830293,\qquad I(t,d_+(t))>31.075963
$$
on that final interval. Thus the target $31.065$ is still strictly bracketed everywhere. Smooth equivariantly and use the same polygonal parameter crossing, mirrored local area bumps, then area transport supported in the eight disks. The left and right sides of the crossing are the true initial and terminal shapes, so the two displacement bounds persist for the same closed moving surface.
