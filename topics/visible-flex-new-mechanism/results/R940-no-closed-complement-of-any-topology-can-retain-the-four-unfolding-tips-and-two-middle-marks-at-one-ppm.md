# No closed complement of any topology can retain the four unfolding tips and two middle marks at one ppm

**Proved.** This excludes the recorded placements of the **complete** [clipped translation disks](R940-a-finitely-bending-thick-translation-disk-has-a-complete-flat-outer-annulus-and-four-moving-planar-open-seats.md), including the [U placement](R940-a-closed-thick-initial-U-sphere-carries-exact-moving-exterior-collars-on-all-four-sides-of-both-unchanged-disks.md) and [two short turns](R940-two-short-exact-saddle-noses-join-the-full-mirrored-translation-disks-on-a-single-thick-macroscopic-annulus.md), and also the narrow [torus panels](R940-one-explicit-closed-initial-torus-carries-the-entire-short-nose-motion-at-its-own-fixed-metric.md). It does not use the receiver, a cap construction, a meridian metric, a separation assumption on the complement, symmetry away from the specified data, or even the topology. In particular removing only the [profile shortcut](R940-every-thick-outer-profile-of-the-short-nose-torus-has-a-shortcut-even-without-convexity-or-left-right-symmetry.md) cannot suffice. A new placement or new marks are needed.

Here are all the inputs. Let the initial closed embedded $C^2$ surface have diameter $D$, and both initial and terminal embeddings of the common material have reach at least $r=D/10$. Suppose both Gram tensors have relative spectral error at most $\eta=10^{-6}$ from a common positive metric. Lengths and intrinsic distances in either direction then increase by a factor at most
$$
 L_*=\sqrt{(1+\eta)/(1-\eta)}<1.000002 .
$$
Translate the original mirror plane to $z=0$. At the initial time use the four positions $(\pm A,0,\pm Z)$, with matching inward unit normals $(\mp p,0,\pm c)$ (the first sign is reversed, the last is retained). Assume
$$
 1.509\le A\le1.511,\qquad Z\ge3.615,\qquad
 .996\le p\le .998,\quad .076\le c\le .085,\qquad r\le1.011.
$$
Use two further marked points of initial height at most $1.446$. At the terminal time in some rigid frame the **top two** tips and these further marks are respectively $(\pm A_f,0,Z_f)$ and $(\pm B_f,0,V_f)$ with
$$
 A_f\ge3.299,\quad .9995\le B_f\le1,\quad |Z_f-V_f|\le .053 .
$$
These data are incompatible. The lower tips enter only through their initial balls.

## Why the actual placements meet these hypotheses

Take labels $x=\pm3.30$ on the two original midlines and $x=\pm1$ on the upper midline. For the uncut profile the numbers are in the torus calculation. For the clipped disk the part beyond $3.2$ has $3.2\le f_{3.2}\le3.22$ (the derivative first positive, then negative, with zero total integral). Thus its contribution to $A$ is between $.10\operatorname{sech}(.99\cdot3.22)$ and $.10\operatorname{sech}(.99\cdot3.2)$ and that to $Z$ is at least $.10\tanh(.99\cdot3.2)$. At the tip the actual tangent uses $3.2$. Add the primitive at $3.2$ and height $H=1.015$. For either law the mid-mark height is $H+\log\cosh(.99)/.99<1.446$, the transverse curvature at the central origin in the $x$ direction is $.99$, giving $r\le1/.99$. The terminal horizontal derivative is between $\sqrt{1-.02^2}$ and one, while the vertical derivative has magnitude at most $.02$. This gives the stated terminal inequalities. These checks use only the hard charts, with normals continuously fixed from the specified initial orientations.

## A path on the initial surface without a prescribed material clock

As in the profile argument the closed solid has diameter $D$, and the two interior balls on one vertical pair force $2(Z+rc)+2r\le10r$, so $r\ge .921$. The normal coordinates are injective up to radius $r$, with local projection derivative norm at most $1/(1-d/r)$ at unsigned distance $d<r$. These facts follow from the open and closed normal-coordinate image and differentiation as in the preceding proof.

Start at the top right tip, use normalized coordinates $(x,0,z)$ meaning physical point $(rx,0,Z+rc+rz)$, and put
$$
 h=A/r,\quad C=h-p,\qquad W=2Z/r+2c .
