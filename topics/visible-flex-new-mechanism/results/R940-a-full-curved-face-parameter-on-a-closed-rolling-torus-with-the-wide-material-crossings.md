# A free curved face throughout the closed rolling torus motion

**Proved with a finite enclosure.** The [wide waist and moving shoulders](R940-a-whole-short-distance-chart-replaces-the-obstructed-transverse-shoulder-and-the-exact-metric-exceeds-89-square-units.md) can be retained while changing the physical interiors of the remaining disks over a whole interval at each time. Replace the sphere, vertical cylinder and both oblique cuts of the old core. One new face can curve in either direction in different parts of the motion. Simultaneous contacts with the two axial rises require a new estimate for combinations of exterior normals.

The resulting closed smooth torus has a continuous **two-parameter** realization. Take any path in the parameter region below from $t=0$ to $t=1$, allowing reversals along the way. All the bounds hold together for this path,
$$
 D_0<9.996,\qquad \operatorname{reach}\ge1.0005,\qquad
 \delta_{\rm mat}>3.003,\qquad \delta_{\rm E}>1.046.
$$
The entire family uses the same exact metric on the previously specified area above $89.35$, with the two moving curvature signs on more than $3.7$ units each, including the exact distances on the transverse rectangle. The new parameter serves to vary the area and geometry of the eight unresolved interiors. This result alone does not prescribe their area or metric.

## The two new faces

Use absolute coordinates $x,y,z$, $s=1.001$, $C=2.012$, $H=2.12$, $A=2.0142$, $P=5.55$ as before. Retain the inner hole and
$$
 z\le H,\qquad x\le g_x(z),\quad y\le g_y(z)
$$
of the [two-slab solid](R940-a-smooth-closed-rolling-torus-keeps-the-inner-shoulders-both-waists-and-four-complete-through-arms-exactly-isometric.md) with the updated rows
$$
\begin{array}{c|ccc}
 i & a_i & h_i & L_i\\ \hline
 x&2.04+3.004t&.015+.62t&4.04\\
 y&3.83-1.802t&.30+.37t&2.875 .
\end{array}
$$
Thus the rise extends vertically to height $h_i$ and turns outward on the core by angle $\beta_i$ at radius $C$. Put
$$
 X_i=a_i+C(1-\cos\beta_i),\qquad Z_i=h_i+C\sin\beta_i,
$$
$$
 h_i+C\beta_i+\sqrt{(X_i-A)^2+(H-Z_i)^2}=L_i .
$$
The rest is the slope $g_i=A+k_i(H-z)$ for $z\in[Z_i,H]$, $k_i=(X_i-A)/(H-Z_i)$. Use $a=a_x,b=a_y,X=X_x,Y=X_y$.

For the whole outer core impose only the following two further constraints
$$
 x+k y\le X+.005,\qquad m x+y\le c+d(z-.015)_+^2 . \tag{1}
$$
The parameters are
$$
 m=\min\{.445+5t,.83,1.22-.7t\},\quad
 e_*=(a+b-P)(1+m+\sqrt{1+m^2})/2,
$$
$$
 u=b-e_*,\qquad c=ma+u,\qquad k=\frac{X+.005-a}{u+.016}.
$$
Take $d$ in the interval $[d_-(t),d_+(t)]$ obtained by linear interpolation from the table
$$
\begin{array}{c|rr}
t&d_-&d_+\\ \hline
0&-.217&-.17\\
.002&-.27&-.16\\
.010&-.31&-.15\\
.077&-.27&-.09\\
.25&-.22&-.10\\
.40&-.19&-.08\\
.55&-.145&-.03\\
.70&-.065&.035\\
.80&-.005&.085\\
.90&.065&.145\\
1&.16&.21
\end{array}
$$

At height zero the second cut of (1) meets the axial rectangle on the two sides at tips of positive half-widths $u$ and $(c-b)/m$. The first cut has extra space $.016$ in transverse coordinate at $(a,u)$, and is inactive on this whole waist since $km<1$. By the right-triangle perimeter reduction from the [width calculation](R940-the-through-arms-and-fixed-shoulders-of-the-closed-rolling-torus-carry-more-than-84-square-units-of-one-exact-metric.md), the exact quarter perimeter is $P$. The waist is unchanged up to height $.015$. Each outer horizontal section is convex with both reflections. Each contains the full inner hole and its shoulder collar with room to spare. Indeed the two cuts leave the enlarged shoulder polygon at height $H$ and at zero by the width and tip tests below, with the following detail for positive $d$. In that case the diagonal at height zero must itself leave the polygon. The width check throughout uses the smaller bound $c+\min(0,d)(z-.015)_+^2$, so the tests at the shoulder already include this case. Use monotonicity in height of the right side and $g_i\ge A$.

