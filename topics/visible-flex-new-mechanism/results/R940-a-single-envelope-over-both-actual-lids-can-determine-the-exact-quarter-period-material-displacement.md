# Exact minimax material displacement from complementary mirrored latitudes

For the [signed disks with a reserved circular sector](../notes/2026-12-11-new-spatial-waist-harmonics-and-the-shape-of-both-physical-disks-at-fixed-horizontal-projection.md) the marked displacement need not be purchased exclusively by a difference of horizontal semiaxes. Here is a certificate that can admit a **smaller** difference by using the two true lids, including off-axis marks. It also gives an exact answer for the full carrier whenever a test below succeeds. No radial metric hypothesis is needed for the displacement calculation itself.

## A one-dimensional test for both rigid signs

Suppose the initial position has the two vertical mirror planes, with material polar angle measured from one of them and either pole on the vertical axis. At the second placement use exactly a quarter revolution of the **material** angle at every fixed radial coordinate, including on both lids. Poles stay fixed. Use two complementary angles $\theta,\pi/2-\theta$ at any one such radius, $0\le\theta\le\pi/2$. Write the positions
$$
 (x,y,z),\qquad (X,Y,Z).
$$
The symbols are actual Cartesian components, including the sign of height on the lower cap. Put
$$
 S=x^2+y^2+X^2+Y^2,\quad m=xY+Xy,\quad h=(z-Z)^2,\quad
 e^2=S-2m+h=(x-Y)^2+(y-X)^2+h .
$$
If some marks lie on a mirror we keep repeated copies in the average. Positions need not be graphs over the horizontal plane.

For any orthogonal $Q$ and translation, denote the maximum material mismatch by $d$. Write $\sigma=\det Q$, $r=Q_{33}$, $v=1-r\in[0,2]$. The following simultaneous bounds hold when $m\ge0$:
$$
 d^2\ge e^2+(m-h/2)v\quad(\sigma=+1),\qquad
 d^2\ge S+h-(m+h/2)v\quad(\sigma=-1).
$$
If $m<0$, replace $m$ by $|m|$ in the expressions $S-|m|(1+\sigma r)+h(1+r)/2$ for the bounds; retain the original signed $m$ in $e^2$. If the poles have separation $H$, also $d^2\ge H^2v/2$.

Indeed average the eight squared errors on the two mirror orbits. Discard the squared error at their centroid, which is at height $(z+Z)/2$ in both placements. On the first set the centered points have horizontal coordinates $(\epsilon x,\eta y)$ and are sent to $(-\eta X,\epsilon Y)$, independently for the two signs. On the second set reverse upper and lower case in that rule. Heights interchange and all mixed vertical-horizontal covariance entries vanish. The centered average is exactly
$$
 S-m(Q_{21}-Q_{12})+\tfrac h2(1+r).
$$
The upper left block of $Q$ has squared Frobenius norm $1+r^2$ and determinant $\sigma r$. Hence $(Q_{21}-Q_{12})^2+(Q_{11}+Q_{22})^2=(1+\sigma r)^2$. This proves the orbit inequalities. Applying the mismatch bound to the difference of the two fixed poles proves the last inequality.

For each sign, minimize the upper envelope of all these affine lower bounds over $0\le v\le2$. Take the smaller of the two minima and then a square root. This is a lower bound for the material displacement against the larger rigid group. For any finite selection one can compute it by testing endpoints and line crossings, or just test whether intersecting all the corresponding closed sublevel intervals leaves an empty set for a desired strict threshold. Different latitudes and lids use the **same** $v$. This retains a joint obstruction even if the individual minima are smaller.

## When the lower bound is sharp

Let $E$ be the maximum of $e$ on the whole two-lid carrier. The rotation of physical space by $\pi/2$ about the vertical axis gives error exactly $e$ at each member of the two orbits, so $E$ is an upper bound. If one maximizing pair has $2m\ge h$, then the best proper mismatch is $E$. If in addition
$$
 H^2(S+h)\ \ge\ E^2(H^2+2m+h)
$$
at this pair, the best error allowing both signs is also $E$. In fact intersect the decreasing improper line with $H^2v/2$. Its value at the intersection is $H^2(S+h)/(H^2+2m+h)$, still a lower bound if the intersection would require $v>2$. This proves the assertion. A different pair can establish the improper inequality as well. When $2m<h$ but $m\ge0$, the analogous proper-sign lower bound on squared error from the pair and poles is $H^2 e^2/(H^2+h-2m)$.

For a concrete sufficient design constraint, one may select **any** pair on either cap with $m\ge0$, $2m\ge h$, $e^2\ge b^2$, and $H^2(S+h)\ge b^2(H^2+2m+h)$. Even without maximizing over the carrier it certifies both signs at level $b$. The new physical constraint on an axis latitude is the length of the two-component difference $(x-Y,z-Z)$, involving vertical changes and the radii of the actual complementary meridians there. It is unnecessary to keep $x-Y$ itself at level $b$ or to put the marks on the initial seam.

For a local physical modification used to distinguish images, the same lower bound applies if both placements leave the selected orbits and poles alone. If the two placements differ from the tested ones on the marks by at most $\epsilon_0,\epsilon_1$ in position, subtract $\epsilon_0+\epsilon_1$ from the bound by the triangle inequality. The upper bound by the unmodified $E$ concerns only the original carrier. As always the material mismatch must be compared to the diameter of the actual initial placement.