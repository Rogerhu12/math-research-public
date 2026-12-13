# Signed height across the alternating waist under all rigid alignments

**Proved.** Material points on opposite sides of the horizontal plane can contribute their entire height difference to the optimized exchange distance. In particular for a class of alternating spheres it suffices to raise the **absolute** height of a single equatorial intercept slightly above $.15D$. We give finite tests of the additional conditions and an exact distance formula near the genuine small-amplitude spheres.

Use the two meridian reflections of [the alternating positive-equator construction](./R940-an-alternating-height-sphere-with-an-elliptic-equator-and-two-saddle-belts.md) and the exchange $J(s,\theta)=(-s,\theta+\pi/2)$, acting in space by a quarter turn and a height reversal. Take the mirrored axes to be $x,y$ and the exchange center to be the origin. No assumption on the metric is needed. Compare $X$ to its material quarter shift after undoing the ambient quarter rotation, so the new position is
$$
       Y(s,\theta)=(X_2,X_1,X_3)(s,\pi/2-\theta).
$$
It obeys the same reflection and exchange laws. Let $d$ be the minimum over all Euclidean motions of the maximum pointwise error for these two marked positions. Write
$$
 h=X_1Y_1+X_2Y_2,\qquad k=X_3Y_3,\qquad c=|X|^2+|Y|^2.
$$
For each orientation $\epsilon=\pm1$ form the convex piecewise linear function for a finite test set $P$
$$
    B_\epsilon(u)=\max_{p\in P}
    \{c(p)-|h(p)|(1+\epsilon u)-2k(p)u\}\qquad (-1\le u\le1).
$$
Then $d^2\ge\min_{\epsilon,u} B_\epsilon(u)$. Only $P$ needs sampling, its mirror and exchange copies being implicit.

Indeed on the orbit of a point under the indicated eight symmetries the average of each position vanishes and the average of $XY^\top$ is $\operatorname{diag}(h/2,h/2,k)$. The two mirrors kill all off-diagonal entries and the exchange equalizes the two horizontal ones. Count repetitions with multiplicity. For an alignment $QX+b$ with $Q$ orthogonal let $u=Q_{33}$ and $\epsilon=\det Q$. The corresponding mean squared error is
$$
       c+|b|^2-h(Q_{11}+Q_{22})-2ku.
$$
For a proper rotation $T$, $|T_{11}+T_{22}|\le 1+T_{33}$ by the axis-angle formula, also for the identity. Apply this to $\epsilon Q$. The same $u,\epsilon$ serve for every orbit, giving the claim. In particular for $h\ge0$ and $h+2k\ge0$ even a single point forces the full $|X-Y|$ for proper alignments. This includes negative $k$, and keeps the horizontal angular difference as well as the radius.

## A test with an equatorial intercept and one more orbit

Suppose $X(0,0)=(r,0,H)$, so $Y(0,0)=(r,0,-H)$. Put $a=r^2+2H^2$ and take any additional orbit with $k=K>0$. The two poles are allowed as this orbit, in which case $K$ is the square of the polar height. For improper alignments the intercept forces squared error at least $a(1+u)$, and the other orbit forces at least $2K(1-u)$ since $c\ge2|h|+2K$. Their optimum gives
$$
      d\ \ge\
      \min\left\{\max_{h\ge0,\ h+2k\ge0}|X-Y|,
               \sqrt{\frac{4aK}{a+2K}}\right\}.                         \tag{1}
$$
The first maximum may be restricted to any nonempty finite set satisfying the two sign conditions. In particular
$$
    r^2\ge 2H^2,\quad Kr^2\ge H^2(r^2+2H^2)
                \quad\Longrightarrow\quad d\ge2|H|.
$$
The opposite signs at this intercept would give exactly zero in the [unsigned four-label estimate](./R940-an-exact-image-changing-thick-sphere-with-alternating-heights-on-a-material-geodesic.md#a-four-label-test-that-keeps-the-vertical-gain). The sign condition also has a simple strict window. If the sphere lies in a ball of radius $R$ centered at the origin, $r\ge.6R$, $\sqrt K\ge.4R$ and $.300R<|H|\le.31R$, the two inequalities hold strictly since $.31^2(1+2\cdot.31^2/.6^2)<.16$. Thus the exchange alone exceeds $.3D$. A strict inequality persists under small uniform perturbations of both positions since their optimized distance changes by at most the sum of their uniform displacements. This last use does not require the perturbations to have any symmetry.

## Equality for actual alternating spheres

If $h\ge0$, $h+2k\ge0$ at a maximum of $|X-Y|$ and its value is at most the second entry of (1), then $d=\max |X-Y|$ by taking the identity for the upper bound. In particular this holds in a uniform neighborhood of a smooth embedded rotational sphere with positive height on the open upper half and strictly positive radius away from the poles, among embeddings with the specified symmetry and the same octant signs in the two horizontal coordinates. Indeed $h\ge0$ throughout and $h+2k$ has a strictly positive minimum at the rotational sphere. The improper barrier with the two poles stays positive while the identity error tends uniformly to zero. The signs follow automatically for close equivariant embeddings since an additional point on a vertical mirror would have a distinct reflected material preimage.

This applies in particular to the small static members of the positive-equator construction. Their optimized exchange change is
$$
      2|e|\max_s\sqrt{U(s)^2+V(s)^2}+O(e^2),
$$
with the meridian variations of radius and height in that construction. To check the horizontal angular term, the first variation in the moving radial, tangential and vertical frame has coefficients $(U\cos2\theta,-U\sin2\theta/2,V\cos2\theta)$ by the unchanged angular length. The quarter exchange negates these coefficients, whose largest norm at fixed station is achieved on an axis. Smooth parameter dependence after chart restoration gives uniform remainders, also at the poles by continuation of the Cartesian variations. This proves the formula. One can retain the estimate up to any prescribed positive loss in the [exact changing-image motions](./R940-exact-change-of-image-for-an-alternating-geodesic-in-positive-curvature.md) by taking their further perturbations sufficiently small for each fixed static member. Neither the absolute height window nor a thirty-percent static distance is asserted for those small members.