## Simultaneous contacts

The verification below provides the strict inequalities used here throughout the parameter set. A point cannot be on two rises since
$$
 ma+b>c+\max(0,d)(H-.015)^2 .
$$
An $x$ rise against a $y$ slope would require $Z_x\ge Z_y$. In that case set $v=k k_y$. As in the earlier fixed plane comparison one has
$$
 g_x(z)+k(A+k_y(H-z))
 \ge a+k A+v(H-h_x)+C(1-\sqrt{1+v^2})>X+.005
$$
on the rise. One may first use lower values of $k,k_y$ in the left-hand expression. A $y$ rise against an $x$ slope requires $Z_y\ge Z_x$. In this case $m k_x>\tan\beta_y$, so the sum $m(A+k_x(H-z))+g_y(z)$ decreases along the $y$ rise. Its minimum at $Z_y$ obeys
$$
 m(A+k_x(H-Z_y))+Y>c+\max(0,d)(H-.015)^2 .
$$
This excludes the other order.

To handle a diagonal contact on the circular $x$ rise of angle $v$, put $l=z-.015=h_x+C\sin v-.015$. Such contact is impossible if
$$
 (1-km)C(1-\cos v)+kd l^2-.016 k>0. \tag{2}
$$
This follows by substituting equality of the second constraint of (1) into the first. The test is useful on the steep part of this rise.

## Exterior cones with two curved contributors

For a boundary point $P_0$ of the original solid, assign a unit outward normal $n$ an upper bound $b_n$ when
$$
 4s\, n\cdot(Q-P_0)\le b_n |Q-P_0|^2
 \qquad\text{for every }Q\text{ in the solid}. \tag{3}
$$
The goal is $b_n\le1$ for every direction of an active normal cone. An active supporting plane gives zero. The axial rise gives at most $\mu=2s/C<1$ by the exterior disk of radius $C$ in the axial projection. Its straight part admits the same bound. The fixed hole and its horizontal edges have the previous nested disk test, with no other contacts nearby.

Let $F=\sqrt{1+m^2}$, $l=(z-.015)_+$ and $q=2d l$. In the positive octant the diagonal normal is
$$
 n_D=(m,1,-q)/\sqrt{F^2+q^2}.
$$
For $d\le0$ its constraint is convex and its bound is zero. For $d>0$ use
$$
 b_D=\lambda=2s\,2d/F.
$$
Indeed the function $(|z|-.015)_+^2$ has derivative with Lipschitz constant two. Taylor's upper inequality gives (3) directly, using the horizontal supporting signs in the absolute coordinates. At an active diagonal both horizontal coordinates are nonzero by the full profile width tests.

First take the case with no rise normal. With other supporting normals the only possible nonconvex contributor is the diagonal for $d>0$. All other active directions here have nonnegative horizontal components. If $v_0$ is a nonnegative combination of them and $\alpha\ge0$, then
$$
 |\alpha n_D+v_0|\ge \alpha F/\sqrt{F^2+q^2}\ge \alpha\lambda ,
$$
by the horizontal projection and the checked inequality at maximum $l$. This proves the assertion for the normalized sum.

Consider an active curved axial rise, with outward normal $n_i$ of angle $-v$ from its horizontal axis. There is no perpendicular rise or slope at this point. At a simultaneous diagonal contact, the bounds verified below give
$$
 n_i\cdot n_D\ge0\quad(d\le0),\qquad
 n_i\cdot n_D\ge\lambda\quad(d>0). \tag{4}
$$
For the latter case a combination $\alpha n_D+\gamma n_i$ with nonnegative coefficients has norm at least $\alpha\lambda+\gamma\mu$. This follows by squaring, since $\lambda,\mu\le1$ and the cross term is large enough. The fixed plane in (1) has nonnegative dot product with both contributing normals. Adding any nonnegative multiple can only increase the norm and does not increase the numerator bound in (3). For $d\le0$ only the axial contribution is needed, and both dot products with the supporting directions are nonnegative.

On a straight rise, if $d\le0$ the nonnegative dot product still holds. On the straight $y$ rise with $d>0$ the dot test follows already from the $v=0$ check below, since the numerator is one and the denominator can only decrease at lower heights. On the straight $x$ rise with $d>0$ there is an extra point to check. Write $J=h_x-z$. For that axial normal we can use the smaller bound
$
 \mu_*=\frac{1}{1+(J/C)\cot(\beta_x/2)} .