$$
The upper right interior and exterior ball centers are now $(C,0)$ and $(h+p,-2c)$ in this plane, with unit radius. The entire solid lies in the ball of normalized radius $9$ about the lower **left** interior center $(-C,-W)$: every point has distance at most $10$ to each point of the unit ball about that center. Consequently the unsigned distance to the initial surface, divided by $r$, is at most
$$
 E=\max\left(0,\ \sqrt{(x-C)^2+z^2}-1,\
 \min\left\{\sqrt{(x-h-p)^2+(z+2c)^2}-1,\
               9-\sqrt{(x+C)^2+(z+W)^2}\right\}\right).
$$
For an outside point use the interior ball. For an inside point use both the exterior ball and the complement of the enclosing radius-nine ball. This argument does not require knowing whether the point is inside.

Take straight segments through the following $(x/h,z)$ vertices in order:
$$
 (1,-c),(.992,.22),(.970,.48),(.935,.694),(.870,.92),
 (.800,1.044),(.6666,1.234),(.400,1.304),(0,1.304).
$$
Complete the path by its reversed horizontal reflection to the top left tip. Bounds use the reflected balls on the second half, not reflection symmetry of the actual surface. Project this path by the initial nearest-point map. On both halves $E<.60$. The projected path has total length $<7.690$; the initial six segments of each half measured from its tip have projected length $<2.296$. On the remaining two segments of each half the **projected** height exceeds $4.467$.

For reproducibility the [standalone integer enclosure](../scripts/r940_certify_the_projection_shortcut_from_the_six_moving_marks_by_integer_enclosures.mjs) uses $90$ closed intervals of width $.001$ for $r$ and $256$ subintervals on each line segment. In millionths it gives
$$
 (\max E,\ {\rm length},\ {\rm prefix},\ {\rm lower\ height})
 \preceq (598962,7689774,2295304,4467269),
$$
where the last entry bounds from below, all others from above. The projection length is bounded by integrating physical line length divided by $1-E$; the height is bounded below by $Z+r(c+z-E)$. The code bounds the components of each norm separately on a cell. In the subtracted norm both components are positive and lower bounds suffice. It rounds each square root in the required direction by integer comparisons; all integer operations stay in the exact range. It was evaluated directly in JavaScript; no external inputs or stored arrays are needed.

## The actual material path must detour at the other end

Transport the projected path by its material labels. At the terminal time it has length $<7.691$ and both end prefixes have length $<2.297$. Choose successive points on it with terminal horizontal coordinates $B_f,-B_f$, in that order. Both lie outside the two end prefixes because $A_f-B_f\ge2.299$. Their initial heights therefore exceed $4.467$. Each had initial intrinsic distance at least $4.467-1.446=3.021$ from its corresponding mid-mark, by vertical separation alone. Each terminal intrinsic distance is thus greater than $3.020$.

For two surface points at intrinsic distance greater than $s_0$ on a surface of reach $r$, their chord length is at least
$$
 2r\sin\big(\min\{s_0/(2r),\pi/2\}\big).
$$
Indeed for chord $d<2r$ the surface gradient of distance to the first point has norm at least $\sqrt{1-(d/2r)^2}$ by the ordered tangent-ball comparison at the other point. Descend the normalized negative gradient; the distance decreases to zero and the length to the foot is at most $2r\arcsin(d/(2r))$. Compactness and the positive lower gradient bound away from the foot justify continuation. This proves the inequality, also for $d\ge2r$.

With $s_0=3.020$, $r\le1.011$, the chord is greater than $1.99r$. At either selected point the horizontal coordinate equals its own terminal mid-mark coordinate. The transverse distance to the corresponding terminal **tip** is consequently at least $1.99r-.053$. The two outer path segments and the middle segment now give a lower length bound
$$
 2\sqrt{2.299^2+(1.99\cdot.921-.053)^2}+1.999>7.81,
$$
contradicting $7.691$. The proof uses an actual nearest-point projection and then a true material comparison, not an assumed shortest-path direction under metric approximation.

The result is specific to the stated configuration. In particular reversing which way the bodies face, changing the initial paired heights or changing the terminal tips can remove its hypotheses. It gives no obstruction for the general problem.
