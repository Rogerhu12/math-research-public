# Four independently translating copies of a single one-radian sleeve

**Proved.** A closed moving sphere can be built with four copies of one and the same moving cell. Its clocks can range independently over $[0,1]^4$. There are **three** complete interior transverse annuli, both complete end caps and two full longitudinal walls through all four cells on one fixed metric. Each cell changes the displacement between its entrance and exit by a translation with fixed direction, length $>2.07$, without changing either frame. The closed family has
$$
 D_0<9.79,\quad {\rm reach}>1,\qquad
 \delta_{\rm mat}>3.058,\qquad \delta_{\rm E}>1.21
$$
between the all-zero and all-one configurations. The family may preserve the material area form, volume and integral of signed mean curvature. The exact walls can have any fixed width less than $2.90$, allowing a separate choice for how much to leave free. The inner walls have moving negative-curvature interiors. These are actual closed motions with **metric debt** on eight remaining patches, all copies of one upper disk, with the independent clocks as arguments.

A sufficient local completion problem is given below. A common-metric solution of **one short cell**, including just one of those disks with its boundary data, suffices under local checks. In particular one need not check pairs of independently chosen points across all four cells in the new movie. This also allows changing the initial disk.

## Cell data

Use coordinates $(x,z)$ in a plane and height $y$ perpendicular to it. Write $T_a=(\cos a,\sin a)$, $N_a=(-\sin a,\cos a)$, and $R_a$ for rotation by $a$ in the plane. Set
$$
 B=2.04,\quad b=1.01,\quad H=1.45,\quad L=2.16,\quad p=.017.
$$
At clock $q$ the limiting cell axis has a straight of length $p+qL$, a circular arc of angle **one radian** and radius $B$, and a straight of length $p+(1-q)L$. Its length is $4.234$ and endpoint
$$
 P(q)=(p+qL)T_0+B(\sin 1,1-\cos 1)+(p+(1-q)L)T_1.
$$
Use a smooth curvature as in the [wall construction](./R940-macroscopic-exact-walls-up-to-the-roof-of-the-U-by-uniform-hyperbolic-scaling.md). Convolve the box of height $1/B$ with a short even smooth kernel, then mix in a small positive fraction of a smooth integral-one density supported on $[p/4,4.234-p/4]$, positive inside. The turn is exactly one and the end germs are common, up to displacement. If desired, make the translation **exactly affine**. On two small subintervals strictly inside the moving arc add two small bump functions to the angle, with centers separated by half a radian. The derivative of the endpoint consists of the integrals of the two bumps times the turning normal. It is uniformly invertible for sufficiently narrow fixed bumps of integral one. The smoothed endpoint is uniformly close to $P(q)$, so the implicit function theorem realizes $P(q)$, retaining the common ends and $0\le\kappa<1/2.035$. Positivity on the moving core has a fixed margin before this correction. The terminal heading of a half assembly is two radians.

Place a second cell from $P(q_1)$ with initial direction $T_1$. Use the mirror in $x=0$ of this construction on the left, with two further parameters. Outside the last cell use a fixed cap in its terminal frame, of axis direction $T_2$ on the right. The two ends point slightly **inward**. On the right the terminal center is
$$
 C=P(q_1)+R_1P(q_2),\qquad
 C_x>2.151,\quad C_x(1,1)>5.210 .
$$
Both coefficients of the clocks in $C_x$ are positive. At the terminal join mark the outward equator ($-N_2$) and its left mirror. The increase in half separation of these two material points is exactly
$$
                 L(1-\cos 2)>3.058.
$$
This bound survives any rigid alignment. Their final separation is greater than $12.24$ since the actual cap radius tends to $b$ and $(-N_2)_x=\sin2$. Thus even using $D_0<9.86$ the image bound exceeds $1.19$ in the limit (use the unrounded numbers), and for $D_0<9.79$ it exceeds $1.21$ for sufficiently small changes.

## Initial diameter

