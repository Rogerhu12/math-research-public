# Opposite bending signs and a third phase force negative curvature close to a prescribed seam

Here is a local necessary condition for **exact** common metrics. The free side need not have prescribed coordinates, regular exponential coordinates or an injectivity radius bound. A short curve along the existing seam and data in three phases give an upper bound on the distance from a known material point to the intrinsic negative curvature set.

## Data and conclusion

Let a connected closed oriented material surface have a path of $C^2$ immersions continuous in spatial $C^2$, with the same induced metric $g$ throughout. Only one side of a material seam is given. In Euclidean coordinates $(u,v)$ on this prescribed side, with edge $v=0$ and interior $v<0$, take a point $P=(u_*,0)$ and a number $0<b<1$.

* At two phases there are genuine cylinders reaching the seam over $|u-u_*|\le bH$. At each of these phases the full second form is nonzero, the kernel direction is constant $(-q,1)$ with $|q|<b$, and the signed $uu$ coefficients in the two phases have opposite signs. It suffices that the cylinders be prescribed in one-sided neighborhoods of this segment. Use the same orientation throughout the path.
* In a third phase there are two nonflat parallel-ruling patches (parallel within each patch), extending up to interior points of that same seam segment. Their two distinct ruling directions $(-q_i,1)$ have $|q_i|<b$. The two lines in the Euclidean development meet at $(u_*,h)$ with $0<h<H$.

Then $K<0$ at a material point reachable from $P$ by a path of length less than $H$. In particular the distance to $\{K<0\}$ is at most $h$. The last assertion uses the same data with any smaller $H'>h$, since the two entry labels differ from $u_*$ by $q_i h$.

## Sign and regularity

The $C^1$ metric has an intrinsic continuous Gaussian curvature in this setting. In any local oriented $C^1$ orthonormal tangent frame the connection form $\omega$ is continuous and its distributional exterior derivative is, up to the frame convention, $K$ times the metric area form. This follows by using local smooth approximations of a $C^2$ immersion and Gram-Schmidt frames: the connection forms converge uniformly on compact subsets because the metrics converge in $C^1$, while the second forms and the area factors converge uniformly. Thus all immersions give the same continuous $K$.

Where $K>0$, each oriented second form is definite. Its sign cannot change through a continuous path of definite forms. Consequently **any** open set where a common tangent vector has opposite strict bending signs at the two selected phases must have $K\le0$. This applies also to a vector at a single point extended to a continuous local field. No claim about preserving signs along a path of merely approximate metrics is used here.

Where $K=0$ on an open set, local Euclidean coordinates of class $C^2$ exist. Indeed on a small disk the closed continuous $\omega$ is the differential of a $C^1$ function, by local mollification and integration. Rotate the orthonormal frame by the compensating angle. The dual forms of the parallel frame are closed by zero torsion, and their integrals give the coordinates. Two such charts on a connected overlap differ by a rigid motion since the parallel frames differ by a constant orthogonal matrix. In particular a given Euclidean material chart can be continued locally through an edge point with a flat neighborhood.

## Propagation through a shrinking triangle

Suppose $K\ge0$ throughout the intrinsic open ball of radius $H$ about $P$. On the seam segment the two opposite signs then force an open **flat** neighborhood of every point, by the sign observation and continuity of the strict inequalities. The entire segment is in the ball because $b<1$. Continue the Euclidean material chart locally across that segment, using its original coordinates on the prescribed side. This starts a local isometry $\Phi$ from a neighborhood of the base of the triangle
$$
  0\le v<H,\qquad |u-u_*|\le b(H-v)
$$
into the material surface. Continue through complete rows of the triangle while its image is locally flat. The development need only be a local isometry; it need not be one-to-one in the material surface. All developed points remain in the indicated ball, because the straight segment from $(u_*,0)$ stays in the triangle and has length less than $H$. For either of the two sign phases, the backward ruling from any point stays inside the triangle since its slope has magnitude less than $b$. By [propagation of the full second form along a ruling](./R940-a-flat-physical-continuation-stops-before-two-prescribed-ruling-families-can-intersect.md), in the developed coordinates the second form on that ruling equals its initial one. The two strict signs therefore persist and are bounded away from zero by compactness of the base.

For completeness, let $s<H$ be a possible first stopping height. The map below height $s$ extends continuously to the top row since distances in its image are bounded by the Euclidean lengths of segments in the convex truncated triangle, and the material surface is complete. Its coordinate tangent frame also extends. Near any point of that row the image lies in a single chart with bounded Christoffel symbols and uniformly positive metric. The derivatives of the local isometry are bounded there and satisfy
$$
 \partial_{ij}\Phi^a=-\Gamma^a_{cd}(\Phi)\,\partial_i\Phi^c\,\partial_j\Phi^d .
$$
This bounds second derivatives on the local convex portion, giving continuous limits of the two first derivatives and preserving their orthonormality. Hence the two strict signs persist at the limiting row. The row remains strictly inside the ball. Each of its points thus has a flat neighborhood by the same sign argument. Continue in the local flat charts by the uniquely determined rigid identification on the portion below the row. Patches can be chosen as overlapping small rectangles with overlaps meeting the previous open region, so these continuations agree there and extend one another by local uniqueness. Compactness gives continuation above the row. This rules out $s<H$, including any stopping by loss of a coordinate chart.

At the third phase both straight segments from their entry labels to $(u_*,h)$ lie in the developed triangle. Each continues a nonflat constant ruling family from the prescribed side. At their common point the second form of the composite immersion would have rank one with two distinct kernels. This is impossible. It proves the required existence of negative curvature. Only the path between the two sign phases is needed to keep the sign of a definite form; the third immersion only needs to have the same metric and its specified patches.

The conclusion addresses a free cap even if it is not constructed as a continuation of flat coordinates. It gives no uniform lower bound on the magnitude or area of the negative curvature, and no exclusion for a nonzero metric tolerance without an additional compactness or stability argument.
