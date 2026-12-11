# R1977 One developed end already prevents every thick completion of the exchanged arms

In R1973 both local terminal shapes were prescribed and only one common label was used. Here we keep the actual moving **arm labels**, but free the entire surface of the second end away from two short subarcs. The first end still prevents a common metric. Even distortion tending to one is impossible with a uniform positive lower bound on reach. In this statement there is no explicit finite distortion threshold.

The proof uses a rectangle of the first end, and two prescribed bend intervals in the second. It applies in any topology which retains that one rectangle. Neither the area nor the curvature-sum target is imposed.

## A flat rectangle in the first end

Choose the upper arm that is long at the first end, with material arclength x from the pole. Use y for the arclength along the perpendicular short arm. Use the R1973 coordinates, with $m=.006,\ 1.64359<M<1.64360$ and the initial long bend angle $\phi$ between $.62$ and $.67$. The first surface contains the development of the Euclidean rectangle
$$
 0\le x\le M+.30,\qquad 0\le y\le .29 ,
$$
with a small extension about its whole boundary. It is the Cartesian extrusion of the long meridian across the y coordinate. On the polar flat and the first arc the generator lies over the full width of the top side. On the long straight the core x coordinate stays below $1.21$, and the y allowance exceeds $.54$, as in R1973. These same inequalities extend back to the beginning of the straight. They are strict and the negative x extension can be taken on the lid since $m>0$. We use a local isometry in this rectangle. Its points need not be joined globally by shortest paths inside the rectangle.

In the exchanged configuration the arms have the following prescribed data in planes containing the vertical axis.

* Along $y=0,\ M+.04\le x\le M+.23$, the short arm has vertical component $H+1-(1-\cos(x-M))$. This is inside its positive unit turn of extent $\pi-T$.
* Along $x=0,\ .04\le y\le .25$, the long arm has vertical component $H+1-(1-\cos(y-m))$, inside its positive unit turn of extent $\phi$.

Each is the ordinary unit-speed planar circle arc of the given meridian. It will be enough to prescribe their positions without their transverse derivatives.

## Limits with only metric control and reach

Suppose a sequence of first surfaces has rectangles approaching the one above with length distortion tending to one and labels tending to the specified labels. One may use the short normal graphs of R1929 as in R1973. Suppose the second surfaces have reach at least $\rho>0$ and the two prescribed labelled arcs converge to the indicated spatial arcs, after a single ambient motion for each surface. Suppose intrinsic homeomorphisms between the surfaces have length distortion tending to one and respect those labels. Uniformly vanishing errors in the images of these labels also suffice.

Compose with the rectangle charts. The maps to space are equicontinuous and bounded, so along a subsequence they converge uniformly to F. For nearby points in any smaller rectangle, the intrinsic distances in the first surfaces tend to their Euclidean distances. Indeed paths which leave the extended rectangle have a fixed positive cost while short straight segments are available. Thus the same distance assertion holds in the second surfaces. By the reach chord-arc bound of R1897, locally
$$
 2\rho\sin\big(|P-Q|/(2\rho)\big)\le |F(P)-F(Q)|\le |P-Q|.
$$
This also treats a single exact isometry by taking a constant sequence.

It follows that F is $C^{1,1}$ in the interior of the extended rectangle and $DF^\top DF=I$. For a short vector h the parallelogram identity bounds the squared centred second difference by
$$
 4|h|^2-4\rho^2\sin^2(|h|/\rho)=O(|h|^4).
$$
Mollify on smaller rectangles. The same second difference bound in norm holds, so all second directional derivatives of the mollifications are bounded locally uniformly. The first derivatives converge along subsequences by compactness. This proves the regularity, and the chord bounds give the metric.

## A straight line consequence of the weak Gauss equation

Write $f=F_z$ for the vertical coordinate and $(u,v)=(f_x,f_y)$. We show the required straight-line property directly. Differentiating the constant metric at points of second differentiability gives normal second derivatives. In distributions,
$$
 2\partial_{xy}(F_x\cdot F_y)-\partial_{xx}|F_y|^2-\partial_{yy}|F_x|^2
 =2(F_{xx}\cdot F_{yy}-|F_{xy}|^2).
$$
For smooth F expand directly, then use mollification with convergence of the second derivatives in local $L^2$. The left side vanishes. As the normal space is one-dimensional, $\det D^2 f=0$ almost everywhere.

Work on any compact subrectangle. Two sets now have planar measure zero,

1. the image of $(u,v)$ on the rectangle,
2. the image of $(x,u)$ restricted to $\{v=0\}$.

The first follows by the Lipschitz area formula. For the second, the Jacobian is $u_y=v_x$, which vanishes almost everywhere on that level set by differentiability at density points. Consequently for almost every c, on any connected subset of $\{u=c\}$ meeting $\{v=0\}$, first v is identically zero and then x is constant. Indeed the possible v values lie in a null slice by the first image, and the x values where v vanishes lie in a null slice by the second. A connected subset of a real null set is a singleton.

Suppose on the bottom edge v vanishes and u decreases strictly through an interval of values. For a c in the interior of that range, attained just once on the edge with opposite signs of $u-c$ on the two sides, a connected compact part of the level through the crossing reaches another edge. To see this, interpolate u affinely on refining triangulations of the rectangle. Take levels tending to c which avoid all vertex values. For strictly monotone data on the whole bottom edge there is just one bottom crossing. The polygonal line from it must end on one of the other edges, as every interior crossing has degree two. A Hausdorff limit along a subsequence is connected, is on the correct level by uniform approximation, and meets both the original crossing and another edge. We only use the strictly monotone case.

For almost every such c the preceding null-slice argument therefore gives the **whole vertical segment** from that crossing to the opposite edge, with $u=c,\ v=0$. Interchanging x and y gives the horizontal version. This argument does not require continuous second derivatives.

## The two forced segments

On the first prescribed arc we have $u=-\sin(x-M)$ and $v=0$. To verify the second equality, perturb any compact subarc of the material line by $(x,t\eta(x))$. Its length is stationary at zero by the Euclidean metric. Spatial first variation gives $\int \gamma''\cdot F_y\,\eta=0$, where $\gamma$ is the prescribed arc. For a $C^{1,1}$ map this also follows by expanding the length to first order, using the $O(t)$ change of tangent and integrating the linear term by parts before taking the limit. Thus $F_y$ is orthogonal both to the arc tangent and to its nonzero curvature vector. Those two span the vertical meridian plane. Hence $v=0$. On the other arc $v=-\sin(y-m)$ and $u=0$ by the same reasoning.

Apply the vertical result on
$$
 [M+.04,M+.23]\times[0,.29]
$$
and the horizontal result on
$$
 [0,M+.30]\times[.04,.25].
$$
The edge data decrease strictly in both applications. Any two of the resulting full segments must intersect. At the crossing the vertical segment has strictly negative u while the horizontal one has zero u. This contradiction proves the assertion.

In particular replacing the spherical vertex in **only** the second end cannot repair the original construction. The first developed strip itself has to change if both arm motions and a positive thickness scale are retained. The argument poses no obstruction yet to an initial metric which ceases to be flat between the two axes before these segments can cross.
