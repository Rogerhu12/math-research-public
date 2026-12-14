# A graph of peak costs on a locally optimal physical motion must support balanced straight bars

**Proved.** Take a continuous family of $C^2$ embeddings $F_t$ of a compact smooth closed surface into $\mathbb R^3$. Write $g_t=DF_t^TDF_t$, $E(x)$ for the optimum relative spectral error against a single positive tensor at $x$ over the full time interval, $E=\max E(x)>0$, and $K=\{E(x)=E\}$. Suppose $K$ is contained in a finite graph of embedded regular $C^2$ arcs, with disjoint interiors and meetings only at vertices. Split loops into arcs with distinct endpoints.

At time $t$ form the following finite framework in ordinary space.

* Keep only edges entirely in $K$ whose images by $F_t$ are straight segments.
* Place one signed scalar on each such edge. At each vertex sum the scalars times the outgoing unit edge directions.

Let $T$ consist of times admitting nonzero scalars with every such sum zero. If no arbitrarily small physical perturbation of the family reduces $E$, the following conditions hold.

1. $T$ is nonempty. At each $t\in T$ there are at least three noncollinear points on the surface where the full second fundamental form vanishes. They belong to the images of vertices in $K$. If the segments of a balanced nonzero assignment on its nonzero edges span three dimensions, there are at least four affinely independent such points.
2. Restricting the time set to $T$ still gives optimum uniform error $E$ **on $K$**. In particular at least two distinct times admit the balanced straight segments.
3. If the initial embedding is required to stay fixed, conclusions 1 and 2 hold with the following modification. $T$ is still nonempty with the same geometric requirement, and $T\cup\{0\}$ replaces $T$ for the error test. There must be a positive time in $T$.

Perturbations are continuous into spatial $C^2$. No individual material positions are pinned except as indicated for the initial embedding. Strict margins for reach relative to the initial diameter and for the two displacement requirements at a common time persist. A prescribed finite group of symmetries acting smoothly on the material surface and by fixed Euclidean isometries on space can be retained when each $F_t$ intertwines the actions and the graph is invariant.

For example a uniformly thick analytic family with each spatial image connected, compact, embedded and real analytic cannot have such a locally optimal finite graph at positive error with strict acceptance margins. A straight interval in a real analytic surface extends along its full line by the local analytic defining function and closedness. A compact image contains no line. The same descent conclusion holds for $C^2$ families with no point of zero second fundamental form. It suffices that all noninitial times have that property if the initial embedding stays fixed.

## The finite test and physical strains

For each edge not entirely in $K$, delete an open subinterval from its interior disjoint from $K$, retaining two shorter arcs ending in leaves. This is possible by continuity of $E(x)$, proved in the [local material descent criterion](./R940-a-positive-local-optimum-under-material-changes-needs-a-connected-set-of-expensive-labels.md). A balanced assignment on any subset of the straight arcs at any one time is zero on every new leaf. Thus this enlarged graph of possible constraints gives the same $T$. Isolated vertices cause no constraints. Straightness of a fixed edge is closed in time, for instance by equality of arc length and endpoint distance. Taking convergent subsequences of the normalized scalar vectors shows $T$ is closed.

Fix $t\notin T$, write $F=F_t$, and let $A$ be a continuous symmetric tensor on the retained graph. We can approximate $A$ uniformly on this graph, to any positive precision, by
$$
       \mathcal D_F W=DF^T DW+DW^T DF
$$
with $W$ a smooth $\mathbb R^3$-valued field on the material surface. Here the derivatives are ordinary spatial differentials of vector-valued functions.

First construct compatible values $w$ and proposed differentials $P$ on the graph. Begin with
$$
       P_0=\tfrac12 DF\,g_t^{-1} A .
$$
On each straight arc parametrized by $s\in[0,1]$ with velocity $V$, let $\tau$ be its constant unit image tangent and prescribe the equation
$$
      \tau\cdot(w_{\rm end}-w_{\rm start})
       = \int_0^1 \tau\cdot P_0(V)\,ds .
$$
The left sides are independent linear functionals of all the vertex vectors $w$. A row dependence would give exactly a balanced assignment, which is excluded at this time. Solve the equations at the vertices.

On any retained arc the residual vector
$$
       w_{\rm end}-w_{\rm start}-\int_0^1 P_0(V)\,ds
