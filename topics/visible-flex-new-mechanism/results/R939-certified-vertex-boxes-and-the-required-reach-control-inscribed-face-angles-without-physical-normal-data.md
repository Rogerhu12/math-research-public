# Certified vertex boxes and reach control the angle of a comparison face without physical normal data

This is a local supplement to the [inscribed curved-triangle transfer](R939-inscribed-curved-triangles-transfer-true-annular-primal-and-flux-energies-under-the-required-reach.md). It replaces the normal-data requirement on an **ordinary affine face** by coordinate boxes. The degree, exact curved-boundary, edge and vertex-link hypotheses of that result remain necessary.

Assume a closed oriented C² embedded surface Σ has reach at least r>0. For a necessary-condition test use a proved lower bound for the task's required reach, not a radius inferred from an upper diameter bound. Suppose three actual points v₀,v₁,v₂ of Σ have certified enclosures
$$
 |v_i-V_i|\le e_i,\qquad e_i\ge0.
$$
The centers Vᵢ are the vertices of the nondegenerate comparison triangle T. They need not themselves lie on Σ. Point correspondence and these enclosures are hypotheses to be verified; saved floating coordinates alone do not establish them.

## 1. A uniform neighborhood of the actual surface

Put
$$
 H=\max_{i<j}(|V_i-V_j|+e_i+e_j),\quad
 \epsilon=\max_i e_i,\quad
 \eta_*=\frac{H^2/3}{r+\sqrt{r^2-H^2/3}},\quad
 \eta=\epsilon+\eta_* .
$$
Require H<r and η<r. For y=ΣᵢλᵢVᵢ in T let y*=Σᵢλᵢvᵢ. The actual triangle has diameter at most H. Its barycentric variance is at most H²/3. The rolling-ball argument of the linked theorem gives dist(y*,Σ)≤η*, and |y−y*|≤ε. Thus
$$
 \operatorname{dist}(y,\Sigma)\le\eta<r.
$$
The nearest point p=π(y) is unique throughout T. For a subdivision or a smaller barycentric region one may replace H²/3 and ε by any verified local bounds on the actual variance and Σλᵢeᵢ, respectively.

## 2. Three difference bounds restrict the unknown true normal

Let N be either consistently oriented unit normal at p. Each of the two open normal balls of radius r is disjoint from Σ, so
$$
 |N\cdot(v_i-p)|\le \frac{|v_i-p|^2}{2r}.
$$
Define, for the present y,
$$
 R_i(y)=|V_i-y|+e_i+\eta,\qquad
 b_{ij}(y)=\frac{R_i(y)^2+R_j(y)^2}{2r}+e_i+e_j .
$$
The triangle inequality gives |vᵢ−p|≤Rᵢ. Subtraction of the two support inequalities and the coordinate errors then gives
$$
 |N\cdot(V_i-V_j)|\le b_{ij}(y).
$$
For all y in a chosen subregion U⊂T, take outward upper bounds a≥sup_U b₁₀, b≥sup_U b₂₀, c≥sup_U b₁₂. Norm maxima of the affine functions Vᵢ−y may, for example, be bounded at the vertices of a polygonal U. No true normal sample is used.

Let E be the 2×3 matrix whose rows are V₁−V₀ and V₂−V₀, and write Q=(EEᵀ)⁻¹. The vector u=EN belongs to the closed polygon
$$
 P(a,b,c)=\{u\in\mathbb R^2:|u_1|\le a,\ |u_2|\le b,\
                                  |u_1-u_2|\le c\}.
$$
If n is a chosen unit normal of T, orthogonal projection to its tangent plane gives the exact identity
$$
 1-(N\cdot n)^2=u^TQu .
$$
Consequently a verified number
$$
 q_U\ \ge\ \max_{u\in P(a,b,c)}u^TQu,\qquad q_U<1
$$
proves
$$
 |N(\pi(y))\cdot n|\ge\sqrt{1-q_U}\quad(y\in U).
$$

The maximum is attained at a vertex of P because Q is positive definite and the objective is convex. Its vertices are among the intersections of two nonparallel lines from
$$
 u_1=\pm a,\qquad u_2=\pm b,\qquad u_1-u_2=\pm c .