Use the [integer diameter test](../scripts/r940_diameter_four_equal_radian_cells.js) with no parameters, e.g. with Node. It replaces each initial unit-angle arc by 64 chords. On the right there are 133 vertices including the endpoints of the straights. The maximum computed squared distance among these and their mirrors, multiplied by $10^6$ and rounded down, is $51740861$. The comparison in the script is to $7.194^2$. All trigonometric arguments are exact multiples of $1/64$. With unit $10^{-24}$ the error of each Taylor term from integer division is bounded by $41\exp(2)$ units (iterate the term recurrence, every product of subsequent ratios bounded by $\exp(2)$). The tail after order 40 is at most $2^{41}/41!$. Even after summing and forming vertices this costs less than $10^{-16}$ per coordinate. The arc sag is at most $B/(8\cdot64^2)$. By convexity of the distance on segments the limiting axis diameter is less than $7.195$.

Let $K$ denote the convex hull of the entire initial limiting axis, plus the height segment $[-H,H]$ and a ball of radius $b$. Then
$$
             {\rm diam}\,K\le\sqrt{7.195^2+2.90^2}+2.02<9.78 .
$$
The ordinary stretched carrier lies in any fixed neighborhood of this set for sufficiently small changes, including cap smoothing. This gives $D_0<9.79$. A replacement at time zero can instead lie in the $.04$ neighborhood for $D_0<9.86$.

## Local checks suffice for a global normal tube

Use two-sided closed normal segments of length $r=1.002$ in the construction. For a replacement one may take $r=1$. Suppose the single cell has locally nonsingular, injective normal coordinates on that interval including its boundaries, with the same rigid collars. Impose these three linear inequalities on every offset point $Z$, ignoring the height coordinate:
$$
 Z_x\ge0,\qquad (Z-P(q))\cdot T_1\le0,\qquad
                      (R_1 Z)_x>-2.8.                         \tag{2}
$$
In the first two, equality is allowed only on the corresponding boundary section. Such sections have plane normals to the surface perpendicular to the axis direction at the circular cylinder germ, also after the stretch. At the first exit $P(q_1)_x>2.909$, so the entire second cell is strictly in $x>0$. The adjacent cells are separated by the first exit plane, except for their identified end. The terminal cap is on the outer side of the second exit plane. Its offsets are in $x>0$ and strictly beyond the first exit plane: in horizontal projection they lie in the ball of radius $b+r+o(1)$ at $C$, whereas $C_x>2.151$ and
$$
                  (C-P(q_1))\cdot T_1=P(q_2)_x>2.909.
