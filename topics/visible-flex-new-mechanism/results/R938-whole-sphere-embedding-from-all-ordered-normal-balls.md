# From all ordered normal balls of a sphere immersion to a genuine embedding

Let $M$ be a compact connected closed smooth surface of sphere topology and let $X:M\to\mathbb R^3$ be a $C^2$ immersion. Suppose that a fixed $\tau>0$ satisfies, for every pair $p,q\in M$,
$$
 2\tau\,|n_p\cdot(X(q)-X(p))|\le |X(q)-X(p)|^2 ,
$$
where $n_p$ is either unit normal at $p$. The unnormalized inequality is allowed to be equality for distinct labels with the same image. Then $X$ is an embedding, and its image has reach at least $\tau$.

Indeed, suppose $X(p)=X(q)=x$. Apply the inequality with source $p$ to $q(t)$ in a regular chart at $q$, with $q(0)=q$, divide by $|t|$, and take the limit. Every tangent of the second sheet is orthogonal to $n_p$. Since both sheets have dimension two, their tangent planes agree. Each is a graph over a common open disk in this plane after shrinking its chart. Write the two heights as $f,g$. Their values and gradients agree at the central point. At any common horizontal location evaluate the ordered inequality with source on the first graph and target on the second. For $h=g-f$ this gives $2\tau|n_f\cdot e_3|\,|h|\le h^2$, in the coordinates of the common tangent plane. Shrink the disk so $|n_f\cdot e_3|>1/2$ and $|h|<\tau$ throughout. Then $h=0$ throughout. Thus two local sheets meeting at a point have coincident image neighborhoods.

The fiber over $x$ is finite: it is a compact discrete set by local regularity. Choose disjoint chart neighborhoods of these preimages. Their graph images agree on a sufficiently small disk. The compact complement of smaller neighborhoods has positive image distance from $x$. Shrinking once more gives an embedded image neighborhood covered by all these charts and by no others. This proves that the image is an embedded closed connected surface and $X$ is a finite covering map. Any closed embedded surface in $\mathbb R^3$ is orientable. Euler characteristic now gives $2=d(2-2g)$ for its genus $g$ and the positive covering degree $d$. Hence $g=0$ and $d=1$. Equivalently, for a domain of other topology it suffices at this step to exhibit one image point with a single preimage.

For a point $y$ at distance less than $\tau$ from the image, compactness supplies a nearest point $X(p)$. First variation of the distance gives $y=X(p)+t n_p$, $|t|<\tau$. Subtracting squared distances as in [R882, section 4](R882-opposite-side-rolling-balls-and-the-required-clearance-above-a-marked-flat-bottom.md) yields
$$
 |X(q)-y|^2-|X(p)-y|^2
 \ge (1-|t|/\tau)|X(q)-X(p)|^2 .
$$
Every distinct image point is farther away. This is exactly the required uniqueness in the open $\tau$-tube.

The quantifier over both complete material factors is essential. The local chart sufficient conditions in [R937](R937-the-hard-diameter-and-local-moving-normal-ball-pairs.md) can discharge neighborhoods of the diagonal. The remaining pairs include cross-chart material points and distinct labels whose images happen to agree. Qualifying a complete family also requires a verified immersion throughout and continuous $C^2$ dependence on time.

## Reduction to one whole moving shape when only the engraved bottom breaks axial symmetry

For the half-radius R938 family write the image at yaw $\beta$ as $R_\beta A\cup S_0\cup S_m$, with the moving cap $A$, the axisymmetric unengraved part of the stationary surface together with the unengraved reference bottom geometry, and the fixed, actually engraved bottom. For applying rotations use the union of the moving cap, upper flange and side and the **whole planar reference bottom**; the engraved graphs and the actual unmarked portions of the bottom can alternatively be handled together by height. In particular no step rotates just an unmarked bottom with three holes and calls it axisymmetric.

Suppose the actual moving cap has $z\ge Z_t-\Delta$ everywhere. The true bottom lies at $z_b=Z_t-2S-c\int_0^\pi\sqrt{\sin\theta}\,d\theta-\Delta$, and its marks are downward. Every moving–bottom pair thus has Euclidean separation greater than $2S$ at all yaws. For $\tau\le S$ this directly proves both ordered point-to-ball inequalities, independent of either normal. Stationary–stationary tests are independent of time. All moving–moving and moving–upper-flange/side pairs, with their source normals, are rigid rotations of phase-zero pairs after relabeling the angular variables. Their complete phase-zero checks therefore give all yaws. The active fixed tensor is $ds^2+d(s)^2d\phi^2$ so the all-angle relative spectral error is also identical at every yaw. The actual holding displacement compares two different physical images and retains its separate orbit test.

A geometric working constraint in the same material follows from the inner-ball inclusion of [the lowered-wall diameter proof](R938-two-interior-balls-exclude-the-lowered-three-quarters-disk-layout.md). For any unit $e$,
$$
 \max_{y\in M}e\cdot X(y)
 \ \ge\ \max_{p\in M}\{e\cdot X(p)+\tau(1-e\cdot n_p)\},
$$
where $n_p$ is the outward normal. This is containment of every inward ball in the convex hull of the complete boundary. On the half-radius hard disk the vertical direction alone forces a maximum height greater than $.25+.354(1-.60)>.39$. A grid can use every face of its actual convex hull, then identify the source ball and supporting surface vertex for each direction. The support of an inscribed mesh can be smaller than the support of the true surface, so a sampled shortfall by itself is a working residual. The preceding strict plateau on the vertical height is a continuous hard-data requirement.
