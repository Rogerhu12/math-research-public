# R1765. Three rolling passages between two rotating annuli on one smooth closed torus

**Closed geometry with a partial common metric.** The construction below gives one fixed material torus and a smooth family of embeddings on it with
$$
 D_0<2.66,\qquad \inf_t\operatorname{reach}(F_t)>.270,\qquad
 \delta_{\rm mat}>.578,\qquad \delta_{\rm E}>0.
$$
The two displacements occur at the same time. In particular these pass the geometric and displacement tests. The entire Gaussian curvature function is also fixed on the material torus. There is one exact metric throughout both full annular plates and three passages connecting them, and on all regions of nonzero Gaussian curvature. **The metric varies on parts of the intrinsically flat region.** Its discrepancy is substantial, as seen in the mixed term below. The full metric condition remains open.

[R1761](R1761-independent-radii-and-phases-cannot-give-one-permanent-upper-mark-on-every-arm.md) excludes independent upper returns in the previous three-arm branch. We change both the sense of the turns relative to the axis and their profile. A single upper annulus now receives all three passages in open overlap throughout the motion. The interior and exterior rims are built first on an actual compact surface. We give the material motion on that surface explicitly.

## A rounded body with three straight portions on its inner rim

In the horizontal plane with origin $O$ let $e_j$ be the unit vectors at angles $2\pi j/3$, $j=0,1,2$, and $T_j=i e_j$ in complex notation. Let $C$ be the equilateral triangle $x\cdot e_j\ge-.18$ with its vertices smoothly rounded **inward**, leaving the portions
$$
 x=-.18e_j+Y T_j,\qquad |Y|\le.305
$$
unchanged. Such a smooth convex rounding follows by writing each vertex locally as the epigraph of a multiple of the absolute value and smoothing that function with an even nonnegative compactly supported mollifier. The half edge length is $.18\sqrt3>.311$ and the smoothed graph agrees with both straight rays outside the mollifier width. Take that width sufficiently small once.

Let $K=C+\overline B_{.56}$ in this plane. It is contained in the radius-$.92$ disk. Its three straight portions have the indicated $Y$ ranges with $.18$ replaced by
$$
 a=.74.
$$
Take the planar annulus $\Omega$ between $K$ and the outer circle of radius one. Here the boundary of $K$ belongs to $\Omega$. The outward direction $\nu$ from $\Omega$ at its inner rim points into $K$. The normal coordinates $b+d\nu(b)$ there are regular and injective for $0\le d<.56$. Indeed these are points at distance $.56-d$ outside $C$ with the same unique nearest point on $C$, and the tangent derivative factor in arclength on $C$ is $1+(.56-d)k_C$ for the nonnegative convex curvature $k_C$.

For both rims choose one smooth unit-speed profile $(d(s),z(s))$, $0\le s\le 2a$, from $(0,0)$ to $(0,H)$. It has tangent $(\cos\beta,\sin\beta)$. Put
$$
 r=.28,\qquad \epsilon=.0002,\qquad L=\pi r/2+\epsilon,\qquad J=2a-2L .
$$
Begin at angle zero. In an interval of length $L$ use angle derivative $r^{-1}\chi(w/\epsilon)\chi((L-w)/\epsilon)$, with the smooth R1709 cutoff and local variable $w$. Its integral is $\pi/2$. Keep the vertical tangent for length $J$, then use the identical rate on the last interval of length $L$. By reflection the two displacements in the first turn agree. Write their common value as $c$. Replacing $ds$ by $r\beta' ds$ in either integral gives $r$ and the remaining nonnegative weight has mass $\epsilon$. Hence
$$
 .28\le c\le.2802,\qquad .599<J<.601,\qquad H=2c+J .
$$
The final turn returns to $d=0$. Keep both planar copies of $\Omega$ at heights $0,H$, and over each boundary point $b$ join them by
$$
 (b+d(s)\nu(b),\,z(s)).
 \tag{1}
$$
This is a smooth torus $S$. Both ends of each profile match the corresponding horizontal plane to all orders.

## Full closed reach and diameter

Use signed offsets $|\sigma|\le.271$ along the outward unit normal. On each rim the profile coordinates of the offsets are
$$
 d_\sigma=d+\sigma\sin\beta,\qquad z_\sigma=z-\sigma\cos\beta .