$$
For the plane of the second exit, before stretching the cap has axial coordinate $z(v)$ and axial normal component $\sin\phi(v)$ in the notation of the [cap proof](./R940-two-isometric-corridors-join-both-complete-caps-of-a-tall-closed-moving-U-through-one-negative-and-one-flat-side.md). Since $z'=\cos\phi$ and $\phi'\le 1/b$, we have $z\ge b\sin\phi$. Thus all offsets except on the joining section are strictly outside. The stretch acts only in height, rescaling the other normal components by a normalization factor. More precisely its offset projection is an original offset with parameter divided by $\sqrt{1-(1-P_{\rm ht}'{}^{-2})n_y^2}$, where $P_{\rm ht}$ denotes the stretch function. Where this differs from one we have $|n_y|\le\eta/b$ and hence the effective parameter is still strictly smaller than $b$ in absolute value. This also proves the projected ball bound. The left pair is separated by reflection. This proves global injectivity with the same range, so compactness and the nearest-point condition give the stated reach.

We verify the local hypotheses on the actual carrier. On the side in the limiting extrusion, every projected offset has form $C_{\rm loc}(s)+aN_{\alpha(s)}$ with $|a|\le b+r$ up to the vanishing change of tube radius. Here $C_{\rm loc}$ is the cell axis and $\alpha$ its angle. For fixed $a$ the derivative is $(1-a\kappa)T_\alpha$. Both projections on $T_0,T_1$ increase strictly. For the third inequality, the derivative after rotation has sign $\cos(1+\alpha)$, so the minimum is at an end. The entrance lower bound is $-(b+r)\sin1$ and the exit lower bound is
$$
 B(\sin2-\sin1)+p(\cos1+\cos2)+L\cos2-(b+r)\sin2>-2.60 .
$$
For finite stretch the same estimates hold with $b+r+o(1)$. In the subsequent modifications strict room suffices off the fixed end collars.

Plane normal coordinates with $|a|\le 2.02$ on this single cell are injective. In fact for two stations $s_1<s_2$ keep the first offset parameter constant up to $s_2$ and project the resulting increment on $T_{\alpha(s_2)}$. It is strictly positive by the angle range and $2.02\kappa<1$, while changing the offset at $s_2$ contributes zero. This gives round normal injectivity by using the height as well, since the offset radius is positive. On the cap each rounded meridian offset is increasing axially up to the pole and ordered in radius at equal axial coordinate, as in the cap proof. Joined ends have straight common germs. For the vertical extrusion the normal segments on the two displaced half surfaces stay on their respective sides of the joining levels since $|n_y|\le |y|/b$ before stretching. The inserted vertical portion has precisely the projected plane normal coordinates. This proves injectivity including the joins with a strict increase possible in $r$.

The local-to-uniform argument for the stretched U now applies. More explicitly the round curvature bounds are $1/b+o(1)$ and $1/(2.035-b)+o(1)$, both below $.991$ for sufficiently small rounding. The logarithmic transition of the stretch can keep the bound below $.994$ by taking its logarithmic derivative tolerance sufficiently small. Compact convergence in local $C^1$ graphs to the extrusion precludes distant coincidences, uniformly on the one clock interval. Nearby ones are precluded by the normal chord estimate from the uniform curvature bound, using an extension in the end germs. The same strict bounds tolerate sufficiently small $C^2$ surgeries supported away from the joins.

## The exact part and the independent clocks

Use the plateau stretch and equation (1) of the wide-wall proof on the interior of this cell. The two labels on the walls are $s\mp b_*\alpha$ with $b_*$ the rounded radius. The positive curvature on the compact working interval can be very small but is fixed before the stretch is chosen. Use a positive common coefficient $j$ agreeing with the longitudinal curvature in the inner wall coordinate on two fixed end intervals contained in the common positive-curvature germs. For example one may place both transitions within distances $.006$ to $.012$ from the respective ends in axis arclength, taking the convolution support sufficiently small. The uniform scaled Cauchy argument gives the exact negative inner wall through $|v|\le H-\tau$ for any fixed $0<\tau<H$, with $C^2$-small splices. The flat outer wall uses the common straight transverse generators in the moving interval with the fixed end cutoffs of the same proof. Both agree with the common terminal portions. The material coordinate on each end is the actual station since the angles and axis arclength there are fixed. The two end frames thus match under the fixed rotations and the specified translations.

To retain the three integrals one can work cell by cell. For volume close the two transverse sections by their plane disks. Before the surgeries the section formulas for area, volume and total signed mean curvature of the side depend just on the constant length and total turn. In an unchanged moving-frame neighborhood of the terminal part just outside the prescribed collar, e.g. at distance $.013$ from the end, use the three small normal controls of the tall U proof in the upper region and their reflected copies below. Keep the preliminary fixed transverse curvature change at one of the three points, so the three rows $(1,2\mathcal H,K)$ are independent. Here one chooses the positive-curvature end density first and the small controls off both walls on translated circular arcs. These controls restore the integrals with uniformly small changes as the splice errors vanish. No edge variation enters at the plane disks. Use the interior divergence correction of the same proof on the upper remaining rectangle for the area form. Reflection gives equal integrals on the two rectangles, so this is possible without moving any prescribed part. The cap volumes add to the cell volumes since the transverse disks cancel and the orientation is consistent. All claims are therefore simultaneous, with one set of choices on the four copies.

For subsequent use, keep the common germs, the clocks, the wall labels, the offsets (2) and the initial neighborhood test. A $C^2$-continuous one-parameter solution of the remaining upper disk with one common metric and those local geometric tests yields a full closed movie by reflection and copying. One may drop the three optional integral surgeries and area registration when choosing the new disk. For a ppm solution use the same tolerance on the cell and an exact metric in the common germs, with the fixed-input refinement still to be shown. Only the single-cell interior and these checks are needed. The motion built here supplies all the geometry but does not yet give that interior metric.