$$
Enumerating these finitely many intersections and retaining every one that may belong to P gives an upper bound. With interval arithmetic, a candidate whose membership is uncertain must not be discarded. It is also safe, though usually looser, to evaluate all nonparallel intersections. Degenerate polygons can be treated by the same endpoints or by direct one-dimensional maximization. An interval upper bound for each quadratic evaluation is required; an ordinary floating eigensolve is not a directed certificate.

## 2b. A separate nearby point stencil can control a thin face

The three points used for the normal bound need not be vertices of T. Keep its already verified η, and take any three noncollinear centers Cᵢ with independently verified actual points cᵢ∈Σ and errors eᵢ. For y in T replace Rᵢ by |Cᵢ−y|+eᵢ+η and repeat the same three band inequalities for the two edges of this stencil. Let q_S<1 be the resulting squared-sine bound relative to its plane. Let β∈[0,π/2] be the acute angle between the stencil's normal line and T's normal line. Then
$
 |N(\pi(y))\cdot n_T|
 \ge \cos\beta\sqrt{1-q_S}-\sin\beta\sqrt{q_S}
 =:c_T
$
whenever c_T>0. Use c_T in the energy factor in place of √(1−q_U).

This follows by choosing the sign of the stencil normal closest to N, projecting to its orthogonal plane, and bounding the possible tangential component of N by √q_S. The two signs give the same absolute-angle conclusion for the face normal. The stencil need not lie inside the face, have a nearest-projection map of its own, or use the same three material labels. Its true-point boxes and distances to the current face must be valid. Thus a more balanced nearby stencil from an existing point cloud can certify a thin comparison triangle without new normal evaluations. Selecting a useful stencil is a construction step, not a guarantee that the bound will pass.

## 3. Projection distortion and orientation

Set cos θ_U=√(1−q_U). The tangent derivative of π factors as projection to the true tangent plane followed by the inverse parallel-surface derivative. Since |y−p|≤η and |S|≤1/r, its two singular values lie between
$$
 \frac{\cos\theta_U}{1+\eta/r}
 \quad\hbox{and}\quad
 \frac1{1-\eta/r}.
$$
Its surface Dirichlet and Piola-flux energy distortion is therefore at most
$$
 K_U=\frac{r+\eta}{(r-\eta)\sqrt{1-q_U}}.
$$
This estimate controls absolute angle and local distortion, and does not by itself choose the orientation of the projection.

There is a finite way to propagate an already verified orientation. Use the supplied consistent orientations of the comparison patches. For two adjacent affine faces with normals n₁,n₂ and angle bounds θ₁,θ₂ valid up to their shared edge, require
$$
 \angle(n_1,n_2)+\theta_1+\theta_2<\pi .
$$
At a common edge point there is one true nearest-point normal. If the two scalar products with it had opposite signs, the spherical triangle inequality would force angle(n₁,n₂)≥π−θ₁−θ₂, a contradiction. On each connected face the scalar product is continuous and never zero. Hence a verified sign on one face or an exactly oriented adjoining hard patch propagates through a connected adjacency graph. Face signs must not be changed independently after this check.

These estimates still do not establish opposite-side behavior at edges, a positive full vertex-link winding, or global degree one. Those checks remain as in the linked transfer theorem. In particular, sampled corner rays on a ruled boundary element do not enclose its entire angular sweep. Once the global checks and exact marked-arc gluing hold, the same cellwise factors K_U bound true primal energy by Σ K_U E_U and true flux cost by Σ K_U C_U, with the unchanged boundary pairing.

## Exact rational implementation

The [pure rational helper](../scripts/r939_bound_affine_projection_angles_from_actual_vertex_enclosures_with_exact_rational_polygon_extrema.py) uses exact rational centers and error radii, integer-square-root brackets, exact band-polygon intersections and exact inverse comparison Gram matrices. A failed local bound is reported as unverified, never as a violation by the true surface. If barycentric subregions are supplied, the caller must prove their cover. The helper propagates an existing normal sign with the sufficient algebraic inequality
$
 \cos\beta>\sqrt{q_1q_2}-\sqrt{(1-q_1)(1-q_2)},
$
which is exactly β+θ₁+θ₂<π for the chosen angle bounds. It does not create the missing true-point enclosures.

## Scope

The statement is conditional on actual geometric enclosures and the required reach. It makes no claim that the present spindle passes those conditions, nor does it prove near-isometry or reach from a sampled mesh. It is useful for a rigorous exclusion: assume the reach required by the task, transfer verified finite trial fields to the actual surface with the above factors, and test the resulting necessary energy inequalities.