$$
Their $s$ derivative is $(1+\sigma\beta')(\cos\beta,\sin\beta)$ with strictly positive prefactor. Integrating from either end gives
$$
 0< d_\sigma\le c+.271<.56
$$
at every nonplanar section away from the joins, including the vertical intervals. Thus the horizontal projection identifies which rim and which point $b$ are being used. No such projection lies in $\Omega$. At a given $b$ the profile normal segments do not intersect. Indeed for two parameters project the difference of their offsets on the tangent at the average of their two tangent angles. For a common offset the projection is the integral of $1+\sigma\beta'$ times the cosine relative to that middle angle. It is positive because the angle difference is at most $\pi$. With two different offsets use their mean as the common offset. The remaining difference is a multiple of the sum of the two normals, whose projection vanishes. The horizontal and vertical plate normals give separated vertical intervals over $\Omega$. These comparisons include the common joins and the regularity of the whole normal map follows from the two positive derivative factors. Hence the compact surface has reach at least $.271$.

All positions on $S$ are inside the sphere about $(O,H/2)$ of radius $1.33$. To check the sharp part at the outer turn, at tangent angle $\beta\in[0,\pi/2]$ the first profile is within $\epsilon$ in Euclidean distance of $(r\sin\beta,r(1-\cos\beta))$ by the nonnegative surplus weight already computed. The distance from the centre is bounded above by
$$
 \sqrt{1+(H/2-r)^2}+r+\epsilon<1.326 .
$$
Use reflection at the last turn. The vertical part gives at most $\sqrt{(1+c)^2+(J/2)^2}<1.32$, and the planes at most $\sqrt{1+(H/2)^2}<1.16$. Inner rim projections lie in the radius-$.92$ disk. These bounds allow the two small graph changes below.

## A single material flow with moving bends

Use $S$ itself as the material manifold. Time is $t\in[-.30,.30]$, affinely rescaled to the prescribed interval. We work in the frame of (1). The lower plate rotates by $+t$ and the upper by $-t$ on the full region $|x|\ge.924$.

On each straight portion of the inner rim and the adjacent plane pieces there is one Euclidean chart $(\xi,Y)$ on $S$. It is given by
$$
 \begin{array}{ll}
 (\xi e_j+Y T_j,0),& \xi\le-a,\\
 ((-a+d(\xi+a))e_j+Y T_j,z(\xi+a)),&-a\le\xi\le a,\\
 (-\xi e_j+Y T_j,H),&\xi\ge a .
 \end{array} \tag{2}
$$
Use $|\xi|<.95$, $|Y|<.302$ for each chart. The outer corners satisfy $.95^2+.302^2<1$. On the plates these coordinates stay outside $K$ by the straight supporting line and the common portions at $\xi=\pm a$ are identified. The plane portions belonging to different charts occupy disjoint sectors of half angle at most $\arctan(.302/.74)<.39$. The rest are disjoint by (1). The first form of (2) is exactly $d\xi^2+dY^2$.

Inside this chart take the rotation field $V_j=(-Y,\xi)$. Its physical action on the lower plane is $ix$, and on the upper plane it is $-ix$. This uses the equality of the full profile length with twice the distance of the straight line from $O$. In particular there is no free translation to be reconciled between the three charts.

Here is a global smooth vector field $V$ on $S$.

1. On the lower and upper planes start with $ix$ and $-ix$, respectively, multiplied by a smooth radial cutoff equal to zero through $.921$ and one from $.924$ onward. Extend by zero to the inner rim.
2. On the outer rim extend the field as $\lambda(s)\partial_\theta$ in polar angle $\theta$, where $\lambda$ equals $1$ through the first turn and $-1$ from the beginning of the last. Use a smooth transition supported strictly inside the open vertical part.
3. In each chart (2) blend this background with $V_j$ by a smooth cutoff supported in the chart and equal to one for $|\xi|\le.945$, $|Y|\le.293$. On the plane region $|x|\ge.924$ they agree, so its prescribed motion is unchanged.

Take the time-$t$ flow $\Phi_t$ of $V$, defined globally on this compact surface for positive and negative times. It is essential to specify which labels traverse a changing part of a bend. At time zero take the full material rectangle $|u|\le.944,\ |v|\le.012$ in (2). At all times use
$$
 \xi+iY=e^{it}(u+iv).
$$
Indeed $|\xi|\le\sqrt{.944^2+.012^2}<.945$ and $|Y|\le.944\sin(.30)+.012<.293$. Thus the flow stays in the region where the field is exactly $V_j$. Both ends of the rectangle overlap their respective full planar annuli on open sets, for example where $.93<|u|<.94$, since $|\xi|>.93\cos(.30)-.012\sin(.30)>.74$ there. Across the entire rectangle the pulled-back metric is precisely $du^2+dv^2$. This is the same chart through the moving boundary of the planar part and into and out of the curved profile. It supplies the three simultaneous isometric passages.

## Images and material motion

Place one smooth outward bump on each annular plate. Choose their material centres at radius $.952$ and angles $0,.15$ for lower and upper respectively. Use supports of radius $.003$ and the same small positive height. For example take height equal to a positive constant times $\exp(-1/(1-|q|^2))$ in the unit disk, extended by zero, in the translated and rescaled material coordinates $q$. Translate $\Phi_t$ at those labels vertically by the negative or positive fixed height function on the lower or upper plate. Elsewhere set $F_t=\Phi_t$. These bumps are outside the three rectangles even in material coordinates and their entire motions are on the rigid annuli. The metric there is the planar metric plus the square of the differential of the fixed height. For sufficiently small height the compact normal map on offsets through $.2705$ remains a regular embedding at all times by openness in $C^1$ and compactness in time. Hence the reach is greater than $.270$ and the initial diameter is below $2.66$.

Take a regular triangle of radius $.98$ in each of the two unaltered plate circles. With equal weights on the six labels the centred vertical coordinates at the two times agree, with zero mixed horizontal and vertical covariance. Each horizontal covariance contribution compares the triangle with a rotation by $.60$ or $-.60$. Thus the horizontal block of the cross covariance is $(.98^2/2)\cos(.60)$ times the identity. Optimizing over translations and using the sum of all singular values for the orthogonal optimum gives a lower bound on the maximum discrepancy
$$
 \sqrt{2(.98)^2(1-\cos(.60))}=2(.98)\sin(.30)>.578 .
$$
This includes reflections.

The supporting planes of the two annuli are intrinsically identifiable from the image as the only planes whose intersection contains a relatively open patch of the surface of diameter above $1.90$. In fact on the two large planes there are full open rings close to radius one. All planar open parts of the inner wall away from these planes are vertical straight pieces of length at most $.36\sqrt3$ along the rim and height $J$. To see the length bound, the straight portions of the boundary of $C$ are subsegments of the original sides if the mollifier is positive in the interior of its support. The parallel shift preserves their lengths. The turning parts away from the joins have nonzero profile curvature, the outer vertical cylinder has nonzero circular curvature and the bump interiors have no planar open set. Hence no other plane can have such a patch. The two recovered planar sections each have a closed unit disk as their convex hull, identifying their centres and the common axis. There is a unique most outward point beyond each of the planes, at the corresponding bump maximum. Their mutual distance changes since their angular separation changes from $.75$ to $.45$ in absolute value. This also rules out congruence exchanging the two ends. The image distance modulo the full Euclidean group is positive, by compactness after restricting translations to a large ball.

## What is fixed and what still moves in the metric

On the inner wall the unmodified background vanishes. Any part with nonzero Gaussian curvature is disjoint from the straight charts and is pointwise fixed. The outer wall moves by uniform rotations through both curved turns. Its varying angular rates are confined to the vertical cylinder, where the Gaussian curvature is zero. The two bump neighborhoods move rigidly. These nonzero-curvature regions are invariant under the material correspondence, with all their first forms unchanged, and by invertibility no other label enters them. Every remaining label stays at zero Gaussian curvature. This proves exact pointwise preservation of the Gaussian curvature function, including its zero set.

Even so the exterior connector has a large mixed term. On its vertical interval the actual first form in the single material chart of (1) is
$$
 ds^2+(1+c)^2\big(d\theta+t\lambda'(s)\,ds\big)^2 .
$$
At some interior station $|\lambda'|\ge 2/J$. Comparing $t=.30$ with $t=0$ on the vector $\partial_s$ gives a ratio at least $1+(.30(1+c)2/J)^2>2.6$. This alone rules out the metric tolerance for the chosen flow. More generally, keeping the two rigid plate motions and trying only a different correspondence on the **same outer surface of revolution** cannot achieve a common metric at that tolerance. To see this, consider labels on the top and bottom edge circles of radius one at the same initial angle. An initial meridian between them has length $2a$. At the final placement the angle difference is $1.20$ modulo $2\pi$. Any path in the fixed outer region then has length at least
$$
 \sqrt{(2a)^2+1.20^2},
$$
by lifting angle and using the lower bound one on the radius in the metric of (1). The two edge circles bound this same annular component throughout any continuous re-registration with the prescribed plate motions. The length ratio is incompatible with the fixed metric requirement. The remaining inner transition regions in the planes and on the straight parts of (2) also have no common metric assertion. A completion must change the outer connector geometry or the boundary motion and still solve the metric problem at the remaining seams.
