# A concave height profile gives a thick two-turn sphere and removes the shortcut at the changing junction

**Proved.** A closed smooth sphere can carry the two entire moving walls of the reverse and forward bend, in one waist annulus of height $.10$, with
$$
 D_0<9.786,\qquad {\rm reach}>.995,\qquad
 \delta_{\rm mat}>3.2117>.328 D_0,\qquad \delta_{\rm E}>1.50 .
$$
Both changes hold at the same final pose. The waist annulus has a single exact metric, and both terminal regions can be kept rigid with respect to their own frames. The two remaining disks are exchanged by reflection. At the critical junction of the two turns, **every path** in the initial sphere between the paired labels has length greater than $7.400$. This leaves room even for the full two-end [parallel-frame projection price](./R940-a-finite-length-projection-loss-with-a-closed-endpoint-cost-for-turning-a-material-wall.md) in every direction and pose for vertical endpoint tangents there. The old semicircle and the taller constant-height version had a [short transverse route](./R940-a-parallel-frame-price-for-a-one-ppm-image-of-a-shortest-route-with-only-a-transverse-anchor.md). We change the physical initial filling in this construction. It remains to give the two disks an actual common metric.

## A tube over an arbitrary concave height

Let $D:[0,S]\longrightarrow\mathbb R^2$ have unit speed, tangent $T$ with lifted angle range of length at most $\pi$, and curvature bounded in absolute value by $1/r$. Piecewise smooth with Lipschitz tangent suffices. For any positive concave Lipschitz function $W$ define the solid's core
$$
                 K=\{(D(\sigma),z):0\le\sigma\le S,\ |z|\le W(\sigma)\}.
$$
Then $\operatorname{reach}(K)\ge r$. This allowance for concave heights does not involve their slopes or a bound on the magnitude of their negative second derivatives.

We first recall the planar facts. Orient a subarc of length $d$ from the first station to the second. Its chord is $\Delta$, and its angle range has width $\gamma\le\min(\pi,d/r)$. Projection on the direction of the middle angle gives
$$
 |\Delta|\ge 2r\sin(\gamma/2)+(d-r\gamma)\cos(\gamma/2).
$$
Indeed the projected speed is at least $\cos(\gamma/2)$. For its excess integrate on a passage between the extreme angles, using the angular speed bound. The right side decreases up to $\min(\pi,d/r)$, giving $|\Delta|\ge2r$ for $d\ge\pi r$. Also for a planar normal $n$ at the first point,
$$
             2r |n\cdot\Delta|\le |\Delta|^2 .
$$
One proof uses disjointness of the open normal intervals of radii $r$ at distinct stations. The offsets by fixed lengths of absolute value less than $r$ have derivative a strictly positive factor times $T$. At an intermediate station realizing the middle angle their projections on that direction coincide, and those of the distinct endpoints are strictly ordered, even when the offsets differ. The same argument applies to the extended arc using straight tangent rays, covering the endpoint half-disks. Hence the planar distance test follows by taking nearest points and then a limit of offset lengths. This is the angle argument of the [reverse bend](./R940-a-full-characteristic-crossing-and-a-short-return-on-one-thick-moving-reverse-bend.md).

