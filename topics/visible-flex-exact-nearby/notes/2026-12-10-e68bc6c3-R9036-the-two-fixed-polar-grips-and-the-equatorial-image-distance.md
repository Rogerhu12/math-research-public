# A fixed-grip whole-image displacement for the complete R9036 comparison family

The independent [R9036 family](../../visible-flexible-closed-surface/results/R9036-a-complete-fixed-metric-numerical-family-with-free-deep-refinement.md) has an unregistered endpoint Hausdorff distance greater than $.10059D$ and a continuously fixed open grip of diameter greater than $.2044D$, where $D$ is its original whole diameter. It also has positive image distance modulo all rigid motions and all-time reach greater than $.10221D$. The result concerns the same finite, continuously defined field with fixed-metric error at most $6.002\cdot10^{-12}$. The field has not been proved exactly isometric. The new displacement estimate uses uniqueness of the nearest point in the certified normal tube; it does not infer a distance between images from a displacement of marked particles.

## The geometry used

Use $X=Y_{\rm full}$, its two reflected polar regions and its equator as constructed in R9036. The two refinements change the interior polar graph away from the axis and the flat cuffs. They preserve the original equator, the exact flat collars, the common outer placement and the four markers. The two flat patches at heights $\pm Z$ rotate in material and space with reciprocal rotations, so they are pointwise fixed in the movie after registration of the material coordinates prescribed in [R298 §7](../../visible-flex-held-10pct/results/R298-the-complete-bf5e-marked-closed-family.md). Three bumps are placed on the northern plane facing outward and one on the southern plane facing outward. The signed unmarked surface is reflected across $z=0$. Every physical point with $|z|<Z$ is unmarked, and its reflection there is a point of the same initial image.

Write $\Sigma=F_0(M)$. Its radial support is strictly positive and its projection onto the unit sphere is one-to-one. Its planar section at $z=0$ consists exactly of the equator: an off-equator point of the unmarked surface on that plane would coincide with its distinct reflected material point, contrary to the embedding; none of the markers touches that plane. The equator has the two perpendicular axes of reflection of [R298 §§4,8–9](../../visible-flex-held-10pct/results/R298-the-complete-bf5e-marked-closed-family.md). Write $a\ge b>0$ for the lengths of its two positive axis intercepts. Each opposite intercept has the same length. The original certified equatorial reading gives
$$
 a-b>.29977120078.
$$
The [R300 support, diameter and tube bounds](../../visible-flex-held-10pct/results/R300-the-fixed-height-lower-curvature-marker-variant.md) retained on the complete R9036 field give
$$
 Z>100000/328327>.30457,\qquad
 {\rm reach}(\Sigma)=100000/328327,\qquad D<2.979728 .
$$
For the inequality on $Z$ take an unmarked point on the original flat polar patch: its outward normal is vertical, so its support is exactly $Z$. R300's support floor exceeds $100000/328327$ and R9036 leaves this patch intact. The diameter and reach of the refined field are stated explicitly in R9036. The four markers remain strictly on the outside of their respective planes.

## A witness for the distance between images

At $t=1$ the equator is rotated by a quarter turn. Take the end of its long axis that now lies on the positive *short* axis ray of the initial equator, and call this point $p$. In particular $|p|=a$ and $p_z=0$. Suppose its distance to the compact surface $\Sigma$ were less than $r=.29977$. Since $r<{\rm reach}(\Sigma)$, the nearest point $q$ would be unique. Also $|q_z|<r<Z$, and reflection of $q$ across $z=0$ belongs to $\Sigma$ and preserves its distance to $p$. Uniqueness therefore gives $q_z=0$.

Now $q$ belongs to the original equator. Reflect it across the short axis *in that equator*. The resulting point is again in $\Sigma$ at the same distance from $p$, so $q$ must lie on that axis. The positive radial projection and the equatorial axes give exactly two possibilities, of signed radii $b$ and $-b$. Both are at distance at least $a-b>r$, a contradiction. This second reflection need only preserve the equator. It need not preserve the four asymmetric markers. It follows that
$$
 d_H(F_1(M),F_0(M))\ \ge\ {\rm dist}(p,\Sigma)\ \ge .29977
 \ >\ .10059\,D .
$$
Choose the grip $H$ as the union of two nonempty open subdisks inside the two flat cuffs with the same horizontal coordinates, avoiding the marker supports. They are fixed for every $t$, and their union has diameter at least $2Z>.60914>.2044D$. R9036 gives $\delta_E>0$ separately, including orientations reversed in space. Its very small upper bound on $\delta_E$ uses an axial rotation to compare the two images; that rotation is absent from the fixed-grip Hausdorff measurement.

## What an exact correction would have to preserve

If an exact candidate differs from this movie by at most $\eta$ uniformly in position at the two endpoint times, its unregistered distance is at least $.29977-2\eta$, and its initial diameter is at most $2.979728+2\eta$. In particular $\eta\le .071$ suffices for the five-percent unregistered displacement test alone. If it retains the same two pointwise fixed material patches throughout the movie, $\eta\le .0054$ also suffices for their required diameter, even if their heights change. These implications do not bound the reach of a perturbed field or guarantee the four markers remain recognizable. An exact construction must retain a common metric, $C^2$ control of the normal tube, and the true fixed patches. The markers can certify noncongruence when their uniqueness and the changed equator persist. This supplies a second geometric starting point with visible margins; the full exact nonlinear solve remains open.