$
In fact only positive axial displacements need be considered. For a comparison point with displacement $C(1-\cos v)$, $0<v\le\beta_x$, the vertical gap is at least $J+C\sin v$, by the increasing rise and the return beyond it. Dividing $4s C(1-\cos v)$ by the sum of squares of these two components gives the bound since $2s<C$.

When the diagonal also contacts this straight rise, the first cut in (1) requires $d l^2\le.016$. All positive $d$ have $m\ge.52$ and $q\le .42(.62)$, so the normal dot product exceeds $.449$. It suffices that $\mu_*\lambda<.449$. For $d\le.12$ one has $\lambda<.427$. For $.12<d\le.17$ one has $t>.858$, $\beta_x<.404$, $J>.165$ and $\lambda<.605$, hence $\mu_*<.715$. For $d>.17$ one has $t>.938$, $\beta_x<.24$, $J>.274$ and $\lambda<.747$, giving $\mu_*<.470$. The angle bounds use the preceding slope construction's tests at $t=.8,.9$ and monotonicity. These estimates allow the same squaring argument throughout the straight pieces.

At the corner of the rise and its own slope, first combine the two axial normals. Any resulting unit direction from the horizontal to the slope normal is supporting, since both the slope and the horizontal support $x_i\le X_i$ hold. For a direction of angle $-v$ with $0\le v\le\beta_i$, use the representation by the terminal rise normal with coefficient $\sin v/\sin\beta_i$ and the horizontal normal with coefficient $\sin(\beta_i-v)/\sin\beta_i$. Thus (3) holds with $\mu\sin v/\sin\beta_i$. In (4) the lower bound for $d>0$ becomes $\lambda\sin v/\sin\beta_i$, sufficient for the same squaring argument. The bound zero for $d\le0$ remains valid. This treats the entire corner cone including any extra planar constraints. The top and bottom only meet slopes and supporting faces besides the diagonal, covered by the first case.

As in the original solid proof the active normals cover every nearest-point direction. A strictly inward variation at the outer faces is obtained by moving toward the horizontal origin, adding a sufficiently small vertical component toward zero at the horizontal caps. At the hole use the separate inward variation of that proof. Consequently (3) implies a unique nearest point to the original solid at distances less than $2s$, and the level at distance $s$ has both tangent balls of radius $s$. The same planar section and radial interval argument makes this level a closed embedded $C^{1,1}$ torus.

## Whole-width and initial diameter tests

Use exactly $W_x,W_y$ of the wide transverse replacement and the same stationary polygon. For a tested meridian center of axial radius $r$ and height $z$ and transverse half-width $W$, the diagonal checks use
$$
 c+\min(0,d)(z-.015)_+^2>
 \begin{cases}
 mr+W &\text{on }x,\\
 mW+r &\text{on }y .
 \end{cases}
$$
The other plane uses $r+kW<X+.005$ on $x$ or $W+kr<X+.005$ on $y$. The radial and height bounds (2) and (3) of the [width calculation](R940-the-through-arms-and-fixed-shoulders-of-the-closed-rolling-torus-carry-more-than-84-square-units-of-one-exact-metric.md) apply unchanged. The transverse coordinates stay below $1.58<A$. With strict margins these are genuine extruded product charts, extending beyond the widths and to the flat inner joins as before.

At $t=0$ we verify directly that the initial solid lies in the ball of radius $3.996$. For $0\le l_0\le z\le h_0\le H$ intersect the horizontal quadrant with an upper rectangle for the two $g_i$ and with the two cuts (1) evaluated outward. Since $d<0$ here use the highest allowable $d$ at $l_0$. An upper bound for $g_i$ on this interval is the minimum of $X_i$, the slope value at $l_0$ and the increasing rise continued through $h_0$ when $h_0-h_i<2$. The checker tests the norm at height $h_0$ at every vertex of this outer polygon, which suffices by convexity.

## Finite enclosure

Run [the JavaScript checker](../scripts/r940_free_a_curved_diagonal_face_through_the_entire_closed_rolling_torus_motion.js) at commit `06aaf0488860ecdca1b76f0b6ffd29ab22828b03` under Node without arguments. The single JSON line with LF from V8 had SHA-256 `01a4bff2e92818d486a6cb58f4f07bdd9a01317dbb511cf0d8477c81b7204042`. The file also exports the interval-enclosure functions for use in area calculations.