Take two core points $P,P'$ over these stations, and a unit nearest direction $\nu$ at $P$ (the direction from a closest point toward the point having that foot). We claim
$$
                 2r\,\nu\cdot(P'-P)\le |P'-P|^2.                             \tag{1}
$$
The long-chord case is immediate. In the other case let
$$
 u=d/r,\quad x=T\cdot\Delta/r,\quad y=n\cdot\Delta/r,\quad l=|\Delta|/r .
$$
The tangent here points along the oriented subarc. Then $x\ge\sin u\ge0$ by integration of $\cos(s/r)$, $l\ge2\sin(u/2)$ and $2|y|\le l^2$.

For points strictly between the lower and upper heights the direction is horizontal and (1) follows from these planar facts, since any axial endpoint component points away from the arc. Otherwise reflect vertically as needed to take the top point, and put $h=(z'-z)/r$. The vertical component of $\nu$ is some $\beta\ge0$. At an interior station the horizontal part is $\alpha n-\beta pT$ for a supergradient $p$ of $W$ in the chosen orientation. This follows by differentiating the support inequality in the tangent directions of the core, taking one-sided slopes at corners. If $\beta=0$ the tangent component vanishes. At a terminal endpoint use the inward one-sided derivative $p$, which bounds the tangent component from above by $-\beta p$. In either case $h\le p u$. If $h\le p x$, the planar term already suffices. Otherwise $p>0$, $h>0$ and $\alpha^2+\beta^2\le1$. Moreover
$$
       h-px\le h(1-x/u)\le h\sin^2(u/2)\le h l/2 ,
$$
since $\sin u/u\ge\cos^2(u/2)$. Therefore
$$
    4(\nu\cdot(P'-P)/r)_+^2\le4y^2+4(h-px)^2
                                \le l^4+h^2l^2\le (l^2+h^2)^2 .
$$
The case $d=0$ follows from the vertical interval. This proves (1). Two nearest points at a positive distance less than $r$ would contradict (1) by expanding their squared distances. Furthermore any indicated nearest ray remains minimizing out to radius $r$ by the same expansion. Thus the level at distance $b<r$ has two-sided reach at least $\min(b,r-b)$, using the inward and outward continuations of every ray. For example the inward ball centered at the core foot and the outward ball on the radius-$r$ ray both avoid the level in their interiors with these radii.

## The dimensions and the fixed material labels

Follow the [two clocks](./R940-opposite-signed-turns-preserve-both-entire-walls-and-give-exact-nonlinear-shoulders-on-a-thick-closed-sphere.md). Use horizontal axes in which the neutral wall curve $C(s)$ starts at zero with $T=(\cos\theta,\sin\theta)$ and $n=(-\sin\theta,\cos\theta)$, $\theta(0)=0$. On the five intervals use neutral lengths and turns
$$
 \begin{aligned}
       &.06,\quad 3.06\cdot .035,\quad 1.06\cdot1.85,\quad 3.025\pi,\quad 4.3,\\
       &0,\qquad .035,\qquad -1.85+\pi-B,\qquad B,\qquad 0,\\
       & B=\pi-(\pi-1.45)t,\qquad 0\le t\le1 .
 \end{aligned}
$$
Begin with constant curvature on each interval. The core arc $D=C+n$ has arclength $\sigma=s-\theta(s)$ and the opposite wall $C+2n$ has arclength $\ell=s-2\theta(s)$. The total turn is constant, so all three lengths are constant. In particular $S=14.60482512\ldots$. The angle range has width at most $\pi$. The smallest curvature radius of $D$ is $2.025$. The height is the following function of core arclength, **the same at every pose**:
$$
      W(\sigma)=.55+3.18\min\left(1,\frac{\sigma}{3.9431-.45},
                     \frac{S-\sigma}{S-3.9431-.45}\right).                   \tag{2}
$$
Its slopes are less than one in absolute value. Apply (1) and take the distance-one level. Its low strip through $|z|\le .05$ is the exact vertical product of the planar unit parallel outline of the core arc, with the two arclength clocks as indicated and the round ends. These clocks preserve the entire product metric. The terminal regions are rigid since the core has undeformed straight collars of fixed lengths and the height profile on them is fixed. On each end the clock from that end is independent of time.

For diameter and marked change use two points at $z=0$, the neutral point $s=1$ and the point on the right terminal with vector $n\cos(\pi/4)+T\sin(\pi/4)$ from the right core tip. Their initial and final chords are in $(6.36763,6.36764)$ and $(12.79115,12.79117)$. The initial diameter of the core is less than $7.785$ by the finite calculation below. The diameter of its unit level is at most this plus two. Half the change in the marked chord bounds the material change after any rigid alignment. Half the diameter difference bounds the unmarked change, and even the final marked chord alone suffices for the displayed bound.

## Removing the fast path at the opening junction

At height $Z=.05$ take the neutral mark $s=2.1281$ at the end of the reverse bend and the opposite mark $\ell=5.7581$. In the initial pose these lie over the same core station $\sigma_*=3.9431$ at the center of the plateau in (2). Denote their planar components by $A,B_1$. The transverse route of two vertical leads and the top semicircle there has length
$$
                    2(3.73-.05)+\pi=10.50159265\ldots .
$$
For **any** competing path, its planar projection must meet the core arc or one of the two continuing tangent rays. Indeed the extended planar curve is a proper embedded line separating the plane, and the two marks are on opposite sides as seen by its disjoint open normal intervals. If the meeting is at a station $\sigma$ on the arc, the point of the actual level there must have $|z|\ge1+W(\sigma)$. The path length is therefore at least
$$
  \sqrt{|D(\sigma)-A|^2+(W(\sigma)+1-Z)^2}
      +\sqrt{|D(\sigma)-B_1|^2+(W(\sigma)+1-Z)^2}.                            \tag{3}
$$
On either outward ray the two planar distances are minimized at the tip. At the left tip the two marks have positive first coordinates. At the right tip the two components of both marks are strictly smaller than the respective components of the tip and the terminal tangent has positive components. The planar sums at the tips must also be checked, since there is no height term required along the rays.

The planar coordinates to within $.0001$ are
$$
 A=(1.23272,-1.31377),\quad B_1=(3.17338,-1.79733),\quad
 D(0)=(0,1),\quad D(S)=(7.17256,1.63764).
$$
At the right tip the planar sum alone exceeds $11$. At the left the planar sum is insufficient. At distance $x\in[0,1)$ out on its ray the vertical distance from the marks is at least $.50+\sqrt{1-x^2}$ by the unit neighborhood of the terminal vertical interval. Relative to (3) at zero the change in either squared lower bound is
$$
                 2P_x x-(1-\sqrt{1-x^2})\ge0,\qquad P=A,B_1 .
$$
Here $P_x$ is the first coordinate of $P$. At distance $x\ge1$ the planar sum alone exceeds $8$. Together with the minimum estimate for (3) below this proves the strict $7.400$ bound even for paths allowed to use the entire closed surface.

In every pose the planar distance between the marked feet is less than $4.449$. Thus for the vertical endpoint test with any unit direction and $R\le1$ the total of projected chord and the two prices is at most
$$
                     4.449+2(\pi/2-1+4-\pi)<7.308 .
$$
Here each parallel initial direction may be vertical with either sign. The estimate uses the upper bounds on each of the two terms in the price, so there is no restriction on how one splits the two tested lengths. Other pairs, geodesic directions and the actual intrinsic matching of the disks are separate requirements.

## Finite arithmetic checks

The [integer script](../scripts/r940_bound_the_concave_height_profile_and_junction_of_a_two_turn_wall.js) takes no arguments. A JavaScript V8 run gave the following six scaled integers with output SHA-256 (single spaces and final newline) 66d8583f3005aa0aef9b5bec089f4fa98a5bae57a2e10766c43a6d34f26d6a53.

    7763963931886 7422394105268 6367635234113 12791157651337 4441720770510 61412543364

In units of $10^{-12}$ these are the maximum sampled initial core diameter, minimum sampled value of (3), the two marked chords, and the maximum junction chord and minimum cosine with the opposite tangent's normal in a pose grid. The last value is included for the construction of transverse strips.

Here are error details. Coordinates in the program are expressed in units of $10^{-12}$, products and quotients are truncated toward zero with unit error at most one in this scale, and square roots of sums of integer squares are rounded down. In the function computing the plane position, the arclength input is in the clock $s-j\theta$, with $j=0,1,2$. Thus each interval has length $L-j\Delta\theta$ and the angle increases by $\Delta\theta$ across it. Displacement before adding the normal offset uses the primitive $(\sin\theta,-\cos\theta)$ divided by the **neutral** curvature. This also applies when the signed turn is negative.

For clarity, errors of $10^{-6}$ in any one of the displayed outputs are already enough. The following loose bounds check this directly. Use $|\pi-3.141592653590|<10^{-12}$. Length and turn errors for a block are below $10^{-11}$, the initial station error and accumulated endpoint arclength errors below $2\cdot10^{-10}$. Clipping to a block is 1-Lipschitz in the station and in its endpoint separately. The absolute angular rates used for each clock are at most one for these parameters. Thus each computed angle differs by less than $3\cdot10^{-9}$ from its exact value, including at a junction. For the trigonometric recursion at $|x|\le2$ the omitted terms past degree 24 or 25 are below $10^{-15}$, and the sum of propagated truncation errors is below $4\cdot10^{-11}$ since the first multiplier is at most two and subsequent ones at most $1/3$. The sum of the three nonstraight absolute neutral radii at either endpoint pose is below $23$. Each coordinate error is below $2\cdot10^{-7}$ by the displayed primitive and the straight and offset terms. The heights from (2) have error below $10^{-8}$. The distance bounds now follow by triangle inequalities. The angle, radius and trigonometric evaluations for the last two outputs use denominators at least one in real units and the chord is at least two, so the same $10^{-6}$ allowance suffices.

The spatial grid has $1024$ equal intervals in core arclength. Each top or bottom point is within $\sqrt2 S/2048$ of a sampled one by (2). Hence the error in the diameter or in the lower bound from (3) is at most $\sqrt2 S/1024<.02018$, proving the two assertions. For the pose grid let $h=\pi-B$, $r=3.025\pi/B$, $\delta=2h/(r-2)$. The two junction labels give the chord in neutral tangent and inward normal coordinates
$$
            ((r-2)\sin\delta,\ 2+(r-2)(1-\cos\delta)).
$$
Indeed the label difference on the opposite arc is $2h$. Its length is $d$, and the cosine with the rotated inward planar normal is $(r\cos\delta-r+2)/d$. In $0\le h\le\pi-1.45$ we have $r'\le4.53$, $\delta\le1$ since $2(1+h)(\pi-h)<3.025\pi$, and $|(r-2)\delta'|=|2-\delta r'|\le2.53$. The derivative of the chord vector has norm at most $4.53+2.53=7.06$. Also $r'/(r-2)\le1$ by checking $B(3.025\pi-2B)$ at both ends, so $|\delta'|\le2$. The cosine derivative has magnitude at most $(4.53+2\cdot6.56+7.06)/2$. Applying the half-step $(\pi-1.45)/2048$ to the last two outputs gives $d<4.449$ and cosine $>.051$. 

## Smooth closed family with the stated collars

For the actual construction use smooth nonnegative windows of integral equal to each block length, supported in that block with plateaus, tending in $L^1$ to its indicator and with suprema tending to one. Multiply the constant curvatures by these windows in neutral arclength. The turn totals, straight terminal collars, both clocks and angle range persist. The new $D$ still has curvature radius greater than $2.01$ for sufficiently close windows, as seen from $\kappa_D=\theta_s/(1-\theta_s)$. Use the same concave (2) on its unchanged total length. All level estimates above persist with strict margins by uniform convergence. For the path estimate on the ideal levels one uses (3) with the actual feet and the new ray tests, or observes that the two projected marks still lie in opposite components of the extended arc complement. The separation persists by their positive distance from that line.

The distance-one levels are embedded $C^{1,1}$ spheres. For instance the core is an embedded disk with Lipschitz boundary consisting of smooth pieces. The unit neighborhood is filled by offsets along the unique normal rays of this disk, including the convex cones at the edges and corners. This can be seen directly from (1), which holds for all unit directions in those cones. Thus the level consists of the two normal copies of the disk joined around their boundaries by the intervening circular normal sectors, with the spherical sectors filling the corners. Equivalently continuously change (2) through positive concave profiles to the constant $.55$. All levels have the same reach bound and vary continuously in $C^1$ graphs by uniqueness and continuity of their core feet. The constant-height level is the ordinary tubular sphere about an arc times an interval. Nearby levels are normal graphs and the topology persists.

To obtain smooth levels convolve signed distance with a smooth radial kernel of small support and take the zero level. Here and below use an arbitrarily small fixed radius for all poses. In the layer of depth $\epsilon$ its Hessian has operator norm at most $1/(1-\epsilon)$ almost everywhere, by the normal ray formula on a surface of reach at least one, or by the two tangent unit spheres as upper and lower supports. The signed distance and gradient depend continuously on the pose on a fixed layer, by the core foot formula there. Convolution gives uniform $C^1$ closeness, curvatures bounded by $1+o(1)$ and smoothness in space. These replacements retain reach $>.995$. Indeed away from the diagonal the rolling chord inequalities have the strict margin for any radius less than one. For short chords, uniform tangent graph neighborhoods follow from the uniform reach of the original levels and $C^1$ closeness. On graphs with sufficiently small slope the second derivative bound is at most the principal bound times $(1+\mathrm{slope}^2)^{3/2}$. Integration along a straight segment in the graph then gives the required chord inequality. Both marked estimates and the lower bound on all initial route lengths persist. For the latter one may use the same crossing proof with the radius of the excluded neighborhood reduced by the uniform sup displacement.

One detail for the waist is important. Global convolution alone need not preserve lengths of smooth planar bent pieces. In $|z|<.25$ the original signed distance near zero is exactly that of a vertical product. Keep the smooth planar part **unchanged** except in fixed small neighborhoods of the two terminal joins on each end. These neighborhoods are rigid because the neighboring straight and terminal arcs are rigid and their clocks there agree. Use the convolved function there and interpolate to the original one within the smooth part of the straight collars. Extend this modification through $|z|\le .10$ and cut it back to zero before $|z|=.20$. In the transition the added derivative terms on the cutoffs tend to zero since the two functions are uniformly $C^1$ close. The Hessian is a convex combination of the two old bounds plus these terms. On the support of the unchanged function the original levels are smooth for the fixed windows, and all nonsmooth points still use full convolution. This preserves the same reach bound. The exact product through $|z|\le .05$ now has unchanged arclength in the moving pieces and constant changes in arclength only inside the rigid terminal joins.

Choose the labels on the two moving walls by $s,\ell$ and the terminal collars by their rigid frames. They agree on open overlaps. The smooth levels admit continuous spatially smooth material identifications extending these labels. For example on short pose intervals use a transverse graph identification along a smooth field transverse to the starting level. On the prescribed collars its discrepancy from the desired parametrization is a small smooth change of surface coordinates, extendible by a cutoff on slightly larger collars. It remains a diffeomorphism by first derivative closeness. Finitely many intervals suffice by compactness. Use the reflected charts for the lower half. This gives a true closed family with the stated fixed metric pieces. The high shoulders and the top and bottom filling regions outside them still lack a common metric.