$$
can be obtained as $\int_0^1 \Omega(s) DF(V)\,ds$ using skew three by three matrices $\Omega$ continuous and supported inside the open arc. In fact the orthogonal complement to the range of this integral consists of the vectors parallel to every $DF(V)$ on the open arc, by testing arbitrary scalar bumps times constant skew matrices. This complement is zero on a curved arc, and on a straight arc it is the line already tested. Set $P=P_0+\Omega DF$ on the arc. Its strain is still $A$. Integrate $P(V)$ from the first vertex to define $w$ along the arc. Both $w$ and $P$ now fit at all vertices.

Here are details ensuring approximation even when arcs meet tangentially. At each vertex choose a local affine field with the prescribed value and differential there. On each incident piece, in the vertex coordinates the difference of values from this field is $o(r)$, with $r$ the coordinate distance to the vertex. This follows by integration since each of the finitely many pieces is regular and has length $O(r)$ to that point. The differential error is $o(1)$. With a radial cutoff of derivative $O(1/\rho)$ at radii $\rho$ through $2\rho$ replace the jets by the affine ones near that vertex, applying the product rule also to the proposed differential. This costs $o(1)$ in the differential norm. The remaining parts have disjoint neighborhoods away from vertices. In regular arc coordinates $(s,y)$ with the arc at $y=0$, extend $w(s)$ by adding $y$ times a smooth approximation to the prescribed transverse derivative there. These are $C^1$ fields, with the right values along the arc and with arbitrarily small derivative errors. Use a partition of unity including the vertex fields in regions where values already agree on the graph. Smoothing in charts gives the required smooth field. This procedure does not require any uniform angle between incident arcs.

## A common strict decrease

Suppose the error for $T$ on $K$ is below $E$. Include time zero in this test if the initial embedding is fixed. The assertion for the empty time set is interpreted as automatic strict feasibility. By compactness and convex interpolation of local strictly feasible matrices, take a smooth positive tensor $B$ on a neighborhood of $K$ with
$$
             EB \pm(g_t-B)>0
$$
there on $K$ for the tested times. It can be extended positively over the surface. At those times use $W=0$. At every other time apply the preceding approximation to $A=B-g_t$ to achieve on $K$
$$
            EB \pm(g_t+\mathcal D_{F_t} W-B)>0 .                  \tag{1}
$$
Each field works on an open interval of times. Take a finite subcover and a time partition of unity. Only a zero field is needed near zero in the case of a fixed initial surface. This gives a continuous family $W_t$ of smooth fields satisfying (1) on a neighborhood of $K$, with uniform strict slack on a smaller neighborhood. For equivariance first average $B$ over the group, then average the fields using the linear parts of the spatial actions. All comparisons are convex and invariant.

For the actual family $F_t+\sigma W_t$ the first form is
$$
      g_t+\sigma \mathcal D_{F_t}W_t+\sigma^2 DW_t^T DW_t .
$$
Combining any old minimizing tensor at a point with $B$ in proportions $1-\sigma,\sigma$ gives uniform improvement on that neighborhood for small positive $\sigma$ by (1). On its complement there is a pre-existing uniform gap by compactness. Local extension and a partition of unity give a smooth common metric strictly improving $E$. This proves the time restriction. A singleton time set has zero optimum.

For the geometric margins, the initial diameter and both rigid-motion infima are continuous under uniform motion perturbation by the triangle inequality. Embeddedness persists uniformly by local lower derivative bounds near the diagonal and separation on its compact complement. For reach use the two-sided chord criterion. The supremum over distinct points of
$$
      2|N(x)\cdot(F(y)-F(x))|/|F(y)-F(x)|^2
$$
is continuous under the present uniform $C^2$ perturbations. Off the diagonal this follows from compactness. Near it subtract the zero linear term in the numerator and divide both terms by squared chart distance. The integral Taylor remainders converge uniformly and the scaled denominator is bounded below. This retains every strict tube margin. The proof yields a strict improvement and gives no prescribed total decrease under iteration.

## Why the vertices must be planar points

In a nonzero balanced assignment discard all zero edges. The convex hull of the remaining vertices cannot be a segment, since at an extreme end all outgoing edges would have the same direction and overlapping interiors are excluded by embeddedness. At any extreme vertex the outgoing unit directions are distinct and no two are opposite. Force balance then requires at least three distinct lines in the tangent plane. Each straight segment annihilates the second fundamental form in its direction, including at its endpoint by continuity. A binary quadratic form vanishing on three distinct lines is zero. The extreme vertices span the convex hull, which proves the claims.