The original 4096 dyadic time intervals are subdivided by 16 when the left end is below $.01$, otherwise by four when below $.08$ or above $.99$. This gives 5692 intervals and $58\,644\,676$ joint width cells with the same station counts as before. The checker brackets $m$ using its lower endpoint minimum and the minimum of the three separate affine upper bounds. The extrema of $d$ use both endpoints and all enclosed breakpoints from the table. Use the increasing $a+b-P=.32+1.202t$ to bound $e_*$, and then $u,c,k$ by the indicated expressions. In particular the numerator of $k$ is computed as $C(1-\cos\beta_x)+.005$ to retain its sign.

For (4) divide the angular interval from zero to the upper bound on $\beta_i$ into 32 pieces. For $d\le0$ test the numerator
$$
 a_*\cos v+2d l\sin v,\qquad a_*=m\text{ on }x,\quad a_*=1\text{ on }y.
$$
Use lower $a_*,d$, lower cosine, upper $l,\sin v$. For $d>0$ partition zero to the upper positive bound on $d$ into four pieces. Use the lower nonnegative terms in the numerator and the upper norm in the denominator and subtract the upper $\lambda$. On $x$ either the dot test or the exclusion (2) must be strict on the entire angular and parameter cell. In (2) the term $kd l^2$ uses the upper $k,l$ with the lower nonpositive $d$ in the first test, and all lower bounds in the second.

The initial ball test has 32768 height cells. The table gives lower bounds on the returned margins.

| Check | Margin above |
|---|---:|
| Initial ball | $.000783$ |
| Initial nonzero line determinants above $.1$ | $.31548$ |
| Positive widths at waist tips | $.00449$ |
| Two rises | $.4063$ |
| Rise versus perpendicular slope, two orders | $.11846,\ .12648$ |
| Diagonal with other supporting normals | $.04081$ |
| Either exclusion or normal test for $d\le0$ | $.06190$ |
| Either exclusion or normal test for $d>0$ | $.00231$ |
| Full $x,y$ extrusions | $.001196,\ .000357$ |

For arithmetic the previous binary64 checks for the roots, slope angles, station intervals and trigonometric recurrences are unchanged. New affine endpoints and table interpolation are accurate to $10^{-12}$, using interval lengths at least $.002$ and the exact binary time inputs. The table breakpoint comparisons with the dyadic cells are exact in their ordering. The bounds on $m,d,e_*,c,k$ have $10^{-8}$ padding at their respective indicated steps. In the $k$ division use the computed outward inputs, with denominator greater than $.024$ as checked by the waist width, so the additional evaluation error is below $10^{-10}$ including the cosine error. For the initial polygon use the padded coefficients. The only parallel pairs are coordinate lines, and all other determinants exceed $.1$ in absolute value. The square roots in the initial rise bounds have radicand at least $C^2-4>.04$. Arithmetic on each resulting linear intersection and its constraint evaluations costs less than $10^{-10}$ by the two-by-two formulas on coefficients below 10. The feasibility slack of $10^{-8}$ therefore includes every true vertex of the outer polygon. In the remaining comparisons at most 100 operations on the bounded coordinates and ratios and the stated trigonometric errors give error below $10^{-9}$, as in the preceding enclosures. All final signs have $10^{-8}$ guards.

## A single material domain over the parameter region

Use the prescribed smooth waist, shoulder and meridian replacements and signed distance blending from the original closed construction. The angular length of the waist is fixed by (1), its two flat tip widths have strict room, and the complete axial profiles have the same length equations as in the wide transverse replacement. The extra space in the width tests is uniform. Thus the entire prescribed material correspondence and the smoothings can be chosen continuously over this compact parameter region. To see that the local material extensions give one global domain, identify the region with the rectangle of $t$ and the fraction of the interval from $d_-$ to $d_+$. Connect a base point to each parameter by a straight line in the rectangle. Divide every line in the same large number of equal steps, so each pair of consecutive surfaces is close enough for the local projection and material correction of the original construction. Those projections and corrections depend continuously on the pair. The corrections can use the same cutoff on the prescribed material charts, extended by zero. Composition gives the desired maps on the base torus. One may also use this argument just along a selected path.

Finally apply the [compensated moving curvatures](R940-positive-and-negative-moving-Gaussian-curvature-on-the-wide-shoulders-of-the-smooth-closed-rolling-torus.md) with the same choices of longitudinal and transverse variables. The four flat slope windows, the actual widths and the whole-time curvature margins used there persist. This proves the exact metric and curvature assertions. The limiting initial bound $3.996+s$ and the unchanged outer $x$ intercepts give the same diameter and displacement conclusions. All assertions hold for sufficiently small fixed smoothing widths and sufficiently large fixed bending frequency.
