# A position-only upper bound for the reach of one specified closed surface

Fix a point $P$ on a closed embedded $C^2$ surface in Euclidean three-space, and finitely many distinct points $Q_i$ on that surface. Write $a_i=(Q_i-P)/|Q_i-P|^2$ and $K=\operatorname{conv}\{\pm a_i\}$. For any $r$ below the reach, both normal balls of radius $r$ based at $P$ have empty interiors relative to the surface. Expanding their squared distances to $Q_i$ gives $|N\cdot a_i|\le1/(2r)$ for the true unit normal. The centered inradius of $K$ is $\min_{|n|=1}h_K(n)$ and is therefore at most $1/(2r)$. Taking a supremum over admissible radii gives an upper bound for the reach at this fixed collection of material points.

Four neighbours suffice for a convenient computable version. Let the rows of $M$ be $(a_1+a_2)/2$, $(a_1-a_2)/2$ and $(a_3-a_4)/2$. All three rows and their negatives lie in $K$. For invertible $M$ a necessary condition is
$$
  2r\ \le\ \max_{\sigma\in\{-1,1\}^3}|M^{-1}\sigma|.
$$
Indeed $MN$ lies in $[-1/(2r),1/(2r)]^3$. The largest norm of its inverse image is attained at a box corner by convexity. For rational coordinates the eight squared comparisons are rational.

Suppose only midpoints of the world points have been computed, with Euclidean radii $\epsilon_P,\epsilon_i$. If $\hat d_i=\hat Q_i-\hat P$ and $\eta_i=\epsilon_P+\epsilon_i<|\hat d_i|$, then each corresponding inverted chord has error at most
$$
 e_i=\frac{\eta_i}{|\hat d_i|(|\hat d_i|-\eta_i)}.
$$
This uses the exact Euclidean identity $|v/|v|^2-w/|w|^2|=|v-w|/(|v||w|)$. The errors in the three rows of the midpoint matrix have respective upper bounds $e_{12},e_{12},e_{34}$ where $e_{ij}=(e_i+e_j)/2$. For a proposed radius $r$ use the same eight-corner test on $\hat M^{-1}$, with box half-widths $1/(2r)+(e_{12},e_{12},e_{34})$. If all eight norms are strictly less than one, the specified geometric radius fails even after accounting for the point errors. An enclosed true diameter lower bound supplies the physical $r=D_{\min}/10$ for the research problem.

A way to choose the four material points is to take two opposite short approximate geodesic displacements along a direction of large absolute principal curvature and two along the orthogonal direction. These derivatives guide the sampling only. The radius inequality itself uses the five positions. For unit principal directions and smooth jets, the first pair gives a row tending to $\kappa N/2$ as the step goes to zero, while the other two rows grow tangentially like the reciprocal step. The bound consequently tends to $1/|\kappa|$ for a nonzero chosen principal curvature. A finite numerical failure still needs correctly enclosed point positions before it proves an obstruction. Satisfying the finite inequalities supplies an upper bound and does not prove positive reach.
